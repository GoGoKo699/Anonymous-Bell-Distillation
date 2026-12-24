"""Finite shuffled Bell sources, by explicit tensors and by spin compression."""

from dataclasses import dataclass
from itertools import permutations
from math import comb, factorial, sqrt

import numpy as np
from scipy.special import xlogy


@dataclass(frozen=True)
class Spectra:
    """Trace and partial-transpose norm split by even and odd total weight."""

    trace: np.ndarray
    norm: np.ndarray
    entropy_gain: float | None = None

    @property
    def log_negativity(self):
        return np.log2(self.norm.sum())


def _entropy(eigenvalues):
    if eigenvalues.min() < -1e-11:
        raise ArithmeticError("Nonpositive finite state")
    positive = eigenvalues.clip(min=0.0)
    return -xlogy(positive, positive).sum() / np.log(2.0)


def direct(n, q, p, window=None):
    """Build the whole density matrix and average every Bob permutation."""
    if not 1 <= n <= 5:
        raise ValueError("The tensor calculation is restricted to 1 to 5 pairs")
    pair = (1 - p) * np.array([
        [1, 0, 0, q],
        [0, 0, 0, 0],
        [0, 0, 0, 0],
        [q, 0, 0, 1],
    ]) / 2 + p * np.eye(4) / 4
    product = pair
    for _ in range(n - 1):
        product = np.kron(product, pair)

    tensor = product.reshape([2] * (4 * n))
    state = np.zeros_like(product)
    for perm in permutations(range(n)):
        order = list(range(0, 2 * n, 2)) + [2 * i + 1 for i in perm]
        axes = order + [i + 2 * n for i in order]
        state += tensor.transpose(axes).reshape(product.shape)
    state /= factorial(n)

    side = 2**n
    pt = state.reshape([side] * 4).transpose(0, 3, 2, 1).reshape(state.shape)
    weights = np.array([i.bit_count() for i in range(side)])
    parity = np.add.outer(weights, weights).ravel() % 2
    splits = [np.flatnonzero(parity == b) for b in (0, 1)]
    trace = np.array([pt.diagonal()[idx].sum() for idx in splits])
    norm = np.array([
        np.abs(np.linalg.eigvalsh(pt[np.ix_(idx, idx)])).sum()
        for idx in splits
    ])
    gain = None
    if p == 0:
        alice = weights.repeat(side)
        pinched = state * (alice[:, None] == alice[None, :])
        gain = _entropy(np.linalg.eigvalsh(pinched))
        gain -= _entropy(np.linalg.eigvalsh(state))
    filtered = None
    if window is not None:
        filtered = _direct_filter(state, weights, n, window)
    return Spectra(trace, norm, gain), filtered


def _direct_filter(state, weights, n, window):
    """Recover paired spin levels from the full computational raising map."""
    lo, hi = window
    dim = 2**n
    raising = np.zeros((dim, dim))
    for label in range(dim):
        for bit in range(n):
            raised = label | (1 << bit)
            if raised != label:
                raising[raised, label] = 1
    rho = state.reshape([dim] * 4)

    def paired_mean(operator):
        return np.einsum("ik,jl,ijkl->", operator, operator, rho, optimize=True)

    probability = 0.0
    overlap = 0.0
    for w in range(n):
        m = w - n / 2
        lower = weights == w
        upper = weights == w + 1
        left, values, right = np.linalg.svd(raising[np.ix_(upper, lower)],
                                           full_matrices=False)
        # A nonzero singular value has square j(j+1)-m(m+1).
        spins = np.rint(np.sqrt((2*m + 1)**2 + 4*values**2) - 1) / 2
        x = 2 * (spins**2 - m**2) / n
        keep = (values > 1e-10) & (x >= lo) & (x <= hi)
        if not keep.any():
            continue
        low = np.zeros((dim, keep.sum()))
        high = np.zeros_like(low)
        low[lower] = right[keep].T
        high[upper] = left[:, keep]
        p0, p1 = low @ low.T, high @ high.T
        probability += paired_mean(p0 + p1) / 4
        overlap += (paired_mean(p0) + paired_mean(p1)
                    + 2 * paired_mean(low @ high.T)) / 8
    if probability <= 0:
        raise ArithmeticError("The direct filter selected no weight intervals")
    return probability, overlap / probability


def _transition(n, p):
    """Symmetrize the count transition under independent bit changes."""
    flip = p / 2
    probabilities = [
        np.array([comb(k, i) * flip**i * (1 - flip)**(k - i)
                  for i in range(k + 1)])
        for k in range(n + 1)
    ]
    # Initial ones stay one unless flipped. Initial zeros contribute flips.
    w = np.array([np.convolve(probabilities[r][::-1], probabilities[n - r])
                  for r in range(n + 1)])
    return np.sqrt(w * w.T)


