# Myelinex: complete research outline

This is a self-contained summary of everything done in the Myelinex project. It is the quickest way to understand the whole project.

- **Sources:** every number below is copied from `paper/main.tex`, which is the corrected final paper. Where the semi-final draft (`Myelinex_Semi Final.pdf`) differs, the final value is used; `paper/CORRECTIONS.md` lists the differences.

---

## 0. One-paragraph summary
Multiple sclerosis (MS) damages the myelin sheath that insulates nerve fibres. Signals slow down and, when the damage is severe, stop altogether (conduction block).

Myelinex models one nerve fibre (axon) as a leaky electrical cable. The cable equation, a partial differential equation, is solved with different coefficients for:
- healthy myelinated segments;
- nodes of Ranvier;
- one demyelinated lesion.

The project asks how the lesion's **severity s**, **length m** and **location j** change three things:
- the **signal delay**;
- the **safety margin** (the safety factor, SF);
- the **point of failure** (the critical severity, s_c).

The solver is checked three ways:
- against exact mathematical solutions;
- against an Octave re-implementation of the same scheme (a check of the code);
- against the NEURON simulator.

Two extensions follow:
- real ion-channel nodes, using the Frankenhaeuser–Huxley model;
- learning the model's parameters from data, with a PINN compared against a classical fit.

**Take-home:** mild demyelination slows nerve signals long before it blocks them, and longer lesions fail at far lower damage. In the model, timing changes before the length constant does, so timing is the earliest model marker (µs at one lesion, so not directly a clinical ms marker). The model is a research and teaching tool for trends, **not** a clinical predictor.

## 1. Context
- **Who:** the Myelinex team, Biomedical Engineering, Cairo University (Giza, Egypt). PDE course research project.
- **Team:** Abdallah Saeed Abdulhadi · Kareem Fareed Abdelrahman Fahme · Ahmad Muhammad Ahmad Abdulqader · Mohamed Sayed Abdulmajeed Ahmed · Yassen Mohamed Ahmed Abdelaziz · Mohamed Elnefary.
- **Deliverables already produced:**
  - IEEE-style paper (`paper/main.pdf`);
  - longer report (`report/report.pdf`);
  - plain-language explainers in English and Arabic (`explainer/explainer_en.pdf`, `explainer/explainer_ar.pdf`);
  - an A0 poster (`poster/Myelinex_poster_A0.pdf`);
  - a 19-slide web deck (`presentation/deck/`);
  - a source-verification report (`reports/Myelinex source verification.md`);
  - a 2024–2026 literature survey (`reports/Recent demyelination modelling 2024 2026.md`).

## 2. Biology primer (for narration)
- **Axon:** the long output fibre of a neuron. The electrical signal travels *inside* it, carried by the voltage across its membrane.
- **Myelin:** a fatty sheath wrapped around the axon in segments called **internodes**.
  - It acts as insulation: much higher membrane resistance r_m, much lower membrane capacitance c_m.
  - So little current leaks out and little charge is needed to change the voltage.
- **Nodes of Ranvier:** short gaps between the myelin segments.
  - They are about 1 µm long here, against 100 µm internodes.
  - The membrane there is bare and full of ion channels.
- **Saltatory conduction:** the impulse is regenerated at each node, and the current spreads passively through the insulated internode to the next node. So the signal effectively "jumps" node to node, which is fast and efficient.
- **MS / demyelination:** the immune system damages myelin. Current leaks out and extra charge is needed, so the next node is reached later and with less voltage. Signals slow down; if too little arrives, the next node never fires and the signal is **blocked**.

### Glossary
| Term | Meaning in this project |
|---|---|
| u(x,t) | membrane voltage above rest (mV) |
| r_m | membrane resistance per length; high = good insulation |
| c_m | membrane capacitance per length; high = more charge needed |
| r_a | axial (internal) resistance of the axon core |
| λ = √(r_m/r_a) | length constant: how far a voltage spreads before decaying (689 µm myelinated, 38.9 µm bare) |
| τ = r_m·c_m | time constant (0.468 ms myelinated, 33 µs node) |
| s | lesion severity, 0 = healthy, 1 = completely bare |
| m | lesion length, number of damaged internodes in a row (1–4) |
| j | lesion location, the node where the lesion starts (default 8) |
| span delay | time for the signal to cross the lesion (node j → node j+m) |
| SF (safety factor) | peak voltage reaching a node ÷ firing threshold; < 1 = that node fails. A passive proxy, so only changes vs healthy matter |
| λ_eff | effective length constant of the first lesioned internode |
| s_c | critical severity: the smallest s at which any node fails (block) |

