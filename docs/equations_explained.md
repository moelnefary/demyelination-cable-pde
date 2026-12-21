# Myelinex: every equation explained

This document walks through every equation used in the Myelinex project, in the order the work uses them. For each one it gives:

- **the equation**, with its number in the paper (`paper/main.tex`) where it has one;
- **every term**, with its meaning and units;
- **where it comes from**, the physics or mathematics behind it;
- **why this problem needs it**, and **why we chose it** over the alternatives.

All parameter values are the ones in the paper's Table I (axon diameter d = 1 µm, g-ratio g = 0.6).

**The chain of ideas in one line:** the axon is an electrical cable → Kirchhoff's laws give a PDE (the cable equation) → the coefficients come from the axon's geometry → a lesion changes the coefficients → boundary conditions close the problem → we solve it exactly where we can and numerically everywhere → the nodes fire by a threshold rule → we measure delay, safety factor and length constant → we check everything independently → we extend the model with real ion channels and parameter estimation.

---

## Part A. The physical model

### A1. The axon as an electrical circuit (where the cable equation comes from)

Cut the axon into short slices of length Δx. Each slice has three electrical parts:

| Part | Electrical element | Why |
|---|---|---|
| Axoplasm (the inside) | a resistor along the axis, r_a Δx | salty fluid conducts, but not perfectly |
| Membrane (+ myelin) | a resistor across the wall, r_m / Δx | ions leak slowly through the membrane |
| Membrane (+ myelin) | a capacitor across the wall, c_m Δx | the thin insulating wall separates charge inside from outside, like the plates of a capacitor |

Two basic laws connect them:

- **Ohm's law along the axis:** the axial current is $i_a = -\dfrac{1}{r_a}\dfrac{\partial u}{\partial x}$ (current flows from high to low voltage).
- **Kirchhoff's current law (charge conservation) for one slice:** the current that enters the slice minus the current that leaves it must either charge the capacitor or leak through the resistor:

$$
c_m\,\Delta x\,\frac{\partial u}{\partial t} = i_a(x) - i_a(x+\Delta x) - \frac{u}{r_m}\Delta x + i_s\,\Delta x .
$$

Divide by Δx and let Δx → 0. The difference of axial currents becomes a derivative, and you get the cable equation below.

**History.** This is the same equation Lord Kelvin derived in the 1850s for the transatlantic telegraph cable. Hodgkin and Rushton showed in 1946 that a nerve fibre obeys it. It is the standard starting point for every passive model of axons and dendrites.

### A2. The cable equation (paper Eq. 1)

$$
c_m(x)\,\frac{\partial u}{\partial t}=\frac{\partial}{\partial x}\left(\frac{1}{r_a(x)}\,\frac{\partial u}{\partial x}\right)-\frac{u}{r_m(x)}+i_s(x,t)
$$

| Term | Meaning | Units |
|---|---|---|
| $u(x,t)=V-V_{\text{rest}}$ | membrane voltage measured from rest, so the resting state is $u=0$ | mV |
| $x$, $t$ | position along the axon, time | µm, ms |
| $c_m(x)$ | membrane capacitance per unit length | F/cm |
| $r_m(x)$ | membrane resistance times length (resistance of 1 cm of membrane is $r_m$/1 cm) | Ω·cm |
| $r_a(x)$ | axial resistance per unit length of axoplasm | Ω/cm |
| $c_m\,\partial u/\partial t$ | current that charges the membrane capacitor | A/cm |
| $\partial_x(r_a^{-1}\partial_x u)$ | net axial current flowing into this point from its neighbours (spreading) | A/cm |
| $u/r_m$ | current leaking out through the membrane | A/cm |
| $i_s$ | current injected by a firing node (the source) | A/cm |

**What kind of PDE it is.** Linear, parabolic (a diffusion equation with a decay term), with **piecewise-constant coefficients**: $c_m$ and $r_m$ jump at every node and at the lesion.

**Why this problem needs it.** Between nodes of Ranvier, a myelinated axon has almost no ion channels; the voltage there only spreads and leaks. That is exactly what the cable equation describes. The question "how does a damaged patch of myelin change the signal?" becomes "how do jumps in $c_m$ and $r_m$ change the solution of this PDE?"

**Why we chose it.**

- It is the simplest model that contains the physics that myelin changes: leak ($r_m$) and charging ($c_m$).
- It is linear, so it has closed-form solutions we can check numbers against, and responses add up (superposition, section D1).
- It fits a PDE course: separation of variables, eigenfunctions, Sturm–Liouville theory, finite differences, stability and convergence all apply.
- Alternatives: a full 3-D model is unnecessary because the axon diameter (1 µm) is far smaller than the length constant (689 µm), so the voltage is uniform across the axon. A fully active (ion-channel) model everywhere is nonlinear and has no exact solutions; we added it only as an extension (section E).

**Note on the form.** We keep $r_a$ inside the derivative, $\partial_x(r_a^{-1}\partial_x u)$, and not outside, so the equation stays correct even if $r_a$ changes along the axon. This form also gives the right interface condition automatically (continuity of the axial current).

### A3. Length constant and time constant (paper Eq. 2)

$$
\lambda(x)=\sqrt{\frac{r_m(x)}{r_a(x)}},\qquad \tau(x)=r_m(x)\,c_m(x)
$$

