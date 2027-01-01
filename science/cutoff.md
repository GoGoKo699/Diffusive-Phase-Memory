# Why truncation works for arbitrary controls

Let $`p_K`$ retain frequencies through K. For K sufficiently large this is a probability density because p is continuous and strictly positive on a compact circle and the Fourier series converges uniformly. We compare true and truncated transitions one transition at a time, with every earlier transition true.

Before a slot let Fⱼ be the j-th Fourier block of the tester's joint state density conditioned on the phase, with the phase probability included. Thus ‖Fⱼ‖₁≤1. Include the input qubit, all references and classical controls in that state. The gate's diagonal and two off-diagonal block maps shift j by 0,+1,−1. Each map contracts trace norm on all operators by pinching or left and right projection. Intervening channels also contract it by operator norm contractivity of their unital adjoints. A true transition then multiplies frequency j by $`\lambda_{|j|}`$. Consequently

```math
\|F_j(\mathrm{next})\|_1\le e^{-aj^2}\sum_{|s|\le1}\|F_{j+s}\|_1.
```

For j≠0 iterate |j| times backwards, stopping sooner only if the initial uniform law kills the path. This bounds the block by $`3^{|j|}\exp(-a\sum_{\ell=1}^{|j|}\ell^2)`$. At the changed transition the omitted blocks are precisely those with |j|>K. Integrated trace norm is bounded by the sum of their norms. Subsequent physical evolution cannot increase it. Telescoping costs at most $`C_a N \exp(-c_a K^3)`$, so K of order $`(\log N)^{1/3}`$ suffices. A direct total variation estimate on each increment would pay only the quadratic exponent of the bare heat kernel.

[Process and memory model](result.md) · [Reading route](README.md) · [Positive classical and quantum simulators](simulation.md)
