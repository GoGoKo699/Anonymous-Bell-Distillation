# How much is an occasional address worth?

Fix $`n`$ unencoded Bell pairs, independent phase flips of probability $`1/8`$ and independent unflagged replacements by $`I/2`$ of probability $`1/5`$ on Bob. Each batch has a fresh uniform permutation $`\pi`$ of his slots. A helper sees only that permutation and sends one of $`K`$ possible messages before processing. The rule may be stochastic. The alphabet applies separately to every batch, with no feedback or pooling. Alice and Bob can use two-way LOCC across batches. Count every batch and take the many-batch limit at fixed size first, as in the [model](model.md).

Let $`Y_n(K)`$ be the optimal yield in ebits per supplied batch. The joint result with [Entanglement Matching Metadata](https://github.com/GoGoKo699/Entanglement-Matching-Metadata/blob/main/science/noisy.md) is

```math
\begin{aligned}
Y_n(1)&=\exp[-\Theta(n)],\\
Y_n(K)&=\Theta((K-1)/n),\qquad 2\le K\le n .
\end{aligned}
```

The constants are uniform in this range. At $`K=\lfloor\sqrt n\rfloor`$ a balanced bin of $`\pi(1)`$ gives only $`\exp[-\Theta(n)]`$, while occasional exact addresses attain order $`1/\sqrt n`$. The bin claim concerns membership in a fixed partition of one address. The general upper bound allows arbitrary functions of the entire permutation.

Here we prove the construction, the exponential bound on the unannounced state's partial transpose and the bin comparison. The companion proves the bound for arbitrary messages. The [ordered large-mean limit](rates.md) alone gives no such fixed-noise exponent.

## Keep the rare exact matches

Reserve one message for a miss. Name $`K-1`$ possible destinations of Alice's first partner, each with its own message. With probability $`(K-1)/n`$ the laboratories can keep a known noisy pair and discard everything else. The helper has no information about its errors.

In bit and phase label order $`00,01,10,11`$ the Bell probabilities are $`(15,3,1,1)/20`$. Bilateral Hadamards exchange bit and phase. Pair the resulting states, apply bilateral controlled NOT from the first to the second, measure the second in the computational basis and retain the first on agreement. This tests equality of bit labels and adds the phase labels modulo two. Thus

```math
P=(16/20)^2+(4/20)^2=17/25,\qquad
w=(113,15,5,3)/136 .
```

Hashing the accepted Bell diagonal pairs gives a rate per **identified** pair of

```math
r=\tfrac{P}{2}(1-H(w))=0.0443829081\ldots
```

Here $`H`$ is Shannon entropy in bits. Use [fixed quotas](recovery.md#from-successful-qubits-to-a-rate) slightly below the success frequencies and output a dummy target on shortage. The resulting lower bound is $`r(K-1)/n`$. It makes no optimality claim about the constant.

## Why eight slots suffice

First omit the phase flip. Write $`\mathcal D_\lambda`$ for the channel retaining its input with probability $`\lambda`$ and replacing it by $`I/2`$ otherwise. Hide its output uniformly among $`m-1`$ independent maximally mixed qubits. Keep the entire list. On a normalized Bell input the partial transpose on the reference, scaled by $`2^{m+1}`$, is

```math
I+\frac{\lambda}{m}\sum_{i=1}^m
  \boldsymbol{\sigma}_A\cdot\boldsymbol{\sigma}_i
=I+\frac{4\lambda}{m}\,\mathbf s_A\cdot\mathbf J .
```

The three Pauli matrices form $`\boldsymbol{\sigma}`$, and $`\mathbf J`$ is total output spin. Adding spin one half to spin $`l`$ gives eigenvalues $`2l`$ and $`-2(l+1)`$ for the interaction $`4\mathbf s_A\cdot\mathbf J`$, with only the first present at zero. The minimum of the displayed operator is therefore

```math
a_m(\lambda)=1-\lambda(m+2)/m .
```

At $`\lambda=4/5`$ this is zero for eight slots and $`-1/35`$ for seven. At $`\lambda=9/10`$ it is zero for eighteen. Nonnegativity means that composing the hidden channel with output transposition is completely positive, by the Choi test and full transposition. Consequently a product of such hidden channels produces a state with positive partial transpose (PPT) even on inputs entangled with each other and with a reference. Independent phase flips can be applied last on every output. They preserve PPT and the lower bound by a multiple of the identity.

## An exponential bound without a message

Write $`\tau_n`$ for the delivered state without a message and $`\nu_n=\|\tau_n^\Gamma\|_1`$ for its partial transpose norm. We show $`\nu_n\le 1+\exp[-\Omega(n)]`$. The following random decomposition is a proof device. Its labels are never disclosed.

1. Identical local noise commutes with shuffling. Start from the ideal shuffle. In [Alice's spin sector](model.md#local-spin-flags) $`j`$ the only entangled factor is a maximally entangled spin pair of dimension $`2j+1`$. Each multiplicity register is independent and maximally mixed. The weight is $`(2j+1)h_j/2^n`$. The binomial formula there and a fair-coin tail bound give exponentially small probability to $`j\gt n/100`$.
2. Represent Bob's spin by $`2j`$ symmetric qubits and fill the remaining positions with singlets **local to Bob**. This is [one copy of the spin representation](basis.md#the-coefficient-at-finite-size). A final uniform permutation randomizes its multiplicity exactly. Thus one may apply the local noise to this representative before that final permutation.
3. Condition only on which local singlets suffer at least one replacement. Each such pair becomes $`I/4`$, independent of everything else. Their count is binomial with $`(n-2j)/2`$ trials and probability $`9/25`$. At $`j\le n/100`$ the expected number of available mixed qubits is at least $`0.3528n`$. We need $`14j\le0.14n`$. A Chernoff bound makes a shortage exponentially unlikely.
4. Give each active qubit seven disjoint mixed companions and shuffle each group independently. The final uniform permutation absorbs these extra permutations exactly. The active noise is still unconditioned. The eight-slot calculation now gives PPT, including all spectator registers.

Even on a bad branch the partial transpose norm is at most $`2j+1\le n+1`$ by the reference spin dimension and local processing. Convexity proves the bound. For $`B`$ independent copies and target rank $`L`$, LOCC gives overlap at most $`\nu_n^B/L`$ since the transposed target is swap divided by $`L`$ and conjugating the transposed side's Kraus operators preserves trace. This also works for locally copied classical flags, whose blocks contribute their probability-weighted norms.

## A bin still leaves almost all the ambiguity

Suppose the message specifies $`\pi(1)\in S`$ with $`|S|=m`$. All $`2n`$ qubits remain available. A useful first bound comes from granting the laboratories the full preimage of $`S`$. Conditional on that set the two restricted permutations are independent and uniform. Convexity thus bounds the conditional transpose norm by $`\nu_m\nu_{n-m}`$. Balanced bins already give an exponentially small correction in $`\sqrt n`$ by this argument.

We can keep the exponent linear in $`n`$ by leaving the preimage hidden. The next argument is uniform as the minimum bin size tends to infinity, including $`m=n`$.

### Leave a reserve of mixed slots

Set the first pair aside. Its Bob address is uniform in $`S`$, with an independent uniform placement of the other $`n-1`$ outputs on the remaining sites. For these other outputs split the depolarization into a first shrinkage $`9/10`$ and a final shrinkage $`8/9`$. Apply phase flips last. Repeat the spin construction on the other pairs with $`j\le(n-1)/500`$ and groups of eighteen. Reserve $`R=\lfloor n/10\rfloor`$ mixed qubits before making those groups.

The first stage produces on average $`0.19(n-1-2j)`$ mixed qubits from local singlets. The total demand $`R+34j`$ is below the mean by a linear margin for large $`n`$. The spin tail and shortage again cost exponentially little, uniformly in the address. On each good branch the remaining system, excluding the reserve and first pair, is PPT **before** the final shrinkage. All group shuffles are absorbed by the uniform placement of the other outputs.

### The positive margin covers rare small intersections

Let $`U`$ contain the first partner and the reserve positions. Conditional on $`U`$ the partner is uniform among $`t=|U\cap S|`$ sites. The complement is placed uniformly and independently. Transpose on all of Alice. Let $`W_U`$ be the resulting operator with Alice's first qubit and the slots of $`U`$ replaced by normalized identities. It is positive with trace one. The actual transposed branch dominates $`a_t(4/5)W_U`$ by the hidden-channel calculation. The coefficient is nonnegative for $`t\ge8`$ and equals $`1/45`$ at nine.

Write $`p_t`$ for the intersection probabilities. Given $`t`$, the set $`U`$ is uniform subject to its two counts. Drawing the marked site first and then $`R`$ other positions gives

```math
\begin{aligned}
p_t&=\frac{\binom{m-1}{t-1}\binom{n-m}{R-t+1}}
                {\binom{n-1}{R}},\\
\frac{p_t}{p_{t+1}}&=
\frac{t(n-m-R+t)}{(m-t)(R-t+1)} .
\end{aligned}
```

For feasible $`t\le8`$ the next count is feasible for large $`m,n`$ and the ratio is uniformly $`O(1/m)`$. If a bad count is possible, $`\sum_{t\le7}p_t=O(p_9/m)`$.

A probability comparison alone would miss correlations with the other outputs. Couple each such $`U`$ to $`U'`$ at count nine by exchanging $`9-t`$ uniformly chosen sites of $`U\setminus S`$ with as many of $`S\setminus U`$. Symmetry gives the correct uniform law. The operators $`W_U,W_{U'}`$ differ by a permutation supported on a set $`T`$ of at most sixteen Bob slots. Put $`d=2^{|T|}`$ and $`Q=I_T/d\otimes\mathrm{Tr}_T W_U`$. Their complementary marginals agree. Then

```math
W_U\le d^2 Q,\qquad
W_{U'}\ge 9^{-|T|}Q,\qquad
W_U\le 36^{16}W_{U'} .
```

The first inequality follows by pinching in a basis of $`T`$ at cost $`d`$ and bounding each diagonal block by their sum. For the second, $`W_{U'}`$ has a positive preimage under the last depolarization on Bob, including the invariant mixed slots. Retain the term replacing all sites of $`T`$ and average the noise elsewhere.

After averaging the coupling, each potentially negative term is therefore bounded below by $`-1.4\cdot36^{16}p_t\,\mathbb E[W_U\mid t=9]`$, since $`a_t\ge-1.4`$ for positive $`t`$. The positive contribution $`p_9/45`$ times the same operator covers their sum for all sufficiently large $`m`$. Thus each good branch averaged over the hidden placements is PPT. On exceptions the reference dimension costs at most $`2n`$, including the first pair. The transpose norm is at most $`1+\exp[-\Omega(n)]`$ even conditioned on the bin. This asymptotic comparison gives no useful small-size cutoff.

## Why the exponential term is real

Ignore any advice. Both laboratories project onto the span of the two constant strings, retaining their coherence. The permutation fixes both strings. In the resulting unnormalized two-qubit matrix, the two aligned populations are $`0.9^n/2^n`$ each, the other two are $`0.1^n/2^n`$ each, and the corner coherence is $`0.6^n/2^n`$. Thus

```math
P_n=2^{1-n}(0.9^n+0.1^n),\qquad
F_n-\tfrac12=\frac{0.6^n-0.1^n}{2(0.9^n+0.1^n)} .
```

The partial transpose is negative on this projection for every finite size. The advantage is at least $`(5/24)(2/3)^n`$. After twirling, [recurrence and hashing](recovery.md#from-successful-qubits-to-a-rate) take at most $`O(n)`$ rounds with at least a quarter of the pairs retained per round in the frequency limit. Including $`P_n`$ gives $`\exp[-O(n)]`$ ebits per supplied batch. This proves the lower exponential order for no message and for bins. The optimal decay constants remain open.

[Finite checks](../verification/README.md) · [Scientific account](README.md)
