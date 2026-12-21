# Myelinex: signal propagation in demyelinated axons

**A passive cable-equation (PDE) model of a myelinated axon with one demyelinated lesion, as in multiple sclerosis.** We vary how severe, how long and where the lesion is, and measure how the nerve signal slows down and when it fails.

PDE course project · Biomedical Engineering, Cairo University.

![Signal relay along 19 nodes of Ranvier, healthy and with a lesion](figures/fig3_relay.png)

## The question

When one stretch of a myelinated axon loses part of its myelin, how do the lesion's **severity** *s*, **length** *m* and **location** *j* change:

- the **delay** of the signal,
- its **safety factor** (how far above the firing threshold each node gets), and
- the **point where conduction fails** (the critical severity *s*<sub>c</sub>)?

## The model

The membrane voltage *u*(*x*, *t*) obeys the cable equation, a linear, second-order **parabolic PDE** (a diffusion equation with a leak term):

$$c_m\,\frac{\partial u}{\partial t} \;=\; \frac{\partial}{\partial x}\!\left(\frac{1}{r_a}\,\frac{\partial u}{\partial x}\right) \;-\; \frac{u}{r_m} \;+\; i_s$$

- *r*<sub>a</sub> is the axial resistance, *r*<sub>m</sub> the membrane resistance and *c*<sub>m</sub> the membrane capacitance (all per unit length). They are piecewise constant: myelinated internode, node of Ranvier, lesion.
- **Conditions:** resting initial state *u*(*x*, 0) = 0; sealed ends (Neumann, *u*<sub>x</sub> = 0); a firing node injects current as a flux condition; voltage and axial current are continuous at every interface.
- **Lesion (linear mixing):** a lesion of severity *s* moves *r*<sub>m</sub> and *c*<sub>m</sub> from the myelinated value (*s* = 0) to the bare-membrane value (*s* = 1). *r*<sub>a</sub> is unchanged.
- **Threshold relay:** a passive chain of 19 nodes. A node fires (injects a 0.1 ms current pulse) when its voltage reaches 20 mV.
- **Parameters:** from published constants (Schmidt & Knösche 2019, Goldman–Albus formulas) for a 1 µm fibre with g-ratio 0.6.

## How it was solved and checked

| Step | Method |
|---|---|
| Exact solutions | Separation of variables (Fourier cosine series, cosh steady state); transfer matrix and Sturm–Liouville eigenfunction expansion for a cable with a lesion |
| Numerical solver | Vertex-centred finite differences + Crank–Nicolson (with Rannacher start-up), *h* = 0.5 µm, Δ*t* = 0.5 µs |
| Check 1 | Against the exact solutions: **second-order convergence** (error 9.3×10⁻³ → 3.5×10⁻⁵) |
| Check 2 | Independent re-implementation in **Octave**: identical to all digits |
| Check 3 | Independent rebuild in **NEURON 9.0.2**: same nodes fire, firing times within **2.8 µs** |

## Main results

| Result | Numbers |
|---|---|
| The signal slows before it stops | Lesion over 2 internodes: crossing time 57.8 → 67.7 → 85.0 µs (+17 %, +47 %) at *s* = 0.02, 0.05; block at *s* ≈ 0.1 |
| Longer lesions fail at less damage | *s*<sub>c</sub> = 0.184, 0.097, 0.069, 0.055 for *m* = 1, 2, 3, 4 internodes |
| Timing reacts before λ<sub>eff</sub> | The effective length constant barely changes at mild damage, while delay and safety factor already do |
| Extra capacitance causes the block | At *s* = 0.1 the lesion's *c*<sub>m</sub> is about 3× healthy |
| Location | Changes the outcome, partly because of the chain's ends; not ranked against severity or length |

**Testing our own assumptions:**

