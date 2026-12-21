"""Active-node extension: Frankenhaeuser-Huxley (1964) nodes of Ranvier [9] in the same vertex-centred cable.

The threshold relay of the passive study is replaced by FH membrane at every node; internodes (and the lesion)
stay passive, as in Shneider & Pekker [8]. Equations and constants are those printed in [9] (Table 1 and the
"standard data"): GHK currents I_Na = P_Na h m^2 G(Na), I_p = P_p p^2 G(Na), I_K = P_K n^2 G(K), leak
g_L (V - V_L); V is measured from rest (E_r = -70 mV); C_m = 2 uF/cm^2. [9] does not state the temperature used
in RT/F; 20 C is assumed here (the temperature of its recorded potentials), with no Q10.

Time stepping: IMEX — Crank-Nicolson for the linear cable (backward Euler for the first steps), ionic current
explicit at the old time level, gates by exponential Euler. Firing time of a node: first upward crossing of
+50 mV at the node centre (linear interpolation); a node that never crosses has failed.

Usage: py -3.13 active_nodes.py  -> results/active_results.json, figures/fig6_active.png
"""
import json, os, sys, time
import numpy as np
import scipy.sparse as sp
from scipy.sparse.linalg import splu
import myelinex_core as mc

# ---- FH 1964 constants [9] ----
F, R, TEMP = 96485.33212, 8.314462618, 293.15
NA_O, NA_I, K_O, K_I = 114.5, 13.74, 2.5, 120.0          # mM
P_NA, P_P, P_K = 8e-3, 0.54e-3, 1.2e-3                   # cm/s
G_L, V_L, CM_FH, E_R = 30.3, 0.026, 2.0, -70.0           # mS/cm^2, mV, uF/cm^2, mV
V_FIRE = 50.0                                            # mV, firing-time criterion

def _lin(A, B, C, V, sign):
    """A (sign*(V - B)) / (1 - exp(sign*(B - V)/C)) with the removable singularity handled."""
    z = sign * (V - B)
    small = np.abs(z) < 1e-6
    zs = np.where(small, 1.0, z)
    return np.where(small, A * C, A * zs / (1 - np.exp(-zs / C)))

def rates(V):
    ah = _lin(0.1, -10.0, 6.0, V, -1)
    bh = 4.5 / (1 + np.exp((45.0 - V) / 10.0))
    am = _lin(0.36, 22.0, 3.0, V, +1);  bm = _lin(0.4, 13.0, 20.0, V, -1)
    ap = _lin(0.006, 40.0, 10.0, V, +1); bp = _lin(0.09, -25.0, 20.0, V, -1)
    an = _lin(0.02, 35.0, 10.0, V, +1);  bn = _lin(0.05, 10.0, 10.0, V, -1)
    return (ah, bh), (am, bm), (ap, bp), (an, bn)

def ghk(P, E_mV, c_o, c_i):
    """GHK current density (mA/cm^2) for permeability P (cm/s), absolute potential E (mV), concentrations mM."""
    E = E_mV * 1e-3; xi = E * F / (R * TEMP)
    xs = np.where(np.abs(xi) < 1e-9, 1e-9, xi)
    return P * xs * F * (c_o - c_i * np.exp(xs)) / (1 - np.exp(xs)) * 1e-6 * 1e3

def ionic(V, h, m, p, n):
    E = V + E_R
    i_na = ghk(P_NA, E, NA_O, NA_I) * h * m**2
    i_p = ghk(P_P, E, NA_O, NA_I) * p**2
    i_k = ghk(P_K, E, K_O, K_I) * n**2
    i_l = G_L * (V - V_L) * 1e-3
    return i_na + i_p + i_k + i_l                          # mA/cm^2, outward positive

def gate_inf0():
    return [a / (a + b) for a, b in rates(np.array(0.0))]

