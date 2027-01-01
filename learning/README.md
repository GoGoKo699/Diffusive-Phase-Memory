# A learning route through diffusive phase memory

## From the textbook to the model

John Watrous, [*The Theory of Quantum Information*](https://cs.uwaterloo.ca/~watrous/TQI/), Cambridge University Press, 2018.

Use [§§2.2–2.3 on channels and measurements](https://cs.uwaterloo.ca/~watrous/TQI/TQI.2.pdf) and [§§3.1 and 3.3 on discrimination](https://cs.uwaterloo.ca/~watrous/TQI/TQI.3.pdf). A register is carried from one use to the next. Its channel can encode a state and later measure it. Our distance divides trace norm by two and optimizes over entire sequences of interventions. Unlike a one-use channel distance, it can detect tiny correlations by repeating a test. The Fourier cutoff and the causal realization are derived in this project.

## The 30 milestones

Nine background steps separate the hidden process, the tester and the simulator. The next twenty-one explain the harmonic cutoff, its physical realization and a lower bound that survives correlations between trials.

Each step lists the preceding step it builds on. The linked section identifies where the connection enters the argument.

### Background and preliminaries

| Step and prerequisite | Question | Understanding target and connection |
|---|---|---|
| M01 · start | Which gate is supplied? | One qubit receives a phase on its excited component at each slot. [Process and memory model](../science/result.md) |
| M02 · M01 | What is hidden from the tester? | The initial angle and all later wrapped-normal increments remain inside the process. [Process and memory model](../science/result.md) |
| M03 · M02 | How does diffusion act on a harmonic? | Its k-th Fourier multiplier is exp(−ak²), strongly suppressing rapid oscillations. [Process and memory model](../science/result.md) |
| M04 · M03 | Why is the process stationary? | Adding an independent circular increment to the uniform law preserves the marginal. [Process and memory model](../science/result.md) |
| M05 · M04 | Why can history still matter? | A uniform marginal phase can be highly correlated with the preceding one. [Process and memory model](../science/result.md) |
| M06 · M05 | What counts as persistent memory? | Every record connecting slots counts, including an internal classical seed. [Process and memory model](../science/result.md) |
| M07 · M06 | How is a simulator tested? | The tester can retain references, intervene adaptively and distinguish entire transcripts. [Process and memory model](../science/result.md) |
| M08 · M07 | Why use trace distance? | It is the largest event-probability difference obtainable in a final measurement. [Process and memory model](../science/result.md) |
| M09 · M08 | What is the difference between states and dimensions? | A D-state classical register spans D coordinates, while D-dimensional quantum operators span D². [Process and memory model](../science/result.md) |

### Narrative and innovation

| Step and prerequisite | Question | Understanding target and connection |
|---|---|---|
| M10 · M09 | What does a Fourier block encode? | It sums the tester state weighted by one harmonic of the hidden phase. [Cubic attenuation under adaptive controls](../science/cutoff.md) |
| M11 · M10 | How far can a gate shift a block? | The diagonal part is unchanged and the two off-diagonal parts shift by one in opposite directions. [Cubic attenuation under adaptive controls](../science/cutoff.md) |
| M12 · M11 | Why can feedback be included? | Known tester channels contract trace norm even when acting on a reference. [Cubic attenuation under adaptive controls](../science/cutoff.md) |
| M13 · M12 | What path reaches harmonic k? | Each of at least k increments charges a squared-frequency penalty, giving a cubic exponent. [Cubic attenuation under adaptive controls](../science/cutoff.md) |
| M14 · M13 | How is a path estimate turned into total error? | Replace one transition at a time, leaving the earlier history exact and later evolution physical. [Cubic attenuation under adaptive controls](../science/cutoff.md) |
| M15 · M14 | Why can a Fourier cutoff remain positive? | The strictly positive heat kernel has uniformly convergent Fourier partial sums. [Cubic attenuation under adaptive controls](../science/cutoff.md) |
| M16 · M15 | How many classical angles suffice? | A grid exceeding the maximum degree in every angle gives exact quadrature for the truncated process. [Positive classical and quantum simulators](../science/simulation.md) |
| M17 · M16 | Why split the kernel into two sectors? | Large low frequencies need a different positive encoding from the small rapidly decaying tail. [Positive classical and quantum simulators](../science/simulation.md) |
| M18 · M17 | How does the Fejér kernel help? | Invert finitely many of its positive coefficients while retaining a positive low-frequency density. [Positive classical and quantum simulators](../science/simulation.md) |
| M19 · M18 | How do Pauli operators encode the tail? | Orthogonality provides two traceless coordinates for every retained positive frequency. [Positive classical and quantum simulators](../science/simulation.md) |
| M20 · M19 | What guarantees valid quantum operations? | Absolute coefficient bounds ensure both state and measurement densities are positive. [Positive classical and quantum simulators](../science/simulation.md) |
| M21 · M20 | Does continuous sampling require continuous storage? | A sampled angle is discarded within a slot once its successor state has been encoded. [Positive classical and quantum simulators](../science/simulation.md) |
| M22 · M21 | How do two GHZ probes test a cut? | The first signs a memory state and the second applies a linear functional to it. [Repeated rank tests](../science/converse.md) |
| M23 · M22 | What limits the simulator correlation rank? | The matrix factors through either the D or the D² dimensional operator space. [Repeated rank tests](../science/converse.md) |
| M24 · M23 | Why is the true matrix diagonal? | The uniform initial phase removes unequal frequencies and all sum terms. [Repeated rank tests](../science/converse.md) |
| M25 · M24 | Where does the smallest diagonal come from? | Equal lengths produce a triangular sequence of increment coefficients with cubic squared sum. [Repeated rank tests](../science/converse.md) |
| M26 · M25 | Why insert idle slots? | Mixing suppresses the conditional bias of the next starting phase after any past transcript. [Repeated rank tests](../science/converse.md) |
| M27 · M26 | How does rank yield a statistical gap? | A null vector bounds the Frobenius error and randomized settings translate it to variation distance. [Repeated rank tests](../science/converse.md) |
| M28 · M27 | Why can blocks be repeated despite correlations? | The affinity contracts conditionally for each history, so the contractions multiply. [Repeated rank tests](../science/converse.md) |
| M29 · M28 | When does the test separate the processes? | A suitably small cube-root logarithmic number of lengths leaves enough repeated blocks for near-certain detection. [Repeated rank tests](../science/converse.md) |
| M30 · M29 | What is the resource advantage? | The square root in register dimension halves the leading bit count, with no gate-cost guarantee. [Process and memory model](../science/result.md) |

[Scientific reading route](../science/README.md) · [Sources](../references/README.md) · [Overview](../README.md)
