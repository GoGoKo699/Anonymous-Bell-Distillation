# The partial transpose in the critical window

Assume $`np_n\to\lambda\in[0,\infty)`$. Write $`B=\lambda/2`$ and $`g_d(t)=e^{-t}I_d(t)`$ for integer $`d`$. Expectations below use the **correlated** radial distribution $`L_0\,d\mu`$ of the [basis calculation](basis.md). In particular $`A=2q\sqrt{xy}/(1-q^2)`$ is random.

**Theorem.** The limiting logarithmic negativity in bits is

```math
\begin{aligned}
\lim_{n\to\infty}\log_2(\|\rho_n^\Gamma\|_1)
 &= U_q(\lambda),\\
U_q(\lambda)
 &=\log_2\mathbb E\max\left\{1,\frac{g_0(B)}{g_0(A)}\right\}.
\end{aligned}
```

Logarithmic negativity upper bounds two-way distillable entanglement by [Vidal and Werner, Proposition 7](../references/RELATED_WORK.md). The logarithm comes **after** averaging trace norms. Below we derive the limit and identify exactly which part of the distribution contributes excess above one.

## First resolve changes of count

Fix the degree and displacement cutoffs of [the model](model.md). If $`r=n/2+O(\sqrt n)`$ at fixed degree $`h`$, the displacement $`s-r`$ is the difference of independent binomials with trial numbers $`N-r,r`$ and probability $`p_n/2`$. Their means both tend to $`\lambda/4`$. Their characteristic functions converge uniformly on the circle to those of independent Poisson variables, by expanding the logarithm of each factor with total remainder $`O(np_n^2)`$. This holds uniformly on compact scaled weight ranges. Fourier inversion gives

```math
K(r,r+t)\longrightarrow
\int e^{B(\cos\theta-1)} e^{-it\theta}\,d\nu
=g_t(B)
```

for every fixed integer $`t`$, using the same limit for the reverse transition. These numbers are nonnegative and sum to one. A factor of two here matters because a replacement can leave the bit unchanged.

Let $`w=r+b`$ be Alice's initial weight. At fixed spin flags the untransposed element goes from $`(w,w+t)`$ to $`(w+d,w+t+d)`$. With $`h\le H`$ its value summed over all degrees at shift $`d`$ is asymptotically

```math
\frac{2^{-n} h_j h_k}{D_w}
\left[g_t(B)L_d^{(H)}(x,y)+o(1)\right].
\qquad (1)
```

Indeed each coefficient product is $`c_j(a,b,r)c_k(a,b,r+t)`$. Apply the compact limit (2) of [the basis calculation](basis.md) and $`D_{w+t}/D_w\to1`$. The local coordinates are $`x=2(j^2-m^2)/n`$, $`y=2(k^2-m^2)/n`$ with $`m=w-n/2`$. Bounded shifts of these weights give the same limit. Formula (1) holds uniformly when all required levels exist on the compact set. We account for missing levels below.

## Two ladders for the transpose

Transposition on Bob takes that element to a transition from $`(w,w+t+d)`$ to $`(w+d,w+t)`$. It preserves their sum $`T=2w+t+d`$. In each block of total weight $`T`$, measure the Alice weight relative to $`T/2`$. The column and row now have coordinates

```math
u=w-T/2,\qquad v=w+d-T/2.
```

Thus $`d=v-u`$ and $`t=-u-v`$. Both indices are integers for even $`T`$ and half-odd integers for odd $`T`$. The multipliers are even in each of $`t,d`$. After fixing $`|t|\le R`$ and $`h\le H`$ the indices have magnitude at most $`(H+R)/2`$.

Anchor (1) at $`w_0=\lfloor T/2\rfloor`$, which differs from $`w`$ by a bounded amount. Each parity supplies **one** block per $`w_0`$. Its prefactor is the reference mass (4) of the basis calculation. A bounded number of missing end levels contributes vanishing mass. To see this even when the anchor lies just outside a ladder, anchor the affected entry at an actual weight on that ladder. For the other ladder the weight differs by a bounded shift. Under each corresponding weight marginal the end strip has vanishing mass by the conditional spin tail in (5)–(7). More explicitly, summing the multiplicities on either side at its valid weight gives its binomial dimension, and the ratio of the two dimensions tends uniformly to one. Cauchy–Schwarz or the bounded compact coefficients then removes the strip. This also handles the unmatched extreme value of $`T`$.

