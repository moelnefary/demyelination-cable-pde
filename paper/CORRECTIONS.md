# Corrections to the Myelinex semi-final draft

Each row: where in the semi-final PDF, what it said, what the new paper (`paper/main.tex`) says, why, and the evidence.
"Notebook" = `results_notebook.ipynb`; "verification report" = `reports/Myelinex source verification.md`.

## A. Numbers (results)

| # | Section / table | Old | New | Reason | Evidence |
|---|---|---|---|---|---|
| A1 | Table III, transient column | 1.88e-5 / 3.90e-5 / 3.06e-4 | 5.3e-5 / 6.0e-5 / 2.7e-4 | Re-run with exact eigenfunction norms; the old values could not be reproduced | Notebook §5 |
| A2 | Table III, analytic peak at 300 µm | 14.19 (s=0.5), 13.92 (s=0.99) | 14.21, 13.96 (= FD) | Numerical quadrature of φ² was the dominant error; integrating the norms exactly makes the expansion agree with FD | Notebook §5, `eigen_transient` |
| A3 | Table IV (NEURON) | pulse error 3.45e-5 / 3.20e-5 / 3.07e-5; max \|Δtₙ\| 3.0 / 2.9 / 1.5 µs | 9.4e-5 / 3.8e-4 / 6.7e-4; 1.7 / 2.2 / 2.8 µs | Re-run in NEURON 9.0.2 with the documented setup; NEURON is segment-centred, our FD vertex-centred, so they differ at O(h²). Same nodes fire. | `neuron_check.py`, `results/table4_neuron.json` |
| A4 | Table V, λ_eff | 324 (s=0.1), 318 (s=0.3) | 323, 317 | Re-run | Notebook §6 |
| A5 | Text, SF₉ at s=0.2 | 0.79 | 0.80 (0.804) | Re-run | Notebook §6 |
| A6 | Text, SF₇ at s=1 | 0.97 | 0.997 | Typo in the draft | Notebook §6 |
| A7 | Table VI (s_c brackets) | 0.096 [0.095, 0.097] for m=2, etc. | bisection on [0,1], width 1/1024; see table | Re-run; m=2 is 0.0972 [0.0967, 0.0977] | Notebook §7 |
| A8 | Table V row s=0 | λ_eff "—" | 325 µm | Value is defined and computed | Notebook §6 |

## B. Methods text (what the code actually does)

| # | Section | Old | New | Reason |
|---|---|---|---|---|
| B1 | IV-C | "Crank–Nicolson with a pre-factorised sparse LU" | adds Rannacher start-up (4 backward-Euler steps at pulse on/off) | Needed to remove CN oscillations from the non-smooth forcing; it is what the code does |
| B2 | IV-C relay | node numbering implicit | nodes 0–18, node 0 fires at t=0, internode k between nodes k and k+1, lesion (j,m) entrance j / exit j+m; node-centre source and record; h=0.5 µm, Δt=0.5 µs, 1 ms window; a fired node's pulse starts at the first step at/after its crossing | These exact choices are what reproduce the numbers |
| B3 | IV-B | eigenfunction norms not described | norms integrated exactly per segment | Source of the Table III change |
| B4 | IV-D | NEURON setup "one IClamp per node" | R_a, g_pas mapping, 0.5 µm segments, Hann pulse played into an IClamp | Reproducibility |

## C. Citations and attributions (from the source verification)

