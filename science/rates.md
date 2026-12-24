# What happens at the ends of the crossover?

The [filter](recovery.md) gives a positive yield at each fixed finite mean. It does not optimize that yield. Two limits can nevertheless be determined sharply.

## Vanishing expected replacements

If $`np_n\to0`$, then $`D_n(q,p_n)\to C(q)`$, the [dephasing value](entropy.md). Simply multiplying a small trace-distance error by the growing Hilbert space's logarithmic dimension would require an extra assumption. We can instead charge the uncertainty in an integer.

Let $`J`$ count replacements, with binomial law of mean $`np`$. This is a mathematical decomposition of the state. The parties never receive $`J`$. Apply the same local spin processing in every component and give both parties copies of both spin flags. For the resulting registers, coherent information is Bob's entropy minus the joint entropy. Concavity of Bob's entropy and the entropy upper bound for a mixture on the joint system imply

```math
I_{\mathrm{c}}(\rho)\ge
\sum_t \Pr(J=t) I_{\mathrm{c}}(\rho_t)-H(J).
```

Here $`\rho_t`$ is the processed state conditional on $`J=t`$. At $`t=0`$ the coherent information is exactly $`D_n(q,0)`$. In every component the opposite local phase rotations leave the state invariant, as do permutations on either side after shuffling. In each flag pair Bob's marginal is therefore diagonal in weight. Dephasing both weights can only increase joint entropy while keeping his entropy fixed. In the resulting classical distribution the weight difference lies in $`[-t,t]`$. The flags are shared, so Alice's conditional entropy given Bob's data is at most $`\log_2(2t+1)`$. Thus $`I_{\mathrm{c}}(\rho_t)\ge-\log_2(2t+1)`$.

Define $`G(u)=(1+u)\log_2(1+u)-u\log_2 u`$, with $`G(0)=0`$. Comparing the count distribution with a geometric law of the same mean by nonnegative relative entropy gives $`H(J)\le G(np)`$. Hashing on the processed state, Jensen's inequality and monotonicity give

```math
\begin{aligned}
D_n(q,p)&\le D_n(q,0),\\
D_n(q,p)&\ge(1-p)^n D_n(q,0)\\
&\quad-G(np)-\log_2(1+2np).
\end{aligned}
```

Both error terms vanish with the mean. This proves the endpoint without an accessible error flag.

## Many replacements after the large-batch limit

Put $`D_-(\lambda)=\liminf_n D_n(q,\lambda/n)`$ and define $`D_+`$ with limsup. Only $`n\ge\lambda`$ matters. With natural logarithms,

```math
\lim_{\lambda\to\infty}
\frac{\ln D_\pm(\lambda)}{\lambda}
=-\frac{1/q-1}{2}.
\qquad (1)
```

The many-batch limit precedes the large-size limit. **Only then** do we send the fixed mean to infinity. Equation (1) gives no uniform exponential estimate along arbitrary growing means at finite size.

Let $`B=\lambda/2`$, $`\alpha=1/q-1`$, and $`c=(1-q^2)/(2q^{3/2})`$. From the fixed-order [modified Bessel expansions](https://dlmf.nist.gov/10.40) in (10.40.1) and (10.40.2), [density (11)](basis.md) and [the filter ratio](recovery.md) obey, as $`t\to\infty`$,

```math
\begin{aligned}
g_q^{\mathrm{rad}}(t)&\sim c e^{-\alpha t},\\
g_0(t)&=e^{-t}I_0(t)\sim(2\pi t)^{-1/2},\\
r(t)&=1-\frac1{2t}-\frac1{8t^2}+O(t^{-3}).
\end{aligned}
```

Here $`g_q^{\mathrm{rad}}`$ denotes the density of $`A`$, distinguished from the integer-indexed shift probabilities. For the last line take the quotient of the expansions for orders one and zero.

For the upper bound, the excess of the norm in [the critical theorem](critical.md) over one is

```math
\int_0^\infty g_q^{\mathrm{rad}}(B+s)
\left[\frac{g_0(B)}{g_0(B+s)}-1\right]ds.
```

The derivative in $`s`$ of the ratio equals the ratio times $`1-r(B+s)`$. For $`B\ge1`$ the ratio is bounded by a constant times $`\sqrt{1+s/B}`$. Its derivative is therefore at most a constant times $`1/B`$. At each fixed $`s`$, the bracket multiplied by $`B`$ tends to $`s/2`$, by integration of the derivative. After rescaling by $`B e^{\alpha B}`$ the integrand is dominated by a constant times $`s e^{-\alpha s}`$. Dominated convergence and the logarithm at one give

```math
D_+(\lambda)\le U_q(\lambda)
\sim \frac{c e^{-\alpha B}}{2\alpha^2 B\ln 2}.
```

For the lower bound use the window $`B+1\le A\le B+2`$. Its mass is of order $`e^{-\alpha B}`$. Equation (2) of [the recovery protocol](recovery.md) gives success of order $`B^{-1/2}e^{-\alpha B}`$. Uniformly for $`1\le s\le2`$, the ratio expansion gives

```math
r(B+s)-r(B)=s/(2B^2)+O(B^{-3}).
```

Thus fidelity exceeds one half by at least a constant times $`B^{-2}`$. The stated recurrence needs at most $`O(\ln B)`$ rounds and loses at most a polynomial factor in the guaranteed rate. This sandwiches $`D_-`$ and $`D_+`$ at the same exponential order and proves (1). It leaves the polynomial factors and exact optimal yield at fixed positive mean open.

[Return to the results and reading guide](README.md).
