# Numerical checks for shuffled Bell pairs

These tests compare direct density matrices, compressed spin blocks and the
limiting integrals in the [analysis](../science/README.md). At $`p=0`$, the
entropy gain gives the distillable ebits per batch. For $`p>0`$, logarithmic
negativity gives an upper bound. The filter reports its acceptance probability
and the Bell fidelity conditional on acceptance.

## Reproduce the checks

Use Python 3.10 or newer. From the repository root in a fresh environment, run

```sh
python -m pip install -r verification/requirements.txt
python -B verification/check.py
```

A successful run ends with `All checks passed.` Each failed check returns
a nonzero exit status. The calculations are deterministic. The reference run
took about five seconds with Python 3.12.16, NumPy 2.3.5 and SciPy 1.17.0.
[The driver](check.py) requests a single BLAS thread.

## Direct tensors against spin blocks

For $`1\le n\le5`$, [finite.py](finite.py) forms the tensor power of the
two-qubit state and averages every permutation of Bob's qubits. It transposes
Bob's indices and diagonalizes the two total-weight parity sectors. With
phase noise alone it also computes the entropy increase from pinching
Alice's weight.

The second calculation builds the [spin coefficients](../science/basis.md)
with integer alternating sums in `_ladders`. It keeps spin multiplicities
inside the subnormalized blocks. For replacement probability $`p`$ it
convolves two binomial counts with bit-change probability $`p/2`$. There
is no cutoff on the degree or the displacement in these finite calculations.

The two approaches agree to absolute tolerance $`10^{-10}`$ on both parity
traces, both parity norms and the phase-only entropy gain. Two reference
values at $`n=4`$ are

| Observable | $`q`$ | $`p`$ | Value |
| --- | ---: | ---: | ---: |
| Entropy gain | 0.5 | 0 | 0.3043623299 |
| Logarithmic negativity | 0.7 | 0.17 | 0.7154006128 |

The filter check uses a second construction of adjacent levels. On each
weight subspace the direct calculation takes the singular value decomposition
of the computational raising operator. Paired singular vectors identify the
two ends of each step. A squared singular value $`j(j+1)-m(m+1)`$ identifies
its spin. This gives direct checks of both pooled filter outputs at
$`q=0.7,\ p=0.17`$ to the same tolerance.

## Phase noise alone

[limits.py](limits.py) integrates the density of $`A`$ and its conditional
angular entropy using exponentially scaled Bessel functions. An independent
96-point Gauss–Laguerre rule on each squared radius computes the same constant
from the radial mutual information. The two values agree within $`10^{-10}`$,
and both measures integrate to one within that tolerance.

| $`q`$ | $`C(q)`$ in ebits per batch |
| ---: | ---: |
| 0.25 | 0.0904520597 |
| 0.50 | 0.3744539304 |
| 0.75 | 0.9588552082 |
| 0.90 | 1.7236345994 |

At $`q=1/2`$ the finite values approach the angular integral from below
on the sampled sizes.

| $`n`$ | $`D_n(1/2,0)`$ | Gap to $`C(1/2)`$ |
| ---: | ---: | ---: |
| 8 | 0.336926853 | 0.037527078 |
| 16 | 0.354940129 | 0.019513801 |
| 32 | 0.364472177 | 0.009981753 |
| 64 | 0.369399915 | 0.005054015 |

## Two parity sectors in the critical window

Set $`B=\lambda/2`$ and $`g_d(t)=e^{-t}I_d(t)`$. The normalized kernel is

```math
K_{uv}=\frac{g_{u-v}(A)g_{u+v}(B)}{g_0(A)}.
```

Even total weight gives integer indices. Odd total weight gives indices
in $`\mathbb Z+1/2`$. The test uses symmetric sections $`|u|,|v|\le32`$
and checks each parity separately. For $`P_\pm(t)=(1\pm e^{-2t})/2`$ and
$`M=\max(A,B)`$, the respective predictions are

```math
\begin{aligned}
\mathrm{Tr} K_\pm &= P_\pm(B),\\
\|K_\pm\|_1 &= P_\pm(M)
\max\{1,g_0(B)/g_0(A)\}.
\end{aligned}
```

