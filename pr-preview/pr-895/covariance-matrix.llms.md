# Covariance matrices

Code

- [Show All Code](javascript:void(0))

- [Hide All Code](javascript:void(0))

- 

  ------------------------------------------------------------------------

- [View Source](javascript:void(0))

Published

Last modified: 2027-01-01 21:56:53 (PST)

# 1 Covariances of a random vector

> **NOTE:**
>
> **Definition 1 (Variance-covariance matrix (covariance matrix, variance matrix))**
>
> For a $p \times 1$ [random vector](random-variables.llms.md#def-random-variable) $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{X}}\vphantom{X}}= {(X_1, \ldots, X_p)}^{\top}$ with ${\mathbb{E}\mathopen{}\left[X_i^2\right]\mathclose{}} < \infty$ for every $i$, the **variance-covariance matrix** of $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{X}}\vphantom{X}}$, also called its **covariance matrix** or **variance matrix**, is the $p \times p$ [matrix](https://morrison-lab.github.io/lads/linear-algebra-matrices.html#def-matrix) whose $(i,j)$-th entry is the [covariance](covariance.llms.md#def-cov) ${\operatorname{Cov}\mathopen{}\left(X_i, X_j\right)\mathclose{}}$:
>
> $$\begin{aligned}
> {\operatorname{Var}\mathopen{}\left(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{X}}\vphantom{X}}\right)\mathclose{}}
> &\stackrel{\text{def}}{=}{\operatorname{Cov}\mathopen{}\left(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{X}}\vphantom{X}}\right)\mathclose{}}
> \\
> &\stackrel{\text{def}}{=}
> \begin{pmatrix}
> {\operatorname{Cov}\mathopen{}\left(X_1, X_1\right)\mathclose{}} & {\operatorname{Cov}\mathopen{}\left(X_1, X_2\right)\mathclose{}} & \cdots & {\operatorname{Cov}\mathopen{}\left(X_1, X_p\right)\mathclose{}} \\
> {\operatorname{Cov}\mathopen{}\left(X_2, X_1\right)\mathclose{}} & {\operatorname{Cov}\mathopen{}\left(X_2, X_2\right)\mathclose{}} & \cdots & {\operatorname{Cov}\mathopen{}\left(X_2, X_p\right)\mathclose{}} \\
> \vdots          & \vdots          & \ddots & \vdots           \\
> {\operatorname{Cov}\mathopen{}\left(X_p, X_1\right)\mathclose{}} & {\operatorname{Cov}\mathopen{}\left(X_p, X_2\right)\mathclose{}} & \cdots & {\operatorname{Cov}\mathopen{}\left(X_p, X_p\right)\mathclose{}}
> \end{pmatrix}
> \end{aligned}$$

> **NOTE:**
>
> **Example 1 (The variance-covariance matrix of two events on one die roll)**
>
> Roll a fair six-sided die once. Let $X_1 = 1$ if the roll is even and $X_1 = 0$ otherwise, and let $X_2 = 1$ if the roll is at least 4 and $X_2 = 0$ otherwise. Each of $X_1$ and $X_2$ is 1 on three of the six equally likely [outcomes](probability-basics.llms.md#def-experiment-outcome), so
>
> $$\begin{aligned}
> {\mathbb{E}\mathopen{}\left[X_1\right]\mathclose{}} &= {\mathbb{E}\mathopen{}\left[X_1^2\right]\mathclose{}} = \frac{3}{6} = \frac{1}{2},
> \\
> {\mathbb{E}\mathopen{}\left[X_2\right]\mathclose{}} &= {\mathbb{E}\mathopen{}\left[X_2^2\right]\mathclose{}} = \frac{1}{2},
> \end{aligned}$$
>
> since $X_i^2 = X_i$ for a variable that takes only the values 0 and 1. The product $X_1 X_2$ is 1 only when the roll is 4 or 6, so ${\mathbb{E}\mathopen{}\left[X_1 X_2\right]\mathclose{}} = 2/6 = 1/3$. By [Theorem: Alternative formula for covariance](covariance.llms.md#thm-alt-cov):
>
> $$\begin{aligned}
> {\operatorname{Cov}\mathopen{}\left(X_1, X_1\right)\mathclose{}} &= {\mathbb{E}\mathopen{}\left[X_1^2\right]\mathclose{}} - \mathopen{}\left({\mathbb{E}\mathopen{}\left[X_1\right]\mathclose{}}\right)\mathclose{}^2 = \frac{1}{2} - \frac{1}{4} = \frac{1}{4},
> \\
> {\operatorname{Cov}\mathopen{}\left(X_2, X_2\right)\mathclose{}} &= \frac{1}{2} - \frac{1}{4} = \frac{1}{4},
> \\
> {\operatorname{Cov}\mathopen{}\left(X_1, X_2\right)\mathclose{}} &= {\mathbb{E}\mathopen{}\left[X_1 X_2\right]\mathclose{}} - {\mathbb{E}\mathopen{}\left[X_1\right]\mathclose{}}{\mathbb{E}\mathopen{}\left[X_2\right]\mathclose{}} = \frac{1}{3} - \frac{1}{4} = \frac{1}{12}.
> \end{aligned}$$
>
> So by [Definition 1](#def-cov-vec-x), $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{X}}\vphantom{X}}= {(X_1, X_2)}^{\top}$ has [variance-covariance matrix](#def-cov-vec-x)
>
> $${\operatorname{Var}\mathopen{}\left(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{X}}\vphantom{X}}\right)\mathclose{}} = \begin{pmatrix}1/4 & 1/12 \\ 1/12 & 1/4\end{pmatrix}.$$

> **NOTE:**
>
> **Theorem 1 (The variance-covariance matrix of a random vector is the expected outer product of its deviations from its mean)**
>
> For a $p \times 1$ [random vector](random-variables.llms.md#def-random-variable) $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{X}}\vphantom{X}}= {(X_1, \ldots, X_p)}^{\top}$, where each squared entry $X_i^2$ has an [expectation](expectation.llms.md#def-expectation) ${\mathbb{E}\mathopen{}\left[X_i^2\right]\mathclose{}}$ that is less than infinity, the [variance-covariance matrix](#def-cov-vec-x) of $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{X}}\vphantom{X}}$ [equals](https://morrison-lab.github.io/lads/linear-algebra-matrices.html#def-matrix-equality) the [expectation of](expectation.llms.md#def-expectation-matrix) the $p \times p$ [matrix](https://morrison-lab.github.io/lads/linear-algebra-matrices.html#def-matrix) formed by [multiplying](https://morrison-lab.github.io/lads/linear-algebra-matrix-multiplication.html#def-matrix-mult) the [column vector](https://morrison-lab.github.io/lads/linear-algebra-vectors.html#def-column-vector) of [deviations from the mean](variance-covariance.llms.md#def-deviation-pop-mean), $\mathbb{d}(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{X}}\vphantom{X}}) = \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{X}}\vphantom{X}}- \mathbb{E}\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{X}}\vphantom{X}}$, by its own [transpose](https://morrison-lab.github.io/lads/linear-algebra-vectors.html#def-transpose):
>
> $${\operatorname{Var}\mathopen{}\left(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{X}}\vphantom{X}}\right)\mathclose{}} = {\mathbb{E}\mathopen{}\left[\mathbb{d}(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{X}}\vphantom{X}}) {\mathbb{d}(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{X}}\vphantom{X}})}^{\top}\right]\mathclose{}}$$

> **NOTE:**
>
> *Proof*. By [Definition: Expectation of a random matrix](expectation.llms.md#def-expectation-matrix), the entries of $\mathbb{E}\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{X}}\vphantom{X}}$ are ${\mathbb{E}\mathopen{}\left[X_i\right]\mathclose{}}$ for $i = 1, \ldots, p$, so the entries of $\mathbb{d}(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{X}}\vphantom{X}}) = \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{X}}\vphantom{X}}- \mathbb{E}\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{X}}\vphantom{X}}$ are the [deviations](variance-covariance.llms.md#def-deviation) $\mathbb{d}(X_i) = X_i - {\mathbb{E}\mathopen{}\left[X_i\right]\mathclose{}}$ of [Definition: Deviation from a population or subpopulation mean](variance-covariance.llms.md#def-deviation-pop-mean). Then:
>
> $$\begin{aligned}
> {\mathbb{E}\mathopen{}\left[\mathbb{d}(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{X}}\vphantom{X}}) {\mathbb{d}(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{X}}\vphantom{X}})}^{\top}\right]\mathclose{}}
> &= {\mathbb{E}\mathopen{}\left[
>   \begin{pmatrix}\mathbb{d}(X_1) \\ \vdots \\ \mathbb{d}(X_p)\end{pmatrix} {\begin{pmatrix}\mathbb{d}(X_1) \\ \vdots \\ \mathbb{d}(X_p)\end{pmatrix}}^{\top}
> \right]\mathclose{}}
> \\
> &= {\mathbb{E}\mathopen{}\left[
>   \begin{pmatrix}
>     \mathbb{d}(X_1)\mathbb{d}(X_1) & \cdots & \mathbb{d}(X_1)\mathbb{d}(X_p) \\
>     \vdots                      & \ddots & \vdots                      \\
>     \mathbb{d}(X_p)\mathbb{d}(X_1) & \cdots & \mathbb{d}(X_p)\mathbb{d}(X_p)
>   \end{pmatrix}
> \right]\mathclose{}}
> \\
> &=
>   \begin{pmatrix}
>     {\mathbb{E}\mathopen{}\left[\mathbb{d}(X_1)\mathbb{d}(X_1)\right]\mathclose{}} & \cdots & {\mathbb{E}\mathopen{}\left[\mathbb{d}(X_1)\mathbb{d}(X_p)\right]\mathclose{}} \\
>     \vdots                             & \ddots & \vdots                             \\
>     {\mathbb{E}\mathopen{}\left[\mathbb{d}(X_p)\mathbb{d}(X_1)\right]\mathclose{}} & \cdots & {\mathbb{E}\mathopen{}\left[\mathbb{d}(X_p)\mathbb{d}(X_p)\right]\mathclose{}}
>   \end{pmatrix}
> \\
> &=
>   \begin{pmatrix}
>     {\operatorname{Cov}\mathopen{}\left(X_1, X_1\right)\mathclose{}} & \cdots & {\operatorname{Cov}\mathopen{}\left(X_1, X_p\right)\mathclose{}} \\
>     \vdots          & \ddots & \vdots           \\
>     {\operatorname{Cov}\mathopen{}\left(X_p, X_1\right)\mathclose{}} & \cdots & {\operatorname{Cov}\mathopen{}\left(X_p, X_p\right)\mathclose{}}
>   \end{pmatrix}
> \\
> &= {\operatorname{Var}\mathopen{}\left(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{X}}\vphantom{X}}\right)\mathclose{}}
> \end{aligned}
> \tag{1}$$
>
> where:
>
> - the first [step](probability-basics.llms.md#def-step) writes out the entries of $\mathbb{d}(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{X}}\vphantom{X}})$,
> - the second step multiplies the $p \times 1$ [column](https://morrison-lab.github.io/lads/linear-algebra-matrices.html#def-matrix-column) by the $1 \times p$ [row](https://morrison-lab.github.io/lads/linear-algebra-matrices.html#def-matrix-row), entry by entry,
> - the third step uses the [expectation of a random matrix](expectation.llms.md#def-expectation-matrix), which is taken entry by entry,
> - the fourth step uses [Definition: Covariance](covariance.llms.md#def-cov), and
> - the last step uses [Definition 1](#def-cov-vec-x).

> **NOTE:**
>
> **Example 2 (The die-roll variance matrix as an expected outer product)**
>
> Take the die roll and the vector $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{X}}\vphantom{X}}= {(X_1, X_2)}^{\top}$ of [Example 1](#exm-cov-vec-x), with $\mathbb{E}\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{X}}\vphantom{X}}= {(1/2, 1/2)}^{\top}$. The [deviation from the mean](variance-covariance.llms.md#def-deviation-pop-mean) $\mathbb{d}(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{X}}\vphantom{X}}) = \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{X}}\vphantom{X}}- \mathbb{E}\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{X}}\vphantom{X}}$ takes these values:
>
> | Roll | ${(X_1, X_2)}^{\top}$ | ${\mathbb{d}(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{X}}\vphantom{X}})}^{\top}$ | $(X_1 - 1/2)(X_2 - 1/2)$ |
> |:--:|:--:|:--:|:--:|
> | 1 | $(0, 0)$ | $(-1/2, -1/2)$ | $1/4$ |
> | 2 | $(1, 0)$ | $(1/2, -1/2)$ | $-1/4$ |
> | 3 | $(0, 0)$ | $(-1/2, -1/2)$ | $1/4$ |
> | 4 | $(1, 1)$ | $(1/2, 1/2)$ | $1/4$ |
> | 5 | $(0, 1)$ | $(-1/2, 1/2)$ | $-1/4$ |
> | 6 | $(1, 1)$ | $(1/2, 1/2)$ | $1/4$ |
>
> On every roll, each entry of $\mathbb{d}(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{X}}\vphantom{X}})$ is $\pm 1/2$, so both [diagonal entries](https://morrison-lab.github.io/lads/linear-algebra-matrix-multiplication.html#def-diagonal-entry) of the [outer product](https://morrison-lab.github.io/lads/linear-algebra-orthonormal-bases.html#def-outer-product) $\mathbb{d}(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{X}}\vphantom{X}}) {\mathbb{d}(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{X}}\vphantom{X}})}^{\top}$ are $1/4$. Its two [off-diagonal entries](https://morrison-lab.github.io/lads/linear-algebra-matrix-multiplication.html#def-off-diagonal-entry) are the numbers in the table’s last [column](https://morrison-lab.github.io/lads/linear-algebra-matrices.html#def-matrix-column), whose [average](https://morrison-lab.github.io/lads/linear-algebra-vectors.html#def-mean) over the six rolls is $(4 \cdot 1/4 - 2 \cdot 1/4)/6 = 1/12$. Taking the [expectation](expectation.llms.md#def-expectation-matrix) entry by entry:
>
> $${\mathbb{E}\mathopen{}\left[\mathbb{d}(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{X}}\vphantom{X}}) {\mathbb{d}(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{X}}\vphantom{X}})}^{\top}\right]\mathclose{}}
> = \begin{pmatrix}1/4 & 1/12 \\ 1/12 & 1/4\end{pmatrix},$$
>
> which matches ${\operatorname{Var}\mathopen{}\left(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{X}}\vphantom{X}}\right)\mathclose{}}$ from [Example 1](#exm-cov-vec-x), as [Theorem 1](#thm-vcov-outer-product) says it must.

# 2 Variances of linear combinations

> **NOTE:**
>
> **Theorem 2 (The variance matrix of a random vector is its expected self outer product minus the self outer product of its mean)**
>
> For a $p \times 1$ [random vector](random-variables.llms.md#def-random-variable) $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{X}}\vphantom{X}}$ whose entries $X_i$ each have a [square](https://morrison-lab.github.io/mds/algebra-basics.html#def-square) with an [expectation](expectation.llms.md#def-expectation) ${\mathbb{E}\mathopen{}\left[X_i^2\right]\mathclose{}}$ less than $\infty$, the [variance matrix](#def-cov-vec-x) of $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{X}}\vphantom{X}}$ is the [expectation of](expectation.llms.md#def-expectation-matrix) the [outer product](https://morrison-lab.github.io/lads/linear-algebra-orthonormal-bases.html#def-outer-product) of $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{X}}\vphantom{X}}$ with itself, minus the outer product of its [mean](expectation.llms.md#def-expectation-matrix) $\mathbb{E}\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{X}}\vphantom{X}}$ with itself:
>
> $${\operatorname{Var}\mathopen{}\left(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{X}}\vphantom{X}}\right)\mathclose{}} = {\mathbb{E}\mathopen{}\left[\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{X}}\vphantom{X}} {\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{X}}\vphantom{X}}}^{\top}\right]\mathclose{}} - \mathopen{}\left(\mathbb{E}\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{X}}\vphantom{X}}\right)\mathclose{} {\mathopen{}\left(\mathbb{E}\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{X}}\vphantom{X}}\right)\mathclose{}}^{\top}
> \tag{2}$$

