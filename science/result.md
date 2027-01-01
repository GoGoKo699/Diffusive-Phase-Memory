# The memory needed to simulate phase diffusion

A gate with a hidden drifting phase can be easy to predict for a few uses. How many internal states must a simulator keep so that no experiment, even one with adaptive control and entanglement, can detect an error over a long run?

## The process and its memory

Each slot acts on a supplied qubit by diag(1,exp(iθ)). The initial phase is uniform. After each use add an independent real Gaussian increment of mean zero and variance 2a, for a fixed a>0, then reduce modulo 2π. The wrapped increment density relative to normalized circle measure is

```math
p(x)=1+2\sum_{k\ge1}\lambda_k\cos(kx),\qquad\lambda_k=e^{-ak^2}.
```

A causal simulator emits a qubit before the next slot. It may use known time-dependent channels and fresh randomness or ancillas. Its only link between slots is either a classical register of D values or a D-dimensional quantum register. Charge all persistent records, including correlated random seeds. The tester may keep unlimited references and choose arbitrary interventions. Error is the supremum of the final trace distance (half trace norm) over N-slot tests.

For any fixed 0 < ε < 1, the least memory dimensions at error ≤ε satisfy

```math
\begin{aligned}D_{\mathrm{classical}} &=\Theta_{a,\epsilon}((\log N)^{1/3}),\\D_{\mathrm{quantum}} &=\Theta_{a,\epsilon}((\log N)^{1/6}).\end{aligned}
```

The quantum construction measures the old memory and prepares the next memory afresh at every step. The advantage is in the dimension of the register, a factor of two in the leading logarithmic bit count. No universal gate count or finite-precision resource bound is asserted.

[Reading route](README.md) · [Cubic attenuation under adaptive controls](cutoff.md)