The plus sign denotes even weight. At $`A=2,\ B=1/2`$ the norms are
1.064557186 and 1.026262488. The sections agree with both formulas to
$`10^{-12}`$ on all seven tested parameter pairs. The script also checks
positivity after reflecting columns when $`A>B`$ and without reflection
when $`A\le B`$.

For $`p=\lambda/n`$, the finite calculation verifies the exact parity
traces $`[1\pm(1-p)^n]/2`$. It compares the norms with two separate
quadratures, then checks their sum against the integrated excess over one.
The table gives the base-two logarithm of the combined norm at $`q=1/2`$.

| $`\lambda`$ | $`n=8`$ | $`n=16`$ | $`n=32`$ | Limit |
| ---: | ---: | ---: | ---: | ---: |
| 1 | 0.386727 | 0.471692 | 0.516999 | 0.560406 |
| 2 | 0.079090 | 0.155957 | 0.202769 | 0.252169 |
| 4 | 0.000000 | 0.006926 | 0.022357 | 0.052360 |

## Matched adjacent levels

With $`q=1/2,\ \lambda=2`$, each party accepts adjacent levels starting
at $`m`$ when the corresponding squared radius lies in $`[1,4]`$. Alice
uses $`x=2(j^2-m^2)/n`$ and Bob uses $`y=2(k^2-m^2)/n`$. They keep matching
intervals. Each local Kraus factor is $`1/\sqrt2`$, so the joint success
probability includes the factor $`1/4`$. Fidelity is evaluated after pooling
all accepted two-qubit states. The limiting row comes from integrating over
both radii with Gauss–Legendre quadrature at orders 32 and 64.

| $`n`$ | Acceptance | Bell fidelity |
| ---: | ---: | ---: |
| 8 | 0.034913 | 0.556086 |
| 16 | 0.040756 | 0.581420 |
| 24 | 0.038168 | 0.596392 |
| 31 | 0.033345 | 0.604320 |
| 32 | 0.036879 | 0.600998 |
| Limit | 0.049906 | 0.602823 |

## Scope

The finite-size comparisons check trends at selected sizes. For example,
at $`n=32`$ the allowed absolute deviation from the limit is 0.025 for
each parity norm, 0.02 for acceptance and 0.01 for fidelity. These are
regression thresholds. They give no general bound on the convergence rate.
The acceptance probabilities can fluctuate as spin levels enter the window.

Full tensors grow exponentially and the positive-noise spin calculation
stores $`O(n^5)`$ entries. The default sizes keep both computations small.
The numerical checks use floating-point arithmetic. The [proofs](../science/README.md)
supply the limiting claims. The tests do not estimate an optimal two-way
yield at positive replacement noise.

## Polarized inputs

The [encoded experiment](../science/polarized.md) uses phase flips with probability $`1/8`$ and unflagged replacement with probability $`1/5`$. These checks are separate from the unencoded driver above. With the same environment, run

```sh
python -B verification/direct_check.py
python -B verification/finite_check.py
python -B verification/audit.py
```

### Direct matrices and integer moments

[direct_check.py](direct_check.py) prepares a Bell state on the two top levels of spin $`j`$ using $`2j`$ symmetric qubits and pairs the other sites into singlets. In the basis with axes $`(y,z,x)`$, the physical phase flip acts as the local $`Y`$. The script applies the one-site noise to the full density matrix. It finds each output spin $`\ell`$ by taking the kernel of the raising operator in magnetic sector $`\ell`$, then lowers those vectors once. Summing over multiplicity makes the resulting observable invariant under the shuffle.

For even $`n`$ from 2 to 8 this checks all 30 positive input and output spin pairs. Each unnormalized four-by-four matrix must agree with [finite_check.py](finite_check.py) to absolute tolerance $`10^{-13}`$. Spin zero always fails. The two calculations use independent constructions of the noisy output.

The latter script needs only the Python standard library. For Haar rotations write the first row as $`(z,w)`$ with independent uniform phases and $`|z|^2=v`$ uniform on $`[0,1]`$. Multiplying the one-wire dual by ten replaces this row by

```math
Z=8z+2\bar z,\qquad W=7w+\bar w .
```

For input degree $`M=2j`$ and $`q=(n-M)/2`$, multiply the degree-$`M`$ symmetric power by $`(|Z|^2+|W|^2)^q`$. This accounts for the singlets. Pair the reversed entries with conjugated output rotation entries in degree $`2\ell`$. Select equal Fourier powers in each phase. The remaining moments are

