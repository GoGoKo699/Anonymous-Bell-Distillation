# Spin coefficients and the limiting Gaussian measure

This note proves the finite matrix formula and two convergence results used in [the entropy calculation](entropy.md) and the partial transpose calculation. The first result concerns bounded shifts of the spin ladders at fixed degree. The second sums the limiting degrees in an integrated norm.

## The coefficient at finite size

In the notation of the [model](model.md), the input string has weight $`w=r+b`$, the output has weight $`w+d`$, and $`h=a+b`$, $`d=a-b`$, $`N=n-h`$. Write

```math
\begin{aligned}
M_{ab}(w)&=D_w\binom{w}{b}\binom{n-w}{a},\\
\mathbf F_{ab}(w)&=\sqrt{M_{ab}(w)}\,F_{ab,r}.
\end{aligned}
```

The bold matrix is an indicator matrix. Normalize the spin ladder so that the raising operator has positive entries. In spin $`j=n/2-l`$, the normalized matrix $`F_{ab,r}`$ sends the level $`m=w-n/2`$ to $`m+d`$ with real coefficient $`c_j(a,b,r)`$, acting as the identity on the multiplicity space. This follows from permutation invariance and the weight shift. Set the coefficient to zero if either level is outside the ladder. Otherwise the formula is

```math
\begin{aligned}
P_l&=\sum_{u=0}^{\min(l,a,b)}(-1)^u\binom lu
  \binom{w-l}{b-u}\binom{n-w-l}{a-u},\\
c_j(a,b,r)&=\frac{P_l}{\sqrt{M_{ab}(w)}}
\sqrt{\frac{\binom{n-2l}{w-l}}{\binom{n-2l}{w+d-l}}}.
\end{aligned}
```

We use zero for a binomial coefficient with lower index out of range. For $`d\ge 0`$ the function `_ladders` in [finite.py](../verification/finite.py) multiplies this coefficient by the spin multiplicity $`h_j`$. Negative shifts follow by transposition.

To prove it, extract the coefficient of $`\alpha^a\beta^b`$ on the input weight space from the tensor power of

```math
G=\begin{pmatrix}1&\beta\\ \alpha&1\end{pmatrix}.
```

The result is exactly $`\mathbf F_{ab}(w)`$. For a single copy of the spin ladder take $`l`$ disjoint normalized singlets and the symmetric subspace of the remaining $`n-2l`$ sites. The collective raising operator annihilates the singlets and raises the symmetric ladder with the chosen signs. Each singlet contributes $`\det G=1-\alpha\beta`$. For a fixed input on the remaining sites there are $`w-l`$ ones and $`n-w-l`$ zeros. After taking $`(-\alpha\beta)^u`$ from the singlets, choose $`b-u`$ ones and $`a-u`$ zeros to flip. This gives the two final binomials of $`P_l`$. Summing over inputs and dividing by the square roots of both symmetric weight dimensions gives the displayed square root ratio. Permutation invariance gives the same answer on every copy.

For fixed input and output weights only one triple $`(a,b,r)`$ is possible at each admissible degree $`h`$. Abbreviate its coefficient by $`c_j(h)`$ when these weights are fixed. The matrices at different degrees have disjoint entries, so their Hilbert–Schmidt inner products give

```math
\sum_j h_j c_j(h)c_j(h')=\delta_{hh'}.
\qquad (1)
```

## Compact convergence on a ladder

Fix $`a,b`$ and a finite $`M`$. Uniformly on $`|m|,|m+d|\le j\le M\sqrt n`$, set $`x=2(j^2-m^2)/n`$. Then

```math
\begin{aligned}
\sqrt{D_w}\, c_j(a,b,r)&=f_{ab}(x)+o(1),\\
f_{ab}(x)&=\sqrt{a!b!}\sum_{u=0}^{\min(a,b)}
\frac{(-1)^u x^{h/2-u}}{u!(a-u)!(b-u)!}.
\end{aligned}
\qquad (2)
```

The power with exponent zero equals one also at the origin. For any fixed finite collection of bounded integer shifts of $`w`$, the same conclusion holds with the **original** $`D_w`$ and $`x`$ as long as the shifted endpoints are admissible.

For the proof, let $`J_+`$ flip a single zero to one, summed over sites, and let $`J_-=J_+^*`$. On input weight $`w`$,

```math
\frac{J_+^aJ_-^b}{a!b!}
=\sum_{u=0}^{\min(a,b)}\binom{w-b+u}{u}
\mathbf F_{a-u,b-u}(w).
\qquad (3)
```

The factorials remove orderings within each set of flips. A pair of strings with $`b-u`$ net lowerings has $`w-b+u`$ common ones. Exactly $`u`$ of those were lowered and then restored.

