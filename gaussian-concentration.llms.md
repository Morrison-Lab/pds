# Concentration matrices of Gaussian vectors

Code

- [Show All Code](javascript:void(0))

- [Hide All Code](javascript:void(0))

- 

  ------------------------------------------------------------------------

- [View Source](javascript:void(0))

Published

Last modified: 2027-01-01 10:23:19 (PST)

# 1 Conditional precision and coprecision

> **NOTE:**
>
> **Definition 1 (Conditional precision)**
>
> Let $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{X}}\vphantom{X}}$ be a [Gaussian vector](multivariate-gaussian.llms.md#def-mvn) with two or more entries, and let $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{X}}\vphantom{X}}_{-i}$ be $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{X}}\vphantom{X}}$ without its $i$th entry. The **conditional precision** of $X_i$ given $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{X}}\vphantom{X}}_{-i} = \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}_{-i}$ is the [precision](variance-covariance.llms.md#def-precision) computed from the [conditional variance](variance-covariance.llms.md#def-cond-variance) of $X_i$ given $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{X}}\vphantom{X}}_{-i} = \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}_{-i}$:
>
> $$\kappa\mathopen{}\left(X_i \mid\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{X}}\vphantom{X}}_{-i} = \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}_{-i}\right)\mathclose{}
> \stackrel{\text{def}}{=}{\mathopen{}\left({{\operatorname{Var}\mathopen{}\left(X_i \mid\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{X}}\vphantom{X}}_{-i} = \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}_{-i}\right)\mathclose{}}}\right)\mathclose{}}^{-1}.
> \tag{1}$$

> **NOTE:**
>
> **Example 1 (The conditional precision of one element of a bivariate Gaussian vector)**
>
> Let $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{X}}\vphantom{X}}= {(X_1, X_2)}^{\top} \sim \operatorname{N}_2\mathopen{}\left(\mathbf{0}, \begin{pmatrix}1 & \rho \\ \rho & 1\end{pmatrix}\right)\mathclose{}$ with $\mathopen{}\left|\rho\right|\mathclose{} < 1$. By [Example: The conditional distribution of one entry of a bivariate Gaussian vector](multivariate-gaussian.llms.md#exm-mvn-conditional), $X_1$ given $X_2 = x_2$ has [variance](variance-covariance.llms.md#def-variance) $1 - \rho^2$, so the [conditional precision](#def-conditional-precision) of $X_1$ given $X_2 = x_2$ is
>
> $$\frac{1}{1 - \rho^2}.$$

> **NOTE:**
>
> **Definition 2 (Coprecision)** Let $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{X}}\vphantom{X}}$ be a $p \times 1$ [multivariate Gaussian](multivariate-gaussian.llms.md#def-mvn) vector with $p \ge 2$, let $i \ne j$, and let $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{X}}\vphantom{X}}_{-ij}$ be $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{X}}\vphantom{X}}$ without its $i$th and $j$th elements. The **coprecision** of $X_i$ and $X_j$ given $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{X}}\vphantom{X}}_{-ij} = \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}_{-ij}$ is defined through their [conditional covariance](covariance.llms.md#def-cond-cov) and their [conditional variances](variance-covariance.llms.md#def-cond-variance) as
>
> $$\frac{-{{\operatorname{Cov}\mathopen{}\left(X_i, X_j \mid\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{X}}\vphantom{X}}_{-ij} = \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}_{-ij}\right)\mathclose{}}}}
> {{{\operatorname{Var}\mathopen{}\left(X_i \mid\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{X}}\vphantom{X}}_{-ij} = \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}_{-ij}\right)\mathclose{}}}{{\operatorname{Var}\mathopen{}\left(X_j \mid\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{X}}\vphantom{X}}_{-ij} = \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}_{-ij}\right)\mathclose{}}}
> - \mathopen{}\left({{\operatorname{Cov}\mathopen{}\left(X_i, X_j \mid\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{X}}\vphantom{X}}_{-ij} = \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}_{-ij}\right)\mathclose{}}}\right)\mathclose{}^2}.$$

> **NOTE:**
>
> **Example 2 (The coprecision of a bivariate Gaussian vector)**
>
> Let $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{X}}\vphantom{X}}= {(X_1, X_2)}^{\top} \sim \operatorname{N}_2\mathopen{}\left(\mathbf{0}, \begin{pmatrix}1 & \rho \\ \rho & 1\end{pmatrix}\right)\mathclose{}$ with $\mathopen{}\left|\rho\right|\mathclose{} < 1$. With no other entries to condition on, the [conditional variances](variance-covariance.llms.md#def-cond-variance) of $X_1$ and $X_2$ are both 1 and their [conditional covariance](covariance.llms.md#def-cond-cov) is $\rho$, so the [coprecision](#def-coprecision) of $X_1$ and $X_2$ is
>
> $$\frac{-\rho}{1 \cdot 1 - \rho^2}
> = \frac{-\rho}{1 - \rho^2}.$$

# 2 The concentration matrix as an inverse

> **NOTE:**
>
> **Theorem 1 (A Gaussian vector’s concentration matrix is the inverse of its variance parameter)** If $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{X}}\vphantom{X}}$ has the [multivariate normal distribution](multivariate-gaussian.llms.md#def-mvn) $\operatorname{N}_p\mathopen{}\left(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{\mu}}\vphantom{\mu}}, \mathbf{\Sigma}\right)\mathclose{}$, then the [concentration matrix](covariance-matrix.llms.md#def-precision-matrix) of $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{X}}\vphantom{X}}$ is the [inverse](https://morrison-lab.github.io/lads/linear-algebra-special-matrices.html#def-matrix-inverse) of $\mathbf{\Sigma}$:
>
> $$\mathbf{K}(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{X}}\vphantom{X}}) = {\mathopen{}\left(\mathbf{\Sigma}\right)\mathclose{}}^{-1}.
> \tag{2}$$

> **NOTE:**
>
> *Proof*. By [Theorem: The mean and variance of the multivariate normal distribution](multivariate-gaussian.llms.md#thm-mvn-moments), the [variance matrix](covariance-matrix.llms.md#def-cov-vec-x) of $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{X}}\vphantom{X}}$ is ${\operatorname{Var}\mathopen{}\left(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{X}}\vphantom{X}}\right)\mathclose{}} = \mathbf{\Sigma}$, which [is positive definite](https://morrison-lab.github.io/lads/linear-algebra-definite-matrices.html#def-positive-definite) by [Definition: Multivariate normal distribution (multivariate Gaussian distribution)](multivariate-gaussian.llms.md#def-mvn). So by the [definition of the concentration matrix](covariance-matrix.llms.md#def-precision-matrix), $\mathbf{K}(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{X}}\vphantom{X}}) = {\mathopen{}\left({\operatorname{Var}\mathopen{}\left(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{X}}\vphantom{X}}\right)\mathclose{}}\right)\mathclose{}}^{-1} = {\mathopen{}\left(\mathbf{\Sigma}\right)\mathclose{}}^{-1}$.

> **NOTE:**
>
> **Example 3 (The concentration matrix of a bivariate Gaussian vector)**
>
> Let $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{X}}\vphantom{X}}= {(X_1, X_2)}^{\top} \sim \operatorname{N}_2\mathopen{}\left(\mathbf{0}, \begin{pmatrix}1 & \rho \\ \rho & 1\end{pmatrix}\right)\mathclose{}$ with $\mathopen{}\left|\rho\right|\mathclose{} < 1$. By [Theorem 1](#thm-precision-matrix-inverse), the [concentration matrix](covariance-matrix.llms.md#def-precision-matrix) of $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{X}}\vphantom{X}}$ is the [inverse](https://morrison-lab.github.io/lads/linear-algebra-special-matrices.html#def-matrix-inverse) of $\begin{pmatrix}1 & \rho \\ \rho & 1\end{pmatrix}$, which [an example on the variance page](covariance-matrix.llms.md#exm-precision-matrix) computes:
>
> $$\mathbf{K}(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{X}}\vphantom{X}}) = \frac{1}{1 - \rho^2} \begin{pmatrix}1 & -\rho \\ -\rho & 1\end{pmatrix}.
> \tag{3}$$

