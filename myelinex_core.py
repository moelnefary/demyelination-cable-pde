"""Myelinex core model: passive piecewise cable, vertex-centred FD (paper Eq. 9), analytic references,
and the threshold relay. Shared by results_notebook.ipynb, neuron_check.py, pinn.py and active_nodes.py.

Internal units: x in um, t in ms, u in mV, current in pA.
"""
import numpy as np
import scipy.sparse as sp
from scipy.sparse.linalg import splu
from scipy.optimize import brentq

# Published constants [5], [2], [8]
RHO_AX     = 110.0      # axoplasmic resistivity, Ω·cm
K1         = 3.6e-12    # F/cm      c_m^my = k1 / ln(1/g)
K2         = 130e6      # Ω·cm      r_m^my = k2 ln(1/g)
TAU_NODE   = 33e-6      # s
LAM_NODE_1 = 38.9       # µm at d = 1 µm, λ_n ∝ sqrt(d)
L_NODE     = 1.0        # node length, µm
J_STIM     = 50.0       # peak nodal current density, pA/µm²
T_PULSE    = 0.1        # ms
THETA      = 20.0       # firing threshold, mV above rest
N_NODES    = 19         # nodes numbered 0..18; node 0 is stimulated at t = 0

# Relay discretisation used for all relay results (h = 0.5 µm, Δt = 0.5 µs, window 1 ms).
# A 0.7 ms window is too short: with a lesion, the last nodes fire after 0.7 ms and would be counted as blocked.
H_RELAY, DT_RELAY, T_RELAY = 0.5, 0.0005, 1.0

def cable_params(d=1.0, g_ratio=0.6, rm_scale=1.0, ra_scale=1.0):
    """Per-unit-length parameters for axon diameter d (µm). rm_scale / ra_scale scale the whole axon (Table VIII)."""
    ra0    = 4.0 * RHO_AX / (np.pi * (d * 1e-4)**2)            # Ω/cm
    lam_n  = LAM_NODE_1 * np.sqrt(d) * 1e-4                    # cm
    rm_bare = lam_n**2 * ra0                                   # Ω·cm  (∝ 1/d)
    cm_bare = TAU_NODE / rm_bare                               # F/cm  (∝ d)
    p = dict(d=d, ra=ra0 * ra_scale,
             rm_my=K2 * np.log(1 / g_ratio) * rm_scale, cm_my=K1 / np.log(1 / g_ratio),
             rm_bare=rm_bare * rm_scale, cm_bare=cm_bare,
             l_int=100.0 * d, Ip=J_STIM * np.pi * d * L_NODE, g=g_ratio)
    return p

def lesion_rc(p, s, mode='linear'):
    """Lesion membrane for severity s in [0, 1]; ra is unchanged in both modes, s = 0 is myelinated, s = 1 bare.

    'linear'  (paper Eq. 3): linear interpolation of rm and cm between myelinated and bare values.
    'thinning' (sensitivity analysis): s is the fraction of myelin *thickness* lost. The sheath is in series
              with the axolemma; its resistance and capacitance per length follow the Goldman-Albus forms
              k2 ln(1/g_s) and k1 / ln(1/g_s) with the thinned g-ratio g_s = d / (d + (1-s)(D-d)), D = d/g,
              scaled so that s = 0 reproduces the Table I internode exactly. cm then rises ~1.8x at s = 0.5
              instead of ~11x, as layer-by-layer thinning implies.
    """
    # Bare-axolemma endpoints of the lesion. Optional keys rm_les_bare / cm_les_bare change the lesion's
    # endpoints only (sensitivity runs); by default they equal the node membrane rm_bare / cm_bare.
    rb, cb = p.get('rm_les_bare', p['rm_bare']), p.get('cm_les_bare', p['cm_bare'])
    if mode == 'linear':
        return (1 - s) * p['rm_my'] + s * rb, (1 - s) * p['cm_my'] + s * cb
    if mode == 'thinning':
        if s >= 1.0:
            return rb, cb
        g0 = p['g']; gs = 1.0 / (1.0 + (1 - s) * (1 / g0 - 1))
        f = np.log(1 / gs) / np.log(1 / g0)                    # sheath "strength" relative to intact
        rm_sheath = (p['rm_my'] - rb) * f
        inv_cm_sheath = (1 / p['cm_my'] - 1 / cb) * f
        return rm_sheath + rb, 1.0 / (inv_cm_sheath + 1 / cb)
    raise ValueError(mode)

