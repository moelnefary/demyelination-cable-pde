"""Baseline for the PINN study: classical least-squares fit of (rm, ra, cm) with the FD solver as forward model.

Same problem and samples as pinn.py (uniform cable, L = 1 mm, T = 1 ms, Hann pulse at x = 0, N_d random samples with
noise sigma*U0). The FD solution on a coarser grid (h = 2 um, dt = 2 us) is interpolated to the sample points and
scipy.optimize.least_squares (trust region) adjusts log(rm, ra, cm), optionally also log(alpha) (unknown stimulus
amplitude). Usage: py -3.13 fd_fit.py  -> results/fd_fit.json
"""
import json, time
import numpy as np
from scipy.optimize import least_squares
from scipy.interpolate import RegularGridInterpolator
import myelinex_core as mc
import pinn

H, DT = 2.0, 0.002


def forward(rm, ra, cm, alpha, xi, ti):
    n = int(round(pinn.L_UM / H))
    K, G, C = mc.vc_system(np.full(n, rm), np.full(n, cm), ra, H)
    t, U = mc.CNStepper(K, G, C, DT).hann_response(pinn.T_MS, 0, alpha * mc.P0['Ip'], np.arange(n + 1))
    return RegularGridInterpolator((t, np.arange(n + 1) * H), U)(np.c_[ti, xi])


def fit(n_d, sigma, init, known_current=True, seed=0):
    rng = np.random.default_rng(seed)
    xi, ti, ui = pinn.sample(n_d, sigma, rng)
    T = pinn.TRUE
    p0 = np.log([T['rm'] / init, T['ra'] / init, T['cm'] * init] + ([1.0] if not known_current else []))
    def res(p):
        a = np.exp(p[3]) if len(p) > 3 else 1.0
        return (forward(*np.exp(p[:3]), a, xi, ti) - ui) / pinn.U0
    t0 = time.time()
    s = least_squares(res, p0, x_scale=1.0, diff_step=1e-4)
    rm, ra, cm = np.exp(s.x[:3])
    rel = dict(rm=rm / T['rm'] - 1, ra=ra / T['ra'] - 1, cm=cm / T['cm'] - 1)
    lam = np.sqrt(rm / ra) / np.sqrt(T['rm'] / T['ra']) - 1; tau = rm * cm / (T['rm'] * T['cm']) - 1
    return dict(n_d=n_d, sigma=sigma, init=init, known_current=known_current, rel_err=rel, lam_rel=lam, tau_rel=tau,
                nfev=int(s.nfev), seconds=time.time() - t0)


if __name__ == '__main__':
    out = []
    for args in [(400, 0.01, 2.0), (100, 0.05, 2.0), (1600, 0.05, 2.0), (400, 0.01, 0.5)]:
        out.append(fit(*args))
    out.append(fit(400, 0.01, 2.0, known_current=False))
    for r in out:
        e = r['rel_err']
        print(f"N_d={r['n_d']:5d} noise={r['sigma']:.0%} start x{r['init']} knownI={r['known_current']}: "
              f"rm {e['rm']:+.4f} ra {e['ra']:+.4f} cm {e['cm']:+.4f} | lambda {r['lam_rel']:+.4f} tau {r['tau_rel']:+.4f} "
              f"({r['nfev']} FD solves, {r['seconds']:.0f}s)", flush=True)
    with open('results/fd_fit.json', 'w') as f:
        json.dump(out, f, indent=1, default=float)
