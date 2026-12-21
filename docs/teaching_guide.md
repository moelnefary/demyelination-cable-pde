# Myelinex, explained for the team

**What this is:** a guide to teach the whole team the core ideas of the project in one session of about 45 minutes. Once everyone understands these ideas, each person can explain any slide and answer questions in their own words.

**How to use it:**

- Go through the sections in order. Each one builds on the one before.
- At the end of each section there is a **"Say it in one line"** sentence in English and Arabic. Make everyone say it out loud.
- Finish with the **self-test** (Section 14). If someone can answer all the questions, they're ready.

---

## 1. The whole story in 60 seconds

Nerves carry electrical signals. Many nerve fibres are wrapped in an insulating layer called **myelin**, with small gaps called **nodes**. The signal jumps from node to node, which makes it fast.

In **multiple sclerosis (MS)**, the immune system destroys myelin. The signal slows down or stops.

**Our question:** in one nerve fibre, how much myelin can be lost, and over how long a stretch, before the signal stops? And what happens to the signal just before it stops?

**What we did:** we wrote the physics of the fibre as an equation (the **cable equation**), solved it on a computer, checked the solution three independent ways, and then increased the damage step by step.

**What we found:**

- A little damage **slows** the signal; a bit more **stops** it.
- The **longer** the damaged stretch, the **less** damage it takes to stop the signal.
- The extra **charge storage** of bare membrane causes the block, more than the leak.
- The **delay** changes before the usual measure (the length constant) does.

> **Say it in one line**
> EN: "We modelled one nerve fibre with damaged myelin and found that the signal slows first, then stops, and longer damage stops it sooner."
> AR: «نمذجنا ليفًا عصبيًا واحدًا فيه ميالين تالف، ووجدنا أن الإشارة تتباطأ أولًا ثم تتوقف، وكلما طال الجزء التالف توقفت بضرر أقل.»

---

## 2. The biology

| Part | What it is | Analogy |
|---|---|---|
| **Neuron** | a nerve cell | a messenger |
| **Axon** | the long thin cable of the neuron that carries the signal | an electric wire |
| **Myelin** | fatty insulation wrapped around the axon in segments | the plastic coating on a wire |
| **Internode** | one myelinated segment (here 100 µm long) | one insulated piece of cable |
| **Node of Ranvier** | a tiny bare gap (1 µm) between segments, where the signal is renewed | a booster station |
| **Saltatory conduction** | the signal jumps from node to node | a relay race: each runner hands on to the next |
| **Demyelination (MS)** | myelin is lost in one region (a **lesion**) | the coating is stripped off part of the wire |

**Why myelin makes the signal fast:** under myelin, very little current leaks out and very little charge is needed to change the voltage. So the current from one node reaches the next node quickly and strongly.

**What goes wrong without it:** current leaks out, and the bare membrane needs much more charge. The next node charges slowly (delay) or never reaches its firing level (block).

> **Say it in one line**
> EN: "Myelin insulates the axon so the signal jumps quickly from node to node; in MS it is lost, and the signal slows or stops."
> AR: «الميالين يعزل المحور العصبي فتقفز الإشارة بسرعة من عقدة إلى عقدة؛ وفي التصلب المتعدد يُفقد فتتباطأ الإشارة أو تتوقف.»

---

## 3. The axon as an electric cable

To do maths, we treat the axon as a **leaky electric cable**. It has three electrical properties:

| Symbol | Name | Meaning | Analogy (garden hose) |
|---|---|---|---|
| **r_a** | axial resistance | how hard it is for current to flow **along** the inside | how narrow the hose is |
| **r_m** | membrane resistance | how well the wall stops current **leaking out** (high = good insulation) | how few holes the hose wall has |
| **c_m** | membrane capacitance | how much charge the wall must **store** to raise the voltage | a bucket that must fill before water moves on |

Healthy myelin: **high r_m** (few holes) and **low c_m** (small bucket).
Bare membrane: **low r_m** (many holes) and **high c_m** (big bucket).

Real values for our 1 µm axon:

