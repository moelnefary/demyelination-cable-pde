"""Worked use case of the Myelinex model: "a patient-like scenario" in four questions.

Run:  py -3.13 example_use_case.py      (about 1 minute)

The scenario: a fibre of 1 µm diameter with one MS-like lesion. We ask
  Q1. Does the signal get through, and how late is it?
  Q2. How does that change as the myelin loss gets worse?
  Q3. How much damage would stop the signal (the critical severity)?
  Q4. Does the answer change if damage means "thinner myelin" instead of "patches of bare membrane"?
Change the numbers in the SETTINGS block to try your own scenario.
"""
import myelinex_core as mc

# ---------------- SETTINGS ----------------
DIAMETER = 1.0     # axon diameter in µm (paper uses 1.0)
J = 8              # lesion starts at node J (nodes are numbered 0..18)
M = 2              # lesion length: number of damaged internodes in a row (1..4 in the paper)
S = 0.05           # severity: 0 = healthy, 1 = myelin completely gone
# ------------------------------------------

p = mc.cable_params(d=DIAMETER)


def report(s, mode='linear'):
    """Run the 19-node relay once and summarise it."""
    ft, sf = mc.run_relay(s, J, M, p=p, mode=mode)
    fail = mc.first_failed(ft)
    delay = mc.span_delay(ft, J, M)
    return fail, delay, sf


print(f"Fibre d = {DIAMETER} µm, lesion over internodes {J}..{J + M - 1} (nodes {J} -> {J + M})\n")

# Q1: healthy vs damaged
fail0, d0, _ = report(0.0)
fail, d, sf = report(S)
print("Q1  healthy: crossing time over the lesion span = %.1f µs" % d0)
if fail is None:
    print("    s = %.2f: still conducts, crossing time = %.1f µs (%+.0f %%)" % (S, d, 100 * (d / d0 - 1)))
    _, _, sf0 = report(0.0)
    print("    safety factor (1 = just enough to fire) at the nodes the lesion feeds:")
    for n in range(J + 1, J + M + 2):
        print("      node %d: healthy %.2f -> damaged %.2f" % (n, sf0[n], sf[n]))
else:
    print("    s = %.2f: BLOCKED, first node that fails to fire = %d" % (S, fail))

# Q2: sweep severity
print("\nQ2  severity  ->  delay over lesion")
for s in (0.0, 0.02, 0.05, 0.08, 0.10, 0.15):
    f, dl, _ = report(s)
    print("    s = %.2f  ->  %s" % (s, "blocked at node %d" % f if f is not None else "%.1f µs" % dl))

# Q3: critical severity by bisection
lo, hi = mc.critical_severity(J, M, n_iter=8, p=p)
print("\nQ3  critical severity (signal stops) for m = %d: s_c in [%.3f, %.3f]" % (M, lo, hi))

# Q4: same question with the 'thinning' lesion model
lo2, hi2 = mc.critical_severity(J, M, n_iter=8, p=p, mode='thinning')
print("Q4  same with the thinning lesion model:      s_c in [%.3f, %.3f]" % (lo2, hi2))
print("    -> the absolute threshold depends on how damage is modelled; compare trends, not numbers.")
