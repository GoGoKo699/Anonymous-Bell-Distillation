# Distillable entanglement with no replacements

Let $`\rho`$ denote the reduced state of one batch at $`p=0`$, with the two spin flags retained. The rate is measured in ebits per batch. For each fixed $`n`$ take arbitrarily many independently shuffled batches first. For $`0\lt q\lt 1`$ the resulting two-way distillable entanglement satisfies

```math
\begin{aligned}
\lim_{n\to\infty} E_D(\rho)&=C(q),\\
C(q)&=\mathbb E\left[
\frac{A I_1(A)/I_0(A)-\ln I_0(A)}{\ln 2}
\right]\\
&=-\log_2(1-q^2)-I_{\mathrm{bits}}(|X|;|Y|).
\end{aligned}
\qquad (1)
```

The expectation uses the **correlated** law of [the Gaussian calculation](basis.md), with $`Y=qX+\sqrt{1-q^2}Z`$ for independent standard circular Gaussians $`X,Z`$. In particular $`A=2q|X||Y|/(1-q^2)`$ has density (11) there. The limit is strictly positive and finite.

## Exact rate at fixed size

In the [model expansion](model.md), $`K(r,s)=\delta_{rs}`$ at $`p=0`$. In each pair of spin flags $`j,k`$ the state is supported on the matched levels $`|m,m\rangle`$. Identify those levels with a single index for matrix calculations. In this representation the unnormalized block is

```math
\rho_{jk}(m+d,m)
=2^{-n}h_jh_k\sum_{h} q^h c_j(h)c_k(h).
\qquad (2)
```

The sum is over admissible degrees for the fixed input weight $`w=m+n/2`$ and output weight $`w+d`$. In particular $`a=(h+d)/2`$, $`b=(h-d)/2`$, $`r=w-b`$. The multiplicities enter because the copies of each spin ladder have been traced out.

Let $`\Delta`$ dephase Alice's weight within each flag pair. With logarithms in base two for entropies and relative entropies,

```math
E_D(\rho)=S(\Delta\rho)-S(\rho)
=D(\rho\Vert\Delta\rho).
\qquad (3)
```

Indeed both flags can be read and communicated without disturbing the levels. Within each normalized nonzero block the marginal on Bob is diagonal with the probabilities of the matched levels. The one-way hashing inequality of Devetak and Winter thus achieves the difference of entropies in that block. It is nonnegative by dephasing. At fixed $`n`$ there are finitely many flag pairs. Sorting many independent batches by the observed pair and using their asymptotic frequencies attains the average block rate, with arbitrarily small slack to cover atypical counts. The flag entropies cancel in the difference in (3).

For the converse $`\Delta\rho`$ is separable and the relative entropy identity follows by tracing against its diagonal logarithm. Zero diagonal entries have zero rows and columns by positivity. For an LOCC protocol on $`t`$ batches, test the output against its target maximally entangled state of Schmidt rank $`R`$. If the success probability on the actual input is $`1-\epsilon`$, the probability on the separable comparison input is at most $`1/R`$, by the product-state overlap bound and convexity. Data processing and additivity on tensor powers give

```math
tD(\rho\Vert\Delta\rho)
\ge (1-\epsilon)\log_2 R-H_2(\epsilon),
```

where $`H_2`$ is binary entropy. This proves (3) even for two-way protocols. The dephasing in this argument supplies the comparison state. Measuring the exact weight before hashing would erase the coherence.

For numerical evaluation (3) is the sum of $`\mathrm{Tr} f(\rho_{jk})-\mathrm{Tr} f(\Delta\rho_{jk})`$ over unnormalized blocks, with $`f(t)=t_+\log_2 t_+`$, $`t_+=\max(t,0)`$, and $`f(0)=0`$. Also the trace norm of the partial transpose at $`p=0`$ is the sum of the absolute entries in (2). Each pair of distinct matched levels yields two eigenvalues equal to plus and minus the modulus of the corresponding coherence, and the diagonal entries stay nonnegative. The transposed pair has total weight $`2w+d`$, so its parity is the parity of $`d`$. This accounts for both zero-replacement calculations in [finite.py](../verification/finite.py).

