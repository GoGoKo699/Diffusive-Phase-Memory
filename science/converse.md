# Why fewer states fail

Write r=D for classical memory and r=D² for quantum memory. Fix a block of 2m active slots, with m=r+1. Independently choose k,l uniformly from 1 through m. On the last k slots of the first half send a GHZ probe (|0…0⟩+|1…1⟩)/√2 and measure X parity A. In the first l slots of the second half do the same with a fresh probe, obtaining B. Use |0⟩ and discard output elsewhere. Keep first-half data for scoring only, with no feedforward into the second half.

Condition on the entire transcript before this block. The simulator's matrix E[AB|k,l] has rank at most r. Indeed each k yields a signed difference of two subnormalized memory operators at the cut, and each l yields a linear functional there. This remains true for arbitrary time dependence and correlations left by previous blocks.

With a uniform starting phase the true matrix is diagonal. The two parities have conditional means equal to cosines of sums of phases. Averaging the initial phase kills unequal lengths. At equal length k the difference of the sums has increment coefficients of absolute values 1,2,...,k,...,2,1, giving diagonal

```math
b_k=\tfrac12\exp\left[-a\left(k^2+2\sum_{i=1}^{k-1}i^2\right)\right].
```

Thus $`b_m\ge\exp(-C_a m^3)`$. The Frobenius distance to a rank-r matrix is at least bₘ by testing its null vector. To handle arbitrary prior history prepend $`W=O_a(m^3+1)`$ idle slots to each block. Wrapped diffusion makes the conditional starting distribution uniformly close to uniform, since the Fourier tail after W steps sums to at most $`2\sum_{i\ge1}e^{-aWi^2}`$. Choose W to make every matrix entry change at most bₘ/(2m). The Frobenius distance remains at least bₘ/2 for every common history.

For the law of (k,l,A,B) the conditional total variation gap is at least bₘ/(4m²), by summing absolute expectation differences over the settings. Its Hellinger affinity is at most 1−bₘ²/(32m⁴) by Cauchy–Schwarz. Multiplying the conditional bounds over ⌊N/(2m+W)⌋ blocks bounds the full transcript affinity from above, without independence of simulated blocks. Total variation is at least one minus that affinity. If $`m\le c_a(\log N)^{1/3}`$ for a sufficiently small constant depending on a, it tends to one. This is an admissible tester, proving both lower bounds.

## Scope and precedents

[Balanced tensor truncation](https://arxiv.org/abs/2612.37806) uses the future effects of memory components on observables in open-system simulation. The present criterion permits adversarial controls and requires physical channels. [Quantum generation of stochastic processes](https://doi.org/10.1088/1367-2630/addc10) studies spectral constraints on memory. [Wang](https://arxiv.org/abs/2612.24026) gives reset-based rank witnesses and Pauli constructions for continuous-time processes. Here the rank argument is strengthened by repeated conditional testing and matched by a positive realization for a quantum-input process. [Quantum Phase Drift Capacity](https://github.com/GoGoKo699/Quantum-Phase-Drift-Capacity/blob/05c18e27cb8de4e30282086613d6daefded0563c/science/growing-diagnostics.md) studies the transmission rate and harmonic diagnostics. [Quantum Bath Memory Gap](https://github.com/GoGoKo699/Quantum-Bath-Memory-Gap/blob/8cf3ac8867f6ba3b7a270b8ba42cff3963701dad/science/results.md) lets a simulator keep classical records for free. Such a convention would remove this example's memory problem entirely.

[Positive classical and quantum simulators](simulation.md) · [Reading route](README.md) · [Sources](../references/README.md)
