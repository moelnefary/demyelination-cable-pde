"""Independent verification with NEURON (paper Sec. IV-D, Table IV).

Rebuilds the 19-node passive chain in NEURON (its own segment-centred discretisation, ~0.5 um segments,
Crank-Nicolson `secondorder = 2`, dt = 0.5 us, one IClamp per node playing the Hann pulse) and compares
  (a) single-pulse responses: pulse at node 8, recorded at nodes 7-10 (relative L2 over the 1 ms window);
  (b) the full threshold relay (same superposition rule, `relay_superpose`) against the FD solver.

Run inside a container that has NEURON (no Windows wheel exists):
  docker run --rm -v "<project>:/work" -w /work myelinex-nrn python neuron_check.py
Writes results/table4_neuron.json.
"""
import json, os
import numpy as np
from neuron import h
import myelinex_core as mc

h.load_file('stdrun.hoc')
DT, T = mc.DT_RELAY, mc.T_RELAY


def build_neuron_chain(p, s, j_les, m_les, seg_um=0.5):
    """Sections in series; specific membrane parameters derived from the per-length cable values."""
    d_cm = p['d'] * 1e-4
    rm_s, cm_s = mc.lesion_rc(p, s)
    secs, nodes = [], []
    def make(name, L, rm_len, cm_len):
        sec = h.Section(name=name)
        sec.L, sec.diam, sec.nseg = L, p['d'], max(1, int(round(L / seg_um)))
        sec.Ra = p['ra'] * np.pi * d_cm**2 / 4            # Ohm*cm, recovers ra = 4 Ra / (pi d^2)
        sec.cm = cm_len / (np.pi * d_cm) * 1e6            # uF/cm^2
        sec.insert('pas')
        for seg in sec:
            seg.pas.g = 1.0 / (rm_len * np.pi * d_cm)     # S/cm^2
            seg.pas.e = 0.0                               # voltages are deviations from rest
        if secs:
            sec.connect(secs[-1](1), 0)
        secs.append(sec)
        return sec
    for k in range(mc.N_NODES):
        nodes.append(make(f'node{k}', mc.L_NODE, p['rm_bare'], p['cm_bare']))
        if k < mc.N_NODES - 1:
            les = j_les <= k < j_les + m_les
            make(f'int{k}', p['l_int'], rm_s if les else p['rm_my'], cm_s if les else p['cm_my'])
    return secs, nodes


def neuron_responses(p, s, j_les, m_les):
    """response(i): voltage at all node centres for a Hann pulse at node i (NEURON)."""
    secs, nodes = build_neuron_chain(p, s, j_les, m_les)
    n = int(round(T / DT))
    tt = np.arange(n + 1) * DT
    amp = np.where(tt <= mc.T_PULSE, p['Ip'] * 1e-3 * np.sin(np.pi * tt / mc.T_PULSE)**2, 0.0)   # nA
    tvec, avec = h.Vector(tt), h.Vector(amp)
    recs = [h.Vector().record(nd(0.5)._ref_v) for nd in nodes]
    h.dt, h.steps_per_ms = DT, 1.0 / DT
    h.secondorder = 2

    def response(i):
        stim = h.IClamp(nodes[i](0.5)); stim.delay = 0; stim.dur = 1e9
        avec.play(stim._ref_amp, tvec, True)
        h.finitialize(0.0); h.continuerun(T)
        avec.play_remove(); stim = None
        out = np.array([np.array(r)[:n + 1] for r in recs])
        return out
    response._keep = (secs, nodes, tvec, avec, recs)       # keep NEURON objects alive
    return response, n


def fd_responses(p, s, j_les, m_les):
    cell_rm, cell_cm, node_v = mc.build_chain(p, s, j_les, m_les)
    st = mc.CNStepper(*mc.vc_system(cell_rm, cell_cm, p['ra'], mc.H_RELAY), DT)
    return lambda i: st.hann_response(T, node_v[i], p['Ip'], node_v)[1].T


def compare(name, s, m_les, j_les=8):
    p = mc.P0
    nrn, n = neuron_responses(p, s, j_les, m_les)
    fd = fd_responses(p, s, j_les, m_les)
    a, b = nrn(8), fd(8)
    pulse_err = max(np.sqrt(np.sum((a[k] - b[k])**2) / np.sum(b[k]**2)) for k in (7, 8, 9, 10))
    ft_n, _ = mc.relay_superpose(nrn, n, DT)
    ft_f, _ = mc.relay_superpose(fd, n, DT)
    both = [k for k in range(mc.N_NODES) if ft_n[k] is not None and ft_f[k] is not None]
    dmax = max(abs(ft_n[k] - ft_f[k]) for k in both) * 1e3
    fired = (sum(t is not None for t in ft_f), sum(t is not None for t in ft_n))
    row = dict(case=name, pulse_rel_L2_max=float(pulse_err), max_abs_dt_us=float(dmax),
               nodes_fired_fd=fired[0], nodes_fired_neuron=fired[1],
               t_fd_us=[None if t is None else round(t * 1e3, 2) for t in ft_f],
               t_neuron_us=[None if t is None else round(t * 1e3, 2) for t in ft_n])
    print(f"{name:<16} pulse rel.L2(max) = {pulse_err:.2e}   max|dt_n| = {dmax:.2f} us   "
          f"nodes fired FD/NEURON = {fired[0]}/{fired[1]}")
    return row


if __name__ == '__main__':
    print('NEURON', h.nrnversion())
    rows = [compare('healthy', 0.0, 2), compare('s=0.05, m=2', 0.05, 2), compare('s=0.1, m=2', 0.1, 2)]
    os.makedirs('results', exist_ok=True)
    with open('results/table4_neuron.json', 'w') as f:
        json.dump(dict(neuron_version=h.nrnversion(), rows=rows), f, indent=1)