a_of = lambda ra: 1e13 / ra      # µm²/ms·(per c)   axial conductance
g_of = lambda rm: 1e5 / rm       # leak
c_of = lambda cm: cm * 1e8       # capacitance
lam_um = lambda rm, ra: np.sqrt(rm / ra) * 1e4

P0 = cable_params()


def vc_system(cell_rm, cell_cm, ra, h):
    """Cells → vertices. Returns K (axial stiffness), G (leak), C (capacitance) with C u' = -(K + G) u + b."""
    gc, cc = g_of(np.asarray(cell_rm)), c_of(np.asarray(cell_cm))
    N = len(gc) + 1
    G = np.zeros(N); C = np.zeros(N)
    G[:-1] += gc * h / 2; G[1:] += gc * h / 2
    C[:-1] += cc * h / 2; C[1:] += cc * h / 2
    k = np.full(N - 1, a_of(ra) / h)
    main = np.zeros(N); main[:-1] += k; main[1:] += k
    K = sp.diags([-k, main, -k], [-1, 0, 1], format='csc')
    return K, G, C


def steady_fd(cell_rm, cell_cm, ra, h, I0, src=0):
    K, G, C = vc_system(cell_rm, cell_cm, ra, h)
    b = np.zeros(K.shape[0]); b[src] = I0
    return splu((K + sp.diags(G)).tocsc()).solve(b)


class CNStepper:
    """Crank–Nicolson with Rannacher start-up; LU factored once per θ."""
    def __init__(self, K, G, C, dt):
        N = K.shape[0]
        A = -(sp.diags(1 / C) @ (K + sp.diags(G)))
        Id = sp.identity(N, format='csc')
        self.C, self.dt = C, dt
        self.fac = {th: splu((Id - th * dt * A).tocsc()) for th in (0.5, 1.0)}
        self.opr = {th: (Id + (1 - th) * dt * A).tocsr() for th in (0.5, 1.0)}

    def hann_response(self, T, src, Ip, rec, n_be=4):
        """Response at vertices `rec` to a Hann pulse of peak Ip (pA) injected at vertex `src`."""
        dt = self.dt; n = int(round(T / dt)); n_p = int(round(T_PULSE / dt))
        u = np.zeros(len(self.C)); tr = np.zeros((n + 1, len(rec)))
        for k in range(n):
            th = 1.0 if (k < n_be or n_p <= k < n_p + n_be) else 0.5
            b = self.opr[th] @ u
            if k < n_p:
                b[src] += dt * Ip * np.sin(np.pi * (k + 0.5) * dt / T_PULSE)**2 / self.C[src]
            u = self.fac[th].solve(b)
            tr[k + 1] = u[rec]
        return np.arange(n + 1) * dt, tr


def uniform_sealed_steady(x, I0, rm, ra, L):
    """Paper Eq. (5)."""
    lam = lam_um(rm, ra)
    return I0 * ra * lam * 1e-13 * np.cosh((L - x) / lam) / np.sinh(L / lam)


def transfer_matrix_steady(lengths, lams, ra, I0):
    """Piecewise sealed cable: propagate (u, u') from the sealed far end, scale by u'(0) = -ra I0."""
    n = len(lengths); U = np.zeros(n + 1); Up = np.zeros(n + 1); U[n] = 1.0
    for j in range(n - 1, -1, -1):
        c, s = np.cosh(lengths[j] / lams[j]), np.sinh(lengths[j] / lams[j])
        U[j]  =  U[j+1] * c - Up[j+1] * lams[j] * s
        Up[j] = -U[j+1] * s / lams[j] + Up[j+1] * c
    scale = -ra * I0 * 1e-13 / Up[0]
    edges = np.concatenate([[0], np.cumsum(lengths)])
    def u_eval(x):
        x = np.atleast_1d(np.asarray(x, float))
        j = np.clip(np.searchsorted(edges, x, side='right') - 1, 0, n - 1)
        y = edges[j + 1] - x; lam = np.asarray(lams)[j]
        return scale * (U[j + 1] * np.cosh(y / lam) - Up[j + 1] * lam * np.sinh(y / lam))
    return u_eval, edges


