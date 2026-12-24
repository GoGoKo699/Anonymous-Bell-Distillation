"""Run all numerical checks. The command returns nonzero on any failure."""

import os

if __name__ == "__main__":
    # Small dense eigensystems dominate the workload.
    for name in ("OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS", "OMP_NUM_THREADS"):
        os.environ[name] = "1"

import numpy as np
from numpy.testing import assert_allclose
from scipy.special import i0e, roots_laguerre

import finite
import limits


def close(actual, expected, tol=1e-10):
    assert_allclose(actual, expected, atol=tol, rtol=0, equal_nan=False)


def require(condition, message):
    if not condition:
        raise AssertionError(message)


def check_direct():
    print("Full permutation average against Schur compression")
    print(" n     D(q=.5,p=0)    logNeg(q=.7,p=.17)    filter P    filter F")
    for n in range(1, 6):
        raw, _ = finite.direct(n, 0.5, 0)
        phase = finite.phase_only(n, 0.5)
        close(raw.entropy_gain, phase.entropy_gain)
        close(raw.trace, phase.trace)
        close(raw.norm, phase.norm)

        # Include distinct spin sectors and a restricted set of weights.
        window = (0, 5) if n <= 2 else (0.25, 2.25)
        raw, svd = finite.direct(n, 0.7, 0.17, window)
        mixed, schur = finite.critical(n, 0.7, 0.17, window)
        close(raw.trace, mixed.trace)
        close(raw.norm, mixed.norm)
        close(raw.trace.sum(), 1)
        close(svd, schur)
        print(f"{n:2}    {phase.entropy_gain:.10f}        {mixed.log_negativity:.10f}"
              f"       {schur[0]:.7f}   {schur[1]:.7f}")
    for p in (0.1, 1.0):
        separable, _ = finite.critical(4, 0.0 if p < 1 else 0.8, p)
        close(separable.log_negativity, 0)
    close(finite.phase_only(5, 0).entropy_gain, 0)


def radial_gain(q):
    """Use the mutual information of the two radii, with Laguerre quadrature."""
    # x=(1-q^2)u and y=(1-q^2)v leave the weight exp(-u-v).
    nodes, weights = roots_laguerre(96)
    u, v = nodes[:, None], nodes[None, :]
    a = 2 * q * np.sqrt(u * v)
    log_i0 = a + np.log(i0e(a))
    measure = (1 - q*q) * np.outer(weights, weights) * np.exp(log_i0)
    close(measure.sum(), 1)
    log_likelihood = -np.log1p(-q*q) - q*q * (u + v) + log_i0
    information = np.sum(measure * log_likelihood)
    return (-np.log1p(-q*q) - information) / np.log(2)


def check_angular():
    print("\nAngular quadrature and radial information")
    print("   q      density mass        C(q)          radial result")
    for q in (0.25, 0.5, 0.75, 0.9):
        mass = limits.average(q, lambda a: 1)
        close(mass, 1)
        gain = limits.average(q, limits.angular_gain)
        radial = radial_gain(q)
        close(gain, radial)
        print(f"{q:5.2f}    {mass:.10f}    {gain:.10f}    {radial:.10f}")


def check_entropy():
    q = 0.5
    limit = limits.average(q, limits.angular_gain)
    print("\nPhase noise alone at q=.5")
    print(" n          D(n)          C(q)-D(n)")
    gaps = []
    for n in (1, 2, 4, 8, 16, 32, 64):
        state = finite.phase_only(n, q)
        close(state.trace.sum(), 1)
        gap = limit - state.entropy_gain
        gaps.append(abs(gap))
        print(f"{n:2}     {state.entropy_gain:.10f}    {gap:.10f}")
    close(gaps[-1], 0.0, tol=0.006)
    require(np.all(np.diff(gaps) < 0), "Check the sampled entropy trend")


def check_kernels():
    print("\nJointly normalized Bessel sections, |u| <= 32")
    print("   A      B       even norm       odd norm       min eigenvalue")
    cases = [(0, 0), (0, 1), (1, 0), (0.5, 1), (1, 1), (2, 0.5), (8, 2)]
    for a, b in cases:
        traces, norms, minima = [], [], []
        for parity in (0, 1):
            matrix = limits.kernel(a, b, parity, cutoff=32)
            values = np.linalg.eigvalsh(matrix)
            traces.append(values.sum())
            norms.append(np.abs(values).sum())
            minima.append(values[0])
            candidate = matrix[:, ::-1] if a > b else matrix
            close(candidate, candidate.T)
            require(np.linalg.eigvalsh(candidate)[0] >= -1e-12,
                    "Kernel positivity check failed")
        close(traces, limits.parity_weights(b), tol=1e-12)
        close(norms, limits.predicted_norms(a, b), tol=1e-12)
        if a > b:
            require(min(minima) < -1e-5, "Expected a negative eigenvalue")
        print(f"{a:5.1f}  {b:5.1f}    {norms[0]:.10f}    {norms[1]:.10f}"
              f"    {min(minima): .9f}")


def check_critical():
    q, window = 0.5, (1, 4)
    selected = {}
    print("\nReplacement p=lambda/n at q=.5")
    print(" lambda    n     even norm      odd norm       logNeg")
    for lam in (1, 2, 4):
        target = limits.critical_norms(q, lam)
        bound = limits.critical_log_negativity(q, lam)
        close(np.log2(target.sum()), bound)
        errors = []
        sizes = (8, 16, 24, 31, 32) if lam == 2 else (8, 16, 32)
        for n in sizes:
            p = lam / n
            sample, filtered = finite.critical(n, q, p, window if lam == 2 else None)
            if filtered is not None:
                selected[n] = filtered
            close(sample.trace, (1 + np.array([1, -1]) * (1 - p)**n) / 2)
            errors.append(np.abs(target - sample.norm))
            print(f" {lam:4}    {n:3}    {sample.norm[0]:.9f}    {sample.norm[1]:.9f}"
                  f"    {sample.log_negativity:.9f}")
        print(f" {lam:4}    inf    {target[0]:.9f}    {target[1]:.9f}    {bound:.9f}")
        require(np.all(errors[-1] < errors[0]), "Check both parity trends")
        close(errors[-1], np.zeros(2), tol=0.025)

    curve = [limits.critical_log_negativity(q, x) for x in (0, 1, 2, 4, 10)]
    require(np.all(np.diff(curve) < 0), "Check the limiting noise trend")
    check_filter(selected, q, 2, window)


def check_filter(selected, q, lam, window):
    print("\nMatched adjacent filter at q=.5, lambda=2, 1 <= x,y <= 4")
    print("  n     acceptance      fidelity")
    for n, (success, fidelity) in selected.items():
        require(0 < success <= 1 and 0.5 < fidelity <= 1, "Invalid pooled filter")
        print(f"{n:3}    {success:.9f}    {fidelity:.9f}")
    target = limits.limiting_filter(q, lam, window)
    close(target, limits.limiting_filter(q, lam, window, order=32))
    print(f"inf    {target[0]:.9f}    {target[1]:.9f}")
    close(selected[32][0], target[0], tol=0.02)
    close(selected[32][1], target[1], tol=0.01)


if __name__ == "__main__":
    check_direct()
    check_angular()
    check_entropy()
    check_kernels()
    check_critical()
    print("\nAll checks passed.")