> **NOTE:**
>
> **Theorem 2 (A Gaussian vector’s concentration matrix holds its conditional precisions and coprecisions)**
>
> Let $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{X}}\vphantom{X}}$ be a [Gaussian vector](multivariate-gaussian.llms.md#def-mvn) with two or more entries, and let $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{X}}\vphantom{X}}_{-i}$ be $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{X}}\vphantom{X}}$ without its $i$th entry. Then the $i$th [diagonal entry](https://morrison-lab.github.io/lads/linear-algebra-matrices.html#def-diagonal-entry) of the [concentration matrix](covariance-matrix.llms.md#def-precision-matrix) $\mathbf{K}(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{X}}\vphantom{X}})$ is the [conditional precision](#def-conditional-precision) of $X_i$ given $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{X}}\vphantom{X}}_{-i}$:
>
> $$\mathbf{K}(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{X}}\vphantom{X}})_{ii} = \kappa\mathopen{}\left(X_i \mid\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{X}}\vphantom{X}}_{-i} = \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}_{-i}\right)\mathclose{}
> \tag{4}$$
>
> For $i \ne j$, let $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{X}}\vphantom{X}}_{-ij}$ be $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{X}}\vphantom{X}}$ without its $i$th and $j$th entries. Let $v_i$ and $v_j$ be the [conditional variances](variance-covariance.llms.md#def-cond-variance) of $X_i$ and $X_j$ given $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{X}}\vphantom{X}}_{-ij}$, and let $c$ be their [conditional covariance](covariance.llms.md#def-cond-cov):
>
> $$\begin{aligned}
> v_i &\stackrel{\text{def}}{=}{{\operatorname{Var}\mathopen{}\left(X_i \mid\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{X}}\vphantom{X}}_{-ij} = \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}_{-ij}\right)\mathclose{}}}
> \\ v_j &\stackrel{\text{def}}{=}{{\operatorname{Var}\mathopen{}\left(X_j \mid\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{X}}\vphantom{X}}_{-ij} = \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}_{-ij}\right)\mathclose{}}}
> \\ c &\stackrel{\text{def}}{=}{{\operatorname{Cov}\mathopen{}\left(X_i, X_j \mid\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{X}}\vphantom{X}}_{-ij} = \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}_{-ij}\right)\mathclose{}}}
> \end{aligned}
> \tag{5}$$
>
> If $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{X}}\vphantom{X}}$ has only two entries, $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{X}}\vphantom{X}}_{-ij}$ is empty, and $v_i$, $v_j$, and $c$ are the [variances](variance-covariance.llms.md#def-variance) and the [covariance](covariance.llms.md#def-cov) of $X_i$ and $X_j$.
>
> Then the $(i, j)$ entry of the concentration matrix is the [coprecision](#def-coprecision) of $X_i$ and $X_j$ given $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{X}}\vphantom{X}}_{-ij}$:
>
> $$\mathbf{K}(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{X}}\vphantom{X}})_{ij} = \frac{-c}{v_i v_j - c^2}
> \tag{6}$$
>
> [Equation 4](#eq-precision-matrix-diagonal) and [Equation 6](#eq-precision-matrix-off-diagonal) hold for every value $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}$ of $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{X}}\vphantom{X}}$.

> **NOTE:**
>
> *Proof*. Let $\mathbf{\Sigma}$ be the [variance matrix](covariance-matrix.llms.md#def-cov-vec-x) of $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{X}}\vphantom{X}}$, and let $p$ be the number of entries of $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{X}}\vphantom{X}}$. The [concentration matrix](covariance-matrix.llms.md#def-precision-matrix) is $\mathbf{K}(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{X}}\vphantom{X}}) = {\mathopen{}\left(\mathbf{\Sigma}\right)\mathclose{}}^{-1}$, as [Theorem 1](#thm-precision-matrix-inverse) shows. Put the entries of $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{X}}\vphantom{X}}$ in a new order. Then the [rows](https://morrison-lab.github.io/lads/linear-algebra-matrices.html#def-matrix-row) and the [columns](https://morrison-lab.github.io/lads/linear-algebra-matrices.html#def-matrix-column) in $\mathbf{\Sigma}$ and in its [inverse](https://morrison-lab.github.io/lads/linear-algebra-special-matrices.html#def-matrix-inverse) have the same new order. So any chosen entries of $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{X}}\vphantom{X}}$ can be taken as the last ones.
>
> **The entries off the diagonal.** Take $X_i$ and $X_j$ as the last two entries. Their variance matrix given $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{X}}\vphantom{X}}_{-ij} = \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}_{-ij}$ is:
>
> $$\mathbf{S} = \begin{pmatrix}v_i & c \\ c & v_j\end{pmatrix}
> \tag{7}$$
>
> If $p = 2$, $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{X}}\vphantom{X}}_{-ij}$ is empty, so $\mathbf{S}$ is the variance matrix of $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{X}}\vphantom{X}}$ itself. Then ${\mathopen{}\left(\mathbf{S}\right)\mathclose{}}^{-1}$ is all of $\mathbf{K}(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{X}}\vphantom{X}})$. If $p > 2$, cut $\mathbf{\Sigma}$ into [blocks](https://morrison-lab.github.io/lads/linear-algebra-cholesky.html#def-block-matrix) with the first $p - 2$ entries in the first block. Then $\mathbf{S}$ is the [Schur complement](https://morrison-lab.github.io/lads/linear-algebra-cholesky.html#def-schur-complement) of the first block, as [Theorem: A block of a multivariate Gaussian vector is multivariate Gaussian given the other block](multivariate-gaussian.llms.md#thm-mvn-conditional) shows. The last block of the [inverse of a block matrix](https://morrison-lab.github.io/lads/linear-algebra-cholesky.html#thm-block-inverse) is the inverse of this Schur complement. In both cases, ${\mathopen{}\left(\mathbf{S}\right)\mathclose{}}^{-1}$ is the last $2 \times 2$ block of $\mathbf{K}(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{X}}\vphantom{X}})$:
>
> $$\begin{aligned}
> \mathbf{K}(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{X}}\vphantom{X}})_{ij}
> &= \mathopen{}\left({\mathopen{}\left(\mathbf{S}\right)\mathclose{}}^{-1}\right)\mathclose{}_{12}
> && \text{(last block)}
> \\&= \frac{-c}{v_i v_j - c^2}
> && \text{(inverse of a } 2 \times 2 \text{ matrix)}
> \end{aligned}
> \tag{8}$$
>
> **The entries on the diagonal.** Take $X_i$ alone as the last entry, and cut $\mathbf{\Sigma}$ into blocks with the first $p - 1$ entries in the first block. [Theorem: A block of a multivariate Gaussian vector is multivariate Gaussian given the other block](multivariate-gaussian.llms.md#thm-mvn-conditional) and the inverse of a block matrix show again that the last block of $\mathbf{K}(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{X}}\vphantom{X}})$ is the inverse of the Schur complement. The Schur complement now has one entry, the [conditional variance](variance-covariance.llms.md#def-cond-variance) of $X_i$:
>
> $$\begin{aligned}
> \mathbf{K}(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{X}}\vphantom{X}})_{ii}
> &= {\mathopen{}\left({{\operatorname{Var}\mathopen{}\left(X_i \mid\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{X}}\vphantom{X}}_{-i} = \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}_{-i}\right)\mathclose{}}}\right)\mathclose{}}^{-1}
> && \text{(last block)}
> \\&= \kappa\mathopen{}\left(X_i \mid\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{X}}\vphantom{X}}_{-i} = \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}_{-i}\right)\mathclose{}
> && \text{(conditional precision)}
> \end{aligned}
> \tag{9}$$

> **NOTE:**
>
> **Example 4 (The entries of a bivariate Gaussian concentration matrix)**
>
> Let $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{X}}\vphantom{X}}= {(X_1, X_2)}^{\top} \sim \operatorname{N}_2\mathopen{}\left(\mathbf{0}, \begin{pmatrix}1 & \rho \\ \rho & 1\end{pmatrix}\right)\mathclose{}$ with $\mathopen{}\left|\rho\right|\mathclose{} < 1$. By [Example 3](#exm-precision-matrix-inverse), the [concentration matrix](covariance-matrix.llms.md#def-precision-matrix) of $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{X}}\vphantom{X}}$ has [diagonal entries](https://morrison-lab.github.io/lads/linear-algebra-matrix-multiplication.html#def-diagonal-entry) $1 / (1 - \rho^2)$ and [off-diagonal entries](https://morrison-lab.github.io/lads/linear-algebra-matrix-multiplication.html#def-off-diagonal-entry) $-\rho / (1 - \rho^2)$. These match [Theorem 2](#thm-precision-matrix-entries): by [Example 1](#exm-conditional-precision), the [conditional precision](#def-conditional-precision) of each element given the other is $1 / (1 - \rho^2)$, and by [Example 2](#exm-coprecision), the [coprecision](#def-coprecision) of $X_1$ and $X_2$ is $-\rho / (1 - \rho^2)$.

# 3 The density without a matrix inverse

> **NOTE:**
>
> **Theorem 3 (The concentration matrix gives the multivariate Gaussian density without a matrix inverse)** If $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{X}}\vphantom{X}}$ has the [multivariate Gaussian distribution](multivariate-gaussian.llms.md#def-mvn) $\operatorname{N}_p\mathopen{}\left(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{\mu}}\vphantom{\mu}}, \mathbf{\Sigma}\right)\mathclose{}$, and $\mathbf{K}(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{X}}\vphantom{X}})$, or $\mathbf{K}$ for short, is its [concentration matrix](covariance-matrix.llms.md#def-precision-matrix), then $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{X}}\vphantom{X}}$ has [joint density](joint-conditional.llms.md#def-joint-pdf):
>
> $$\mathbb{p}(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{X}}\vphantom{X}}= \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}) =
> \frac{{\det\mathopen{}\left(\mathbf{K}\right)\mathclose{}}^{1/2}}{(2\pi)^{p/2}}
> \text{e}^{-\frac{1}{2} {{\mathopen{}\left(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}} - \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{\mu}}\vphantom{\mu}}\right)\mathclose{}}}^{\top} \mathbf{K} {\mathopen{}\left(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}} - \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{\mu}}\vphantom{\mu}}\right)\mathclose{}}},
> \quad \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}\in \mathbb{R}^p.
> \tag{10}$$

