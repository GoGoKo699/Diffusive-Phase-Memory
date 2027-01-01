"""Check a positive finite Fourier realization and a rank witness independently."""
from itertools import product
import numpy as np

if not __debug__:
    raise RuntimeError("Enable Python assertions to run these checks.")

a, t, R, K, L = 1.1, 0.05, 2, 8, 16
B = R + L + 1
phases = np.arange(41)*2*np.pi/41
labels = np.arange(B)*2*np.pi/B
low = np.array([1+sum(2*np.exp(-a*k*k)*np.cos(k*(labels-x))/((1-t)*(1-k/L))
                     for k in range(1,R+1)) for x in phases])/B
read = np.array([abs(np.exp(1j*np.outer(phases-z,np.arange(L))).sum(1))**2/L
                 for z in labels])
assert np.min(low) >= 0 and np.min(read) >= 0
assert np.allclose(low.sum(1),1) and np.allclose(read.mean(1),1)
basis = [np.eye(2), np.array([[0,1],[1,0]]), np.array([[0,-1j],[1j,0]]), np.diag([1,-1])]
paulis = [np.kron(p,q) for p,q in product(basis,repeat=2)][1:]
H = np.array([sum(np.sqrt(2*np.exp(-a*k*k)/t) *
                  (np.cos(k*x)*paulis[2*i]+np.sin(k*x)*paulis[2*i+1])
                  for i,k in enumerate(range(R+1,K+1))) for x in phases])
povm = np.eye(4)+H
assert np.min(np.linalg.eigvalsh(povm)) > 0 and np.allclose(povm.mean(0),np.eye(4))
kernel = (1-t)*low@read+t*np.einsum('xij,yji->xy',povm,povm)/4
expected = 1+sum(2*np.exp(-a*k*k)*np.cos(k*(phases[:,None]-phases))
                 for k in range(1,K+1))
assert abs(kernel-expected).max() < 1e-12

# In the low sector the measurement density can have higher degree than K.
# Integrate its product with all gate and re-encoding harmonics.
def moments(grid_size):
    x = 2*np.pi*np.arange(grid_size)/grid_size
    f = abs(np.exp(1j*np.outer(x, np.arange(L))).sum(1))**2/L
    return f @ np.exp(1j*np.outer(x, np.arange(K+2))) / grid_size

expected_moments = np.maximum(1-np.arange(K+2)/L, 0)
assert np.max(abs(moments(max(K,L-1)+K+2)-expected_moments)) < 1e-12
assert np.max(abs(moments(2*K+2)-expected_moments)) > .1

# Average the GHZ outcomes by direct phase-chain propagation.
a = 0.1
P = (1+sum(2*np.exp(-a*k*k)*np.cos(k*(phases[:,None]-phases))
           for k in range(1,20)))/len(phases)
for k,l in product(range(1,6),repeat=2):
    moment = 0
    for s in (-1,1):
        f = np.ones(len(phases),complex)/len(phases)
        for c in [1]*k+[s]*l:
            f = (f*np.exp(1j*c*phases))@P
        moment += f.sum().real/2
    exact = np.exp(-a*(k*k+2*sum(j*j for j in range(k))))/2 if k==l else 0
    assert abs(moment-exact) < 1e-11
print("Positive harmonic encoding and 25 GHZ cross moments passed.")