## A dimension-independent second moment

Work on the matched support, where the diagonal reference $`\sigma`$ of [basis (4)](basis.md) is positive. Given a set of degrees $`\mathcal H`$, retain just those terms of (2) and call the resulting Hermitian matrix $`U`$. Put $`w'=w+d`$. Then

```math
\begin{aligned}
\|\sigma^{-1/4} U\sigma^{-1/4}\|_2^2
&=2^{-n}\sum_{w,w'}\sqrt{D_wD_{w'}}
\sum_{h\in\mathcal H(w,w')}q^{2h}\\
&\le \sum_{h\in\mathcal H}(h+1)q^{2h}.
\end{aligned}
\qquad (4)
```

Here $`\|\cdot\|_2`$ is Hilbert–Schmidt norm and $`\mathcal H(w,w')`$ restricts the chosen degrees to admissible ones. Squaring each entry produces a weight $`2^{-n}h_jh_k\sqrt{D_wD_{w'}}`$ times the squared sum of coefficients in (2). Summing over $`j,k`$ kills all cross terms by [basis (1)](basis.md). At degree $`h`$ there are $`h+1`$ possible shifts, and for each shift Cauchy–Schwarz gives $`\sum_w\sqrt{D_wD_{w+d}}\le 2^n`$ with zero extension. This proves (4). For all degrees the bound is $`Q=(1-q^2)^{-2}`$. For degrees above $`H`$ it tends to zero uniformly in $`n`$.

### Removing rare spin outcomes

Keep flags $`j,k\le M\sqrt n`$ and let $`P`$ project onto the remaining flags. Write $`t=\mathrm{Tr}P\rho`$, $`t_0=\mathrm{Tr}P\sigma`$. The spin marginals agree for $`\rho`$ and $`\sigma`$ because the local qubits are maximally mixed. On either side $`\mathbb E[j(j+1)]=3n/4`$ by expanding the square of total spin in that state. Markov's inequality and the union bound give $`t\le 3/(2M^2)`$.

If $`t>0`$, normalize these restrictions to $`\eta=P\rho P/t`$ and $`\omega=P\sigma P/t_0`$. The discarded contribution to (3) is

```math
\begin{aligned}
tD(\eta\Vert\Delta\eta)
&\le tD(\eta\Vert\omega)\\
&\le t\log_2(\|\omega^{-1/4}\eta\omega^{-1/4}\|_2^2)\\
&\le t\log_2(Q/t^2).
\end{aligned}
\qquad (5)
```

The first inequality drops $`D(\Delta\eta\Vert\omega)\ge 0`$ using diagonality of $`\omega`$. For the second, use an eigenbasis of $`\eta`$ with nonzero eigenvalues $`p_i`$ and put $`V=\omega^{-1/2}`$ on the restricted space. Jensen's inequality for the logarithm, first in each spectral measure of $`V`$ and then with probabilities $`p_i`$, gives

```math
\begin{aligned}
D(\eta\Vert\omega)
&\le\sum_i p_i\log_2(p_i V_{ii}^2)\\
&\le\log_2\sum_i p_i^2 V_{ii}^2
\le\log_2\mathrm{Tr}(\eta V\eta V).
\end{aligned}
```

The last inequality adds nonnegative off-diagonal terms. The last line of (5) follows from (4) since the normalization costs $`t_0/t^2\le 1/t^2`$ in squared norm. At $`t=0`$ the contribution is zero. The upper bound vanishes uniformly as $`M\to\infty`$, independently of the growing number of levels.

## Entropy on compact spin sets

From here until the final step restrict all matrices to the kept flags without renormalizing. Introduce a scalar weight on every matched block,

