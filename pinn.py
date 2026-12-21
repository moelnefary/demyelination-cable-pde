"""PINN parameter estimation (paper Sec. II-C, Eq. 6) — the optional extension, carried out.

Problem: uniform sealed cable with the myelinated-internode parameters of Table I, L = 1 mm, window T = 1 ms,
Hann pulse I(t) injected at x = 0 (flux BC  a u_x(0,t) = -I(t)), sealed at x = L, u(x,0) = 0.
Internal units (x um, t ms, u mV, I pA): the PDE is  c u_t = a u_xx - g u,  a = 1e13/ra, g = 1e5/rm, c = 1e8 cm.

Data: N_d samples (x_i, t_i, u_i) of the verified vertex-centred FD solution, plus Gaussian noise with standard
deviation sigma * max|u|. Unknowns: theta_p = (rm, ra, cm), learned as log D, log k, log a with D = a/c, k = g/c.

Network (hard constraints): with scaled x^ = x/L, t^ = t/T,
    u = q * (I(t)/Ip) * ell * exp(-x^/ell)  +  t^ * N(phi(x^), t^),   phi(x^) = x^2 (3 - 2 x^),  q = alpha Ip L/(a U0)
The first term carries the exact injection flux, phi'(0) = phi'(1) = 0 makes N satisfy the sealed-end conditions,
and the factor t^ gives u(x, 0) = 0. Hence L_BC and L_IC of Eq. (6) vanish identically and the loss is
    L = w_d L_data + w_r L_PDE.
(Soft BC/IC penalties were tried first: the forward problem then converged far too slowly — 37 % field error after
4000 Adam steps — because the source enters only through the flux BC. With the hard constraints the forward
problem reaches < 1 % without any data.)

Identifiability: with I(t) known (alpha = 1) the data fix D = lambda^2/tau, k = 1/tau and q, hence a, so all of
(rm, ra, cm) are identifiable. If the stimulus amplitude is unknown (alpha learned), only D and k — i.e. lambda and
tau — are identifiable; a and alpha enter only through alpha/a.

Usage:  py -3.13 pinn.py           full study (serial) -> results/pinn_runs/, results/pinn_results.json, figures/fig5_pinn.png
        py -3.13 pinn.py --job i    one job (run several in parallel with PINN_THREADS set), then --merge
        py -3.13 pinn.py --quick   one run, for testing
"""
import json, os, sys, time
import numpy as np
import torch
import myelinex_core as mc

torch.set_default_dtype(torch.float64)
L_UM, T_MS, ELL = 1000.0, 1.0, 0.1
P = mc.P0
TRUE = dict(rm=P['rm_my'], ra=P['ra'], cm=P['cm_my'])
A_T = mc.a_of(TRUE['ra']); C_T = mc.c_of(TRUE['cm']); G_T = mc.g_of(TRUE['rm'])
D_T, K_T = A_T / C_T, G_T / C_T


def fd_solution(h=1.0, dt=0.0005):
    n = int(round(L_UM / h))
    K, G, C = mc.vc_system(np.full(n, TRUE['rm']), np.full(n, TRUE['cm']), TRUE['ra'], h)
    t, U = mc.CNStepper(K, G, C, dt).hann_response(T_MS, 0, P['Ip'], np.arange(n + 1))
    return np.arange(n + 1) * h, t, U                      # U[time, x]


FD = fd_solution()
U0 = float(np.abs(FD[2]).max())


def sample(n_d, sigma, rng, frac_site=0.0):
    """N_d samples at random (x, t); a fraction frac_site of them is taken at the injection site x = 0
    (the voltage trace of the stimulating electrode, as in a current-clamp recording)."""
    from scipy.interpolate import RegularGridInterpolator
    x, t, U = FD
    n_s = int(round(frac_site * n_d))
    xi = np.r_[np.zeros(n_s), rng.uniform(0, L_UM, n_d - n_s)]; ti = rng.uniform(0, T_MS, n_d)
    ui = RegularGridInterpolator((t, x), U)(np.c_[ti, xi])
    return xi, ti, ui + sigma * U0 * rng.standard_normal(n_d)


class Net(torch.nn.Module):
    def __init__(self, width=64, depth=4):
        super().__init__()
        layers, d_in = [], 2
        for _ in range(depth):
            layers += [torch.nn.Linear(d_in, width), torch.nn.Tanh()]; d_in = width
        self.f = torch.nn.Sequential(*layers, torch.nn.Linear(d_in, 1))

    def forward(self, xh, th):
        return self.f(torch.stack([2 * xh - 1, 2 * th - 1], -1)).squeeze(-1)


def pulse_shape(th):
    """I(t)/Ip on scaled time."""
    t_ms = th * T_MS
    return torch.where(t_ms <= mc.T_PULSE, torch.sin(np.pi * t_ms / mc.T_PULSE)**2, torch.zeros_like(t_ms))


