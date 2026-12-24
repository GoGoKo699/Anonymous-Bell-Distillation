"""Compare finite_check.blocks with a full qubit density matrix, using NumPy.

Run with python -B direct_check.py beside finite_check.py. All positive input
and output spins are checked for even n through 8. The output decoder drops
L=0. It traces over every copy of a given spin, so permuting the carriers
before this identical local noise cannot affect the decoded state.
"""

from math import comb, sqrt

import numpy as np

from finite_check import blocks


def noisy_bell(n, J):
    """Encode the reference Bell qubit in the two highest levels of spin J."""
    M = 2 * J
    code = np.zeros((2, 2**M))
    code[0, 0] = 1
    code[1, [1 << i for i in range(M)]] = 1 / sqrt(M)
    singlet = np.array([0, 1, -1, 0]) / sqrt(2)
    for _ in range((n - M) // 2):
        code = np.kron(code, singlet)
    state = code.ravel() / sqrt(2)
    rho = np.outer(state, state.conj()).reshape([2] * (2*n + 2))

    # In the rotated axes (y,z,x), the physical Z error is the local Y.
    I = np.eye(2)
    Y = np.array([[0, -1j], [1j, 0]])
    identity = np.einsum("rp,sq->rspq", I, I)
    flip = np.einsum("rp,sq->rspq", Y, Y.conj())
    replace = np.einsum("rs,pq->rspq", I / 2, I)
    channel = (4/5) * ((7/8)*identity + (1/8)*flip) + (1/5)*replace
    for i in range(n):
        # Axis zero on each side of the density matrix is Alice's reference.
        axes = [1 + i, n + 2 + i]
        rho = np.tensordot(channel, rho, axes=([2, 3], axes))
        rho = np.moveaxis(rho, [0, 1], axes)
    return rho.reshape(2, 2**n, 2, 2**n)


def top_levels(n):
    """Find all highest weight vectors and their matched first descendants."""
    dim = 2**n
    raising = np.zeros((dim, dim))
    for k in range(dim):
        for i in range(n):
            if k & (1 << i):
                raising[k ^ (1 << i), k] = 1
    for L in range(1, n//2 + 1):
        # The spin-L highest weights are ker(J_+) in magnetic sector m=L.
        weight = n//2 - L
        sector = np.eye(dim)[:, [k for k in range(dim) if k.bit_count() == weight]]
        B = raising @ sector
        eigenvalues, V = np.linalg.eigh(B.T @ B)
        highest = sector @ V[:, np.abs(eigenvalues) < 1e-9]
        lower = raising.T @ highest / sqrt(2*L)
        multiplicity = comb(n, weight) - (comb(n, weight-1) if weight else 0)
        assert highest.shape == (dim, multiplicity)
        yield L, np.stack((highest, lower))


def main():
    checked, worst = 0, 0.0
    for n in (2, 4, 6, 8):
        levels = dict(top_levels(n))
        for J in range(1, n//2 + 1):
            rho = noisy_bell(n, J)
            expected = list(blocks(n, 2*J))
            assert [L for L, _ in expected] == list(levels)
            for L, (a, b, d, D, h, e) in expected:
                W = levels[L]
                actual = np.einsum(
                    "iajb,kam,lbm->ikjl", rho, W.conj(), W, optimize=True
                ).reshape(4, 4)
                target = np.array([[a, 0, 0, h], [0, b, e, 0],
                                   [0, e, d, 0], [h, 0, 0, D]])
                np.testing.assert_allclose(
                    actual, target, rtol=0, atol=1e-13, err_msg=f"{n=} {J=} {L=}"
                )
                worst = max(worst, float(np.max(np.abs(actual - target))))
                checked += 1
    print(f"Passed {checked} spin pairs through n=8. Max absolute error {worst:.3g}.")


if __name__ == "__main__":
    main()