def hann_modal(omega, t):
    """∫ e^{-ω(t-τ)} sin²(πτ/Tp) dτ (closed form of Eq. 7), continued as free decay for t > Tp."""
    W = 2 * np.pi / T_PULSE
    def f(tt):
        return 0.5 * ((1 - np.exp(-omega * tt)) / omega
                      - (omega * np.cos(W * tt) + W * np.sin(W * tt) - omega * np.exp(-omega * tt)) / (omega**2 + W**2))
    t = np.asarray(t, float)[:, None]
    with np.errstate(over='ignore'):
        return np.where(t <= T_PULSE, f(np.minimum(t, T_PULSE)), f(T_PULSE) * np.exp(-omega * (t - T_PULSE)))


def eigen_transient(lengths, rms, cms, ra, Ip, x, t, n_modes=400):
    """Paper Eq. (8): piecewise eigenfunction expansion for injection at x = 0 (sealed ends)."""
    a = a_of(ra); gs = g_of(np.asarray(rms)); cs = c_of(np.asarray(cms))
    edges = np.concatenate([[0], np.cumsum(lengths)])
    @np.errstate(over='ignore', invalid='ignore')
    def shoot(om):                                   # φ(0) = 1, φ'(0) = 0, propagated to x = L
        om = np.atleast_1d(om); ph = np.ones_like(om); dph = np.zeros_like(om)
        for L, g, c in zip(lengths, gs, cs):
            kap2 = (g - om * c) / a
            k = np.sqrt(np.abs(kap2)); kl = k * L
            trig = kap2 < 0
            co = np.where(trig, np.cos(kl), np.cosh(kl))
            si = np.where(trig, np.sin(kl), np.sinh(kl))
            ksafe = np.where(k == 0, 1.0, k)
            ph, dph = (ph * co + dph * np.where(k == 0, L, si / ksafe),
                       ph * np.where(trig, -k * si, k * si) + dph * co)
        return dph
    om_max = (gs.max() + a * (np.pi * (n_modes + 20) / edges[-1])**2 / 1.0) / cs.min()
    om0 = (gs / cs).min() * 0.999
    z = np.linspace(np.sqrt(om0), np.sqrt(om_max), 400_000); f = shoot(z**2)
    roots = [brentq(lambda w: shoot(w)[0], z[i]**2, z[i+1]**2, xtol=1e-14, rtol=1e-14)
             for i in np.where(np.sign(f[:-1]) != np.sign(f[1:]))[0][:n_modes]]
    x = np.asarray(x, float)
    seg_of_x = np.clip(np.searchsorted(edges, x, side='right') - 1, 0, len(lengths) - 1)
    u = np.zeros((len(t), len(x)))
    for om in roots:
        # In each segment φ = A·C(ky) + (B/k)·S(ky); evaluate at x and integrate c φ² exactly.
        phi_x = np.zeros_like(x); Nn = 0.0; A, B = 1.0, 0.0
        for j, (L, g, c) in enumerate(zip(lengths, gs, cs)):
            kap2 = (g - om * c) / a; k = np.sqrt(abs(kap2)); Bk = B / k
            if kap2 < 0:
                Cf, Sf, sgn = np.cos, np.sin, -1.0
                I_cc = L / 2 + np.sin(2 * k * L) / (4 * k); I_ss = L / 2 - np.sin(2 * k * L) / (4 * k)
                I_cs = np.sin(k * L)**2 / (2 * k)
            else:
                Cf, Sf, sgn = np.cosh, np.sinh, 1.0
                I_cc = L / 2 + np.sinh(2 * k * L) / (4 * k); I_ss = np.sinh(2 * k * L) / (4 * k) - L / 2
                I_cs = np.sinh(k * L)**2 / (2 * k)
            m = seg_of_x == j; y = x[m] - edges[j]
            phi_x[m] = A * Cf(k * y) + Bk * Sf(k * y)
            Nn += c * (A**2 * I_cc + Bk**2 * I_ss + 2 * A * Bk * I_cs)
            A, B = A * Cf(k * L) + Bk * Sf(k * L), sgn * A * k * Sf(k * L) + B * Cf(k * L)
        u += np.outer(Ip * hann_modal(om, t)[:, 0] / Nn, phi_x)      # φ_n(0) = 1
    return u, len(roots)


