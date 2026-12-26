# When should Bob keep the slot labels?

With **45% of the slots secretly pinned**, Bob can deliberately forget the order of the whole batch and recover a positive constant number of ebits per supplied batch. Even the best use of the slot labels gives a bounded yield in this regime. With **49% pinned**, Alice can exploit those labels by combining Bell pairs with a register biased toward zero. The yield then grows linearly.

## The experiment and the boundary

Alice prepares $`n`$ travellers using at most $`r=\lfloor n/5\rfloor`$ clean zeros. Each remaining traveller is half of a Bell pair with a reference she keeps. She applies one unitary on the travellers alone. Each batch has an independent, uniformly chosen hidden set of $`k=\lceil fn\rceil`$ pinned positions. A uniform permutation of the other $`m=n-k`$ positions may leave additional positions fixed. All qubits arrive. Each independently undergoes a phase flip with probability $`1/8`$ and then replacement by $`I/2`$ with probability $`1/5`$. The resulting channel $`\Lambda`$ has Bloch multipliers $`(a,a,c)=(3/5,3/5,4/5)`$. No flags are supplied.

Write $`D_n(f)`$ for the best yield of ebits per **supplied** batch. At each fixed size, distill across arbitrarily many independent batches by local operations and two-way classical communication. Require a prescribed output length with vanishing joint error and include all failures. Only then increase $`n`$.

Define $`s_*`$ by the clean cost in bits and define $`L`$ by

```math
\begin{aligned}
I(s)&=1-h_2((1+s)/2),\\
I(s_*)&=1/5,\\
L(f,s)&=(1-cf)^2-4a^2f^2\\
&\quad-c^2(1-f)^2s^2 .
\end{aligned}
```

The root $`L(f_*,s_*)=0`$ is unique on $`[0,1]`$. The function decreases strictly there, from a positive value to a negative one. Numerically $`s_*\approx0.5139922924`$ and $`f_*\approx0.4808940482`$. For **fixed** $`f`$ the result is

```math
D_n(f)=
\begin{cases}
\Theta(1),&0\le f\le f_*,\\
\Theta(n),&f_*\lt f\le1.
\end{cases}
```