| | Healthy myelin | Bare membrane | Bare ÷ healthy |
|---|---|---|---|
| c_m (pF/cm) | 7.05 | 156 | **×22** |
| r_m (MΩ·cm) | 66.4 | 0.212 | **÷313** |
| r_a (GΩ/cm) | 14.0 | 14.0 | same |

> **Say it in one line**
> EN: "We treat the axon as a leaky cable with three properties: resistance along it, resistance of its wall, and the charge its wall stores."
> AR: «نعامل المحور العصبي ككابل كهربائي يُسرّب التيار، له ثلاث خصائص: مقاومة على طوله، ومقاومة جداره، والشحنة التي يخزنها جداره.»

---

## 4. The cable equation, in words

c_m · ∂u/∂t = ∂/∂x( (1/r_a) · ∂u/∂x ) − u/r_m + i_s

Here **u** is the voltage (above rest), **x** is the position along the axon, and **t** is time. Read it as a balance of current at every small piece of the axon:

| Term | In words |
|---|---|
| c_m · ∂u/∂t | current used to **charge** the membrane (fill the bucket) |
| ∂/∂x( (1/r_a) · ∂u/∂x ) | current **flowing along** the axon into this piece |
| − u/r_m | current **leaking out** through the wall |
| + i_s | current **injected** by the stimulus or a firing node |

**"Charging = what flows in − what leaks out + what is injected."**

It comes from two school laws: **Ohm's law** (current = voltage ÷ resistance) and **Kirchhoff's law** (current is conserved), applied to a thin slice of axon.

**Two numbers that come out of it:**

- **Length constant λ = √(r_m / r_a):** how far a steady voltage spreads before dropping to 37 %. Healthy myelin: 689 µm. Bare membrane: 38.9 µm.
- **Time constant τ = r_m · c_m:** how fast the membrane charges. Healthy myelin: 0.468 ms. Bare node: 33 µs.

**Why this equation:** it's the standard equation for voltage spreading in nerve fibres, and in our setting it's a **partial differential equation (PDE)**, which is what the course is about.

> **Say it in one line**
> EN: "The cable equation says: the charge stored in the membrane changes by what flows in along the axon, minus what leaks out, plus what is injected."
> AR: «معادلة الكابل تقول: الشحنة المخزنة في الغشاء تتغير بمقدار ما يدخل على طول المحور، ناقص ما يتسرب، زائد ما يُحقن.»

---

## 5. "Passive" and the threshold relay

**Passive** means the membrane only **leaks** and **stores charge**, like fixed resistors and capacitors. There are no ion channels in the equation, so it can't make an action potential by itself.

**Why that's acceptable:** under the myelin (99 % of the length) there are almost no ion channels anyway. The firing happens only at the tiny nodes, and the damage happens in the internodes.

**How the signal still moves: the threshold relay.**

1. Node 0 fires: it injects a short current pulse (157 pA for 0.1 ms).
2. The voltage spreads along the cable to the next node.
3. When that node's voltage reaches **20 mV**, it fires the same pulse.
4. This repeats along a chain of **19 nodes**.

It's like a line of dominoes: each one falls only if the push from the previous one is strong enough.

**Why passive is useful:**

- It has **exact solutions**, so we can check the computer.
- Responses **add up** (superposition), so thousands of runs are fast.
- It isolates exactly what myelin changes: r_m and c_m.

**What it costs:** the safety margins come out thinner than in real nerves. So we trust the **directions** of the results, not the exact thresholds (see Section 10).

> **Say it in one line**
> EN: "Passive means the membrane only leaks and stores charge; each node fires a fixed pulse when its voltage reaches 20 mV, like dominoes."
> AR: «سلبي يعني أن الغشاء يسرّب الشحنة ويخزنها فقط؛ وكل عقدة تطلق نبضة ثابتة عندما يصل جهدها إلى 20 ملي فولت، مثل قطع الدومينو.»

---

## 6. How we describe the damage

Three numbers describe one lesion. They are the **inputs** we change:

| Input | Meaning | Values |
|---|---|---|
| **Severity s** | how much myelin is lost | 0 = healthy, 1 = completely bare |
| **Length m** | how many internodes are damaged | 1, 2, 3, 4 |
| **Location j** | which internode the lesion starts at | along the 19-node chain |