def build_chain(p, s=0.0, j_les=8, m_les=2, h=H_RELAY, mode='linear'):
    cell_rm, cell_cm, node_v = [], [], []
    nc, ic = int(round(L_NODE / h)), int(round(p['l_int'] / h))
    rm_s, cm_s = lesion_rc(p, s, mode)
    for k in range(N_NODES):
        node_v.append(len(cell_rm) + nc // 2)                # node-centre vertex
        cell_rm += [p['rm_bare']] * nc; cell_cm += [p['cm_bare']] * nc
        if k < N_NODES - 1:
            les = j_les <= k < j_les + m_les
            cell_rm += [rm_s if les else p['rm_my']] * ic
            cell_cm += [cm_s if les else p['cm_my']] * ic
    return np.array(cell_rm), np.array(cell_cm), np.array(node_v)


def run_relay(s, j_les=8, m_les=2, p=P0, h=H_RELAY, dt=DT_RELAY, T=T_RELAY, mode='linear'):
    """Returns firing times in ms (None = never fires) and safety factors for nodes 0..18."""
    cell_rm, cell_cm, node_v = build_chain(p, s, j_les, m_les, h, mode)
    st = CNStepper(*vc_system(cell_rm, cell_cm, p['ra'], h), dt)
    return relay_superpose(lambda i: st.hann_response(T, node_v[i], p['Ip'], node_v)[1].T,
                           int(round(T / dt)), dt)


def relay_superpose(response, n, dt):
    """Sequential threshold relay on a linear cable. response(i) -> array (N_NODES, n+1): the voltage at every
    node for a Hann pulse fired by node i at t = 0 (computed lazily, cached). Node 0 fires at t = 0; a fired
    node's pulse starts on the first time step at or after its threshold crossing."""
    cache = {}
    def resp(i):
        if i not in cache:
            cache[i] = response(i)
        return cache[i]
    ft = [None] * N_NODES; SF = np.full(N_NODES, np.nan); ft[0] = 0.0; fired = [0]
    for q in range(1, N_NODES):
        drive = np.zeros(n + 1)
        for i in fired:
            ki = int(np.ceil(ft[i] / dt - 1e-9))
            drive[ki:] += resp(i)[q, :n + 1 - ki]
        SF[q] = drive.max() / THETA
        if SF[q] >= 1.0:
            idx = int(np.argmax(drive >= THETA))
            ft[q] = (idx - 1 + (THETA - drive[idx - 1]) / (drive[idx] - drive[idx - 1])) * dt
            fired.append(q)
    return ft, SF


def first_failed(ft):
    return next((n for n, t in enumerate(ft) if t is None), None)


def span_delay(ft, j_les, m_les):
    a, b = ft[j_les], ft[j_les + m_les]
    return None if a is None or b is None else (b - a) * 1e3    # µs


def lambda_eff(s, j_les=8, m_les=2, p=P0, h=H_RELAY, mode='linear'):
    """DC current at the centre of internode j, ln u fitted linearly over the half internode (adapted from [6],
    which fits a negative exponential to the attenuation over half a myelinated segment)."""
    cell_rm, cell_cm, node_v = build_chain(p, s, j_les, m_les, h, mode)
    K, G, C = vc_system(cell_rm, cell_cm, p['ra'], h)
    v0 = node_v[j_les] + int(round((L_NODE / 2 + p['l_int'] / 2) / h))
    b = np.zeros(K.shape[0]); b[v0] = 100.0
    u = splu((K + sp.diags(G)).tocsc()).solve(b)
    nv = int(round(p['l_int'] / 2 / h))
    x = np.arange(nv + 1) * h
    slope = np.polyfit(x, np.log(u[v0:v0 + nv + 1]), 1)[0]
    return -1.0 / slope



def critical_severity(j_les, m_les, n_iter=9, run=None, **kw):
    """Bisection on s in [0, 1] for the smallest s at which any node fails. run(s, j, m, **kw) -> first failed node
    or None; defaults to the passive relay. Returns the bracket (lo, hi), width 1/2^n_iter."""
    if run is None:
        run = lambda s, j, m, **k: first_failed(run_relay(s, j, m, **k)[0])
    lo, hi = 0.0, 1.0
    if run(hi, j_les, m_les, **kw) is None:
        return hi, np.inf                                    # never blocks
    for _ in range(n_iter):
        mid = 0.5 * (lo + hi)
        if run(mid, j_les, m_les, **kw) is None: lo = mid
        else: hi = mid
    return lo, hi