| # | Old claim | Correction | Source |
|---|---|---|---|
| C1 | Eq. 3 direction "assumed for demyelinated internodes in [2], [3], [8]"; implicit support for Eq. 3 | Eq. 3 is the paper's own choice. [2] interpolates λ at fixed τ. Only the *direction* is credited to experiment (Rasminsky & Sears 1972) and to the *corrected* [2] | [2] Sect. 2.1, Eq. 13 |
| C2 | Limitations: reciprocity means [2]'s asymmetry "does not appear in single-hop responses" | Misreading removed. [2] shows the asymmetry in single-internode results (current division at the source). Replaced by an explicit single-hop test (new Sec. IV-G, Table X) | [2] Results 3.1, Fig. 4 |
| C3 | [3] one entry citing two corrections | Two entries: 9:8 (2019) and 10:6 (2020); note that the article web pages still show the uncorrected sentence | [3a], [3b] |
| C4 | θ = 20 mV "[2]" | "the value calibrated in [2] for its soft threshold; [5] uses 15 mV" | [2] Sect. 2.1.1; [5] Table 1 |
| C5 | T_p = 0.1 ms "the threshold-pulse duration quoted in [8]" | "a typical threshold-pulse duration, close to the 0.12 ms stimulus of [9]"; [8] labelled an unrefereed preprint | [8] §I, §III; [9] |
| C6 | k1, k2 "Goldman–Albus constants" | "Goldman–Albus form with Tasaki's frog values, as used in [5]" | [5] Eqs 34–35 |
| C7 | Node c_m, r_m attributed to [5] | "back-calculated from [5]'s λ_n and τ_n"; note that [5]'s R_n, C_n would give λ_n smaller by √2 | [5] Table 1, Eq. 47 |
| C8 | [4]: velocity approximation peaks "at half the maximum length" for L near L* | "derived for L close to L*, peaks at L = L*/2"; separation of variables and the semi-infinite solution are no longer attributed to [4] | [4] Eqs 3.42–3.45 |
| C9 | [6] λ_eff protocol | current at the centre of a myelinated segment, exponential fit over half the segment; focal zones 20 % of *consecutive* segments plus diffuse 50/100 % | [6] Methods |
| C10 | [7] "whole unbranched axons"; cited as eLife 2024 without volume | "randomly selected fractions of myelinated segments"; eLife 12:RP90964 (2024); failures, not delays, drive the memory deficit | [7] Methods |
| C11 | [8] "showed" a single insulated node blocks | "suggests" (not simulated); shift of 38 mV imposed by hand; simulation originates in earlier peer-reviewed work | [8] §IV |
| C12 | [1] last author "L. Peeters" | "L. M. Peeters"; data described as whole cortex-to-muscle latencies; no latency–EDSS relationship attributed to [1] | [1] |
| C13 | [6] model | "dorsolateral prefrontal layer-3"; >6 ms delay is the double-primary-collateral model | [6] |
| C14 | [10] | nodal chambers as identified transfer functions; [10]'s "no research on myelin loss" claim not repeated | [10] |

## D. Framing and hypotheses

| # | Old | New | Reason |
|---|---|---|---|
| D1 | Gap: "none treats severity, length and location together" | Narrowed: active-membrane models have varied these since Koles & Rasminsky 1972 (refs 11, 15–17, Waxman & Brill, Hines & Shrager); the gap is a *deterministic passive piecewise cable* with λ_eff, delay, passive SF and a three-way cross-check | Verification report §(d) |
| D2 | s = "fraction of myelin lost" | s = fraction of the lesion membrane that is bare (linear mixing); thinning treated separately (new Sec. IV-F, Table IX) | H1 magnitude; c_m rises 11× vs 1.7× at s=0.5 |
| D3 | SF compared with classical safety factor | SF is a passive peak-voltage proxy; only changes relative to healthy are meaningful; no "5–7" figure | No primary source for 5–7 |
| D4 | Diameter result as a vulnerability statement | Reported as a property of the lesion model (c_bare ∝ d, node length fixed); literature leans the other way | H5 |
| D5 | CV 3.5 m/s unqualified | Compared with Hursh's rule; d is the axon (inner) diameter, fibre 1.67 µm | Hursh 1939 |
| D6 | PINN and active nodes "future work" | Both done (new Sec. V-A, V-B, Figs 5–6) | User request |
| D7 | No hypotheses table | Table XIV (H1–H5 vs. literature) | Rubric: compare with literature |

## E. References added
Koles & Rasminsky 1972; Rasminsky & Sears 1972; Goldstein & Rall 1974; Bostock & Sears 1978; Stephanova et al. 2006a, 2006b, 2007; Coggan et al. 2010; Hursh 1939; Moore et al. 1978; Smith 1994; DeLuca et al. 2004; Felts et al. 1997; Waxman & Brill 1978; Hines & Shrager 1991; Rannacher 1984; Carnevale & Hines 2006 (NEURON); Raissi et al. 2019 and Lagaris et al. 1998 (PINN, hard constraints). All titles/volumes/pages were checked against Crossref by DOI. Numbering changes because BibTeX numbers in citation order.

## F. New results added to the paper

