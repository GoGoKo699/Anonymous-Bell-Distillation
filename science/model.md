# What the laboratories receive

A source emits $`n`$ independent pairs, each in the state $`|\Phi\rangle=(|00\rangle+|11\rangle)/\sqrt2`$. Alice keeps the first half of each. Bob's qubits undergo three operations in order.

1. Independently apply a phase flip with probability $`(1-q)/2`$, where $`0\lt q\lt1`$ is fixed.
2. Independently replace each qubit by the maximally mixed state with probability $`p=p_n`$.
3. Uniformly permute the list, discarding the permutation and all noise records.

Parameters and local bases are known. Each new batch draws independent randomness. Alice and Bob may use unlimited local operations and two-way classical communication (LOCC), including quantum storage. They receive no other entanglement, encoder or matching information.

Let $`\rho_n(q,p)`$ denote one batch. Write $`D_n(q,p)`$ for its two-way distillable entanglement. For fixed batch size, a rate is achievable if processing $`M`$ independent batches produces a prescribed number of Bell pairs with vanishing trace distance from the ideal output and at least that asymptotic rate per batch as $`M\to\infty`$. Take the supremum, then study growing $`n`$. Failures count in the denominator.

## Why the shared count matters

A phase flip changes the sign of an amplitude while keeping both computational bits equal. Even after shuffling, the two weights agree in every ket. A coherent transition between weights can therefore carry entanglement. Reading out the exact weight can destroy it.

A replacement has a different effect. Reading the two associated bits would give **different** values with probability one half. The diagonal transition probability is consequently $`p/2`$. Off-diagonal pair terms are multiplied by $`q(1-p)`$ relative to the ideal source. In basis order $`00,01,10,11`$, the state before shuffling is the tensor power of

```math
\frac12\begin{pmatrix}
1-p/2&0&0&q(1-p)\\
0&p/2&0&0\\
0&0&p/2&0\\
q(1-p)&0&0&1-p/2
\end{pmatrix}.
```

## Local spin flags

Simultaneously permuting the two lists leaves the product of identical pairs unchanged. Averaging Bob's order thus gives the same state as two independent permutation averages. Use the real qubit Schur basis on each side, with the one bit assigned positive magnetization. Write

```math
\begin{aligned}
j&=n/2-l,\quad 0\le l\le\lfloor n/2\rfloor,\\
h_j&=\binom nl-\binom n{l-1},\quad D_w=\binom nw,\\
m&=w-n/2,\quad -j\le m\le j .
\end{aligned}
```

Binomials outside their range are zero. The spin space has one level for each $`m`$ and its multiplicity is $`h_j`$, by differencing consecutive weight dimensions. By Schur–Weyl duality different spin labels carry inequivalent irreducible permutation representations on their multiplicities. The average deletes cross-label terms and replaces each multiplicity by an independent maximally mixed register.

Alice and Bob can read the two spin labels $`j,k`$, exchange them and discard these redundant registers reversibly by LOCC. The remaining blocks are **subnormalized**, including their multiplicity factors. Neither party has measured the spin level. Dropping the independent multiplicities preserves the partial transpose norm as each has trace norm one.

## An exact expansion in weight shifts

Consider a local matrix unit $`|x'\rangle\langle x|`$ of binary strings. Let $`a`$ count zero-to-one changes, $`b`$ one-to-zero changes, and $`r`$ common ones. Set

```math
h=a+b,\quad d=a-b,\quad N=n-h,\quad w=r+b.
```

Write $`F_{ab,r}`$ for the sum of all such units divided by the square root of their number

```math
M_{ab}(w)=\frac{n!}{a!b!r!(N-r)!}.
```

This gives Hilbert–Schmidt norm one. On the $`N`$ unchanged positions, let $`W(r,s)`$ be the chance to go from $`r`$ ones to $`s`$ under independent flips of probability $`p/2`$. Its reversible weight is $`\binom Nr`$. Put

```math
K(r,s)=\sqrt{\frac{\binom Nr}{\binom Ns}}W(r,s)
       =\sqrt{W(r,s)W(s,r)} .
```

The symmetric matrix $`K`$ is a contraction since it is similar to a stochastic matrix. Before removing multiplicity registers we have

```math
\begin{aligned}
\rho_n&=2^{-n}\sum_{a+b\le n}[q(1-p)]^h R_{ab},\\
R_{ab}&=\sum_{r,s=0}^{N}K(r,s)F_{ab,r}\otimes F_{ab,s}.
\end{aligned}
```

Indeed, the two sides change in the same direction on the $`h`$ off-diagonal sites. For every fixed Alice unit the total unscaled diagonal weight for Bob's common count $`s`$ is $`W(r,s)`$. Shuffling distributes that weight uniformly over Bob's $`M_{ab}(s+b)`$ units. Normalizing both sums gives the square root ratio in $`K`$.

## Tail bounds that survive transposition

Since $`F_{ab,r}`$ starts on weight $`w`$, its rank is at most $`D_w`$. Its trace norm is at most $`\sqrt{D_w}`$. Let $`u_r=\sqrt{D_{r+b}}`$. Triangle inequality and contractivity give

```math
2^{-n}\|R_{ab}^{\Gamma}\|_1
\le 2^{-n}u^{\mathsf T}Ku
\le 2^{-n}\sum_r D_{r+b}\le1 .
```

Here $`\Gamma`$ transposes Bob's list. The same bound holds without it. Dropping all terms of degree $`h\gt H`$ costs at most $`\sum_{h\gt H}(h+1)q^h`$ in either norm, uniformly in the Hilbert space dimension.

Two refinements hold even for the sum of absolute entries after compressing the spin flags. Indeed, at fixed $`a,b,r`$ the matrix on each ladder is a weighted shift, whose trace norm equals the sum of its absolute entries. Summing over spin flags with their multiplicities therefore gives the same estimates.

* **Displacement.** If $`np`$ stays bounded, restrict $`K`$ to $`|s-r|\gt R`$. Each row of the corresponding restricted $`W`$ sums to at most $`\Pr\{\mathrm{Bin}(N,p/2)\gt R\}`$, since displacement cannot exceed the number of flips. Similarity and symmetry bound the restricted operator norm by this tail.
* **Large spins.** Restrict Alice to $`j\gt M\sqrt n`$. Replace $`u_r`$ on her side by the square root of the dimension of that part of the weight space. The squared norm of this new vector divided by $`2^n`$ is at most the maximally mixed spin tail. This is at most $`3/(4M^2)`$ by the mean spin Casimir $`3n/4`$. Apply Cauchy–Schwarz and repeat for Bob.

These estimates let us use finite shifts and compact spin ranges first. [The coefficient calculation](basis.md) identifies their limit. [The partial transpose](critical.md) explains why a small error in the count survives in that limit.