**Linear mixing: how s changes the equation.** In the lesion we change **only r_m and c_m**, mixing healthy and bare values:

- r_m(lesion) = (1 − s) × 66.4 + s × 0.212
- c_m(lesion) = (1 − s) × 7.05 + s × 156

It's a weighted average. Physically: a fraction s of the damaged internode is bare and the rest is intact (a **patchy** lesion). r_a stays the same, because the inside of the axon isn't damaged.

| s | Capacitance compared with healthy |
|---|---|
| 0.1 | ×3 |
| 0.5 | ×11 |
| 1 | ×22 |

**Key insight:** even 10 % bare membrane **triples** the charge the next node must supply. That's why little damage has a big effect in our model.

This mixing rule is **our own modelling choice**. We tested it against a different rule (thinning) in Section 10.

> **Say it in one line**
> EN: "Damage is described by severity, length and location; severity mixes healthy and bare membrane values, so even 10 % loss triples the capacitance."
> AR: «نصف الضرر بالشدة والطول والموقع؛ والشدة تمزج قيم الغشاء السليم والعاري، فحتى فقدان 10% يضاعف السعة ثلاث مرات.»

---

## 7. What we measure

Solving the equation gives the voltage **u(x, t)** everywhere at every moment. From it we take a few simple numbers, the **outputs**:

| Output | How we get it | What it tells us |
|---|---|---|
| **Firing time** | when a node's voltage first reaches 20 mV | when each node fires |
| **Delay** | firing time of the last node minus the first | how slow the signal is |
| **Safety factor (SF)** | a node's peak voltage ÷ 20 mV | the margin: above 1 = fires, below 1 = fails |
| **Block** | the first node with SF below 1 | where the signal stops |
| **Critical severity s_c** | the smallest s at which the signal stops | the tipping point |

**Safety factor example:** a node peaking at 30 mV has SF = 30 / 20 = 1.5 (50 % spare). A node peaking at 19.8 mV has SF = 0.99 and fails. In the healthy chain SF is only **1.1–1.5**, so the margin is thin.

**Finding s_c by bisection** (like "guess my number"):

1. Test the middle of the range: does the signal stop?
2. Keep the half where the answer changes.
3. Repeat 10 times. The range shrinks to about 0.001.

We test s = 1 first: if even bare membrane lets the signal through, there's no tipping point.

**λ, λ_eff and delay are different:**

| | What it measures | Uses | Sees the extra capacitance? |
|---|---|---|---|
| **λ** | distance a steady voltage spreads, from a formula | no simulation | no |
| **λ_eff** | the same, but measured inside the real damaged chain | a **steady** current | no |
| **Delay** | travel time | the real **moving pulse** | **yes** |

A steady voltage doesn't charge anything, so λ_eff ignores c_m. Mild damage mostly raises c_m, so **λ_eff hardly changes while the delay already does.**

> **Say it in one line**
> EN: "From the voltage we measure when each node fires, the delay, and the safety factor; the critical severity is the damage at which the signal stops, found by bisection."
> AR: «من الجهد نقيس متى تطلق كل عقدة، والتأخير، ومعامل الأمان؛ والشدة الحرجة هي مقدار الضرر الذي تتوقف عنده الإشارة، ونجدها بطريقة التنصيف.»

---

## 8. How we solved the equation, and how we checked it

**Solving (finite differences):**

1. Cut the axon into tiny pieces (0.5 µm) and time into tiny steps (0.5 µs).
2. Replace the derivatives with differences between neighbouring pieces.
3. Step forward in time with **Crank–Nicolson**, a stable and accurate method. A simpler explicit method would need steps about 4000× smaller.

**Checking: one solver, three independent checks.** Each check catches a different kind of mistake:

| Check | What we did | Result | Catches |
|---|---|---|---|
| **1. Exact formulas** | solved simple cases by hand (uniform cable; cable with a lesion) and compared | 16× finer grid → error 266× smaller (9.27×10⁻³ → 3.51×10⁻⁵), as a correct second-order method should | wrong maths or numerics |
| **2. Octave** | wrote the same method again, from scratch, in another language | identical to every digit | coding bugs |
| **3. NEURON** | rebuilt the whole chain in a professional neuroscience simulator made by others | same nodes fire, within 2.8 µs | a misunderstanding shared by both of our programs |