| New item | Main finding | Produced by |
|---|---|---|
| Sec. IV-F, Table IX — lesion model | With uniform sheath thinning instead of Eq. 3, c_m rises 1.7× (not 11×) at s = 0.5; a 2-internode lesion conducts up to s ≈ 0.7; s_c = 0.83 / 0.70 / 0.61 / 0.55 for m = 1–4 (linear: 0.18 / 0.097 / 0.069 / 0.055). Direction unchanged, magnitude set by the lesion model. | notebook §9 |
| Sec. IV-G, Table X — single-hop test of [2]'s asymmetry | Lesion behind the source and lesion beyond the receiver attenuate the hop identically (0.898 / 0.817 / 0.625 / 0.528 / 0.308 for s = 0.05…1); damage between the nodes is worst. No exit-specific asymmetry in a full passive cable with current-source nodes (equality approximate: the 19-node chain is not exactly symmetric about the hop; excitable nodes not tested). | notebook §10 |
| Sec. V-A, Table XI, Fig. 5 — PINN | Hard-constrained PINN solves the forward problem (0.9 %) and stays at the truth if started there (λ, τ within 0.5 %), but from 10 % off r_a stays 13.5 % off for every N_d and noise level, and from 2× (r_a starting at 0.5× the truth) r_a stays near 0.5× (r_a follows its initial value, drifting slightly further away). The PINN is under-trained (field error 5–8 % after 3000 Adam iterations, no L-BFGS). Least-squares with the FD solver recovers r_m, r_a, c_m to ≈1 % from 2× or 0.5×; with the current unknown only λ and τ are recovered — the predicted identifiability. | `pinn.py`, `fd_fit.py` |
| Sec. V-B, Tables XII–XIII, Fig. 6 — active FH nodes | FH membrane AP matches [9]: peaks within 0.9 mV (≤ 0.8 %), max rates of rise within 1.3 % (1928 vs 1904 V/s); both sensitivity tests. Real APs propagate at 2.69 m/s (converged). The lesion slows conduction up to 5× before block; s_c = 0.995 / 0.985 / 0.970 / 0.940 (m = 1–4) — still falling with length, but block needs an almost bare lesion, and, just past the block threshold, failure is at the first node downstream of a demyelinated internode (see §H). | `active_nodes.py` |
| Sec. VI, Table XIV — hypotheses | H1 direction supported, magnitude model-dependent; H2 partly supported (slowing before block yes; distal failure only just past the block threshold); exit-specific block not found with current-source nodes; H3 holds passive and active, contrasts with [2]; H4 holds but definition-dependent; H5 is a property of Eq. 3 and mixed by endpoint (block: Smith 1994 agrees; slowing: Sengupta 2025 against; degeneration: DeLuca 2004, a different endpoint). | verification report |

## G. What could not be done or verified
- Sources read only as abstracts/records (Koles & Rasminsky, Rasminsky & Sears, Bostock & Sears, Goldstein & Rall, Stephanova et al., Coggan et al., Moore et al.) — see `reports/Myelinex source verification.md` §(e). [6]'s passive parameter table was not seen.
- The NEURON pulse errors (Table IV) could not reproduce the draft's ~3e-5; the re-run gives 9e-5 to 7e-4 (segment- vs vertex-centred discretisation). The draft's values are not supported by any code in the folder.
- FH temperature (20 °C) is an assumption; [9] does not state it. The active model needs a 500 pA initiating stimulus.
- The PINN did not achieve parameter recovery from a poor initial guess; this is reported as a negative result with the FD least-squares fit as the working estimator.

## H. Update after the 2024–2026 literature survey (Nov 2026)
Source: `reports/Recent demyelination modelling 2024 2026.md` (notes in `research_notes/Recent demyelination modelling 2024 2026/`).
- **Active failure site (Sec. V-B item iii, H2 row of the hypothesis table; report §6 and Table of hypotheses; deck slides `active`, `hypotheses`).** Old: "the active chain fails inside or at the entrance of the lesion, not at its exit, in line with [goldstein1974]". New: just past the block threshold the impulse fails at the first node downstream of a demyelinated internode (m=1, s=0.997: exit node 9; m=2, s=0.99: node 9), and only a fully bare lesion (s=1) stops it at the entrance node — current-loss failure as in Ye et al. 2025. Evidence: `active_nodes.run_active(s, 8, 1, mode='thinning')` rerun; `results/active_results.json`.
- **Lesion model and endpoints (limitations; report §6.4).** Added: recent models use the thinning form (Ye 2025, Jamann 2025, Sengupta 2025); Eq. 3 read as a patchy lesion. ~~Passive s_c with the endpoint ratios implied by Jamann et al. 2025: linear 0.645/0.354/0.241/0.198, thinning 0.952/0.884/0.833/0.790.~~ **Superseded (§I1):** that run also changed the node membrane. Corrected (lesion endpoints only): linear 0.241/0.128/0.091/0.071, thinning 0.833/0.704/0.618/0.560 for m=1–4 (`results/sc_jamann_endpoints.json`). Trend unchanged; absolute passive s_c is relative only.
- **Related work / novelty.** Added 2024–2026 work (Ye 2025, Talidou & Lefebvre 2025, Jamann 2025, Sorrentino 2024, Mazzara 2025) to the introduction and the report's comparison table; novelty sentence now names the closest 2024–2026 neighbours.
- **Hedges.** H4 row cites VEP latency as a remyelination endpoint (McMurran 2024); H5 row adds Muñoz González 2025; inexcitable lesion stated as favouring block (paranodal Na channels rescue conduction in Sengupta 2025; exposed K channels, which favour block, are not modelled — see §I); PINN result linked to inverse-PINN parameter compensation (PINNverse 2025) and solver-based fitting to Jaxley (Deistler 2025); report "benefits" warns that µs single-lesion delays are not ms clinical VEP shifts.
- 10 references added to `refs.bib` (see report for verification status; Sorrentino/Mazzara author lists truncated with "others").

