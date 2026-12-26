# The matrix Gaussian distribution

Code

- [Show All Code](javascript:void(0))

- [Hide All Code](javascript:void(0))

- 

  ------------------------------------------------------------------------

- [View Source](javascript:void(0))

Published

Last modified: 2026-12-25 16:14:15 (PST)

# 1 Definition

> **NOTE:**
>
> **Definition 1 (Matrix Gaussian distribution, matrix normal distribution )** An $n\times p$ [random matrix](random-vectors.llms.md#def-random-matrix) $\mathbf{X}$ has the **matrix Gaussian [distribution](random-variables.llms.md#def-distribution)** (or **matrix normal distribution**) with mean parameter $\mathbf{M}\in \mathbb{R}^{n\times p}$, row covariance parameter $\mathbf{U}$, an $n\times n$ [positive definite matrix](https://morrison-lab.github.io/lads/linear-algebra-definite-matrices.html#def-positive-definite), and column covariance parameter $\mathbf{V}$, a $p\times p$ positive definite matrix, denoted $\mathbf{X}\sim {\operatorname{MN}\mathopen{}\left(\mathbf{M}, \mathbf{U}, \mathbf{V}\right)\mathclose{}}$, if the $np$ entries of $\mathbf{X}$ have the [joint density](joint-conditional.llms.md#def-joint-pdf) $\mathbb{p}(\mathbf{X}= \mathbf{x})$ [\[1\]](#ref-wikipedia_matrix_gaussian_distribution):
>
> $$\mathbb{p}(\mathbf{X}= \mathbf{x}) \stackrel{\text{def}}{=}
> \frac{
> \text{e}^{-\frac{1}{2} {\operatorname{tr}\mathopen{}\left({\mathbf{V}^{-1}} {{\mathopen{}\left(\mathbf{x} - \mathbf{M}\right)\mathclose{}}}^{\top} {\mathbf{U}^{-1}} {\mathopen{}\left(\mathbf{x} - \mathbf{M}\right)\mathclose{}}\right)\mathclose{}}}
> }{
> {\mathopen{}\left(2 \pi\right)\mathclose{}}^{np/ 2} {\det\mathopen{}\left(\mathbf{V}\right)\mathclose{}}^{n/ 2} {\det\mathopen{}\left(\mathbf{U}\right)\mathclose{}}^{p/ 2}
> },
> \quad \mathbf{x}\in \mathbb{R}^{n\times p}
> \tag{1}$$
>
> where:
>
> - $\operatorname{tr}$ is the [trace](https://morrison-lab.github.io/lads/linear-algebra-special-matrices.html#def-trace),
> - ${\mathbf{V}^{-1}}$ and ${\mathbf{U}^{-1}}$ are the [inverses](https://morrison-lab.github.io/lads/linear-algebra-special-matrices.html#def-matrix-inverse) of $\mathbf{V}$ and $\mathbf{U}$, and
> - ${\det\mathopen{}\left(\mathbf{V}\right)\mathclose{}}$ and ${\det\mathopen{}\left(\mathbf{U}\right)\mathclose{}}$ are their [determinants](https://morrison-lab.github.io/lads/linear-algebra-determinants.html#def-determinant).
>
> Source: [Wikipedia, “Matrix normal distribution”](https://en.wikipedia.org/wiki/Matrix_normal_distribution).

> **NOTE:**
>
> **Example 1 (A matrix Gaussian matrix with one column is a multivariate Gaussian vector)** Let $p= 1$, so $\mathbf{X}$, $\mathbf{x}$, and $\mathbf{M}$ are $n\times 1$ [matrices](https://morrison-lab.github.io/lads/linear-algebra-matrices.html#def-matrix), that is, [column vectors](https://morrison-lab.github.io/lads/linear-algebra-vectors.html#def-column-vector), and let $\mathbf{V}= \begin{pmatrix}1\end{pmatrix}$, the $1 \times 1$ [identity matrix](https://morrison-lab.github.io/lads/linear-algebra-matrix-multiplication.html#def-identity-matrix). Then ${\mathbf{V}^{-1}} = \begin{pmatrix}1\end{pmatrix}$ and ${\det\mathopen{}\left(\mathbf{V}\right)\mathclose{}} = 1$. The [quadratic form](https://morrison-lab.github.io/lads/linear-algebra-special-matrices.html#def-quadratic-form) ${{\mathopen{}\left(\mathbf{x} - \mathbf{M}\right)\mathclose{}}}^{\top} {\mathbf{U}^{-1}} {\mathopen{}\left(\mathbf{x} - \mathbf{M}\right)\mathclose{}}$ is a $1 \times 1$ matrix. The [trace](https://morrison-lab.github.io/lads/linear-algebra-special-matrices.html#def-trace) of a $1 \times 1$ matrix is its one entry. That entry is the [squared Mahalanobis distance](https://morrison-lab.github.io/lads/linear-algebra-mahalanobis.html#def-mahalanobis-squared) $\Delta(\mathbf{x})^2$ from $\mathbf{x}$ to $\mathbf{M}$ with respect to $\mathbf{U}$. So [Equation 1](#eq-matrix-gaussian-density) becomes:
>
> $$\begin{aligned}
> \mathbb{p}(\mathbf{X}= \mathbf{x})
> &= \frac{
> \text{e}^{-\frac{1}{2} {\operatorname{tr}\mathopen{}\left(\begin{pmatrix}1\end{pmatrix} {{\mathopen{}\left(\mathbf{x} - \mathbf{M}\right)\mathclose{}}}^{\top} {\mathbf{U}^{-1}} {\mathopen{}\left(\mathbf{x} - \mathbf{M}\right)\mathclose{}}\right)\mathclose{}}}
> }{
> {\mathopen{}\left(2 \pi\right)\mathclose{}}^{n/ 2} \cdot 1^{n/ 2} {\det\mathopen{}\left(\mathbf{U}\right)\mathclose{}}^{1 / 2}
> }
> && \text{(substitute)} \\
> &= \frac{
> \text{e}^{-\frac{1}{2} {\operatorname{tr}\mathopen{}\left({{\mathopen{}\left(\mathbf{x} - \mathbf{M}\right)\mathclose{}}}^{\top} {\mathbf{U}^{-1}} {\mathopen{}\left(\mathbf{x} - \mathbf{M}\right)\mathclose{}}\right)\mathclose{}}}
> }{
> {\mathopen{}\left(2 \pi\right)\mathclose{}}^{n/ 2} \cdot 1^{n/ 2} {\det\mathopen{}\left(\mathbf{U}\right)\mathclose{}}^{1 / 2}
> }
> && \text{(identity matrix)} \\
> &= \frac{
> \text{e}^{-\frac{1}{2} {{\mathopen{}\left(\mathbf{x} - \mathbf{M}\right)\mathclose{}}}^{\top} {\mathbf{U}^{-1}} {\mathopen{}\left(\mathbf{x} - \mathbf{M}\right)\mathclose{}}}
> }{
> {\mathopen{}\left(2 \pi\right)\mathclose{}}^{n/ 2} \cdot 1^{n/ 2} {\det\mathopen{}\left(\mathbf{U}\right)\mathclose{}}^{1 / 2}
> }
> && \text{(trace of a } 1 \times 1 \text{ matrix)} \\
> &= \frac{
> \text{e}^{-\frac{1}{2} {{\mathopen{}\left(\mathbf{x} - \mathbf{M}\right)\mathclose{}}}^{\top} {\mathbf{U}^{-1}} {\mathopen{}\left(\mathbf{x} - \mathbf{M}\right)\mathclose{}}}
> }{
> {\mathopen{}\left(2 \pi\right)\mathclose{}}^{n/ 2} {\det\mathopen{}\left(\mathbf{U}\right)\mathclose{}}^{1 / 2}
> }
> && \text{(} 1^{n/ 2} = 1 \text{)} \\
> &= \frac{1}{{\mathopen{}\left(2 \pi\right)\mathclose{}}^{n/ 2} {\det\mathopen{}\left(\mathbf{U}\right)\mathclose{}}^{1 / 2}}
> \text{e}^{-\frac{\Delta(\mathbf{x})^2}{2}}
> && \text{(squared Mahalanobis distance)}
> \end{aligned}
> \tag{2}$$
>
> which is the [multivariate Gaussian density](multivariate-gaussian.llms.md#def-mvn) in [Corollary: The multivariate normal density decreases with Mahalanobis distance](multivariate-gaussian.llms.md#cor-mvn-mahalanobis) with $n$ entries, mean $\mathbf{M}$, and [variance](variance-covariance.llms.md#def-cov-vec-x) $\mathbf{U}$. So $\mathbf{X}\sim {\operatorname{MN}\mathopen{}\left(\mathbf{M}, \mathbf{U}, \begin{pmatrix}1\end{pmatrix}\right)\mathclose{}}$ exactly when $\mathbf{X}$ has the [multivariate Gaussian distribution](multivariate-gaussian.llms.md#def-mvn) $\operatorname{N}_{n}\mathopen{}\left(\mathbf{M}, \mathbf{U}\right)\mathclose{}$.
>
> For instance, take two [rows](https://morrison-lab.github.io/lads/linear-algebra-matrices.html#def-matrix-row), mean zero, and a [row covariance](#def-matrix-gaussian) with unequal variances:
>
> $$\begin{aligned}
> n&= 2 \\
> \mathbf{M}&= \begin{pmatrix}0 \\ 0\end{pmatrix} \\
> \mathbf{U}&= \begin{pmatrix}1 & 0.5 \\ 0.5 & 2\end{pmatrix}
> \end{aligned}
> \tag{3}$$
>
> Each draw of $\mathbf{X}$ is then a [point](https://morrison-lab.github.io/lads/linear-algebra-vectors.html#def-real-coordinate-space) in the plane. [Figure 1](#fig-matrix-gaussian-one-column) plots 500 draws. The cloud is centered at the origin, spreads more along the vertical axis, where the variance is 2, than along the horizontal axis, where it is 1, and tilts upward, because the [covariance](variance-covariance.llms.md#def-cov) $0.5$ of the two entries is positive.
>
> Show code
>
> ``` downlit
> row_cov_entries <- c(1, 0.5, 0.5, 2)
> row_cov <- matrix(row_cov_entries, nrow = 2)
> row_cov_factor <- chol(row_cov)
>
> n_draws <- 500
> set.seed(232)
> std_normals <- rnorm(2 * n_draws)
> std_draws <- matrix(std_normals, ncol = 2)
> draws <- std_draws %*% row_cov_factor
> colnames(draws) <- c("first entry", "second entry")
>
> draw_plot <-
>   draws |>
>   tibble::as_tibble() |>
>   ggplot2::ggplot() +
>   ggplot2::aes(x = `first entry`, y = `second entry`) +
>   ggplot2::geom_point(alpha = 0.4) +
>   ggplot2::coord_equal()
>
> print(draw_plot)
> ```
>
> > **NOTE:**
> >
> > [![A scatter plot of 500 points centered at the origin, taller than wide, and tilted so that points with a larger first entry tend to have a larger second entry.](matrix-gaussian_files/figure-html/fig-matrix-gaussian-one-column-1.png)](matrix-gaussian_files/figure-html/fig-matrix-gaussian-one-column-1.png "Figure 1: 500 draws of a 2 by 1 matrix Gaussian matrix with one column")
> >
> > Figure 1: 500 draws of a 2 by 1 matrix Gaussian matrix with one column

# 2 Independent rows

> **NOTE:**
>
> **Exercise 1 (The trace in the matrix Gaussian density splits by rows)** Let $\mathbf{x}$ and $\mathbf{M}$ be $n\times p$ [matrices](https://morrison-lab.github.io/lads/linear-algebra-matrices.html#def-matrix), let ${\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{d}}\vphantom{d}}_1}^{\top}, \ldots, {\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{d}}\vphantom{d}}_{n}}^{\top}$ be the [rows](https://morrison-lab.github.io/lads/linear-algebra-matrices.html#def-matrix-row) of $\mathbf{x}- \mathbf{M}$, and let $\mathbf{V}$ be a $p\times p$ [positive definite matrix](https://morrison-lab.github.io/lads/linear-algebra-definite-matrices.html#def-positive-definite). Take the [row covariance](#def-matrix-gaussian) to be the $n\times n$ [identity matrix](https://morrison-lab.github.io/lads/linear-algebra-matrix-multiplication.html#def-identity-matrix) $\mathbb{I}_{n}$, so that the [trace](https://morrison-lab.github.io/lads/linear-algebra-special-matrices.html#def-trace) in [Equation 1](#eq-matrix-gaussian-density) is ${\operatorname{tr}\mathopen{}\left({\mathbf{V}^{-1}} {{\mathopen{}\left(\mathbf{x} - \mathbf{M}\right)\mathclose{}}}^{\top} {\mathopen{}\left(\mathbf{x} - \mathbf{M}\right)\mathclose{}}\right)\mathclose{}}$.
>
> Show that this trace equals ${\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{d}}\vphantom{d}}_1}^{\top} {\mathbf{V}^{-1}} \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{d}}\vphantom{d}}_1 + \cdots + {\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{d}}\vphantom{d}}_{n}}^{\top} {\mathbf{V}^{-1}} \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{d}}\vphantom{d}}_{n}$, the [sum](https://morrison-lab.github.io/mds/algebra-sums.html#def-summation) of one [quadratic form](https://morrison-lab.github.io/lads/linear-algebra-special-matrices.html#def-quadratic-form) for each row.
>
> > **TIP:**
> >
> > Write ${{\mathopen{}\left(\mathbf{x} - \mathbf{M}\right)\mathclose{}}}^{\top} {\mathopen{}\left(\mathbf{x} - \mathbf{M}\right)\mathclose{}}$ as a [sum](https://morrison-lab.github.io/mds/algebra-sums.html#def-summation) of [outer products](https://morrison-lab.github.io/lads/linear-algebra-orthonormal-bases.html#def-outer-product) of the [rows](https://morrison-lab.github.io/lads/linear-algebra-matrices.html#def-matrix-row).

> **NOTE:**
>
> *Solution 1*. By [the cross-product matrix as a sum of outer products of the rows](https://morrison-lab.github.io/lads/linear-algebra-column-null-space.html#thm-cross-product-sum-outer), applied to $\mathbf{x}- \mathbf{M}$ with itself:
>
> $${{\mathopen{}\left(\mathbf{x} - \mathbf{M}\right)\mathclose{}}}^{\top} {\mathopen{}\left(\mathbf{x} - \mathbf{M}\right)\mathclose{}}
> = \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{d}}\vphantom{d}}_1 {\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{d}}\vphantom{d}}_1}^{\top} + \cdots + \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{d}}\vphantom{d}}_{n} {\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{d}}\vphantom{d}}_{n}}^{\top}
> \tag{4}$$
>
> Substituting [Equation 4](#eq-matrix-gaussian-cross-product-rows) in the first step:
>
> $$\begin{aligned}
> {\operatorname{tr}\mathopen{}\left({\mathbf{V}^{-1}} {{\mathopen{}\left(\mathbf{x} - \mathbf{M}\right)\mathclose{}}}^{\top} {\mathopen{}\left(\mathbf{x} - \mathbf{M}\right)\mathclose{}}\right)\mathclose{}}
> &= {\operatorname{tr}\mathopen{}\left({\mathbf{V}^{-1}} \mathopen{}\left(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{d}}\vphantom{d}}_1 {\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{d}}\vphantom{d}}_1}^{\top} + \cdots + \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{d}}\vphantom{d}}_{n} {\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{d}}\vphantom{d}}_{n}}^{\top}\right)\mathclose{}\right)\mathclose{}}
> && \text{(substitute)} \\
> &= {\operatorname{tr}\mathopen{}\left({\mathbf{V}^{-1}} \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{d}}\vphantom{d}}_1 {\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{d}}\vphantom{d}}_1}^{\top} + \cdots + {\mathbf{V}^{-1}} \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{d}}\vphantom{d}}_{n} {\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{d}}\vphantom{d}}_{n}}^{\top}\right)\mathclose{}}
> && \text{(distribute)} \\
> &= {\operatorname{tr}\mathopen{}\left({\mathbf{V}^{-1}} \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{d}}\vphantom{d}}_1 {\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{d}}\vphantom{d}}_1}^{\top}\right)\mathclose{}} + \cdots + {\operatorname{tr}\mathopen{}\left({\mathbf{V}^{-1}} \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{d}}\vphantom{d}}_{n} {\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{d}}\vphantom{d}}_{n}}^{\top}\right)\mathclose{}}
> && \text{(trace of a sum)} \\
> &= \mathopen{}\left({\mathbf{V}^{-1}} \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{d}}\vphantom{d}}_1\right)\mathclose{} \cdot \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{d}}\vphantom{d}}_1 + \cdots + \mathopen{}\left({\mathbf{V}^{-1}} \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{d}}\vphantom{d}}_{n}\right)\mathclose{} \cdot \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{d}}\vphantom{d}}_{n}
> && \text{(trace of an outer product)} \\
> &= \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{d}}\vphantom{d}}_1 \cdot \mathopen{}\left({\mathbf{V}^{-1}} \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{d}}\vphantom{d}}_1\right)\mathclose{} + \cdots + \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{d}}\vphantom{d}}_{n} \cdot \mathopen{}\left({\mathbf{V}^{-1}} \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{d}}\vphantom{d}}_{n}\right)\mathclose{}
> && \text{(symmetry)} \\
> &= {\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{d}}\vphantom{d}}_1}^{\top} {\mathbf{V}^{-1}} \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{d}}\vphantom{d}}_1 + \cdots + {\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{d}}\vphantom{d}}_{n}}^{\top} {\mathbf{V}^{-1}} \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{d}}\vphantom{d}}_{n}
> && \text{(quadratic form)}
> \end{aligned}
> \tag{5}$$
>
> The step marked “distribute” [distributes](https://morrison-lab.github.io/mds/algebra-sums.html#def-distributive) the [matrix product](https://morrison-lab.github.io/lads/linear-algebra-matrix-multiplication.html#def-matrix-mult) over the [sum](https://morrison-lab.github.io/mds/algebra-sums.html#def-summation). The step marked “trace of a sum” rests on the entries: each [diagonal entry](https://morrison-lab.github.io/lads/linear-algebra-matrix-multiplication.html#def-diagonal-entry) of a sum of [matrices](https://morrison-lab.github.io/lads/linear-algebra-matrices.html#def-matrix) is the sum of their diagonal entries. So the sum of the diagonal entries of a sum is the sum of the [traces](https://morrison-lab.github.io/lads/linear-algebra-special-matrices.html#def-trace). The step marked “trace of an outer product” applies [the trace of an outer product](https://morrison-lab.github.io/lads/linear-algebra-special-matrices.html#thm-outer-product-trace) to the outer product of ${\mathbf{V}^{-1}} \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{d}}\vphantom{d}}_1$ with $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{d}}\vphantom{d}}_1$, and likewise for each other row. The step marked “symmetry” swaps the two [vectors](https://morrison-lab.github.io/lads/linear-algebra-vectors.html#def-column-vector) of each [dot product](https://morrison-lab.github.io/lads/linear-algebra-vectors.html#def-dot-product). The step marked “quadratic form” writes each dot product as a [quadratic form](https://morrison-lab.github.io/lads/linear-algebra-special-matrices.html#def-quadratic-form).

> **NOTE:**
>
> **Theorem 1 (A matrix Gaussian matrix with identity row covariance has independent multivariate Gaussian rows)** Let $\mathbf{X}$ be an $n\times p$ [random matrix](random-vectors.llms.md#def-random-matrix) with [rows](https://morrison-lab.github.io/lads/linear-algebra-matrices.html#def-matrix-row) ${\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{X}}\vphantom{X}}_1}^{\top}, \ldots, {\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{X}}\vphantom{X}}_{n}}^{\top}$, let $\mathbf{M}$ be an $n\times p$ [matrix](https://morrison-lab.github.io/lads/linear-algebra-matrices.html#def-matrix) with rows ${\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{\mu}}\vphantom{\mu}}_1}^{\top}, \ldots, {\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{\mu}}\vphantom{\mu}}_{n}}^{\top}$, and let $\mathbf{V}$ be a $p\times p$ [positive definite matrix](https://morrison-lab.github.io/lads/linear-algebra-definite-matrices.html#def-positive-definite). Then $\mathbf{X}\sim {\operatorname{MN}\mathopen{}\left(\mathbf{M}, \mathbb{I}_{n}, \mathbf{V}\right)\mathclose{}}$ exactly when $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{X}}\vphantom{X}}_1, \ldots, \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{X}}\vphantom{X}}_{n}$ are [independent](independence.llms.md#def-indpt) and each row has a [multivariate Gaussian distribution](multivariate-gaussian.llms.md#def-mvn), with the parameters below:
>
> $$\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{X}}\vphantom{X}}_1 \sim \operatorname{N}_{p}\mathopen{}\left(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{\mu}}\vphantom{\mu}}_1, \mathbf{V}\right)\mathclose{},
> \quad \ldots, \quad
> \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{X}}\vphantom{X}}_{n} \sim \operatorname{N}_{p}\mathopen{}\left(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{\mu}}\vphantom{\mu}}_{n}, \mathbf{V}\right)\mathclose{}
> \tag{6}$$

