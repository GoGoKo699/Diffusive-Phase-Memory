# Verifying the finite examples

Use Python 3.10 or later with NumPy. Run the following command from the repository root, with assertions enabled.

```sh
python3 verification/check.py
```

Expected output

```text
Positive harmonic encoding and 25 GHZ cross moments passed.
```

The check forms all state and measurement matrices in an example with cutoff 8 and compares their overlap to the target kernel on a 41-point grid. For a Fejér density of degree 15 it also verifies the required moments on a 25-point grid and detects aliasing on an 18-point grid. It then propagates 25 pairs of GHZ lengths through a phase chain and checks the diagonal witness. These finite examples leave uniform error over adaptive testers to the proof.

[Scientific reading route](../science/README.md) · [Test source](check.py) · [Overview](../README.md)