## I. Fixes after the whole-project review (Dec 2026)
Source: `reports/Myelinex project evaluation.md` (four reviews in `research_notes/Project review/`).

| # | Item | Old | New | Evidence |
|---|---|---|---|---|
| I1 | Jamann-endpoint sensitivity (Limitations; report §6.4; §H above) | s_c 0.65/0.35/0.24/0.20 (thinning 0.95–0.79) | 0.24/0.13/0.091/0.071 (thinning 0.83/0.70/0.62/0.56) | **Bug:** `jamann_sc.py` overwrote `rm_bare`/`cm_bare`, which `build_chain` also uses for the nodes, so the nodes became less leaky too (healthy SF₈ 1.47 → 2.23). Fixed with lesion-only keys `rm_les_bare`/`cm_les_bare` in `lesion_rc` (default = node values, so no other result changes); rerun. Old file kept as `results/sc_jamann_endpoints_CONFOUNDED_old.json`. |
| I2 | Relay convergence (Sec. Verification) | "h = Δt = 1, 0.5, 0.25 → 409.5, 406.3, 405.6 µs, second-order" | Grid-converged (h = 0.25 changes t₁₀ by < 0.01 µs); first order in Δt (410.4, 406.3, 405.6, 405.2 µs for Δt = 1…0.125 µs) because each pulse starts at the first step after crossing; ≈1.5 µs (0.4 %) at Δt = 0.5 µs | rerun of `run_relay(0.05, 8, 2, h, dt)` |
| I3 | Block mechanism (Sec. Parameter study) | "mainly capacitance" (asserted) | Capacitance-only lesion: s_c 0.19/0.098/0.056 (m = 1/2/4), ≈ full model; leak-only: 0.94/0.88/0.80 | `critical_severity` with `rm_les_bare = rm_my` or `cm_les_bare = cm_my` |
| I4 | NEURON timing | 2.8 / 2.9 / 3 µs in different places | 2.8 µs everywhere (JSON: 2.84) | `results/table4_neuron.json` |
| I5 | FH membrane check | "within 1 %" | peaks within 0.9 mV, rates within 1.3 % | Table XII |
| I6 | Octave | "independent implementation" | line-by-line re-implementation (checks the code, not the discretisation); analytic solutions and NEURON are the independent checks | `cable_fd_check.m` |
| I7 | Single hop | exact, "contrary to [2]" | approximate (chain not symmetric about the hop), current-source nodes only; the asymmetry of [2] cannot arise from the passive cable itself | reciprocity argument |
| I8 | H2, H5 verdicts | H2 "Yes"; H5 literature "small axons more vulnerable or conducting more easily" | H2 "Partly" (distal failure only just past threshold); H5 split by endpoint (block / slowing / degeneration) | Table V; verification report |
| I9 | PINN mechanism | "loss is almost flat along a" | "estimate does not move" (mechanism plausible, not tested); training under-converged (field error 5–8 %); FD fit flagged as an inverse-crime test | `pinn_results.json` (`field_rel_L2`) |
| I10 | Location | "partly a boundary effect" | s_c never computed vs location; result qualitative; does not show location matters less | Table VII |
| I11 | Operating point | — | healthy SF 1.1–1.5, so passive s_c is relative (abstract, Results, Conclusion) | Table V, Table VIII |
| I12 | Structure (rubric) | team after references; lit review after problem; no Methodology/Results headings; hypotheses first in Table XIV | names under the title, IDs in the first-page footnote; order Intro → Literature → Problem (+ H1–H5) → Methodology (+ Software Tools) → Results → Discussion → Limitations → Conclusion; `\ref` instead of typed section numbers | `paper/main.tex` |
| I13 | Limitations | — | added: exposed K channels (favour block), temperature, frog passive constants, PINN only on the healthy cable | — |