The next two protocols supply the lower bounds. The [collective converse](#why-the-boundary-includes-equality) covers any allowed encoding and decoding. The orders leave the best constants open.

## Deliberately reshuffling

Bob applies a fresh independent uniform permutation and forgets it. Even conditional on the original permutation, their composition is uniform. The local noise commutes with permutations, so the resulting state, **including Alice's reference**, is exactly the state in the [fully shuffled experiment](polarized.md). This local operation cannot increase the optimal yield. It provides a lower bound on the original problem.

Take $`s=513/1000`$ and the nearest allowed spin $`j`$ to $`sn/2`$. The [multiplicity formula](polarized.md#how-alice-reaches-a-linear-spin) gives

```math
\log_2 m_n(j)=n[1-I(s)]+O(\log n).
```

Since $`I(s)\approx0.199187629`$ is strictly below $`1/5`$, eventually $`m_n(j)\ge2^{n-r-1}`$. Split the occupied basis labels into one bit $`i`$ and a label $`\beta`$ of $`n-r-1`$ bits. Alice maps them to

```math
|j,j-i\rangle_x\otimes|\beta\rangle.
```

The map on occupied vectors extends to a unitary on the travellers. Alice discards the reference for $`\beta`$. Bob reads his total spin, coherently keeps its top two levels along $`x`$ and rejects spin zero and failed projections. The [pooled output](polarized.md#the-limiting-two-qubit-state) gives limiting success probability **0.7046605183** and conditional Bell fidelity **0.5273059857**. No extra balancing filter is needed.

After bilateral Pauli randomization, the four limiting Bell probabilities in decreasing order are approximately

```math
(0.527306,\ 0.235188,\ 0.145859,\ 0.091647).
```

Use the [recurrence with Bell relabeling](polarized.md#an-explicit-rate-at-spin-fraction-one-half) for eight rounds. In each round put the largest and smallest weights $`A,B`$ on one bit label and the other two $`C,D`$ on the other label. Accept matching bit labels and keep their phase parity. The survival fraction and the output weights are

```math
\begin{aligned}
P&=(A+B)^2+(C+D)^2,\\
\text{fraction kept}&=P/2,\\
q'&=P^{-1}(A^2+B^2,2AB,\\
&\qquad\quad C^2+D^2,2CD).
\end{aligned}
```

Starting with the projection probability and multiplying all eight fractions gives about $`4.487278\times10^{-5}`$ survivors per supplied batch. Multiplying once more by the [hashing yield](../references/RELATED_WORK.md) $`1-H(q')`$ in bits for the last distribution gives about **0.0000201550 ebits per supplied batch**. This is an achievable limiting lower bound. At finite size take quotas strictly below the actual success frequencies and the hashing rate. Return a dummy output of the prescribed length on shortage. The shortage probability tends to zero in the many-batch limit. The finite sequence of rate calculations is continuous at the limiting state.

## Keeping the labels above the boundary

Fix $`f\gt f_*`$. Alice leaves $`t=\lfloor\alpha n\rfloor`$ Bell pairs untouched as probes. The other $`N=n-t`$ travellers include all $`r`$ zeros. Their job is to give a wrong arrival a preferred direction. Choose $`s\lt s_*`$ sufficiently close to $`s_*`$ and a sufficiently small constant $`0\lt\alpha\lt4/5`$ that

```math
L(f,(1-\alpha)s)\lt0.
```

Strict negativity at $`s_*`$ and continuity ensure this choice. Let $`w`$ be the nearest integer to $`N(1-s)/2`$. The strings of weight $`w`$ have enough room for every occupied label of the remaining register. Indeed

```math
\log_2\binom Nw=N[1-I(s)]+O(\log N)
\ge N-r
```

for large $`n`$, since $`I(s)\lt1/5`$ and $`r/N\to1/[5(1-\alpha)]`$. Map the $`2^{N-r}`$ occupied basis states to distinct such strings and extend to a unitary on these $`N`$ travellers. Tensor with the identity on the probes. No reference operation, extra initialized wire or selected input branch is needed. Discarding the other references leaves a uniform mixture on the chosen strings.

### Which qubit arrives at a probe position?

For $`k\lt n`$, a given probe receives its own traveller with probability

```math
F=\frac{k}{n}+\frac{n-k}{n}\frac1{n-k}
=\frac{k+1}{n}.
```

If $`k=n`$, set $`F=1`$. When a wrong arrival is possible, symmetry makes its source uniform over the other $`n-1`$ positions. The reference of this probe is independent of every other input. Each other probe has zero Bloch vector and the sum of the remaining travellers' $`z`$ components is exactly $`N-2w`$. Their individual marginals need not coincide. Thus the average wrong arrival before the noise has $`z`$ bias

```math
u_n=\frac{N-2w}{n-1}\longrightarrow (1-\alpha)s .
```

For $`F=1`$ that term has zero weight. The nominal pair state is exactly the Bell input with Bob's half sent through the channel that, with probabilities $`F,1-F`$, keeps the input or replaces it by $`(I+u_n Z)/2`$, then applies $`\Lambda`$.

### Turning the negative minor into Bell fidelity

Set $`v=c(1-F)u_n`$. In the usual order $`00,01,10,11`$, the diagonal populations are

```math
\frac14(1+cF+v,\ 1-cF-v,\
        1-cF+v,\ 1+cF-v).
```

The only off-diagonal entries are the $`00,11`$ coherence $`h=aF/2`$ and its conjugate. Call the middle populations $`b,d`$ respectively. Under partial transpose the coherence moves into their block, whose determinant is

```math
bd-h^2=L(F,u_n)/16 .
```

For all sufficiently large sizes this is strictly negative by the choice above. As $`0\lt b\le d`$, Alice can filter with the success operator $`\mathrm{diag}(1,z)`$ for $`z=\sqrt{b/d}`$. This makes both middle populations equal to $`b`$ before normalization. The success probability and conditional Bell fidelity are

```math
p=(1+z^2)/2,\qquad
F_{\rm Bell}=\frac12+\frac{zh-b}{p}.
```

Both $`p`$ and the fidelity advantage stay bounded away from zero. For example, $`f=0.49`$, $`\alpha=1/20`$ and $`s=1/2`$ give limiting bias $`0.475`$, success **0.758294** and fidelity **0.502776**. With zero bias the same limiting probe has fidelity 0.495 and positive partial transpose.

### Distilling correlated probes

For each nominal probe, the pairs across batches are independent and identically distributed. Apply the [filter, recurrence and hashing argument](polarized.md#from-a-strict-gap-to-ebits-per-batch) separately to each such list. The uniform positive fidelity advantage allows a fixed number of rounds followed by hashing at a positive rate per probe, with every failure charged. The probe lists within a batch can be correlated.

Run the separate trace-preserving protocols on disjoint registers, filling shortages with dummy outputs. Each output list has its stand-alone marginal. For the projectors $`P_i`$ onto their respective target Bell strings, commutativity gives

```math
I-\prod_{i=1}^t P_i\ \le\ \sum_{i=1}^t(I-P_i).
```

At fixed $`n`$, the right side has expectation tending to zero as the number of batches increases. Thus all lists jointly achieve the prescribed target. Since $`t`$ grows linearly in $`n`$, so does the yield. Bob's input has only $`n`$ qubits per batch, giving the matching linear upper bound by Schmidt rank.

## Why the boundary includes equality

At $`f=f_*`$ the strict margin needed by the probe protocol disappears. In fact for any fixed positive probe fraction with this preparation, the mean wrong-arrival bias cannot asymptotically reach $`s_*`$. The entropy of the other $`N`$ travellers is $`N-r`$ bits. Subadditivity and concavity of entropy force their mean Bloch length, understood as the length of the average vector, to have cost at most $`r/N`$. Strict convexity of $`I`$ then gives

```math
(1-\alpha)I^{-1}\!\left(\frac{1}{5(1-\alpha)}\right)
\lt s_* .
```

Failure of a probe test alone would leave open a better collective code. Two complementary arguments supply the actual upper bound.

* [Shuffled Qubit Purity Threshold](https://github.com/GoGoKo699/Shuffled-Qubit-Purity-Threshold/blob/d3759c2d5345c623b812692a3e9c602ce8ed8d14/science/routing.md) starts from the flat travelling marginal. It controls the polarization of a random complement while retaining the reference and pinned systems. The estimate uses the whole register to reach the radius $`s_*`$ at the precision needed for equality.
* [Partial Shuffle Entanglement](https://github.com/GoGoKo699/Partial-Shuffle-Entanglement/blob/fd8e32edc023a8e1f7290898e2054347d6e13f60/science/routing.md) tests the effective channel in every direction. The worst direction is along $`z`$ at the relevant boundary. A separable comparison for the whole batch, including the cost of fixing the hidden pin count, bounds the distillable yield by a constant for $`f\le f_*`$.

At 45% even the looser radius $`3/4`$ gives $`L(0.45,3/4)=0.0091`$. Treating wrong arrivals as maximally mixed would ignore the very bias used by the second protocol. Conversely, deliberate reshuffling discards useful information above the boundary. Its own [fully shuffled upper bound](https://github.com/GoGoKo699/Shuffled-Qubit-Purity-Threshold/blob/d3513cf99bd541751ed1243ccc8e061615f060c9/science/unflagged.md) stays constant even there.

[Scientific account](README.md) · [Reproduce the checks](../verification/README.md#hidden-routing) · [Learning guide](../learning/README.md)