| Term | Meaning | Value (internode / node) |
|---|---|---|
| $\lambda$ | **length constant**: distance over which a steady voltage falls to 1/e ≈ 37 % | 689 µm / 38.9 µm |
| $\tau$ | **time constant**: time the membrane takes to charge to 63 % | 0.468 ms / 33 µs |

**Where they come from.** Divide Eq. 1 by $1/r_m$ (when $r_a$ is constant):

$$
\tau\,\frac{\partial u}{\partial t}=\lambda^2\,\frac{\partial^2 u}{\partial x^2}-u+r_m i_s .
$$

So $\lambda$ is the natural length scale and $\tau$ the natural time scale of the PDE.

**Why we need them.** They explain the whole effect of myelin in two numbers:

- Myelin makes $r_m$ large → $\lambda$ long → the voltage from one node reaches the next node 101 µm away with little loss.
- Myelin makes $c_m$ small → little charge is needed to change the voltage → the next node charges quickly.
- Demyelination does the opposite on both counts. Our results show the capacitance effect is the one that causes block.

They also set the numerical grid (the step must be much smaller than the node's λ of 38.9 µm) and appear in every analytic solution.

### A4. Parameters from the axon's geometry

All coefficients come from published constants (Schmidt and Knösche 2019) and the axon size, not from fitting.

**Axial resistance**

$$
r_a=\frac{4\rho_{ax}}{\pi d^2}=14.0\ \text{G}\Omega/\text{cm}
$$

- $\rho_{ax}=110\ \Omega\,\text{cm}$: resistivity of axoplasm; $d$: inner axon diameter.
- **Origin:** resistance of a cylinder of fluid = resistivity × length / cross-section area, and the area is $\pi d^2/4$.
- **Why:** this is the path the signal travels along inside the axon. Thin axons have a much higher $r_a$ ($\propto 1/d^2$).

**Myelinated membrane (Goldman–Albus forms)**

$$
c_m^{\text{my}}=\frac{k_1}{\ln(1/g)}=7.05\ \text{pF/cm},\qquad r_m^{\text{my}}=k_2\,\ln(1/g)=66.4\ \text{M}\Omega\,\text{cm}
$$

- $g$: **g-ratio** = inner axon diameter / outer fibre diameter (0.6 here; smaller g = thicker myelin).
- $k_1=3.6$ pF/cm and $k_2=130$ MΩ·cm: constants from Tasaki's frog measurements, as used by Schmidt and Knösche.
- **Origin:** the myelin sheath is a thick insulating tube. A tube with inner radius $r_i$ and outer radius $r_o$ is a **cylindrical capacitor**: $C=2\pi\varepsilon/\ln(r_o/r_i)$ per unit length, and its radial resistance is $R=\rho\ln(r_o/r_i)/(2\pi)$. Since $r_o/r_i=1/g$, thicker myelin (larger $\ln(1/g)$) lowers capacitance and raises resistance. Goldman and Albus (1968) used this form for myelinated fibres.
- **Why:** it ties the membrane properties to the one thing demyelination changes, the sheath thickness. We also use it for the thinning lesion model (section A6).

**Bare membrane (the node, and the fully damaged lesion)**

$$
r_m^{\text{bare}}=\lambda_n^2\,r_a=0.212\ \text{M}\Omega\,\text{cm},\qquad c_m^{\text{bare}}=\frac{\tau_n}{r_m^{\text{bare}}}=156\ \text{pF/cm}
$$

- $\lambda_n=38.9\sqrt{d/1\,\mu\text{m}}\ \mu$m and $\tau_n=33\ \mu$s: node constants tabulated by Schmidt and Knösche.
- **Origin:** Eq. 2 turned around: if you know $\lambda$ and $\tau$, then $r_m=\lambda^2 r_a$ and $c_m=\tau/r_m$.
- **Why:** bare membrane has 22 times the capacitance and about 1/300 of the resistance of myelinated membrane. These are the end points for $s=1$ in the lesion model.

**Geometry and stimulus**

| Quantity | Value | Origin and reason |
|---|---|---|
| internode length | $100\,d$ = 100 µm | the usual ratio of internode length to diameter in myelinated fibres (Schmidt and Knösche) |
| node length | 1 µm | typical node of Ranvier |
| node pitch | 101 µm | internode + node |
| threshold $u_{\text{th}}$ | 20 mV above rest | calibrated by Naud and Longtin 2019; a borrowed convention |

**The node's current pulse (Hann pulse)**

$$
I(t)=I_p\,\sin^2\!\left(\frac{\pi t}{T_p}\right),\quad 0\le t\le T_p,\qquad I_p=50\ \tfrac{\text{pA}}{\mu\text{m}^2}\times\pi d\times 1\,\mu\text{m}=157\ \text{pA},\quad T_p=0.1\ \text{ms}
$$

- $I_p$: peak current = peak nodal current density × node surface area ($\pi d \times$ node length).
- $T_p$: pulse duration, close to the 0.12 ms stimulus of Frankenhaeuser and Huxley.
- **Why this shape:** it rises and falls smoothly like the inward current of a real action potential, it has a fixed finite duration, and it has an exact integral against exponentials (section B2). A square pulse would have jumps that make the numerical scheme ring.

### A5. The lesion: linear mixing (paper Eq. 3)

$$
r_m^{d}=(1-s)\,r_m^{\text{my}}+s\,r_m^{\text{bare}},\qquad c_m^{d}=(1-s)\,c_m^{\text{my}}+s\,c_m^{\text{bare}},\qquad r_a\ \text{unchanged}
$$

| Term | Meaning |
|---|---|
| $s\in[0,1]$ | **severity**: 0 = intact myelin, 1 = completely bare membrane |
| $r_m^d$, $c_m^d$ | membrane resistance and capacitance inside the lesion |
| lesion $(j,m)$ | starts at internode $j$ (location) and covers $m$ internodes (length) |

**Meaning.** Read literally, a fraction $s$ of the lesion's membrane is completely bare and the rest is intact: a patchy lesion.

**Where it comes from.** It is **our own modelling choice**. It is the simplest rule that:

- gives the right end points (healthy at $s=0$, bare at $s=1$);
- changes both properties in the direction measured in demyelinated fibres (lower resistance, higher capacitance; Rasminsky and Sears 1972, and Naud and Longtin as corrected);
- leaves $r_a$ alone, because demyelination removes the sheath outside the axon, not the axoplasm inside.

**Why not Naud and Longtin's rule?** They interpolate the length constant λ at a fixed τ. We interpolate the physical quantities $r_m$ and $c_m$, because those are what the cable equation contains and what the sheath physically sets.

**The catch.** Because $c_m^{\text{bare}}$ is 22 times $c_m^{\text{my}}$, even $s=0.1$ triples the lesion capacitance (3.1×), and $s=0.5$ multiplies it by 11.5. That is why our passive relay blocks at small $s$, and why we tested a second model.

### A6. The lesion: uniform thinning (sensitivity model)

Here $s$ means the sheath becomes uniformly thinner: its thickness is multiplied by $(1-s)$.

$$
g_s=\frac{1}{1+(1-s)\left(\frac{1}{g}-1\right)},\qquad f=\frac{\ln(1/g_s)}{\ln(1/g)}
$$

$$
r_m^{d}=f\,\big(r_m^{\text{my}}-r_m^{\text{bare}}\big)+r_m^{\text{bare}},\qquad
\frac{1}{c_m^{d}}=f\left(\frac{1}{c_m^{\text{my}}}-\frac{1}{c_m^{\text{bare}}}\right)+\frac{1}{c_m^{\text{bare}}}
$$

| Term | Meaning |
|---|---|
| $g_s$ | g-ratio of the thinned sheath (from outer diameter $d+(1-s)(d/g-d)$) |
| $f$ | how strong the remaining sheath is relative to the intact one (1 at $s=0$, 0 at $s=1$) |
| sheath + axolemma | the sheath and the bare axon membrane under it are **in series**: resistances add, and inverse capacitances add |

**Where it comes from.** Myelin is many membrane layers wrapped around the axon, so losing thickness is like removing some of many capacitors and resistors in series. The Goldman–Albus forms (A4) with the thinned g-ratio give the sheath's new values. Recent models (Ye 2025, Jamann 2025) describe demyelination this way.

**Why we use it.** To test whether our conclusions depend on the lesion rule. With thinning, $c_m$ rises only 1.7× at $s=0.5$ (instead of 11.5×), and a 2-internode lesion conducts until $s\approx0.7$ (instead of blocking at $s\approx0.1$). The trends survive (longer lesions still block at lower $s$: 0.83 → 0.55), but the size of the thresholds does not. That is why we present trends, not absolute thresholds.

### A7. Boundary, initial and interface conditions (paper Eq. 4)

$$
\frac{\partial u}{\partial x}(0,t)=\frac{\partial u}{\partial x}(L,t)=0,\qquad u(x,0)=0
$$

plus, at every interface between segments, continuity of $u$ and of the axial current $r_a^{-1}\,\partial u/\partial x$. During injection at $x=0$:

$$
\frac{\partial u}{\partial x}(0,t)=-r_a\,i(t)
$$

| Condition | Meaning | Why |
|---|---|---|
| sealed ends, $u_x=0$ | no current leaves through the cut ends (a Neumann condition) | a closed axon segment; it also gives clean cosine/cosh solutions |
| $u(x,0)=0$ | the axon starts at rest | we study one signal from a resting fibre |
| continuity of $u$ | voltage cannot jump: there is one inside, one outside | physical |
| continuity of $r_a^{-1}u_x$ | the current that leaves one segment enters the next (no charge piles up) | Kirchhoff's current law at the junction |
| flux condition | injected current enters as the axial current at the end: $i=-r_a^{-1}u_x$ | Ohm's law; a current source at a point is a jump in the axial current |

**Why sealed ends and not another condition?** The chain is long (19 nodes) and we measure in the middle, so the end condition hardly affects the lesion. Sealed ends make the problem well posed and give the exact solutions in Part B. The ends still matter for lesions placed near them, which is why we say "location changes the outcome, partly because of the ends of our chain".

---

## Part B. Exact (analytic) solutions, used as references

We use exact solutions only to **check the numerical solver**. They are restricted to 1–3 uniform segments; the full 19-node axon is solved numerically.

### B1. Steady state of a uniform sealed cable (paper Eq. 5)

$$
u(x)=I_0\,r_a\,\lambda\,\frac{\cosh\big((L-x)/\lambda\big)}{\sinh(L/\lambda)}
$$

| Term | Meaning |
|---|---|
| $I_0$ | constant current injected at $x=0$ |
| $L$ | cable length |
| $\cosh$, $\sinh$ | hyperbolic cosine and sine |

**Where it comes from.** In steady state $\partial u/\partial t=0$, so Eq. 1 becomes the ODE $\lambda^2u''=u$, whose solutions are $e^{\pm x/\lambda}$, or $\cosh$ and $\sinh$. The sealed end $u'(L)=0$ keeps only $\cosh((L-x)/\lambda)$, and the flux condition $u'(0)=-r_aI_0$ fixes the amplitude.

**Limits.** For a very long cable it becomes $I_0r_a\lambda\,e^{-x/\lambda}$: the voltage falls by 1/e every λ. Injected in the middle of an infinite cable, it is $\tfrac12 I_0r_a\lambda\,e^{-|x|/\lambda}$ (half the current goes each way).

**Why we need it.** It is the exact answer for the simplest case, so we use it to measure the error of the finite-difference solver and its convergence order (section C3). It also defines what "length constant" means, which we use to measure $\lambda_{\text{eff}}$ (section D3).

### B2. Transient of a uniform cable: cosine series (paper Eq. 6)

Write the solution as a sum of cosines that satisfy the sealed ends:

$$
u(x,t)=\sum_{n\ge0}a_n(t)\cos\!\left(\frac{n\pi x}{L}\right)
$$

Substituting into Eq. 1 gives one simple ODE per mode:

$$
\dot a_n+\gamma_n a_n=\frac{\epsilon_n\,I(t)}{L\,c_m},\qquad \gamma_n=\frac{1+\lambda^2(n\pi/L)^2}{\tau},\qquad \epsilon_0=1,\ \epsilon_{n\ge1}=2
$$

For the Hann pulse, with $\omega=2\pi/T_p$ and $t\le T_p$:

$$
a_n(t)=\frac{\epsilon_nI_p}{2Lc_m}\left[\frac{1-e^{-\gamma_nt}}{\gamma_n}-\frac{\gamma_n\cos\omega t+\omega\sin\omega t-\gamma_ne^{-\gamma_nt}}{\gamma_n^2+\omega^2}\right]
$$

and after the pulse each mode simply decays: $a_n(t)=a_n(T_p)\,e^{-\gamma_n(t-T_p)}$.

| Term | Meaning |
|---|---|
| $a_n(t)$ | amplitude of mode $n$ |
| $\cos(n\pi x/L)$ | mode shape; the cosines are the eigenfunctions of the sealed cable |
| $\gamma_n$ | decay rate of mode $n$: the 1 is the leak, $\lambda^2(n\pi/L)^2$ is spreading. Wiggly modes (large $n$) die fast. |
| $\epsilon_n$ | normalisation factor from projecting onto cosines ($\int\cos^2=L/2$ for $n\ge1$, $L$ for $n=0$) |
| $\omega$ | angular frequency of the Hann pulse ($\sin^2$ = $\tfrac12(1-\cos\omega t)$) |

**Where it comes from.** **Separation of variables**, a core PDE-course method. Because the injection enters through the boundary (a flux), projecting onto each cosine gives the source term on the right. Each ODE is first order and linear, so it is solved with an integrating factor; the bracket is the exact integral of the Hann pulse against $e^{-\gamma_n(t-t')}$.

**Why we need it.** It gives the exact time course of the voltage, the thing the relay depends on (firing times and peaks), so we can check the time stepping of the numerical solver, not only the steady state.

### B3. Piecewise cable, steady state: the transfer matrix

In each uniform segment $j$ (length $\ell_j$, length constant $\lambda_j$) the steady state obeys $u''=u/\lambda_j^2$. Because $r_a$ is the same everywhere, $u$ and $u'$ are both continuous, so the pair $(u,u')$ can be carried across a segment by a 2×2 matrix:

$$
\begin{pmatrix}u\\u'\end{pmatrix}_{\text{left}}=T_j\begin{pmatrix}u\\u'\end{pmatrix}_{\text{right}},\qquad
T_j=\begin{pmatrix}\cosh(\ell_j/\lambda_j)&-\lambda_j\sinh(\ell_j/\lambda_j)\\-\sinh(\ell_j/\lambda_j)/\lambda_j&\cosh(\ell_j/\lambda_j)\end{pmatrix}
$$

**How it is used.** Start at the sealed far end with $(u,u')=(1,0)$, multiply by the matrix of each segment back to $x=0$, then scale everything so that $u'(0)=-r_aI_0$.

**Where it comes from.** It is the exact solution of the segment's ODE written as a map from one end to the other (the same idea as transfer matrices in optics and transmission lines).

**Why we need it.** It gives the exact steady state of a cable that has a lesion (2–3 segments with different $\lambda$), so we can check that the solver handles the **jumps in coefficients** correctly, not only uniform cables.

### B4. Piecewise cable, transient: eigenfunction expansion (paper Eq. 7)

For several segments, the modes are no longer cosines. They solve a **Sturm–Liouville eigenvalue problem**:

$$
-\frac{1}{r_a}\phi''+\frac{\phi}{r_m}=\mu\,c_m\,\phi,\qquad \phi'(0)=\phi'(L)=0,\quad \phi,\ \phi'\ \text{continuous}
$$

and the solution is expanded in them:

$$
u=\sum_n\phi_n(x)\,b_n(t),\qquad N_n=\int_0^L c_m\,\phi_n^2\,dx,\qquad \dot b_n+\mu_nb_n=\frac{\phi_n(0)\,I(t)}{N_n}
$$

| Term | Meaning |
|---|---|
| $\phi_n(x)$ | $n$-th mode shape of the piecewise cable: trigonometric (sin/cos) in a segment where $\mu c_{m,j}>1/r_{m,j}$, hyperbolic (sinh/cosh) otherwise |
| $\mu_n$ | decay rate of mode $n$ (eigenvalue) |
| $c_m(x)$ as weight | the modes are orthogonal with weight $c_m$: $\int c_m\phi_n\phi_k\,dx=0$ for $n\ne k$ |
| $N_n$ | the mode's norm, used to project the source onto it |
| $\phi_n(0)I(t)/N_n$ | how strongly the injected current at $x=0$ excites mode $n$ |

**How the eigenvalues are found.** For a trial $\mu$, start from $\phi'(0)=0$ and carry the solution through the segments; $\mu$ is an eigenvalue when the far-end condition $\phi'(L;\mu)=0$ holds. The roots are bracketed by a sign scan and refined with **Brent's method**. The time functions $b_n$ have the same closed form as in B2, with $\gamma_n\to\mu_n$.

**A detail that mattered.** The norms $N_n$ are integrated **exactly**, piece by piece (integrals of products of cos/sin or cosh/sinh). Integrating $\phi_n^2$ numerically was the main source of error in our first attempt.

**Where it comes from.** Sturm–Liouville theory: a self-adjoint second-order operator with these boundary conditions has real eigenvalues and orthogonal eigenfunctions, which form a complete basis. It is the generalisation of Fourier series to variable coefficients.

**Why we need it.** It is the only exact transient reference for a cable **with a lesion**. It checks the time-dependent solver exactly where demyelination matters. (It converges slowly right at the injection point, so comparisons use $x\ge300$ µm and 400 modes.)

---

## Part C. Numerical solution (the solver used for all results)

### C1. Vertex-centred finite differences (paper Eq. 8)

The axon is cut into cells of width $h$. Each grid point (vertex) $i$ collects half of the capacitance and leak of the two cells around it:

$$
C_i\,\dot u_i=\frac{1}{r_a h}\left(u_{i-1}-2u_i+u_{i+1}\right)-G_i\,u_i+b_i
$$

| Term | Meaning |
|---|---|
| $u_i(t)$ | voltage at vertex $i$ |
| $C_i=\tfrac h2(c_{m,\text{left}}+c_{m,\text{right}})$ | capacitance lumped onto the vertex from its two half cells |
| $G_i=\tfrac h2(1/r_{m,\text{left}}+1/r_{m,\text{right}})$ | leak conductance lumped onto the vertex |
| $\frac{1}{r_ah}(u_{i-1}-2u_i+u_{i+1})$ | axial current into the vertex from its two neighbours: the discrete version of $\partial_x(r_a^{-1}\partial_x u)$ |
| $b_i$ | current injected at the vertex (a firing node's pulse) |

In matrix form: $C\,\dot{\mathbf u}=-(K+G)\,\mathbf u+\mathbf b$, where $K$ is the tridiagonal axial matrix.

**Where it comes from.** It is Kirchhoff's law again (section A1), now for small but finite cells: the discrete equation is the circuit itself. The second difference $(u_{i-1}-2u_i+u_{i+1})/h^2$ approximates $u''$ with error $O(h^2)$.

**Why vertex-centred (and not cell-centred).**

- Interfaces (node edges, lesion edges) lie exactly **on vertices**, so the jumps in $c_m$ and $r_m$ are represented exactly and the current is automatically continuous.
- The end vertices get half cells, which makes the sealed-end condition exact. Injecting current at an end vertex is the same as the ghost-point condition $u_{-1}=u_1+2hr_aI$.
- A node can be placed so that its source and recording sit on its centre vertex.
- The matrices $C$, $G$, $K$ are symmetric, so the discrete model keeps the reciprocity of the real cable (section D4).
- Our first version was cell-centred; its node numbering and grid did not reproduce the paper's numbers, so we replaced it.

**Grid used:** $h=0.5$ µm (two cells per node).

### C2. Time stepping: Crank–Nicolson with Rannacher start-up

Write $A=K+G$. Each **Crank–Nicolson** step averages the right-hand side over the old and new time levels:

$$
\left(\frac{C}{\Delta t}+\frac{A}{2}\right)\mathbf u^{k+1}=\left(\frac{C}{\Delta t}-\frac{A}{2}\right)\mathbf u^{k}+\frac{\mathbf b^{k}+\mathbf b^{k+1}}{2}
$$

At the start and end of each pulse, four **backward-Euler** steps are used instead (the **Rannacher start-up**):

$$
\left(\frac{C}{\Delta t}+A\right)\mathbf u^{k+1}=\frac{C}{\Delta t}\mathbf u^{k}+\mathbf b^{k+1}
$$

| Term | Meaning |
|---|---|
| $\Delta t$ | time step (0.5 µs in the relay) |
| $\mathbf u^k$ | voltages at time step $k$ |
| left-hand matrix | the same for every step, so it is **LU-factorised once** and each step is only two triangular solves |

**Where it comes from.** Crank and Nicolson (1947) for the heat equation; Rannacher (1984) for the start-up fix.

**Why we chose it.**

- **Stability.** Crank–Nicolson and backward Euler are unconditionally stable. An explicit method (forward Euler) would need $\Delta t\le r_a c_m h^2/2$, which is about **0.1 ns** in the internode at $h=0.5$ µm, roughly 4000 times smaller than our 0.5 µs step.
- **Accuracy.** Crank–Nicolson is second order in time; backward Euler is only first order.
- **Why Rannacher.** Crank–Nicolson barely damps the fastest modes, so a sudden change (a pulse switching on) makes it oscillate from step to step. A few backward-Euler steps damp those modes strongly, then Crank–Nicolson takes over.
- **Speed.** The factor-once LU makes each step cheap, which matters because the relay and the critical-severity search run the solver many times.

### C3. Error measure and convergence order

$$
e_h=\frac{\lVert u_h-u_{\text{exact}}\rVert_2}{\lVert u_{\text{exact}}\rVert_2},\qquad p=\frac{\ln(e_h/e_{h/2})}{\ln 2}
$$

| Term | Meaning |
|---|---|
| $e_h$ | relative $L^2$ error of the numerical solution on a grid of step $h$ |
| $p$ | observed order of convergence: how fast the error falls when $h$ is halved |

**Result.** Against the exact steady state (B1), the error falls from $9.3\times10^{-3}$ to $3.5\times10^{-5}$ when the grid is refined 16 times. $16^2=256$ and the error ratio is about 266, so $p\approx2$: **second order**, as the theory predicts.

**Why we need it.** A matching number on one grid could be luck. The correct order of convergence shows the scheme is implemented correctly. (The relay's firing times are first order in $\Delta t$, because a threshold crossing is detected on the time grid. At $\Delta t=0.5$ µs that error is about 1.5 µs, about 0.4 % of the total time.)

---

## Part D. The relay: what we measure and how

### D1. Threshold relay and superposition

The passive cable cannot fire by itself, so the nodes follow a rule:

- **Firing time** of node $n$: the first time its voltage reaches the threshold,

$$
t_n=\min\{t:\ u(x_n,t)=u_{\text{th}}\}\quad(t_n=\infty\ \text{if never}),\qquad u_{\text{th}}=20\ \text{mV}.
$$

- When node $n$ fires, it injects the same Hann pulse (A4) once.

Because the cable is linear, the voltage at node $n$ is the **sum** of the responses to every node that has fired:

$$
u(x_n,t)=\sum_{i:\ t_i<\infty}R_{n,i}(t-t_i)
$$

| Term | Meaning |
|---|---|
| $R_{n,i}(t)$ | voltage at node $n$ caused by one pulse fired at node $i$ at time 0 (computed once with the solver) |
| $t_i$ | firing time of node $i$ |
| 19 nodes | numbered 0–18, pitch 101 µm; node 0 fires at $t=0$ |

**Where it comes from.** The threshold rule follows Schmidt and Knösche ("spike–diffuse–spike" models). Superposition is a property of every linear PDE.

**Why we use it.**

- It turns the passive model into a model of **propagation**: a signal either reaches the next node's threshold or the chain stops.
- Superposition means the solver runs once per node, not once per relay, so thousands of relays (for the severity search) take minutes.
- The cost is that delays and safety factors are **proxies**: real nodes have ion channels. We tested that separately (section E).

### D2. Delay, conduction velocity and safety factor

$$
\text{delay}=t_{j+m}-t_j,\qquad \text{CV}=\frac{x_{j+m}-x_j}{t_{j+m}-t_j},\qquad
\text{SF}_n=\frac{\max_t\sum_{i<n}R_{n,i}(t-t_i)}{u_{\text{th}}}
$$

| Term | Meaning |
|---|---|
| $j$, $j+m$ | entrance node and exit node of a lesion that starts at internode $j$ and covers $m$ internodes |
| delay | time for the signal to cross the lesion (healthy 57.8 µs → 85.0 µs at $s=0.05$, $m=2$: 47 % longer) |
| CV | apparent conduction velocity across the lesion (a proxy) |
| $\text{SF}_n$ | **safety factor**: peak drive at node $n$ divided by the threshold. $\text{SF}<1$ means the node does not fire: **block** |

**Why these three.** They are the clinical questions in model form: does the signal slow down (delay, CV), and how close is it to failing (SF)? Our SF is a peak-voltage ratio, not the classical current ratio of active fibres, so only its change from the healthy chain (healthy SF is 1.1–1.5) is meaningful.

### D3. Effective length constant $\lambda_{\text{eff}}$

$$
u(x)\approx A\,e^{-x/\lambda_{\text{eff}}}\ \Longrightarrow\ \ln u(x)=\ln A-\frac{x}{\lambda_{\text{eff}}}
$$

A steady current is injected at the centre of the first lesioned internode in the full chain, and $\ln u$ is fitted with a straight line over half an internode; $\lambda_{\text{eff}}=-1/\text{slope}$.

**Where it comes from.** The exponential decay of the steady state (B1). The measurement method follows Sengupta et al. (2025).

**Why we need it.** It is the measure most earlier studies report. We use it to test hypothesis H4: $\lambda_{\text{eff}}$ barely changes for mild myelin loss while the delay and safety factor already change, so timing is the more sensitive marker.

### D4. Critical severity (bisection)

$$
s_c(m,j)=\min\{\,s\in[0,1]:\ \text{some node fails}\,\}
$$

Found by **bisection**: test $s=1$ first (if even a bare lesion conducts, $s_c=\infty$); otherwise halve the interval $[0,1]$ ten times, which gives a bracket of width $2^{-10}\approx0.001$.

**Why bisection.** Block is a yes/no outcome of a full relay, so there is no derivative to use; bisection is guaranteed to converge for any monotone yes/no test. **Results:** $s_c$ = 0.184, 0.097, 0.069, 0.055 for $m$ = 1–4: longer lesions block at lower severity (hypothesis H3).

### D5. Reciprocity (the single-hop test)

For a linear cable with symmetric matrices, the response at node $b$ to a pulse at node $a$ equals the response at $a$ to the same pulse at $b$:

$$
R_{b,a}(t)=R_{a,b}(t)
$$

**Where it comes from.** The reciprocity theorem of linear passive circuits; in the discrete model it holds because $C$, $G$ and $K$ are symmetric.

**Why it matters.** Naud and Longtin proposed that block happens mostly where a signal **leaves** a lesion. We fired node 8 and measured node 9 with the lesion behind the source, between them, or beyond the receiver. Swapping source and receiver turns "behind" into "beyond", so by reciprocity they must give the same attenuation, and they did, to three digits (0.817 vs 0.817 at $s=0.1$). So an exit-specific block cannot come from the passive cable itself.

---

## Part E. Extensions

### E1. Active Frankenhaeuser–Huxley (FH) nodes

At each node the threshold rule is replaced by real ion currents. The node's membrane obeys

$$
C_m\frac{dV}{dt}=-\left(I_{\text{Na}}+I_{p}+I_{\text{K}}+I_{L}\right)+I_{\text{axial}}
$$

with currents in the **Goldman–Hodgkin–Katz (GHK)** form:

$$
I_{\text{Na}}=P_{\text{Na}}\,m^2h\;\frac{EF^2}{RT}\;\frac{[\text{Na}]_o-[\text{Na}]_i\,e^{EF/RT}}{1-e^{EF/RT}},\qquad
I_p=P_p\,p^2(\cdots\text{Na}\cdots),\qquad I_{\text{K}}=P_{\text{K}}\,n^2(\cdots\text{K}\cdots),\qquad I_L=g_L\,(V-V_L)
$$

and each gate $x\in\{m,h,n,p\}$ opening and closing at voltage-dependent rates:

$$
\frac{dx}{dt}=\alpha_x(V)\,(1-x)-\beta_x(V)\,x
$$

| Term | Meaning |
|---|---|
| $V$, $E=V+E_r$ | voltage from rest, and absolute membrane potential ($E_r=-70$ mV) |
| $C_m$ | node capacitance, 2 µF/cm² |
| $P_{\text{Na}},P_p,P_{\text{K}}$ | permeabilities of the sodium, non-specific and potassium channels |
| $m,h,n,p$ | gates between 0 and 1: $m$ opens sodium, $h$ inactivates it, $n$ opens potassium, $p$ opens the slow non-specific channel |
| $[\ ]_o$, $[\ ]_i$ | ion concentrations outside and inside |
| $F,R,T$ | Faraday constant, gas constant, temperature (20 °C assumed) |
| $\alpha_x,\beta_x$ | opening and closing rates from Frankenhaeuser and Huxley's fits |
| $g_L$, $V_L$ | leak conductance and leak reversal |

**Where it comes from.** Frankenhaeuser and Huxley (1964) fitted these equations to voltage-clamp data from the node of Ranvier of the frog. GHK replaces Ohm's law for each ion with the current of charged particles moving through a membrane under both a voltage and a concentration difference (Goldman 1943; Hodgkin and Katz 1949). It is the Hodgkin–Huxley idea adapted to the node.

**How we solve it.** The same vertex-centred cable (C1); Crank–Nicolson for the linear cable part, the ionic current taken at the old time level (implicit–explicit, IMEX), and the gates updated with **exponential Euler**:

$$
x^{k+1}=x_\infty+\big(x^k-x_\infty\big)\,e^{-\Delta t/\tau_x},\qquad x_\infty=\frac{\alpha_x}{\alpha_x+\beta_x},\quad \tau_x=\frac{1}{\alpha_x+\beta_x}
$$

(exact for the gate equation when $V$ is constant over the step, so it is stable at any step size). A node "fires" when it crosses +50 mV upwards; node 0 is started by a 500 pA pulse.

**Why we added it.** To test the biggest assumption of the project: passive threshold nodes. One FH node reproduces the published action potential (peak and rate of rise within 1.3 %). With these nodes, the delay grows about 5× before block, and block needs nearly bare membrane ($s_c\ge0.94$, against 0.055–0.18 passive). So the passive model gets the **direction** right but underestimates the safety margin.

### E2. Physics-informed neural network (PINN) for parameter estimation (paper Eq. 9)

A neural network $u_\theta(x,t)$ and the unknown parameters $p=(r_m,r_a,c_m)$ are trained together to minimise

$$
\mathcal L(\theta,p)=w_d\,\mathcal L_{\text{data}}+w_r\,\mathcal L_{\text{PDE}}+w_b\,\mathcal L_{\text{BC}}+w_i\,\mathcal L_{\text{IC}}
$$

| Term | Meaning |
|---|---|
| $\mathcal L_{\text{data}}$ | mismatch between the network and the noisy voltage samples |
| $\mathcal L_{\text{PDE}}$ | how badly the network violates the cable equation at 3000 collocation points |
| $\mathcal L_{\text{BC}}$, $\mathcal L_{\text{IC}}$ | violation of the boundary and initial conditions |
| $w_d,w_r,w_b,w_i$ | weights of each part |

In internal units the cable equation is $c\,u_t=a\,u_{xx}-g\,u$, and the network learns $\log D$, $\log k$, $\log a$ with

$$
D=\frac{a}{c}=\frac{\lambda^2}{\tau},\qquad k=\frac{g}{c}=\frac1\tau .
$$

**Hard constraints.** With the boundary and initial conditions only as penalties, even the forward problem stalled (37 % error). So we built them into the network itself (Lagaris 1998):

$$
u=q\,\frac{I(t)}{I_p}\,\ell_0\,e^{-\hat x/\ell_0}+\hat t\;\mathcal N\big(\hat x^2(3-2\hat x),\ \hat t\big),\qquad q=\frac{I_pL}{aU_0}
$$

- The first term carries the injected current through the flux condition at $x=0$.
- In the second term, $\hat x^2(3-2\hat x)$ has zero slope at both ends (sealed ends), and the factor $\hat t$ makes it vanish at $t=0$ (rest).
- $\hat x=x/L$, $\hat t=t/T$, $\ell_0=0.1$, $U_0$ is the voltage scale.

**Where it comes from.** Raissi, Perdikaris and Karniadakis (2019) for PINNs; Lagaris et al. (1998) for the hard-constraint trial function.

**Why we tried it, and what happened.** PINNs are a popular way to estimate PDE parameters from sparse data, and the course asked for a modern method. With this ansatz the network solves the forward problem to 0.9 %. But it does **not** recover $r_a$: started 10 % off, it ends 13.5 % off whatever the amount of data, probably because the network term absorbs the amplitude. We report it as a negative result.

**Identifiability.** If the stimulus current is known, the flux condition $u_x(0)=-r_aI$ fixes $r_a$, so all three parameters can be found. If the current's amplitude is unknown, scaling $u$ and $I$ together changes nothing, so only $\lambda$ and $\tau$ can be found.

### E3. Least-squares fit with the finite-difference solver

$$
\hat p=\arg\min_{p}\ \sum_{i=1}^{N_d}\Big(u_{\text{FD}}(x_i,t_i;\,p)-\tilde u_i\Big)^2
$$

| Term | Meaning |
|---|---|
| $u_{\text{FD}}(x_i,t_i;p)$ | voltage computed by our verified solver with parameters $p$ |
| $\tilde u_i$ | measured (here: simulated, noisy) voltage samples |
| $\hat p$ | best-fit parameters (fitted as logarithms, with a trust-region method) |

**Why we used it.** As the classical baseline for the PINN. It recovers all three parameters to about 1 % in under a second, and with the amplitude unknown it recovers $\lambda$ and $\tau$ only, exactly as the identifiability argument predicts. So the information is in the data; the PINN's failure is a training problem. (Because the data were generated with the same solver, this is a best case, an "inverse crime".)

---

## Summary table

| # | Equation | Purpose in the project | Origin |
|---|---|---|---|
| A2 / Eq. 1 | cable equation | governs the voltage between nodes | Kirchhoff + Ohm; Kelvin 1850s, Hodgkin & Rushton 1946 |
| A3 / Eq. 2 | $\lambda=\sqrt{r_m/r_a}$, $\tau=r_mc_m$ | natural length and time scales; explain myelin's effect | follows from Eq. 1 |
| A4 | $r_a=4\rho/\pi d^2$; Goldman–Albus; node back-calculation | all coefficients from geometry and published constants | cylinder resistance; cylindrical capacitor; Schmidt & Knösche 2019 |
| A4 | Hann pulse | the node's current | smooth pulse, our choice (cf. FH 1964) |
| A5 / Eq. 3 | linear mixing | the lesion (main model) | our modelling choice |
| A6 | thinning model | the lesion (sensitivity test) | Goldman–Albus with thinned g-ratio |
| A7 / Eq. 4 | sealed ends, rest, interface and flux conditions | close the PDE problem | physics of a closed axon; Kirchhoff at junctions |
| B1 / Eq. 5 | $\cosh$ steady state | exact check of the solver; defines λ | ODE solution |
| B2 / Eq. 6 | cosine series | exact transient check | separation of variables |
| B3 | transfer matrix | exact check with a lesion (steady) | segment-by-segment ODE solution |
| B4 / Eq. 7 | eigenfunction expansion | exact transient check with a lesion | Sturm–Liouville theory |
| C1 / Eq. 8 | vertex-centred finite differences | the solver for all results | discrete Kirchhoff law |
| C2 | Crank–Nicolson + Rannacher | stable, accurate time stepping | Crank & Nicolson 1947; Rannacher 1984 |
| C3 | relative error, order $p$ | proves the solver converges at second order | numerical analysis |
| D1 | threshold relay + superposition | turns the passive cable into propagation | Schmidt & Knösche 2019; linearity |
| D2 | delay, CV, SF | the measured outcomes | definitions in this work |
| D3 | $\ln u$ fit | effective length constant | Sengupta et al. 2025 |
| D4 | bisection | critical severity $s_c$ | numerical method |
| D5 | reciprocity | single-hop test of Naud & Longtin's claim | linear circuit theory |
| E1 | FH + GHK + gates | real ion-channel nodes | Frankenhaeuser & Huxley 1964 |
| E2 / Eq. 9 | PINN loss + hard-constraint ansatz | parameter estimation (negative result) | Raissi 2019; Lagaris 1998 |
| E3 | least squares | classical parameter estimation baseline | standard inverse-problem method |