## 3. Research question and gap
- **Question:** how do the **severity s, length m and location j** of one demyelinated segment change the delay, the safety factor, λ_eff, and where and when conduction fails?
- **"Three knobs in, three quantities out":**
  - knobs: s, m, j;
  - outputs: delay (and the velocity proxy), safety factor, critical severity, with λ_eff as well.
- **Literature context:**
  - Active-membrane models have studied demyelination since Koles & Rasminsky (1972). They found conduction continues until myelin is thinned below 2.7 % of normal.
  - Others: Waxman & Brill 1978, Hines & Shrager 1991, Stephanova et al. 2006–07.
  - Recent work:
    - Sengupta et al. 2025: multicompartment NEURON, where λ_eff and velocity fall together.
    - Ibañez et al. 2024.
    - Ye et al. 2025: Frankenhaeuser–Huxley nodes, delayed below about 10 % of normal sheath, blocked below about 1–2 %.
    - Talidou et al. 2025.
    - Jamann et al. 2025: double-cable fitted to in-vivo cuprizone data.
  - Naud & Longtin 2019 is a Green's-function plus stochastic threshold model of weak demyelination. Its resistance/capacitance direction was fixed in **two published corrections**.
  - Schmidt & Knösche 2019 is a spike-diffuse-spike threshold relay; this project's relay and parameters follow it.
- **Gap (narrowed, honest version):** no study in the reviewed literature has done all three of the following together:
  - varied severity, length and location jointly **in a deterministic passive piecewise cable**;
  - related them to λ_eff, a threshold-crossing delay and a passive safety-factor proxy;
  - cross-validated analytic, finite-difference and independent-simulator solutions on the same problem.

## 4. The model
### Equations
- **Cable equation** (`presentation/equations/eq_cable.png`):
  `c_m(x) ∂u/∂t = ∂/∂x( (1/r_a(x)) ∂u/∂x ) − u/r_m(x) + i_s(x,t)`

  Each term:
  - **capacitive (left side):** charging the membrane;
  - **axial / diffusion:** current flowing along the core;
  - **leak:** current escaping through the membrane;
  - **source:** injected current.
