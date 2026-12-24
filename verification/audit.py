"""Check the polarized Bell protocol and the phase in the transpose bound."""

from fractions import Fraction as Q
from math import log2, sqrt

import numpy as np

from finite_check import diagnostics, limit, pumping


def minor(s):
    """Scaled middle determinant using only rational arithmetic."""
    m = 15*s / (4*(3*s + 2))
    v = 30*s / (31*s + 9)
    b = 1 - (m + v)/2
    d = 1 - (Q(3, 5)*m + Q(16, 15)*v)/2
    return b*d - Q(15, 4)*(m/5 + 4*v/15)**2


def check_recovery():
    for s, expected in ((Q(2, 5), Q(171, 3424)), (Q(4, 9), 0),
                        (Q(1, 2), -Q(153, 2744))):
        assert minor(s) == expected
        assert abs(diagnostics(limit(float(s)))[2] - expected) < 1e-14
        print(f"s = {s}, scaled minor {expected}")

    raw = limit(0.445)
    a, b, d, w, h, e = raw
    t = sqrt(b/d)
    filtered = [a, b, d*t*t, w*t*t, h*t, e*t]
    f0, f1 = diagnostics(raw)[1], diagnostics(filtered)[1]
    assert f0 < 0.5 < f1 and 0 < t <= 1
    print("s = 0.445, raw and balanced fidelities", f0, f1)

    probabilities, fraction, rate = pumping(limit(0.5), 8, False)
    assert abs(fraction - 3.61459435775e-5) < 1e-15
    assert abs(rate - 8.68204213853e-6) < 1e-15
    print("After 8 rounds", probabilities, "surviving", fraction, "rate", rate)


I = np.eye(2, dtype=complex)
Y = np.array([[0, -1j], [1j, 0]])
Z = np.diag([1., -1.])
POLE = np.array([1, 1]) / sqrt(2)


def reversed_dual(g):
    """Return the normalized rotation k_-(g) and the scalar contraction."""
    u = (7*g.conj().T + Z @ g.conj().T @ Z)/8
    v = 0.8*u + 0.1*np.trace(u)*I
    scale = sqrt(np.linalg.det(v).real)
    return v/scale, scale


def rotation(u, n):
    """Exponentiate the y,z displacement after scaling by D^(-1/2)."""
    a, b = u / np.array([0.8, 0.6]) / sqrt(n)
    r = np.hypot(a, b)
    return np.cos(r)*I + 1j*np.sinc(r/np.pi)*(a*Y + b*Z)


def kernel(u, v, n, s):
    """Evaluate the spin coherent matrix element by a tensor power."""
    g, h = rotation(u, n), rotation(v, n)
    x, _ = reversed_dual(g)
    y, _ = reversed_dual(h)
    z, scale = reversed_dual(g.conj().T @ h)
    entry = POLE @ (x @ z @ y.conj().T) @ POLE
    return scale**n * entry**round(s*n)


def check_transpose(s):
    u, v = np.array([0.7, 0.3]), np.array([-0.1, 0.8])
    area = u[0]*v[1] - u[1]*v[0]
    gauss = np.exp(-np.sum((u-v)**2)/2)
    predicted = gauss*np.exp(-1j*2.25*s*area)
    # Subtracting the cofactor in place of adding it would give 1/4.
    alternative = gauss*np.exp(-1j*0.25*s*area)
    errors = [float(abs(kernel(u, v, n, s) - predicted))
              for n in (100, 1000, 10000)]
    other_error = abs(kernel(u, v, 10000, s) - alternative)
    print("s", s, "errors", errors, "subtracted cofactor error", other_error)
    assert errors[-1] < 1e-4 and errors[-1] < errors[0]/80
    assert other_error > 0.2

    pts = np.array([[0., 0.], [0.15, 0.], [0., 0.15]])
    K = np.array([[kernel(u, v, 50000, s) for v in pts] for u in pts])
    np.testing.assert_allclose(K, K.conj().T, atol=1e-12, rtol=0)
    smallest = np.linalg.eigvalsh(K)[0]
    print("Three-point kernel, least eigenvalue", smallest)
    assert smallest > 0 if s < 4/9 else smallest < 0


if __name__ == "__main__":
    check_recovery()
    for spin_fraction in (0.4, 0.5):
        check_transpose(spin_fraction)
    print("Clean fraction", 1 + sum(z*log2(z) for z in [13/18, 5/18]))
    print("All checks passed.")
