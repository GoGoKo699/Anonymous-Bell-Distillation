# Entanglement in the surviving count coherence

Imagine counting the ones in each laboratory. With phase flips alone those counts agree exactly. But reading the counts would destroy the very coherence needed for distillation. The protocol measures a coarser quantity and retains a two-level quantum system.

## Main result for unencoded pairs

Take $`n`$ initially perfect Bell pairs with a fresh hidden uniform permutation on Bob in every batch. His independent phase-flip probability is $`(1-q)/2`$, with fixed $`0\lt q\lt1`$. His additional independent, unflagged probability of replacement by $`I/2`$ is $`p_n`$. Let $`D_n(q,p_n)`$ be the optimal asymptotic two-way LOCC yield in ebits per batch, with failures included.

```math
\begin{aligned}
\liminf_{n\to\infty}D_n(q,p_n)>0
&\Leftrightarrow np_n=O(1),\\
D_n(q,p_n)\to0 &\Leftrightarrow np_n\to\infty .
\end{aligned}
```

When the mean goes to zero the exact limit has a statistical interpretation. Let $`X,Z`$ be independent standard circular complex Gaussians and $`Y=qX+\sqrt{1-q^2}Z`$. Then, in bits,

```math
C(q)=I(X;Y)-I(|X|;|Y|).
```

The quantum yield equals the information in the **relative angle** left after accounting for both radii. The Gaussian variables describe the limiting matrix coefficients. No laboratory is handed a sample of these variables.

## How the argument fits together

| Step | Scientific question | Result |
| --- | --- | --- |
| 1 | [What does the shuffle erase?](model.md) | Independent local spin labels survive. A normalized weight expansion bounds even the transposed tails. |
| 2 | [What replaces exponentially large matrices?](basis.md) | Spin coefficients converge to complex Hermite modes with a Gaussian likelihood. |
| 3 | [How many ebits survive pure dephasing?](entropy.md) | Maximally correlated blocks give an exact entropy difference. Uniform second moments control rare flags. |
| 4 | [How much can count errors cost?](critical.md) | The limiting partial transpose splits into two parity sectors. Reflection gives their exact trace norms. |
| 5 | [How does one recover qubits?](recovery.md) | Matched adjacent levels detect the same radial inequality as the converse and give a positive rate. |
| 6 | [How fast does the yield fall?](rates.md) | Vanishing means preserve the dephasing value. At large fixed means the upper and lower yields have the same exponential rate. |

In the last result set $`p_n=\lambda/n`$, take the large-size liminf or limsup, then let $`\lambda`$ grow. The natural logarithm of either yield divided by $`\lambda`$ tends to $`-(1/q-1)/2`$. This order does not give a uniform decay rate for every sequence of growing means.

## Limited help at fixed noise

For unencoded pairs with phase flips at $`1/8`$ and replacements at $`1/5`$, the [address comparison](addresses.md) gives an exponential bound without matching information. The same exponential order holds for balanced bins of one address with a square-root alphabet. Exact hits instead achieve order $`(K-1)/n`$ with $`2\le K\le n`$ possible labels per batch. The [matching converse](https://github.com/GoGoKo699/Entanglement-Matching-Metadata/blob/efb6857400ba59ce5a5223ba919915b17e5c8508/science/noisy.md) proves optimality in order even for stochastic messages.

## A clean input budget at fixed noise

The [polarized spin protocol](polarized.md) changes the preparation. Alice can use up to $`r`$ clean zeros among $`n`$ travellers and apply a unitary on the travelling register. The phase flip and unflagged replacement probabilities are fixed at $`1/8`$ and $`1/5`$. For $`r/n\to\rho`$, the boundary is

```math
\rho_c=1-h_2(13/18)\approx0.14759482.
```

The yield tends to zero through equality. Above the boundary Alice can encode a Bell qubit in the top two levels of an equatorial spin with $`2j/n\to s\gt4/9`$. Bob projects onto the top two levels of his measured spin. A local filter makes the Bell fidelity strictly greater than one half. The [companion converse](https://github.com/GoGoKo699/Shuffled-Qubit-Purity-Threshold/blob/d3513cf99bd541751ed1243ccc8e061615f060c9/science/unflagged.md) covers arbitrary encoders and all of Bob's output spins.

## When a hidden subset stays in place

At this same noise and a clean budget of $`\lfloor n/5\rfloor`$, pin a fresh hidden uniform set of $`\lceil fn\rceil`$ slots and permute the rest uniformly. The [routing proof](routing.md) gives a constant yield by deliberate reshuffling and a linear yield using separate Bell probes above $`f_*\approx0.4808940482`$. The [bound for arbitrary encoders](routing.md#why-the-boundary-includes-equality) keeps the optimal yield bounded for fixed $`f\le f_*`$. All rates still count supplied batches.

## Boundaries of the unencoded result

The phase error probability stays strictly between zero and one half. At one half the individual links are separable. At zero phase and replacement noise the known pure-pair result grows logarithmically with size. The present proof relies on summability at fixed $`q\lt1`$. A matching reused across batches, a channel optimized over encoded inputs, or a detector delivering only classical histograms would change the problem.

For positive finite mean the norm bound and achievable rate need not agree. The distinction is visible in the [numerical comparisons](../verification/README.md). See [attribution](../references/RELATED_WORK.md) for the earlier pure-pair law and strict-contraction comparison, or [start with the learning route](../learning/README.md).
