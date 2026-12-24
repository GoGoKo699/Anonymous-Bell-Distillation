"""Numerics for the angular density, parity kernels and local filter."""

import numpy as np
from scipy.integrate import quad
from scipy.special import i0e, i1e, ive, k0e, roots_legendre


def angular_density(a, q):
    """Density of A for correlated complex Gaussian radii, evaluated at a>0."""
    return ((1 - q*q) * a / (q*q)
            * k0e(a / q) * i0e(a) * np.exp(-a * (1 / q - 1)))


def angular_gain(a):
    """Relative entropy of the conditional angle from the uniform angle."""
    return (a * (i1e(a) / i0e(a) - 1) - np.log(i0e(a))) / np.log(2)


def average(q, function, low=0.0):
    """Integrate a radial observable against the density of A."""
    if not 0 < q < 1:
        raise ValueError("Angular quadrature needs 0 < q < 1")
    value, error = quad(lambda a: angular_density(a, q) * function(a),
                        low, np.inf, epsabs=1e-11, epsrel=1e-11)
    if not np.isfinite(value) or error > 1e-9 * max(1, abs(value)):
        raise ArithmeticError("Insufficient angular quadrature precision")
    return value


def critical_log_negativity(q, lam):
    """Integrate only the excess over one to preserve small positive values."""
    b = lam / 2
    excess = average(q, lambda a: i0e(b) / i0e(a) - 1, low=b)
    return np.log1p(excess) / np.log(2)


def parity_weights(t):
    """Even and odd mass for a symmetric Skellam variable of variance t."""
    return np.array([1 + np.exp(-2 * t), -np.expm1(-2 * t)]) / 2


def predicted_norms(a, b):
    """Integer-ladder and half-odd-ladder trace norms, jointly normalized."""
    return parity_weights(max(a, b)) * max(1, i0e(b) / i0e(a))


def critical_norms(q, lam):
    """Independent quadrature of the two limiting parity contributions."""
    b = lam / 2
    return np.array([
        average(q, lambda a: predicted_norms(a, b)[index])
        for index in range(2)
    ])


def kernel(a, b, parity, cutoff):
    """Symmetric section on |u|<=cutoff, with even or odd doubled index."""
    labels = np.arange(-2 * cutoff + parity, 2 * cutoff + 1, 2)
    differences = np.abs(np.subtract.outer(labels, labels)) // 2
    sums = np.abs(np.add.outer(labels, labels)) // 2
    return ive(differences, a) * ive(sums, b) / i0e(a)


def limiting_filter(q, lam, window, order=64):
    """Integrate over both squared radii by a product Gauss-Legendre rule."""
    lo, hi = window
    nodes, weights = roots_legendre(order)
    radii = lo + (nodes + 1) * (hi - lo) / 2
    weights *= (hi - lo) / 2
    x, y = radii[:, None], radii[None, :]
    a = 2 * q * np.sqrt(x * y) / (1 - q*q)
    density = np.exp(a - (x + y) / (1 - q*q)) * i0e(a) / (1 - q*q)
    measure = density * np.outer(weights, weights)
    mass = measure.sum()
    cosine = (measure * i1e(a) / i0e(a)).sum() / mass
    b = lam / 2
    success = mass * (i0e(b) + i1e(b)) / 2
    fidelity = (1 + cosine) * i0e(b) / (2 * (i0e(b) + i1e(b)))
    return success, fidelity
