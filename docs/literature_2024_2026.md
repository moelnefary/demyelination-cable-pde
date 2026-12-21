# Recent models confirm Myelinex but correct one claim

No paper found from January 2024 to November 2026 does what Myelinex does. None combines a deterministic passive piecewise cable, a fixed-threshold relay, a joint severity × length × location sweep with a bisected critical severity and safety factor, and verification across analytic, finite-difference (FD), Octave and NEURON solvers. The narrowed novelty claim therefore stands, as long as it is limited to the sample searched. Three 2025 papers come close enough to change the paper. **Ye et al. 2025 (J Neural Eng)** is a near-twin of the Frankenhaeuser–Huxley (FH) extension: FH nodes at 20 °C, one internode thinned in series with the axolemma, and block only below about 1.1–1.3 % remaining thickness. That supports our active s_c ≥ 0.94, but Ye et al. locate the failure at the node **downstream** of the lesion, and our own rerun confirms it, so the paper's sentence that the active chain fails "inside or at the entrance of the lesion, not at its exit" is wrong and must be corrected. **Jamann et al. 2025 (Nat Commun)** gives a fitted double-cable parameter set whose complete-loss ratios (c_m ×17, r_m ×1/68) are near our c_m ×22 but far from our r_m ×1/313. Rerunning the critical severity with those ratios keeps the H3 trend but raises the passive linear-model threshold about 3.5-fold. **Every 2024–2026 model found represents partial demyelination by thinning (fewer lamellae in series), not by linear mixing**, so Eq. 3 needs to be framed as a patchy-bare-membrane model, with thinning as the field convention. The PINN negative result now has direct company in the 2025–2026 inverse-PINN literature ("parameter compensation"), and the FD least-squares fit matches the strategy of the 2025 Jaxley differentiable simulator. Clinical and network papers support delay as a sensitive timing measure, but they also show it is not specific to myelin, and recent neuropathology says small axons, not thick ones, degenerate first. Both points constrain how H4, H5 and the "benefits" paragraph are worded.

## Three 2025 models overlap pieces of Myelinex; none overlaps the whole