class CableModel(torch.nn.Module):
    """Hard-constrained surrogate plus physical parameters."""
    def __init__(self, init_factor, known_current):
        super().__init__()
        self.net = Net()
        self.logD = torch.nn.Parameter(torch.tensor(np.log(D_T * init_factor[0])))
        self.logk = torch.nn.Parameter(torch.tensor(np.log(K_T * init_factor[1])))
        self.loga = torch.nn.Parameter(torch.tensor(np.log(A_T * init_factor[2])))
        self.logalpha = torch.nn.Parameter(torch.tensor(0.0), requires_grad=not known_current)

    def q(self):
        return self.logalpha.exp() * P['Ip'] * L_UM / (self.loga.exp() * U0)

    def forward(self, xh, th):
        phi = xh**2 * (3 - 2 * xh)
        return self.q() * pulse_shape(th) * ELL * torch.exp(-xh / ELL) + th * self.net(phi, th)

    def pde_residual(self, xh, th):
        u = self(xh, th)
        u_t, u_x = torch.autograd.grad(u.sum(), (th, xh), create_graph=True)
        u_xx = torch.autograd.grad(u_x.sum(), xh, create_graph=True)[0]
        return u_t - self.logD.exp() * T_MS / L_UM**2 * u_xx + self.logk.exp() * T_MS * u   # scaled PDE


def train(n_d=400, sigma=0.01, known_current=True, iters=3000, seed=0, init_factor=(2.0, 0.5, 2.0), log=False, frac_site=0.0,
          w_r=1.0, phys_lr=2e-3, freeze_frac=1/3):
    """Adam on w_d L_data + w_r L_PDE. The physical parameters are frozen for the first freeze_frac of the
    iterations (the network first learns a smooth field consistent with data and PDE), then released."""
    rng = np.random.default_rng(seed); torch.manual_seed(seed)
    xi, ti, ui = sample(n_d, sigma, rng, frac_site)
    Xd, Td, Ud = (torch.tensor(v) for v in (xi / L_UM, ti / T_MS, ui / U0))
    model = CableModel(init_factor, known_current)
    phys = [model.logD, model.logk, model.loga] + ([model.logalpha] if not known_current else [])
    Xc = (torch.rand(3000)**2).requires_grad_(); Tc = (torch.rand(3000)**1.5).requires_grad_()   # denser near source/pulse
    w_d = 1.0
    opt = torch.optim.Adam([{'params': model.net.parameters(), 'lr': 2e-3}, {'params': phys, 'lr': 0.0}])
    sched = torch.optim.lr_scheduler.CosineAnnealingLR(opt, iters)
    n_freeze = int(freeze_frac * iters)
    hist = []
    for it in range(iters + 1):
        if it == n_freeze:                                   # release the physical parameters
            opt.param_groups[1]['lr'] = phys_lr; sched.base_lrs[1] = phys_lr
        opt.zero_grad()
        L_data = ((model(Xd, Td) - Ud)**2).mean()
        L_pde = (model.pde_residual(Xc, Tc)**2).mean()
        if it % 250 == 0 or it == iters:
            row = (it, float(L_data), float(L_pde), float(model.logD.exp()) / D_T, float(model.logk.exp()) / K_T,
                   float(model.loga.exp()) / A_T)
            hist.append(row)
            if log:
                print("  it %5d data %.2e pde %.2e  D/D* %.3f k/k* %.3f a/a* %.3f" % row, flush=True)
        if it == iters:
            break
        (w_d * L_data + w_r * L_pde).backward(); opt.step(); sched.step()

    D, k, a, alpha = (float(v.exp()) for v in (model.logD, model.logk, model.loga, model.logalpha))
    c = a / D; g = k * c
    est = dict(rm=1e5 / g, ra=1e13 / a, cm=c / 1e8)
    rel = {kk: est[kk] / TRUE[kk] - 1 for kk in est}
    lam_tau = dict(lam_rel=np.sqrt(D / k) / np.sqrt(D_T / K_T) - 1, tau_rel=K_T / k - 1,
                   alpha_over_a_rel=(alpha / a) * A_T - 1)
    x, t, U = FD
    xs = torch.tensor(np.repeat(x[::20], len(t[::40])) / L_UM)
    ts = torch.tensor(np.tile(t[::40], len(x[::20])) / T_MS)
    with torch.no_grad():
        up = model(xs, ts).numpy() * U0
    ut = U[::40, ::20].T.ravel()
    field = float(np.sqrt(np.sum((up - ut)**2) / np.sum(ut**2)))
    return dict(n_d=n_d, sigma=sigma, known_current=known_current, seed=seed, iters=iters, init_factor=init_factor,
                frac_site=frac_site,
                est=est, rel_err=rel, lam_tau=lam_tau, alpha=alpha, field_rel_L2=field, history=hist)




