# The matrix Gaussian distribution

Code

- [Show All Code](javascript:void(0))

- [Hide All Code](javascript:void(0))

- 

  ------------------------------------------------------------------------

- [View Source](javascript:void(0))

Published

Last modified: 2026-12-31 22:30:03 (PST)

# 1 Definition

> **NOTE:**
>
> **Definition 1 (Matrix Gaussian distribution, matrix normal distribution )** An $n\times p$ [random matrix](random-vectors.llms.md#def-random-matrix) $\mathbf{X}$ has the **matrix Gaussian [distribution](random-variables.llms.md#def-distribution)** (or **matrix normal distribution**) with mean parameter $\mathbf{M}\in \mathbb{R}^{n\times p}$, row covariance parameter $\mathbf{U}$, an $n\times n$ [positive definite matrix](https://morrison-lab.github.io/lads/linear-algebra-definite-matrices.html#def-positive-definite), and column covariance parameter $\mathbf{V}$, a $p\times p$ positive definite matrix, [denoted](https://morrison-lab.github.io/mcs/chapters/expressions-algorithms.html#def-denotes) $\mathbf{X}\sim {\operatorname{MN}\mathopen{}\left(\mathbf{M}, \mathbf{U}, \mathbf{V}\right)\mathclose{}}$, if the $np$ entries of $\mathbf{X}$ have the [joint density](joint-conditional.llms.md#def-joint-pdf) $\mathbb{p}(\mathbf{X}= \mathbf{x})$ [\[1\]](#ref-wikipedia_matrix_gaussian_distribution):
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
> which is the [multivariate Gaussian density](multivariate-gaussian.llms.md#def-mvn) in [Corollary: The multivariate normal density decreases with Mahalanobis distance](multivariate-gaussian.llms.md#cor-mvn-mahalanobis) with $n$ entries, mean $\mathbf{M}$, and [variance](covariance-matrix.llms.md#def-cov-vec-x) $\mathbf{U}$. So $\mathbf{X}\sim {\operatorname{MN}\mathopen{}\left(\mathbf{M}, \mathbf{U}, \begin{pmatrix}1\end{pmatrix}\right)\mathclose{}}$ [exactly when](https://morrison-lab.github.io/mcs/chapters/propositional-logic.html#def-iff) $\mathbf{X}$ has the [multivariate Gaussian distribution](multivariate-gaussian.llms.md#def-mvn) $\operatorname{N}_{n}\mathopen{}\left(\mathbf{M}, \mathbf{U}\right)\mathclose{}$.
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
> Each draw of $\mathbf{X}$ is then a [point](https://morrison-lab.github.io/lads/linear-algebra-vectors.html#def-real-coordinate-space) in the plane. [Figure 1](#fig-matrix-gaussian-one-column) plots 500 draws. The cloud is centered at the origin, spreads more along the vertical axis, where the variance is 2, than along the horizontal axis, where it is 1, and tilts upward, because the [covariance](covariance.llms.md#def-cov) $0.5$ of the two entries is positive.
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
> Substituting [Equation 4](#eq-matrix-gaussian-cross-product-rows) in the first equality:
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
> **Theorem 1 (A matrix Gaussian matrix with identity row covariance has independent multivariate Gaussian rows)** Let $\mathbf{X}$ be an $n\times p$ [random matrix](random-vectors.llms.md#def-random-matrix) with [rows](https://morrison-lab.github.io/lads/linear-algebra-matrices.html#def-matrix-row) ${\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{X}}\vphantom{X}}_1}^{\top}, \ldots, {\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{X}}\vphantom{X}}_{n}}^{\top}$, let $\mathbf{M}$ be an $n\times p$ [matrix](https://morrison-lab.github.io/lads/linear-algebra-matrices.html#def-matrix) with rows ${\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{\mu}}\vphantom{\mu}}_1}^{\top}, \ldots, {\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{\mu}}\vphantom{\mu}}_{n}}^{\top}$, and let $\mathbf{V}$ be a $p\times p$ [positive definite matrix](https://morrison-lab.github.io/lads/linear-algebra-definite-matrices.html#def-positive-definite). Then $\mathbf{X}\sim {\operatorname{MN}\mathopen{}\left(\mathbf{M}, \mathbb{I}_{n}, \mathbf{V}\right)\mathclose{}}$ [exactly when](https://morrison-lab.github.io/mcs/chapters/propositional-logic.html#def-iff) $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{X}}\vphantom{X}}_1, \ldots, \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{X}}\vphantom{X}}_{n}$ are [independent](independence.llms.md#def-indpt) and each row has a [multivariate Gaussian distribution](multivariate-gaussian.llms.md#def-mvn), with the parameters below:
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
> By [Theorem 1](#thm-matrix-gaussian-indpt-rows), one draw of $\mathbf{X}\sim {\operatorname{MN}\mathopen{}\left(\mathbf{M}, \mathbb{I}_{300}, \mathbf{V}\right)\mathclose{}}$ is 300 [independent](independence.llms.md#def-indpt) rows, each from $\operatorname{N}_2\mathopen{}\left(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{0}}\vphantom{0}}, \mathbf{V}\right)\mathclose{}$. [Figure 2](#fig-matrix-gaussian-indpt-rows) plots the rows of one draw, one [point](https://morrison-lab.github.io/lads/linear-algebra-vectors.html#def-real-coordinate-space) per row. Unlike [Figure 1](#fig-matrix-gaussian-one-column), where each point is a whole draw of a matrix, here the whole cloud is one draw. The cloud tilts downward, because the [covariance](covariance.llms.md#def-cov) $-0.6$ of the two columns is negative.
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

> **NOTE:**
>
> **Example 3 (Fuel economy and weight of 199 cars as one draw of a matrix Gaussian matrix)** The Auto data of the [car model](probability-basics.llms.md#exm-random-experiment) example hold 199 models with four cylinders, made from 1970 to 1982. Let $\mathbf{x}$ be the $199 \times 2$ [matrix](https://morrison-lab.github.io/lads/linear-algebra-matrices.html#def-matrix) with one [row](https://morrison-lab.github.io/lads/linear-algebra-matrices.html#def-matrix-row) for each of these models: the first [column](https://morrison-lab.github.io/lads/linear-algebra-matrices.html#def-matrix-column) holds the [natural logarithm](https://morrison-lab.github.io/mds/algebra-exponentials.html#def-natural-log) of its miles per gallon, and the second holds the natural logarithm of its weight in pounds. Treat $\mathbf{x}$ as one draw of $\mathbf{X}\sim {\operatorname{MN}\mathopen{}\left(\mathbf{M}, \mathbb{I}_{199}, \mathbf{V}\right)\mathclose{}}$, where every row of $\mathbf{M}$ is the same [vector](https://morrison-lab.github.io/lads/linear-algebra-vectors.html#def-column-vector) ${\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{\mu}}\vphantom{\mu}}}^{\top}$. The code estimates $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{\mu}}\vphantom{\mu}}$ by the [averages](https://morrison-lab.github.io/lads/linear-algebra-vectors.html#def-mean) of the two columns, and $\mathbf{V}$ by their sample [covariance matrix](covariance-matrix.llms.md#def-cov-vec-x), with divisor 198:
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
> four = auto[auto["cylinders"] == 4]
> columns = ["mpg", "weight"]
> log_cars = np.log(four[columns])
> mean_row = log_cars.mean()
> col_cov = log_cars.cov()
> print(mean_row.round(3).to_string())
> #> mpg       3.359
> #> weight    7.732
> print(col_cov.round(3).to_string())
> #>           mpg  weight
> #> mpg     0.037  -0.016
> #> weight -0.016   0.021
> ```
>
> ## R
>
> Show code
>
> ``` downlit
> auto <- readr::read_csv("data/auto.csv", show_col_types = FALSE)
> four <- dplyr::filter(auto, cylinders == 4)
> log_cars <- four |>
>   dplyr::select(mpg, weight) |>
>   log()
> mean_row <- colMeans(log_cars)
> col_cov <- cov(log_cars)
> round(mean_row, 3)
> #>    mpg weight 
> #>  3.359  7.732
> round(col_cov, 3)
> #>           mpg weight
> #> mpg     0.037 -0.016
> #> weight -0.016  0.021
> ```
>
> The estimates are, after rounding:
>
> $$\begin{aligned}
> \hat{\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{\mu}}\vphantom{\mu}}} &= \begin{pmatrix}3.36 \\ 7.73\end{pmatrix} \\
> \hat{\mathbf{V}} &= \begin{pmatrix}
> 0.037 & -0.016 \\
> -0.016 & 0.021
> \end{pmatrix}
> \end{aligned}
> \tag{9}$$
>
> A draw from the model with these estimates is [199 independent rows](#thm-matrix-gaussian-indpt-rows), each from $\operatorname{N}_2\mathopen{}\left(\hat{\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{\mu}}\vphantom{\mu}}}, \hat{\mathbf{V}}\right)\mathclose{}$. [Figure 3](#fig-matrix-gaussian-auto) shows such a draw beside the data. The two clouds have a similar center, spread, and downward tilt: heavier cars go fewer miles on a gallon.
>
> > **NOTE:**
> >
> > Code: plot the data beside one draw of the model
> >
> > ``` python
> > import matplotlib.pyplot as plt
> >
> > generator = np.random.default_rng(2320)
> > n_cars = len(log_cars)
> > fitted_draw = generator.multivariate_normal(
> >     mean_row,
> >     col_cov,
> >     size=n_cars,
> > )
> > panels = [
> >     ("the 199 cars", log_cars.to_numpy()),
> >     ("one draw of the model", fitted_draw),
> > ]
> > fig, axes = plt.subplots(
> >     1,
> >     2,
> >     figsize=(7, 3.6),
> >     sharex=True,
> >     sharey=True,
> >     layout="constrained",
> > )
> > for ax, (name, rows) in zip(axes, panels, strict=True):
> >     points = ax.scatter(rows[:, 1], rows[:, 0], s=12, alpha=0.5)
> >     title = ax.set_title(name)
> >     label = ax.set_xlabel("log of weight in pounds")
> > label = axes[0].set_ylabel("log of miles per gallon")
> > plt.show()
> > ```
> >
> > Code: plot the data beside one draw of the model
> >
> > ``` downlit
> > set.seed(2320)
> > n_cars <- nrow(log_cars)
> > std_normals <- rnorm(2 * n_cars)
> > std_rows <- matrix(std_normals, ncol = 2)
> > centered_draw <- std_rows %*% chol(col_cov)
> > fitted_matrix <- sweep(centered_draw, 2, mean_row, FUN = "+")
> > fitted_draw <- tibble::as_tibble(fitted_matrix)
> > panel_names <- c("the 199 cars", "one draw of the model")
> > both_clouds <- dplyr::bind_rows(
> >   log_cars,
> >   fitted_draw
> > ) |>
> >   dplyr::mutate(
> >     panel = rep(panel_names, each = n_cars),
> >     panel = factor(panel, levels = panel_names)
> >   )
> > weight_label <- "log of weight in pounds"
> > mpg_label <- "log of miles per gallon"
> >
> > both_clouds |>
> >   ggplot2::ggplot() +
> >   ggplot2::aes(
> >     x = weight,
> >     y = mpg
> >   ) +
> >   ggplot2::geom_point(
> >     alpha = 0.5,
> >     color = "#0072B2"
> >   ) +
> >   ggplot2::facet_wrap(ggplot2::vars(panel)) +
> >   ggplot2::xlab(weight_label) +
> >   ggplot2::ylab(mpg_label) +
> >   ggplot2::theme_minimal()
> > ```
> >
> > ## Python
> >
> > [![Two scatter plots of 199 points, with the same axes. The left one shows the four-cylinder cars, and the right one shows one draw of the model. Both clouds tilt downward, and they cover about the same region.](matrix-gaussian_files/figure-html/matrix-gaussian-auto-py-1.png)](matrix-gaussian_files/figure-html/matrix-gaussian-auto-py-1.png "Figure 3: The 199 four-cylinder cars of the Auto data, beside one draw from the matrix Gaussian model with the estimates in Equation 9.")
> >
> > ## R
> >
> > [![Two scatter plots of 199 points, with the same axes. The left one shows the four-cylinder cars, and the right one shows one draw of the model. Both clouds tilt downward, and they cover about the same region.](matrix-gaussian_files/figure-html/matrix-gaussian-auto-r-3.png)](matrix-gaussian_files/figure-html/matrix-gaussian-auto-r-3.png "Figure 3: The 199 four-cylinder cars of the Auto data, beside one draw from the matrix Gaussian model with the estimates in Equation 9.")
> >
> > Figure 3: The 199 four-cylinder cars of the Auto data, beside one draw from the [matrix Gaussian](#def-matrix-gaussian) model with the estimates in [Equation 9](#eq-matrix-gaussian-auto-estimates).
>
> The model gives every row the same [mean](expectation.llms.md#def-expectation). In the data, the average of the first column rises from 3.23 for the cars of 1970 to 3.47 for the cars of 1982. A model with a different row of $\mathbf{M}$ for each year would describe that trend too.

# 3 Vectorization

> **NOTE:**
>
> **Exercise 2 (The exponent of the matrix Gaussian density as a squared Mahalanobis distance)** The [matrix Gaussian density](#def-matrix-gaussian), [Equation 1](#eq-matrix-gaussian-density), has a [trace](https://morrison-lab.github.io/lads/linear-algebra-trace.html#def-trace) in its [exponent](https://morrison-lab.github.io/mds/algebra-basics.html#def-power-exponent). The [multivariate Gaussian density](multivariate-gaussian.llms.md#def-mvn), in [Corollary: The multivariate normal density decreases with Mahalanobis distance](multivariate-gaussian.llms.md#cor-mvn-mahalanobis), has a [squared Mahalanobis distance](https://morrison-lab.github.io/lads/linear-algebra-mahalanobis.html#def-mahalanobis-squared) there instead.
>
> Show that the trace is the squared [Mahalanobis distance](https://morrison-lab.github.io/lads/linear-algebra-mahalanobis.html#def-mahalanobis) from ${\operatorname{vec}\mathopen{}\left(\mathbf{x}\right)\mathclose{}}$ to ${\operatorname{vec}\mathopen{}\left(\mathbf{M}\right)\mathclose{}}$ with respect to the [Kronecker product](https://morrison-lab.github.io/lads/linear-algebra-orthonormal-bases.html#def-kronecker-product) $\mathbf{V}\otimes \mathbf{U}$.

> **NOTE:**
>
> *Solution 2*. Let ${\Delta\mathopen{}\left({\operatorname{vec}\mathopen{}\left(\mathbf{x}\right)\mathclose{}}\right)\mathclose{}}$ [denote](https://morrison-lab.github.io/mcs/chapters/expressions-algorithms.html#def-denotes) the [Mahalanobis distance](https://morrison-lab.github.io/lads/linear-algebra-mahalanobis.html#def-mahalanobis) from ${\operatorname{vec}\mathopen{}\left(\mathbf{x}\right)\mathclose{}}$ to ${\operatorname{vec}\mathopen{}\left(\mathbf{M}\right)\mathclose{}}$ with respect to $\mathbf{V}\otimes \mathbf{U}$. Let $\mathbf{D}$ denote the [deviation](variance-covariance.llms.md#def-deviation) of $\mathbf{x}$ from its mean:
>
> $$\mathbf{D}\stackrel{\text{def}}{=}\mathbf{x}- \mathbf{M}
> \tag{10}$$
>
> Vectorizing takes the entries one by one, so ${\operatorname{vec}\mathopen{}\left(\mathbf{x}\right)\mathclose{}} - {\operatorname{vec}\mathopen{}\left(\mathbf{M}\right)\mathclose{}} = {\operatorname{vec}\mathopen{}\left(\mathbf{D}\right)\mathclose{}}$. The [square](https://morrison-lab.github.io/mds/algebra-basics.html#def-square) of the [distance](https://morrison-lab.github.io/lads/linear-algebra-mahalanobis.html#def-mahalanobis) is
>
> $$\begin{aligned}
> {{{\Delta\mathopen{}\left({\operatorname{vec}\mathopen{}\left(\mathbf{x}\right)\mathclose{}}\right)\mathclose{}}}^{2}}
> &= {{\operatorname{vec}\mathopen{}\left(\mathbf{D}\right)\mathclose{}}}^{\top} {\mathopen{}\left(\mathbf{V}\otimes \mathbf{U}\right)\mathclose{}}^{-1} {\operatorname{vec}\mathopen{}\left(\mathbf{D}\right)\mathclose{}}
> && \text{(definition)} \\
> &= {{\operatorname{vec}\mathopen{}\left(\mathbf{D}\right)\mathclose{}}}^{\top} \mathopen{}\left({\mathbf{V}^{-1}} \otimes {\mathbf{U}^{-1}}\right)\mathclose{} {\operatorname{vec}\mathopen{}\left(\mathbf{D}\right)\mathclose{}}
> && \text{(inverse)} \\
> &= {{\operatorname{vec}\mathopen{}\left(\mathbf{D}\right)\mathclose{}}}^{\top} {\operatorname{vec}\mathopen{}\left({\mathbf{U}^{-1}} \mathbf{D}{\mathopen{}\left({\mathbf{V}^{-1}}\right)\mathclose{}}^{\top}\right)\mathclose{}}
> && \text{(product)} \\
> &= {{\operatorname{vec}\mathopen{}\left(\mathbf{D}\right)\mathclose{}}}^{\top} {\operatorname{vec}\mathopen{}\left({\mathbf{U}^{-1}} \mathbf{D}{\mathbf{V}^{-1}}\right)\mathclose{}}
> && \text{(symmetry)} \\
> &= {\operatorname{tr}\mathopen{}\left({\mathbf{D}}^{\top} {\mathbf{U}^{-1}} \mathbf{D} {\mathbf{V}^{-1}}\right)\mathclose{}}
> && \text{(entries)} \\
> &= {\operatorname{tr}\mathopen{}\left({\mathbf{V}^{-1}} {\mathbf{D}}^{\top} {\mathbf{U}^{-1}} \mathbf{D}\right)\mathclose{}}
> && \text{(cycle)}
> \end{aligned}
> \tag{11}$$
>
> which is the [trace](https://morrison-lab.github.io/lads/linear-algebra-trace.html#def-trace) in [Equation 1](#eq-matrix-gaussian-density).
>
> The equality marked “symmetry” uses that ${\mathbf{V}^{-1}}$ is [symmetric](https://morrison-lab.github.io/lads/linear-algebra-special-matrices.html#def-symmetric-matrix). The other equalities use four [results](https://morrison-lab.github.io/mcs/chapters/direct-proof.html#def-result) about [matrices](https://morrison-lab.github.io/lads/linear-algebra-matrices.html#def-matrix):
>
> - “[inverse](https://morrison-lab.github.io/lads/linear-algebra-special-matrices.html#def-matrix-inverse)”: [the inverse of a Kronecker product](https://morrison-lab.github.io/lads/linear-algebra-kronecker.html#thm-kronecker-inverse)
> - “[product](https://morrison-lab.github.io/lads/linear-algebra-matrix-multiplication.html#def-matrix-mult)”: [the vectorization of a product of three matrices](https://morrison-lab.github.io/lads/linear-algebra-kronecker.html#thm-vec-triple-product)
> - “entries”: [the trace of a product as a sum of products of matching entries](https://morrison-lab.github.io/lads/linear-algebra-trace.html#thm-matrix-inner-product-entries)
> - “cycle”: [the cyclic property of the trace](https://morrison-lab.github.io/lads/linear-algebra-trace.html#thm-trace-cyclic)

> **NOTE:**
>
> **Theorem 2 (A random matrix is matrix Gaussian exactly when its vectorization is multivariate Gaussian)** Let $\mathbf{X}$ be an $n\times p$ [random matrix](random-vectors.llms.md#def-random-matrix), let $\mathbf{M}$ be an $n\times p$ [matrix](https://morrison-lab.github.io/lads/linear-algebra-matrices.html#def-matrix), and let $\mathbf{U}$ and $\mathbf{V}$ be $n\times n$ and $p\times p$ [positive definite matrices](https://morrison-lab.github.io/lads/linear-algebra-definite-matrices.html#def-positive-definite). Then $\mathbf{X}$ has a [matrix Gaussian distribution](#def-matrix-gaussian) with mean $\mathbf{M}$, [row covariance](#def-matrix-gaussian) $\mathbf{U}$, and [column covariance](#def-matrix-gaussian) $\mathbf{V}$ [exactly when](https://morrison-lab.github.io/mcs/chapters/propositional-logic.html#def-iff) its [vectorization](https://morrison-lab.github.io/lads/linear-algebra-orthonormal-bases.html#def-vectorization) has a [multivariate Gaussian distribution](multivariate-gaussian.llms.md#def-mvn) whose mean is the vectorization of $\mathbf{M}$ and whose [variance](covariance-matrix.llms.md#def-cov-vec-x) is the [Kronecker product](https://morrison-lab.github.io/lads/linear-algebra-orthonormal-bases.html#def-kronecker-product) of $\mathbf{V}$ and $\mathbf{U}$ [\[1\]](#ref-wikipedia_matrix_gaussian_distribution):
>
> $$\begin{aligned}
> \mathbf{X}&\sim {\operatorname{MN}\mathopen{}\left(\mathbf{M}, \mathbf{U}, \mathbf{V}\right)\mathclose{}} \\
> \iff {\operatorname{vec}\mathopen{}\left(\mathbf{X}\right)\mathclose{}} &\sim \operatorname{N}_{np}\mathopen{}\left({\operatorname{vec}\mathopen{}\left(\mathbf{M}\right)\mathclose{}}, \mathbf{V}\otimes \mathbf{U}\right)\mathclose{}
> \end{aligned}
> \tag{12}$$

> **NOTE:**
>
> *Proof*. The [Kronecker product of two positive definite matrices is positive definite](https://morrison-lab.github.io/lads/linear-algebra-kronecker.html#cor-kronecker-pd), so $\mathbf{V}\otimes \mathbf{U}$ can be the [variance](covariance-matrix.llms.md#def-cov-vec-x) parameter of a [multivariate Gaussian distribution](multivariate-gaussian.llms.md#def-mvn).
>
> The [random vector](random-vectors.llms.md#def-random-vector) ${\operatorname{vec}\mathopen{}\left(\mathbf{X}\right)\mathclose{}}$ holds the same $np$ entries as $\mathbf{X}$, in a fixed order. The two have the same [joint density](joint-conditional.llms.md#def-joint-pdf):
>
> $${\mathbb{p}\mathopen{}\left({\operatorname{vec}\mathopen{}\left(\mathbf{X}\right)\mathclose{}} = {\operatorname{vec}\mathopen{}\left(\mathbf{x}\right)\mathclose{}}\right)\mathclose{}} = {\mathbb{p}\mathopen{}\left(\mathbf{X}= \mathbf{x}\right)\mathclose{}}
> \tag{13}$$
>
> Suppose $\mathbf{X}\sim {\operatorname{MN}\mathopen{}\left(\mathbf{M}, \mathbf{U}, \mathbf{V}\right)\mathclose{}}$. Its [density](random-variables.llms.md#def-pdf) is
>
> $$\begin{aligned}
> {\mathbb{p}\mathopen{}\left(\mathbf{X}= \mathbf{x}\right)\mathclose{}}
> &= \frac{
> \text{e}^{-\frac{1}{2} {\operatorname{tr}\mathopen{}\left({\mathbf{V}^{-1}} {{\mathopen{}\left(\mathbf{x} - \mathbf{M}\right)\mathclose{}}}^{\top} {\mathbf{U}^{-1}} {\mathopen{}\left(\mathbf{x} - \mathbf{M}\right)\mathclose{}}\right)\mathclose{}}}
> }{
> {\mathopen{}\left(2 \pi\right)\mathclose{}}^{np/ 2} {\det\mathopen{}\left(\mathbf{V}\right)\mathclose{}}^{n/ 2} {\det\mathopen{}\left(\mathbf{U}\right)\mathclose{}}^{p/ 2}
> }
> && \text{(definition)} \\
> &= \frac{
> \text{e}^{-\frac{1}{2} {{{\Delta\mathopen{}\left({\operatorname{vec}\mathopen{}\left(\mathbf{x}\right)\mathclose{}}\right)\mathclose{}}}^{2}}}
> }{
> {\mathopen{}\left(2 \pi\right)\mathclose{}}^{np/ 2} {\det\mathopen{}\left(\mathbf{V}\right)\mathclose{}}^{n/ 2} {\det\mathopen{}\left(\mathbf{U}\right)\mathclose{}}^{p/ 2}
> }
> && \text{(distance)} \\
> &= \frac{
> \text{e}^{-\frac{1}{2} {{{\Delta\mathopen{}\left({\operatorname{vec}\mathopen{}\left(\mathbf{x}\right)\mathclose{}}\right)\mathclose{}}}^{2}}}
> }{
> {\mathopen{}\left(2 \pi\right)\mathclose{}}^{np/ 2} {\det\mathopen{}\left(\mathbf{V}\otimes \mathbf{U}\right)\mathclose{}}^{1 / 2}
> }.
> && \text{(determinant)}
> \end{aligned}
> \tag{14}$$
>
> The second equality is [Equation 11](#eq-matrix-gaussian-vec-mahalanobis). The last step is [the determinant of a Kronecker product](https://morrison-lab.github.io/lads/linear-algebra-kronecker.html#thm-kronecker-det), ${\det\mathopen{}\left(\mathbf{V}\otimes \mathbf{U}\right)\mathclose{}} = {\det\mathopen{}\left(\mathbf{V}\right)\mathclose{}}^{n} {\det\mathopen{}\left(\mathbf{U}\right)\mathclose{}}^{p}$. The last line is the [multivariate Gaussian density, written with the squared Mahalanobis distance](multivariate-gaussian.llms.md#cor-mvn-mahalanobis), of $\operatorname{N}_{np}\mathopen{}\left({\operatorname{vec}\mathopen{}\left(\mathbf{M}\right)\mathclose{}}, \mathbf{V}\otimes \mathbf{U}\right)\mathclose{}$ at ${\operatorname{vec}\mathopen{}\left(\mathbf{x}\right)\mathclose{}}$.
>
> Conversely, suppose ${\operatorname{vec}\mathopen{}\left(\mathbf{X}\right)\mathclose{}}$ has that multivariate Gaussian distribution. Its density is the last line of [Equation 14](#eq-matrix-gaussian-vec-density), and its first line is the [matrix Gaussian density](#def-matrix-gaussian) of $\mathbf{X}$.

> **NOTE:**
>
> **Example 4 (The variance of a vectorized** $2 \times 2$ matrix Gaussian matrix) Let $\mathbf{X}$ be a $2 \times 2$ [random matrix](random-vectors.llms.md#def-random-matrix) that has a [matrix Gaussian distribution](#def-matrix-gaussian) with [row covariance](#def-matrix-gaussian) and [column covariance](#def-matrix-gaussian)
>
> $$\begin{aligned}
> \mathbf{U}&= \begin{pmatrix}1 & 0.5 \\ 0.5 & 2\end{pmatrix},
> &
> \mathbf{V}&= \begin{pmatrix}1 & -0.6 \\ -0.6 & 1\end{pmatrix}.
> \end{aligned}
> \tag{15}$$
>
> The [variance of its vectorization is a Kronecker product](#thm-matrix-gaussian-vec):
>
> $$\begin{aligned}
> \mathbf{V}\otimes \mathbf{U}
> &= \begin{pmatrix}\mathbf{U}& -0.6 \cdot\mathbf{U}\\ -0.6 \cdot\mathbf{U}& \mathbf{U}\end{pmatrix} \\
> &= \begin{pmatrix}
> 1 & 0.5 & -0.6 & -0.3 \\
> 0.5 & 2 & -0.3 & -1.2 \\
> -0.6 & -0.3 & 1 & 0.5 \\
> -0.3 & -1.2 & 0.5 & 2
> \end{pmatrix}
> \end{aligned}
> \tag{16}$$
>
> The first line is the [definition](https://morrison-lab.github.io/mcs/chapters/direct-proof.html#def-definition) of the [Kronecker product](https://morrison-lab.github.io/lads/linear-algebra-orthonormal-bases.html#def-kronecker-product). The second multiplies out each [block](https://morrison-lab.github.io/lads/linear-algebra-cholesky.html#def-block-matrix).
>
> [Figure 4](#fig-matrix-gaussian-vec) shows these numbers. Each block on the diagonal holds the [covariances](covariance.llms.md#def-cov) within one [column](https://morrison-lab.github.io/lads/linear-algebra-matrices.html#def-matrix-column) of $\mathbf{X}$, and the other two blocks hold the covariances between its two [columns](https://morrison-lab.github.io/lads/linear-algebra-matrices.html#def-matrix-column). The two entries in [row](https://morrison-lab.github.io/lads/linear-algebra-matrices.html#def-matrix-row) 2 of $\mathbf{X}$ have [covariance](covariance.llms.md#def-cov) $-1.2$, which is the row 2 variance, 2, times the covariance of the two columns, $-0.6$.
>
> Show code
>
> ``` downlit
> row_cov_entries <- c(1, 0.5, 0.5, 2)
> row_cov <- matrix(row_cov_entries, nrow = 2)
> col_cov_entries <- c(1, -0.6, -0.6, 1)
> col_cov <- matrix(col_cov_entries, nrow = 2)
> vec_cov <- kronecker(col_cov, row_cov)
>
> entry_names <- c(
>   "row 1,\ncolumn 1",
>   "row 2,\ncolumn 1",
>   "row 1,\ncolumn 2",
>   "row 2,\ncolumn 2"
> )
> vec_cov_table <-
>   tidyr::expand_grid(
>     `One entry` = entry_names,
>     `Another entry` = entry_names
>   ) |>
>   dplyr::mutate(
>     Covariance = as.vector(vec_cov),
>     `One entry` = factor(`One entry`, levels = entry_names),
>     `Another entry` = factor(`Another entry`, levels = rev(entry_names))
>   )
>
> vec_cov_plot <-
>   vec_cov_table |>
>   ggplot2::ggplot() +
>   ggplot2::aes(x = `One entry`, y = `Another entry`, fill = Covariance) +
>   ggplot2::geom_tile(colour = "grey60") +
>   ggplot2::geom_text(ggplot2::aes(label = Covariance)) +
>   ggplot2::geom_hline(yintercept = 2.5, linewidth = 1.2) +
>   ggplot2::geom_vline(xintercept = 2.5, linewidth = 1.2) +
>   ggplot2::scale_fill_gradient2(low = "#e6a08c", high = "#8fa3e6") +
>   ggplot2::coord_equal()
>
> print(vec_cov_plot)
> ```
>
> > **NOTE:**
> >
> > [![A four by four grid of covariances, cut into four two by two blocks. The two blocks on the diagonal both hold the row covariance matrix, with entries 1, 0.5, 0.5, and 2. The other two blocks hold the same matrix times negative 0.6.](matrix-gaussian_files/figure-html/fig-matrix-gaussian-vec-1.png)](matrix-gaussian_files/figure-html/fig-matrix-gaussian-vec-1.png "Figure 4: The variance matrix of the four entries of a vectorized 2 by 2 matrix Gaussian matrix: thick lines separate its first column from its second")
> >
> > Figure 4: The variance matrix of the four entries of a vectorized 2 by 2 matrix Gaussian matrix: thick lines separate its first column from its second

# Definitions on this page

- [Definition 1 (Matrix Gaussian distribution, matrix normal distribution )](#def-matrix-gaussian)

# References

\[1\]

Wikipedia contributors, “Matrix normal distribution — Wikipedia, the free encyclopedia.” 2026. Available: <https://en.wikipedia.org/wiki/Matrix_Gaussian_distribution>

Back to top
