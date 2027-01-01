# How much memory does phase diffusion require?

**A diffusing phase can be simulated with a quantum register whose dimension is only the square root of the classical state count.** This remains true when an experimenter chooses every intervention adaptively and can keep entangled references throughout the experiment.

For N qubit rotations, fixed positive phase diffusion and fixed strategy error strictly between zero and one, the minimum persistent register sizes satisfy

```math
D_{\mathrm{classical}}=\Theta((\log N)^{1/3}),\qquad D_{\mathrm{quantum}}=\Theta((\log N)^{1/6}).
```

A phase gate can advance a Fourier index only one step. Reaching a high index requires surviving an entire sequence of diffusion penalties. The simulator retains the accessible harmonics in a positive kernel and represents pairs of small Fourier coefficients by orthogonal Pauli operators. A sequence of entangled parity tests proves that smaller registers eventually fail.

The memory sizes count all internal records that persist across slots. Fresh local operations, temporary workspace and known time dependence are free. The quantum advantage halves the leading bit count. It does not establish a gate-count advantage.

## Read and reproduce

- [Process and memory model](science/result.md)
- [Cubic attenuation under adaptive controls](science/cutoff.md)
- [Positive classical and quantum simulators](science/simulation.md)
- [Repeated rank tests](science/converse.md)
- [30 milestones](learning/README.md) · [Related work](references/README.md) · [Reading guide](llms.txt)

Run `python3 verification/check.py` from the repository root using Python 3.10 or later with NumPy. The [verification guide](verification/README.md) gives the expected output and the limits of the checks.

## Purpose and contact

This repository serves as a record of the work and a guide for the author’s self-directed learning. For discussion or potential collaboration, please contact Ruge Lin at [gogoko699@gmail.com](mailto:gogoko699@gmail.com).