> **NOTE:**
>
> *Proof*. By [Theorem 1](#thm-precision-matrix-inverse), $\mathbf{K}= {\mathopen{}\left(\mathbf{\Sigma}\right)\mathclose{}}^{-1}$, so ${\det\mathopen{}\left(\mathbf{K}\right)\mathclose{}} = 1 / {\det\mathopen{}\left(\mathbf{\Sigma}\right)\mathclose{}}$ (the [determinant](https://morrison-lab.github.io/lads/linear-algebra-determinants.html#def-determinant) of an [inverse](https://morrison-lab.github.io/lads/linear-algebra-special-matrices.html#def-matrix-inverse) is the [reciprocal](https://morrison-lab.github.io/mcs/chapters/sets.html#def-reciprocal) of the determinant). Substituting both into the [joint density](joint-conditional.llms.md#def-joint-pdf) of [Corollary: The multivariate normal density decreases with Mahalanobis distance](multivariate-gaussian.llms.md#cor-mvn-mahalanobis), with the [Mahalanobis distance](https://morrison-lab.github.io/lads/linear-algebra-mahalanobis.html#def-mahalanobis) written out:
>
> $$\begin{aligned}
> &\mathbb{p}(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{X}}\vphantom{X}}= \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}) \\
> &= \frac{1}{(2\pi)^{p/2} {\det\mathopen{}\left(\mathbf{\Sigma}\right)\mathclose{}}^{1/2}}
> \text{e}^{-\frac{1}{2} {{\mathopen{}\left(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}} - \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{\mu}}\vphantom{\mu}}\right)\mathclose{}}}^{\top} {\mathopen{}\left(\mathbf{\Sigma}\right)\mathclose{}}^{-1} {\mathopen{}\left(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}} - \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{\mu}}\vphantom{\mu}}\right)\mathclose{}}}
> && \text{(multivariate Gaussian density)} \\
> &= \frac{{\det\mathopen{}\left(\mathbf{K}\right)\mathclose{}}^{1/2}}{(2\pi)^{p/2}}
> \text{e}^{-\frac{1}{2} {{\mathopen{}\left(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}} - \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{\mu}}\vphantom{\mu}}\right)\mathclose{}}}^{\top} \mathbf{K} {\mathopen{}\left(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}} - \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{\mu}}\vphantom{\mu}}\right)\mathclose{}}}
> && \text{(substitute } \mathbf{K}\text{)}
> \end{aligned}
> \tag{11}$$