> **NOTE:**
>
> *Proof*. Let $\mathbf{x}$ be an $n\times p$ [matrix](https://morrison-lab.github.io/lads/linear-algebra-matrices.html#def-matrix) with [rows](https://morrison-lab.github.io/lads/linear-algebra-matrices.html#def-matrix-row) ${\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}_1}^{\top}, \ldots, {\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}_{n}}^{\top}$. Then the rows of $\mathbf{x}- \mathbf{M}$ are the [transposes](https://morrison-lab.github.io/lads/linear-algebra-vectors.html#def-transpose) of ${\mathopen{}\left(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}_1 - \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{\mu}}\vphantom{\mu}}_1\right)\mathclose{}}, \ldots, {\mathopen{}\left(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}_{n} - \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{\mu}}\vphantom{\mu}}_{n}\right)\mathclose{}}$. For each row, let $\Delta_1(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}_1), \ldots, \Delta_{n}(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}_{n})$ be the [Mahalanobis distances](https://morrison-lab.github.io/lads/linear-algebra-mahalanobis.html#def-mahalanobis) from $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}_1$ to $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{\mu}}\vphantom{\mu}}_1$, and so on, with respect to $\mathbf{V}$. Then $\Delta_1(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}_1)^2 = {{\mathopen{}\left(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}_1 - \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{\mu}}\vphantom{\mu}}_1\right)\mathclose{}}}^{\top} {\mathbf{V}^{-1}} {\mathopen{}\left(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}_1 - \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{\mu}}\vphantom{\mu}}_1\right)\mathclose{}}$, and so on.
>
> The [identity matrix](https://morrison-lab.github.io/lads/linear-algebra-matrix-multiplication.html#def-identity-matrix) is diagonal with [diagonal entries](https://morrison-lab.github.io/lads/linear-algebra-matrix-multiplication.html#def-diagonal-entry) 1. So [the determinant of a diagonal matrix](https://morrison-lab.github.io/lads/linear-algebra-determinants.html#thm-det-diagonal) gives ${\det\mathopen{}\left(\mathbb{I}_{n}\right)\mathclose{}} = 1$, and ${\mathbb{I}_{n}^{-1}} = \mathbb{I}_{n}$. Substitute the determinant and the [inverse](https://morrison-lab.github.io/lads/linear-algebra-special-matrices.html#def-matrix-inverse) into [Equation 1](#eq-matrix-gaussian-density) with $\mathbf{U}= \mathbb{I}_{n}$. Substitute also the [trace](https://morrison-lab.github.io/lads/linear-algebra-special-matrices.html#def-trace) that [Exercise 1](#exr-matrix-gaussian-rows) computes in [Equation 5](#eq-matrix-gaussian-trace-rows). The step marked “power of a power” writes each [power](https://morrison-lab.github.io/mds/algebra-basics.html#def-power) with [exponent](https://morrison-lab.github.io/mds/algebra-basics.html#def-power-exponent) $n/ 2$ or $np/ 2$ as $n$ equal factors: ${\mathopen{}\left(2 \pi\right)\mathclose{}}^{np/ 2} = {\mathopen{}\left(2 \pi\right)\mathclose{}}^{p/ 2} \cdots {\mathopen{}\left(2 \pi\right)\mathclose{}}^{p/ 2}$, and likewise for ${\det\mathopen{}\left(\mathbf{V}\right)\mathclose{}}^{n/ 2}$. The step marked “product of fractions” matches each factor of the [numerator](https://morrison-lab.github.io/mds/algebra-sums.html#def-numerator) with one of the [denominator](https://morrison-lab.github.io/mds/algebra-sums.html#def-denominator):
>
> $$\begin{aligned}
> \mathbb{p}(\mathbf{X}= \mathbf{x})
> &= \frac{
> \text{e}^{-\frac{1}{2} \mathopen{}\left(\Delta_1(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}_1)^2 + \cdots + \Delta_{n}(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}_{n})^2\right)\mathclose{}}
> }{
> {\mathopen{}\left(2 \pi\right)\mathclose{}}^{np/ 2} {\det\mathopen{}\left(\mathbf{V}\right)\mathclose{}}^{n/ 2} \cdot 1^{p/ 2}
> }
> && \text{(substitute)} \\
> &= \frac{
> \text{e}^{-\frac{1}{2} \mathopen{}\left(\Delta_1(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}_1)^2 + \cdots + \Delta_{n}(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}_{n})^2\right)\mathclose{}}
> }{
> {\mathopen{}\left(2 \pi\right)\mathclose{}}^{np/ 2} {\det\mathopen{}\left(\mathbf{V}\right)\mathclose{}}^{n/ 2}
> }
> && \text{(} 1^{p/ 2} = 1 \text{)} \\
> &= \frac{\text{e}^{-\frac{1}{2} \Delta_1(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}_1)^2} \cdots \text{e}^{-\frac{1}{2} \Delta_{n}(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}_{n})^2}}
> {{\mathopen{}\left(2 \pi\right)\mathclose{}}^{np/ 2} {\det\mathopen{}\left(\mathbf{V}\right)\mathclose{}}^{n/ 2}}
> && \text{(exponential of a sum)} \\
> &= \frac{\text{e}^{-\frac{1}{2} \Delta_1(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}_1)^2} \cdots \text{e}^{-\frac{1}{2} \Delta_{n}(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}_{n})^2}}
> {{\mathopen{}\left(2 \pi\right)\mathclose{}}^{p/ 2} {\det\mathopen{}\left(\mathbf{V}\right)\mathclose{}}^{1 / 2} \cdots {\mathopen{}\left(2 \pi\right)\mathclose{}}^{p/ 2} {\det\mathopen{}\left(\mathbf{V}\right)\mathclose{}}^{1 / 2}}
> && \text{(power of a power)} \\
> &= \frac{\text{e}^{-\frac{1}{2} \Delta_1(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}_1)^2}}{{\mathopen{}\left(2 \pi\right)\mathclose{}}^{p/ 2} {\det\mathopen{}\left(\mathbf{V}\right)\mathclose{}}^{1 / 2}}
> \cdots
> \frac{\text{e}^{-\frac{1}{2} \Delta_{n}(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}_{n})^2}}{{\mathopen{}\left(2 \pi\right)\mathclose{}}^{p/ 2} {\det\mathopen{}\left(\mathbf{V}\right)\mathclose{}}^{1 / 2}}
> && \text{(product of fractions)}
> \end{aligned}
> \tag{7}$$
>
> By [Corollary: The multivariate normal density decreases with Mahalanobis distance](multivariate-gaussian.llms.md#cor-mvn-mahalanobis), the first factor is the [density](random-variables.llms.md#def-pdf) of $\operatorname{N}_{p}\mathopen{}\left(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{\mu}}\vphantom{\mu}}_1, \mathbf{V}\right)\mathclose{}$ at $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}_1$, and so on for each row. So the density of ${\operatorname{MN}\mathopen{}\left(\mathbf{M}, \mathbb{I}_{n}, \mathbf{V}\right)\mathclose{}}$ is the product of the densities in [Equation 6](#eq-matrix-gaussian-indpt-rows).
>
> Suppose $\mathbf{X}\sim {\operatorname{MN}\mathopen{}\left(\mathbf{M}, \mathbb{I}_{n}, \mathbf{V}\right)\mathclose{}}$. Then the [joint density](joint-conditional.llms.md#def-joint-pdf) of the rows factors into those densities. Apply [the factorization theorem for densities](independence.llms.md#thm-indpt-density) to the $n$ rows as [random vectors](random-vectors.llms.md#def-random-vector). It shows that the rows are [independent](independence.llms.md#def-indpt) with the [distributions](random-variables.llms.md#def-distribution) in [Equation 6](#eq-matrix-gaussian-indpt-rows).
>
> Conversely, suppose the rows are independent with those distributions. By the same theorem, their joint density is the product of their densities. By [Equation 7](#eq-matrix-gaussian-product-of-rows), that product is the [matrix Gaussian density](#def-matrix-gaussian).

> **NOTE:**
>
> **Example 2 (One draw of a matrix Gaussian matrix with identity row covariance)** Take 300 [rows](https://morrison-lab.github.io/lads/linear-algebra-matrices.html#def-matrix-row), two [columns](https://morrison-lab.github.io/lads/linear-algebra-matrices.html#def-matrix-column), a mean [matrix](https://morrison-lab.github.io/lads/linear-algebra-matrices.html#def-matrix) of zeros, and a [column covariance](#def-matrix-gaussian) with a negative off-diagonal entry:
>
> $$\begin{aligned}
> n&= 300 \\
> p&= 2 \\
> \mathbf{M}&= \mathbf{0}_{300 \times 2} \\
> \mathbf{V}&= \begin{pmatrix}1 & -0.6 \\ -0.6 & 1\end{pmatrix}
> \end{aligned}
> \tag{8}$$
>
> By [Theorem 1](#thm-matrix-gaussian-indpt-rows), one draw of $\mathbf{X}\sim {\operatorname{MN}\mathopen{}\left(\mathbf{M}, \mathbb{I}_{300}, \mathbf{V}\right)\mathclose{}}$ is 300 [independent](independence.llms.md#def-indpt) rows, each from $\operatorname{N}_2\mathopen{}\left(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{0}}\vphantom{0}}, \mathbf{V}\right)\mathclose{}$. [Figure 2](#fig-matrix-gaussian-indpt-rows) plots the rows of one draw, one [point](https://morrison-lab.github.io/lads/linear-algebra-vectors.html#def-real-coordinate-space) per row. Unlike [Figure 1](#fig-matrix-gaussian-one-column), where each point is a whole draw of a matrix, here the whole cloud is one draw. The cloud tilts downward, because the [covariance](variance-covariance.llms.md#def-cov) $-0.6$ of the two columns is negative.
>
> Show code
>
> ``` downlit
> col_cov_entries <- c(1, -0.6, -0.6, 1)
> col_cov <- matrix(col_cov_entries, nrow = 2)
> col_cov_factor <- chol(col_cov)
>
> n_rows <- 300
> set.seed(2320)
> std_normals <- rnorm(2 * n_rows)
> std_rows <- matrix(std_normals, ncol = 2)
> matrix_draw <- std_rows %*% col_cov_factor
> colnames(matrix_draw) <- c("first column", "second column")
>
> row_plot <-
>   matrix_draw |>
>   tibble::as_tibble() |>
>   ggplot2::ggplot() +
>   ggplot2::aes(x = `first column`, y = `second column`) +
>   ggplot2::geom_point(alpha = 0.5) +
>   ggplot2::coord_equal()
>
> print(row_plot)
> ```
>
> > **NOTE:**
> >
> > [![A scatter plot of 300 points centered at the origin, about as tall as wide, and tilted so that points with a larger first column entry tend to have a smaller second column entry.](matrix-gaussian_files/figure-html/fig-matrix-gaussian-indpt-rows-1.png)](matrix-gaussian_files/figure-html/fig-matrix-gaussian-indpt-rows-1.png "Figure 2: The 300 rows of one draw of a 300 by 2 matrix Gaussian matrix with identity row covariance")
> >
> > Figure 2: The 300 rows of one draw of a 300 by 2 matrix Gaussian matrix with identity row covariance
>
> [Multivariate linear regression](https://morrison-lab.github.io/lds/chapters/multivariate-regression.html#def-multivariate-regression) assumes this [distribution](random-variables.llms.md#def-distribution), with [identity](https://morrison-lab.github.io/lads/linear-algebra-matrix-multiplication.html#def-identity-matrix) [row covariance](#def-matrix-gaussian), for the [noise](https://morrison-lab.github.io/sds/model-validation.html#def-noise) matrix, one row per [observation](https://morrison-lab.github.io/sds/exploratory-descriptive.html#def-observation).

# Definitions on this page

- [Definition 1 (Matrix Gaussian distribution, matrix normal distribution )](#def-matrix-gaussian)

# References

\[1\]

Wikipedia contributors, “Matrix normal distribution — Wikipedia, the free encyclopedia.” 2026. Available: <https://en.wikipedia.org/wiki/Matrix_Gaussian_distribution>

Back to top