> **NOTE:**
>
> *Proof*. Start from [Theorem 1](#thm-vcov-outer-product). Then [linearity of expectation](expectation.llms.md#lem-linearity-finite-sum) applies to each entry, because $\mathbb{E}\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{X}}\vphantom{X}}$ is a [constant](https://morrison-lab.github.io/mcs/chapters/functions.html#def-constant):
>
> $$\begin{aligned}
> &{\operatorname{Var}\mathopen{}\left(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{X}}\vphantom{X}}\right)\mathclose{}}
> \\
> &= {\mathbb{E}\mathopen{}\left[
>     \mathbb{d}(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{X}}\vphantom{X}}) {\mathbb{d}(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{X}}\vphantom{X}})}^{\top}
>   \right]\mathclose{}}
> && \text{(}\href{#thm-vcov-outer-product}{\text{Theorem~1}}\text{)}
> \\
> &= {\mathbb{E}\mathopen{}\left[
>     \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{X}}\vphantom{X}} {\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{X}}\vphantom{X}}}^{\top}
>     - \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{X}}\vphantom{X}} {\mathopen{}\left(\mathbb{E}\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{X}}\vphantom{X}}\right)\mathclose{}}^{\top}
>     - \mathopen{}\left(\mathbb{E}\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{X}}\vphantom{X}}\right)\mathclose{} {\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{X}}\vphantom{X}}}^{\top}
>     + \mathopen{}\left(\mathbb{E}\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{X}}\vphantom{X}}\right)\mathclose{} {\mathopen{}\left(\mathbb{E}\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{X}}\vphantom{X}}\right)\mathclose{}}^{\top}
>   \right]\mathclose{}}
> && \text{(expand)}
> \\
> &= {\mathbb{E}\mathopen{}\left[\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{X}}\vphantom{X}} {\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{X}}\vphantom{X}}}^{\top}\right]\mathclose{}}
>   - \mathopen{}\left(\mathbb{E}\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{X}}\vphantom{X}}\right)\mathclose{} {\mathopen{}\left(\mathbb{E}\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{X}}\vphantom{X}}\right)\mathclose{}}^{\top}
>   - \mathopen{}\left(\mathbb{E}\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{X}}\vphantom{X}}\right)\mathclose{} {\mathopen{}\left(\mathbb{E}\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{X}}\vphantom{X}}\right)\mathclose{}}^{\top}
>   + \mathopen{}\left(\mathbb{E}\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{X}}\vphantom{X}}\right)\mathclose{} {\mathopen{}\left(\mathbb{E}\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{X}}\vphantom{X}}\right)\mathclose{}}^{\top}
> && \text{(linearity)}
> \\
> &= {\mathbb{E}\mathopen{}\left[\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{X}}\vphantom{X}} {\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{X}}\vphantom{X}}}^{\top}\right]\mathclose{}}
>   - \mathopen{}\left(\mathbb{E}\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{X}}\vphantom{X}}\right)\mathclose{} {\mathopen{}\left(\mathbb{E}\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{X}}\vphantom{X}}\right)\mathclose{}}^{\top}
> && \text{(combine terms)}
> \end{aligned}
> \tag{3}$$

> **NOTE:**
>
> **Theorem 3 (Variance of a linear combination)** For any vector of [random variables](random-variables.llms.md#def-random-variable) $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{X}}\vphantom{X}}= (X_1, \ldots, X_n)$ and corresponding vector of [constants](https://morrison-lab.github.io/mcs/chapters/functions.html#def-constant) $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{a}}\vphantom{a}}= (a_1, \ldots, a_n)$, the [variance](variance-covariance.llms.md#def-variance) of their [linear combination](https://morrison-lab.github.io/lads/linear-algebra-vectors.html#def-linear-combination) is:
>
> $$\begin{aligned}
> {\operatorname{Var}\mathopen{}\left(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{a}}\vphantom{a}}\cdot \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{X}}\vphantom{X}}\right)\mathclose{}}
> &= {\operatorname{Var}\mathopen{}\left(\sum_{i=1}^na_i X_i\right)\mathclose{}}
> \\ &= {\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{a}}\vphantom{a}}}^{\top} {\operatorname{Var}\mathopen{}\left(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{X}}\vphantom{X}}\right)\mathclose{}} \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{a}}\vphantom{a}}
> \\ &= \sum_{i=1}^n\sum_{j=1}^n a_i a_j {\operatorname{Cov}\mathopen{}\left(X_i,X_j\right)\mathclose{}}
> \end{aligned}$$