Put $`R=n/2`$. At each intermediate level $`m+O(1)`$, the squared ladder factor divided by $`R`$ is $`x+O_M(n^{-1/2})`$ for the fixed degree. For example the raising factor squared is $`(j-m)(j+m+1)`$ at level $`m`$. If the path ever leaves the ladder, $`x=O_M(n^{-1/2})`$ and the nonconstant monomial under consideration tends uniformly to zero. Thus the left side of (3) divided by $`R^{h/2}`$ has coefficient $`x^{h/2}/(a!b!)+o(1)`$, including near the ends.

On the right, the binomial divided by $`R^u`$ tends uniformly to $`1/u!`$. The term $`u=0`$ has coefficient one in front of the rescaled indicator, so induction on degree solves the limiting triangular system with a uniform error tending to zero. The inverse of convolution by $`1/u!`$ along the common decrement of both indices is convolution by $`(-1)^u/u!`$, since $`e^t e^{-t}=1`$. Finally

```math
M_{ab}(w)/D_w=R^h(1+o(1))/(a!b!).
```

This proves (2). A bounded shift changes $`x`$ by $`O_M(n^{-1/2})`$, and the corresponding binomial ratio tends uniformly to one by consecutive ratios. Continuity of each fixed $`f_{ab}`$ on a compact interval proves the shifted version.

## Reference measure and ladder endpoints

Use the state with $`q=p=0`$ as a reference after dropping multiplicities. Its only occupied levels have the same weight on both sides. Their probabilities are

```math
\sigma_{jk,m}=2^{-n}\frac{h_j h_k}{D_w},
\qquad |m|\le \min(j,k).
\qquad (4)
```

Indeed the hidden permutation makes the two strings conditionally independent and uniform given their common weight. Summing spin multiplicities at fixed weight gives $`D_w`$. Consequently $`w`$ is binomial with success probability one half, and $`j,k`$ are conditionally independent. Telescoping the multiplicities yields, for an admissible spin $`J\ge |m|`$,

```math
\Pr_\sigma(j\ge J\mid m)
=\binom n{n/2-J}/D_w.
```

Define

```math
x=\frac{2(j^2-m^2)}n,\quad
y=\frac{2(k^2-m^2)}n,\quad z=\frac{2m}{\sqrt n}.
```

Under (4) these variables converge jointly to the probability measure

```math
d\mu=e^{-x-y}\,dx\,dy\,
\frac{e^{-z^2/2}}{\sqrt{2\pi}}\,dz,
\qquad x,y\ge 0,\quad z\in\mathbb R.
\qquad (5)
```

To see this, Stirling's formula gives uniformly for $`|m|\le M\sqrt n`$

```math
\frac{D_w}{D_{\lfloor n/2\rfloor}}
=e^{-z^2/2}(1+o(1)).
\qquad (6)
```

For any fixed $`t\ge 0`$, round $`\sqrt{m^2+nt/2}`$ up to an admissible spin. This changes the scaled squared difference by $`o(1)`$ on that compact set. Applying (6) to the numerator and denominator in the conditional survival probability gives $`e^{-t}+o(1)`$ there. The two conditional probabilities multiply. The binomial central limit theorem for $`z`$ and tightness of its tails now give (5) by testing joint rectangles.

Thus sums with weights (4) converge for every bounded test function of $`(x,y,z)`$ continuous outside a $`\mu`$-null set. In particular the cutoff $`j,k\le M\sqrt n`$ becomes

```math
\mathcal C_M=\{\max(x,y)/2+z^2/4\le M^2\}.
\qquad (7)
```

Within this cutoff any fixed number of levels at either ladder end has vanishing reference mass. For example $`j-|m|\le c`$ implies $`x\le 4Mc/\sqrt n`$ and the limit has no atom at zero. The same holds for $`k`$. This proves that requiring any fixed finite list of bounded shifts of the common weight to be valid on their respective ladders changes the limit by zero. If a shifted weight is used to anchor the common sum instead, reindex by that weight and use the consecutive ratios in (6). One can also take a separate sum for each of $`T=2w`$ and $`T=2w+1`$ with coefficients anchored at the integer $`w`$. Each parity then has the full unit mesh in $`w`$. Shifting its scaled center from $`w`$ to $`T/2`$ leaves continuous limiting coordinates unchanged up to $`o(1)`$ on compact sets.

## Angular expansion and control of all degrees

Fix $`0\lt q\lt 1`$. Under the reference law take independent standard circular complex Gaussians $`X,Y`$ of density $`\pi^{-1}e^{-|X|^2}`$ on each plane. Then $`x=|X|^2`$, $`y=|Y|^2`$ have the first two marginals of (5), and $`\theta=\arg X-\arg Y`$ is independent and uniform modulo $`2\pi`$. The independent normal variable $`z`$ in (5) plays no role in this calculation. Denote uniform angle measure by $`d\nu=d\theta/(2\pi)`$.