Finite matrix trace norms are continuous and bounded by the sum of absolute entries. Hence the compact sum of norms tends to the integral under $`\mu`$ of the norms of the two finite matrices with entries $`g_{u+v}(B)L_{u-v}^{(H)}`$ restricted to $`|u+v|\le R`$. There is no additional factor of one half.

To remove cutoffs, first control large spins on the finite side by the model's rank bound. On the limit side all entries are absolutely summable after integration. Indeed the two parity lattices together give a bijection from pairs of indices to integer pairs $`(u-v,u+v)`$. Sum over their second coordinate using $`\sum_t g_t(B)=1`$, then apply (10) of the basis calculation. The same argument bounds the integrated error from the omitted degrees by $`\sum_{h>H}(h+1)q^h`$, and the omitted displacements have a summable probability tail. The corresponding finite-size errors vanish uniformly by the model estimates. This proves convergence of the **sum of block trace norms**, including atypical flags.

## Diagonalizing the sign by reflection

After absorbing $`L_0`$ into the measure, combine the two lattices on $`\tfrac12\mathbb Z`$ with zero between parities. Within each parity the limiting matrix has entries

```math
\frac{I_{u-v}(A)I_{u+v}(B)}{I_0(A)e^B}.
\qquad (2)
```

In the orthonormal basis $`e^{2iu\theta}`$ for the circle with uniform probability measure, the numerator is the integral operator with kernel

```math
\begin{aligned}
&\exp[A\cos(\theta+\phi)+B\cos(\theta-\phi)]\\
&=\exp[(A+B)\cos\theta\cos\phi\\
&\qquad+(B-A)\sin\theta\sin\phi].
\end{aligned}
```

Expansion in Fourier coefficients gives the entries in (2). For $`B\ge A`$ expansion of the second expression in powers of its two terms is a sum of positive rank-one kernels. It converges in trace norm as the products of powers of sine and cosine have norm at most one and the scalar coefficients sum to a finite number. The numerator is positive with trace $`I_0(A)e^B`$.

When $`A>B`$, reflecting columns by $`v\mapsto-v`$ interchanges the two parameters. This unitary transformation preserves singular values and reduces the norm calculation to the positive case. The norm of (2) is therefore $`g_0(B)/g_0(A)`$. It exceeds one because $`g_0`$ strictly decreases, as follows by integrating $`e^{-t(1-\cos\theta)}`$. This proves the theorem.

**Parity check.** Write $`P_\pm(t)=(1\pm e^{-2t})/2`$. The traces are $`P_\pm(B)`$, and each norm is the combined norm times $`P_\pm(\max(A,B))`$, by summing even and odd Bessel coefficients. At finite size the traces are $`[1\pm(1-p)^n]/2`$, because parity counts the number of unequal bits modulo two. Omitting the odd lattice would even miss part of the trace.

## Consequence for diverging noise counts

For fixed $`A`$ the norm tends to one as $`\lambda\to\infty`$. It is bounded by $`1/g_0(A)`$, integrable by (10) since $`L_0/g_0(A)=\sum_d L_d`$. Hence $`U_q(\lambda)\to0`$.

Additional independent replacement noise on Bob commutes with the shuffle. For $`p'\ge p`$ and $`p\lt1`$ use further replacement probability $`(p'-p)/(1-p)`$. Thus if $`np_n\to\infty`$, comparison to every fixed $`\lambda/n`$ bounds the upper limit of the yield by $`U_q(\lambda)`$. Sending $`\lambda`$ to infinity proves extinction. No approximation uniform in growing $`\lambda`$ is needed.

[Continue to the matching recovery protocol](recovery.md).