```math
\int_0^1 v^X(1-v)^Y\,dv
=\frac{X!Y!}{(X+Y+1)!}.
```

Integer sums accumulate the numerators. Final normalization includes $`(2\ell+1)/(2\cdot10^n)`$ and the square roots from the two single-down levels. The six returned entries are the four populations followed by the $`00,11`$ and $`01,10`$ coherences. The printed scaled determinant divides the middle partial transpose minor by the squared $`00`$ population. Witness weight sums the traces of individual projected blocks with a negative middle minor.

The [finite table](../science/polarized.md#finite-batches-and-rare-output-spins) reports selected sizes. At $`n=640`$ the script checks each of the six pooled entries against its limit to absolute tolerance 0.002. This is a regression test at that size. The proof supplies convergence.

### Filter, rate and transpose phase

[audit.py](audit.py) checks the exact rational middle minors at $`s=2/5,4/9,1/2`$. It checks that balancing crosses fidelity one half at $`s=0.445`$. For $`s=1/2`$ it repeats the eight-round recurrence with the largest and smallest Bell weights paired, including the initial projection probability. The surviving fraction is about 0.00003614594 and hashing gives 0.00000868204 ebits per supplied batch.

The script also tests the equatorial coherent matrix element from the [companion bound](https://github.com/GoGoKo699/Shuffled-Qubit-Purity-Threshold/blob/d3513cf99bd541751ed1243ccc8e061615f060c9/science/unflagged.md). For scaled transverse points $`u,v`$ write $`u\wedge v=u_1v_2-u_2v_1`$. The prediction is

```math
e^{-|u-v|^2/2} e^{-i(9s/4)u\wedge v}.
```

For $`u=(0.7,0.3)`$ and $`v=(-0.1,0.8)`$ the errors at $`n=10000`$ are below $`10^{-4}`$ for both tested fractions. Subtracting the cofactor instead of adding it would replace $`9/4`$ by $`1/4`$ and gives errors above 0.2. A three-point matrix has opposite least-eigenvalue signs at the two fractions. These tests check the phase convention on selected points. The uniform bound requires the full argument in the companion proof.

## Hidden routing

For the [two protocols with a 20% clean budget](../science/routing.md), run

```sh
python -B verification/check_routing.py
```

[The script](check_routing.py) enumerates all two-pin choices and residual permutations for four slots. Adding a uniform shuffle produces each final order exactly 12 times. It takes the existing limiting spin matrix at $`s=0.513`$, changes to the Bell basis and enumerates the label pairs accepted by each parity test. After eight rounds the survivor fraction is about $`4.487278\times10^{-5}`$ and hashing gives about $`2.015503\times10^{-5}`$ ebits per supplied batch.

For ten travellers use two zeros and three Bell probes. Encode the other five Bell halves on the first 32 of the 35 weight-three words on seven sites in lexicographic order of the occupied positions. The single-site biases differ. Averaging the 30,240 choices of five pins and residual permutations gives correct arrival probability $`0.6`$ and conditional wrong-arrival bias $`1/9`$. The pair matrix agrees to $`10^{-14}`$ with the effective channel. Treating only the pinned positions as correct fails this check.

At 49% pinned the script checks a finite packing with 400 travellers, 20 probes and weight 95 on the other 380 positions. It separately tests the **limiting** pair at bias 0.475. Its scaled transpose determinant is $`-0.01363844`$, and filtering gives success about 0.758294 and fidelity about 0.502776. These are checks of the proposed protocols. The upper bound for every encoder requires the [two companion proofs](../science/routing.md#why-the-boundary-includes-equality).

## Exact addresses and coarse bins

Run `python -B verification/check_bins.py`. The [direct checks](check_bins.py) build the noisy pair, enumerate the accepted bit and phase labels, and recover 0.0443829081 ebits per addressed pair. They also build the full four-pair bin states at widths one to three, test the constant-string projection through size four, and enumerate the marked reserve coupling at size fourteen.

Before the extra phase noise, the scaled minimum eigenvalues of the hidden-channel partial transpose at seven and eight slots are −1/35 and zero. Giving away the full bin preimage without averaging Alice's other positions changes the state. The check detects that error. The [proof](../science/addresses.md) supplies the uniform tail and operator comparisons beyond these finite examples.