> **NOTE:**
>
> *Proof*. Treat $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{a}}\vphantom{a}}$ and $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{X}}\vphantom{X}}$ as $n \times 1$ [column vectors](https://morrison-lab.github.io/lads/linear-algebra-vectors.html#def-column-vector), so
>
> $$\begin{aligned}
> \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{a}}\vphantom{a}}\cdot \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{X}}\vphantom{X}}&= {\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{a}}\vphantom{a}}}^{\top} \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{X}}\vphantom{X}} \\
> &= \sum_{i=1}^na_i X_i,
> \end{aligned}$$
>
> a [scalar](https://morrison-lab.github.io/lads/linear-algebra-vectors.html#def-scalar). By [linearity of expectation](expectation.llms.md#thm-linearity-expectation), ${\mathbb{E}\mathopen{}\left[{\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{a}}\vphantom{a}}}^{\top} \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{X}}\vphantom{X}}\right]\mathclose{}} = {\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{a}}\vphantom{a}}}^{\top} \mathbb{E}\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{X}}\vphantom{X}}$. A scalar equals its [transpose](https://morrison-lab.github.io/lads/linear-algebra-vectors.html#def-transpose), so a scalar times itself is the scalar times its transpose. With $\mathbb{d}(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{X}}\vphantom{X}}) = \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{X}}\vphantom{X}}- \mathbb{E}\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{X}}\vphantom{X}}$:
>
> $$\begin{aligned}
> {\operatorname{Var}\mathopen{}\left({\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{a}}\vphantom{a}}}^{\top} \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{X}}\vphantom{X}}\right)\mathclose{}}
> &= {\mathbb{E}\mathopen{}\left[\mathopen{}\left({\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{a}}\vphantom{a}}}^{\top} \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{X}}\vphantom{X}} - {\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{a}}\vphantom{a}}}^{\top} \mathbb{E}\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{X}}\vphantom{X}}\right)\mathclose{}^2\right]\mathclose{}}
> && \text{(definition of variance)} \\
> &= {\mathbb{E}\mathopen{}\left[\mathopen{}\left({\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{a}}\vphantom{a}}}^{\top} \mathbb{d}(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{X}}\vphantom{X}})\right)\mathclose{}^2\right]\mathclose{}}
> && \text{(factor out } {\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{a}}\vphantom{a}}}^{\top} \text{)} \\
> &= {\mathbb{E}\mathopen{}\left[{\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{a}}\vphantom{a}}}^{\top} \mathbb{d}(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{X}}\vphantom{X}}) {\mathbb{d}(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{X}}\vphantom{X}})}^{\top} \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{a}}\vphantom{a}}\right]\mathclose{}}
> && \text{(square of a scalar)} \\
> &= {\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{a}}\vphantom{a}}}^{\top} {\mathbb{E}\mathopen{}\left[\mathbb{d}(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{X}}\vphantom{X}}) {\mathbb{d}(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{X}}\vphantom{X}})}^{\top}\right]\mathclose{}} \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{a}}\vphantom{a}}
> && \text{(linearity of expectation)} \\
> &= {\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{a}}\vphantom{a}}}^{\top} {\operatorname{Var}\mathopen{}\left(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{X}}\vphantom{X}}\right)\mathclose{}} \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{a}}\vphantom{a}}
> && \text{(outer-product form)} \\
> &= \sum_{i=1}^n\sum_{j=1}^n a_i a_j {\operatorname{Cov}\mathopen{}\left(X_i,X_j\right)\mathclose{}}
> && \text{(expand the quadratic form)}
> \end{aligned}
> \tag{4}$$
>
> The fifth step uses [Theorem 1](#thm-vcov-outer-product), and the last step uses the entries of ${\operatorname{Var}\mathopen{}\left(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{X}}\vphantom{X}}\right)\mathclose{}}$ from [Definition 1](#def-cov-vec-x).

> **NOTE:**
>
> **Corollary 1 (Variance of a sum of two random variables)**
>
> Let $X$ and $Y$ be [random variables](random-variables.llms.md#def-random-variable), where $X^2$ and $Y^2$ have [expectations](expectation.llms.md#def-expectation) ${\mathbb{E}\mathopen{}\left[X^2\right]\mathclose{}}$ and ${\mathbb{E}\mathopen{}\left[Y^2\right]\mathclose{}}$ that are less than infinity, and let $a$ and $b$ be [scalars](https://morrison-lab.github.io/lads/linear-algebra-vectors.html#def-scalar). Then the [variance](variance-covariance.llms.md#def-variance) of $aX + bY$ is the [sum](https://morrison-lab.github.io/mds/algebra-sums.html#def-summation) of the two variances, each times its squared scalar, plus twice the product of the scalars and the [covariance](covariance.llms.md#def-cov) ${\operatorname{Cov}\mathopen{}\left(X,Y\right)\mathclose{}}$:
>
> $${\operatorname{Var}\mathopen{}\left(aX + bY\right)\mathclose{}} = a^2 {\operatorname{Var}\mathopen{}\left(X\right)\mathclose{}} + b^2 {\operatorname{Var}\mathopen{}\left(Y\right)\mathclose{}} + 2(a \cdot b) {\operatorname{Cov}\mathopen{}\left(X,Y\right)\mathclose{}}
> \tag{5}$$

> **NOTE:**
>
> *Proof*. Apply [Theorem 3](#thm-var-lincom) with $n=2$, $X_1 = X$, and $X_2 = Y$:
>
> $$\begin{aligned}
> {\operatorname{Var}\mathopen{}\left(aX+bY\right)\mathclose{}}
> &= a^2 {\operatorname{Var}\mathopen{}\left(X\right)\mathclose{}} + b^2 {\operatorname{Var}\mathopen{}\left(Y\right)\mathclose{}} + 2ab {\operatorname{Cov}\mathopen{}\left(X,Y\right)\mathclose{}}
> \end{aligned}$$
>
> Alternatively, let $\mu_X = {\mathbb{E}\mathopen{}\left[X\right]\mathclose{}}$ and $\mu_Y = {\mathbb{E}\mathopen{}\left[Y\right]\mathclose{}}$, and let $U \stackrel{\text{def}}{=}{\mathopen{}\left(X - \mu_X\right)\mathclose{}}$ and $V \stackrel{\text{def}}{=}{\mathopen{}\left(Y - \mu_Y\right)\mathclose{}}$ be the two [deviations](variance-covariance.llms.md#def-deviation). By [linearity of expectation](expectation.llms.md#thm-linearity-expectation):
>
> $$\begin{aligned}
> &{\operatorname{Var}\mathopen{}\left(aX+bY\right)\mathclose{}} \\
> &\stackrel{\text{def}}{=}{\mathbb{E}\mathopen{}\left[{\mathopen{}\left(aX+bY - {\mathbb{E}\mathopen{}\left[aX+bY\right]\mathclose{}}\right)\mathclose{}}^2\right]\mathclose{}}
> && \text{(definition of variance)} \\
> &= {\mathbb{E}\mathopen{}\left[\mathopen{}\left(aU + bV\right)\mathclose{}^2\right]\mathclose{}}
> && \text{(linearity of expectation)} \\
> &= {\mathbb{E}\mathopen{}\left[a^2 U^2 + 2(a \cdot b) U V + b^2 V^2\right]\mathclose{}}
> && \text{(expand the square)} \\
> &= a^2{\mathbb{E}\mathopen{}\left[U^2\right]\mathclose{}} + 2(a \cdot b){\mathbb{E}\mathopen{}\left[U V\right]\mathclose{}} + b^2{\mathbb{E}\mathopen{}\left[V^2\right]\mathclose{}}
> && \text{(linearity of expectation)} \\
> &= a^2 {\operatorname{Var}\mathopen{}\left(X\right)\mathclose{}} + 2(a \cdot b) {\operatorname{Cov}\mathopen{}\left(X,Y\right)\mathclose{}} + b^2 {\operatorname{Var}\mathopen{}\left(Y\right)\mathclose{}}
> && \text{(variance, covariance)}
> \end{aligned}
> \tag{6}$$

> **NOTE:**
>
> **Corollary 2 (Variance of a sum of independent random variables)**
>
> If $X$ and $Y$ are [independent](independence.llms.md#def-indpt), each [discrete](random-variables.llms.md#def-discrete-rv) or [continuous](random-variables.llms.md#def-continuous-rv), and the [expectations](expectation.llms.md#def-expectation) ${\mathbb{E}\mathopen{}\left[X^2\right]\mathclose{}}$ and ${\mathbb{E}\mathopen{}\left[Y^2\right]\mathclose{}}$ are less than infinity, then the [variance](variance-covariance.llms.md#def-variance) of $X + Y$ is the [sum](https://morrison-lab.github.io/mds/algebra-sums.html#def-summation) of their variances:
>
> $${\operatorname{Var}\mathopen{}\left(X + Y\right)\mathclose{}} = {\operatorname{Var}\mathopen{}\left(X\right)\mathclose{}} + {\operatorname{Var}\mathopen{}\left(Y\right)\mathclose{}} \tag{7}$$

> **NOTE:**
>
> *Proof*. By [Theorem: Independent random variables have zero covariance](covariance.llms.md#thm-indpt-uncorrelated), ${\operatorname{Cov}\mathopen{}\left(X,Y\right)\mathclose{}} = 0$. Apply [Corollary 1](#cor-var-lincom2) with $a = 1$ and $b = 1$:
>
> $$\begin{aligned}
> &{\operatorname{Var}\mathopen{}\left(X + Y\right)\mathclose{}} \\
> &= 1^2 {\operatorname{Var}\mathopen{}\left(X\right)\mathclose{}} + 1^2 {\operatorname{Var}\mathopen{}\left(Y\right)\mathclose{}} + 2(1 \cdot 1) {\operatorname{Cov}\mathopen{}\left(X,Y\right)\mathclose{}}
> && \text{(variance of a sum)} \\
> &= {\operatorname{Var}\mathopen{}\left(X\right)\mathclose{}} + {\operatorname{Var}\mathopen{}\left(Y\right)\mathclose{}} + 2 {\operatorname{Cov}\mathopen{}\left(X,Y\right)\mathclose{}}
> && \text{(simplify)} \\
> &= {\operatorname{Var}\mathopen{}\left(X\right)\mathclose{}} + {\operatorname{Var}\mathopen{}\left(Y\right)\mathclose{}}
> && \text{(} {\operatorname{Cov}\mathopen{}\left(X,Y\right)\mathclose{}} = 0 \text{)}
> \end{aligned}
> \tag{8}$$

> **NOTE:**
>
> *Remark*. [Corollary 1](#cor-var-lincom2) is why two variables’ [covariance](covariance.llms.md#def-cov) matters for combining them: the covariance [term](https://morrison-lab.github.io/mds/algebra-sums.html#def-term) is what separates the [variance](variance-covariance.llms.md#def-variance) of their [sum](https://morrison-lab.github.io/mds/algebra-sums.html#def-summation) from the sum of their variances, and [Corollary 2](#cor-var-sum-indpt) is the case where that term is 0.

# 3 Positive semidefinite covariance matrices

> **NOTE:**
>
> **Theorem 4 (A variance matrix is symmetric and positive semidefinite)**
>
> For a $p \times 1$ [random vector](random-variables.llms.md#def-random-variable) $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{X}}\vphantom{X}}= {(X_1, \ldots, X_p)}^{\top}$, where each squared entry $X_i^2$ has an [expectation](expectation.llms.md#def-expectation) ${\mathbb{E}\mathopen{}\left[X_i^2\right]\mathclose{}}$ that is less than infinity, ${\operatorname{Var}\mathopen{}\left(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{X}}\vphantom{X}}\right)\mathclose{}}$ is [symmetric](https://morrison-lab.github.io/lads/linear-algebra-special-matrices.html#def-symmetric-matrix) and [positive semidefinite](https://morrison-lab.github.io/lads/linear-algebra-definite-matrices.html#def-positive-semidefinite): for every $p \times 1$ vector of [constants](https://morrison-lab.github.io/mcs/chapters/functions.html#def-constant) $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{a}}\vphantom{a}}$,
>
> $${\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{a}}\vphantom{a}}}^{\top} {\operatorname{Var}\mathopen{}\left(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{X}}\vphantom{X}}\right)\mathclose{}} \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{a}}\vphantom{a}} \ge 0$$

> **NOTE:**
>
> *Proof*. By [Definition 1](#def-cov-vec-x), the $(i,j)$-th entry of ${\operatorname{Var}\mathopen{}\left(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{X}}\vphantom{X}}\right)\mathclose{}}$ is ${\operatorname{Cov}\mathopen{}\left(X_i, X_j\right)\mathclose{}}$, and by [Definition: Covariance](covariance.llms.md#def-cov), with $\mu_i = {\mathbb{E}\mathopen{}\left[X_i\right]\mathclose{}}$:
>
> $$\begin{aligned}
> {\operatorname{Cov}\mathopen{}\left(X_i, X_j\right)\mathclose{}}
> &= {\mathbb{E}\mathopen{}\left[{\mathopen{}\left(X_i - \mu_i\right)\mathclose{}}{\mathopen{}\left(X_j - \mu_j\right)\mathclose{}}\right]\mathclose{}}
> && \text{(definition of covariance)} \\
> &= {\mathbb{E}\mathopen{}\left[{\mathopen{}\left(X_j - \mu_j\right)\mathclose{}}{\mathopen{}\left(X_i - \mu_i\right)\mathclose{}}\right]\mathclose{}}
> && \text{(reorder the product)} \\
> &= {\operatorname{Cov}\mathopen{}\left(X_j, X_i\right)\mathclose{}}
> && \text{(definition of covariance)}
> \end{aligned}
> \tag{9}$$
>
> so the $(i,j)$-th and $(j,i)$-th entries are equal, and ${\operatorname{Var}\mathopen{}\left(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{X}}\vphantom{X}}\right)\mathclose{}}$ is [symmetric](https://morrison-lab.github.io/lads/linear-algebra-special-matrices.html#def-symmetric-matrix).
>
> For positive semidefiniteness, let $Y = {\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{a}}\vphantom{a}}}^{\top} \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{X}}\vphantom{X}}$. Then:
>
> $$\begin{aligned}
> {\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{a}}\vphantom{a}}}^{\top} {\operatorname{Var}\mathopen{}\left(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{X}}\vphantom{X}}\right)\mathclose{}} \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{a}}\vphantom{a}}
> &= {\operatorname{Var}\mathopen{}\left(Y\right)\mathclose{}}
> && \text{(variance of a linear combination)} \\
> &= {\mathbb{E}\mathopen{}\left[{\mathopen{}\left(Y - {\mathbb{E}\mathopen{}\left[Y\right]\mathclose{}}\right)\mathclose{}}^2\right]\mathclose{}}
> && \text{(definition of variance)} \\
> &\ge 0
> && \text{(} {\mathopen{}\left(Y - {\mathbb{E}\mathopen{}\left[Y\right]\mathclose{}}\right)\mathclose{}}^2 \ge 0 \text{)}
> \end{aligned}
> \tag{10}$$
>
> The first step is [Theorem 3](#thm-var-lincom). The last step holds because a [random variable](random-variables.llms.md#def-random-variable) that is never negative has a non-negative [expectation](expectation.llms.md#def-expectation): every term of the [sum for a discrete variable](expectation.llms.md#cor-expectation-discrete) and the [integrand](https://morrison-lab.github.io/mds/calculus-integration.html#def-integrand) of the [integral for a continuous variable](expectation.llms.md#cor-expectation-continuous) are non-negative (for the general case, see Billingsley [\[1\]](#ref-billingsley1995probability)).

> **NOTE:**
>
> **Example 3 (Two variance matrices that differ only in sign)** Let $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{X}}\vphantom{X}}= {(X_1, X_2)}^{\top}$ be equally likely to be each of the four points
>
> $$D_1 = {\mathopen{}\left\{(-5, 1),\ (0, -1),\ (0, 1),\ (5, -1)\right\}\mathclose{}},$$
>
> and let $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{X}}\vphantom{X}}'$ be equally likely to be each of the four points
>
> $$D_2 = {\mathopen{}\left\{(5, 1),\ (0, -1),\ (0, 1),\ (-5, -1)\right\}\mathclose{}}.$$
>
> Both [sets](https://morrison-lab.github.io/mcs/chapters/sets.html#def-set) have first coordinates ${\mathopen{}\left\{-5, 0, 0, 5\right\}\mathclose{}}$ and second coordinates ${\mathopen{}\left\{1, -1, 1, -1\right\}\mathclose{}}$, so
>
> $$\begin{aligned}
> {\mathbb{E}\mathopen{}\left[X_1\right]\mathclose{}} &= {\mathbb{E}\mathopen{}\left[X_2\right]\mathclose{}} \\
> &= 0,
> \end{aligned}$$
>
> $$\begin{aligned}
> {\mathbb{E}\mathopen{}\left[X_1^2\right]\mathclose{}} &= (25 + 0 + 0 + 25)/4 \\
> &= 12.5,
> \end{aligned}$$
>
> and
>
> $$\begin{aligned}
> {\mathbb{E}\mathopen{}\left[X_2^2\right]\mathclose{}} &= (1 + 1 + 1 + 1)/4 \\
> &= 1,
> \end{aligned}$$
>
> and likewise for $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{X}}\vphantom{X}}'$. They differ in the products of the coordinates:
>
> $$\begin{aligned}
> {\mathbb{E}\mathopen{}\left[X_1 X_2\right]\mathclose{}} &= \frac{(-5)(1) + (0)(-1) + (0)(1) + (5)(-1)}{4} \\
> &= -2.5, \\
> {\mathbb{E}\mathopen{}\left[X_1' X_2'\right]\mathclose{}} &= \frac{(5)(1) + (0)(-1) + (0)(1) + (-5)(-1)}{4} \\
> &= 2.5.
> \end{aligned}$$
>
> Since the [means](expectation.llms.md#def-expectation) are 0, [Definition 1](#def-cov-vec-x) and [Theorem: Alternative formula for covariance](covariance.llms.md#thm-alt-cov) give:
>
> $${\operatorname{Var}\mathopen{}\left(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{X}}\vphantom{X}}\right)\mathclose{}} = \begin{pmatrix}12.5 & -2.5 \\ -2.5 & 1\end{pmatrix},
> \qquad
> {\operatorname{Var}\mathopen{}\left(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{X}}\vphantom{X}}'\right)\mathclose{}} = \begin{pmatrix}12.5 & 2.5 \\ 2.5 & 1\end{pmatrix}.$$
>
> Both are [symmetric](https://morrison-lab.github.io/lads/linear-algebra-special-matrices.html#def-symmetric-matrix). [Theorem 3](#thm-var-lincom) with $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{a}}\vphantom{a}}= {(1, 1)}^{\top}$ and $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{a}}\vphantom{a}}= {(1, -1)}^{\top}$ gives:
>
> $$\begin{aligned}
> {\operatorname{Var}\mathopen{}\left(X_1 + X_2\right)\mathclose{}} &= 12.5 + 1 + 2(-2.5) &
> {\operatorname{Var}\mathopen{}\left(X_1 - X_2\right)\mathclose{}} &= 12.5 + 1 - 2(-2.5) \\
> &= 8.5, &
> &= 18.5, \\
> {\operatorname{Var}\mathopen{}\left(X_1' + X_2'\right)\mathclose{}} &= 12.5 + 1 + 2(2.5) &
> {\operatorname{Var}\mathopen{}\left(X_1' - X_2'\right)\mathclose{}} &= 12.5 + 1 - 2(2.5) \\
> &= 18.5, &
> &= 8.5.
> \end{aligned}$$
>
> As a check, $X_1 + X_2$ takes the values $-4, -1, 1, 4$, each with [probability](probability-basics.llms.md#def-probability) $1/4$, so its [mean](expectation.llms.md#def-expectation) is 0 and its [variance](variance-covariance.llms.md#def-variance) is $(16 + 1 + 1 + 16)/4 = 8.5$.
>
> Show code
>
> ``` downlit
> x1_d1 <- c(-5, 0, 0, 5)
> x1_d2 <- c(5, 0, 0, -5)
> x2_both <- c(1, -1, 1, -1)
> d1 <- tibble::tibble(x1 = x1_d1, x2 = x2_both, set = "D1")
> d2 <- tibble::tibble(x1 = x1_d2, x2 = x2_both, set = "D2")
> points <- dplyr::bind_rows(d1, d2)
> points |>
>   ggplot2::ggplot() +
>   ggplot2::aes(x = x1, y = x2) +
>   ggplot2::geom_point(size = 3) +
>   ggplot2::facet_wrap(ggplot2::vars(set)) +
>   ggplot2::labs(x = "X1", y = "X2")
> ```
>
> > **NOTE:**
> >
> > [![Two scatter plots of four points each, with X1 from -5 to 5 on the horizontal axis and X2 from -1 to 1 on the vertical axis. In the left panel the outer points (-5, 1) and (5, -1) slope down from left to right; in the right panel the outer points (-5, -1) and (5, 1) slope up from left to right. The two middle points (0, -1) and (0, 1) are the same in both panels.](covariance-matrix_files/figure-html/fig-vcov-psd-points-1.png)](covariance-matrix_files/figure-html/fig-vcov-psd-points-1.png "Figure 1: The four equally likely points of X (set D1, left) and of X’ (set D2, right).")
> >
> > Figure 1: The four equally likely points of X (set D1, left) and of X’ (set D2, right).

> **NOTE:**
>
> *Remark*. The two [sets](https://morrison-lab.github.io/mcs/chapters/sets.html#def-set) of points have the same spread along each coordinate axis, so the diagonals of their [variance matrices](#def-cov-vec-x) agree. The sign of the [covariance](covariance.llms.md#def-cov) says which diagonal direction, ${(1, 1)}^{\top}$ or ${(1, -1)}^{\top}$, has the larger spread.

> **NOTE:**
>
> **Example 4 (A variance matrix that is not positive definite)** Let $X_1$ have [variance](variance-covariance.llms.md#def-variance) $\sigma^2> 0$, and let $X_2 = X_1$. Every [covariance](covariance.llms.md#def-cov) in $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{X}}\vphantom{X}}= {(X_1, X_2)}^{\top}$ is ${\operatorname{Cov}\mathopen{}\left(X_1, X_1\right)\mathclose{}} = \sigma^2$ by [Lemma: The covariance of a variable with itself is its variance](covariance.llms.md#lem-cov-xx), so:
>
> $${\operatorname{Var}\mathopen{}\left(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{X}}\vphantom{X}}\right)\mathclose{}} = \sigma^2\begin{pmatrix}1 & 1 \\ 1 & 1\end{pmatrix}.$$
>
> With $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{a}}\vphantom{a}}= {(1, -1)}^{\top}$,
>
> $$\begin{aligned}
> {\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{a}}\vphantom{a}}}^{\top}{\operatorname{Var}\mathopen{}\left(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{X}}\vphantom{X}}\right)\mathclose{}}\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{a}}\vphantom{a}}&= {\operatorname{Var}\mathopen{}\left(X_1 - X_2\right)\mathclose{}} \\
> &= {\operatorname{Var}\mathopen{}\left(0\right)\mathclose{}} \\
> &= 0,
> \end{aligned}$$
>
> so ${\operatorname{Var}\mathopen{}\left(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{X}}\vphantom{X}}\right)\mathclose{}}$ is [positive semidefinite](https://morrison-lab.github.io/lads/linear-algebra-definite-matrices.html#def-positive-semidefinite) but not [positive definite](https://morrison-lab.github.io/lads/linear-algebra-definite-matrices.html#def-positive-definite) (compare [this example](https://morrison-lab.github.io/lads/linear-algebra-definite-matrices.html#exm-positive-semidefinite)). If $X_1$ is [continuous](random-variables.llms.md#def-continuous-rv), $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{X}}\vphantom{X}}$ has no [joint density](joint-conditional.llms.md#thm-no-joint-density-diagonal).

> **NOTE:**
>
> **Corollary 3 (Independent components give a diagonal variance matrix)**
>
> Let $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{X}}\vphantom{X}}= {(X_1, \ldots, X_p)}^{\top}$ be a [random vector](random-vectors.llms.md#def-random-vector) whose components are each [discrete](random-variables.llms.md#def-discrete-rv) or [continuous](random-variables.llms.md#def-continuous-rv), with:
>
> - ${\mathbb{E}\mathopen{}\left[X_i^2\right]\mathclose{}} < \infty$ for every $i$, and
> - $X_i$ and $X_j$ [independent](independence.llms.md#def-indpt) for every two different [indices](https://morrison-lab.github.io/mcs/chapters/subsets.html#def-index-set) $i \neq j$.
>
> Then the [variance matrix](#def-cov-vec-x) ${\operatorname{Var}\mathopen{}\left(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{X}}\vphantom{X}}\right)\mathclose{}}$ is [diagonal](https://morrison-lab.github.io/lads/linear-algebra-special-matrices.html#def-diagonal-matrix), and its [diagonal entries](https://morrison-lab.github.io/lads/linear-algebra-matrices.html#def-diagonal-entry) are the [variances](variance-covariance.llms.md#def-variance) ${\operatorname{Var}\mathopen{}\left(X_1\right)\mathclose{}}, \ldots, {\operatorname{Var}\mathopen{}\left(X_p\right)\mathclose{}}$:
>
> $${\operatorname{Var}\mathopen{}\left(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{X}}\vphantom{X}}\right)\mathclose{}} = \begin{pmatrix}
>   {\operatorname{Var}\mathopen{}\left(X_1\right)\mathclose{}} & \cdots & 0 \\
>   \vdots & \ddots & \vdots \\
>   0 & \cdots & {\operatorname{Var}\mathopen{}\left(X_p\right)\mathclose{}}
> \end{pmatrix}
> \tag{11}$$

> **NOTE:**
>
> *Proof*. By [Definition 1](#def-cov-vec-x), the $(i,j)$-th entry of ${\operatorname{Var}\mathopen{}\left(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{X}}\vphantom{X}}\right)\mathclose{}}$ is ${\operatorname{Cov}\mathopen{}\left(X_i, X_j\right)\mathclose{}}$. For $i \neq j$, $X_i$ and $X_j$ are [independent](independence.llms.md#def-indpt), so ${\operatorname{Cov}\mathopen{}\left(X_i, X_j\right)\mathclose{}} = 0$ by [Theorem: Independent random variables have zero covariance](covariance.llms.md#thm-indpt-uncorrelated). The $(i,i)$-th entry is ${\operatorname{Cov}\mathopen{}\left(X_i, X_i\right)\mathclose{}} = {\operatorname{Var}\mathopen{}\left(X_i\right)\mathclose{}}$ by [Lemma: The covariance of a variable with itself is its variance](covariance.llms.md#lem-cov-xx).

# 4 Precision matrices

> **NOTE:**
>
> **Definition 2 (Concentration matrix, precision matrix)** Let $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{X}}\vphantom{X}}$ be a $p \times 1$ [random vector](random-variables.llms.md#def-random-variable) whose [variance matrix](#def-cov-vec-x) ${\operatorname{Var}\mathopen{}\left(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{X}}\vphantom{X}}\right)\mathclose{}}$ [is positive definite](https://morrison-lab.github.io/lads/linear-algebra-definite-matrices.html#def-positive-definite). The **concentration matrix** $\mathbf{K}(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{X}}\vphantom{X}})$ of $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{X}}\vphantom{X}}$ is the [inverse](https://morrison-lab.github.io/lads/linear-algebra-special-matrices.html#def-matrix-inverse) of ${\operatorname{Var}\mathopen{}\left(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{X}}\vphantom{X}}\right)\mathclose{}}$:
>
> $$\mathbf{K}(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{X}}\vphantom{X}}) \stackrel{\text{def}}{=}{\mathopen{}\left({\operatorname{Var}\mathopen{}\left(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{X}}\vphantom{X}}\right)\mathclose{}}\right)\mathclose{}}^{-1}.
> \tag{12}$$
>
> The concentration matrix is also called the **precision matrix** [\[2\]](#ref-wikipedia_precision_statistics).

> **NOTE:**
>
> **Example 5 (The concentration matrix of two standardized variables)**
>
> Let $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{X}}\vphantom{X}}= {(X_1, X_2)}^{\top}$ be a [random vector](random-variables.llms.md#def-random-variable), with any [joint distribution](random-variables.llms.md#def-distribution), whose [variance matrix](#def-cov-vec-x) is
>
> $${\operatorname{Var}\mathopen{}\left(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{X}}\vphantom{X}}\right)\mathclose{}} = \begin{pmatrix}1 & \rho \\ \rho & 1\end{pmatrix}
> \tag{13}$$
>
> with $\mathopen{}\left|\rho\right|\mathclose{} < 1$, so that $X_1$ and $X_2$ each have [variance](variance-covariance.llms.md#def-variance) 1 and [correlation](covariance.llms.md#def-correlation) $\rho$. This [matrix](https://morrison-lab.github.io/lads/linear-algebra-matrices.html#def-matrix) [is positive definite](https://morrison-lab.github.io/lads/linear-algebra-definite-matrices.html#def-positive-definite): for every nonzero vector $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{a}}\vphantom{a}}= {(a_1, a_2)}^{\top}$,
>
> $$\begin{aligned}
> {\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{a}}\vphantom{a}}}^{\top} {\operatorname{Var}\mathopen{}\left(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{X}}\vphantom{X}}\right)\mathclose{}} \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{a}}\vphantom{a}}
> &= a_1^2 + 2 \rho a_1 a_2 + a_2^2
> && \text{(multiply out)} \\
> &= (a_1 + \rho a_2)^2 + (1 - \rho^2) a_2^2
> && \text{(complete the square)} \\
> &> 0
> && \text{(} \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{a}}\vphantom{a}}\text{ is nonzero)}
> \end{aligned}
> \tag{14}$$
>
> The last step holds because $1 - \rho^2$ is positive, and $a_1$ is not $0$ if $a_2$ is.
>
> The [concentration matrix](#def-precision-matrix) of $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{X}}\vphantom{X}}$ is
>
> $$\mathbf{K}(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{X}}\vphantom{X}}) = \frac{1}{1 - \rho^2} \begin{pmatrix}1 & -\rho \\ -\rho & 1\end{pmatrix}.
> \tag{15}$$
>
> This [matrix](https://morrison-lab.github.io/lads/linear-algebra-matrices.html#def-matrix) is the [inverse](https://morrison-lab.github.io/lads/linear-algebra-special-matrices.html#def-matrix-inverse) of ${\operatorname{Var}\mathopen{}\left(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{X}}\vphantom{X}}\right)\mathclose{}}$, because
>
> $$\begin{aligned}
> &\begin{pmatrix}1 & \rho \\ \rho & 1\end{pmatrix} \cdot \frac{1}{1 - \rho^2} \begin{pmatrix}1 & -\rho \\ -\rho & 1\end{pmatrix} \\
> &= \frac{1}{1 - \rho^2} \begin{pmatrix}1 - \rho^2 & -\rho + \rho \\ \rho - \rho & -\rho^2 + 1\end{pmatrix}
> && \text{(multiply the matrices)} \\
> &= \mathbf{I}_2
> && \text{(simplify)}
> \end{aligned}
> \tag{16}$$
>
> The [off-diagonal entries](https://morrison-lab.github.io/lads/linear-algebra-matrix-multiplication.html#def-off-diagonal-entry) have the opposite sign of $\rho$. Each [diagonal entry](https://morrison-lab.github.io/lads/linear-algebra-matrix-multiplication.html#def-diagonal-entry), $1 / (1 - \rho^2)$, is at least the [precision](variance-covariance.llms.md#def-precision) $1 / {\operatorname{Var}\mathopen{}\left(X_1\right)\mathclose{}} = 1$ of $X_1$ alone, and it grows indefinitely as $\mathopen{}\left|\rho\right|\mathclose{} \to 1$. If $\rho = 0$, then $\mathbf{K}(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{X}}\vphantom{X}})$ is the [identity matrix](https://morrison-lab.github.io/lads/linear-algebra-matrix-multiplication.html#def-identity-matrix), which is [diagonal](https://morrison-lab.github.io/lads/linear-algebra-special-matrices.html#def-diagonal-matrix) like ${\operatorname{Var}\mathopen{}\left(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{X}}\vphantom{X}}\right)\mathclose{}}$ (compare [independent components give a diagonal variance matrix](#cor-vcov-indpt-diagonal)).

> **NOTE:**
>
> *Remark 1* (The precision is the one-variable concentration matrix).
>
> When $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{X}}\vphantom{X}}$ has a single entry ($p = 1$), its [variance matrix](#def-cov-vec-x) is the $1 \times 1$ [matrix](https://morrison-lab.github.io/lads/linear-algebra-matrices.html#def-matrix) holding ${\operatorname{Var}\mathopen{}\left(X_1\right)\mathclose{}}$, so its [concentration matrix](#def-precision-matrix) is the $1 \times 1$ matrix holding the [precision](variance-covariance.llms.md#def-precision) $\kappa(X_1)$ [\[2\]](#ref-wikipedia_precision_statistics). This one-variable case is why the precision and the concentration matrix are written with one letter in its Greek and Latin forms, $\kappa$ and $\mathbf{K}$. Authors do not usually call the [scalar](https://morrison-lab.github.io/lads/linear-algebra-vectors.html#def-scalar) precision a “concentration”, but some call a parameter that plays the role of a precision a concentration parameter: the concentration parameter of the von Mises [distribution](random-variables.llms.md#def-distribution) “is analogous to the inverse [variance](variance-covariance.llms.md#def-variance) (precision) for the Gaussian” [\[3, Sec. 2.3.8\]](#ref-bishop2006prml), page 108.

# 5 The Cauchy-Schwarz inequality

> **NOTE:**
>
> **Exercise 1 (Ruling out a mean of a product)**
>
> Let $X$ and $Y$ be the errors of two instruments for the same quantity, with ${\mathbb{E}\mathopen{}\left[X^2\right]\mathclose{}} = 4$ and ${\mathbb{E}\mathopen{}\left[Y^2\right]\mathclose{}} = 9$. A report says that ${\mathbb{E}\mathopen{}\left[XY\right]\mathclose{}} = 7$.
>
> A [square](https://morrison-lab.github.io/mds/algebra-basics.html#def-square) such as $\mathopen{}\left(\frac{X}{2} - \frac{Y}{3}\right)\mathclose{}^2$ is never negative.
>
> Use its [expectation](expectation.llms.md#def-expectation) to show that the report is wrong.

> **NOTE:**
>
> *Solution 1*.
>
> The [random variable](random-variables.llms.md#def-random-variable) $\mathopen{}\left(\frac{X}{2} - \frac{Y}{3}\right)\mathclose{}^2$ is never negative, so its [expectation](expectation.llms.md#def-expectation) is not negative either:
>
> $$\begin{aligned}
> 0
> &\le {\mathbb{E}\mathopen{}\left[\mathopen{}\left(\frac{X}{2} - \frac{Y}{3}\right)\mathclose{}^2\right]\mathclose{}}
> && \text{(a square is not negative)} \\
> &= {\mathbb{E}\mathopen{}\left[\frac{X^2}{4} - \frac{XY}{3} + \frac{Y^2}{9}\right]\mathclose{}}
> && \text{(expand the square)} \\
> &= \frac{{\mathbb{E}\mathopen{}\left[X^2\right]\mathclose{}}}{4} - \frac{{\mathbb{E}\mathopen{}\left[XY\right]\mathclose{}}}{3} + \frac{{\mathbb{E}\mathopen{}\left[Y^2\right]\mathclose{}}}{9}
> && \text{(linearity of expectation)} \\
> &= 2 - \frac{{\mathbb{E}\mathopen{}\left[XY\right]\mathclose{}}}{3}
> && \text{(substitute } 4 \text{ and } 9 \text{)}
> \end{aligned}
> \tag{17}$$
>
> So ${\mathbb{E}\mathopen{}\left[XY\right]\mathclose{}}$ is at most $6$. The reported value $7$ is too large.

> **NOTE:**
>
> **Theorem 5 (Cauchy-Schwarz inequality for random variables: the mean of an absolute product is at most the product of the root mean squares)**
>
> Let $X$ and $Y$ be [random variables](random-variables.llms.md#def-random-variable) whose [squares](https://morrison-lab.github.io/mds/algebra-basics.html#def-square) have [expectations](expectation.llms.md#def-expectation) ${\mathbb{E}\mathopen{}\left[X^2\right]\mathclose{}}$ and ${\mathbb{E}\mathopen{}\left[Y^2\right]\mathclose{}}$ that are less than $\infty$. The [absolute value](https://morrison-lab.github.io/mds/algebra-basics.html#def-absolute-value) $\mathopen{}\left|XY\right|\mathclose{}$ of their product has a mean ${\mathbb{E}\mathopen{}\left[\mathopen{}\left|XY\right|\mathclose{}\right]\mathclose{}}$ that is at most the product of the [square roots](https://morrison-lab.github.io/mds/algebra-basics.html#def-square-root) of ${\mathbb{E}\mathopen{}\left[X^2\right]\mathclose{}}$ and ${\mathbb{E}\mathopen{}\left[Y^2\right]\mathclose{}}$ [\[1, Equation 21.16\]](#ref-billingsley1995probability) [\[4\]](#ref-wikipedia_cauchy_schwarz):
>
> $${\mathbb{E}\mathopen{}\left[\mathopen{}\left|XY\right|\mathclose{}\right]\mathclose{}} \le \sqrt{{\mathbb{E}\mathopen{}\left[X^2\right]\mathclose{}}} \cdot\sqrt{{\mathbb{E}\mathopen{}\left[Y^2\right]\mathclose{}}}
> \tag{18}$$

> **NOTE:**
>
> *Proof*. Let $s \stackrel{\text{def}}{=}\sqrt{{\mathbb{E}\mathopen{}\left[X^2\right]\mathclose{}}}$ and $t \stackrel{\text{def}}{=}\sqrt{{\mathbb{E}\mathopen{}\left[Y^2\right]\mathclose{}}}$.
>
> *One of them is 0.* If $s = 0$, then $X^2$ is $0$ with [probability](probability-basics.llms.md#def-probability) $1$, by [Theorem: The mean of a nonnegative random variable is 0 exactly when the variable is 0 with probability 1](expectation.llms.md#thm-zero-mean). So $\mathopen{}\left|XY\right|\mathclose{}$ is $0$ with probability $1$ too, and its mean is $0$ by [Theorem: The mean of a nonnegative random variable is 0 exactly when the variable is 0 with probability 1](expectation.llms.md#thm-zero-mean) again. Both sides of [Equation 18](#eq-cauchy-schwarz-expectation) are then $0$. The case $t = 0$ is the same with $X$ and $Y$ exchanged.
>
> *Both are positive.* The [square](https://morrison-lab.github.io/mds/algebra-basics.html#def-square) of $\frac{\mathopen{}\left|X\right|\mathclose{}}{s} - \frac{\mathopen{}\left|Y\right|\mathclose{}}{t}$ is never negative. [Expand](https://morrison-lab.github.io/mds/algebra-polynomials.html#def-expand-product) it:
>
> $$\begin{aligned}
> 0
> &\le \mathopen{}\left(\frac{\mathopen{}\left|X\right|\mathclose{}}{s} - \frac{\mathopen{}\left|Y\right|\mathclose{}}{t}\right)\mathclose{}^2
> && \text{(a square is not negative)} \\
> &= \frac{X^2}{s^2} - \frac{2 \mathopen{}\left|XY\right|\mathclose{}}{s t} + \frac{Y^2}{t^2}
> && \text{(expand the square)}
> \end{aligned}
> \tag{19}$$
>
> Move the middle [term](https://morrison-lab.github.io/mds/algebra-sums.html#def-term) to the other side and multiply by $\frac{1}{2}$:
>
> $$\frac{\mathopen{}\left|XY\right|\mathclose{}}{s t} \le \frac{1}{2} \mathopen{}\left(\frac{X^2}{s^2} + \frac{Y^2}{t^2}\right)\mathclose{}
> \tag{20}$$
>
> The right side has an [expectation](expectation.llms.md#def-expectation) less than $\infty$. The left side is never negative and never larger than the right side. So its expectation is less than $\infty$ too. That expectation is at most the [expectation of](expectation.llms.md#def-expectation) the right side:
>
> $$\begin{aligned}
> \frac{{\mathbb{E}\mathopen{}\left[\mathopen{}\left|XY\right|\mathclose{}\right]\mathclose{}}}{s t}
> &\le \frac{1}{2} \mathopen{}\left(\frac{{\mathbb{E}\mathopen{}\left[X^2\right]\mathclose{}}}{s^2} + \frac{{\mathbb{E}\mathopen{}\left[Y^2\right]\mathclose{}}}{t^2}\right)\mathclose{}
> && \text{(linearity of expectation)} \\
> &= \frac{1}{2} (1 + 1)
> && \text{(definitions of } s \text{ and } t \text{)} \\
> &= 1
> && \text{(add)}
> \end{aligned}
> \tag{21}$$
>
> Multiply both sides by $s t$.

> **NOTE:**
>
> **Example 6 (The mean product of two binary variables is below the Cauchy-Schwarz limit)**
>
> In [Example: Covariance of a binary exposure and outcome](covariance.llms.md#exm-alt-cov), the [random variables](random-variables.llms.md#def-random-variable) $X$ and $Y$ take the values $0$ and $1$. Their [expectations](expectation.llms.md#def-expectation) are $0.5$ and $0.7$, and the mean of their product is $0.4$.
>
> A number that is $0$ or $1$ is its own [square](https://morrison-lab.github.io/mds/algebra-basics.html#def-square), so ${\mathbb{E}\mathopen{}\left[X^2\right]\mathclose{}} = 0.5$ and ${\mathbb{E}\mathopen{}\left[Y^2\right]\mathclose{}} = 0.7$. The product $XY$ is never negative, so ${\mathbb{E}\mathopen{}\left[\mathopen{}\left|XY\right|\mathclose{}\right]\mathclose{}} = {\mathbb{E}\mathopen{}\left[XY\right]\mathclose{}}$. [Theorem 5](#thm-cauchy-schwarz-expectation) allows a mean product up to:
>
> $$\begin{aligned}
> \sqrt{{\mathbb{E}\mathopen{}\left[X^2\right]\mathclose{}}} \cdot\sqrt{{\mathbb{E}\mathopen{}\left[Y^2\right]\mathclose{}}}
> &= \sqrt{0.5} \cdot\sqrt{0.7}
> && \text{(substitute)} \\
> &\approx 0.592
> && \text{(multiply)}
> \end{aligned}
> \tag{22}$$
>
> The mean product $0.4$ is below $0.592$.

> **NOTE:**
>
> *Remark 2* (The inequality for vectors). The [Cauchy-Schwarz inequality for vectors](https://morrison-lab.github.io/lads/linear-algebra-inner-products.html#thm-cauchy-schwarz) has a similar form. It [bounds](https://morrison-lab.github.io/mcs/chapters/subsets.html#def-bound) the [absolute value](https://morrison-lab.github.io/mds/algebra-basics.html#def-absolute-value) of a [dot product](https://morrison-lab.github.io/lads/linear-algebra-vectors.html#def-dot-product). [Theorem 5](#thm-cauchy-schwarz-expectation) bounds the [expectation of](expectation.llms.md#def-expectation) the absolute value of a product.

> **NOTE:**
>
> **Theorem 6 (A covariance is at most the product of the standard deviations in absolute value)**
>
> Let $X$ and $Y$ be [random variables](random-variables.llms.md#def-random-variable) whose [squares](https://morrison-lab.github.io/mds/algebra-basics.html#def-square) have [expectations](expectation.llms.md#def-expectation) ${\mathbb{E}\mathopen{}\left[X^2\right]\mathclose{}}$ and ${\mathbb{E}\mathopen{}\left[Y^2\right]\mathclose{}}$ that are less than $\infty$. Then their [covariance](covariance.llms.md#def-cov) ${\operatorname{Cov}\mathopen{}\left(X,Y\right)\mathclose{}}$ is a [real number](https://morrison-lab.github.io/mcs/chapters/sets.html#def-real-numbers), and its [absolute value](https://morrison-lab.github.io/mds/algebra-basics.html#def-absolute-value) is at most the product of their [standard deviations](variance-covariance.llms.md#def-sd) ${\operatorname{SD}\mathopen{}\left(X\right)\mathclose{}}$ and ${\operatorname{SD}\mathopen{}\left(Y\right)\mathclose{}}$ [\[4\]](#ref-wikipedia_cauchy_schwarz):
>
> $$\mathopen{}\left|{\operatorname{Cov}\mathopen{}\left(X,Y\right)\mathclose{}}\right|\mathclose{} \le {\operatorname{SD}\mathopen{}\left(X\right)\mathclose{}} \cdot{\operatorname{SD}\mathopen{}\left(Y\right)\mathclose{}}
> \tag{23}$$

> **NOTE:**
>
> *Proof*. *Both [expectations](expectation.llms.md#def-expectation) are [real numbers](https://morrison-lab.github.io/mcs/chapters/sets.html#def-real-numbers).* Apply [Theorem 5](#thm-cauchy-schwarz-expectation) to $X$ and the constant $1$. It gives ${\mathbb{E}\mathopen{}\left[\mathopen{}\left|X\right|\mathclose{}\right]\mathclose{}} \le \sqrt{{\mathbb{E}\mathopen{}\left[X^2\right]\mathclose{}}}$, which is less than $\infty$. So ${\mathbb{E}\mathopen{}\left[X\right]\mathclose{}}$ is a real number, and ${\mathbb{E}\mathopen{}\left[Y\right]\mathclose{}}$ is one for the same reason.
>
> *The [covariance](covariance.llms.md#def-cov) has the [bound](https://morrison-lab.github.io/mcs/chapters/subsets.html#def-bound).* Let $U \stackrel{\text{def}}{=}{\mathopen{}\left(X - {\mathbb{E}\mathopen{}\left[X\right]\mathclose{}}\right)\mathclose{}}$ and $V \stackrel{\text{def}}{=}{\mathopen{}\left(Y - {\mathbb{E}\mathopen{}\left[Y\right]\mathclose{}}\right)\mathclose{}}$ be the two [deviations](variance-covariance.llms.md#def-deviation). By the [definition](https://morrison-lab.github.io/mcs/chapters/direct-proof.html#def-definition) of the [standard deviation](variance-covariance.llms.md#def-sd), $\sqrt{{\mathbb{E}\mathopen{}\left[U^2\right]\mathclose{}}}$ is ${\operatorname{SD}\mathopen{}\left(X\right)\mathclose{}}$ and $\sqrt{{\mathbb{E}\mathopen{}\left[V^2\right]\mathclose{}}}$ is ${\operatorname{SD}\mathopen{}\left(Y\right)\mathclose{}}$. The [simplified expression for variance](variance-covariance.llms.md#thm-variance) makes ${\mathbb{E}\mathopen{}\left[U^2\right]\mathclose{}}$ equal to ${\mathbb{E}\mathopen{}\left[X^2\right]\mathclose{}} - {\mathopen{}\left({\mathbb{E}\mathopen{}\left[X\right]\mathclose{}}\right)\mathclose{}}^{2}$, which is less than $\infty$. The same is true of ${\mathbb{E}\mathopen{}\left[V^2\right]\mathclose{}}$, so [Theorem 5](#thm-cauchy-schwarz-expectation) applies to $U$ and $V$. It shows that ${\mathbb{E}\mathopen{}\left[\mathopen{}\left|U V\right|\mathclose{}\right]\mathclose{}}$ is less than $\infty$, so the [expectation of](expectation.llms.md#def-expectation) $U V$ is a real number. It is the covariance, and [Theorem: The absolute value of an expectation is at most the expectation of the absolute value](expectation.llms.md#thm-abs-expectation) gives the first [inequality](https://morrison-lab.github.io/mcs/chapters/divisibility.html#def-inequality):
>
> $$\begin{aligned}
> \mathopen{}\left|{\operatorname{Cov}\mathopen{}\left(X,Y\right)\mathclose{}}\right|\mathclose{}
> &= \mathopen{}\left|{\mathbb{E}\mathopen{}\left[U V\right]\mathclose{}}\right|\mathclose{}
> && \text{(definition of covariance)} \\
> &\le {\mathbb{E}\mathopen{}\left[\mathopen{}\left|U V\right|\mathclose{}\right]\mathclose{}}
> && \text{(absolute value of an expectation)} \\
> &\le \sqrt{{\mathbb{E}\mathopen{}\left[U^2\right]\mathclose{}}} \cdot\sqrt{{\mathbb{E}\mathopen{}\left[V^2\right]\mathclose{}}}
> && \text{(Cauchy-Schwarz inequality)} \\
> &= {\operatorname{SD}\mathopen{}\left(X\right)\mathclose{}} \cdot{\operatorname{SD}\mathopen{}\left(Y\right)\mathclose{}}
> && \text{(definition of standard deviation)}
> \end{aligned}
> \tag{24}$$

> **NOTE:**
>
> **Example 7 (The covariance of two binary variables is inside its bound)**
>
> The two variables in [Example: Covariance of a binary exposure and outcome](covariance.llms.md#exm-alt-cov) have the [covariance](covariance.llms.md#def-cov) $0.05$. As [Example: Correlation of a binary exposure and outcome](covariance.llms.md#exm-correlation) says, their [variances](variance-covariance.llms.md#def-variance) are $0.25$ and $0.21$. [Theorem 6](#thm-covariance-bound) allows a covariance with an [absolute value](https://morrison-lab.github.io/mds/algebra-basics.html#def-absolute-value) up to:
>
> $$\begin{aligned}
> {\operatorname{SD}\mathopen{}\left(X\right)\mathclose{}} \cdot{\operatorname{SD}\mathopen{}\left(Y\right)\mathclose{}}
> &= \sqrt{0.25} \cdot\sqrt{0.21}
> && \text{(square roots of the variances)} \\
> &\approx 0.229
> && \text{(multiply)}
> \end{aligned}
> \tag{25}$$
>
> The covariance $0.05$ is inside this [bound](https://morrison-lab.github.io/mcs/chapters/subsets.html#def-bound).

# 6 Bounds on the correlation

> **NOTE:**
>
> **Theorem 7 (Correlation lies between** $-1$ and $1$)
>
> Let $X$ and $Y$ be two [random variables](random-variables.llms.md#def-random-variable) whose [variances](variance-covariance.llms.md#def-variance) are positive [real numbers](https://morrison-lab.github.io/mcs/chapters/sets.html#def-real-numbers). Then their [correlation](covariance.llms.md#def-correlation) ${\operatorname{Cor}\mathopen{}\left(X,Y\right)\mathclose{}}$ lies in $[-1, 1]$ [\[5\]](#ref-CaseBerg01):
>
> $$-1 \le {\operatorname{Cor}\mathopen{}\left(X,Y\right)\mathclose{}} \le 1$$

> **NOTE:**
>
> *Proof*. Let $\sigma_X \stackrel{\text{def}}{=}{\operatorname{SD}\mathopen{}\left(X\right)\mathclose{}}$ and $\sigma_Y \stackrel{\text{def}}{=}{\operatorname{SD}\mathopen{}\left(Y\right)\mathclose{}}$ be the [standard deviations](variance-covariance.llms.md#def-sd), which are positive. Take either sign $\pm$ throughout. A [variance](variance-covariance.llms.md#def-variance) is the [expectation](expectation.llms.md#def-expectation) of a squared [deviation](variance-covariance.llms.md#def-deviation), a non-negative [random variable](random-variables.llms.md#def-random-variable), so it is non-negative. Applying [Corollary 1](#cor-var-lincom2) with $a = 1/\sigma_X$ and $b = \pm 1/\sigma_Y$, where $\sigma^2_X = {\operatorname{Var}\mathopen{}\left(X\right)\mathclose{}}$ and $\sigma^2_Y = {\operatorname{Var}\mathopen{}\left(Y\right)\mathclose{}}$:
>
> $$\begin{aligned}
> 0
> &\le {\operatorname{Var}\mathopen{}\left(\frac{X}{\sigma_X} \pm \frac{Y}{\sigma_Y}\right)\mathclose{}}
> && \text{(a variance is non-negative)} \\
> &= \frac{{\operatorname{Var}\mathopen{}\left(X\right)\mathclose{}}}{\sigma_X^2} + \frac{{\operatorname{Var}\mathopen{}\left(Y\right)\mathclose{}}}{\sigma_Y^2} \pm \frac{2 {\operatorname{Cov}\mathopen{}\left(X,Y\right)\mathclose{}}}{\sigma_X \sigma_Y}
> && \text{(variance of a sum)} \\
> &= 1 + 1 \pm \frac{2 {\operatorname{Cov}\mathopen{}\left(X,Y\right)\mathclose{}}}{\sigma_X \sigma_Y}
> && \text{(standard deviations)} \\
> &= 2 \pm 2 {\operatorname{Cor}\mathopen{}\left(X,Y\right)\mathclose{}}
> && \text{(definition of correlation)}
> \end{aligned}
> \tag{26}$$
>
> With the $+$ sign, $0 \le 2 + 2 {\operatorname{Cor}\mathopen{}\left(X,Y\right)\mathclose{}}$ gives ${\operatorname{Cor}\mathopen{}\left(X,Y\right)\mathclose{}} \ge -1$. With the $-$ sign, $0 \le 2 - 2 {\operatorname{Cor}\mathopen{}\left(X,Y\right)\mathclose{}}$ gives ${\operatorname{Cor}\mathopen{}\left(X,Y\right)\mathclose{}} \le 1$.

> **NOTE:**
>
> **Example 8 (Correlation of horsepower and fuel economy)** The Auto data record the horsepower and fuel economy (miles per gallon) of 392 car models sold between 1970 and 1982. They come from the StatLib library at Carnegie Mellon University and ship with the book *An Introduction to Statistical Learning*, in the Python package [`ISLP`](https://islp.readthedocs.io/) (`ISLP.load_data("Auto")`) and the R package [`ISLR2`](https://cran.r-project.org/package=ISLR2) (`ISLR2::Auto`). This site has a copy at [`data/auto.csv`](data/auto.csv), and both code tabs below read that file.
>
> Choose one car at random, each with the same [probability](probability-basics.llms.md#def-probability), and let $X$ be its horsepower and $Y$ its miles per gallon. Then each [expectation](expectation.llms.md#def-expectation) in the [definitions](https://morrison-lab.github.io/mcs/chapters/direct-proof.html#def-definition) of the [variance](variance-covariance.llms.md#def-variance) and the [covariance](covariance.llms.md#def-cov) is an average over the cars in the data, and [Definition: Correlation](covariance.llms.md#def-correlation) gives their [correlation](covariance.llms.md#def-correlation). The code below computes each part of the definition directly.
>
> ## Python
>
> ``` python
> import numpy as np
> import pandas as pd
>
> auto = pd.read_csv("data/auto.csv")
> x = auto["horsepower"].to_numpy(dtype=float)
> y = auto["mpg"].to_numpy(dtype=float)
>
> cov_xy = np.mean((x - x.mean()) * (y - y.mean()))
> sd_x = np.sqrt(np.mean((x - x.mean()) ** 2))
> sd_y = np.sqrt(np.mean((y - y.mean()) ** 2))
>
> pd.Series({
>     "Cov(X, Y)": cov_xy,
>     "SD(X)": sd_x,
>     "SD(Y)": sd_y,
>     "Cor(X, Y)": cov_xy / (sd_x * sd_y),
> })
> #> Cov(X, Y)   -233.261349
> #> SD(X)         38.442033
> #> SD(Y)          7.795046
> #> Cor(X, Y)     -0.778427
> #> dtype: float64
> ```
>
> ## R
>
> ``` downlit
> auto <- read.csv("data/auto.csv")
> x <- auto$horsepower
> y <- auto$mpg
>
> cov_xy <- mean((x - mean(x)) * (y - mean(y)))
> sd_x <- sqrt(mean((x - mean(x))^2))
> sd_y <- sqrt(mean((y - mean(y))^2))
>
> c(
>   "Cov(X, Y)" = cov_xy,
>   "SD(X)" = sd_x,
>   "SD(Y)" = sd_y,
>   "Cor(X, Y)" = cov_xy / (sd_x * sd_y)
> )
> #>    Cov(X, Y)        SD(X)        SD(Y)    Cor(X, Y) 
> #> -233.2613494   38.4420327    7.7950458   -0.7784268
> ```
>
> [Figure 2](#fig-cor-auto) plots each car’s miles per gallon against its horsepower.
>
> Show code
>
> ``` downlit
> tibble::tibble(x, y) |>
>   ggplot2::ggplot(ggplot2::aes(x = x, y = y)) +
>   ggplot2::geom_point(alpha = 0.4, size = 2) +
>   ggplot2::labs(x = "horsepower", y = "miles per gallon") +
>   ggplot2::theme_minimal()
> ```
>
> > **NOTE:**
> >
> > [![A scatter plot of miles per gallon on the vertical axis against horsepower on the horizontal axis. The points slope downward from the upper left to the lower right and curve toward a flat floor.](covariance-matrix_files/figure-html/fig-cor-auto-1.png)](covariance-matrix_files/figure-html/fig-cor-auto-1.png "Figure 2: Miles per gallon against horsepower for the cars in the Auto data. Cars with more horsepower tend to have lower fuel economy.")
> >
> > Figure 2: Miles per gallon against horsepower for the cars in the Auto data. Cars with more horsepower tend to have lower fuel economy.
>
> The [covariance](covariance.llms.md#def-cov) is -233.3, in units of horsepower times miles per gallon. It is negative, so cars with more horsepower than average tend to have lower fuel economy than average. Dividing by the two [standard deviations](variance-covariance.llms.md#def-sd), 38.4 horsepower and 7.8 miles per gallon, removes the units and gives a [correlation](covariance.llms.md#def-correlation) of -0.78, which lies between $-1$ and $1$ as [Theorem 7](#thm-cor-bounds) requires. The same value comes from R’s built-in `cor(x, y)`, because the correlation computed from the data divides the covariance and both standard deviations by the same count, which cancels.

> **NOTE:**
>
> **Exercise 2 (Finding the correlation of one temperature in two units)**
>
> Let $X$ be the temperature in Celsius at noon on a [random](probability-basics.llms.md#def-random-choice) day, with [variance](variance-covariance.llms.md#def-variance) ${\operatorname{Var}\mathopen{}\left(X\right)\mathclose{}} = 25$. The same temperature in Fahrenheit is $Y = 32 + 1.8 X$.
>
> Compute the [correlation](covariance.llms.md#def-correlation) ${\operatorname{Cor}\mathopen{}\left(X,Y\right)\mathclose{}}$.

> **NOTE:**
>
> *Solution 2*.
>
> The [deviation](variance-covariance.llms.md#def-deviation) of $Y$ from its [expectation](expectation.llms.md#def-expectation) is $1.8$ times the deviation of $X$, because ${\mathbb{E}\mathopen{}\left[Y\right]\mathclose{}} = 32 + 1.8 {\mathbb{E}\mathopen{}\left[X\right]\mathclose{}}$. So ${\operatorname{Var}\mathopen{}\left(Y\right)\mathclose{}} = 1.8^2 \cdot 25$ and ${\operatorname{Cov}\mathopen{}\left(X,Y\right)\mathclose{}} = 1.8 \cdot 25$:
>
> $$\begin{aligned}
> {\operatorname{Cor}\mathopen{}\left(X,Y\right)\mathclose{}}
> &= \frac{{\operatorname{Cov}\mathopen{}\left(X,Y\right)\mathclose{}}}{{\operatorname{SD}\mathopen{}\left(X\right)\mathclose{}} \, {\operatorname{SD}\mathopen{}\left(Y\right)\mathclose{}}}
> && \text{(definition of correlation)} \\
> &= \frac{1.8 \cdot 25}{5 \cdot(1.8 \cdot 5)}
> && \text{(substitute)} \\
> &= 1
> && \text{(divide)}
> \end{aligned}
> \tag{27}$$

> **NOTE:**
>
> **Theorem 8 (A correlation is 1 or -1 exactly when one variable is an affine function of the other with probability 1)**
>
> Let $X$ and $Y$ be [random variables](random-variables.llms.md#def-random-variable) whose [variances](variance-covariance.llms.md#def-variance) are positive [real numbers](https://morrison-lab.github.io/mcs/chapters/sets.html#def-real-numbers). Their [correlation](covariance.llms.md#def-correlation) ${\operatorname{Cor}\mathopen{}\left(X,Y\right)\mathclose{}}$ is one or minus one [exactly when](https://morrison-lab.github.io/mcs/chapters/propositional-logic.html#def-biconditional) one variable is an [affine function](https://morrison-lab.github.io/mds/algebra-polynomials.html#def-affine-function) of the other whose [slope](https://morrison-lab.github.io/mds/algebra-polynomials.html#def-slope) is not zero, outside an [event](probability-basics.llms.md#def-event) of [probability](probability-basics.llms.md#def-probability) zero [\[5\]](#ref-CaseBerg01):
>
> $$\begin{aligned}
> &\mathopen{}\left(\mathopen{}\left|{\operatorname{Cor}\mathopen{}\left(X,Y\right)\mathclose{}}\right|\mathclose{} = 1\right)\mathclose{} \\
> &\iff \mathopen{}\left(\exists\, a \in \mathbb{R},\, b \ne 0 : \Pr(Y = a + b X) = 1\right)\mathclose{}
> \end{aligned}
> \tag{28}$$
>
> The correlation is then $1$ for a positive slope $b$, and $-1$ for a negative slope $b$.

> **NOTE:**
>
> *Proof*. *A [correlation](covariance.llms.md#def-correlation) of 1 or -1 gives an [affine function](https://morrison-lab.github.io/mds/algebra-polynomials.html#def-affine-function).* Let $s \stackrel{\text{def}}{=}{\operatorname{Cor}\mathopen{}\left(X,Y\right)\mathclose{}}$ be $1$ or $-1$. Its [square](https://morrison-lab.github.io/mds/algebra-basics.html#def-square) is then $1$. Compute a [variance](variance-covariance.llms.md#def-variance) with [Corollary 1](#cor-var-lincom2):
>
> $$\begin{aligned}
> &{\operatorname{Var}\mathopen{}\left(\frac{X}{{\operatorname{SD}\mathopen{}\left(X\right)\mathclose{}}} - s \cdot\frac{Y}{{\operatorname{SD}\mathopen{}\left(Y\right)\mathclose{}}}\right)\mathclose{}} \\
> &= \frac{{\operatorname{Var}\mathopen{}\left(X\right)\mathclose{}}}{{\operatorname{SD}\mathopen{}\left(X\right)\mathclose{}}^2} + s^2 \cdot\frac{{\operatorname{Var}\mathopen{}\left(Y\right)\mathclose{}}}{{\operatorname{SD}\mathopen{}\left(Y\right)\mathclose{}}^2} - 2 s \cdot\frac{{\operatorname{Cov}\mathopen{}\left(X,Y\right)\mathclose{}}}{{\operatorname{SD}\mathopen{}\left(X\right)\mathclose{}} \, {\operatorname{SD}\mathopen{}\left(Y\right)\mathclose{}}}
> && \text{(sum)} \\
> &= 1 + s^2 - 2 s \cdot\frac{{\operatorname{Cov}\mathopen{}\left(X,Y\right)\mathclose{}}}{{\operatorname{SD}\mathopen{}\left(X\right)\mathclose{}} \, {\operatorname{SD}\mathopen{}\left(Y\right)\mathclose{}}}
> && \text{(standard deviations)} \\
> &= 1 + s^2 - 2 s \cdot s
> && \text{(definition of } s \text{)} \\
> &= 0
> && \text{(} s^2 = 1 \text{)}
> \end{aligned}
> \tag{29}$$
>
> The square of this combination has a mean less than $\infty$. It is a [sum](https://morrison-lab.github.io/mds/algebra-sums.html#def-summation) of multiples of $X^2$, $XY$, and $Y^2$, and [Theorem 5](#thm-cauchy-schwarz-expectation) covers $XY$. A variable with variance $0$ [equals its expectation with probability 1](variance-covariance.llms.md#thm-variance-zero). Let $c$ be that [expectation](expectation.llms.md#def-expectation). So with probability $1$:
>
> $$\frac{X}{{\operatorname{SD}\mathopen{}\left(X\right)\mathclose{}}} - s \cdot\frac{Y}{{\operatorname{SD}\mathopen{}\left(Y\right)\mathclose{}}} = c
> \tag{30}$$
>
> Multiply by $s \cdot{\operatorname{SD}\mathopen{}\left(Y\right)\mathclose{}}$, replace $s^2$ by $1$, and leave $Y$ alone on the left side:
>
> $$Y = - s c \cdot{\operatorname{SD}\mathopen{}\left(Y\right)\mathclose{}} + s \cdot\frac{{\operatorname{SD}\mathopen{}\left(Y\right)\mathclose{}}}{{\operatorname{SD}\mathopen{}\left(X\right)\mathclose{}}} \cdot X
> \tag{31}$$
>
> The [slope](https://morrison-lab.github.io/mds/algebra-polynomials.html#def-slope) $b = s \cdot{\operatorname{SD}\mathopen{}\left(Y\right)\mathclose{}} / {\operatorname{SD}\mathopen{}\left(X\right)\mathclose{}}$ is not $0$.
>
> *An affine function gives a correlation of 1 or -1.* Let $Y = a + b X$ with probability $1$, where $b \ne 0$. Two variables that are equal with probability $1$ have the same expectation, so ${\mathbb{E}\mathopen{}\left[Y\right]\mathclose{}}$ is $a + b {\mathbb{E}\mathopen{}\left[X\right]\mathclose{}}$. With probability $1$, the [deviation](variance-covariance.llms.md#def-deviation) of $Y$ from its expectation is then $b$ times the deviation of $X$:
>
> $$Y - {\mathbb{E}\mathopen{}\left[Y\right]\mathclose{}} = b \mathopen{}\left(X - {\mathbb{E}\mathopen{}\left[X\right]\mathclose{}}\right)\mathclose{}
> \tag{32}$$
>
> So ${\operatorname{Cov}\mathopen{}\left(X,Y\right)\mathclose{}} = b {\operatorname{Var}\mathopen{}\left(X\right)\mathclose{}}$ and ${\operatorname{Var}\mathopen{}\left(Y\right)\mathclose{}} = b^2 {\operatorname{Var}\mathopen{}\left(X\right)\mathclose{}}$:
>
> $$\begin{aligned}
> {\operatorname{Cor}\mathopen{}\left(X,Y\right)\mathclose{}}
> &= \frac{{\operatorname{Cov}\mathopen{}\left(X,Y\right)\mathclose{}}}{{\operatorname{SD}\mathopen{}\left(X\right)\mathclose{}} \, {\operatorname{SD}\mathopen{}\left(Y\right)\mathclose{}}}
> && \text{(definition of correlation)} \\
> &= \frac{b {\operatorname{Var}\mathopen{}\left(X\right)\mathclose{}}}{{\operatorname{SD}\mathopen{}\left(X\right)\mathclose{}} \cdot\mathopen{}\left|b\right|\mathclose{} {\operatorname{SD}\mathopen{}\left(X\right)\mathclose{}}}
> && \text{(substitute)} \\
> &= \frac{b}{\mathopen{}\left|b\right|\mathclose{}}
> && \text{(cancel } {\operatorname{Var}\mathopen{}\left(X\right)\mathclose{}} = {\operatorname{SD}\mathopen{}\left(X\right)\mathclose{}}^2 \text{)}
> \end{aligned}
> \tag{33}$$
>
> The last value is $1$ for a positive $b$ and $-1$ for a negative $b$.

> **NOTE:**
>
> **Example 9 (A variable that determines another can have a correlation with it below 1)**
>
> Let $X$ be $0$, $1$, or $2$, each with [probability](probability-basics.llms.md#def-probability) $\frac{1}{3}$. [Figure 3](#fig-correlation-linear) compares two variables $Y$ that $X$ determines.
>
> - If $Y = 1 + 2 X$, then the [correlation](covariance.llms.md#def-correlation) is $1$, by [Theorem 8](#thm-correlation-linear) with $b = 2$.
> - If $Y = X^2$, then the three [points](https://morrison-lab.github.io/lads/linear-algebra-vectors.html#def-real-coordinate-space) are not on one [straight line](https://morrison-lab.github.io/mds/algebra-polynomials.html#def-affine-function). Each point has probability $\frac{1}{3}$, so $Y$ is on no such [line](https://morrison-lab.github.io/mds/algebra-polynomials.html#def-affine-function) with probability $1$. The correlation is then neither $1$ nor $-1$, by [Theorem 8](#thm-correlation-linear).
>
> To find the correlation of $X$ and $X^2$, compute the [covariance](covariance.llms.md#def-cov) and the two [variances](variance-covariance.llms.md#def-variance). Each [expectation](expectation.llms.md#def-expectation) is the mean of three values:
>
> $$\begin{aligned}
> {\mathbb{E}\mathopen{}\left[X\right]\mathclose{}} &= 1 \\
> {\mathbb{E}\mathopen{}\left[X^2\right]\mathclose{}} &= 5/3 \\
> {\mathbb{E}\mathopen{}\left[X^3\right]\mathclose{}} &= 3 \\
> {\mathbb{E}\mathopen{}\left[X^4\right]\mathclose{}} &= 17/3
> \end{aligned}
> \tag{34}$$
>
> The [covariance](covariance.llms.md#thm-alt-cov) is the [mean](expectation.llms.md#def-expectation) of $X \cdot X^2 = X^3$ minus the product of the two expectations:
>
> $$\begin{aligned}
> {\operatorname{Cov}\mathopen{}\left(X, X^2\right)\mathclose{}}
> &= 3 - 1 \cdot\frac{5}{3}
> && \text{(alternative formula for covariance)} \\
> &= \frac{4}{3}
> && \text{(subtract)}
> \end{aligned}
> \tag{35}$$
>
> Each [variance](variance-covariance.llms.md#thm-variance) is the mean of the [square](https://morrison-lab.github.io/mds/algebra-basics.html#def-square) minus the square of the mean:
>
> $$\begin{aligned}
> {\operatorname{Var}\mathopen{}\left(X\right)\mathclose{}}
> &= \frac{5}{3} - 1^2
> && \text{(simplified expression for variance)} \\
> &= \frac{2}{3}
> && \text{(subtract)}
> \end{aligned}
> \tag{36}$$
>
> $$\begin{aligned}
> {\operatorname{Var}\mathopen{}\left(X^2\right)\mathclose{}}
> &= \frac{17}{3} - \mathopen{}\left(\frac{5}{3}\right)\mathclose{}^2
> && \text{(simplified expression for variance)} \\
> &= \frac{26}{9}
> && \text{(subtract)}
> \end{aligned}
> \tag{37}$$
>
> Put them into the [definition](https://morrison-lab.github.io/mcs/chapters/direct-proof.html#def-definition) of the [correlation](covariance.llms.md#def-correlation):
>
> $$\begin{aligned}
> {\operatorname{Cor}\mathopen{}\left(X, X^2\right)\mathclose{}}
> &= \frac{4/3}{\sqrt{2/3} \cdot\sqrt{26/9}}
> && \text{(definition of correlation)} \\
> &\approx 0.961
> && \text{(evaluate)}
> \end{aligned}
> \tag{38}$$
>
> > **NOTE:**
> >
> > Show code
> >
> > ``` downlit
> > panel_names <- c(
> >   "Y = 1 + 2X, correlation 1",
> >   "Y = X squared, correlation 0.961"
> > )
> > x_label <- "Value of X (x)"
> > y_label <- "Value of Y (y)"
> > linear_points <- tibble::tibble(
> >   x = 0:2,
> >   y = 1 + 2 * x,
> >   panel = panel_names[[1]]
> > )
> > square_points <- tibble::tibble(
> >   x = 0:2,
> >   y = x^2,
> >   panel = panel_names[[2]]
> > )
> > correlation_points <- dplyr::bind_rows(linear_points, square_points)
> > # The slope is Cov(X, Y) / Var(X), and the line passes through the two means.
> > correlation_lines <- correlation_points |>
> >   dplyr::summarize(
> >     slope = cov(x, y) / var(x),
> >     intercept = mean(y) - slope * mean(x),
> >     .by = panel
> >   )
> >
> > correlation_points |>
> >   ggplot2::ggplot() +
> >   ggplot2::geom_abline(
> >     data = correlation_lines,
> >     mapping = ggplot2::aes(
> >       slope = slope,
> >       intercept = intercept
> >     ),
> >     linetype = "dashed"
> >   ) +
> >   ggplot2::geom_point(
> >     mapping = ggplot2::aes(
> >       x = x,
> >       y = y
> >     ),
> >     size = 3
> >   ) +
> >   ggplot2::facet_wrap(ggplot2::vars(panel)) +
> >   ggplot2::labs(
> >     x = x_label,
> >     y = y_label
> >   ) +
> >   ggplot2::theme_minimal()
> > ```
> >
> > [![Two panels, each with three points at x equal to 0, 1 and 2, and a straight line with slope 2. In the left panel, y is 1 plus 2x, and all three points are on the line. In the right panel, y is x squared, and the points at 0 and 2 are above the line while the point at 1 is below.](covariance-matrix_files/figure-html/unnamed-chunk-4-1.png)](covariance-matrix_files/figure-html/unnamed-chunk-4-1.png "Figure 3: Two variables that X determines. Each dashed line goes through the point ({\mathbb{E}\mathopen{}\left[X\right]\mathclose{}}, {\mathbb{E}\mathopen{}\left[Y\right]\mathclose{}}) with slope {\operatorname{Cov}\mathopen{}\left(X,Y\right)\mathclose{}} / {\operatorname{Var}\mathopen{}\left(X\right)\mathclose{}}.")
> >
> > Figure 3: Two variables that $X$ determines. Each dashed [line](https://morrison-lab.github.io/mds/algebra-polynomials.html#def-affine-function) goes through the [point](https://morrison-lab.github.io/lads/linear-algebra-vectors.html#def-real-coordinate-space) $({\mathbb{E}\mathopen{}\left[X\right]\mathclose{}}, {\mathbb{E}\mathopen{}\left[Y\right]\mathclose{}})$ with [slope](https://morrison-lab.github.io/mds/algebra-polynomials.html#def-slope) ${\operatorname{Cov}\mathopen{}\left(X,Y\right)\mathclose{}} / {\operatorname{Var}\mathopen{}\left(X\right)\mathclose{}}$.
>
> The value of $X$ gives the exact value of $X^2$. Their correlation is still below $1$. So a correlation below $1$ does not show that $X$ leaves $Y$ uncertain.

# Definitions on this page

- [Definition 1 (Variance-covariance matrix (covariance matrix, variance matrix))](#def-cov-vec-x)
- [Definition 2 (Concentration matrix, precision matrix)](#def-precision-matrix)

# References

\[1\]

P. Billingsley, *Probability and measure*, 3rd ed. in Wiley series in probability and mathematical statistics. New York: Wiley, 1995.

\[2\]

Wikipedia contributors, “Precision (statistics) — Wikipedia, the free encyclopedia.” 2026. Available: <https://en.wikipedia.org/wiki/Precision_(statistics)>

\[3\]

C. M. Bishop, *Pattern recognition and machine learning*. in Information science and statistics. New York: Springer, 2006.

\[4\]

Wikipedia contributors, “Cauchy–Schwarz inequality — Wikipedia, the free encyclopedia.” 2027. Available: <https://en.wikipedia.org/wiki/Cauchy%E2%80%93Schwarz_inequality>

\[5\]

G. Casella and R. Berger, *Statistical inference*, 2nd ed. Cengage Learning, 2002. Available: <https://www.cengage.com/c/statistical-inference-2e-casella-berger/9780534243128/>

Back to top