def _ladders(n, d, b, multiplicity):
    """Schur coefficients times the multiplicity for a=b+d upward steps."""
    a = b + d
    common = n - a - b
    coeff = np.zeros((len(multiplicity), common + 1))
    for r in range(common + 1):
        w = r + b
        scale = sqrt(comb(n, w) * comb(w, b) * comb(n - w, a))
        for ell in range(min(w, n - w - d) + 1):
            # Spin j=n/2-ell. Use exact integers for the alternating sum.
            count = sum(
                (-1)**u * comb(ell, u)
                * comb(w - ell, b - u) * comb(n - w - ell, a - u)
                for u in range(min(ell, b) + 1)
            )
            size_ratio = comb(n - 2 * ell, w - ell) / comb(n - 2 * ell, w + d - ell)
            coeff[ell, r] = multiplicity[ell] * count * sqrt(size_ratio) / scale
    return coeff


def _bands(n, q, p):
    """Yield the d-th simultaneous upward shift on Alice and Bob.

    Indices are the two spin deficits followed by the two input weights.
    At p=0 the weights coincide, so only one weight index is needed.
    """
    if n < 1 or not 0 <= q <= 1 or not 0 <= p <= 1:
        raise ValueError("Require n >= 1 and both channel parameters in [0,1]")
    spins = n // 2 + 1
    multiplicity = [1] + [comb(n, i) - comb(n, i - 1) for i in range(1, spins)]
    transitions = {}
    for d in range(n + 1):
        width = n + 1 - d
        band = np.zeros((spins, spins) + (width,) * (1 if p == 0 else 2))
        for b in range((n - d) // 2 + 1):
            h = d + 2 * b
            common = n - h
            factor = (q * (1 - p))**h / 2**n
            if factor == 0:
                continue
            coeff = _ladders(n, d, b, multiplicity)
            active = slice(b, b + common + 1)
            if p == 0:
                band[:, :, active] += factor * coeff[:, None, :] * coeff[None, :, :]
            else:
                if common not in transitions:
                    transitions[common] = _transition(common, p)
                matrix = factor * transitions[common]
                band[:, :, active, active] += np.einsum(
                    "ir,js,rs->ijrs", coeff, coeff, matrix
                )
        yield band


def phase_only(n, q):
    """Compute both entropy gain and log negativity for p=0."""
    spins = n // 2 + 1
    matrices = np.zeros((spins, spins, n + 1, n + 1))
    norm = np.zeros(2)
    for d, band in enumerate(_bands(n, q, 0)):
        w = np.arange(n + 1 - d)
        matrices[:, :, w, w + d] = band
        # For matched weights each off-diagonal pair contributes +/-|entry|.
        norm[d % 2] += (2 if d else 1) * np.abs(band).sum()
    populations = matrices.diagonal(axis1=-2, axis2=-1)
    gain = _entropy(populations) - _entropy(np.linalg.eigvalsh(matrices, UPLO="U"))
    return Spectra(np.array([populations.sum(), 0.0]), norm, gain)


def _adjacent_filter(n, populations, coherences, window):
    """Pool matched two-level outcomes, including both local Kraus factors."""
    lo, hi = window
    spin = n / 2 - np.arange(n // 2 + 1)
    selected = np.zeros(5)
    for w in range(n):
        m = w - n / 2
        radius = 2 * (spin**2 - m**2) / n
        valid = spin >= max(abs(m), abs(m + 1))
        accepted = valid & (radius >= lo) & (radius <= hi)
        mask = np.logical_and.outer(accepted, accepted)
        entries = [
            populations[:, :, w, w],
            populations[:, :, w, w + 1],
            populations[:, :, w + 1, w],
            populations[:, :, w + 1, w + 1],
            coherences[:, :, w, w],
        ]
        selected += np.array([entry[mask].sum() for entry in entries]) / 4
    success = selected[:4].sum()
    if success <= 0:
        raise ArithmeticError("No adjacent intervals passed the selected window")
    overlap = (selected[0] + selected[3] + 2 * selected[4]) / 2
    return success, overlap / success


def critical(n, q, p, window=None):
    """Compute partial-transpose spectra for positive replacement noise."""
    if p <= 0:
        raise ValueError("Use phase_only for p=0")
    bands = list(_bands(n, q, p))
    trace = np.zeros(2)
    norm = np.zeros(2)
    for total in range(2 * n + 1):
        low = max(0, total - n)
        size = min(n, total) - low + 1
        matrices = np.zeros(bands[0].shape[:2] + (size, size))
        # The transpose maps (w,v) -> (w+d,v+d) into a fixed total T=w+v+d.
        for d in range(size):
            rows = np.arange(size - d)
            w = rows + low
            v = total - w - d
            matrices[:, :, rows, rows + d] = bands[d][:, :, w, v]
        trace[total % 2] += np.trace(matrices, axis1=-2, axis2=-1).sum()
        norm[total % 2] += np.abs(np.linalg.eigvalsh(matrices, UPLO="U")).sum()
    filtered = None
    if window is not None:
        filtered = _adjacent_filter(n, bands[0], bands[1], window)
    return Spectra(trace, norm), filtered