**Analogy:** you test your method on easy problems with known answers, solve the problem again on a fresh page, then ask an expert with different tools to solve it. If all three agree, you trust the answer.

> **Say it in one line**
> EN: "We solved the equation with finite differences and checked it three ways: exact formulas, a separate Octave version, and the NEURON simulator."
> AR: «حللنا المعادلة بطريقة الفروق المحدودة وتحققنا منها بثلاث طرق: صيغ دقيقة، ونسخة مستقلة في أوكتاف، ومحاكي NEURON.»

---

## 9. The results

**Result 1: the signal slows before it stops.** Lesion over 2 internodes:

| Severity s | Delay | What happens |
|---|---|---|
| 0 | 57.8 µs | healthy |
| 0.02 | 67.7 µs (+17 %) | slower |
| 0.05 | 85.0 µs (+47 %) | much slower |
| 0.1 | — | **blocked** at the exit node (SF 0.99) |

As damage grows further, the failure point moves **backwards**: node 10 → 9 → 8 → 7.

Say "the signal takes **47 % longer to cross**", not "47 % slower".

**Result 2: longer lesions block at less damage.**

| Lesion length m | 1 | 2 | 3 | 4 |
|---|---|---|---|---|
| s_c | 0.184 | 0.097 | 0.069 | 0.055 |
| roughly | 18 % | 10 % | 7 % | 5.5 % |

**Result 3: capacitance causes the block.** We changed one property at a time:

| Change only… | s_c (m = 1 / 2 / 4) |
|---|---|
| the capacitance | 0.19 / 0.098 / 0.056: almost the full effect |
| the leak | 0.94 / 0.88 / 0.80: almost no effect |

**Result 4: delay and safety factor react before λ_eff.** λ_eff is about 323 µm at s = 0.1 and 317 µm at s = 0.3, almost unchanged, while the signal is already blocked at s = 0.1.

**Result 5: no special failure at the exit of the lesion.** Naud & Longtin suggested the signal fails mainly where it **leaves** a lesion. In a single-hop test, damage behind the source and damage beyond the receiver gave the same result. A passive cable can't produce an exit-specific failure.

**Location:** a lesion near the stimulated start blocks more easily than one near the far end. Part of this comes from the **ends of our 19-node chain**, not from biology. Say: "location changes the outcome, partly because of the chain's ends." Don't say "location doesn't matter", and don't rank it against severity or length: we didn't compute s_c against location.

> **Say it in one line**
> EN: "A small loss makes the signal take 47 % longer to cross; about 10 % loss over two internodes stops it; and longer lesions stop it at less damage."
> AR: «فقدان بسيط يجعل الإشارة تستغرق وقتًا أطول بنسبة 47% لعبور المسافة؛ وفقدان نحو 10% على قطعتين يوقفها؛ وكلما طال الضرر توقفت بضرر أقل.»

---

## 10. Testing our own assumptions: trends vs numbers

We built **one main model** (passive + linear mixing). Then we built two variants **only to test it**:

| Variant | What changes | Question it answers |
|---|---|---|
| **Thinning** | the lesion is a **thinner sheath**, not a patchy one (the idea in recent papers) | What if our lesion rule is wrong? |
| **Active nodes** | the nodes have **real ion channels** (Frankenhaeuser–Huxley) instead of the 20 mV rule | What if the simple firing rule is wrong? |

**What we found:**

| Model | s_c for m = 1 → 4 | Direction |
|---|---|---|
| Main model (passive, linear mixing) | 0.184 → 0.055 | ↓ |
| Thinning | 0.83 → 0.55 | ↓ |
| Active nodes | 0.995 → 0.940 | ↓ |

- The **numbers change a lot** between models.
- The **direction is always the same**: longer lesions block at less damage, and the signal slows before it stops. With active nodes, the delay grows 5× (75 → 385 µs) before block.

So: **trust the trends, not the exact thresholds.** The passive model is **conservative**: it says block comes sooner than it really would.

A **trend** is the direction of a change ("more damage → more delay"), not an exact value ("85.0 µs").