> **NOTE:**
>
> **Example 5 (A bivariate Gaussian density from its concentration matrix)** Take the [Gaussian](multivariate-gaussian.llms.md#def-mvn) vector $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{X}}\vphantom{X}}\sim \operatorname{N}_2\mathopen{}\left(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{0}}\vphantom{0}}, \mathbf{\Sigma}\right)\mathclose{}$ of [Example: A bivariate Gaussian density](multivariate-gaussian.llms.md#exm-mvn-bivariate), with $\mathbf{\Sigma} = \begin{pmatrix}1 & 0.8 \\ 0.8 & 1\end{pmatrix}$. By [Example 3](#exm-precision-matrix-inverse) with $\rho = 0.8$, its [concentration matrix](covariance-matrix.llms.md#def-precision-matrix) is
>
> $$\mathbf{K}= \frac{1}{0.36} \begin{pmatrix}1 & -0.8 \\ -0.8 & 1\end{pmatrix},
> \tag{12}$$
>
> so ${\det\mathopen{}\left(\mathbf{K}\right)\mathclose{}} = (1 - 0.8^2) / 0.36^2 = 1 / 0.36$. At $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}= {(1, 1)}^{\top}$, the [quadratic form](https://morrison-lab.github.io/lads/linear-algebra-special-matrices.html#def-quadratic-form) is
>
> $$\begin{aligned}
> {\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}}^{\top} \mathbf{K} \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}
> &= \frac{1}{0.36} (1 - 0.8 - 0.8 + 1)
> && \text{(multiply out)} \\
> &= \frac{0.4}{0.36} = \frac{10}{9}
> && \text{(simplify)}
> \end{aligned}
> \tag{13}$$
>
> so by [Theorem 3](#thm-mvn-density-precision) the [density](random-variables.llms.md#def-pdf) there is
>
> $$\begin{aligned}
> {\mathbb{p}\mathopen{}\left(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}\right)\mathclose{}}
> &= \frac{(1 / 0.36)^{1/2}}{2\pi} \text{e}^{-\frac{1}{2} \cdot\frac{10}{9}}
> && \text{(substitute into the concentration-matrix form)} \\
> &= \frac{1}{0.6 \cdot 2\pi} \text{e}^{-\frac{5}{9}}
> && \text{(simplify)}
> \end{aligned}
> \tag{14}$$
>
> which is about 0.152. At $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}= \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{0}}\vphantom{0}}$ the [exponent](https://morrison-lab.github.io/mds/algebra-basics.html#def-power-exponent) is $0$, and the density is $1 / (0.6 \cdot 2\pi)$, the peak value that [Example: A bivariate Gaussian density](multivariate-gaussian.llms.md#exm-mvn-bivariate) found from $\mathbf{\Sigma}$. Written with the concentration matrix, the density needs no [matrix inverse](https://morrison-lab.github.io/lads/linear-algebra-special-matrices.html#def-matrix-inverse), because $\mathbf{K}$ appears in the density as it is.
>
> [Figure 1](#fig-mvn-density-precision) draws this density in two ways. [Figure 1 (a)](#fig-mvn-density-precision-contour) marks $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}= \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{0}}\vphantom{0}}$ and $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}= {(1, 1)}^{\top}$ on contours of this density. [Figure 1 (b)](#fig-mvn-density-precision-surface) shows the density as a surface, with $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}= \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{0}}\vphantom{0}}$ and $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}= {(1, 1)}^{\top}$ marked on it too, and its facets colored by height on the same scale as the contours.
>
> > **NOTE:**
> >
> > Show code
> >
> > ``` downlit
> > mdp_grid_values <- seq(-3, 3, length.out = 121)
> > mdp_density_grid <-
> >   tidyr::expand_grid(x1 = mdp_grid_values, x2 = mdp_grid_values) |>
> >   dplyr::mutate(
> >     quad_form = (x1^2 - 1.6 * x1 * x2 + x2^2) / 0.36,
> >     exponent = -quad_form / 2,
> >     density = exp(exponent) / (0.6 * 2 * pi)
> >   )
> > mdp_points_used <- dplyr::tribble(
> >   ~x1, ~x2,
> >   0, 0,
> >   1, 1
> > )
> > # one palette for both panels, so a color means the same height in each
> > mdp_palette <- grDevices::hcl.colors(100, "viridis")
> > mdp_contour_range <- range(mdp_density_grid$density)
> >
> > mdp_density_grid |>
> >   ggplot2::ggplot() +
> >   ggplot2::aes(x = x1, y = x2) +
> >   ggplot2::geom_contour(
> >     mapping = ggplot2::aes(z = density, colour = ggplot2::after_stat(level))
> >   ) +
> >   ggplot2::geom_point(data = mdp_points_used, size = 3, color = "#D55E00") +
> >   ggplot2::scale_colour_gradientn(
> >     colours = mdp_palette, limits = mdp_contour_range,
> >     name = NULL, n.breaks = 3
> >   ) +
> >   ggplot2::coord_equal() +
> >   ggplot2::theme(legend.position = "bottom")
> > ```
> >
> > [![Elliptical contours stretched along a rising diagonal, colored from dark purple at low density to yellow at the peak, with one point marked at the center and another at (1, 1).](gaussian-concentration_files/figure-html/mvn-density-precision-contour-plot-1.png)](gaussian-concentration_files/figure-html/mvn-density-precision-contour-plot-1.png "Figure 1 (a): Contours colored by density, with both marks")
> >
> > \(a\) Contours colored by [density](random-variables.llms.md#def-pdf), with both marks
> >
> > Show code
> >
> > ``` downlit
> > mdp_x2_count <- length(mdp_grid_values)
> > mdp_axis_names <- names(mdp_density_grid)
> > # expand_grid() varies x2 fastest, so each matrix row holds one x1 value
> > mdp_density_matrix <- matrix(
> >   mdp_density_grid$density, ncol = mdp_x2_count, byrow = TRUE
> > )
> > mdp_kept <- seq(1, mdp_x2_count, by = 3)
> > mdp_axis <- mdp_grid_values[mdp_kept]
> > mdp_heights <- mdp_density_matrix[mdp_kept, mdp_kept]
> > mdp_height_name <- mdp_axis_names[mdp_axis_names == "density"]
> > # each facet's height is the mean of its four corners
> > mdp_rows <- nrow(mdp_heights)
> > mdp_cols <- ncol(mdp_heights)
> > mdp_facet_heights <- (
> >   mdp_heights[-1, -1] + mdp_heights[-1, -mdp_cols] +
> >     mdp_heights[-mdp_rows, -1] + mdp_heights[-mdp_rows, -mdp_cols]
> > ) / 4
> > mdp_breaks <- seq(
> >   mdp_contour_range[[1]], mdp_contour_range[[2]],
> >   length.out = 101
> > )
> > mdp_facet_bins <- cut(
> >   mdp_facet_heights,
> >   breaks = mdp_breaks, include.lowest = TRUE, labels = FALSE
> > )
> > mdp_facet_colors <- mdp_palette[mdp_facet_bins]
> > mdp_view <- persp(
> >   mdp_axis, mdp_axis, mdp_heights,
> >   theta = -45, phi = 25,
> >   col = mdp_facet_colors, border = NA,
> >   xlab = mdp_axis_names[[1]], ylab = mdp_axis_names[[2]],
> >   zlab = mdp_height_name,
> >   ticktype = "detailed"
> > )
> > # the two points of the contour panel, at their density heights
> > mdp_marked <-
> >   mdp_points_used |>
> >   dplyr::mutate(
> >     quad_form = (x1^2 - 1.6 * x1 * x2 + x2^2) / 0.36,
> >     exponent = -quad_form / 2,
> >     density = exp(exponent) / (0.6 * 2 * pi)
> >   )
> > mdp_marked_screen <- grDevices::trans3d(
> >   mdp_marked$x1, mdp_marked$x2, mdp_marked$density, mdp_view
> > )
> > graphics::points(mdp_marked_screen, pch = 19, cex = 1.5, col = "#D55E00")
> > ```
> >
> > [![Surface plot of the density: a single bell-shaped peak of height about 0.265 at the center, stretched along the rising diagonal, colored from dark purple on the low flanks to yellow at the peak. Two points are marked on the surface: one at the peak, above (0, 0), and one lower on its flank, above (1, 1).](gaussian-concentration_files/figure-html/mvn-density-precision-surface-plot-1.png)](gaussian-concentration_files/figure-html/mvn-density-precision-surface-plot-1.png "Figure 1 (b): Surface")
> >
> > \(b\) Surface
> >
> > Figure 1: Contours and surface of the [density](random-variables.llms.md#def-pdf)

> **NOTE:**
>
> **Corollary 1 (The Gaussian density in terms of the precision)**
>
> If $X$ has the [Gaussian distribution](random-variables.llms.md#def-normal) ${\operatorname{N}\mathopen{}\left(\mu, \sigma^2\right)\mathclose{}}$, and $\kappa= 1 / \sigma^2$, then $\kappa$ is the [precision](variance-covariance.llms.md#def-precision) of $X$, and $X$ has [density](random-variables.llms.md#def-pdf):
>
> $$\mathbb{p}(X = x) = \sqrt{\frac{\kappa}{2\pi}} \text{e}^{-\frac{\kappa}{2} {\mathopen{}\left(x - \mu\right)\mathclose{}}^2}, \quad x \in \mathbb{R}.
> \tag{15}$$

> **NOTE:**
>
> *Proof*. By [Example: The univariate normal is the case](multivariate-gaussian.llms.md#exm-mvn-univariate) $p = 1$, $X$ is the case $p = 1$ of the [multivariate Gaussian distribution](multivariate-gaussian.llms.md#def-mvn), with $\mathbf{\Sigma} = (\sigma^2)$. By [the mean and variance of the Gaussian distribution](random-variables.llms.md#thm-normal-moments), ${\operatorname{Var}\mathopen{}\left(X\right)\mathclose{}} = \sigma^2$, so the [precision](variance-covariance.llms.md#def-precision) of $X$ is $1 / \sigma^2= \kappa$. By [Theorem 1](#thm-precision-matrix-inverse), the [concentration matrix](covariance-matrix.llms.md#def-precision-matrix) of $X$ is the $1 \times 1$ [inverse](https://morrison-lab.github.io/lads/linear-algebra-special-matrices.html#def-matrix-inverse) of $(\sigma^2)$, which is $\mathbf{K}= (\kappa)$, so by [Theorem 3](#thm-mvn-density-precision) with $p = 1$:
>
> $$\begin{aligned}
> &\mathbb{p}(X = x) \\
> &= \frac{\kappa^{1/2}}{(2\pi)^{1/2}} \text{e}^{-\frac{1}{2} {\mathopen{}\left(x - \mu\right)\mathclose{}} \kappa{\mathopen{}\left(x - \mu\right)\mathclose{}}}
> && \text{(}\href{#thm-mvn-density-precision}{\text{Theorem~3}}\text{)} \\
> &= \sqrt{\frac{\kappa}{2\pi}} \text{e}^{-\frac{\kappa}{2} {\mathopen{}\left(x - \mu\right)\mathclose{}}^2}
> && \text{(simplify)}
> \end{aligned}
> \tag{16}$$

> **NOTE:**
>
> **Example 6 (A Gaussian density with precision 4)**
>
> Let $X \sim {\operatorname{N}\mathopen{}\left(0, 1/4\right)\mathclose{}}$, the [Gaussian distribution](random-variables.llms.md#def-normal) with [variance](variance-covariance.llms.md#def-variance) $1/4$, so its [precision](variance-covariance.llms.md#def-precision) is $\kappa= 4$. By [Corollary 1](#cor-normal-density-precision), its [density](random-variables.llms.md#def-pdf) at $x = 1$ is
>
> $$\begin{aligned}
> \mathbb{p}(X = 1)
> &= \sqrt{\frac{4}{2\pi}} \text{e}^{-\frac{4}{2} (1 - 0)^2}
> && \text{(substitute into the precision form)} \\
> &= \sqrt{\frac{2}{\pi}} \text{e}^{-2}
> && \text{(simplify)}
> \end{aligned}$$
>
> which is about 0.108. The variance form of the [Gaussian density](random-variables.llms.md#def-normal) gives the same value, since $\sigma= 1/2$ makes $\frac{1}{\sigma\sqrt{2\pi}} = \frac{2}{\sqrt{2\pi}} = \sqrt{\frac{2}{\pi}}$ and $\frac{(1 - 0)^2}{2 \cdot(1/4)} = 2$. R’s [`dnorm()`](https://rdrr.io/r/stats/Normal.html) takes the [standard deviation](variance-covariance.llms.md#def-sd), $1/\sqrt{\kappa} = 1/2$: `dnorm(1, mean = 0, sd = 1 / 2)` is 0.108.

# 4 Zero entries and independence

> **NOTE:**
>
> **Theorem 4 (An off-diagonal entry of the concentration matrix is zero exactly when two entries are conditionally independent)**
>
> Let $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{X}}\vphantom{X}}$ be a [Gaussian vector](multivariate-gaussian.llms.md#def-mvn) with three or more entries. Let $X_i$ and $X_j$ be two different entries of $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{X}}\vphantom{X}}$. Let $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{X}}\vphantom{X}}_{-ij}$ be $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{X}}\vphantom{X}}$ without its $i$th and $j$th entries. The $(i, j)$ entry of the [concentration matrix](covariance-matrix.llms.md#def-precision-matrix) $\mathbf{K}(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{X}}\vphantom{X}})$ is zero [if and only if](https://morrison-lab.github.io/mcs/chapters/propositional-logic.html#def-iff) $X_i$ and $X_j$ are [conditionally independent given the continuous random vector](independence.llms.md#def-cind-continuous) $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{X}}\vphantom{X}}_{-ij}$:
>
> $$\mathbf{K}(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{X}}\vphantom{X}})_{ij} = 0
> \iff
> X_i \perp\!\!\!\perp X_j \mid\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{X}}\vphantom{X}}_{-ij}.
> \tag{17}$$

> **NOTE:**
>
> *Proof*. Given $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{X}}\vphantom{X}}_{-ij} = \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}_{-ij}$, ${(X_i, X_j)}^{\top}$ has a [bivariate Gaussian distribution](multivariate-gaussian.llms.md#def-mvn), as [Theorem: A block of a multivariate Gaussian vector is multivariate Gaussian given the other block](multivariate-gaussian.llms.md#thm-mvn-conditional) shows. Its [variance matrix](covariance-matrix.llms.md#def-cov-vec-x) $\mathbf{S}$ [is positive definite](https://morrison-lab.github.io/lads/linear-algebra-definite-matrices.html#def-positive-definite), and is the same for every $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}_{-ij}$. The [diagonal entries](https://morrison-lab.github.io/lads/linear-algebra-matrices.html#def-diagonal-entry) $v_i$ and $v_j$ of $\mathbf{S}$ are the [conditional variances](variance-covariance.llms.md#def-cond-variance) of $X_i$ and $X_j$, and the entry $c$ off the diagonal is their [conditional covariance](covariance.llms.md#def-cond-cov). So [Theorem 2](#thm-precision-matrix-entries) gives the $(i, j)$ entry of the [concentration matrix](covariance-matrix.llms.md#def-precision-matrix):
>
> $$\mathbf{K}(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{X}}\vphantom{X}})_{ij} = \frac{-c}{v_i v_j - c^2}
> \tag{18}$$
>
> The [denominator](https://morrison-lab.github.io/mds/algebra-sums.html#def-denominator) is the [determinant](https://morrison-lab.github.io/lads/linear-algebra-determinants.html#def-determinant) of $\mathbf{S}$, which is positive, because $\mathbf{S}$ is positive definite. So $\mathbf{K}(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{X}}\vphantom{X}})_{ij} = 0$ [exactly when](https://morrison-lab.github.io/mcs/chapters/propositional-logic.html#def-iff) $c = 0$.
>
> It is left to show that $c = 0$ exactly when $X_i$ and $X_j$ are [conditionally independent](independence.llms.md#def-cind-continuous). Choose a value $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}_{-ij}$. Given $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{X}}\vphantom{X}}_{-ij} = \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}_{-ij}$, $X_i$ and $X_j$ are [independent](independence.llms.md#def-indpt) exactly when $c = 0$, as [Corollary: For a multivariate normal vector, uncorrelated components are independent](multivariate-gaussian.llms.md#cor-mvn-uncorrelated-indpt) shows. They are independent exactly when their [conditional density](joint-conditional.llms.md#def-cond-pdf) is a product [for all](https://morrison-lab.github.io/mcs/chapters/predicates-quantifiers.html#def-universal-quantifier) [real numbers](https://morrison-lab.github.io/mcs/chapters/sets.html#def-real-numbers) $x_i$ and $x_j$, as [Theorem: Independence with densities: the joint density factors](independence.llms.md#thm-indpt-density) shows:
>
> $$\begin{aligned}
> &{{\mathbb{p}\mathopen{}\left(X_i = x_i,\, X_j = x_j \mid\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{X}}\vphantom{X}}_{-ij} = \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}_{-ij}\right)\mathclose{}}}
> \\&= {{\mathbb{p}\mathopen{}\left(X_i = x_i \mid\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{X}}\vphantom{X}}_{-ij} = \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}_{-ij}\right)\mathclose{}}} \cdot{{\mathbb{p}\mathopen{}\left(X_j = x_j \mid\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{X}}\vphantom{X}}_{-ij} = \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}_{-ij}\right)\mathclose{}}}
> \end{aligned}
> \tag{19}$$
>
> The number $c$ is the same for every $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}_{-ij}$. So $c = 0$ exactly when [Equation 19](#eq-precision-zero-cind-product) holds for all $x_i$, $x_j$, and $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}_{-ij}$. The [density](random-variables.llms.md#def-pdf) of $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{X}}\vphantom{X}}_{-ij}$ is positive at every $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}_{-ij}$, so [Definition: Conditional independence given a continuous random vector](independence.llms.md#def-cind-continuous) asks for the same equation.

> **NOTE:**
>
> **Example 7 (A chain of three Gaussian variables)**
>
> Let $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{X}}\vphantom{X}}= {(X_1, X_2, X_3)}^{\top}$ have ${\mathbb{E}\mathopen{}\left[\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{X}}\vphantom{X}}\right]\mathclose{}} = \mathbf{0}$ and [concentration matrix](covariance-matrix.llms.md#def-precision-matrix)
>
> $$\mathbf{K}(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{X}}\vphantom{X}}) = \begin{pmatrix}2 & -1 & 0 \\ -1 & 2 & -1 \\ 0 & -1 & 2\end{pmatrix}.
> \tag{20}$$
>
> By [Theorem 1](#thm-precision-matrix-inverse), the [variance matrix](covariance-matrix.llms.md#def-cov-vec-x) is the [inverse](https://morrison-lab.github.io/lads/linear-algebra-special-matrices.html#def-matrix-inverse) of this [matrix](https://morrison-lab.github.io/lads/linear-algebra-matrices.html#def-matrix),
>
> $${\operatorname{Var}\mathopen{}\left(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{X}}\vphantom{X}}\right)\mathclose{}} = \frac{1}{4} \begin{pmatrix}3 & 2 & 1 \\ 2 & 4 & 2 \\ 1 & 2 & 3\end{pmatrix},$$
>
> which one can check by multiplying the two matrices to get $\mathbf{I}_3$. So ${\operatorname{Cov}\mathopen{}\left(X_1, X_3\right)\mathclose{}} = 1/4 \ne 0$, and $X_1$ and $X_3$ are not [independent](independence.llms.md#def-indpt). But the $(1, 3)$ element of the concentration matrix is 0, so by [Theorem 4](#thm-precision-zero-cind), $X_1$ and $X_3$ are [conditionally independent given](independence.llms.md#def-cind-continuous) $X_2$: once $X_2$ is known, $X_1$ carries no further information about $X_3$.

> **NOTE:**
>
> **Theorem 5 (A zero off-diagonal element of the variance matrix means independence)**
>
> Let $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{X}}\vphantom{X}}$ have the [multivariate Gaussian distribution](multivariate-gaussian.llms.md#def-mvn) $\operatorname{N}_p\mathopen{}\left(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{\mu}}\vphantom{\mu}}, \mathbf{\Sigma}\right)\mathclose{}$ with at least two entries, and let $X_i$ and $X_j$ be two different entries of $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{X}}\vphantom{X}}$. Then their [covariance](covariance.llms.md#def-cov) ${\operatorname{Cov}\mathopen{}\left(X_i, X_j\right)\mathclose{}}$, the $(i, j)$ entry of the [variance matrix](covariance-matrix.llms.md#def-cov-vec-x) $\mathbf{\Sigma}$, is zero [if and only if](https://morrison-lab.github.io/mcs/chapters/propositional-logic.html#def-iff) $X_i$ and $X_j$ are [independent](independence.llms.md#def-indpt):
>
> $$\mathopen{}\left({\operatorname{Cov}\mathopen{}\left(X_i, X_j\right)\mathclose{}} = 0\right)\mathclose{} \iff \mathopen{}\left(X_i \perp\!\!\!\perp X_j\right)\mathclose{}
> \tag{21}$$

> **NOTE:**
>
> *Proof*. By [Theorem: The marginal distribution of a subvector of a multivariate Gaussian vector](multivariate-gaussian.llms.md#thm-mvn-marginal), ${(X_i, X_j)}^{\top}$ has a bivariate [Gaussian distribution](random-variables.llms.md#def-normal), whose [variance matrix](covariance-matrix.llms.md#def-cov-vec-x) has off-diagonal element ${\operatorname{Cov}\mathopen{}\left(X_i, X_j\right)\mathclose{}}$, which by the [definition of the variance matrix](covariance-matrix.llms.md#def-cov-vec-x) is the $(i, j)$ element of $\mathbf{\Sigma}$. By [Corollary: For a multivariate normal vector, uncorrelated components are independent](multivariate-gaussian.llms.md#cor-mvn-uncorrelated-indpt) with $p = 2$, $X_i$ and $X_j$ are [independent](independence.llms.md#def-indpt) [if and only if](https://morrison-lab.github.io/mcs/chapters/propositional-logic.html#def-iff) this element is zero.

> **NOTE:**
>
> **Example 8 (Independent but not conditionally independent Gaussian variables)**
>
> Let $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{X}}\vphantom{X}}= {(X_1, X_2, X_3)}^{\top}$ be a [Gaussian](random-variables.llms.md#def-normal) vector with ${\mathbb{E}\mathopen{}\left[\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{X}}\vphantom{X}}\right]\mathclose{}} = \mathbf{0}$ and
>
> $${\operatorname{Var}\mathopen{}\left(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{X}}\vphantom{X}}\right)\mathclose{}} = \begin{pmatrix}1 & 0 & 1/2 \\ 0 & 1 & 1/2 \\ 1/2 & 1/2 & 1\end{pmatrix}.$$
>
> The $(1, 2)$ element is 0, so by [Theorem 5](#thm-vcov-zero-indpt), $X_1$ and $X_2$ are [independent](independence.llms.md#def-indpt). By [Theorem 1](#thm-precision-matrix-inverse), the [concentration matrix](covariance-matrix.llms.md#def-precision-matrix) is the [inverse](https://morrison-lab.github.io/lads/linear-algebra-special-matrices.html#def-matrix-inverse) of this [matrix](https://morrison-lab.github.io/lads/linear-algebra-matrices.html#def-matrix),
>
> $$\mathbf{K}(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{X}}\vphantom{X}}) = \begin{pmatrix}3/2 & 1/2 & -1 \\ 1/2 & 3/2 & -1 \\ -1 & -1 & 2\end{pmatrix},
> \tag{22}$$
>
> which one can check by multiplying the two matrices to get $\mathbf{I}_3$. Its $(1, 2)$ element is $1/2 \ne 0$, so by [Theorem 4](#thm-precision-zero-cind), $X_1$ and $X_2$ are not [conditionally independent given](independence.llms.md#def-cind-continuous) $X_3$. So a zero in the [variance matrix](covariance-matrix.llms.md#def-cov-vec-x) does not give a zero in the concentration matrix. [Example 7](#exm-precision-zero-cind) shows the reverse case: a zero in the concentration matrix, with a nonzero [covariance](covariance.llms.md#def-cov).

# 5 Partial correlation and conditional means

> **NOTE:**
>
> **Definition 3 (Partial correlation)** Let $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{X}}\vphantom{X}}$ be a $p \times 1$ [multivariate Gaussian](multivariate-gaussian.llms.md#def-mvn) vector with $p \ge 2$, let $i \ne j$, and let $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{X}}\vphantom{X}}_{-ij}$ be $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{X}}\vphantom{X}}$ without its $i$th and $j$th elements. The **partial correlation** of $X_i$ and $X_j$ given $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{X}}\vphantom{X}}_{-ij}$ is their [conditional covariance](covariance.llms.md#def-cond-cov) given $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{X}}\vphantom{X}}_{-ij} = \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}_{-ij}$ for a fixed value $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}_{-ij}$, divided by the [square root](https://morrison-lab.github.io/mds/algebra-basics.html#def-square-root) of the [conditional variance](variance-covariance.llms.md#def-cond-variance) of $X_i$ times that of $X_j$:
>
> $$\frac{{{\operatorname{Cov}\mathopen{}\left(X_i, X_j \mid\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{X}}\vphantom{X}}_{-ij} = \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}_{-ij}\right)\mathclose{}}}}
> {\sqrt{{{\operatorname{Var}\mathopen{}\left(X_i \mid\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{X}}\vphantom{X}}_{-ij} = \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}_{-ij}\right)\mathclose{}}}{{\operatorname{Var}\mathopen{}\left(X_j \mid\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{X}}\vphantom{X}}_{-ij} = \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}_{-ij}\right)\mathclose{}}}}}.$$