```math
\begin{aligned}
\tau_{jk}&=2^{-n}h_jh_k/D_{\lfloor n/2\rfloor},\\
\gamma_n(m)&=\tau_{jk}/\sigma_{jk,m}
=D_w/D_{\lfloor n/2\rfloor},\\
\gamma(z)&=e^{-z^2/2},\qquad z=2m/\sqrt n .
\end{aligned}
```

By [basis (6)](basis.md), $`\gamma_n=\gamma(z)+o(1)`$ uniformly, bounded below by a positive constant depending only on $`M`$ for all large $`n`$. Also $`\mathrm{Tr}\tau\le1`$. For a block matrix $`V`$ write $`\mathrm{Tr}_\tau V=\mathrm{Tr}(\tau V)`$ and $`\|V\|_{2,\tau}^2=\mathrm{Tr}_\tau V^* V`$. Put $`R=\rho/\tau`$ and $`R^{(H)}=\rho^{(H)}/\tau`$, dividing by the scalar of each block. Superscript $`(H)`$ retains degrees through $`H`$. The kept contribution to (3) is exactly

```math
\mathrm{Tr}_\tau f(R)-
\mathrm{Tr}_\tau f(\Delta R).
\qquad (6)
```

The terms involving $`\log_2\tau_{jk}`$ cancel because diagonal projection preserves each block trace. By comparing the two weights entry by entry in (4),

```math
\|R-R^{(H)}\|_{2,\tau}^2
\le c_M\sum_{h>H}(h+1)q^{2h}.
\qquad (7)
```

In fact each squared entry of the unscaled difference is multiplied by $`1/\tau_{jk}`$ instead of $`1/\sqrt{\sigma_{jk,m}\sigma_{jk,m+d}}`$. Their ratio is bounded by $`1/\inf\gamma_n`$. The same estimate with the sum over all degrees bounds the second moments of both matrices. Diagonal projection can only reduce these norms.

### Why a finite band suffices

For Hermitian matrices $`U,V`$ with these scalar block weights and bounded second moments, closeness in $`\|\cdot\|_{2,\tau}`$ implies closeness of their weighted traces of $`f`$, uniformly in dimension. Indeed for any $`\epsilon>0`$ choose a Lipschitz function $`g`$ satisfying

```math
|f(t)-g(t)|\le \epsilon(1+t^2)
\quad\text{for all real }t.
```

This follows by cutting off the continuous function $`f(t)/(1+t^2)`$ at large magnitude, approximating it uniformly by a compactly supported piecewise linear function, and multiplying back by $`1+t^2`$. The error in each trace is at most $`\epsilon(1+\|U\|_{2,\tau}^2)`$ or its counterpart for $`V`$. For $`g`$, order the eigenvalues within each block. The Hoffman–Wielandt inequality and Cauchy–Schwarz bound the trace difference by $`\mathrm{Lip}(g)\|U-V\|_{2,\tau}`$. The same argument for real functions on any measure of mass at most one uses ordinary Cauchy–Schwarz.

Thus (7) permits replacing both matrices in (6) by their finite-degree versions with an error tending to zero as $`H\to\infty`$ uniformly for large $`n`$ at fixed $`M`$. The finite sums need not be positive. The continuous extension of $`f`$ to negative arguments was chosen for exactly this step.

### Trace limit at fixed degree

Use $`x,y,z,\mu,\nu,\mathcal C_M,L^{(H)}`$ from [the basis calculation](basis.md). For each shift $`|d|\le H`$ with admissible endpoints, (2) and the compact coefficient limit give uniformly

```math
R^{(H)}_{jk}(m+d,m)
=\gamma(z)^{-1} L_d^{(H)}(x,y)+o(1).
\qquad (8)
```