> **Say it in one line**
> EN: "We tested our model against two variants; the exact numbers change, but the directions never do, so we trust the trends."
> AR: «اختبرنا نموذجنا مقابل نسختين أخريين؛ الأرقام الدقيقة تتغير لكن الاتجاهات لا تتغير أبدًا، لذلك نثق بالاتجاهات.»

---

## 11. The extension: can we find the parameters from data?

**The question:** if we only had a few noisy voltage measurements, could we recover r_a, r_m and c_m? This is the **inverse problem**.

| Method | Result |
|---|---|
| **PINN** (a neural network trained to obey the cable equation) | solves the forward problem well (field error 0.9 %), but **doesn't move its parameter guesses**: started 10 % off, r_a ends 13.5 % off |
| **Least squares with our own solver** | recovers the parameters to about **1 %** |

We present this honestly: **the PINN didn't work as a parameter estimator in our implementation; the classical method did.**

> **Say it in one line**
> EN: "A neural network (PINN) could not recover the parameters from data, but a classical least-squares fit with our solver recovered them to about 1 %."
> AR: «لم تستطع الشبكة العصبية (PINN) استرجاع المعاملات من البيانات، بينما استرجعتها طريقة المربعات الصغرى مع محلّلنا بدقة نحو 1%.»

---

## 12. How our work differs from others

| Earlier work | What they did | What we do differently |
|---|---|---|
| **Koles & Rasminsky (1972)** and later active models | detailed ion-channel models that varied the damage | we use a **simpler model we can check exactly** |
| **Schmidt & Knösche (2019)** | simple cable model of **healthy** myelin | we take their parameters and **add the damage** |
| **Naud & Longtin (2019)** | simple damage model that changes λ; **guessed** exit failure | we change r_m and c_m directly, vary s, m, j together, and **test their guess** |
| **Sengupta et al. (2025)** | judge damage through λ | we show the **delay warns earlier** than λ_eff |

**What we add:**

1. One simple model where severity, length and location are all varied.
2. Checked exactly, three independent ways.
3. A published guess tested (exit failure).
4. Our own assumptions tested with two variants.

We **don't** claim to be the first to vary lesion severity or length: active models have done that since 1972.

> **Say it in one line**
> EN: "Others used complex models that can't be checked exactly, or simple models of healthy fibres; we put the damage into the simple model and checked it exactly."
> AR: «استخدم الآخرون نماذج معقدة لا يمكن التحقق منها بدقة، أو نماذج بسيطة لألياف سليمة؛ أما نحن فأدخلنا الضرر في النموذج البسيط وتحققنا منه بدقة.»

---

## 13. Honest limits, and words to use and avoid

**Limits** (say them before the examiner does):

- The model is **passive**, so delay and safety factor are approximate measures (proxies).
- The exact thresholds depend on the lesion rule and on the simple firing rule.
- One fibre size, frog-based constants, one isolated axon.
- **No clinical validation**: our delays are microseconds at one lesion; clinical tests measure milliseconds over whole nerve pathways.

**Words to use and avoid:**

| ❌ Don't say | ✅ Say instead |
|---|---|
| "47 % slower" | "takes 47 % longer to cross" |
| "location doesn't matter" | "location changes the outcome, partly because of the chain's ends" |
| "10 % myelin loss blocks real nerves" | "in our passive model, about 10 % loss blocks; with real ion channels it takes almost full loss" |
| "we validated the model clinically" | "we verified the solver; the clinical data are only context" |
| "the PINN estimated the parameters" | "the PINN didn't recover them; least squares did" |
| "we are the first to study lesion severity" | "we add a passive lesion model checked exactly three ways" |

---

## 14. Self-test (answers below)

1. What does myelin do, and what is a node of Ranvier?
2. Name the three electrical properties of the cable and say which two change in a lesion.
3. Say the cable equation in words.
4. What does "passive" mean, and how does the signal still move?
5. What are s, m and j?
6. Why does 10 % myelin loss have such a big effect in our model?
7. What is the safety factor? What does SF = 0.99 mean?
8. What is critical severity, and how do we find it?
9. Why does λ_eff miss mild damage while the delay sees it?
10. What are the three checks, and what mistake does each catch?
11. What happens to the delay at s = 0.05, m = 2?
12. How does s_c change with lesion length?
13. Why do we trust trends and not exact numbers?
14. What happened with the PINN?
15. What is new in our work compared with Schmidt & Knösche and with Naud & Longtin?