> **NOTE:**
>
> **Theorem 6 (The partial correlation is a scaled off-diagonal element of the concentration matrix)**
>
> Let $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{X}}\vphantom{X}}\sim \operatorname{N}_p\mathopen{}\left(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{\mu}}\vphantom{\mu}}, \mathbf{\Sigma}\right)\mathclose{}$ be a [Gaussian vector](multivariate-gaussian.llms.md#def-mvn) with at least two entries ($p \ge 2$), and let $i$ and $j$ be two different [indices](https://morrison-lab.github.io/mcs/chapters/subsets.html#def-index-set) ($i \ne j$). Then the [partial correlation](#def-partial-correlation) of $X_i$ and $X_j$ given $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{X}}\vphantom{X}}_{-ij}$ is
>
> $$\frac{-\mathbf{K}(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{X}}\vphantom{X}})_{ij}}{\sqrt{\mathbf{K}(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{X}}\vphantom{X}})_{ii}\mathbf{K}(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{X}}\vphantom{X}})_{jj}}},
> \tag{23}$$
>
> where $\mathbf{K}(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{X}}\vphantom{X}})$ is the [concentration matrix](covariance-matrix.llms.md#def-precision-matrix) of $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{X}}\vphantom{X}}$.

> **NOTE:**
>
> *Proof*. Reordering the elements of $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{X}}\vphantom{X}}$ reorders the [rows](https://morrison-lab.github.io/lads/linear-algebra-matrices.html#def-matrix-row) and [columns of](https://morrison-lab.github.io/lads/linear-algebra-matrices.html#def-matrix-column) both $\mathbf{\Sigma}$ and $\mathbf{K}(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{X}}\vphantom{X}})$ in the same way, so we may take $X_i$ and $X_j$ to be the last two elements. Cut $\mathbf{\Sigma}$ into [blocks](https://morrison-lab.github.io/lads/linear-algebra-cholesky.html#def-block-matrix) with the first $p - 2$ elements in the first block. By [Theorem 1](#thm-precision-matrix-inverse), $\mathbf{K}(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{X}}\vphantom{X}}) = {\mathopen{}\left(\mathbf{\Sigma}\right)\mathclose{}}^{-1}$, and by [the inverse of a positive definite block matrix](https://morrison-lab.github.io/lads/linear-algebra-cholesky.html#thm-block-inverse), the last $2 \times 2$ block of $\mathbf{K}(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{X}}\vphantom{X}})$ is ${\mathopen{}\left(\mathbf{S}\right)\mathclose{}}^{-1}$, where $\mathbf{S}$ is the [Schur complement](https://morrison-lab.github.io/lads/linear-algebra-cholesky.html#def-schur-complement) of the first block of $\mathbf{\Sigma}$. By [Theorem: A block of a multivariate Gaussian vector is multivariate Gaussian given the other block](multivariate-gaussian.llms.md#thm-mvn-conditional), $\mathbf{S}$ is the [variance matrix](covariance-matrix.llms.md#def-cov-vec-x) of ${(X_i, X_j)}^{\top}$ given $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{X}}\vphantom{X}}_{-ij} = \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}_{-ij}$, so its diagonal elements $v_i$ and $v_j$ are the [conditional variances](variance-covariance.llms.md#def-cond-variance) of $X_i$ and $X_j$, and its off-diagonal element $c_{ij}$ is their [conditional covariance](covariance.llms.md#def-cond-cov). Let $d = v_i v_j - c_{ij}^2$, the [determinant](https://morrison-lab.github.io/lads/linear-algebra-determinants.html#def-determinant) of $\mathbf{S}$. The [inverse](https://morrison-lab.github.io/lads/linear-algebra-special-matrices.html#def-matrix-inverse) of a $2 \times 2$ [matrix](https://morrison-lab.github.io/lads/linear-algebra-matrices.html#def-matrix) gives
>
> $${\mathopen{}\left(\mathbf{S}\right)\mathclose{}}^{-1} = \frac{1}{d}\begin{pmatrix}v_j & -c_{ij} \\ -c_{ij} & v_i\end{pmatrix},$$
>
> so $\mathbf{K}(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{X}}\vphantom{X}})_{ii} = v_j / d$, $\mathbf{K}(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{X}}\vphantom{X}})_{jj} = v_i / d$ and $\mathbf{K}(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{X}}\vphantom{X}})_{ij} = -c_{ij} / d$. Since $\mathbf{S}$ [is positive definite](https://morrison-lab.github.io/lads/linear-algebra-definite-matrices.html#def-positive-definite), $d > 0$, so
>
> $$\begin{aligned}
> \frac{-\mathbf{K}(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{X}}\vphantom{X}})_{ij}}{\sqrt{\mathbf{K}(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{X}}\vphantom{X}})_{ii}\mathbf{K}(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{X}}\vphantom{X}})_{jj}}}
> &= \frac{c_{ij} / d}{\sqrt{v_i v_j} / d}
> && \text{(substitute)} \\
> &= \frac{c_{ij}}{\sqrt{v_i v_j}},
> && \text{(cancel } d > 0 \text{)}
> \end{aligned}
> \tag{24}$$
>
> which is the [partial correlation](#def-partial-correlation) of $X_i$ and $X_j$.

> **NOTE:**
>
> **Example 9 (The partial correlations of a chain of three Gaussian variables)**
>
> Let $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{X}}\vphantom{X}}= {(X_1, X_2, X_3)}^{\top}$ be the [Gaussian](random-variables.llms.md#def-normal) vector of [Example 7](#exm-precision-zero-cind), with
>
> $$\mathbf{K}(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{X}}\vphantom{X}}) = \begin{pmatrix}2 & -1 & 0 \\ -1 & 2 & -1 \\ 0 & -1 & 2\end{pmatrix}.
> \tag{25}$$
>
> By [Theorem 6](#thm-partial-correlation-precision), the [partial correlation](#def-partial-correlation) of $X_1$ and $X_2$ given $X_3$ is
>
> $$\frac{-\mathbf{K}(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{X}}\vphantom{X}})_{12}}{\sqrt{\mathbf{K}(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{X}}\vphantom{X}})_{11}\mathbf{K}(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{X}}\vphantom{X}})_{22}}}
> = \frac{1}{\sqrt{2 \cdot 2}}
> = \frac{1}{2},
> \tag{26}$$
>
> and the partial correlation of $X_1$ and $X_3$ given $X_2$ is $-0 / \sqrt{2 \cdot 2} = 0$, as [Theorem 4](#thm-precision-zero-cind) says for a zero element, although their [correlation](covariance.llms.md#def-correlation) is not zero.

> **NOTE:**
>
> **Example 10 (The partial correlation of horsepower and fuel economy given weight)**
>
> Take the models in `data/auto.csv`, the data of the [car model](probability-basics.llms.md#exm-random-experiment) example. Pick a model [at random](probability-basics.llms.md#def-random-choice). Let $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{X}}\vphantom{X}}= {(X_1, X_2, X_3)}^{\top}$ be a [Gaussian vector](multivariate-gaussian.llms.md#def-mvn) with the same [means](expectation.llms.md#def-expectation), [variances](variance-covariance.llms.md#def-variance), and [covariances](covariance.llms.md#def-cov) as the model’s horsepower, its fuel economy in miles per gallon, and its weight in thousands of pounds. The code computes the [correlation](covariance.llms.md#def-correlation) of $X_1$ and $X_2$, and then their [partial correlation](#def-partial-correlation) given $X_3$ from [Equation 23](#eq-thm-partial-correlation-precision-1):
>
> ## Python
>
> Show code
>
> ``` python
> import numpy as np
> import pandas as pd
>
> auto = pd.read_csv("data/auto.csv")
> cars = auto[["horsepower", "mpg", "weight"]].astype(float)
> cars["weight"] = cars["weight"] / 1000
>
> variance_matrix = cars.cov(ddof=0).to_numpy()
> concentration = np.linalg.inv(variance_matrix)
>
> correlation = cars["horsepower"].corr(cars["mpg"])
> scale = np.sqrt(concentration[0, 0] * concentration[1, 1])
> partial_correlation = -concentration[0, 1] / scale
> print(f"correlation: {correlation:.2f}")
> #> correlation: -0.78
> print(f"partial correlation given weight: {partial_correlation:.2f}")
> #> partial correlation given weight: -0.21
> ```
>
> ## R
>
> Show code
>
> ``` downlit
> auto <- readr::read_csv("data/auto.csv", show_col_types = FALSE)
> cars <- auto |>
>   dplyr::select(horsepower, mpg, weight) |>
>   dplyr::mutate(weight = weight / 1000)
>
> variance_matrix <- stats::cov.wt(cars, method = "ML")$cov
> concentration <- solve(variance_matrix)
>
> correlation <- with(cars, cor(horsepower, mpg))
> scale <- sqrt(concentration[1, 1] * concentration[2, 2])
> partial_correlation <- -concentration[1, 2] / scale
> c(
>   correlation = correlation,
>   `partial correlation given weight` = partial_correlation
> ) |>
>   round(2)
> #>                      correlation partial correlation given weight 
> #>                            -0.78                            -0.21
> ```
>
> Heavy models tend to have more horsepower and lower fuel economy than light ones. So horsepower and fuel economy have a strong negative correlation, -0.78. Given the weight, the partial correlation is only -0.21: in this Gaussian vector, horsepower says much less about fuel economy once the weight is known.
>
> > **NOTE:**
> >
> > Show code
> >
> > ``` python
> > import matplotlib.pyplot as plt
> >
> > means = cars.mean()
> > slopes = variance_matrix[:, 2] / variance_matrix[2, 2]
> > weight_gaps = cars["weight"] - means["weight"]
> > horsepower_mean = means["horsepower"] + slopes[0] * weight_gaps
> > mpg_mean = means["mpg"] + slopes[1] * weight_gaps
> > horsepower_rest = cars["horsepower"] - horsepower_mean
> > mpg_rest = cars["mpg"] - mpg_mean
> >
> > fig, (ax_raw, ax_rest) = plt.subplots(
> >     1, 2, figsize=(7, 3.4), layout="constrained"
> > )
> > raw_points = ax_raw.scatter(
> >     cars["horsepower"], cars["mpg"], s=10, alpha=0.4, color="black"
> > )
> > raw_title = ax_raw.set_title("as measured", fontsize=10)
> > rest_points = ax_rest.scatter(
> >     horsepower_rest, mpg_rest, s=10, alpha=0.4, color="black"
> > )
> > rest_title = ax_rest.set_title(
> >     "minus the conditional mean\ngiven the weight", fontsize=10
> > )
> > x_title = fig.supxlabel("horsepower", fontsize=10)
> > y_title = fig.supylabel("miles per gallon", fontsize=10)
> > plt.show()
> > ```
> >
> > Show code
> >
> > ``` downlit
> > weight_column <- variance_matrix[, "weight"] # nolint: base_subset_linter.
> > slopes <- weight_column / weight_column[["weight"]]
> > cars_rest <- cars |>
> >   dplyr::mutate(
> >     weight_gap = weight - mean(weight),
> >     horsepower_mean = mean(horsepower) +
> >       slopes[["horsepower"]] * weight_gap,
> >     mpg_mean = mean(mpg) + slopes[["mpg"]] * weight_gap,
> >     horsepower = horsepower - horsepower_mean,
> >     mpg = mpg - mpg_mean
> >   )
> > panel_titles <- c(
> >   "as measured",
> >   "minus the conditional mean\ngiven the weight"
> > )
> > panels <- list(cars, cars_rest) |>
> >   rlang::set_names(panel_titles) |>
> >   dplyr::bind_rows(.id = "panel") |>
> >   dplyr::rename(`miles per gallon` = mpg)
> >
> > panels |>
> >   ggplot2::ggplot() +
> >   ggplot2::aes(
> >     x = horsepower,
> >     y = `miles per gallon`
> >   ) +
> >   ggplot2::geom_point(
> >     size = 1.2,
> >     alpha = 0.4
> >   ) +
> >   ggplot2::facet_wrap(
> >     ggplot2::vars(panel),
> >     scales = "free"
> >   ) +
> >   ggplot2::theme_minimal()
> > ```
> >
> > ## Python
> >
> > [![Two scatterplots of fuel economy against horsepower, one point per model. On the left, the points fall steeply from the upper left to the lower right. On the right, after the conditional mean given the weight is subtracted from both variables, they form a wide cloud that slopes down only slightly.](gaussian-concentration_files/figure-html/partial-correlation-auto-py-1.png)](gaussian-concentration_files/figure-html/partial-correlation-auto-py-1.png "Figure 2: Fuel economy against horsepower. Left: the models as measured. Right: both variables minus their conditional means given the model’s weight.")
> >
> > ## R
> >
> > [![Two scatterplots of fuel economy against horsepower, one point per model. On the left, the points fall steeply from the upper left to the lower right. On the right, after the conditional mean given the weight is subtracted from both variables, they form a wide cloud that slopes down only slightly.](gaussian-concentration_files/figure-html/partial-correlation-auto-r-3.png)](gaussian-concentration_files/figure-html/partial-correlation-auto-r-3.png "Figure 2: Fuel economy against horsepower. Left: the models as measured. Right: both variables minus their conditional means given the model’s weight.")
> >
> > Figure 2: Fuel economy against horsepower. Left: the models as measured. Right: both variables minus their [conditional means](conditional-expectation.llms.md#def-cond-expectation-function) given the model’s weight.
>
> [Figure 2](#fig-partial-correlation-auto) shows how the two correlations differ. [Conditioning a Gaussian vector on one element](multivariate-gaussian.llms.md#thm-mvn-conditional) gives a [variance matrix](covariance-matrix.llms.md#def-cov-vec-x) of ${(X_1, X_2)}^{\top}$ that is the same for every weight. Only the [conditional means](conditional-expectation.llms.md#def-cond-expectation-function) change with the weight. Subtracting the conditional means takes out this change, and what remains of the two variables has exactly the partial correlation.
>
> In the left plot, fuel economy falls along a curve, but the conditional mean of one element of a Gaussian vector given another is a straight line. So the partial correlation is exact for the Gaussian vector, and only an approximate summary of the car models.

> **NOTE:**
>
> **Theorem 7 (The conditional mean of one element is linear in the others, with coefficients from the concentration matrix)**
>
> Let $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{X}}\vphantom{X}}\sim \operatorname{N}_p\mathopen{}\left(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{\mu}}\vphantom{\mu}}, \mathbf{\Sigma}\right)\mathclose{}$ be a [Gaussian vector](multivariate-gaussian.llms.md#def-mvn) with at least two entries ($p \ge 2$), let $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{X}}\vphantom{X}}_{-i}$ be $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{X}}\vphantom{X}}$ without its $i$th element, and let $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}_{-i}$ be a fixed value of $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{X}}\vphantom{X}}_{-i}$. Then
>
> $${{\mathbb{E}\mathopen{}\left[X_i \mid\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{X}}\vphantom{X}}_{-i} = \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}_{-i}\right]\mathclose{}}}
> = \mu_i - \sum_{j \ne i} \frac{\mathbf{K}(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{X}}\vphantom{X}})_{ij}}{\mathbf{K}(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{X}}\vphantom{X}})_{ii}} {\mathopen{}\left(x_j - \mu_j\right)\mathclose{}},
> \tag{27}$$
>
> and ${{\operatorname{Var}\mathopen{}\left(X_i \mid\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{X}}\vphantom{X}}_{-i} = \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}_{-i}\right)\mathclose{}}} = 1 / \mathbf{K}(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{X}}\vphantom{X}})_{ii}$, where $\mathbf{K}(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{X}}\vphantom{X}})$ is the [concentration matrix](covariance-matrix.llms.md#def-precision-matrix) of $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{X}}\vphantom{X}}$.

> **NOTE:**
>
> *Proof*. Reordering the entries of $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{X}}\vphantom{X}}$ reorders the [rows](https://morrison-lab.github.io/lads/linear-algebra-matrices.html#def-matrix-row) and [columns of](https://morrison-lab.github.io/lads/linear-algebra-matrices.html#def-matrix-column) both $\mathbf{\Sigma}$ and $\mathbf{K}(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{X}}\vphantom{X}})$ in the same way, so we may take $X_i$ to be the last element. Cut $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{X}}\vphantom{X}}$, $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{\mu}}\vphantom{\mu}}$ and $\mathbf{\Sigma}$ into [blocks](https://morrison-lab.github.io/lads/linear-algebra-cholesky.html#def-block-matrix) with $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{X}}\vphantom{X}}_{-i}$ first and $X_i$ last, as in [Theorem: A block of a multivariate Gaussian vector is multivariate Gaussian given the other block](multivariate-gaussian.llms.md#thm-mvn-conditional) with $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{X}}\vphantom{X}}_1 = \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{X}}\vphantom{X}}_{-i}$ and $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{X}}\vphantom{X}}_2 = X_i$, and let $\mathbf{S} = \mathbf{\Sigma}_{22} - \mathbf{\Sigma}_{21}{\mathopen{}\left(\mathbf{\Sigma}_{11}\right)\mathclose{}}^{-1}\mathbf{\Sigma}_{12}$. By [Theorem: A block of a multivariate Gaussian vector is multivariate Gaussian given the other block](multivariate-gaussian.llms.md#thm-mvn-conditional), the [conditional mean](conditional-expectation.llms.md#def-cond-expectation-function) and [conditional variance](variance-covariance.llms.md#def-cond-variance) of $X_i$ given $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{X}}\vphantom{X}}_{-i} = \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}_{-i}$ are
>
> $$\mu_i + \mathbf{\Sigma}_{21}{\mathopen{}\left(\mathbf{\Sigma}_{11}\right)\mathclose{}}^{-1}{\mathopen{}\left(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}_{-i} - \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{\mu}}\vphantom{\mu}}_{-i}\right)\mathclose{}}
> \quad \text{and} \quad
> \mathbf{S}.
> \tag{28}$$
>
> By [Theorem 1](#thm-precision-matrix-inverse), $\mathbf{K}(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{X}}\vphantom{X}}) = {\mathopen{}\left(\mathbf{\Sigma}\right)\mathclose{}}^{-1}$, and by [the inverse of a positive definite block matrix](https://morrison-lab.github.io/lads/linear-algebra-cholesky.html#thm-block-inverse), its blocks $\mathbf{\Omega}_{21}$ and $\mathbf{\Omega}_{22}$ satisfy
>
> $$\mathbf{\Omega}_{22} = {\mathopen{}\left(\mathbf{S}\right)\mathclose{}}^{-1},
> \quad
> \mathbf{\Omega}_{21} = -{\mathopen{}\left(\mathbf{S}\right)\mathclose{}}^{-1}\mathbf{\Sigma}_{21}{\mathopen{}\left(\mathbf{\Sigma}_{11}\right)\mathclose{}}^{-1}.$$
>
> Here $\mathbf{\Omega}_{22} = \mathbf{K}(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{X}}\vphantom{X}})_{ii}$ is a [scalar](https://morrison-lab.github.io/lads/linear-algebra-vectors.html#def-scalar), so the conditional variance is $\mathbf{S} = 1 / \mathbf{K}(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{X}}\vphantom{X}})_{ii}$, and multiplying the second equation by $\mathbf{S}$ gives
>
> $$\begin{aligned}
> \mathbf{\Sigma}_{21}{\mathopen{}\left(\mathbf{\Sigma}_{11}\right)\mathclose{}}^{-1}
> &= -\mathbf{S}\mathbf{\Omega}_{21}
> && \text{(multiply by } \mathbf{S} \text{)} \\
> &= -\frac{\mathbf{\Omega}_{21}}{\mathbf{K}(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{X}}\vphantom{X}})_{ii}}.
> && \text{(} \mathbf{S} = 1 / \mathbf{K}(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{X}}\vphantom{X}})_{ii} \text{)}
> \end{aligned}
> \tag{29}$$
>
> The elements of $\mathbf{\Omega}_{21}$ are $\mathbf{K}(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{X}}\vphantom{X}})_{ij}$ for $j \ne i$, so the conditional mean is
>
> $$\mu_i - \sum_{j \ne i} \frac{\mathbf{K}(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{X}}\vphantom{X}})_{ij}}{\mathbf{K}(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{X}}\vphantom{X}})_{ii}} {\mathopen{}\left(x_j - \mu_j\right)\mathclose{}}.
> \tag{30}$$