def gates_step(V, g, dt):
    out = []
    for x, (a, b) in zip(g, rates(V)):
        tau = 1 / (a + b); xinf = a * tau
        out.append(xinf + (x - xinf) * np.exp(-dt / tau))
    return out

# ---- 1. space-clamped membrane action potential (FH Figs. 1, 7-8) ----
def membrane_ap(cm=CM_FH, p_na=P_NA, i_stim=1.0, t_stim=0.12, dt=1e-4, T=1.5):
    """RK4 on (V, h, m, p, n). Returns peak (mV) and maximum rate of rise (V/s)."""
    global P_NA
    old, P_NA = P_NA, p_na
    def f(y, t):
        V, h, m, p, n = y
        (ah, bh), (am, bm), (ap, bp), (an, bn) = rates(V)
        I = (i_stim if t < t_stim else 0.0) - ionic(V, h, m, p, n)
        return np.array([1000 * I / cm, ah*(1-h) - bh*h, am*(1-m) - bm*m, ap*(1-p) - bp*p, an*(1-n) - bn*n])
    y = np.array([0.0] + gate_inf0()); t = 0.0; Vs = [0.0]; dV = []
    for _ in range(int(T / dt)):
        k1 = f(y, t); k2 = f(y + dt/2*k1, t + dt/2); k3 = f(y + dt/2*k2, t + dt/2); k4 = f(y + dt*k3, t + dt)
        y = y + dt/6*(k1 + 2*k2 + 2*k3 + k4); t += dt; Vs.append(y[0]); dV.append(k1[0])
    P_NA = old
    Vs = np.array(Vs)
    return dict(peak_mV=float(Vs.max()), max_rate_V_per_s=float(max(dV)), t_peak_ms=float(np.argmax(Vs) * dt))

# ---- 2. FH nodes in the vertex-centred cable ----
STIM_PA = 500.0   # initiating Hann pulse at node 0. With the passive study's 157 pA the loaded FH node reaches only
                  # ~25 mV and does not fire; 500 pA fires it without overshoot (peak 112 mV). Downstream nodes are
                  # driven only by their own FH currents.