**Answers**

1. It insulates the axon so the signal jumps quickly; a node is a 1 µm bare gap where the signal is renewed.
2. r_a, r_m, c_m. In the lesion only r_m and c_m change.
3. Charging = what flows in along the axon − what leaks out + what is injected.
4. The membrane only leaks and stores charge; each node fires a fixed pulse when it reaches 20 mV.
5. Severity (how much myelin is lost, 0–1), length (how many internodes), location (where the lesion starts).
6. It triples the membrane capacitance, so the next node must supply much more charge.
7. Peak voltage ÷ 20 mV. SF = 0.99 means the node got just below threshold and failed.
8. The smallest damage at which the signal stops; found by bisection (halve the range 10 times).
9. λ_eff uses a steady voltage, which doesn't charge anything, so it ignores c_m; mild damage mostly raises c_m.
10. Exact formulas (maths), Octave (code bugs), NEURON (shared misunderstanding; checks the full chain).
11. It rises from 57.8 to 85.0 µs: the signal takes 47 % longer to cross.
12. It falls: 0.184, 0.097, 0.069, 0.055 for m = 1 to 4.
13. The numbers change between models, but the directions are the same in all three.
14. It didn't move its parameter guesses (r_a stayed 13.5 % off); least squares recovered them to about 1 %.
15. Schmidt & Knösche modelled healthy fibres; we added the damage. Naud & Longtin guessed exit failure; we tested it and found no exit-specific failure in a passive cable.

---

## 15. The ten numbers everyone should know

| Number | Meaning |
|---|---|
| **20 mV** | firing threshold of each node |
| **157 pA, 0.1 ms** | the current pulse each node fires |
| **19 nodes** | length of the chain |
| **689 µm / 38.9 µm** | λ of healthy myelin / bare membrane |
| **57.8 → 85.0 µs (+47 %)** | delay, healthy vs s = 0.05, m = 2 |
| **0.184 → 0.055** | s_c for lesion length 1 → 4 |
| **×3 / ×22** | capacitance at s = 0.1 / s = 1 |
| **9.27×10⁻³ → 3.51×10⁻⁵** | solver error over a 16× finer grid (second order) |
| **2.8 µs** | largest difference from NEURON |
| **≥ 0.94** | s_c with real ion-channel nodes |

---

## 16. Glossary

| Term | Simple meaning | بالعربي |
|---|---|---|
| Axon | the long cable of a nerve cell | المحور العصبي |
| Myelin | insulating layer around the axon | الميالين (الغمد النخاعي) |
| Node of Ranvier | bare gap where the signal is renewed | عقدة رانفييه |
| Internode | one myelinated segment | القطعة بين العقدتين |
| Demyelination / lesion | loss of myelin in one region | زوال الميالين / الآفة |
| Cable equation | the PDE for voltage along the axon | معادلة الكابل |
| r_a, r_m, c_m | resistance along, wall resistance, wall capacitance | المقاومة المحورية، مقاومة الغشاء، سعة الغشاء |
| Length constant λ | how far a steady voltage spreads | ثابت الطول |
| Time constant τ | how fast the membrane charges | ثابت الزمن |
| Passive model | membrane only leaks and stores charge | نموذج سلبي (غير نشط) |
| Threshold relay | each node fires when it reaches 20 mV | الترحيل بالعتبة |
| Severity s | fraction of myelin lost | شدة الضرر |
| Safety factor | peak voltage ÷ threshold | معامل الأمان |
| Delay | signal travel time | زمن التأخير |
| Critical severity s_c | damage at which the signal stops | الشدة الحرجة |
| Bisection | halving search | طريقة التنصيف |
| Finite differences | solving by cutting into tiny pieces | الفروق المحدودة |
| Convergence | error falls as the grid gets finer | التقارب |
| Trend | direction of a change | الاتجاه |
| PINN | neural network trained to obey the equation | شبكة عصبية مقيدة بالفيزياء |
| Least squares | fitting by minimising the error | المربعات الصغرى |
