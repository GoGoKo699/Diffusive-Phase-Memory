# Realizing the truncated kernel with positive operations

The classical simulator uses a uniform grid of M>2K+1 angles, transitioning from x to y with probability $`p_K`$(y−x)/M. This is normalized and nonnegative. For any tester event the path integral has degree at most 2K+1 in each phase, since at most two kernels and one phase gate involve it. Grid quadrature is exact even for adaptive controls by linearity, so M=2K+2 works.

For a smaller quantum realization, factor the kernel into an encoding of x as a state and a measurement with outcome y. Choose K sufficiently large for the construction below, with K≥R. Choose a fixed $`0\lt t\lt \min(p)/4`$ and a fixed R large enough that the low polynomial $`p_R`$−t is positive and

```math
2\sum_{k>R}\sqrt{2\lambda_k/t}\le1.
```

Take K≥R, increasing the truncation cutoff by a fixed amount if needed. Use a direct sum with classical sector probability 1−t and quantum sector probability t.

* Low frequencies. The density f=($`p_R`$−t)/(1−t) has a positive minimum. Choose a fixed integer L>R so large that multiplying its Fourier coefficients at |k|≤R by 1/(1−|k|/L) leaves a nonnegative density g. This is possible by uniform convergence on the finite sum. The Fejér density $`h(x)=|\sum_{j=0}^{L-1}\exp(ijx)|^2/L`$ has coefficients 1−|k|/L there. For grid size B>R+L encode x as a classical label z with probabilities g(z−x)/B, then sample y according to h(y−z). Exact quadrature gives f(y−x). This sector uses B states independent of N.
* High frequencies. Take a power of two d with d²−1≥2(K−R) and d=O(√K) for K>R. For K=R use the uniform high-sector density with d=1. For K>R choose distinct nonidentity Pauli strings $`P_k,Q_k`$ on log₂d qubits and define $`H(x)=\sum_{R\lt k\le K}\sqrt{2\lambda_k/t}[P_k\cos(kx)+Q_k\sin(kx)]`$. The norm is at most one. Encode (I+H(x))/d and measure the density I+H(y) relative to normalized circle measure. Positivity and normalization hold directly. Pauli orthogonality yields density $`1+(2/t)\sum_{R\lt k\le K}\lambda_k\cos(k(y-x))`$.

The weighted combination gives $`p_K`$ exactly. Start with a fresh uniform phase, apply the gate and encode the phase. At the next step measure y, apply its gate and re-encode y, discarding local records within that slot. Dimension B+d suffices. The continuous within-slot average defines a finite-dimensional channel. For exact finite quadrature, the measurement density has degree at most max(K,L−1), since the low sector uses the Fejér density. The gate adds at most one and the new memory state adds at most K. Thus a uniform grid with more than max(K,L−1)+1+K points suffices. For K≥L−1 this reduces to more than 2K+1 points.

[Cubic attenuation under adaptive controls](cutoff.md) · [Reading route](README.md) · [Repeated rank tests](converse.md)
