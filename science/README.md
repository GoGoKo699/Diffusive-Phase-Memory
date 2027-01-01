# How much memory does phase diffusion require?

At fixed positive phase diffusion, simulating N sequential qubit rotations against arbitrary adaptive tests to fixed error requires and suffices with Θ($`(\log N)^{1/3}`$) classical states or Θ((log N)^(1/6)) quantum dimensions.

1. [Process and memory model](result.md)
2. [Cubic attenuation under adaptive controls](cutoff.md)
3. [Positive classical and quantum simulators](simulation.md)
4. [Repeated rank tests](converse.md)

The memory sizes count all internal records that persist across slots. Fresh local operations, temporary workspace and known time dependence are free. The quantum advantage halves the leading bit count. It does not establish a gate-count advantage.

[Overview](../README.md) · [30 milestones](../learning/README.md) · [References](../references/README.md) · [Finite checks](../verification/README.md)