Every fixed degree admitting that shift is combinatorially possible for central weights once $`n`$ is large. The other entries vanish. At fixed $`M,H`$ the number and magnitude of nonzero entries per row are bounded uniformly. The row sum bound therefore gives a common compact spectral interval.

For every continuous real function $`g`$ on an interval containing those spectra and the bounded limiting functions, the limit is

```math
\lim_{n\to\infty}\mathrm{Tr}_\tau g(R^{(H)})
=\int_{\mathcal C_M}\gamma(z)
\int g\left(\frac{L^{(H)}}{\gamma(z)}\right)d\nu\,d\mu.
\qquad (9)
```

For $`\Delta R^{(H)}`$ replace $`L^{(H)}`$ by $`L_0^{(H)}`$. To prove (9), first take $`g(t)=t^v`$ with a fixed nonnegative integer $`v`$. A diagonal entry of this power sums over paths with $`v`$ shifts of size at most $`H`$ and total shift zero. Outside the first and last $`vH`$ levels all such paths are admissible. The omitted endpoints have vanishing $`\tau`$ mass by [basis (7) and the endpoint estimate](basis.md), and the diagonal entries are uniformly bounded. Along each path the scaled coordinates change by $`o(1)`$ uniformly, so (8) can be evaluated at its initial level throughout. The sum over paths is precisely the constant Fourier coefficient of $`(L^{(H)}/\gamma)^v`$. For the diagonal matrix only zero steps survive. Finally $`\tau_{jk}=\gamma_n(m)\sigma_{jk,m}`$, so the reference measure convergence proves (9) for powers, including the constant. Uniform polynomial approximation on the common bounded interval proves the claim for continuous $`g`$.

## Removing the cutoffs and evaluating the limit

Apply (9) to $`f`$ in both terms of (6). At fixed $`M`$, [basis (9)](basis.md) gives convergence of $`L^{(H)}/\gamma`$ to $`L/\gamma`$ in squared mean with respect to $`\gamma\,d\mu\,d\nu`$ on $`\mathcal C_M`$, since $`1/\gamma`$ is bounded there. Angular averaging is a contraction in that norm, so the same holds for the zero Fourier coefficients. The scalar continuity estimate above passes these limits through $`f`$. Together with the uniform approximation (7), this proves that the kept contribution has a limit at fixed $`M`$. In that limit

```math
\gamma f(L/\gamma)=L\log_2 L-L\log_2\gamma .
```

The second term cancels after angular integration against its counterpart for $`L_0`$. Hence the limit on the kept flags equals

```math
\int_{\mathcal C_M}
\left[\int L\log_2 L\,d\nu-L_0\log_2 L_0\right]d\mu.
\qquad (10)
```

Both logarithmic terms are absolutely integrable on the full domain by the second moment of $`L`$, Jensen's inequality for $`L_0^2`$, and $`|f(t)|\le c(1+t^2)`$. Thus dominated convergence in (10) and the uniform discarded bound (5) permit $`M\to\infty`$. This order of approximation first fixes the spin cutoff, controls the degree error uniformly in size, then uses the fixed-degree limit.

Under the correlated law the conditional angular density relative to $`\nu`$ is $`L/L_0=e^{A\cos\theta}/I_0(A)`$. Its mean cosine is $`I_1(A)/I_0(A)`$. Consequently (10) on the full domain is its average relative entropy from uniformity, the first expression for $`C(q)`$ in (1). It is strictly positive because $`A>0`$ almost surely and the conditional density is then nonconstant.

The first integral in (10) over the full domain is the mutual information of the two complex Gaussians. In (8) of [the basis calculation](basis.md) the mean of the exponent under the correlated law vanishes since $`\mathbb E x=\mathbb E y=1`$ and $`\mathbb E\mathrm{Re}(X\bar Y)=q`$. This gives $`-\log_2(1-q^2)`$. The second integral is the mutual information of their radii, because $`L_0`$ is their joint likelihood ratio relative to independent radii with the same marginals. This proves the last equality of (1).
