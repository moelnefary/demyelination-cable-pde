"""Passive critical severity s_c with the Jamann et al. 2025 bare-membrane endpoints.

Complete-loss ratios cm x17, rm x1/68 (instead of this work's x22, x1/313),
lesion entrance node j=8, lengths m=1..4, both lesion models. Node membrane unchanged.
Writes results/sc_jamann_endpoints.json.  Run: py -3.13 jamann_sc.py  (~minutes)
"""
import json
import os
import myelinex_core as mc

HERE = os.path.dirname(os.path.abspath(__file__))

p = dict(mc.P0)
# Change the LESION's bare endpoints only; the nodes keep this work's node membrane (rm_bare, cm_bare).
# (An earlier version overwrote rm_bare/cm_bare, which also changed the nodes and confounded the result.)
p['cm_les_bare'] = p['cm_my'] * 17
p['rm_les_bare'] = p['rm_my'] / 68
out = {}
for mode in ('linear', 'thinning'):
    for m in (1, 2, 3, 4):
        lo, hi = mc.critical_severity(8, m, n_iter=9, p=p, mode=mode)
        out[f'{mode}_m{m}'] = (lo, hi)
        print(mode, m, lo, hi, flush=True)
with open(os.path.join(HERE, 'results', 'sc_jamann_endpoints.json'), 'w') as f:
    json.dump(out, f, indent=1)