Change the law by taking $`Y=qX+\sqrt{1-q^2}Z`$ with $`Z`$ an independent standard circular Gaussian. Dividing the conditional density of $`Y`$ by its marginal gives the likelihood ratio

```math
\begin{aligned}
A&=\frac{2q\sqrt{xy}}{1-q^2},\\
L(x,y,\theta)&=\frac{1}{1-q^2}
\exp\left(-\frac{q^2(x+y)}{1-q^2}+A\cos\theta\right).
\end{aligned}
\qquad (8)
```

It has squared norm $`(1-q^2)^{-2}`$ in $`L^2(\mu\times\nu)`$. Indeed the quadratic form in the density for the second moment has diagonal entries $`(1+q^2)/(1-q^2)`$ and off-diagonal entries $`-2q/(1-q^2)`$. It is positive definite of determinant one, so its normalized complex Gaussian integral is one.

Define the degree cutoff

```math
L^{(H)}=\sum_{a+b\le H} q^{a+b}
 f_{ab}(x) f_{ab}(y)e^{i(a-b)\theta}.
```

The sum is real by swapping $`a,b`$. The exact integrated error is

```math
\|L-L^{(H)}\|_{L^2(\mu\times\nu)}^2
=\sum_{h>H}(h+1)q^{2h}.
\qquad (9)
```

For a proof, define the complex Hermite polynomials by

```math
e^{\alpha\xi+\beta\bar\xi-\alpha\beta}
=\sum_{a,b\ge 0} H_{ab}(\xi)\frac{\alpha^a\beta^b}{a!b!}.
```

Expansion shows $`H_{ab}(\xi)/\sqrt{a!b!}=e^{id\arg\xi} f_{ab}(|\xi|^2)`$. These normalized polynomials are orthonormal for a standard circular Gaussian. Indeed, multiply the generating function by the one with $`(\alpha,\beta,\xi)`$ replaced by $`(\alpha',\beta',\bar\xi)`$ and average. The result is $`e^{\alpha\alpha'+\beta\beta'}`$ by the Gaussian exponential moment. Differentiation under the integral is valid by Gaussian domination on bounded parameter sets. In particular

```math
\int_0^\infty |f_{ab}(x)|^2e^{-x}\,dx=1.
```

Under the changed law the conditional expectation of the generating function at $`Y`$ given $`X`$ is the generating function at $`X`$ with parameters $`q\alpha,q\beta`$. Therefore each orthonormal product

```math
\frac{H_{ab}(X)\overline{H_{ab}(Y)}}{a!b!}
=f_{ab}(x)f_{ab}(y)e^{id\theta}
```

has inner product $`q^{a+b}`$ with $`L`$ under the reference law. Subtracting the squared projection norms from $`(1-q^2)^{-2}=\sum_{h\ge0}(h+1)q^{2h}`$ proves (9) without requiring a pointwise expansion.

For integer $`d`$ write $`L_d=\int L e^{-id\theta}\,d\nu`$ and likewise for the truncated sum. With $`I_d(A)=\int e^{A\cos\theta}e^{-id\theta}\,d\nu`$, the modified Bessel function of the first kind, we have

```math
\begin{aligned}
L_d(x,y)&=\frac{e^{-q^2(x+y)/(1-q^2)}}{1-q^2}I_d(A),\\
\sum_{d\in\mathbb Z}\int |L_d-L_d^{(H)}|\,d\mu
&\le \sum_{h>H}(h+1)q^h.
\end{aligned}
\qquad (10)
```

In fact each product of radial factors has absolute integral at most one by independence and Cauchy–Schwarz. Hence the sums grouped by $`d`$ converge absolutely in the indicated integrated norm. Their individual limits agree with the Fourier coefficients of (8) by (9). This bound controls summation over all displacements even when pointwise convergence at a prescribed angle would be insufficient.

## The law of the angular parameter

Under the correlated law the radial measure is $`L_0\,d\mu`$ with the independent $`z`$ coordinate integrated out. In particular the density of $`A`$ for $`A>0`$ is

```math
g_q(A)=\frac{1-q^2}{q^2}A\,K_0(A/q)I_0(A).
\qquad (11)
```

Here $`K_0(v)=\tfrac12\int_{-\infty}^{\infty} e^{-v\cosh t}\,dt`$ is the modified Bessel function of the second kind. To verify (11), put $`x=u e^t,\ y=u e^{-t}`$. The Jacobian is $`2u`$, the exponential in $`L_0 e^{-x-y}`$ is $`e^{-2u\cosh t/(1-q^2)}`$, and $`u=(1-q^2)A/(2q)`$. Integrating in $`t`$ gives (11). Its integral is one because (8) is a likelihood ratio.