> **NOTE:**
>
> **Example 11 (The conditional mean and variance of the middle element of a chain of three Gaussian variables)**
>
> Let $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{X}}\vphantom{X}}= {(X_1, X_2, X_3)}^{\top}$ be the [Gaussian](random-variables.llms.md#def-normal) vector of [Example 7](#exm-precision-zero-cind), with ${\mathbb{E}\mathopen{}\left[\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{X}}\vphantom{X}}\right]\mathclose{}} = \mathbf{0}$ and
>
> $$\mathbf{K}(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{X}}\vphantom{X}}) = \begin{pmatrix}2 & -1 & 0 \\ -1 & 2 & -1 \\ 0 & -1 & 2\end{pmatrix}.
> \tag{31}$$
>
> By [Theorem 7](#thm-conditional-mean-precision) with $i = 2$, using the second row of the [concentration matrix](covariance-matrix.llms.md#def-precision-matrix),
>
> $${{\mathbb{E}\mathopen{}\left[X_2 \mid X_1 = x_1, X_3 = x_3\right]\mathclose{}}}
> = -\frac{-1}{2}x_1 - \frac{-1}{2}x_3
> = \frac{x_1 + x_3}{2},$$
>
> and ${{\operatorname{Var}\mathopen{}\left(X_2 \mid X_1 = x_1, X_3 = x_3\right)\mathclose{}}} = 1 / 2$. So the [conditional mean](conditional-expectation.llms.md#def-cond-expectation-function) of $X_2$ is the midpoint of its two neighbors’ values. The [coefficient](https://morrison-lab.github.io/mds/algebra-polynomials.html#def-polynomial-coefficient) of $x_1$ is $-\mathbf{K}(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{X}}\vphantom{X}})_{21} / \mathbf{K}(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{X}}\vphantom{X}})_{22} = 1/2$, and the coefficient of a neighbor with a zero off-diagonal element would be zero, as [Theorem 4](#thm-precision-zero-cind) says.

# Definitions on this page

- [Definition 1 (Conditional precision)](#def-conditional-precision)
- [Definition 2 (Coprecision)](#def-coprecision)
- [Definition 3 (Partial correlation)](#def-partial-correlation)

# References

Back to top
