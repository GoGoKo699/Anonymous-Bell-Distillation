# Recovering a pair without recovering the matching

Fix $`0\lt q\lt1`$. For every finite $`\lambda\ge0`$ and sequence $`np_n\to\lambda`$, the two-way yield has strictly positive lower limit. We give a filter on a single supplied batch and specify the processing of its successes. The success probability depends on $`q,\lambda`$ and can be small.

## Keep two adjacent levels

Use the [local spin flags](model.md). For every level $`m`$ below the top of spin $`j`$, Alice has a successful outcome labeled by $`m`$ with Kraus operator

```math
V_{j,m}=\frac{|0\rangle\langle j,m|
                 +|1\rangle\langle j,m+1|}{\sqrt2}.
```

Each level occurs in at most two effects. Their sum is bounded by the identity, so the complement can be recorded as failure. Bob uses the same instrument on spin $`k`$. A spin-zero block always fails.

Exchange outcomes. Require both labels $`m`$ to agree, and keep a chosen range of

```math
x=2(j^2-m^2)/n,\quad y=2(k^2-m^2)/n,\quad
A=2q\sqrt{xy}/(1-q^2).
```

This uses classical data already obtained without resolving which of the two levels was occupied. The parties can now forget all labels except acceptance. The two retained qubits use the same phase convention as in [the coefficient formula](basis.md).

## What survives pooling

Let $`B=\lambda/2`$, $`r(t)=I_1(t)/I_0(t)`$, and $`g_d(t)=e^{-t}I_d(t)`$. Write $`P`$ for the correlated radial law $`L_0\,d\mu`$, integrating out the normal coordinate. Choose a region $`E`$ in the two squared radii with positive probability and zero boundary probability. The unnormalized accepted state tends entrywise to

```math
\frac{g_0(B)}4\int_E
\begin{pmatrix}
1&0&0&r(A)\\
0&r(B)&0&0\\
0&0&r(B)&0\\
r(A)&0&0&1
\end{pmatrix}dP .
\qquad (1)
```

Indeed, in [the count transition formula (1)](critical.md), the two matched populations have $`d=t=0`$ with initial weights one apart. The mismatched populations have $`d=0`$ and $`t=\pm1`$. The matched coherence has $`t=0`$ and $`|d|=1`$. Other coherences violate equality of the local shifts. The joint Kraus factor is $`1/2`$ in amplitude. The compact limit, vanishing edge strips and summable entry bounds used there apply to these same entries before transposition, including the bounded indicator of $`E`$. This also proves convergence for unbounded regions by cutting off large spins first.

The limiting acceptance and conditional Bell fidelity are consequently

```math
\begin{aligned}
s_E &=\tfrac12 [g_0(B)+g_1(B)]\,P(E),\\
F_E &=\frac{1+\mathbb E_P[r(A)\mid E]}{2(1+r(B))}.
\end{aligned}
\qquad (2)
```

The tilted angular density proportional to $`e^{t\cos\theta}`$ has mean cosine $`r(t)`$. The derivative of this mean is the variance of the cosine, strictly positive. In particular $`E=\{B+1\le A\le B+2\}`$ has positive mass by [density (11)](basis.md) and gives $`F_E>1/2`$. This is the same inequality $`A>B`$ that determines where the partial transpose contributes excess norm.

For example, at $`q=1/2`$ and $`\lambda=2`$ the simpler square $`1\le x,y\le4`$ works since $`A\ge4/3>B`$. Its limiting acceptance is about 0.049906 and its limiting fidelity is 0.602823. The [finite checks](../verification/README.md) include the factor of one quarter and compare with a direct raising-operator implementation.

## From successful qubits to a rate

Bilateral randomization by $`U\otimes\bar U`$ preserves overlap with $`|\Phi\rangle`$ and produces Bell probabilities $`(f,u,u,u)`$, $`u=(1-f)/3`$. For example, bilateral Pauli randomization removes Bell-basis coherences and the one-qubit Clifford group permutes the three error labels transitively.

Use [recurrence followed by hashing](../references/RELATED_WORK.md). Take two accepted pairs. Both parties apply a controlled NOT from their first qubit to the second and measure the second in the computational basis. If the two measured bits agree, keep the first pair and randomize again. In Bell labels, agreement tests equality of the bit errors and the retained phase error is the parity of the two phase errors. Thus

```math
\begin{aligned}
s_f&=(f+u)^2+4u^2,\quad f'=(f^2+u^2)/s_f,\\
f'-f&=\frac{(1-f)(4f-1)(2f-1)}{9s_f}.
\end{aligned}
```

The success probability $`s_f`$ is at least $`1/2`$ as a sum of two squared probabilities. While $`1/2\lt f\le0.9`$, the advantage over one half grows by a factor at least $`46/45`$. Starting at $`f\ge1/2+\delta`$, for $`0\lt\delta\le0.4`$, use at most

```math
R=\left\lceil\frac{\ln(0.4/\delta)}{\ln(46/45)}\right\rceil
```

rounds to reach fidelity at least 0.9. Hashing then supplies at least $`h_*=1-H_2(0.9)-0.1\log_2 3>0.37`$ ebits per remaining pair. Each round retains at least one quarter in the asymptotic frequency limit. For large enough $`n`$, take $`\delta=(F_E-1/2)/2`$ and use success at least $`s_E/2`$. This proves

```math
\liminf_{n\to\infty} D_n(q,p_n)
\ge (s_E/2)\,4^{-R}h_*>0 .
```

At fixed $`n`$ and fixed number of rounds, run independent batches and set quotas just below the expected success fractions at every step. The probability of a shortage tends to zero by the law of large numbers. On shortage supply a dummy output of the prescribed length. Taking the slack to zero justifies the stated rate with all attempted batches charged. The bound allows ideal local collective operations, storage, classical communication and known noise parameters. It does not bound circuit depth.

## The threshold including oscillating sequences

If $`np_n`$ is eventually bounded by $`L`$, locally add independent replacements to reach $`p=L/n`$ at large $`n`$. The preceding protocol then works uniformly. If $`np_n`$ is unbounded it has a subsequence tending to infinity, on which the [upper bound](critical.md) implies extinction. Conversely a sequence that fails to diverge has a bounded subsequence with positive yield bounded away from zero. Hence

```math
\begin{aligned}
\liminf_n D_n(q,p_n)>0&\Leftrightarrow np_n=O(1),\\
D_n(q,p_n)\to0&\Leftrightarrow np_n\to\infty.
\end{aligned}
```

The two statements allow oscillations. No conclusion of a single yield limit for every bounded sequence is needed.

[Read the small- and large-mean refinements](rates.md).
