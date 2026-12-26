"""Direct density-matrix checks for noisy matching advice, with all slots kept."""

from collections import Counter
from fractions import Fraction
from itertools import combinations, permutations, product
from math import comb, factorial, log2
import os

for key in ("OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS", "OMP_NUM_THREADS"):
    os.environ[key] = "1"

import numpy as np


def noisy_link(phase=1/8):
    """Start from Phi+, flip Bob's phase, then replace his half with chance 1/5."""
    phi = np.array([1., 0., 0., 1.]) / np.sqrt(2)
    state = np.outer(phi, phi)
    z = np.kron(np.eye(2), np.diag([1, -1]))
    state = (1-phase)*state + phase*(z @ state @ z)
    alice = np.trace(state.reshape(2, 2, 2, 2), axis1=1, axis2=3)
    return (4*state + np.kron(alice, np.eye(2)/2))/5


def reorder(state, order):
    """List the old qubit at each new position, on both matrix indices."""
    n = len(order)
    axes = tuple(order) + tuple(n+i for i in order)
    return state.reshape((2,)*(2*n)).transpose(axes).reshape(state.shape)


def partial_transpose(state, alice_dim):
    d = state.shape[0] // alice_dim
    return state.reshape(alice_dim, d, alice_dim, d).swapaxes(0, 2).reshape(state.shape)


def hidden_link():
    # Switch off phase flips to test the stronger isotropic PPT certificate.
    # m includes the signal. Each of m equally likely placements keeps all dummies.
    for m, target in ((7, -1/35), (8, 0.)):
        d = 2**(m-1)
        raw = np.kron(noisy_link(phase=0), np.eye(d)/d)
        state = np.zeros_like(raw)
        for slot in range(1, m+1):
            order = list(range(m+1))
            order[1], order[slot] = order[slot], order[1]
            state += reorder(raw, order)/m
        minimum = len(state)*np.linalg.eigvalsh(partial_transpose(state, 2))[0]
        np.testing.assert_allclose(minimum, target, atol=1e-12, rtol=0)
        print(f"Hidden link in {m} slots, scaled minimum {minimum:.12g}")


def shuffled(n, width):
    """Condition the destination of Alice's first partner to be in the first bin."""
    pairs = np.ones((1, 1))
    for _ in range(n):
        pairs = np.kron(pairs, noisy_link())
    state = np.zeros_like(pairs)
    alice = [2*i for i in range(n)]
    for senders in permutations(range(n)):
        if 0 in senders[:width]:
            state += reorder(pairs, alice + [2*i+1 for i in senders])
    return state/(width*factorial(n-1))


def coarse_bin():
    # Build independent batches in order A_bin, B_bin, A_rest, B_rest.
    n = 4
    for b in (1, 2, 3):
        direct = shuffled(n, b)
        product = np.kron(shuffled(b, b), shuffled(n-b, n-b))
        alice = list(range(b)) + list(range(2*b, n+b))
        bob = list(range(b, 2*b)) + list(range(n+b, 2*n))
        reduced = sum(reorder(product, [0, *p, *bob])
                      for p in permutations(alice[1:]))/factorial(n-1)
        np.testing.assert_allclose(direct, reduced, atol=1e-14, rtol=0)
        if b == 2:
            # Omitting the final shuffle on Alice would expose a false partition.
            assert np.linalg.norm(direct - reorder(product, alice + bob)) > 0.01
    print("Full four-pair bin states agree at widths 1, 2, 3.")


def no_message():
    for n in range(1, 5):
        state = shuffled(n, n)
        d = 2**n
        # Both project onto the span of the two constant strings.
        corners = [0, d-1, (d-1)*d, d*d-1]
        kept = state[np.ix_(corners, corners)]
        pt = partial_transpose(kept, 2)
        minimum = np.linalg.eigvalsh(pt)[0]
        np.testing.assert_allclose(minimum, (0.1**n - 0.6**n)/d, atol=1e-14, rtol=0)
        np.testing.assert_allclose(kept.trace(), 2*(0.9**n + 0.1**n)/d,
                                   atol=1e-14, rtol=0)
        assert minimum < 0
    print("The unannounced shuffle retains a negative projected transpose through n=4.")


def reserve_law():
    # Pick a marked slot inside S, then R dummies among all other slots.
    n, m, R = 14, 10, 9
    slots, S = set(range(n)), set(range(m))
    counts = Counter()
    for marked in S:
        for dummies in combinations(slots - {marked}, R):
            counts[frozenset((*dummies, marked))] += 1
    by_t = Counter()
    for U, count in counts.items():
        t = len(U & S)
        assert count == t
        by_t[t] += count
    for t, count in by_t.items():
        assert count == m * comb(m-1, t-1) * comb(n-m, R-t+1)
        if t >= 9:
            continue
        assert Fraction(count, by_t[t+1]) == Fraction(t*(n-m-R+t), (m-t)*(R-t+1))
        moved = Counter()
        for U in counts:
            if len(U & S) != t:
                continue
            for remove in combinations(U - S, 9-t):
                for add in combinations(S - U, 9-t):
                    moved[(U - set(remove)) | set(add)] += 1
        assert set(moved) == {U for U in counts if len(U & S) == 9}
        assert len(set(moved.values())) == 1
    assert set(by_t) == set(range(6, 11))
    print("Marked subsets and the coupling to nine slots agree at n=14.")


def address_rate():
    # Enumerate the accepted bit labels and their phase parities.
    labels = list(product((0, 1), repeat=2))
    w = dict(zip(labels, (15, 1, 3, 1)))
    bell = np.array([[1, 0, 0, 1], [1, 0, 0, -1],
                     [0, 1, 1, 0], [0, 1, -1, 0]]) / np.sqrt(2)
    # Swap the two middle labels so the smallest error is paired with Phi+.
    relabeled = bell[[0, 2, 1, 3]]
    np.testing.assert_allclose(relabeled @ noisy_link() @ relabeled.T,
                               np.diag(list(w.values()))/20, atol=1e-14, rtol=0)
    kept = Counter()
    for (x, z), (y, v) in product(labels, repeat=2):
        if x == y:
            kept[x, z ^ v] += w[x, z] * w[y, v]
    total = sum(kept.values())
    q = [kept[label]/total for label in labels]
    assert Fraction(total, 20**2) == Fraction(17, 25)
    np.testing.assert_allclose(q, np.array([113, 15, 5, 3])/136, atol=1e-15, rtol=0)
    rate = (total/800)*(1+sum(p*log2(p) for p in q))
    assert abs(rate - 0.0443829081339953) < 1e-14
    print("One-round addressed rate", rate)


if __name__ == "__main__":
    hidden_link()
    coarse_bin()
    no_message()
    reserve_law()
    address_rate()
    print("All bin checks passed.")