def job_list():
    """The study: an N_d x noise grid started 10 % off the truth, a basin-of-attraction test, and the
    identifiability test with the stimulus amplitude unknown."""
    f10 = (1.1, 1 / 1.1, 1.1)
    jobs = [dict(tag='grid', n_d=n_d, sigma=s, init_factor=f10) for n_d in (100, 400, 1600) for s in (0.0, 0.01, 0.05)]
    jobs += [dict(tag='basin', n_d=400, sigma=0.01, init_factor=(f, 1 / f, f)) for f in (1.0, 1.25, 1.5, 2.0)]
    jobs += [dict(tag='ident', n_d=400, sigma=0.01, init_factor=f10, known_current=False)]
    return jobs


def run_job(i, iters=3000):
    j = dict(job_list()[i]); tag = j.pop('tag')
    r = train(iters=iters, phys_lr=1e-2, **j); r['tag'] = tag; r['job'] = i
    os.makedirs('results/pinn_runs', exist_ok=True)
    with open(f'results/pinn_runs/job{i:02d}.json', 'w') as f:
        json.dump(r, f, indent=1, default=float)
    e = r['rel_err']; lt = r['lam_tau']
    print(f"job {i:2d} {tag:<5} N_d={r['n_d']:<5} noise={r['sigma']:.0%} init={r['init_factor'][0]:.2f} "
          f"knownI={r['known_current']}: rm {e['rm']:+.3f} ra {e['ra']:+.3f} cm {e['cm']:+.3f} | "
          f"lambda {lt['lam_rel']:+.3f} tau {lt['tau_rel']:+.3f} | field {r['field_rel_L2']:.3f}", flush=True)


def make_fig5(runs, path='figures/fig5_pinn.png'):
    import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
    fig, ax = plt.subplots(1, 2, figsize=(11, 4.2))
    grid = [r for r in runs if r['tag'] == 'grid']
    for sigma, col in zip((0.0, 0.01, 0.05), ('C0', 'C1', 'C2')):
        rr = sorted([r for r in grid if r['sigma'] == sigma], key=lambda r: r['n_d'])
        nd = [r['n_d'] for r in rr]
        ax[0].semilogx(nd, [abs(r['lam_tau']['tau_rel']) * 100 for r in rr], 'o-', color=col, label=f'$\\tau$, noise {sigma:.0%}')
        ax[0].semilogx(nd, [abs(r['rel_err']['ra']) * 100 for r in rr], 's--', color=col, label=f'$r_a$, noise {sigma:.0%}')
    ax[0].axhline(10, color='gray', ls=':', lw=1)
    ax[0].set_xlabel('number of samples $N_d$'); ax[0].set_ylabel('|relative error| (%)')
    ax[0].set_title('(a) start 10 % off: error in $\\tau$ and $r_a$'); ax[0].grid(True, which='both', alpha=0.3)
    ax[0].legend(fontsize=7, ncol=2)
    basin = sorted([r for r in runs if r['tag'] == 'basin'], key=lambda r: r['init_factor'][0])
    f0 = [r['init_factor'][0] for r in basin]
    for key, mk, lab in (('rm', 'o', '$r_m$'), ('ra', 's', '$r_a$'), ('cm', 'd', '$c_m$')):
        ax[1].plot(f0, [1 + r['rel_err'][key] for r in basin], mk + '-', label=lab)
    ax[1].plot(f0, [1 + r['lam_tau']['tau_rel'] for r in basin], '^-', label='$\\tau$')
    ax[1].axhline(1, color='gray', ls='--', lw=1)
    ax[1].plot(f0, [1 / f for f in f0], color='gray', ls=':', lw=1, label='$r_a$ if it stayed at its start')
    ax[1].set_xlabel('initial factor $f$ ($D, a$ times $f$; $k$ divided by $f$)'); ax[1].set_ylabel('estimate / true')
    ax[1].set_title('(b) basin of attraction ($N_d$=400, noise 1 %)'); ax[1].legend(fontsize=7); ax[1].grid(True, alpha=0.3)
    plt.tight_layout(); os.makedirs(os.path.dirname(path), exist_ok=True); fig.savefig(path, dpi=200); plt.close(fig)


if __name__ == '__main__':
    os.makedirs('results', exist_ok=True)
    if '--quick' in sys.argv:
        r = train(400, 0.01, log=True)
        print({k: round(v, 4) for k, v in r['rel_err'].items()}, 'field', round(r['field_rel_L2'], 4)); sys.exit()
    if '--job' in sys.argv:                       # run one job (used to run several processes in parallel)
        torch.set_num_threads(int(os.environ.get('PINN_THREADS', os.cpu_count())))
        run_job(int(sys.argv[sys.argv.index('--job') + 1])); sys.exit()
    if '--merge' not in sys.argv:                 # serial run of the whole study
        torch.set_num_threads(os.cpu_count())
        for i in range(len(job_list())):
            run_job(i)
    runs = []
    for i in range(len(job_list())):
        with open(f'results/pinn_runs/job{i:02d}.json') as f:
            runs.append(json.load(f))
    with open('results/pinn_results.json', 'w') as f:
        json.dump(runs, f, indent=1, default=float)
    make_fig5(runs)
    print('wrote results/pinn_results.json and figures/fig5_pinn.png')
