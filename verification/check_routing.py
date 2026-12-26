"""Checks for the hidden routing protocols. Run from the repository root."""

from collections import Counter
from itertools import combinations, permutations, product
from math import comb, log2, sqrt

import numpy as np

from finite_check import diagnostics, limit, pumping


def hidden_routes(n, k):
    """Enumerate pinned sets and residual permutations with their multiplicities."""
    for moving in combinations(range(n), n-k):
        for senders in permutations(moving):
            route = list(range(n))
            for slot, sender in zip(moving, senders):
                route[slot] = sender
            yield tuple(route)


def reshuffling():
    routes = Counter(tuple(route[i] for i in order)
                     for route in hidden_routes(4, 2)
                     for order in permutations(range(4)))
    assert len(routes) == 24 and set(routes.values()) == {12}
    # Independently enumerate the bilateral CNOT on Bell labels.
    s = 0.513
    assert 1 + sum(x*log2(x) for x in ((1+s)/2, (1-s)/2)) < 0.2
    raw = limit(s)
    p, fidelity = diagnostics(raw)[:2]
    np.testing.assert_allclose([p, fidelity], [0.7046605183, 0.5273059857],
                               atol=1e-10, rtol=0)
    a, b, d, w, h, e = raw
    state = np.array([[a, 0, 0, h], [0, b, e, 0], [0, e, d, 0], [h, 0, 0, w]])
    bell = np.array([[1, 0, 0, 1], [1, 0, 0, -1],
                     [0, 1, 1, 0], [0, 1, -1, 0]]) / sqrt(2)
    q = np.diag(bell @ state @ bell.T) / p
    for _ in range(8):
        probs = sorted(q)
        labels = dict(zip(product((0, 1), repeat=2),
                          [probs[3], probs[0], probs[1], probs[2]]))
        kept = np.zeros(4)
        for (x, z), (y, v) in product(labels, repeat=2):
            if x == y:
                kept[2*x + (z ^ v)] += labels[x, z] * labels[y, v]
        p *= kept.sum()/2
        q = kept / kept.sum()
    rate = p * (1 + sum(x*log2(x) for x in q))
    np.testing.assert_allclose([p, rate], pumping(raw, 8, False)[1:],
                               rtol=1e-10, atol=0)
    assert abs(rate - 2.0155025491e-5) < 1e-14
    print("Reshuffled survival and rate", p, rate)


def noisy_pair(correct, bias):
    # Apply the two physical error steps directly to the pair density matrix.
    phi = np.array([1, 0, 0, 1])/sqrt(2)
    other = np.kron(np.eye(2)/2, np.diag([1+bias, 1-bias])/2)
    rho = correct*np.outer(phi, phi) + (1-correct)*other
    z = np.diag([1, -1, 1, -1])
    return 0.8*(7*rho + z @ rho @ z)/8 + 0.2*np.eye(4)/4


def probes():
    # 10 travellers, 2 zeros, 3 untouched probes, 32 of 35 weight-three words.
    words = list(combinations(range(7), 3))[:32]
    biases = [1 - 2*sum(i in word for word in words)/32 for i in range(7)]
    assert len(set(biases)) > 1
    senders = Counter(route[0] for route in hidden_routes(10, 5))
    total = sum(senders.values())
    assert total == 30240 and senders[0]*10 == total*6
    possible = [noisy_pair(1, 0)] + [noisy_pair(0, x) for x in [0, 0] + biases]
    actual = sum(senders[i]*pair for i, pair in enumerate(possible)) / total
    expected = noisy_pair(0.6, 1/9)
    np.testing.assert_allclose(actual, expected, atol=1e-14, rtol=0)
    assert np.linalg.norm(actual - noisy_pair(0.5, 1/9)) > 0.05
    print("Finite correct probability and wrong bias", senders[0]/total, 1/9)

    # At n=400, t=20 and w=95 the type class already fits all occupied labels.
    assert comb(380, 95) >= 2**300
    rho = noisy_pair(0.49, 0.475)
    pt = rho.reshape(2, 2, 2, 2).transpose(0, 3, 2, 1).reshape(4, 4)
    assert abs(16*np.linalg.det(pt[1:3, 1:3]) + 0.01363844) < 1e-13
    assert np.linalg.eigvalsh(pt)[0] < 0
    z = sqrt(rho[1, 1]/rho[2, 2])
    filt = np.diag([1, 1, z, z])
    out = filt @ rho @ filt
    phi = np.array([1, 0, 0, 1])/sqrt(2)
    p, fidelity = out.trace(), phi @ out @ phi / out.trace()
    np.testing.assert_allclose([p, fidelity], [0.7582938389, 0.5027757447],
                               atol=1e-10, rtol=0)
    assert phi @ noisy_pair(0.49, 0) @ phi < 0.5 < fidelity
    print("Limiting probe success and fidelity", p, fidelity)


if __name__ == "__main__":
    reshuffling()
    probes()
    print("All routing checks passed.")