The single-fibre lesion literature from 2024–2026 is small, and all of it is active. **Ye, Chen, Chen & Hendee** built a NEURON 7.8 axon of 101 FH nodes at 20 °C with 1000 µm internodes (7 µm axon, 10 µm fibre). They demyelinated only internode 55 uniformly, scaling myelin conductance and capacitance as g/d and c/d **in series with the axolemma**, which is the same construction as our `'thinning'` model ([PMC11827109](https://pmc.ncbi.nlm.nih.gov/articles/PMC11827109/)). Significant delay appeared only below 10 % thickness, and complete block below **1.3 % (text) or 1.1 % (Fig. 4 caption)**. The paper is internally inconsistent on this number. Demyelinating both internodes that flank one node blocked at about 2 % thickness, but the data are not shown ([IOPscience](https://iopscience.iop.org/article/10.1088/1741-2552/adb213)). The action potential reached node 55 and failed at node 56, because the leaky internode left too little axial current for node 56. Microcoil stimulation at node 56 restored conduction ([PMC11827109](https://pmc.ncbi.nlm.nih.gov/articles/PMC11827109/)).

**Sengupta, Luebke & Weaver 2025** is already reference [6] in the paper (same DOI, 10.1371/journal.pcbi.1013733). It fixes lesion extent at 20 % of segments, uses only two severities (half or all lamellae removed), and varies location relative to a branch point. It reports more than 6 ms of extra delay over 3 mm for complete focal demyelination, a reduction to under 0.5 ms after remyelination, and some AP failures, but no numeric block threshold ([PLoS Comput Biol](https://journals.plos.org/ploscompbiol/article?id=10.1371/journal.pcbi.1013733)). **Talidou & Lefebvre 2025** is the closest in method. It uses an FD/implicit-Euler cable with purely diffusive sheaths and phenomenological spiking in the exposed gaps, but it varies random myelin coverage rather than one contiguous lesion. Failure was systematic at 10 % coverage and absent for cortical axons at 30–90 % ([eNeuro](https://www.eneuro.org/content/12/2/ENEURO.0402-24.2025)). Ibañez et al. 2024 (eLife, already reference [7]) and the 2026 Nguyen & Lefebvre perspective complete the single-fibre picture. The perspective contains no new simulations ([Frontiers](https://www.frontiersin.org/journals/computational-neuroscience/articles/10.3389/fncom.2026.1895171/full)).

### Per-paper table

| Citation | What it did | Key finding (numbers) | Relation to Myelinex | Affected item |
|---|---|---|---|---|
| Ye H, Chen Y, Chen J, Hendee J (2025), *J Neural Eng* 22(1):016042, doi:10.1088/1741-2552/adb213 | NEURON, 101 FH nodes at 20 °C, one internode thinned (series sheath + axolemma), microcoil rescue | Delay significant below 10 % thickness; block below 1.1–1.3 % (inconsistent in the source); about 2 % if both sides of a node are demyelinated; failure at the downstream node 56 ([PMC](https://pmc.ncbi.nlm.nih.gov/articles/PMC11827109/)) | **Supports** the active s_c ≥ 0.94 and the thinning construction; **contradicts** our active failure-site sentence; partly overlaps the FH extension | Active result, H2 wording, H3 (two-sided case), lesion-model claim, novelty |
| Jamann N, Montijn JS, Petersen N, Lokhorst R, van den Burg D, Balemans M, Driessens SLW, Heimel JA, Kole MHP (2025), *Nat Commun* 16:10922, doi:10.1038/s41467-025-66157-1 | Double-cable L5 axon model fitted to in vivo cuprizone data, plus Neuropixels recordings | Per membrane 1 µF/cm², 8.56 kΩ·cm², 9 lamellae; axolemma 0.9 µF/cm², 2.3 kΩ·cm²; cuprizone adds about 4–5 ms delay (POm about 3 → 8 ms); model CV 1.93 → 0.93 m/s when demyelinated ([PMC12699038](https://pmc.ncbi.nlm.nih.gov/articles/PMC12699038/)) | **Supports** the H1 direction and the thinning magnitude; **qualifies** our bare r_m endpoint | H1, lesion-model claim, H3 robustness |
| Sengupta N, Luebke JI, Weaver CM (2025), *PLoS Comput Biol* 21(12):e1013733, doi:10.1371/journal.pcbi.1013733 (**already cited as [6]**) | Pyramidal-neuron axons, focal 20 % lesions near branch points, remyelination, sensitivity analysis | CV = 2.49·λ_eff − 6.59 (R² = 0.88) without collaterals; periaxonal, tight-junction and myelin resistivities have minimal effect; paranodal Na⁺ channels offset delay ([PLoS](https://journals.plos.org/ploscompbiol/article?id=10.1371/journal.pcbi.1013733)) | **Extends**; creates mild tension with H4; justifies the single-cable simplification | H4, lesion-model claim, active result |
| Talidou A, Lefebvre J (2025), *eNeuro* 12(2):ENEURO.0402-24.2025, doi:10.1523/ENEURO.0402-24.2025 | FD cable with diffusive sheaths, spiking gaps, stochastic coverage of 10–90 %, stepwise sheath removal | Systematic failure at 10 % coverage; failures when the AP crosses long exposed segments; mean delay of surviving axons barely changes with threshold while failure rate rises ([eNeuro](https://www.eneuro.org/content/12/2/ENEURO.0402-24.2025)) | **Supports** a current-loss (not exit-mismatch) reading; closest in method; overlaps novelty only weakly | H2, H4, novelty |
| Ibañez S, Sengupta N, Luebke JI, Wimmer K, Weaver CM (2024), *eLife* 12:RP90964, doi:10.7554/eLife.90964 (**already cited as [7]**) | Pyramidal neuron and working-memory network; 25–100 % lamella loss on 10–75 % of segments | 25 % lamella loss has negligible effect; full loss on 25 % of segments gives CV −38 ± 10 % and 35 ± 13 % failures ([PMC11259433](https://pmc.ncbi.nlm.nih.gov/articles/PMC11259433/)) | **Supports** thinning as the convention and the finding that mild thinning is benign | Lesion-model claim, H3 |
| Nguyen T, Lefebvre J (2026), *Front Comput Neurosci* 20:1895171, doi:10.3389/fncom.2026.1895171 | Perspective on activity-dependent myelination models | No new simulations; no safety factor or solver cross-check among the models reviewed ([Frontiers](https://www.frontiersin.org/journals/computational-neuroscience/articles/10.3389/fncom.2026.1895171/full)) | Context only | Novelty (context) |
| Osso LA, Hughes EG (2024), *Nat Neurosci* 27(8):1449–1461, doi:10.1038/s41593-024-01642-2 (review) | Review of the dynamics of mature myelin | Periaxonal space about 12 nm; nm-scale changes predicted to change CV by ≥5 %, combined with node length by ≥20 % ([PMC11515933](https://pmc.ncbi.nlm.nih.gov/articles/PMC11515933/)) | Names a lesion mode (decompaction or periaxonal widening) that Myelinex omits | Limitations |
| Sorrentino P, Pathak A, Ziaeemehr A, …, Jirsa V, Hashemi M (2024), *iScience* 27(7):110101, doi:10.1016/j.isci.2024.110101 | "Virtual MS patient": 84-node whole-brain model, MEG + DTI, one global velocity, simulation-based inference; 18 MS / 20 HC | Inferred velocity lower in MS (p < 0.01); adding velocity improved EDSS prediction (p = 0.028) ([PMC11226980](https://pmc.ncbi.nlm.nih.gov/articles/PMC11226980/)) | **Extends** (network-scale delay); motivates a lesion-to-delay map | Benefits |
| Mazzara C, Ziaeemehr A, Troisi Lopez E, …, Jirsa V, Sorrentino P (2025), *Hum Brain Mapp* 46(7):e70219, doi:10.1002/hbm.70219 | Same cohort; delay = distance/velocity + γ·(lesioned tract fraction) | γ vs alpha power r = −0.83; adding γ to EDSS prediction not significant (R² 0.28 → 0.30) ([PMC12048862](https://pmc.ncbi.nlm.nih.gov/articles/PMC12048862/)) | **Extends**; its linear γ·l term is what a cable model could replace | Benefits, H3 |
| McMurran CE, Mukherjee T, Brown JWL, Coles AJ, Cunniffe NG (2024), *Mult Scler* 30(8):1066–1071, doi:10.1177/13524585241233177 | Follow-up of the CCMR One bexarotene trial | VEP latency −7.79 ms (95 % CI −14.76 to −0.82, p = 0.044); EDSS difference n.s. ([PMC11290016](https://pmc.ncbi.nlm.nih.gov/articles/PMC11290016/)) | **Supports** latency as a sensitive endpoint (by analogy) | H4, benefits |
| Papadopoulou A, …, Hardmeier M (2024), *Clin Neurophysiol* 161:122–132, doi:10.1016/j.clinph.2024.02.020 | 31 MS + 31 HC; P100 latency against retinal, white-matter and LGN structure | P100 latency tied to GCIPL (R² 0.26), optic-radiation lesions (0.17), NAWM FA (0.13); multivariate R² 0.41 ([PubMed 38461596](https://pubmed.ncbi.nlm.nih.gov/38461596/)) | **Constrains**: latency is not specific to myelin | H4, benefits |
| Leodori G, Mancuso M, Maccarrone D, et al. (2026), *Brain Commun* 8(1):fcag028, doi:10.1093/braincomms/fcag028 | TMS–EEG in 43 RRMS / 26 HC | No TEP latency slowing (e.g. P60 50 vs 50 ms, p = 0.75) ([Brain Commun](https://academic.oup.com/braincomms/article/8/1/fcag028/8451041)) | **Constrains**: timing markers depend on the pathway | Benefits |
| Muñoz González G, 't Hart BA, Bugiani M, Plemel JR, Schenk GJ, Kooij G, Luchicchi A (2025), *Acta Neuropathol* 150(1), doi:10.1007/s00401-025-02923-1 (review) | Review of normal-appearing white and grey matter in MS | Smallest axons may be most vulnerable to degeneration, and spared axons swell; cites simulations in which paranodal disruption harms small fibres most ([PMC12336099](https://pmc.ncbi.nlm.nih.gov/articles/PMC12336099/)) | **Contradicts** a naive reading of H5 | H5 |
| Deistler M, Kadhim KL, Pals M, Beck J, Huang Z, Gloeckler M, Lappalainen JK, Schröder C, Berens P, Gonçalves PJ, Macke JH (2025), *Nat Methods* 22(12):2649–2657, doi:10.1038/s41592-025-02895-w | Jaxley: a differentiable multicompartment simulator with gradients through an implicit solver | 19-parameter L5PC recovered in a median of 9 gradient steps; stimulus always known; degeneracy and local minima reported ([PMC12695658](https://pmc.ncbi.nlm.nih.gov/articles/PMC12695658/)) | **Supports** the FD least-squares route | PINN claim |
| Almanstötter M, Vetter R, Iber D (2025), arXiv:2504.05248 (**preprint**) | PINNverse: constrained-optimisation PINN tested on FitzHugh–Nagumo, Fisher–KPP and Burgers | Vanilla PINN loss imbalance; constrained version improves parameter error 3.5× (FHN) to 48× (Fisher–KPP) ([arXiv](https://arxiv.org/html/2504.05248)) | **Supports** the PINN negative result and points to a remedy | PINN claim |
| Zhang Y, Tao Q (2026), arXiv:2608.15373 (**preprint, abstract only**) | Diagnosis of inverse-PINN parameter error | Accurate field reconstruction can coexist with a wrong parameter ([arXiv](https://arxiv.org/abs/2608.15373)) | **Supports** the PINN negative result | PINN claim |
| Wei C, Wang Y, Zhu X (2026), arXiv:2603.08742 (**preprint, abstract only**) | PINN joint state and parameter estimation, Morris–Lecar (ODE) | Claims robustness to non-informative initial guesses ([arXiv](https://arxiv.org/abs/2603.08742)) | **Mild counterpoint** (ODE, not cable PDE) | PINN claim |

## The failure-site sentence must change, and H2 gets sharper rather than weaker

Ye et al. motivated the first own-model check. Rerunning `active_nodes.run_active` with a single demyelinated internode 8 (thinning model, m = 1, entrance node 8, exit node 9) gave **first failure at node 9, the exit, at s = 0.997**, with peaks of 94.0, 68.5, 18.5 and 12.4 mV at nodes 7–10. Only at s = 1.000 does the entrance node fail, reaching 45.6 mV against the 50 mV criterion. The stored m = 2 sweep is consistent: at s = 0.99 it fails at node 9, the first node downstream of the first lesioned internode. This matches Ye et al., whose failure appears at node 56 because the leaky internode starves it of axial current ([PMC11827109](https://pmc.ncbi.nlm.nih.gov/articles/PMC11827109/)). The current paper text (Section on active nodes, item iii, and the H2 row of the hypotheses table) says the active chain "fails inside or at the entrance of the lesion, not at its exit, in line with the load-mismatch picture of [goldstein1974]". That is wrong for m = 1 near threshold and misleading for m = 2.

The correction makes H2 sharper. In both the passive relay (s = 0.1, m = 2: exit node 10 fails) and the active chain, the first failure just past threshold sits at the **first under-supplied node downstream of a demyelinated internode**, and the failure site moves upstream as s grows. This is a current-loss mechanism. It is not exit-specific impedance mismatch, because the passive single-hop test (Table X) still shows identical attenuation for a lesion behind the source and one beyond the receiver. Talidou & Lefebvre likewise attribute failure to APs that cannot cross long exposed segments to the next junction ([eNeuro](https://www.eneuro.org/content/12/2/ENEURO.0402-24.2025)). For m = 1, "exit node" and "first node after the leak" coincide, so Ye et al. cannot separate the two readings. Only the multi-internode lesions in Myelinex (m ≥ 2) can, and no 2024–2026 paper found tests Naud & Longtin's exit claim directly.

*Suggested replacement (active section, item iii):* "(iii) Just above the critical severity, the active chain first fails at the node immediately downstream of a demyelinated internode (the exit node for $m=1$; node 9, downstream of the first lesioned internode, for $m=2$), and at $s=1$ the entrance node itself fails. This matches the FH model of Ye et al. [Ye2025], where a single thinned internode leaves too little axial current for the next node. We read it as current loss at the first under-supplied node, not as an exit-specific impedance mismatch: the passive single-hop test (Table X) shows no such asymmetry."

*Suggested replacement (H2 row, model column):* "Yes; passive $+47\%$ and active $5\times$ slowing before block. Just past threshold the first failure is at the first node downstream of a demyelinated internode in both models, and it moves upstream as $s$ grows." *(Literature column, add:)* "An FH single-internode model also fails at the downstream node through current loss [Ye2025]."

## Thinning is the field convention, and Jamann's endpoints move the passive threshold

Every 2024–2026 model found represents partial loss as **fewer lamellae in series with the axolemma**: Ye's 1/d scaling ([PMC11827109](https://pmc.ncbi.nlm.nih.gov/articles/PMC11827109/)), Ibañez's 25–100 % lamella removal ([PMC11259433](https://pmc.ncbi.nlm.nih.gov/articles/PMC11259433/)), Sengupta's half or full lamella loss ([PLoS](https://journals.plos.org/ploscompbiol/article?id=10.1371/journal.pcbi.1013733)) and Jamann's 0–21 lamellae ([PMC12699038](https://pmc.ncbi.nlm.nih.gov/articles/PMC12699038/)). Severe lesions are modelled by removing the sheath from whole segments. **None interpolates c_m linearly between myelinated and bare values.** Taking Jamann's parameters (1 µF/cm² and 8.56 kΩ·cm² per membrane, 9 lamellae, axolemma 0.9 µF/cm² and 2.3 kΩ·cm²), the research team's arithmetic gives an effective internode c_m that rises only ×1.3 at 25 % lamella loss, ×1.9 at 50 %, ×3.5 at 75 % and ×17 at complete loss. Our thinning model (×1.72 c_m and ×0.565 r_m at s = 0.5) is close to Jamann's halving (×1.9, ×0.51). Our linear model's ×11.5 at s = 0.5 corresponds to about 97 % lamella loss on the Jamann curve. A caveat on units: in Jamann et al., a 9-lamella sheath counts about 18 membranes (C = 1/18 ≈ 0.055 µF/cm²), so the lamella convention behind our Goldman–Albus form should be checked.

This does not falsify H1. Demyelination still lowers r_m and raises c_m in every model. It does mean Eq. 3 is the outlier representation. The previous verification report reached the same conclusion from older sources: linear mixing fits an area-weighted patchy-bare lesion, not uniform thinning. The 2024–2026 convention now makes that reframing necessary rather than optional. No 2024–2026 experiment measured c_m or r_m in a partially demyelinated internode, so neither representation is empirically confirmed. Thinning is the convention, not a measurement.

The second own-model check transplanted Jamann's complete-loss ratios (c_m ×17, r_m ×1/68) onto our endpoints (c_m ×22.1, r_m ×1/313) for the lesion only (nodes unchanged) and reran `critical_severity` at j = 8. *Corrected December 2026: the first run also changed the node membrane, which raised every value; the numbers below are the lesion-only rerun.*

| m | linear (ours) | linear (Jamann endpoints) | thinning (ours) | thinning (Jamann endpoints) | active FH, linear / thinning (ours) |
|---|---|---|---|---|---|
| 1 | [0.184, 0.186] | [0.240, 0.242] | [0.824, 0.826] | [0.832, 0.834] | 0.995 / 0.995 |
| 2 | [0.096, 0.098] | [0.127, 0.129] | [0.695, 0.697] | [0.703, 0.705] | 0.985 / 0.989 |
| 3 | [0.068, 0.070] | [0.090, 0.092] | [0.609, 0.611] | [0.617, 0.619] | 0.970 / 0.983 |
| 4 | [0.055, 0.057] | [0.070, 0.072] | [0.553, 0.555] | [0.559, 0.561] | 0.940 / 0.977 |

**The H3 trend (longer lesion, lower s_c) survives in all four passive columns, but the absolute passive threshold does not.** With Jamann's endpoints the linear model's s_c rises about 1.3-fold, because Jamann's bare axolemma is about 4.6× less leaky than ours; the thinning values barely change. Most of the passive threshold comes from the capacitance rise, not the leak (capacitance-only lesion: s_c 0.19 / 0.098 / 0.056 for m = 1 / 2 / 4; leak-only: 0.94 / 0.88 / 0.80). Only Jamann's ratios were transplanted. Their model is a double cable of mouse L5 axons, and collapsing it onto a 1 µm single cable is an approximation. Sengupta et al. found periaxonal, tight-junction and myelin resistivities to have minimal effect on CV and λ_eff, with axoplasmic and membrane resistivity dominating ([PLoS](https://journals.plos.org/ploscompbiol/article?id=10.1371/journal.pcbi.1013733)). That makes the single-cable simplification defensible for trends, but not for absolute thresholds or for the node–internode voltage separation that Cohen-type double cables produce.

*Suggested replacement (lesion model, Section II/III):* "Eq. 3 mixes myelinated and bare cable properties linearly in $s$, which describes a lesion in which a fraction $s$ of the internodal membrane is fully bare. Recent models represent partial demyelination instead by uniform loss of lamellae in series with the axolemma [Ye2025, Jamann2025, ibanez2024, sengupta2025], which our thinning model follows; at $s=0.5$ it raises $c_m$ by 1.7, close to the 1.9 implied by the parameter set of [Jamann2025]. Neither representation has been measured in demyelinated tissue."

*Suggested addition (results or discussion, H3):* "The fall of $s_c$ with lesion length is robust to the bare-membrane endpoints: replacing ours ($c_m\times22$, $r_m\times1/313$) by those derived from the fitted parameters of [Jamann2025] ($\times17$, $\times1/68$) gives $s_c=0.24$–0.07 (linear) and 0.83–0.56 (thinning) for $m=1$–4. The absolute passive threshold depends on the assumed bare-membrane properties, mostly its capacitance, and should be read as relative."

## Active results gain support; H3, H4 and H5 need hedging

**Active block threshold.** Ye et al. need about 98.7–98.9 % myelin loss to block one internode with the same FH kinetics at 20 °C. If thinning-model s is read as fractional sheath loss, that is close to our active thinning s_c ≈ 0.995 for m = 1. Their two-sided case (about 2 % remaining, data not shown) blocking earlier than the one-sided case (1.1–1.3 %) is a weak active-model analogue of H3 ([PMC11827109](https://pmc.ncbi.nlm.nih.gov/articles/PMC11827109/)). The geometries differ (7 µm axon and 1000 µm internodes against our 1 µm and 100 µm), so the agreement is qualitative. Sengupta et al. show that adding paranodal Na⁺ channels largely offsets demyelination delays ([PLoS](https://journals.plos.org/ploscompbiol/article?id=10.1371/journal.pcbi.1013733)), and Jamann et al. give the bare segment 200 pS/µm² NaV ([PMC12699038](https://pmc.ncbi.nlm.nih.gov/articles/PMC12699038/)). An inexcitable lesion with fixed nodal channels is therefore a **conservative, pro-block** assumption, which should be said explicitly.

**H3** has no 2024–2026 counterpart: no paper found reports block threshold against lesion length. Sengupta et al. fix extent at 20 %, and Talidou & Lefebvre vary coverage statistically. H3 remains a model prediction, now shown to be robust to the endpoints. The network models make it useful: Mazzara et al. add a delay that is linear in lesioned tract fraction (γ·l), and that term did not significantly improve EDSS prediction (R² 0.28 → 0.30) ([PMC12048862](https://pmc.ncbi.nlm.nih.gov/articles/PMC12048862/)). Myelinex's nonlinear delay(s, m), which blows up near threshold, suggests why such linear terms may underperform. That is the research team's inference, not a claim from Mazzara et al.

**H4** faces mild tension. Sengupta et al. show CV tracking λ_eff linearly (R² = 0.88) under diffuse complete demyelination ([PLoS](https://journals.plos.org/ploscompbiol/article?id=10.1371/journal.pcbi.1013733)). That does not refute H4, which concerns mild focal lesions near s ≈ 0, but the paper must not imply that λ_eff is uninformative in general. Talidou & Lefebvre support the split between delay and block: mean delay of surviving axons barely changes with excitability threshold while failure rate rises ([eNeuro](https://www.eneuro.org/content/12/2/ENEURO.0402-24.2025)). Clinically, remyelination trials resolve ms-scale VEP latency changes with no EDSS change. One example is the CCMR One follow-up, −7.79 ms ([PMC11290016](https://pmc.ncbi.nlm.nih.gov/articles/PMC11290016/)); CCMR Two reported −1.2 ms in a conference report only ([Medicom](https://conferences.medicom-publishers.com/specialisation/neurology/ectrims-2025/small-remyelinating-effect-of-metformin-plus-clemastine-2/)). This supports "timing is sensitive" by analogy, but EDSS is not λ_eff. P100 latency also tracks GCIPL, white-matter FA and LGN volume ([PubMed 38461596](https://pubmed.ncbi.nlm.nih.gov/38461596/)), and TMS–EEG latencies did not slow in RRMS ([Brain Commun](https://academic.oup.com/braincomms/article/8/1/fcag028/8451041)). So "delay as an early marker of mild myelin loss" must stay hedged and pathway-specific. Trial effects of 1–8 ms over a whole visual pathway also mean that a single modelled lesion's µs-to-sub-ms delay must not be mapped onto a P100 shift.

*Suggested replacement (H4 / benefits):* "In our model, delay and the passive safety-factor proxy respond to mild focal lesions before $\leff$ does; under diffuse severe demyelination $\leff$ and CV co-vary closely [sengupta2025], so the ranking holds only for mild lesions and our definitions. Evoked-potential latency is a sensitive endpoint in remyelination trials [McMurran2024] but also reflects axonal damage [Papadopoulou2024]; we therefore propose timing measures as candidate, not specific, markers. Whole-brain MS models already infer slowed conduction from MEG [Sorrentino2024, Mazzara2025]; a cable model could supply the nonlinear lesion-to-delay relation they currently assume to be linear."

**H5** is already hedged in the paper as a property of the lesion model. The 2025 neuropathology review adds a direct counterpoint: "axons with the smallest diameters may be particularly vulnerable to degeneration in MS", and spared axons swell ([PMC12336099](https://pmc.ncbi.nlm.nih.gov/articles/PMC12336099/)). Degeneration and conduction block are different endpoints, so this does not contradict the model result, but the citation belongs next to smith1994 and deluca2004. *Suggested addition:* "...and recent neuropathology reports that the smallest axons are lost preferentially in MS white matter [MunozGonzalez2025]; conduction failure at a lesion and axonal loss are different endpoints."

**PINN and fd_fit.** The 2025–2026 inverse-PINN literature now names our failure mode. Accurate field reconstruction with a wrong physical parameter is diagnosed by Zhang & Tao ([arXiv](https://arxiv.org/abs/2608.15373), abstract only), and "parameter compensation" by Hu et al. ([arXiv](https://arxiv.org/abs/2607.05271), abstract only). Vanilla PINN loss imbalance on FitzHugh–Nagumo and Fisher–KPP is fixed by constrained optimisation in PINNverse ([arXiv](https://arxiv.org/html/2504.05248)). Our specific symptom, the network absorbing the amplitude so r_a and D stay near the initial guess, is our own observation; the phrase "stuck at initial guess" was not found in these sources. Jaxley's success comes from gradients through a numerical solver with a known stimulus, bounded reparametrisation and summary-statistic losses, and it still reports degeneracy and local minima ([PMC12695658](https://pmc.ncbi.nlm.nih.gov/articles/PMC12695658/)). That is the same strategy as `fd_fit.py`, so the recommendation stands, with the ~1 % recovery limited to synthetic, known-stimulus data. One preprint, Wei et al. 2026 (Morris–Lecar ODEs, abstract only), claims PINN robustness to poor initial guesses ([arXiv](https://arxiv.org/abs/2603.08742)), so the paper should keep "in our implementation". No 2024–2026 PINN paper on the passive cable equation was found. *Suggested addition:* "This matches the parameter-compensation failure reported for inverse PINNs [Almanstotter2025]; the successful route, gradient-based fitting through a numerical solver with a known stimulus, is the one taken by recent differentiable neuron simulators [Deistler2025]. Constrained loss balancing [Almanstotter2025] is an untested remedy."

**Novelty.** No paper in the sample combines the four elements of Myelinex. The narrowed claim holds, but it should name Ye et al. as the nearest active single-fibre severity sweep. *Suggested addition to the gap statement:* "Among 2024–2026 models we surveyed, the closest are active: a single-internode severity sweep with FH nodes [Ye2025], focal lesions near branch points [sengupta2025], and stochastic sheath coverage [Talidou2025]. None varies severity, length and location jointly with a critical-severity bracket, and none cross-validates analytic, FD and independent solvers."

## Verdict list

| Status | Item |
|---|---|
| **Stands** | Three-way verification and second-order convergence (no 2024–2026 counterpart; a methodological contribution) |
| **Stands** | Narrowed novelty claim, hedged as "among the models we surveyed" and now citing Ye 2025, Talidou 2025 |
| **Stands, strengthened** | H1 direction (r_m down, c_m up); every recent model agrees |
| **Stands, strengthened** | Active s_c ≥ 0.94 and "passive relay underestimates safety margin" (Ye 2025: block only at about 98.7–98.9 % loss) |
| **Stands, strengthened** | H3 trend (robust to Jamann endpoints; weak active analogue in Ye's two-sided case) |
| **Stands, strengthened** | Single-hop result (Table X): no exit-specific asymmetry; recent papers explain failure by current loss |
| **Stands, strengthened** | PINN negative result and fd_fit recommendation (PINNverse, Zhang & Tao, Jaxley) |
| **Needs hedging** | Absolute passive s_c values (shift about 1.3× with Jamann endpoints; set mostly by the capacitance rise; present them as relative) |
| **Needs hedging** | Eq. 3 as the primary lesion model; present it as patchy bare membrane, with thinning as the field convention |
| **Needs hedging** | H4 (limit to mild focal lesions; cite CV–λ_eff co-variation; latency not myelin-specific) |
| **Needs hedging** | H5 (add Muñoz González 2025; different endpoint from degeneration) |
| **Needs hedging** | "Benefits" (timing markers are candidates and pathway-specific; no mapping of single-lesion µs delays onto VEP ms shifts) |
| **Needs hedging** | Inexcitable lesion is a conservative, pro-block assumption (paranodal/internodal Na⁺ in Sengupta 2025, Jamann 2025) |
| **Correction** | Active failure site: "inside or at the entrance, not at its exit" → first node downstream of a demyelinated internode near threshold, entrance only at s = 1 (active section iii, H2 table row, abstract/conclusion if repeated, deck slide) |
| **Correction** | The goldstein1974 "load mismatch at entrance" framing of the active failure; replace with current loss at the first under-supplied node |
| **Check** | Lamella convention in the Goldman–Albus form (wraps vs membranes; Jamann counts about 2 membranes per lamella) |

## Recommended references (BibTeX)

The 10 entries below all have DOI or venue confirmed in the notes. Sengupta 2025 and Ibañez 2024 are already in `refs.bib` and are not repeated. Two entries are preprints and are labelled. Author lists marked "and others" were only partly captured and must be completed from the publisher page.

```bibtex
@article{Ye2025,
  author  = {H. Ye and Y. Chen and J. Chen and J. Hendee},
  title   = {Restore axonal conductance in a locally demyelinated axon with electromagnetic stimulation},
  journal = {J. Neural Eng.},
  volume  = {22},
  number  = {1},
  pages   = {016042},
  year    = {2025},
  doi     = {10.1088/1741-2552/adb213}
}

@article{Jamann2025,
  author  = {N. Jamann and J. S. Montijn and N. Petersen and R. Lokhorst and D. van den Burg and M. Balemans and S. L. W. Driessens and J. A. Heimel and M. H. P. Kole},
  title   = {Layer 5 myelination gates corticothalamic coincidence detection},
  journal = {Nat. Commun.},
  volume  = {16},
  pages   = {10922},
  year    = {2025},
  doi     = {10.1038/s41467-025-66157-1}
}

@article{Talidou2025,
  author  = {A. Talidou and J. Lefebvre},
  title   = {Spatial heterogeneity in myelin sheathing impacts signaling reliability and susceptibility to injury},
  journal = {eNeuro},
  volume  = {12},
  number  = {2},
  pages   = {ENEURO.0402-24.2025},
  year    = {2025},
  doi     = {10.1523/ENEURO.0402-24.2025}
}

@article{Deistler2025,
  author  = {M. Deistler and K. L. Kadhim and M. Pals and J. Beck and Z. Huang and M. Gloeckler and J. K. Lappalainen and C. Schr{\"o}der and P. Berens and P. J. Gon{\c{c}}alves and J. H. Macke},
  title   = {Jaxley: differentiable simulation enables large-scale training of detailed biophysical models of neural dynamics},
  journal = {Nat. Methods},
  volume  = {22},
  number  = {12},
  pages   = {2649--2657},
  year    = {2025},
  doi     = {10.1038/s41592-025-02895-w}
}

@misc{Almanstotter2025,
  author = {M. Almanst{\"o}tter and R. Vetter and D. Iber},
  title  = {{PINNverse}: Accurate parameter estimation in differential equations from noisy data with constrained physics-informed neural networks},
  note   = {arXiv:2504.05248 (preprint, not peer reviewed)},
  year   = {2025},
  doi    = {10.48550/arXiv.2504.05248}
}

@article{Sorrentino2024,
  author  = {P. Sorrentino and A. Pathak and A. Ziaeemehr and others},
  title   = {The virtual multiple sclerosis patient},
  journal = {iScience},
  volume  = {27},
  number  = {7},
  pages   = {110101},
  year    = {2024},
  doi     = {10.1016/j.isci.2024.110101},
  note    = {Complete author list from publisher page}
}

@article{Mazzara2025,
  author  = {C. Mazzara and A. Ziaeemehr and E. {Troisi Lopez} and others},
  title   = {Mapping brain lesions to conduction delays: the next step for personalized brain models in multiple sclerosis},
  journal = {Hum. Brain Mapp.},
  volume  = {46},
  number  = {7},
  pages   = {e70219},
  year    = {2025},
  doi     = {10.1002/hbm.70219},
  note    = {Complete author list from publisher page}
}

@article{McMurran2024,
  author  = {C. E. McMurran and T. Mukherjee and J. W. L. Brown and A. J. Coles and N. G. Cunniffe},
  title   = {Bexarotene leads to durable improvements in {VEP} latency: follow-up of {CCMR} One},
  journal = {Mult. Scler.},
  volume  = {30},
  number  = {8},
  pages   = {1066--1071},
  year    = {2024},
  doi     = {10.1177/13524585241233177},
  note    = {Confirm exact title wording (VEP may be spelled out) on the publisher page}
}

@article{MunozGonzalez2025,
  author  = {G. {Mu{\~n}oz Gonz{\'a}lez} and B. A. {'t Hart} and M. Bugiani and J. R. Plemel and G. J. Schenk and G. Kooij and A. Luchicchi},
  title   = {A focus on the normal-appearing white and gray matter within the {MS} brain: a link to smoldering progression},
  journal = {Acta Neuropathol.},
  volume  = {150},
  number  = {1},
  year    = {2025},
  doi     = {10.1007/s00401-025-02923-1},
  note    = {Article number not captured; add from publisher page}
}

@article{OssoHughes2024,
  author  = {L. A. Osso and E. G. Hughes},
  title   = {Dynamics of mature myelin},
  journal = {Nat. Neurosci.},
  volume  = {27},
  number  = {8},
  pages   = {1449--1461},
  year    = {2024},
  doi     = {10.1038/s41593-024-01642-2}
}
```

Optional entries, if the H4 hedging uses them: Papadopoulou et al. 2024, *Clin Neurophysiol* 161:122–132, doi:10.1016/j.clinph.2024.02.020 (title and full author list were not captured; take them from PubMed 38461596), and Leodori et al. 2026, "TMS–EEG signatures of motor network dysfunction in multiple sclerosis," *Brain Commun* 8(1):fcag028, doi:10.1093/braincomms/fcag028 (author list partial). Zhang & Tao 2026 (arXiv:2608.15373) and Wei et al. 2026 (arXiv:2603.08742) were read as abstracts only; cite them as preprints if at all. **Abdollahi & Prescott, J Neurosci 44(26):e0569242024 (2024) is excluded.** Its page returned HTTP 403, its content is known only from search snippets, and it does not appear to model lesions. CCMR Two is known only from a conference report and a protocol paper, so cite its result only as "reported at ECTRIMS 2025" if at all. The Nadimi et al. 2026 bioRxiv preprint on double-cable DBS models contains no demyelination and is not needed.

## Limits of this search

This was a sample of the literature, not a systematic review. The searches covered four themes, with roughly 20 and 16 tool calls logged for the two themes that recorded a count. PubMed and Google Scholar were not queried directly. No "cited by" pass was made on Naud & Longtin 2019, Sengupta 2025 or Ibañez 2024, which is the most likely way to find a missed 2026 paper, and in particular one that tests exit-specific block. IEEE EMBC/NER proceedings and bioRxiv 2025–2026 were not searched systematically. Several items rest on abstracts or snippets: Zhang & Tao, Hu et al., Wei et al., the 2026 VEP cohort in *Medicina*, Şaylı & Coombes 2024, and the body text of Nguyen & Lefebvre 2026, which one note read in full and another found unreadable. The J Neurosci double-cable paper could not be fetched. Ye et al. report an internally inconsistent block threshold (1.1 % vs 1.3 %) and show no data for the two-sided case. The Jamann-derived fold-changes are the research team's arithmetic on published model parameters, not measurements. The own-model check transplants only their ratios onto a single cable. No 2024–2026 paper was found on explicit paranodal detachment in a single fibre, on temperature dependence of block (relevant to our assumed 20 °C), on PINN recovery of passive cable parameters, or on MRI-derived per-tract CV in MS, so silence on those topics reflects the search as much as the field.

## Conclusion

The 2024–2026 literature makes Myelinex more defensible, but it forces a different emphasis. The active extension, previously a robustness check, is now the part with a direct peer: an FH single-internode model reaches the same near-total-loss threshold and the same downstream failure site. That turns the failure-site correction into a point of agreement and gives H2 a cleaner statement, current starvation at the first under-supplied node, which the full-cable single-hop test then separates from exit-specific mismatch. That is the test Naud & Longtin asked for and that no recent paper has done.

The passive headline numbers should be presented as a lever rather than as predictions. The endpoint rerun shows that the passive critical severity is controlled mainly by how leaky bare axolemma is assumed to be. Every field model that fixes this parameter (Jamann 2025 fits 2.3 kΩ·cm²) pushes s_c upward, while the length trend survives unchanged. The most valuable addition is one the network papers point to: a nonlinear lesion-to-delay function, delay(s, m) with its near-threshold blow-up, that could replace the linear γ·l term whole-brain MS models currently use. This remains a proposal and has not been tested.