- **Lesion, linear mixing** (`eq_lesion.png`, paper Eq. 3, this work's own choice):
  `r_m^d = (1−s) r_m^my + s r_m^bare`, `c_m^d = (1−s) c_m^my + s c_m^bare`, with r_a unchanged.

  This reads as a *patchy* lesion in which a fraction s of the membrane is bare. At s = 0.5, c_m rises ×11; at s = 1, ×22.
- **Lesion, uniform sheath thinning** (sensitivity model): the sheath thickness is scaled by (1−s), using Goldman–Albus forms in series with the bare axolemma. It has the same end points, but c_m rises only ×1.7 at s = 0.5.
- **Boundary and initial conditions** (`eq_bc.png`):
  - sealed ends, ∂u/∂x = 0 at both ends;
  - rest at t = 0, u(x,0) = 0;
  - injection at a node is a flux condition, u_x = −r_a·i(t);
  - u and the axial current are continuous at every interface.

### Parameters (axon diameter d = 1 µm, g-ratio 0.6, from Schmidt & Knösche 2019)
| Quantity | Internode | Bare / node |
|---|---|---|
| c_m (pF/cm) | 7.05 | 156 |
| r_m (MΩ·cm) | 66.4 | 0.212 |
| λ (µm) | 689 | 38.9 |
| τ | 0.468 ms | 33 µs |
| length (µm) | 100 | 1 |

Shared values:
- r_a = 14.0 GΩ/cm;
- threshold θ = **20 mV** above rest (borrowed from Naud & Longtin);
- each firing node injects a Hann pulse I_p sin²(πt/T_p) with **I_p = 157 pA** and **T_p = 0.1 ms**.

### The threshold relay (how a "signal" travels in the passive model)
- 19 nodes, numbered 0–18, spaced 101 µm apart. Node 0 fires at t = 0.
- When the voltage at a node first reaches 20 mV, that node fires: it injects the same 157 pA, 0.1 ms pulse once.
- The cable is linear, so the total response is the sum of the single-node pulse responses (superposition).
- **Lesion geometry:** a lesion (j, m) covers internodes j … j+m−1. The **entrance node** is j and the **exit node** is j+m. The default is j = 8.
- **Important honesty point:** this passive relay is *not* a real action potential. Delay and velocity are **proxies**. Only trend directions are compared with the literature.

## 5. Methods
1. **Analytic solutions:**
   - Steady state of a uniform sealed cable: u = I₀ r_a λ cosh((L−x)/λ)/sinh(L/λ).
   - Separation of variables / Fourier cosine series for the transient, with a closed form for the Hann pulse.
   - **Transfer matrix** for the piecewise steady state.
   - **Piecewise eigenfunction expansion** for the transient: 400 modes; roots found by a sign scan plus Brent's method. Eigenfunction norms are integrated *exactly*; numerical quadrature had been the main error source.
2. **Finite differences:**
   - Vertex-centred grid.
   - Crank–Nicolson time stepping with Rannacher start-up: 4 backward-Euler steps at pulse on/off, to kill oscillations.
   - Pre-factorised sparse LU.
   - Relay settings: h = 0.5 µm, Δt = 0.5 µs, 1 ms window.
   - Implemented in Python (`myelinex_core.py`) **and re-implemented line by line in GNU Octave** (checks the code, not the discretisation) (`cable_fd_check.m`).
3. **Independent simulator:** the relay chain was rebuilt in **NEURON 9.0.2** (`neuron_check.py`).
4. **Parameter study:** sweeps of s, m, j, diameter, r_m and r_a. **Bisection** on s finds s_c (bracket width 1/1024).
5. **Sensitivity analyses:**
   - lesion model (linear mixing vs thinning);
   - single-hop exit/entrance asymmetry test;
   - alternative bare-membrane endpoints from Jamann et al. 2025.
6. **Extensions:**
   - active Frankenhaeuser–Huxley nodes (`active_nodes.py`);
   - parameter estimation, PINN (`pinn.py`) vs least-squares FD fit (`fd_fit.py`).
7. **Tools:** Python (NumPy, SciPy, Matplotlib, Jupyter), GNU Octave, NEURON, PyTorch, Docker, LaTeX. Everything is reproduced by `results_notebook.ipynb`.

## 6. Results (exact numbers)

### 6.1 Verification: the solver is right (Fig. 1, Fig. 2; paper Tables II–IV)
- **Grid convergence:**
  - relative L² error 9.27×10⁻³ (N = 25) → 3.51×10⁻⁵ (N = 400), order 2.00–2.02, for λ = 689 µm;
  - for λ = 488 µm (s = 0.5): 1.85×10⁻² → 7.01×10⁻⁵.
  - **Octave gives identical errors to all digits.**
- **Uniform transient:** the cosine series (800 terms) and FD agree to 1.4×10⁻⁵, 1.2×10⁻⁵ and 5.4×10⁻⁶ at x = 100, 300, 600 µm.
- **Three-segment cable** (500/200/500 µm, healthy–lesion–healthy):

  | s | λ_d (µm) | steady rel. L² | transient max | peak at 300 µm, eigen = FD (mV) |
  |---|---|---|---|---|
  | 0.05 | 671 | 1.98×10⁻⁷ | 5.3×10⁻⁵ | 15.00 |
  | 0.5 | 488 | 2.47×10⁻⁷ | 6.0×10⁻⁵ | 14.21 |
  | 0.99 | 79 | 3.58×10⁻⁶ | 2.7×10⁻⁴ | 13.96 |

  Octave transient peaks at x = 0, 300, 500, 700, 900 µm (s = 0.99): 44.65, 13.96, 2.673, 0.2374, 0.1805 mV, identical to Python.
- **NEURON 9.0.2:**

  | Case | pulse rel. L² | max \|Δt_n\| | nodes fired FD / NEURON |
  |---|---|---|---|
  | healthy | 9.4×10⁻⁵ | 1.7 µs | 19/19 |
  | s = 0.05, m = 2 | 3.8×10⁻⁴ | 2.2 µs | 19/19 |
  | s = 0.1, m = 2 | 6.7×10⁻⁴ | 2.8 µs | 10/10 |

  **The same nodes fire; firing times agree within 3 µs.**
- **Relay grid convergence:** t₁₀ (s = 0.05, m = 2) = 409.5, 406.3, 405.6 µs for h = Δt = 1, 0.5, 0.25.

### 6.2 Healthy reference
- The signal propagates along all 19 nodes.
- Delay from node 8 to node 10 is **57.8 µs**, so CV ≈ **3.49 m/s** (a proxy).
- SF rises from 1.1 at node 1 to about 1.5 mid-chain.

### 6.3 Slowing before block: severity (Fig. 3; Table V; m = 2, lesion on internodes 8–9)
| s | λ_d (µm) | λ_eff (µm) | SF₈ | SF₁₀ | span delay (µs) | CV (m/s) | first failed node |
|---|---|---|---|---|---|---|---|
| 0 | 689 | 325 | 1.47 | 1.50 | 57.8 | 3.49 | none |
| 0.02 | 682 | 325 | 1.40 | 1.37 | 67.7 | 2.99 | none |
| 0.05 | 671 | 325 | 1.31 | 1.20 | 85.0 | 2.38 | none |
| 0.1 | 653 | 323 | 1.19 | **0.99** | — | — | 10 (exit) |
| 0.2 | 616 | 321 | 1.03 | 0.54 | — | — | 9 (inside) |
| 0.3 | 577 | 317 | 0.92 | 0.32 | — | — | 8 (entrance) |
| 0.5 | 488 | 307 | 0.79 | 0.24 | — | — | 8 |
| 0.9 | 221 | 218 | 0.62 | 0.13 | — | — | 8 |
| 1 | 39 | 39 | 0.26 | 0.00 | — | — | 7 (before lesion, SF₇ = 0.997) |

- **Headline:** span delay **+17 % at s = 0.02** and **+47 % at s = 0.05**, and the signal still passes. Block starts at s ≈ 0.1.
- **The failure point moves upstream as s grows:** exit node → inside → entrance → before the lesion.
- **Why it blocks:** mainly the extra capacitance of the lesion (×11 at s = 0.5). The nodes must charge a much larger capacitance with the same current.
- **H4 result:** λ_eff hardly changes up to s ≈ 0.3 and collapses only for s ≥ 0.9. **Delay and SF react to mild loss long before λ_eff does.**
- **Caveat:** real demyelinated fibres slow by more than 10× before blocking; the passive linear-mixing model only gives +47 %. See 6.6 and 6.9.

### 6.4 Longer lesions fail first; location not settled (Fig. 4; Tables VI–VII)
| m | 1 | 2 | 3 | 4 |
|---|---|---|---|---|
| s_c (passive, linear) | **0.184** | 0.097 | 0.069 | **0.055** |

- **Location** (s = 0.1, m = 2):

  | j | SF_j | first failed node |
  |---|---|---|
  | 3 | 0.96 | 3 |
  | 5 | 1.10 | 6 |
  | 8 | 1.19 | 10 |
  | 11 | 1.22 | none |

  Location matters mainly through how many upstream nodes have already fired. Much of this is a **finite-chain effect**, and s_c was never computed against location, so it is *not* a physiological prediction and does **not** show that location matters less than severity or length. (Earlier poster/video wording "location matters little / changes s_c very little" was an overclaim.)

### 6.5 Diameter and resistances (Table VIII; s = 0.1, m = 2)
| Case | healthy | with lesion |
|---|---|---|
| d = 0.5 µm | propagates | propagates (span 84 µs) |
| d = 1 µm (base) | propagates | blocked at node 10 |
| d = 2 µm | propagates | blocked at node 9 |
| r_m ×2 | propagates | propagates (span 81 µs) |
| r_m ×0.5 | fails at node 1 | — |
| r_a ×0.5 | fails at node 1 | — |
| r_a ×2 | propagates | blocked at node 9 |

**H5 (thicker axons more vulnerable) is a property of the lesion model**: c_bare ∝ d while the node length is fixed. The literature leans the other way.

### 6.6 Lesion-model sensitivity: linear mixing vs uniform thinning (Table IX)
| s | c_m^d/c_m^my, linear | SF₁₀ | failed | c_m^d/c_m^my, thinning | SF₁₀ | failed |
|---|---|---|---|---|---|---|
| 0.1 | 3.1 | 0.99 | 10 | 1.08 | 1.46 | none |
| 0.3 | 7.3 | 0.32 | 8 | 1.31 | 1.38 | none |
| 0.5 | 11.5 | 0.24 | 8 | 1.72 | 1.24 | none |
| 0.7 | 15.8 | 0.18 | 8 | 2.59 | 1.00 | 10 |
| 0.9 | 20.0 | 0.13 | 8 | 6.03 | 0.29 | 8 |
| 0.99 | 21.9 | 0.04 | 8 | 17.3 | 0.05 | 8 |

s_c by lesion length:

| m | linear | thinning |
|---|---|---|
| 1 | 0.184 | 0.825 |
| 2 | 0.097 | 0.696 |
| 3 | 0.069 | 0.611 |
| 4 | 0.055 | 0.553 |

- **Message:** with thinning, a two-internode lesion conducts up to s ≈ 0.7 (sheath at 30 % thickness). s_c rises 4.5–10×, but **the direction (s_c falls with m) is unchanged**.
- "Block at s ≈ 0.1" is a statement about *patchy bare membrane*, not thin myelin. These are two different representations of demyelination and give different numbers.

### 6.7 Alternative bare-membrane endpoints, Jamann et al. 2025 (`results/sc_jamann_endpoints.json`, Limitations section)
With bare-membrane ratios c_m ×17 and r_m ×1/68 (instead of ×22 and ×1/313), changing the lesion only (corrected Dec 2026; the earlier run also changed the nodes):

| m | 1 | 2 | 3 | 4 |
|---|---|---|---|---|
| s_c, linear | 0.24 | 0.13 | 0.091 | 0.071 |
| s_c, thinning | 0.83 | 0.70 | 0.62 | 0.56 |

**Same trend.** The absolute passive s_c depends on the endpoints. The thinning model's ×1.7 at s = 0.5 is close to the ×1.9 implied by halving the lamellae in Jamann et al.

### 6.8 Single-hop test of the exit/entrance asymmetry (Table X)
- **Setup:** fire node 8 and measure the peak at node 9 (healthy hop = 11.71 mV). Put a one-internode lesion behind the source (internode 7), between source and receiver (internode 8), or beyond the receiver (internode 9).

  | s | behind source | between | beyond receiver |
  |---|---|---|---|
  | 0.05 | 0.898 | 0.874 | 0.898 |
  | 0.1 | 0.817 | 0.772 | 0.817 |
  | 0.3 | 0.625 | 0.517 | 0.625 |
  | 0.5 | 0.528 | 0.384 | 0.528 |
  | 1 | 0.308 | 0.047 | 0.308 |

- **Message:**
  - "Behind" and "beyond" attenuate identically (to three digits), because of reciprocity and mirror symmetry; damage between the two nodes is always worst.
  - **No exit-specific asymmetry in a full passive cable**, contrary to the lumped argument of Naud & Longtin, who had asked for exactly this test.
  - The relay's exit-node failure at s = 0.1 comes from the cumulative drive of all upstream nodes.

### 6.9 Active Frankenhaeuser–Huxley (FH) nodes (Fig. 6; Tables XII–XIII)
- **Setup:**
  - Each node is given the FH 1964 ion-channel membrane: Na, K and non-specific currents, gates m, h, n, p, C_m = 2 µF/cm², an assumed 20 °C.
  - The internodes and the lesion stay passive.
  - IMEX time stepping.
  - Node 0 is driven by 500 pA (157 pA only reaches 25 mV).
  - A node fires when it crosses +50 mV.
- **Membrane check:** matches FH 1964 (peaks within 1 %, max rates of rise within 1.3 %).

  | Case | peak (mV), here / FH | max dV/dt (V/s), here / FH |
  |---|---|---|
  | standard | 115.1 / 114.6 | 1928 / 1904 |
  | C_m doubled | 114.6 / 113.9 | 1491 / 1483 |
  | P̄_Na halved | 107.5 / 106.6 | 1276 / 1264 |
- **Healthy chain:** real action potentials (peak 111 mV) at **CV = 2.69 m/s** (converged: 2.67, 2.68, 2.69). This is close to the passive proxy of 3.49 m/s, so the relay captures the timescale but not the safety margin.
- **Lesion (m = 2):** span delay grows from **75 → 385 µs (5×)** at s = 0.95 before block.

  | s | 0 | 0.5 | 0.9 | 0.95 |
  |---|---|---|---|---|
  | span, linear (µs) | 75.1 | 210.7 | 331.9 | 384.5 |
  | span, thinning (µs) | 75.1 | 87.2 | 159.3 | 223.3 |

  Failure appears only at s = 0.99 (node 9) and s = 1 (entrance node 8).
- **s_c, active vs passive:**

  | m | 1 | 2 | 3 | 4 |
  |---|---|---|---|---|
  | active, linear | **0.995** | 0.985 | 0.970 | **0.940** |
  | active, thinning | 0.995 | 0.989 | 0.983 | 0.978 |
  | passive, linear | 0.184 | 0.097 | 0.069 | 0.055 |
  | passive, thinning | 0.825 | 0.696 | 0.611 | 0.553 |
- **Message:**
  1. The *directions* survive with real action potentials: slowing before block, and s_c falling with length.
  2. The *magnitude* does not. An FH node delivers far more charge than the 157 pA pulse, so the passive relay greatly **underestimates the safety margin**: it is a conservative proxy, and its s_c values are relative, not absolute.
  3. Just past the block threshold, failure is at **the first node downstream of a demyelinated internode**, the same as Ye et al. 2025. This is current-loss failure, not an exit-specific mismatch. Only a fully bare lesion stops the signal at the entrance.

  Active results agree with Koles & Rasminsky 1972 and Ye et al. 2025: conduction persists until the myelin is almost gone.

### 6.10 Inverse problem: PINN vs least-squares fit (Fig. 5; Table XI)
- **Task:** recover r_m, r_a, c_m (equivalently λ, τ) from N_d sparse noisy voltage samples of a uniform myelinated cable (L = 1 mm, T = 1 ms).
- **PINN design:**
  - Soft penalties failed: 37 % field error even on the forward problem.
  - So a **hard-constrained** network was built, with the injected flux, sealed ends and initial condition built into the ansatz.
  - Loss = data + PDE residual. It learns log D, log k, log a; parameters are frozen for the first third of training.
  - It **solves the forward problem to 0.9 %**.
- **Results** (N_d = 400, 1 % noise unless stated; errors in %):

  | Case | r_m | r_a | c_m | λ | τ |
  |---|---|---|---|---|---|
  | PINN, start at truth | −5.9 | −5.0 | +5.8 | −0.5 | −0.4 |
  | PINN, start 1.1× | −1.5 | **−13.5** | +6.3 | +6.7 | +4.8 |
  | PINN, 1.1×, N_d = 1600 | −0.6 | **−13.5** | +6.3 | +7.2 | +5.7 |
  | PINN, start 2× | +4.8 | −52.3 | +9.3 | +48 | +14.5 |
  | **FD fit, start 2× or 0.5×** | −0.9 | −1.3 | −0.2 | +0.2 | −1.1 |
  | FD fit, N_d = 1600, 5 % noise | +2.4 | +2.6 | −0.4 | −0.1 | +2.0 |
  | FD fit, I unknown | −93 | −93 | +1351 | +0.2 | −1.1 |
- **Message (state it accurately):**
  - Started 10 % off, the PINN does **not** move r_a: it ends 13.5 % low for **every** data size (100–1600) and noise level (0–5 %).
  - The estimate simply follows its starting value (the basin test, Fig. 5b). The network term absorbs the field amplitude, so the loss is almost flat along r_a.
  - The information *is* in the data. A classical least-squares fit with the FD solver (6–8 solves, under 1 s) recovers the parameters to **about 1 %** from 2× or 0.5× starts.
  - With the stimulus amplitude unknown, only λ and τ are recoverable, exactly as the identifiability argument predicts.
  - **Conclusion:** for this problem the PINN is not the right estimator. This is a negative result about identifiability and optimisation, reported honestly.

## 7. Hypotheses: verdicts
| # | Hypothesis | Verdict |
|---|---|---|
| H1 | Demyelination lowers r_m and raises c_m | Direction **supported** (Rasminsky & Sears 1972; corrected Naud & Longtin). Magnitude depends on the lesion model |
| H2 | Conduction slows before it blocks; first failure distal to the lesion | **Partly supported.** Slowing before block: +47 % passive, 5× with FH nodes. Passive failure is distal only just past threshold (moves to the entrance for s ≥ 0.3); with FH nodes, first failure at the first node downstream of a demyelinated internode (as Ye et al. 2025). No exit-specific single-hop asymmetry with current-source nodes |
| H3 | Critical severity falls with lesion length | **Supported**, passive and active (at much higher s). Contrasts with Naud & Longtin's pairwise model |
| H4 | Delay and SF are more sensitive to mild loss than λ_eff | **Supported**; not tested directly before. Definition-dependent |
| H5 | Thicker axons are more vulnerable | **Model-dependent**, a property of Eq. 3; literature mixed by endpoint (block: Smith 1994 agrees; slowing: Sengupta 2025 against; small-fibre loss is degeneration) |

## 8. Limitations (must be respected on screen)
- Apart from the FH extension, the model is passive except for the node threshold. CV and delay are proxies, and 3.5 m/s is not an active-model value. **Compare trends, not absolute numbers.**
- The results depend on:
  - the stimulus amplitude (not calibrated);
  - the borrowed 20 mV threshold;
  - **strongly, the lesion model and the bare-membrane endpoints.**
- The lesion is inexcitable. Real demyelinated membrane can gain sodium channels and conduct, so the assumption is conservative and favours block.
- SF is a passive peak-voltage proxy, not the classical current-ratio safety factor.
- The location result is partly a finite-chain boundary effect.
- The FH extension uses frog-node kinetics at an assumed 20 °C, a 500 pA initiating stimulus and passive internodes. It is a qualitative check, not a model of mammalian central axons.
- **No clinical validation.** Clinical evoked-potential data are context only.

## 9. Who benefits
- MS brain-network modellers: delay-vs-damage curves.
- Remyelination-trial designers: timing markers such as evoked-potential latency.
- Students of PDE modelling: a fully verified worked example.

`example_use_case.py` shows a "patient-like scenario" (1 µm fibre, one lesion) in four questions:
1. Does the signal get through, and how late?
2. How does that change as damage worsens?
3. What damage stops it?
4. Does "thin myelin vs bare patches" change the answer?

## 10. Key references
1. B. Frankenhaeuser, A. F. Huxley, *J. Physiol.* 1964 (FH node model).
2. Z. J. Koles, M. Rasminsky, *J. Physiol.* 1972 (block below 2.7 % myelin).
3. R. Naud, A. Longtin, *J. Math. Neurosci.* 2019, plus corrections 2019 and 2020.
4. R. Schmidt, T. R. Knösche, 2019 (spike-diffuse-spike relay; source of the parameters).
5. Sengupta et al., 2025 (λ_eff and CV in multicompartment NEURON).
6. Ye et al., 2025 (FH nodes, thinned internode, failure after the lesion).
7. Jamann et al., 2025 (double cable fitted in vivo).
8. W. Gerstner et al., *Neuronal Dynamics*, 2014 (cable theory).
9. M. L. Hines, N. T. Carnevale, NEURON.
10. Raissi et al. 2019 (PINNs).

Full list: `paper/refs.bib`.
