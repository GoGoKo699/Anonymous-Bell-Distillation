"""Finite check of the two-level equatorial code. Pure Python, no external data.

Axis order in Pauli coordinates is (y,z,x), with new z the quantization axis.
Write U = [[z,w],[-w*,z*]] and Haar z=sqrt(v) exp(iu), w=sqrt(1-v) exp(it),
where v in [0,1] and the phases are independent and uniform. 10 Lambda*(U)
has the same form with z,w replaced by Z=8z+2z*, W=7w+w*.
In Schur block M=2J, the collective characteristic function uses
(|Z|^2+|W|^2)^q Sym^M([[Z,W],[-W*,Z*]]) / 10^n, q=(n-M)/2.
The first two rows and columns of Sym^M have entries
Z^M, sqrt(M) Z^(M-1)W, -sqrt(M) Z^(M-1)W*, Z^(M-2)(|Z|^2-(M-1)|W|^2).
Pair with conjugate entries of Sym^T(U), T=2L, and multiply by T+1.
All polynomial coefficients and unnormalized moments below are integers.
Convert to floats only at the end of each L, including factors sqrt(M T).
Discard L=0. Sum over other output spins to forget the spin flag.
"""

from math import comb, factorial, fsum, log2, sqrt


def multiply(p, q):
    out = [0] * (len(p) + len(q) - 1)
    for i, x in enumerate(p):
        for j, y in enumerate(q):
            out[i + j] += x * y
    return out


def z_power(m):
    return [comb(m, i) * 8**i * 2**(m-i) for i in range(m+1)]


def harmonic(p, exponent):
    # Bin i carries phase exponent 2i - degree.
    i, odd = divmod(exponent + len(p) - 1, 2)
    return p[i] if not odd and 0 <= i < len(p) else 0


def blocks(n, M):
    """Yield L and (00,01,10,11,00–11,01–10) entries for M=2j and T=2L.

    The first four are populations and the last two are real coherences.
    The trace includes both the probability of L and the projection.
    """
    assert n >= M >= 2 and n % 2 == M % 2 == 0
    q = (n - M) // 2
    fact = [factorial(i) for i in range(n + 2)]
    # Arrays encode Fourier coefficients at unit radius.
    z0, z1, z2 = z_power(M), z_power(M-1), z_power(M-2)
    za = multiply(z1, [8, 2])
    wmom = []
    w = [1]
    for _ in range(q+1):
        w1 = multiply(w, [7, 1])
        w2 = multiply(w, [7, 50, 7])
        wmom.append((harmonic(w, 0), harmonic(w1, -1),
                     harmonic(w1, 1), harmonic(w2, 0)))
        w = w2
    sums = [[0] * 6 for _ in range(n//2)]
    for i in range(q+1):
        choose = comb(q, i)
        Y = q - i
        w0, wm, wp, w2 = wmom[Y]
        for L, row in enumerate(sums, 1):
            T = 2 * L
            X = M//2 + L + i
            # Integral(v^X (1-v)^Y) = X! Y! / (X+Y+1)!.
            g0 = choose * fact[X] * fact[Y]
            g1 = choose * fact[X-1] * fact[Y+1]
            g2 = choose * fact[X-2] * fact[Y+2]
            u, v = g0 - (T-1)*g1, g1 - (T-1)*g2
            row[0] += harmonic(z0, T) * w0 * g0
            row[1] += harmonic(z0, T-2) * w0 * u
            row[2] += (harmonic(za, T) * w0 * g0
                       - (M-1)*harmonic(z2, T)*w2*g1)
            row[3] += (harmonic(za, T-2) * w0 * u
                       - (M-1)*harmonic(z2, T-2)*w2*v)
            row[4] += harmonic(z1, T-1) * wm * g1
            row[5] -= harmonic(z1, T-1) * wp * g1
        z0, z1, z2, za = (multiply(z, [16, 68, 16]) for z in (z0,z1,z2,za))
    for L, row in enumerate(sums, 1):
        T = 2 * L
        a, b, d, D, h, e = row
        assert min(a,b,d,D) >= 0 and a*D >= M*T*h*h and b*d >= M*T*e*e
        denominator = 2 * 10**n * fact[n//2 + L + 1]
        yield L, [(T+1)*v / denominator * (1 if i<4 else sqrt(M*T))
                  for i, v in enumerate(row)]


def limit(s):
    """Unnormalized six entries in the pooled limit at spin fraction s."""
    k, ell = sqrt(15)/5, 4/sqrt(15)
    m, v = 15*s/(4*(3*s+2)), 30*s/(31*s+9)
    b, d = 1 - (m+v)/2, 1 - (k*k*m+ell*ell*v)/2
    h, e = (k*m+ell*v)/2, (k*m-ell*v)/2
    return [x*sqrt(m*v)/2 for x in (1, b, d, b*d+h*h+e*e, h, e)]


def diagnostics(r):
    """Return success, fidelity, scaled and unscaled transpose minors."""
    a, b, d, w, h, _ = r
    p = a+b+d+w
    det = b*d-h*h
    return p, (a+w+2*h)/(2*p), det/(a*a), det


def pumping(r, rounds, isotropic):
    """Pair the largest and smallest Bell weights, optionally retwirling."""
    a, b, d, w, h, e = r
    p = a+b+d+w
    q = [(a+w+2*h)/(2*p), (a+w-2*h)/(2*p),
         (b+d+2*e)/(2*p), (b+d-2*e)/(2*p)]
    if isotropic:
        q[1:] = [(1-q[0])/3]*3
    for _ in range(rounds):
        b, c, d, a = sorted(q)
        P = (a+b)**2 + (c+d)**2
        p *= P/2
        q = [(a*a+b*b)/P, 2*a*b/P, (c*c+d*d)/P, 2*c*d/P]
        if isotropic:
            q[1:] = [(1-q[0])/3]*3
    return q, p, p*max(0, 1 + sum(x*log2(x) for x in q if x > 0))


def main():
    print("s    n       p                F                 det/a²"
          "          det           Witness weight")
    for s in (0.4, 0.5):
        target = limit(s)
        for n in (20, 40, 80, 160, 320, 640):
            rows = [r for _, r in blocks(n, round(s*n))]
            total = [fsum(t) for t in zip(*rows)]
            weight = fsum(sum(r[:4]) for r in rows if r[1]*r[2] < r[4]**2)
            assert 0 <= weight <= sum(total[:4]) <= 1
            print(f"{s} {n:4d}", *(f"{x:16.11g}" for x in diagnostics(total)),
                  f"{weight:12.5g}")
        print(s, " inf", *(f"{x:16.11g}" for x in diagnostics(target)))
        # Regression check on the six coefficients at the largest size only.
        assert max(abs(x-y) for x, y in zip(total, target)) < 0.002
    print("isotropic", pumping(limit(0.5), 16, True))
    print("sorted", pumping(limit(0.5), 8, False))


if __name__ == "__main__":
    main()