def run_active(s=0.0, j_les=8, m_les=2, p=mc.P0, h=0.5, dt=0.0005, T=1.5, mode='linear', stim_pA=STIM_PA):
    d_cm = p['d'] * 1e-4
    nc, ic = int(round(mc.L_NODE / h)), int(round(p['l_int'] / h))
    rm_s, cm_s = mc.lesion_rc(p, s, mode)
    cm_fh_len = CM_FH * 1e-6 * np.pi * d_cm                 # F/cm
    cell_rm, cell_cm, active, node_v = [], [], [], []
    for k in range(mc.N_NODES):
        node_v.append(len(cell_rm) + nc // 2)
        cell_rm += [1e30] * nc; cell_cm += [cm_fh_len] * nc; active += [True] * nc     # leak is inside FH
        if k < mc.N_NODES - 1:
            les = j_les <= k < j_les + m_les
            cell_rm += [rm_s if les else p['rm_my']] * ic
            cell_cm += [cm_s if les else p['cm_my']] * ic; active += [False] * ic
    cell_rm, cell_cm, active = np.array(cell_rm), np.array(cell_cm), np.array(active)
    K, G, C = mc.vc_system(cell_rm, cell_cm, p['ra'], h)
    N = len(C)
    # membrane area (cm^2) of active membrane lumped on each vertex
    area = np.zeros(N); a_half = np.pi * d_cm * (h / 2) * 1e-4
    area[:-1] += active * a_half; area[1:] += active * a_half
    av = np.where(area > 0)[0]; A_av = area[av]
    Amat = -(sp.diags(1 / C) @ (K + sp.diags(G)))
    Id = sp.identity(N, format='csc')
    fac = {th: splu((Id - th * dt * Amat).tocsc()) for th in (0.5, 1.0)}
    opr = {th: (Id + (1 - th) * dt * Amat).tocsr() for th in (0.5, 1.0)}
    g = [np.full(len(av), x) for x in gate_inf0()]
    u = np.zeros(N); n = int(round(T / dt)); n_p = int(round(mc.T_PULSE / dt))
    Ip = p['Ip'] if stim_pA is None else stim_pA
    rec = np.zeros((n + 1, mc.N_NODES)); src = node_v[0]
    for k in range(n):
        th = 1.0 if k < 4 else 0.5
        b = opr[th] @ u
        I_ion = ionic(u[av], *g) * A_av * 1e9                # pA
        b[av] -= dt * I_ion / C[av]
        if k < n_p:
            b[src] += dt * Ip * np.sin(np.pi * (k + 0.5) * dt / mc.T_PULSE)**2 / C[src]
        g = gates_step(u[av], g, dt)
        u = fac[th].solve(b)
        rec[k + 1] = u[node_v]
    t = np.arange(n + 1) * dt
    ft = []
    for q in range(mc.N_NODES):
        v = rec[:, q]; i = np.argmax(v >= V_FIRE)
        ft.append(None if v[i] < V_FIRE else float(t[i-1] + (V_FIRE - v[i-1]) / (v[i] - v[i-1]) * dt))
    return dict(ft=ft, peak=rec.max(axis=0), t=t, rec=rec)

def first_failed(ft):
    return next((q for q, x in enumerate(ft) if x is None), None)

def cv_mid(ft, p=mc.P0, a=3, b=7):
    """Conduction velocity (m/s) between healthy nodes a and b (um/us = m/s)."""
    return (b - a) * (mc.L_NODE + p['l_int']) / ((ft[b] - ft[a]) * 1e3)

if __name__ == '__main__':
    t0 = time.time(); out = {}
    print('Membrane AP (space-clamped), FH 1964 reference values in brackets:')
    std = membrane_ap(); cap = membrane_ap(cm=4.0, t_stim=0.16); std16 = membrane_ap(t_stim=0.16); na = membrane_ap(p_na=4e-3)
    print(f"  standard      peak {std['peak_mV']:.1f} [114.6] mV, max rate {std['max_rate_V_per_s']:.0f} [1904] V/s")
    print(f"  Cm 2->4 uF/cm2 (0.16 ms stim) peak {cap['peak_mV']:.1f} [113.9] vs {std16['peak_mV']:.1f} [114.6]; "
          f"max rate {cap['max_rate_V_per_s']:.0f} [1483] V/s")
    print(f"  P_Na halved   peak {na['peak_mV']:.1f} [106.6] mV, max rate {na['max_rate_V_per_s']:.0f} [1264] V/s")
    out['membrane'] = dict(standard=std, cm_doubled=cap, standard_016=std16, pna_halved=na)

    print('\nCable with FH nodes: convergence (healthy, t at node 10 and mid-chain CV)')
    conv = []
    for h_, dt_ in ((1.0, 0.001), (0.5, 0.0005), (0.25, 0.00025)):
        r = run_active(0.0, h=h_, dt=dt_); conv.append((h_, dt_, r['ft'][10], cv_mid(r['ft'])))
        print(f"  h={h_} um dt={dt_*1e3:.2f} us: t10={r['ft'][10]*1e3:.2f} us, CV={conv[-1][3]:.2f} m/s, peak node 10 {r['peak'][10]:.1f} mV")
    out['convergence'] = conv

    for mode in ('linear', 'thinning'):
        print(f'\nSeverity sweep with FH nodes (m=2, j=8), lesion mode = {mode}:')
        rows = []
        for s in (0.0, 0.02, 0.05, 0.1, 0.2, 0.3, 0.5, 0.7, 0.9, 0.95, 0.99, 1.0):
            r = run_active(s, mode=mode); ft = r['ft']; ff = first_failed(ft)
            span = None if ft[8] is None or ft[10] is None else (ft[10] - ft[8]) * 1e3
            rows.append(dict(s=s, first_failed=ff, span_us=span, peak8=float(r['peak'][8]), peak10=float(r['peak'][10])))
            print(f"  s={s:4.2f}  failed={str(ff):>4}  span8-10={'%.1f' % span if span else '  -- '} us  "
                  f"peak V8={r['peak'][8]:.1f} V10={r['peak'][10]:.1f} mV")
        out[f'sweep_{mode}'] = rows

    print('\nCritical severity vs lesion length (j=8): active FH nodes and passive relay, both lesion modes')
    run_act = lambda s, j, m, mode: first_failed(run_active(s, j, m, mode=mode)['ft'])
    sc = {}
    for mode in ('linear', 'thinning'):
        for m_les in (1, 2, 3, 4):
            a_lo, a_hi = mc.critical_severity(8, m_les, run=run_act, mode=mode)
            p_lo, p_hi = mc.critical_severity(8, m_les, mode=mode)
            sc[f'{mode}_m{m_les}'] = dict(active=(a_lo, a_hi), passive=(p_lo, p_hi))
            fmt = lambda lo, hi: 'no block' if np.isinf(hi) else f'{(lo+hi)/2:.4f} [{lo:.4f},{hi:.4f}]'
            print(f"  {mode:<9} m={m_les}: active s_c {fmt(a_lo, a_hi):<26} passive s_c {fmt(p_lo, p_hi)}  [{time.time()-t0:.0f}s]",
                  flush=True)
    out['s_c'] = sc
    os.makedirs('results', exist_ok=True)
    with open('results/active_results.json', 'w') as f:
        json.dump(out, f, indent=1, default=lambda o: None if o is None else (float(o) if np.isscalar(o) else str(o)))

    # figure: membrane AP, healthy propagation, s_c comparison
    import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
    fig, ax = plt.subplots(1, 3, figsize=(15, 4.2))
    r0 = run_active(0.0); r1 = run_active(0.1)
    for q in (0, 4, 8, 10, 14, 18):
        ax[0].plot(r0['t'], r0['rec'][:, q], lw=1.2, label=f'node {q}')
    ax[0].set_xlabel('t (ms)'); ax[0].set_ylabel('u (mV)'); ax[0].set_title('(a) FH nodes, healthy axon'); ax[0].legend(fontsize=7)
    ax[0].grid(True, alpha=0.3); ax[0].set_xlim(0, 1.0)
    for rr, lab, c in ((r0, 's=0', 'k'), (r1, 's=0.1 (linear)', 'C3')):
        ax[1].plot(range(mc.N_NODES), [x * 1e3 if x is not None else np.nan for x in rr['ft']], 'o-', color=c, ms=4, label=lab)
    ax[1].axvspan(8, 10, alpha=0.12, color='gray'); ax[1].set_xlabel('node'); ax[1].set_ylabel('firing time (us)')
    ax[1].set_title('(b) Active propagation across lesion (m=2, j=8)'); ax[1].legend(); ax[1].grid(True, alpha=0.3)
    ms = [1, 2, 3, 4]
    for mode, mk in (('linear', 'o'), ('thinning', 's')):
        for kind, ls in (('active', '-'), ('passive', '--')):
            vals = [np.mean(sc[f'{mode}_m{m}'][kind]) if np.isfinite(sc[f'{mode}_m{m}'][kind][1]) else np.nan for m in ms]
            ax[2].plot(ms, vals, mk + ls, label=f'{kind}, {mode}')
    ax[2].set_xlabel('lesion length m (internodes)'); ax[2].set_ylabel('critical severity $s_c$'); ax[2].set_yscale('log')
    ax[2].set_title('(c) $s_c$: active vs passive, two lesion models'); ax[2].legend(fontsize=7); ax[2].grid(True, which='both', alpha=0.3)
    plt.tight_layout(); fig.savefig('figures/fig6_active.png', dpi=200); plt.close(fig)
    print(f'done in {time.time()-t0:.0f}s')