- **Lesion model:** with uniform sheath *thinning* instead of linear mixing, *s*<sub>c</sub> rises to 0.83 → 0.55. The thresholds change a lot; the direction (longer lesions fail sooner) does not.
- **Exit-block claim:** in a single-hop test, damage behind the source and beyond the receiver give identical results, as reciprocity predicts (the cable operator is self-adjoint, so its Green's function is symmetric).
- **Real ion channels:** with Frankenhaeuser–Huxley nodes, the signal slows fivefold (75 → 385 µs) before it blocks, but block needs an almost bare lesion (*s*<sub>c</sub> ≥ 0.94). The passive relay is conservative.
- **Inverse problem:** a physics-informed neural network (PINN) solves the forward problem but does not recover the parameters (*r*<sub>a</sub> stays 13.5 % off from a 10 % start). A least-squares fit through the FD solver recovers them to about 1 %.

**Bottom line:** trust the trends, not the exact thresholds. The model is passive and simplified, and it is not validated against patient data.

## Repository layout

| Path | What it is |
|---|---|
| [`myelinex_core.py`](myelinex_core.py) | The model: parameters, lesion models, FD solver, exact solutions, relay, critical severity |
| [`results_notebook.ipynb`](results_notebook.ipynb) | Reproduces every table and figure of the paper |
| [`example_use_case.py`](example_use_case.py) | Short worked example: one lesion, four questions |
| [`cable_fd_check.m`](cable_fd_check.m) | Octave cross-check of the solver |
| [`neuron_check.py`](neuron_check.py) | NEURON rebuild of the relay |
| [`active_nodes.py`](active_nodes.py) | Frankenhaeuser–Huxley active nodes |
| [`pinn.py`](pinn.py), [`fd_fit.py`](fd_fit.py) | Inverse problem: PINN and least-squares fit |
| [`jamann_sc.py`](jamann_sc.py) | Critical severity with alternative bare-membrane values (Jamann et al. 2025) |
| [`results/`](results), [`figures/`](figures) | Stored results and figures |
| [`paper/`](paper) | IEEE-style paper ([PDF](paper/main.pdf)), sources and [list of corrections](paper/CORRECTIONS.md) |
| [`report/`](report) | Longer project report ([PDF](report/report.pdf)) |
| [`docs/`](docs) | [Research outline](docs/research_outline.md), [every equation explained](docs/equations_explained.md), [teaching guide](docs/teaching_guide.md), [source verification](docs/source_verification.md), [2024–2026 literature](docs/literature_2024_2026.md), plain-language explainers ([EN](docs/explainer_en.pdf), [AR](docs/explainer_ar.pdf)) |
| [`presentation/`](presentation), [`poster/`](poster) | Slides and A0 poster (PDF) |

## Running it

Python 3.11+ with NumPy, SciPy and Matplotlib:

```bash
pip install -r requirements.txt
jupyter nbconvert --to notebook --execute --inplace --ExecutePreprocessor.timeout=900 results_notebook.ipynb
```

The full notebook takes about 2.5 minutes. It loads the stored Octave, NEURON, PINN and active-node results from `results/`; to regenerate those:

| Script | Command |
|---|---|
| Octave check | `docker run --rm -v "$PWD:/work" -w /work gnuoctave/octave:9.2.0 octave --no-gui --eval cable_fd_check` |
| NEURON check | `python neuron_check.py` (needs `pip install neuron`, Linux or macOS) |
| PINN study | `python pinn.py` (needs PyTorch; about 1 hour on CPU) |
| Least-squares fit | `python fd_fit.py` (seconds) |
| Active nodes | `python active_nodes.py` (long) |

**Units inside the code:** x in µm, t in ms, u in mV, current in pA.

## Team

Abdallah Saeed Abdulhadi · Kareem Fareed Abdelrahman Fahme · Ahmad Muhammad Ahmad Abdulqader · Mohamed Sayed Abdulmajeed Ahmed · Yassen Mohamed Ahmed Abdelaziz · Mohamed Elnefary
