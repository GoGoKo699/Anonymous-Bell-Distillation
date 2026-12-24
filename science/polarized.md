# Recovering a Bell pair from a polarized spin

With a fixed replacement probability of one fifth, the [unencoded yield](recovery.md) vanishes. What changes if Alice can start some travelling qubits in a known pure state? She can put a Bell qubit into the two highest levels of a large spin along $`x`$. The shuffle erases which copy of this spin she used. Bob can still read two levels of his own spin without learning the matching.

**The threshold is 14.759482% clean qubits per batch, rounded.** This page proves achievability, including the probability of every accepted output spin. The [companion theorem on arbitrary encoders](https://github.com/GoGoKo699/Shuffled-Qubit-Purity-Threshold/blob/e3bab2b6544cca13429d615126b5e9794f720085/science/unflagged.md) gives the uniform converse. The precise positive rate remains open.

## The preparation and the rate

Alice starts each batch of $`n`$ travellers with $`r'\le r`$ clean zeros. Each remaining traveller is half of a Bell pair with a reference that Alice keeps. She may apply any unitary on the travellers alone. Bob receives all $`n`$ qubits after a fresh hidden uniform permutation. Independently on each wire, a phase flip $`Z`$ occurs with probability $`1/8`$, followed by replacement with $`I_2/2`$ with probability $`1/5`$. Neither laboratory receives a matching or an error flag. This is $`q=3/4`$ and $`p_n=1/5`$ in the [noise model](model.md).

Let $`D_{n,r}`$ be the optimal two-way distillable ebits per supplied batch. At fixed $`n`$, process many independent preparations by local operations and classical communication. Require a fixed number of output Bell pairs with vanishing error. Count every supplied batch, including failures. The clean budget applies to each preparation separately. Only the distillation step can act jointly on different batches.

Suppose $`r/n\to\rho`$. With binary entropy $`h_2`$ in bits define

```math
\begin{aligned}
I(s)&=1-h_2((1+s)/2),\\
s_\rho&=I^{-1}(\rho),\quad 0\le s_\rho\le1,\\
\rho_c&=I(4/9)=1-h_2(13/18).
\end{aligned}
```

The two conclusions are

```math
\begin{aligned}
\rho\le\rho_c&\implies D_{n,r}\to0,\\
\rho\gt\rho_c&\implies\liminf_n D_{n,r}\gt0.
\end{aligned}
```

## How Alice reaches a linear spin

The travelling marginal is a normalized projector of rank $`M=2^{n-r'}`$. Any such projector can occur. Map the occupied basis to an orthonormal basis of its range and extend to a unitary. The references keep the corresponding basis labels coherently.

In the [spin decomposition](model.md), spin $`j`$ occurs with multiplicity

```math
m_n(j)=\frac{2j+1}{n/2+j+1}
\binom n{n/2-j}.
```

The allowed spins decrease in unit steps from $`n/2`$ to zero or one half. The shuffle erases coherences between different spins and replaces the multiplicity space by its maximally mixed state, independently of the spin and the reference. Within a fixed spin the magnetic levels survive.

Write $`s_j=2j/n`$. Binomial type bounds give

```math
\log_2 m_n(j)=n[1-I(s_j)]+O(\log n).
```

Choose $`0\lt s\lt s_\rho`$ and any $`I(s)\lt\rho'\lt\rho`$. Take the nearest allowed $`j`$ to $`sn/2`$ and use $`r'=\lfloor n\rho'\rfloor`$ zeros. Eventually $`m_n(j)\ge M/2`$. Split the occupied basis label into one bit $`i`$ and a label $`\alpha`$ taking $`M/2`$ values. Encode by

```math
|i,\alpha\rangle\longmapsto
|j,j-i\rangle_x\otimes|\alpha\rangle.
```

The reference bit and the two displayed spin levels are now a Bell pair. Discarding Alice's other labels and losing Bob's multiplicity to the shuffle leaves that pair intact before the independent noise. Every occupied input is used. The local noise commutes with the shuffle because all wires have the same channel.

## What Bob measures

Bob reads his total spin $`\ell`$. If $`\ell\gt0`$, he projects onto the span of

```math
|\ell,\ell\rangle_x,\quad
|\ell,\ell-1\rangle_x
```

and maps these vectors to $`|0\rangle,|1\rangle`$ in order. He rejects spin zero and all other levels. The two levels are kept coherently. There is only one accepted interval per spin, so this projection has no overlap penalty. Take transverse axes $`y,z`$ in that order, fixing the phase by the lowering operator $`J_y-iJ_z`$.

The following calculation keeps each spin's actual probability, then sums the unnormalized two-qubit states. Bob can forget $`\ell`$ after the projection.

## Exact inversion at a fixed output spin

The phase flip shrinks the first two Pauli coordinates by $`3/4`$. Replacement shrinks all three by $`4/5`$. Set

```math
\begin{aligned}
a&=3/5,\qquad c=4/5,\\
A&=\mathrm{diag}(a,a,c),\\
D&=I_3-A^2.
\end{aligned}
```

For $`g=u_0I_2+i u\cdot\sigma`$ in $`\mathrm{SU}(2)`$, write the one-wire dual as $`\Lambda^*(g)=\delta(g)\gamma(g)`$, where

```math
\begin{aligned}
\delta(g)&=\sqrt{1-u^TDu},\\
\gamma(g)&=\frac{u_0I_2+i(Au)\cdot\sigma}{\delta(g)}.
\end{aligned}
```

Here $`\gamma(g)`$ is again a rotation. Let $`U_j`$ denote the spin representation. Let $`\Phi_j`$ map the input spin to all of Bob's spin blocks, tracing out the output multiplicities. Put $`R(g)=\bigoplus_\ell U_\ell(g)`$. Restricting the tensor power of the dual to the input spin gives

```math
\Phi_j^*(R(g))=\delta(g)^n U_j(\gamma(g)).
```

For the input matrix unit $`|i\rangle\langle i'|`$ in the encoded basis let $`B_\ell^{ii'}`$ denote its output block. The characteristic function is the trace of the output against $`R(g)`$. Thus the trace selects the reversed indices $`i'i`$. Define

```math
\begin{aligned}
C_{i'i}(g)&=[U_j(\gamma(g))]_{i'i},\\
E_{qp}(g)&=[U_\ell(g)]_{qp}.
\end{aligned}
```

By Schur orthogonality with normalized Haar measure,

```math
\frac{(B_\ell^{ii'})_{pq}}{2\ell+1}
=\int\delta(g)^n C_{i'i}(g)
\overline{E_{qp}(g)}\,dg .
```

Here all indices start at the top of their respective spins. We need only $`i,i',p,q\in\{0,1\}`$. The Bell input gives the two-qubit entry $`(ip,i'q)`$ an extra factor of $`1/2`$. The block already includes its spin probability. Multiplying by a separate spin distribution would count that weight twice.

## Local limit with the spin record

Fix $`2j/n\to s\gt0`$. Use the output scale $`J=aj`$ and set

```math
\begin{aligned}
x_\ell&=(\ell-J)/\sqrt J,\\
g(t)&=\exp(i\,t\cdot\sigma/(2\sqrt J)).
\end{aligned}
```

The charts $`\pm g(t)`$ with $`|t|\le\pi\sqrt J`$ cover the two hemispheres. The integrands agree because $`2j,2\ell,n`$ have the same parity. Put $`\theta=|t|/(2\sqrt J)`$. The combined Haar density in $`d^3t`$ is

```math
\frac{1}{8\pi^2J^{3/2}}
\left(\frac{\sin\theta}{\theta}\right)^2.
```

Indeed the normalized sphere element on the unit three-sphere is $`\sin^2\theta\,d\theta\,d\Omega/(2\pi^2)`$. The least eigenvalue of $`D`$ is positive. Using $`\sin\theta\ge2\theta/\pi`$ on this hemisphere gives a bound $`\delta(g)^n\le e^{-C|t|^2}`$ with fixed $`C\gt0`$. For each fixed $`t`$,

```math
\delta(g)^n\to\exp[-t^TDt/(4as)].
```

### Two rotation entries in each direction

Let $`(z,w)`$ be the top row of a fundamental rotation in the chosen pole basis. The bottom row is $`(-\bar w,\bar z)`$. In the symmetric power of degree $`N\ge2`$ the top corner has entries

```math
\begin{aligned}
U_{00}&=z^N,\\
U_{01}&=\sqrt N z^{N-1}w,\\
U_{10}&=-\sqrt N z^{N-1}\bar w,\\
U_{11}&=z^{N-2}(|z|^2-(N-1)|w|^2).
\end{aligned}
```

These follow by applying the rotation to the all-up vector and to the normalized sum of single-down vectors. The last entry has a contribution from a down spin returning to its original site and one from changing sites.

Write $`u=(t_y,t_z)`$ and define

```math
\begin{aligned}
k&=\sqrt a,\qquad l=c/\sqrt a,\\
K&=\mathrm{diag}(k,l),\\
\beta(u)&=(i t_y+t_z)/\sqrt2 .
\end{aligned}
```

```math
H(u)=e^{-|u|^2/4}
\begin{pmatrix}
1&\beta(u)\\
-\overline{\beta(u)}&1-|u|^2/2
\end{pmatrix}.
```

For the output rotation, $`z=\cos\theta+i t_x\sin\theta/|t|`$ and $`w=(i t_y+t_z)\sin\theta/|t|`$. Hence on compact sets

```math
\begin{aligned}
\log z&=\frac{i t_x}{2\sqrt J}
-\frac{|u|^2}{8J}+O(J^{-3/2}),\\
\sqrt{2\ell}\,w&\to\beta(u).
\end{aligned}
```

Using $`N=2\ell`$ gives $`H(u)`$ after removing $`e^{i\ell t_x/\sqrt J}`$. For the input rotation $`\gamma(g)`$, the imaginary coordinates acquire the factors $`a,a,c`$ and division by $`\delta(g)`$ restores unit norm. The corresponding log expansion replaces $`t_x`$ by $`a t_x`$ and $`u`$ by $`(a t_y,c t_z)`$. With $`N=2j`$ this gives $`H(Ku)`$ after removing $`e^{iJ t_x/\sqrt J}`$. The errors are uniform for bounded $`t,x_\ell`$.

### The density and its tails

Put $`G(t)=e^{-t^TDt/(4as)}`$ and

```math
P(u)=H(Ku)_{i'i}\overline{H(u)_{qp}}.
```

The scaled entry $`\sqrt J(B_\ell^{ii'})_{pq}`$ equals $`f(x_\ell)+o(1)`$, where

```math
f(x)=\frac{1}{4\pi^2}
\int_{\mathbb R^3} e^{-ixt_x}G(t)P(u)\,d^3t .
```

The prefactor comes from $`\sqrt J(2\ell+1)`$ and the Haar density. All rotation entries have modulus at most one. The Gaussian bound therefore makes the error uniform for $`x_\ell`$ in any fixed compact interval.

To pass from this statement to a sum over **all** spins, write $`S_i`$ for the output collective components. For the corresponding input components $`J_i`$,

```math
\begin{aligned}
S_i&\mapsto A_{ii}J_i,\\
S_i^2&\mapsto A_{ii}^2J_i^2+nD_{ii}/4
\end{aligned}
```

under the noise dual. The diagonal terms in the square are single-site identities. The two-site terms each acquire two shrinkage factors. The encoded marginal is equally supported on the top two input levels, so

```math
\begin{aligned}
\mathbb E S_x&=J+O(1),\\
\mathrm{Var}(S_x)&=O(n),\\
\mathbb E(S_y^2+S_z^2)&=O(n).
\end{aligned}
```

The commuting observables $`\ell,S_x`$ satisfy

```math
(\ell-S_x)(\ell+S_x+1)
=S_y^2+S_z^2-S_x.
```

On $`S_x\ge J/2`$ the second factor is at least $`J`$. The right side is positive with expectation $`O(n)`$, so the expected deficit on this event is bounded. Chebyshev bounds the complementary probability by $`O(1/n)`$, and the deficit there is at most $`n`$. Thus $`\mathbb E(\ell-S_x)=O(1)`$. It follows that $`x_\ell`$ is tight. Projection can only decrease the discarded trace, which bounds every discarded entry of the positive Bell output.

The lattice spacing in $`x_\ell`$ is $`1/\sqrt J`$. We can now sum on compact intervals by Riemann integration and send their endpoints to infinity. Integrating the Gaussian Fourier transform in $`x`$ sets $`t_x=0`$. Consequently each pooled entry before the Bell factor is

```math
\frac{1}{2\pi}
\int_{\mathbb R^2}G(0,u)P(u)\,d^2u.
```

## The limiting two-qubit state

Combining all Gaussian factors gives independent transverse coordinates of variances $`m,v`$. Their inverse variances are

```math
\frac{D_{ii}}{2as}+\frac{1+K_{ii}^2}{2}
```

in the order $`y,z`$. In particular,

```math
m=\frac{15s}{4(3s+2)},\qquad
v=\frac{30s}{31s+9}.
```

The integral of the Gaussian alone is $`\sqrt{mv}`$. Odd moments vanish. The second moments give

```math
\begin{aligned}
b&=1-(m+v)/2,\\
d&=1-(k^2m+l^2v)/2,\\
h&=(km+lv)/2,\\
e&=(km-lv)/2.
\end{aligned}
```

For the bottom population, the two diagonal factors are $`1-|u|^2/2`$ and $`1-|Ku|^2/2`$. Since the variances of the squared coordinates are $`2m^2,2v^2`$, the mean of their product is

```math
\begin{aligned}
w&=bd+(k^2m^2+l^2v^2)/2\\
 &=bd+h^2+e^2 .
\end{aligned}
```

Thus the unnormalized limit in order $`00,01,10,11`$ is

```math
\Omega_s=\frac{\sqrt{mv}}2
\begin{pmatrix}
1&0&0&h\\
0&b&e&0\\
0&e&d&0\\
h&0&0&w
\end{pmatrix}.
```

With $`T=1+b+d+w`$, the success probability and conditional fidelity with $`(|00\rangle+|11\rangle)/\sqrt2`$ are

```math
p_0=\frac{\sqrt{mv}}2 T,\qquad
F_0=\frac{1+w+2h}{2T}.
```

## Why the local filter matters

Partial transposition interchanges $`h`$ and $`e`$. Divide each two-by-two determinant by the square of the $`00`$ population. The outer block gives $`w-e^2=bd+h^2\ge0`$. Direct substitution in the middle block gives

```math
\Delta=bd-h^2
=-\frac{9(9s-4)(9s+4)}{8(3s+2)(31s+9)}.
```

| Spin fraction | Clean cost $`I(s)`$ | Success | Fidelity | $`\Delta`$ |
| --- | ---: | ---: | ---: | ---: |
| $`2/5`$ | 0.118709 | 0.653953 | 0.479748 | $`171/3424`$ |
| $`4/9`$ | 0.147595 | 0.675932 | 0.499348 | 0 |
| $`1/2`$ | 0.188722 | 0.699623 | 0.522206 | $`-153/2744`$ |

The negative minor requires $`h\gt\sqrt{bd}`$. Direct Bell fidelity above one half requires $`h\gt(b+d)/2`$, which is stronger. Alice can make the two middle populations equal with the local success operator $`\mathrm{diag}(1,t)`$, where $`t=\sqrt{b/d}`$. Indeed $`m,v\le3/4`$ and $`d-b=m/5-v/30\gt0`$, so $`0\lt b\lt d`$.

This operation multiplies $`d,w`$ by $`t^2`$ and both coherences by $`t`$. The probability including both the projection and the filter, and the new fidelity, are

```math
\begin{aligned}
Z_0&=1+2b+t^2w,\\
p&=\sqrt{mv}\, Z_0/2,\\
F&=1/2+(th-b)/Z_0 .
\end{aligned}
```

Now $`F\gt1/2`$ exactly when $`s\gt4/9`$. At $`s=0.445`$ the fidelity rises from 0.499585 to 0.500235. For each fixed strict inequality the success probability and the fidelity gap stay bounded away from zero at all sufficiently large sizes.

## From a strict gap to ebits per batch

Choose $`4/9\lt s\lt s_\rho`$. After filtering, bilateral randomization preserves the Bell fidelity $`f`$ and gives Bell probabilities $`(f,u,u,u)`$ with $`u=(1-f)/3`$. Use the [bilateral controlled-NOT recurrence](recovery.md#from-successful-qubits-to-a-rate) on two independent pairs. Accept when the measured bit errors agree. The phase error on the retained pair is the parity of the two phase errors. After randomizing again,

```math
\begin{aligned}
P&=(f+u)^2+4u^2,\\
f'&=(f^2+u^2)/P,\\
f'-f&=\frac{(1-f)(4f-1)(2f-1)}{9P}.
\end{aligned}
```

Each round retains fraction $`P/2\ge1/4`$. From any fixed lower bound strictly above one half, the last difference has a positive minimum up to fidelity 0.9. A fixed number of rounds suffices. At fidelity at least 0.9 the [hashing rate](../references/RELATED_WORK.md) per survivor is at least

```math
1-h_2(0.9)-0.1\log_2 3\gt0.37 .
```

At each fixed batch size use quotas just below the success frequencies of the projection, filter and recurrence rounds. A shortage has probability tending to zero as the number of independent batches grows. On shortage return a dummy output of the same prescribed length. This proves a positive lower limit in ebits per supplied batch.

### An explicit rate at spin fraction one half

Here the unfiltered fidelity already exceeds one half. Bilateral Pauli randomization dephases in the Bell basis. The four probabilities are

```math
\frac{1+w\pm2h}{2T},\qquad
\frac{b+d\pm2e}{2T}.
```

In decreasing order they are approximately 0.522206, 0.236600, 0.147635 and 0.093559. Before each round relabel the Bell states by local Clifford operations. Pauli translations move any chosen label to zero and the bilateral Clifford action permutes the other three. Put the largest and smallest weights $`A,B`$ on one bit label and $`C,D`$ on the other. The same parity test gives

```math
\begin{aligned}
P&=(A+B)^2+(C+D)^2,\\
q'&=\frac1P
\begin{pmatrix}
A^2+B^2\\2AB\\C^2+D^2\\2CD
\end{pmatrix}.
\end{aligned}
```

Starting at $`p_0`$, multiply by $`P/2`$ each round. After eight rounds the limiting surviving fraction is $`3.61459\times10^{-5}`$. Multiplying by $`1-H(q')`$ for the final Bell distribution, with Shannon entropy in bits, yields about **0.00000868204 ebits per supplied batch**. This is an achievable rate for $`\rho\gt I(1/2)`$. At equality take fixed $`s`$ approaching $`1/2`$ from below and use continuity of the finite protocol.

## Why a different decoder cannot lower the threshold

The sign of a single projected minor only tests this particular protocol. The [uniform spin bound](https://github.com/GoGoKo699/Shuffled-Qubit-Purity-Threshold/blob/e3bab2b6544cca13429d615126b5e9794f720085/science/unflagged.md) applies to any state on a reference and spin $`j`$. For the delivered state $`\omega_j`$ it gives

```math
\|\omega_j^{T_B}\|_1
\le\max\{1,9s_j/4\}+o(1).
```

The error is uniform in $`j`$. This estimate retains every output spin and every level. In the companion calculation, a unit direction $`u`$ enters through

```math
\begin{aligned}
\tau(u)^2
&=(9/4)^2(u_x^2+u_y^2)\\
&\quad+(29/16)^2u_z^2 .
\end{aligned}
```

The largest value of $`\tau`$ occurs on the equator. The two-level construction realizes the resulting threshold at $`+x`$.

For an arbitrary encoder the probability $`p_j`$ on spin $`j`$ is at most the dimension of that sector divided by the occupied rank. Hence

```math
\begin{aligned}
p_j&\le 2^{r-n}(2j+1)m_n(j)\\
   &\le(n+1)2^{r-nI(s_j)}.
\end{aligned}
```

For any fixed $`\epsilon\gt0`$ the weight above $`s_\rho+\epsilon`$ is exponentially small or zero. After the shuffle the output is a mixture over input spins. Applying convexity of the trace norm and the uniform bound, then sending $`\epsilon`$ to zero, gives

```math
\limsup_n\sup_{\rm enc}
\|\omega^{T_B}\|_1\le\max\{1,9s_\rho/4\}.
```

[Logarithmic negativity bounds distillation](../references/RELATED_WORK.md). The right side is one when $`\rho\le\rho_c`$, including equality. This proves the zero-rate direction even for protocols that retain rare spin flags. The companion also proves sharpness of the norm bound. Equality of the optimal distillation rate with its logarithm is open above the threshold.

## Finite batches and rare output spins

The [finite calculation](../verification/README.md#polarized-inputs) uses the same Haar inversion before taking a limit. For a prescribed input spin, the witness weight sums the probabilities of projection success in those individual output blocks whose middle transpose determinant is negative. The denominator counts every supplied batch. Both the fidelity and $`\Delta`$ in the table use the pooled state before balancing.

| $`s`$ | $`n`$ | Success | Fidelity | $`\Delta`$ | Witness weight |
| --- | ---: | ---: | ---: | ---: | ---: |
| $`2/5`$ | 20 | 0.665179 | 0.517742 | −0.046145 | 0.45408 |
| $`2/5`$ | 80 | 0.654728 | 0.489228 | +0.026304 | 0.25247 |
| $`2/5`$ | 320 | 0.654040 | 0.482035 | +0.044242 | 0.10086 |
| $`2/5`$ | 640 | 0.653991 | 0.480884 | +0.047107 | 0.04581 |
| $`1/2`$ | 20 | 0.708653 | 0.550805 | −0.126505 | 0.55711 |
| $`1/2`$ | 80 | 0.701278 | 0.529027 | −0.072205 | 0.58318 |
| $`1/2`$ | 320 | 0.699999 | 0.523875 | −0.059761 | 0.64840 |
| $`1/2`$ | 640 | 0.699808 | 0.523038 | −0.057752 | 0.67998 |

At $`s=2/5,n=80`$ the pooled test fails while several individual spins still certify entanglement. Keeping those labels can help at finite size. The uniform bound controls what they can contribute in the limit. These sector tests specify the input spin directly. The rank calculation above determines the clean budget needed to prepare it asymptotically.

[Scientific account](README.md) · [Verification](../verification/README.md#polarized-inputs) · [Related work](../references/RELATED_WORK.md)
