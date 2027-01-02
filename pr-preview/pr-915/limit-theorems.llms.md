# Limit theorems

Code

- [Show All Code](javascript:void(0))

- [Hide All Code](javascript:void(0))

- 

  ------------------------------------------------------------------------

- [View Source](javascript:void(0))

Published

Last modified: 2027-01-02 04:28:31 (PST)

# 1 Convergence in distribution

> **NOTE:**
>
> **Definition 1 (Convergence in distribution, convergence in law)**
>
> A [sequence](https://morrison-lab.github.io/mcs/chapters/functions.html#def-sequence) of [random variables](random-variables.llms.md#def-random-variable) $X_1, X_2, \ldots$ **converges in distribution**, or **converges in law** [\[1, p. 329\]](#ref-billingsley1995probability), to a random variable $X$ if the [CDF](cumulative-distributions.llms.md#def-cdf) of $X_n$ approaches the CDF of $X$ at every [real number](https://morrison-lab.github.io/mcs/chapters/sets.html#def-real-numbers) $x$ where the CDF of $X$ is [continuous](https://morrison-lab.github.io/mds/calculus-integration.html#def-continuous):
>
> $$\lim_{n \to \infty} {\Pr\mathopen{}\left(X_n \le x\right)\mathclose{}} = {\Pr\mathopen{}\left(X\le x\right)\mathclose{}}
> \quad \text{for every such } x
> \tag{1}$$
>
> We [denote](https://morrison-lab.github.io/mcs/chapters/expressions-algorithms.html#def-denotes) that $X_n$ converges in distribution to $X$ by $X_n \overset{\scriptstyle d}{\longrightarrow}X$.

> **NOTE:**
>
> *Remark 1* (Convergence in distribution compares CDFs, not values).
>
> [Convergence in distribution](#def-convergence-in-distribution) compares [CDFs](cumulative-distributions.llms.md#def-cdf), not values. The [random variables](random-variables.llms.md#def-random-variable) can come from different [random experiments](probability-basics.llms.md#def-random-experiment), and $X_n$ does not have to be close to $X$. Only the [distribution](random-variables.llms.md#def-distribution) of $X$ matters, so the distribution itself can also follow the arrow, as in $X_n \overset{\scriptstyle d}{\longrightarrow}{\operatorname{N}\mathopen{}\left(0, 1\right)\mathclose{}}$.

> **NOTE:**
>
> **Example 1 (Evenly spaced values converge in distribution to a uniform random variable)**
>
> Let $X_n$ be a number [chosen at random](probability-basics.llms.md#def-random-choice) from the $n$ evenly spaced values $\frac{1}{n}, \frac{2}{n}, \ldots, \frac{n}{n}$. Let $X$ have the [uniform distribution](random-variables.llms.md#def-uniform) $\text{Uniform}(0, 1)$, so that ${\Pr\mathopen{}\left(X\le x\right)\mathclose{}} = x$ for $x\in \mathopen{}\left[0, 1\right]\mathclose{}$.
>
> Take any $x\in [0, 1)$. Let $k$ count the values among $\frac{1}{n}, \ldots, \frac{n}{n}$ that are at most $x$. Then $\frac{k}{n}$ is at most $x$, but $\frac{k + 1}{n}$ is not:
>
> $$x\in \left[\frac{k}{n}, \frac{k + 1}{n}\right)
> \tag{2}$$
>
> Each value has [probability](probability-basics.llms.md#def-probability) $\frac{1}{n}$, so ${\Pr\mathopen{}\left(X_n \le x\right)\mathclose{}} = \frac{k}{n}$. By [Equation 2](#eq-convergence-in-distribution-steps), $\frac{k}{n}$ is at most $x$, and it is less than $\frac{1}{n}$ below $x$:
>
> $${\Pr\mathopen{}\left(X_n \le x\right)\mathclose{}} \in \left(x- \frac{1}{n}, x\right]
> \tag{3}$$
>
> Both ends of this [interval](https://morrison-lab.github.io/mcs/chapters/subsets.html#def-interval) approach $x$ as $n$ grows, so ${\Pr\mathopen{}\left(X_n \le x\right)\mathclose{}}$ approaches $x= {\Pr\mathopen{}\left(X\le x\right)\mathclose{}}$. For $x< 0$, both [CDFs](cumulative-distributions.llms.md#def-cdf) are $0$, and for $x\ge 1$, both are $1$. Therefore $X_n \overset{\scriptstyle d}{\longrightarrow}X$ ([Figure 1](#fig-convergence-in-distribution)).
>
> Show code
>
> ``` downlit
> sizes <- c(4, 16)
> # one flat piece of the staircase per number of values that are at most x
> choice_pieces <-
>   tibble::tibble(n = sizes) |>
>   dplyr::reframe(
>     .by = n,
>     count = 0:n,
>     cdf = count / n,
>     from = dplyr::if_else(count == 0, -Inf, count / n),
>     to = dplyr::if_else(count == n, Inf, (count + 1) / n)
>   )
> closed_ends <- dplyr::filter(choice_pieces, count > 0)
> open_ends <- dplyr::filter(choice_pieces, count < n)
> uniform_cdf <- tibble::tribble(
>   ~x, ~cdf,
>   -0.15, 0,
>   0, 0,
>   1, 1,
>   1.15, 1
> )
> x_label <- "Value (x)"
> cdf_label <- "Cumulative probability"
>
> spaced_plot <-
>   choice_pieces |>
>   ggplot2::ggplot() +
>   ggplot2::aes(y = cdf) +
>   ggplot2::geom_line(
>     data = uniform_cdf,
>     ggplot2::aes(x = x),
>     linetype = "dashed"
>   ) +
>   ggplot2::geom_segment(
>     ggplot2::aes(
>       x = from,
>       xend = to,
>       yend = cdf
>     )
>   ) +
>   ggplot2::geom_point(
>     data = closed_ends,
>     ggplot2::aes(x = from)
>   ) +
>   ggplot2::geom_point(
>     data = open_ends,
>     ggplot2::aes(x = to),
>     shape = 21,
>     fill = "white"
>   ) +
>   ggplot2::facet_wrap(~n, labeller = ggplot2::label_both) +
>   ggplot2::labs(
>     x = x_label,
>     y = cdf_label
>   )
>
> print(spaced_plot)
> ```
>
> > **NOTE:**
> >
> > [![Two panels. Each shows flat steps from height 0 to height 1. Every step between them starts at a closed dot on a dashed diagonal line and ends at an open dot below it. With 4 values the steps are large, and with 16 values they stay close to the line.](limit-theorems_files/figure-html/fig-convergence-in-distribution-1.png)](limit-theorems_files/figure-html/fig-convergence-in-distribution-1.png "Figure 1: CDFs of a random choice from n evenly spaced values (solid), and of the uniform distribution on the interval from 0 to 1 (dashed). At each jump, the closed dot is the value of the CDF")
> >
> > Figure 1: CDFs of a random choice from n evenly spaced values (solid), and of the uniform distribution on the interval from 0 to 1 (dashed). At each jump, the closed dot is the value of the CDF
>
> Every $X_n$ is [discrete](random-variables.llms.md#def-discrete-rv), but $X$ is [continuous](random-variables.llms.md#def-continuous-rv). This example is adapted from Billingsley [\[1, Example 25.3\]](#ref-billingsley1995probability).

> **NOTE:**
>
> **Example 2 (Narrowing uniform distributions converge in distribution to a point mass)**
>
> Let $c$ be a [real number](https://morrison-lab.github.io/mcs/chapters/sets.html#def-real-numbers), and let $X_n$ have the [uniform distribution](random-variables.llms.md#def-uniform) $\text{Uniform}(c- \frac{1}{n}, c+ \frac{1}{n})$. Let $X$ have the [point mass](point-masses.llms.md#def-point-mass) at $c$ as its [distribution](random-variables.llms.md#def-distribution). [Example: Uniform densities that narrow toward a point mass](point-masses.llms.md#exm-narrowing-uniform), with $\varepsilon= \frac{1}{n}$, compares the two [CDFs](cumulative-distributions.llms.md#def-cdf):
>
> - For $x< c$, ${\Pr\mathopen{}\left(X_n \le x\right)\mathclose{}}$ approaches $0 = {\Pr\mathopen{}\left(X\le x\right)\mathclose{}}$.
> - For $x> c$, ${\Pr\mathopen{}\left(X_n \le x\right)\mathclose{}}$ approaches $1 = {\Pr\mathopen{}\left(X\le x\right)\mathclose{}}$.
> - At $x= c$, ${\Pr\mathopen{}\left(X_n \le c\right)\mathclose{}} = \frac{1}{2}$ for every $n$, but ${\Pr\mathopen{}\left(X\le c\right)\mathclose{}} = 1$.
>
> The CDF of $X$ jumps from $0$ to $1$ at $c$, so $c$ is the one number where that CDF is not [continuous](https://morrison-lab.github.io/mds/calculus-integration.html#def-continuous). [Definition 1](#def-convergence-in-distribution) does not use that number, so $X_n \overset{\scriptstyle d}{\longrightarrow}X$ ([Figure 2](#fig-convergence-in-distribution-jump)).
>
> Show code
>
> ``` downlit
> center <- 4
> sizes <- c(1, 2, 8)
> ramp_cdfs <-
>   tibble::tibble(n = sizes) |>
>   dplyr::reframe(
>     .by = n,
>     x = center + c(-1.5, -1 / n, 1 / n, 1.5),
>     cdf = c(0, 0, 1, 1)
>   ) |>
>   dplyr::mutate(n = factor(n, levels = sizes))
> jump_cdf <- tibble::tribble(
>   ~from, ~to, ~cdf,
>   2.5, 4, 0,
>   4, 5.5, 1
> )
> jump_ends <- tibble::tribble(
>   ~x, ~cdf, ~included,
>   4, 0, "no",
>   4, 1, "yes"
> )
> dot_shapes <- c(
>   no = 21,
>   yes = 16
> )
> x_label <- "Value (x)"
> cdf_label <- "Cumulative probability"
>
> ramp_plot <-
>   ramp_cdfs |>
>   ggplot2::ggplot() +
>   ggplot2::geom_line(
>     ggplot2::aes(
>       x = x,
>       y = cdf,
>       colour = n
>     )
>   ) +
>   ggplot2::geom_segment(
>     data = jump_cdf,
>     ggplot2::aes(
>       x = from,
>       xend = to,
>       y = cdf,
>       yend = cdf
>     ),
>     linetype = "dashed"
>   ) +
>   ggplot2::geom_point(
>     data = jump_ends,
>     ggplot2::aes(
>       x = x,
>       y = cdf,
>       shape = included
>     ),
>     size = 3,
>     fill = "white",
>     show.legend = FALSE
>   ) +
>   ggplot2::scale_shape_manual(values = dot_shapes) +
>   ggplot2::scale_colour_viridis_d(end = 0.85) +
>   ggplot2::labs(
>     x = x_label,
>     y = cdf_label
>   ) +
>   ggplot2::theme(legend.position = "bottom")
>
> print(ramp_plot)
> ```
>
> > **NOTE:**
> >
> > [![Three ramps rise from 0 to 1 and all cross the height one half at 4. They get steeper as n grows from 1 to 2 to 8. The dashed CDF of the point mass jumps at 4, from an open dot at 0 to a closed dot at 1.](limit-theorems_files/figure-html/fig-convergence-in-distribution-jump-1.png)](limit-theorems_files/figure-html/fig-convergence-in-distribution-jump-1.png "Figure 2: CDFs of narrowing uniform distributions centered at 4, with the CDF of the point mass at 4 dashed. The closed dot is the value of the dashed CDF at 4")
> >
> > Figure 2: CDFs of narrowing uniform distributions centered at 4, with the CDF of the point mass at 4 dashed. The closed dot is the value of the dashed CDF at 4

# 2 The Central Limit Theorem

> **NOTE:**
>
> *Remark*. The [sample mean](https://morrison-lab.github.io/lads/linear-algebra-vectors.html#def-mean) of many [independent](independence.llms.md#def-indpt) [random variables](random-variables.llms.md#def-random-variable), none of which contributes a large share of the [variance](variance-covariance.llms.md#def-variance) of their [sum](https://morrison-lab.github.io/mds/algebra-sums.html#def-summation), has a [distribution](random-variables.llms.md#def-distribution) that is approximately bell-shaped, whatever the distributions of the individual variables. [Theorem 1](#thm-clt) makes this precise.

> **NOTE:**
>
> **Theorem 1 (Central Limit Theorem)**
>
> Let $X_1, X_2, \ldots$ be [IID](independence.llms.md#def-iid) [random variables](random-variables.llms.md#def-random-variable) with [population mean](expectation.llms.md#def-expectation) $\mu$ and [variance](variance-covariance.llms.md#def-variance) $\sigma^2\in (0, \infty)$, and let ${{\bar{X}}_{n}} \stackrel{\text{def}}{=}\frac{1}{n}\sum_{i=1}^nX_i$. Then for every [real number](https://morrison-lab.github.io/mcs/chapters/sets.html#def-real-numbers) $z$ [\[2\]](#ref-wikipedia_central_limit_theorem):
>
> $$\lim_{n \to \infty} {\Pr\mathopen{}\left(\frac{\sqrt{n}\,{\mathopen{}\left({{\bar{X}}_{n}} - \mu\right)\mathclose{}}}{\sigma} \le z\right)\mathclose{}} = \Phi(z)
> \tag{4}$$
>
> where $\Phi(z) \stackrel{\text{def}}{=}\int_{-\infty}^{z} \frac{1}{\sqrt{2\pi}} \text{e}^{-u^2/2}\,du$ is the [CDF](cumulative-distributions.llms.md#def-cdf) of the [standard Gaussian distribution](random-variables.llms.md#def-std-normal) ${\operatorname{N}\mathopen{}\left(0, 1\right)\mathclose{}}$.

> **NOTE:**
>
> *Remark*. The version in [Theorem 1](#thm-clt) is the Lindeberg–Lévy CLT. Its [proof](https://morrison-lab.github.io/mcs/chapters/direct-proof.html#def-proof) is beyond these notes’ scope [\[1\]](#ref-billingsley1995probability), Theorem 27.1. Other versions relax the [IID](independence.llms.md#def-iid) assumption, which is why the informal version asks only that no summand contribute a large share of the [variance](variance-covariance.llms.md#def-variance) of the [sum](https://morrison-lab.github.io/mds/algebra-sums.html#def-summation).

> **NOTE:**
>
> **Corollary 1 (Central Limit Theorem for a sum)**
>
> Let $X_1, X_2, \ldots$ be [IID](independence.llms.md#def-iid) [random variables](random-variables.llms.md#def-random-variable) with [population mean](expectation.llms.md#def-expectation) $\mu$ and [variance](variance-covariance.llms.md#def-variance) $\sigma^2\in (0, \infty)$, and let $S_n \stackrel{\text{def}}{=}\sum_{i=1}^nX_i$. Then the [CDF](cumulative-distributions.llms.md#def-cdf) of the standardized [sum](https://morrison-lab.github.io/mds/algebra-sums.html#def-summation) approaches the [standard Gaussian](random-variables.llms.md#def-std-normal) CDF $\Phi$ as $n$ grows, at every [real number](https://morrison-lab.github.io/mcs/chapters/sets.html#def-real-numbers) $z$:
>
> $$\lim_{n \to \infty} {\Pr\mathopen{}\left(\frac{S_n - n\mu}{\sigma\sqrt{n}} \le z\right)\mathclose{}} = \Phi(z)
> \tag{5}$$

> **NOTE:**
>
> *Proof*. Standardizing the [sum](https://morrison-lab.github.io/mds/algebra-sums.html#def-summation) $S_n$ is the same as standardizing the [sample mean](https://morrison-lab.github.io/lads/linear-algebra-vectors.html#def-mean) ${{\bar{X}}_{n}}$:
>
> $$\begin{aligned}
> \frac{S_n - n\mu}{\sigma\sqrt{n}}
> &= \frac{n{\mathopen{}\left({{\bar{X}}_{n}} - \mu\right)\mathclose{}}}{\sigma\sqrt{n}}
> && \text{(} S_n = n{{\bar{X}}_{n}} \text{)} \\
> &= \frac{\sqrt{n}\,{\mathopen{}\left({{\bar{X}}_{n}} - \mu\right)\mathclose{}}}{\sigma}
> && \text{(divide by } \sqrt{n} \text{)}
> \end{aligned}
> \tag{6}$$
>
> So the [probability](probability-basics.llms.md#def-probability) in [Equation 5](#eq-clt-sum) is the probability in [Equation 4](#eq-clt), and [Theorem 1](#thm-clt) gives its [limit](https://morrison-lab.github.io/mds/algebra-polynomials.html#def-sequence-limit).

> **NOTE:**
>
> **Theorem 2 (Mean and variance of a sum of IID random variables)**
>
> Let $X_1, \ldots, X_n$ be [IID](independence.llms.md#def-iid) [random variables](random-variables.llms.md#def-random-variable), each [discrete](random-variables.llms.md#def-discrete-rv) or [continuous](random-variables.llms.md#def-continuous-rv), with [population mean](expectation.llms.md#def-expectation) $\mu$ and [variance](variance-covariance.llms.md#def-variance) $\sigma^2< \infty$, and let $S_n \stackrel{\text{def}}{=}\sum_{i=1}^nX_i$. Then the mean of the [sum](https://morrison-lab.github.io/mds/algebra-sums.html#def-summation) $S_n$ is $n$ times $\mu$, and its variance is $n$ times $\sigma^2$:
>
> $$\begin{aligned}
> {\mathbb{E}\mathopen{}\left[S_n\right]\mathclose{}} &= n\mu\\
> {\operatorname{Var}\mathopen{}\left(S_n\right)\mathclose{}} &= n\sigma^2
> \end{aligned}
> \tag{7}$$

> **NOTE:**
>
> *Proof*. For the mean, apply [linearity of expectation for finite sums](expectation.llms.md#lem-linearity-finite-sum) with every $a_i = 1$:
>
> $$\begin{aligned}
> {\mathbb{E}\mathopen{}\left[S_n\right]\mathclose{}}
> &= {\mathbb{E}\mathopen{}\left[\sum_{i=1}^n1 \cdot X_i\right]\mathclose{}}
> && \text{(} 1 \cdot v = v \text{)} \\
> &= \sum_{i=1}^n1 \cdot{\mathbb{E}\mathopen{}\left[X_i\right]\mathclose{}}
> && \text{(linearity of expectation)} \\
> &= \sum_{i=1}^n{\mathbb{E}\mathopen{}\left[X_i\right]\mathclose{}}
> && \text{(} 1 \cdot v = v \text{)} \\
> &= n\mu
> && \text{(each } X_i \text{ has mean } \mu\text{)}
> \end{aligned}
> \tag{8}$$
>
> For the [variance](variance-covariance.llms.md#def-variance), apply the [variance of a linear combination](covariance-matrix.llms.md#thm-var-lincom) with every $a_i = 1$. For $i \ne j$, $X_i$ and $X_j$ are [independent](independence.llms.md#def-indpt) (take $A_k = \mathbb{R}$ for every other $k$ in the [definition of independence](independence.llms.md#def-indpt)), so ${\operatorname{Cov}\mathopen{}\left(X_i, X_j\right)\mathclose{}} = 0$ for [independent summands](covariance.llms.md#thm-indpt-uncorrelated); and ${\operatorname{Cov}\mathopen{}\left(X_i, X_i\right)\mathclose{}} = {\operatorname{Var}\mathopen{}\left(X_i\right)\mathclose{}}$ ([covariance of a variable with itself](covariance.llms.md#lem-cov-xx)):
>
> $$\begin{aligned}
> &{\operatorname{Var}\mathopen{}\left(S_n\right)\mathclose{}} \\
> &= \sum_{i=1}^n\sum_{j=1}^n {\operatorname{Cov}\mathopen{}\left(X_i, X_j\right)\mathclose{}}
> && \text{(variance of a sum)} \\
> &= \sum_{i=1}^n{\operatorname{Cov}\mathopen{}\left(X_i, X_i\right)\mathclose{}} + \sum_{\substack{i, j = 1 \\ i \ne j}}^n {\operatorname{Cov}\mathopen{}\left(X_i, X_j\right)\mathclose{}}
> && \text{(split off } i = j \text{)} \\
> &= \sum_{i=1}^n{\operatorname{Var}\mathopen{}\left(X_i\right)\mathclose{}} + 0
> && \text{(variance, independence)} \\
> &= n\sigma^2
> && \text{(each } X_i \text{ has variance } \sigma^2\text{)}
> \end{aligned}
> \tag{9}$$

> **NOTE:**
>
> **Corollary 2 (Mean and variance of a sample mean of IID random variables)**
>
> Let $X_1, \ldots, X_n$ be [IID](independence.llms.md#def-iid) [random variables](random-variables.llms.md#def-random-variable), each [discrete](random-variables.llms.md#def-discrete-rv) or [continuous](random-variables.llms.md#def-continuous-rv), with [population mean](expectation.llms.md#def-expectation) $\mu$ and [variance](variance-covariance.llms.md#def-variance) $\sigma^2< \infty$, and let ${{\bar{X}}_{n}} \stackrel{\text{def}}{=}\frac{1}{n}\sum_{i=1}^nX_i$. Then the mean of the [sample mean](https://morrison-lab.github.io/lads/linear-algebra-vectors.html#def-mean) ${{\bar{X}}_{n}}$ is $\mu$, and its variance is $\sigma^2$ divided by $n$:
>
> $$\begin{aligned}
> {\mathbb{E}\mathopen{}\left[{{\bar{X}}_{n}}\right]\mathclose{}} &= \mu\\
> {\operatorname{Var}\mathopen{}\left({{\bar{X}}_{n}}\right)\mathclose{}} &= \frac{\sigma^2}{n}
> \end{aligned}$$

> **NOTE:**
>
> *Proof*. Let $S_n \stackrel{\text{def}}{=}\sum_{i=1}^nX_i$, so ${{\bar{X}}_{n}} = S_n / n$. By [Theorem 2](#thm-sum-iid-moments), ${\mathbb{E}\mathopen{}\left[S_n\right]\mathclose{}} = n\mu$ and ${\operatorname{Var}\mathopen{}\left(S_n\right)\mathclose{}} = n\sigma^2$:
>
> $$\begin{aligned}
> {\mathbb{E}\mathopen{}\left[{{\bar{X}}_{n}}\right]\mathclose{}}
> &= {\mathbb{E}\mathopen{}\left[\frac{S_n}{n}\right]\mathclose{}}
> && \text{(definition of sample mean)}\\
> &= \frac{1}{n}{\mathbb{E}\mathopen{}\left[S_n\right]\mathclose{}}
> && \text{(linearity of expectation)}\\
> &= \frac{1}{n} \cdot n\mu
> && \text{(mean of a sum of IID variables)}\\
> &= \mu
> && \text{(cancel $n$)}\\
> {\operatorname{Var}\mathopen{}\left({{\bar{X}}_{n}}\right)\mathclose{}}
> &= {\operatorname{Var}\mathopen{}\left(\frac{S_n}{n}\right)\mathclose{}}
> && \text{(definition of sample mean)}\\
> &= \frac{1}{n^2}{\operatorname{Var}\mathopen{}\left(S_n\right)\mathclose{}}
> && \text{(variance of a constant multiple)}\\
> &= \frac{1}{n^2} \cdot n\sigma^2
> && \text{(variance of a sum of IID variables)}\\
> &= \frac{\sigma^2}{n}
> && \text{(cancel one factor of $n$)}
> \end{aligned}$$

> **NOTE:**
>
> *Remark*. In practice, [Theorem 1](#thm-clt) justifies approximating ${{\bar{X}}_{n}}$ by a [normal distribution](random-variables.llms.md#def-normal) with [mean](expectation.llms.md#def-expectation) $\mu$ and [variance](variance-covariance.llms.md#def-variance) $\sigma^2/n$, and [Corollary 1](#cor-clt-sum) justifies approximating $S_n$ by a normal distribution with mean $n\mu$ and variance $n\sigma^2$. By [Theorem 2](#thm-sum-iid-moments), these are exactly the [means](expectation.llms.md#def-expectation) and [variances](variance-covariance.llms.md#def-variance) of ${{\bar{X}}_{n}} = S_n/n$ and $S_n$.

> **NOTE:**
>
> **Example 3 (The sum of five dice)** A single fair die roll has the [discrete](random-variables.llms.md#def-discrete-rv) [uniform distribution](random-variables.llms.md#def-uniform) on ${\mathopen{}\left\{1, \ldots, 6\right\}\mathclose{}}$, which is flat, not bell-shaped ([Figure 3](#fig-clt-1d6)). Its mean is $\mu= 3.5$, and its [variance](variance-covariance.llms.md#def-variance) is
>
> $$\begin{aligned}
> \sigma^2&= \sum_{x=1}^{6} (x - 3.5)^2 / 6 \\
> &= 35/12.
> \end{aligned}$$
>
> Show code
>
> ``` downlit
> pmf_one_die <- tibble::tibble(
>   `sum of dice (x)` = 1:6,
>   `probability of outcome, Pr(X = x)` = 1 / 6
> )
>
> pmf_one_die |>
>   ggplot2::ggplot() +
>   ggplot2::aes(
>     x = `sum of dice (x)`,
>     y = `probability of outcome, Pr(X = x)`
>   ) +
>   ggplot2::geom_col()
> ```
>
> > **NOTE:**
> >
> > [![Bar chart of the probability of each outcome of one die: six bars of equal height, 1/6 each, at the values 1 through 6. ](limit-theorems_files/figure-html/fig-clt-1d6-1.png)](limit-theorems_files/figure-html/fig-clt-1d6-1.png "Figure 3: Distribution of the outcome of one die")
> >
> > Figure 3: Distribution of the outcome of one die
>
> The [sum](https://morrison-lab.github.io/mds/algebra-sums.html#def-summation) of five [independent](independence.llms.md#def-indpt) rolls, $S_5$, is already close to bell-shaped ([Figure 4](#fig-clt-5d6)).
>
> Show code
>
> ``` downlit
> # all 6^5 equally likely rolls of five dice, and the share with each total
> pmf_five_dice <-
>   tidyr::expand_grid(d1 = 1:6, d2 = 1:6, d3 = 1:6, d4 = 1:6, d5 = 1:6) |>
>   dplyr::mutate(total = d1 + d2 + d3 + d4 + d5) |>
>   dplyr::count(total) |>
>   dplyr::mutate(p = n / sum(n))
>
> pmf_five_dice |>
>   dplyr::select(
>     `sum of dice (x)` = total,
>     `probability of outcome, Pr(X = x)` = p
>   ) |>
>   ggplot2::ggplot() +
>   ggplot2::aes(
>     x = `sum of dice (x)`,
>     y = `probability of outcome, Pr(X = x)`
>   ) +
>   ggplot2::geom_col()
> ```
>
> > **NOTE:**
> >
> > [![Bar chart of the probability of each sum of five dice, from 5 to 30: the bars rise to a peak at 17 and 18 and fall symmetrically, in a roughly bell-shaped pattern. ](limit-theorems_files/figure-html/fig-clt-5d6-1.png)](limit-theorems_files/figure-html/fig-clt-5d6-1.png "Figure 4: Distribution of the sum of five dice")
> >
> > Figure 4: Distribution of the sum of five dice
>
> For example, the exact [probability](probability-basics.llms.md#def-probability) that five dice total at most 15 is $\Pr(S_5 \le 15) = 0.3052$. The [Gaussian](random-variables.llms.md#def-normal) approximation that [Corollary 1](#cor-clt-sum) suggests, with mean $5 \cdot 3.5 = 17.5$ and variance $5 \cdot 35/12 \approx 14.58$, evaluated at $15.5$ to account for $S_5$ taking only [integer](https://morrison-lab.github.io/mcs/chapters/sets.html#def-integers) values, gives $\Phi\mathopen{}\left((15.5 - 17.5)/\sqrt{14.58}\right)\mathclose{} \approx 0.3002$.

> **NOTE:**
>
> **Example 4 (Sample means of car horsepower)**
>
> The Auto data record the horsepower and fuel economy of 392 car models sold between 1970 and 1982. They come from the StatLib library at Carnegie Mellon University and ship with the book *An Introduction to Statistical Learning*, in the Python package [`ISLP`](https://islp.readthedocs.io/) (`ISLP.load_data("Auto")`) and the R package [`ISLR2`](https://cran.r-project.org/package=ISLR2) (`ISLR2::Auto`). This site has a copy at [`data/auto.csv`](data/auto.csv), and both code tabs below read that file.
>
> Horsepower is not bell-shaped: a few powerful cars give it a long right tail. To apply [Theorem 1](#thm-clt), treat each draw of one car [at random](probability-basics.llms.md#def-random-choice) as one [IID](independence.llms.md#def-iid) observation $X_i$, so that $\mu$ and $\sigma^2$ are the [population mean](expectation.llms.md#def-expectation) and [variance](variance-covariance.llms.md#def-variance) of the 392 horsepower values. The [sample mean](https://morrison-lab.github.io/lads/linear-algebra-vectors.html#def-mean) ${{\bar{X}}_{n}} = S_n/n$, where $S_n = \sum_{i=1}^nX_i$, has mean $\mu$ and [standard deviation](variance-covariance.llms.md#def-sd) $\sigma/\sqrt{n}$, because $S_n$ has mean $n\mu$ and variance $n\sigma^2$ by [Theorem 2](#thm-sum-iid-moments). The code below draws 10,000 [random](notation.llms.md#def-random) samples of each size $n \in {\mathopen{}\left\{1, 5, 30\right\}\mathclose{}}$, with replacement, and computes each sample’s sample mean.
>
> ## Python
>
> ``` python
> import numpy as np
> import pandas as pd
>
> hp = pd.read_csv("data/auto.csv")["horsepower"].to_numpy(dtype=float)
> mu, sigma = hp.mean(), hp.std(ddof=0)
>
> rng = np.random.default_rng(571)
> sizes = [1, 5, 30]
> sample_means = {n: rng.choice(hp, size=(10_000, n)).mean(axis=1) for n in sizes}
>
> def skewness(x):
>     return np.mean(((x - x.mean()) / x.std()) ** 3)
>
> pd.DataFrame({
>     "n": sizes,
>     "sd of sample means": [sample_means[n].std(ddof=1) for n in sizes],
>     "sigma / sqrt(n)": [sigma / np.sqrt(n) for n in sizes],
>     "skewness of sample means": [skewness(sample_means[n]) for n in sizes],
> })
> #>     n  sd of sample means  sigma / sqrt(n)  skewness of sample means
> #> 0   1           38.691521        38.442033                  1.080767
> #> 1   5           17.265666        17.191800                  0.522243
> #> 2  30            6.971269         7.018523                  0.164940
> ```
>
> ## R
>
> ``` downlit
> hp <- read.csv("data/auto.csv")$horsepower
> mu <- mean(hp)
> sigma <- sqrt(mean((hp - mu)^2))
>
> set.seed(571)
> sizes <- c(1, 5, 30)
> sample_means <- lapply(sizes, function(n) {
>   replicate(10000, mean(sample(hp, n, replace = TRUE)))
> })
>
> skewness <- function(x) mean(((x - mean(x)) / sqrt(mean((x - mean(x))^2)))^3)
>
> data.frame(
>   n = sizes,
>   sd_of_sample_means = sapply(sample_means, sd),
>   sigma_over_root_n = sigma / sqrt(sizes),
>   skewness_of_sample_means = sapply(sample_means, skewness)
> )
> ```
>
> [Figure 5](#fig-clt-auto) shows a histogram of the 10,000 sample means for each $n$, with the [Gaussian density](random-variables.llms.md#def-normal) ${\operatorname{N}\mathopen{}\left(\mu, \sigma^2/n\right)\mathclose{}}$ from [Theorem 1](#thm-clt) drawn over it.
>
> Show code
>
> ``` downlit
> n_labels <- paste("n =", sizes)
> means_long <- tibble::tibble(
>   n = factor(
>     rep(n_labels, each = length(sample_means[[1]])),
>     levels = n_labels
>   ),
>   sample_mean = unlist(sample_means)
> )
> normal_curves <- seq_along(sizes) |>
>   lapply(function(k) {
>     se <- sigma / sqrt(sizes[k])
>     grid <- seq(mu - 4 * se, mu + 4 * se, length.out = 200)
>     tibble::tibble(
>       n = factor(n_labels[k], levels = n_labels),
>       sample_mean = grid,
>       density = dnorm(grid, mu, se)
>     )
>   }) |>
>   dplyr::bind_rows()
>
> ggplot2::ggplot(means_long, ggplot2::aes(x = sample_mean)) +
>   ggplot2::geom_histogram(
>     ggplot2::aes(y = ggplot2::after_stat(density)),
>     bins = 40,
>     fill = "grey70",
>     color = "white"
>   ) +
>   ggplot2::geom_line(
>     ggplot2::aes(y = density),
>     data = normal_curves,
>     linewidth = 1
>   ) +
>   ggplot2::facet_wrap(ggplot2::vars(n), scales = "free") +
>   ggplot2::labs(x = "sample mean of horsepower", y = "density") +
>   ggplot2::theme_minimal()
> ```
>
> > **NOTE:**
> >
> > [![Three histograms side by side. The first, for one car, is skewed to the right with a long tail. The second, for five cars, is less skewed. The third, for thirty cars, is symmetric and bell-shaped. A normal curve drawn over each fits the third closely and the first poorly.](limit-theorems_files/figure-html/fig-clt-auto-1.png)](limit-theorems_files/figure-html/fig-clt-auto-1.png "Figure 5: Histograms of 10,000 sample means of horsepower, for samples of n = 1, 5 and 30 cars drawn with replacement from the Auto data. The curve is the normal density with mean mu and standard deviation sigma over the square root of n.")
> >
> > Figure 5: Histograms of 10,000 sample means of horsepower, for samples of n = 1, 5 and 30 cars drawn with replacement from the Auto data. The curve is the normal density with mean mu and standard deviation sigma over the square root of n.
>
> The sample means for $n = 1$ are just single cars, so they are skewed. By $n = 30$ the histogram is close to the [Gaussian curve](random-variables.llms.md#def-normal). The standard deviation of the sample means is within 1.2% of $\sigma/\sqrt{n}$ at every $n$, as [Theorem 2](#thm-sum-iid-moments) says. The skewness of the sample means, which is zero for a [Gaussian distribution](random-variables.llms.md#def-normal), falls from 1.07 at $n = 1$ to 0.48 at $n = 5$ and 0.2 at $n = 30$.

> **NOTE:**
>
> **Corollary 3 (The standardized sample mean converges in distribution to a standard Gaussian random variable)**
>
> Let $X_1, X_2, \ldots$ be [IID](independence.llms.md#def-iid) [random variables](random-variables.llms.md#def-random-variable) with [population mean](expectation.llms.md#def-expectation) $\mu$ and [standard deviation](variance-covariance.llms.md#def-sd) $\sigma$, where $\sigma\in (0, \infty)$. Let ${{\bar{X}}_{n}} \stackrel{\text{def}}{=}\frac{1}{n}\sum_{i=1}^nX_i$. Then ${{\bar{X}}_{n}}$, standardized, [converges in distribution](#def-convergence-in-distribution) to a random variable with the [standard Gaussian distribution](random-variables.llms.md#def-std-normal):
>
> $$\frac{\sqrt{n}\,{\mathopen{}\left({{\bar{X}}_{n}} - \mu\right)\mathclose{}}}{\sigma} \overset{\scriptstyle d}{\longrightarrow}{\operatorname{N}\mathopen{}\left(0, 1\right)\mathclose{}}
> \tag{10}$$

> **NOTE:**
>
> *Proof*. [Theorem 1](#thm-clt) says that the [CDF](cumulative-distributions.llms.md#def-cdf) of the left side of [Equation 10](#eq-clt-in-distribution) approaches the [standard Gaussian](random-variables.llms.md#def-std-normal) CDF $\Phi$ at every [real number](https://morrison-lab.github.io/mcs/chapters/sets.html#def-real-numbers) $z$. In particular, it does so at every $z$ where $\Phi$ is [continuous](https://morrison-lab.github.io/mds/calculus-integration.html#def-continuous), which is what [Definition 1](#def-convergence-in-distribution) requires.

> **NOTE:**
>
> **Example 5 (The standardized count of eight-cylinder cars converges in distribution to a standard Gaussian random variable)**
>
> Draw cars from the [Auto data](#exm-clt-auto) [at random](probability-basics.llms.md#def-random-choice), with replacement. Let $X_i$ be $1$ if the $i$th car has eight cylinders, and $0$ if not. The draws are [IID](independence.llms.md#def-iid) with a [Bernoulli distribution](random-variables.llms.md#def-bernoulli) $\operatorname{Ber}(\pi)$, where $\pi$ is the share of all the cars in the data that have eight cylinders. Their [mean](expectation.llms.md#def-expectation) is $\pi$ and their [variance](variance-covariance.llms.md#def-variance) is $\pi(1 - \pi)$. Let $S_n \stackrel{\text{def}}{=}\sum_{i=1}^nX_i$ be the number of eight-cylinder cars in the first $n$ draws. Since ${{\bar{X}}_{n}} = S_n / n$, standardizing ${{\bar{X}}_{n}}$ is the same as standardizing $S_n$:
>
> $$\frac{\sqrt{n}\,{\mathopen{}\left({{\bar{X}}_{n}} - \pi\right)\mathclose{}}}{\sqrt{\pi(1 - \pi)}}
> = \frac{S_n - n\pi}{\sqrt{n\pi(1 - \pi)}}
> \tag{11}$$
>
> As [Theorem: A sum of IID Bernoulli variables is binomial](distributions.llms.md#thm-binomial-sum-bernoulli) shows, $S_n \sim {\operatorname{Bin}\mathopen{}\left(n, \pi\right)\mathclose{}}$. So the code can calculate the [CDF](cumulative-distributions.llms.md#def-cdf) of the standardized count at any [real number](https://morrison-lab.github.io/mcs/chapters/sets.html#def-real-numbers) $z$ directly, without simulation:
>
> $${\Pr\mathopen{}\left(\frac{S_n - n\pi}{\sqrt{n\pi(1 - \pi)}} \le z\right)\mathclose{}}
> = {\Pr\mathopen{}\left(S_n \le n\pi+ z\sqrt{n\pi(1 - \pi)}\right)\mathclose{}}
> \tag{12}$$
>
> As [Corollary 3](#cor-clt-in-distribution) shows, the standardized count [converges in distribution](#def-convergence-in-distribution) to a [random variable](random-variables.llms.md#def-random-variable) with the [standard Gaussian distribution](random-variables.llms.md#def-std-normal). [Figure 6](#fig-clt-in-distribution) compares the CDF of the standardized count with $\Phi$ for three values of $n$.
>
> Show code
>
> ``` downlit
> auto <- readr::read_csv("data/auto.csv", show_col_types = FALSE)
> eight_share <- mean(auto$cylinders == 8)
>
> sizes <- c(10, 100, 1000)
> # one flat piece of the staircase per count; before the first count it is 0
> count_pieces <-
>   tibble::tibble(n = sizes) |>
>   dplyr::reframe(
>     .by = n,
>     count = -1:n,
>     dot_size = dplyr::if_else(n == 10, 1.5, 0.6),
>     cdf = pbinom(count, n, eight_share),
>     count_sd = sqrt(n * eight_share * (1 - eight_share)),
>     from = dplyr::if_else(
>       count < 0,
>       -Inf,
>       (count - n * eight_share) / count_sd
>     ),
>     to = dplyr::if_else(
>       count == n,
>       Inf,
>       (count + 1 - n * eight_share) / count_sd
>     )
>   )
> closed_ends <- dplyr::filter(count_pieces, n < 1000, count >= 0)
> open_ends <- dplyr::filter(count_pieces, n < 1000, count < n)
> gaussian_cdf <-
>   tibble::tibble(z = seq(-300, 300) / 100) |>
>   dplyr::mutate(cdf = pnorm(z))
> z_limits <- c(-3, 3)
> z_label <- "Standardized count (z)"
> cdf_label <- "Cumulative probability"
>
> count_plot <-
>   count_pieces |>
>   ggplot2::ggplot() +
>   ggplot2::aes(y = cdf) +
>   ggplot2::geom_line(
>     data = gaussian_cdf,
>     ggplot2::aes(x = z),
>     linetype = "dashed"
>   ) +
>   ggplot2::geom_segment(
>     ggplot2::aes(
>       x = from,
>       xend = to,
>       yend = cdf
>     )
>   ) +
>   ggplot2::geom_point(
>     data = closed_ends,
>     ggplot2::aes(
>       x = from,
>       size = dot_size
>     )
>   ) +
>   ggplot2::geom_point(
>     data = open_ends,
>     ggplot2::aes(
>       x = to,
>       size = dot_size
>     ),
>     shape = 21,
>     stroke = 0.3,
>     fill = "white"
>   ) +
>   ggplot2::facet_wrap(~n, labeller = ggplot2::label_both) +
>   ggplot2::scale_size_identity() +
>   ggplot2::coord_cartesian(xlim = z_limits) +
>   ggplot2::labs(
>     x = z_label,
>     y = cdf_label
>   )
>
> print(count_plot)
> ```
>
> > **NOTE:**
> >
> > [![Three panels for 10, 100, and 1000 draws. In each, flat steps follow a dashed S-shaped curve from 0 to 1. The steps are large for 10 draws, smaller for 100, and so short for 1000 that they cover the curve.](limit-theorems_files/figure-html/fig-clt-in-distribution-1.png)](limit-theorems_files/figure-html/fig-clt-in-distribution-1.png "Figure 6: CDFs of the standardized count of eight-cylinder cars in n draws (solid), and the standard Gaussian CDF (dashed). At each jump, the closed dot is the value of the CDF; the dots are too close to draw for n = 1000")
> >
> > Figure 6: CDFs of the standardized count of eight-cylinder cars in n draws (solid), and the standard Gaussian CDF (dashed). At each jump, the closed dot is the value of the CDF; the dots are too close to draw for n = 1000
>
> The share is $\pi\approx$ 0.26. The largest vertical gap between the two CDFs falls from 0.16 at $n = 10$ to 0.05 at $n = 100$ and 0.02 at $n = 1000$.

> **NOTE:**
>
> 5MinuteAI explains [limit theorems](https://www.youtube.com/watch?v=6sQv1o-ttCw) and gives a [proof of the CLT](https://www.youtube.com/watch?v=-EI96KIYGWw), following the University of Washington’s CSE 312 [\[3\]](#ref-fiveminuteai_probstat).

# 3 Tail bounds

> **NOTE:**
>
> **Theorem 3 (Markov’s inequality: a nonnegative random variable is at least a threshold with probability at most its expectation over the threshold)**
>
> Let $X$ be a nonnegative [random variable](random-variables.llms.md#def-random-variable) ($X \ge 0$) with a finite [expectation](expectation.llms.md#def-expectation) (${\mathbb{E}\mathopen{}\left[X\right]\mathclose{}} < \infty$), and let $a$ be a positive number ($a > 0$). Then the [probability](probability-basics.llms.md#def-probability) that $X$ is at least $a$ is at most ${\mathbb{E}\mathopen{}\left[X\right]\mathclose{}}$ divided by $a$ [\[4\]](#ref-wikipedia_markovs_inequality):
>
> $${\Pr\mathopen{}\left(X \ge a\right)\mathclose{}} \le \frac{{\mathbb{E}\mathopen{}\left[X\right]\mathclose{}}}{a}$$

> **NOTE:**
>
> *Proof*. Because $X \ge 0$, every [outcome](probability-basics.llms.md#def-experiment-outcome) satisfies $X \ge a \cdot \mathbb{1}_{{\mathopen{}\left\{X \ge a\right\}\mathclose{}}}$: when $X \ge a$ the right side is $a \le X$, and otherwise it is $0 \le X$. The [expectation of](expectation.llms.md#def-expectation) a nonnegative [random variable](random-variables.llms.md#def-random-variable) is nonnegative, so by [linearity of expectation](expectation.llms.md#thm-linearity-expectation), and because the expectation of an [indicator](https://morrison-lab.github.io/mds/indicator-functions.html#def-indicator-function) is the [probability](probability-basics.llms.md#def-probability) of its [event](probability-basics.llms.md#def-event),
>
> $${\mathbb{E}\mathopen{}\left[X\right]\mathclose{}} - a \cdot {\Pr\mathopen{}\left(X \ge a\right)\mathclose{}}
> = {\mathbb{E}\mathopen{}\left[X - a \cdot \mathbb{1}_{{\mathopen{}\left\{X \ge a\right\}\mathclose{}}}\right]\mathclose{}}
> \ge 0$$
>
> and dividing by $a > 0$ gives the claim.

> **NOTE:**
>
> *Remark*. The [inequality](https://morrison-lab.github.io/mcs/chapters/divisibility.html#def-inequality) carries Markov’s name by convention. Chebyshev’s inequality, which follows from it, is older [\[5\]](#ref-bienayme1853), [\[6\]](#ref-tchebichef1867); see [\[7\]](#ref-seneta2013) for the history of the attribution. A modern treatment is in [\[8\]](#ref-blitzstein2019introduction).

> **NOTE:**
>
> **Theorem 4 (Chebyshev’s inequality: a random variable is at least** $k$ standard deviations from its mean with probability at most $1/k^2$)
>
> Let $X$ be a [random variable](random-variables.llms.md#def-random-variable) with [expectation](expectation.llms.md#def-expectation) $\mu$ and a finite, positive [variance](variance-covariance.llms.md#def-variance) $\sigma^2$ ($\sigma^2\in (0, \infty)$), and let $k$ be a positive number ($k > 0$). Then the [probability](probability-basics.llms.md#def-probability) that $X$ is at least $k$ [standard deviations](variance-covariance.llms.md#def-sd) $\sigma$ from $\mu$ is at most $1/k^2$ [\[9\]](#ref-wikipedia_chebyshevs_inequality):
>
> $${\Pr\mathopen{}\left(\mathopen{}\left|X - \mu\right|\mathclose{} \ge k\sigma\right)\mathclose{}} \le \frac{1}{k^2}$$

> **NOTE:**
>
> *Proof*. The [random variable](random-variables.llms.md#def-random-variable) ${\mathopen{}\left(X - \mu\right)\mathclose{}}^2$ is nonnegative, and its [expectation](expectation.llms.md#def-expectation) is $\sigma^2$. Because $\mathopen{}\left|X - \mu\right|\mathclose{} \ge k\sigma$ [exactly when](https://morrison-lab.github.io/mcs/chapters/propositional-logic.html#def-iff) ${\mathopen{}\left(X - \mu\right)\mathclose{}}^2 \ge k^2\sigma^2$, [Theorem 3](#thm-markov) gives
>
> $$\begin{aligned}
> {\Pr\mathopen{}\left(\mathopen{}\left|X - \mu\right|\mathclose{} \ge k\sigma\right)\mathclose{}}
> &= {\Pr\mathopen{}\left({\mathopen{}\left(X - \mu\right)\mathclose{}}^2 \ge k^2\sigma^2\right)\mathclose{}}
> && \text{(square both sides)} \\
> &\le \frac{\sigma^2}{k^2\sigma^2}
> && \text{(}\href{#thm-markov}{\text{Theorem~3}}\text{)} \\
> &= \frac{1}{k^2}
> && \text{(divide by } \sigma^2\text{)}
> \end{aligned}
> \tag{13}$$

> **NOTE:**
>
> *Remark*.
>
> [Theorem 4](#thm-chebyshev) needs only a mean and a [variance](variance-covariance.llms.md#def-variance), not a [distribution](random-variables.llms.md#def-distribution), so it holds for every distribution that has them. That generality makes it loose: for a [Gaussian distribution](random-variables.llms.md#def-normal), the chance of landing more than two [standard deviations](variance-covariance.llms.md#def-sd) from the mean is about 5%, but the [bound](https://morrison-lab.github.io/mcs/chapters/subsets.html#def-bound) at $k = 2$ is 25%.

> **NOTE:**
>
> *Remark*. Bienaymé derived this [bound](https://morrison-lab.github.io/mcs/chapters/subsets.html#def-bound) in 1853 [\[5\]](#ref-bienayme1853), and Chebyshev proved a more general form in 1867 [\[6\]](#ref-tchebichef1867). A modern treatment is in [\[8\]](#ref-blitzstein2019introduction).

> **NOTE:**
>
> **Example 6 (How loose is Chebyshev’s bound for car horsepower?)**
>
> Take the 392 horsepower values in the Auto data described in [Example 4](#exm-clt-auto) as the whole population, and draw one car [at random](probability-basics.llms.md#def-random-choice). For each $k$, the code below counts the share of cars whose horsepower is at least $k$ [standard deviations](variance-covariance.llms.md#def-sd) from the mean, and compares it with the [bound](https://morrison-lab.github.io/mcs/chapters/subsets.html#def-bound) $1/k^2$ from [Theorem 4](#thm-chebyshev).
>
> ``` downlit
> hp <- read.csv("data/auto.csv")$horsepower
> mu <- mean(hp)
> sigma <- sqrt(mean((hp - mu)^2))
>
> k <- c(1.5, 2, 3)
> share_beyond <- sapply(k, function(kk) mean(abs(hp - mu) >= kk * sigma))
> data.frame(k = k, share_of_cars = share_beyond, chebyshev_bound = 1 / k^2)
> ```
>
> The bound holds at every $k$, as [Theorem 4](#thm-chebyshev) guarantees. At $k = 2$ the share of cars is 4.3%, against a bound of 25%, and at $k = 3$ it is 1.3% against 11.1%. The bound is loose because it must hold for every [distribution](random-variables.llms.md#def-distribution) with the same mean and [variance](variance-covariance.llms.md#def-variance).

> **NOTE:**
>
> **Exercise 1 (Chebyshev’s bound for the mean fuel economy)** Let $X_1, \ldots, X_n$ be [IID](independence.llms.md#def-iid) draws of the fuel economy (`mpg`) of a car [chosen at random](probability-basics.llms.md#def-random-choice) from the Auto data, with [population mean](expectation.llms.md#def-expectation) $\mu$ and [variance](variance-covariance.llms.md#def-variance) $\sigma^2$, and let ${{\bar{X}}_{n}} \stackrel{\text{def}}{=}\frac{1}{n}\sum_{i=1}^nX_i$.
>
> Use [Theorem 2](#thm-sum-iid-moments) and [Theorem 4](#thm-chebyshev) to show that for every $\epsilon > 0$,
>
> $${\Pr\mathopen{}\left(\mathopen{}\left|{{\bar{X}}_{n}} - \mu\right|\mathclose{} \ge \epsilon\right)\mathclose{}} \le \frac{\sigma^2}{n\epsilon^2}$$

> **NOTE:**
>
> *Solution 1*. By [Theorem 2](#thm-sum-iid-moments), ${\operatorname{Var}\mathopen{}\left(S_n\right)\mathclose{}} = n\sigma^2$ for $S_n \stackrel{\text{def}}{=}\sum_{i=1}^nX_i$, so ${{\bar{X}}_{n}} = S_n/n$ has mean $\mu$ and [variance](variance-covariance.llms.md#def-variance) $\sigma^2/n$ (a constant factor $c$ scales a variance by $c^2$). Apply [Theorem 4](#thm-chebyshev) to ${{\bar{X}}_{n}}$ with $k\sigma/\sqrt{n} = \epsilon$, that is, $k = \epsilon\sqrt{n}/\sigma$, so $1/k^2 = \sigma^2/(n\epsilon^2)$.

> **NOTE:**
>
> **Exercise 2 (Population variance of the fuel economy)** Compute $\sigma^2$ for the `mpg` column of [`data/auto.csv`](data/auto.csv), treating the 392 cars as the whole population.

> **NOTE:**
>
> *Solution 2*.
>
> ``` downlit
> mpg <- read.csv("data/auto.csv")$mpg
> mu <- mean(mpg)
> sigma2 <- mean((mpg - mu)^2)
> sigma2
> #> [1] 60.76274
> ```
>
> The population [variance](variance-covariance.llms.md#def-variance) of `mpg` is 60.8.

> **NOTE:**
>
> **Exercise 3 (Smallest sample size from Chebyshev’s bound)** With $\sigma^2$ from [Exercise 2](#exr-chebyshev-variance), find the smallest $n$ for which the [bound](https://morrison-lab.github.io/mcs/chapters/subsets.html#def-bound) in [Exercise 1](#exr-chebyshev-sample-size) guarantees ${\Pr\mathopen{}\left(\mathopen{}\left|{{\bar{X}}_{n}} - \mu\right|\mathclose{} \ge 1\right)\mathclose{}} \le 0.05$.

> **NOTE:**
>
> *Solution 3*. Setting $\sigma^2/(n \cdot 1^2) \le 0.05$ gives $n \ge 20\sigma^2$.
>
> ``` downlit
> n_min <- ceiling(20 * sigma2)
> n_min
> #> [1] 1216
> ```
>
> With $\sigma^2$ from [Solution 2](#sol-chebyshev-variance), $n = 1216$ cars suffice.

> **NOTE:**
>
> **Exercise 4 (Simulated misses of the sample mean)** Draw 10,000 samples of the size from [Exercise 3](#exr-chebyshev-min-n) with replacement, and report how many of the sample [means](https://morrison-lab.github.io/lads/linear-algebra-vectors.html#def-mean) ${{\bar{X}}_{n}}$ miss $\mu$ by 1 or more.

> **NOTE:**
>
> *Solution 4*.
>
> ``` downlit
> # Uses mpg and mu from sol-chebyshev-variance,
> # and n_min from sol-chebyshev-min-n.
> set.seed(571)
> xbar <- replicate(10000, mean(sample(mpg, n_min, replace = TRUE)))
> misses <- sum(abs(xbar - mu) >= 1)
> misses
> #> [1] 0
> ```
>
> Out of 10,000 samples of that size, 0 [sample means](https://morrison-lab.github.io/lads/linear-algebra-vectors.html#def-mean) missed $\mu$ by 1 or more, against the 5% (500 samples) the [bound](https://morrison-lab.github.io/mcs/chapters/subsets.html#def-bound) allows.

> **NOTE:**
>
> **Exercise 5 (Why Chebyshev’s bound is loose here)** Explain why the count in [Exercise 4](#exr-chebyshev-simulation) is far below the 5% the [bound](https://morrison-lab.github.io/mcs/chapters/subsets.html#def-bound) allows.

> **NOTE:**
>
> *Solution 5*.
>
> ``` downlit
> normal_approx <- 2 * pnorm(-1 / sqrt(sigma2 / n_min))
> normal_approx
> #> [1] 7.694705e-06
> ```
>
> In [Solution 4](#sol-chebyshev-simulation), the count is far below the 5% (500 samples) the [bound](https://morrison-lab.github.io/mcs/chapters/subsets.html#def-bound) allows. The bound is loose because the sample [mean](https://morrison-lab.github.io/lads/linear-algebra-vectors.html#def-mean) of this many cars is nearly [normal](random-variables.llms.md#def-normal) ([Theorem 1](#thm-clt)), and the normal approximation puts the chance of a miss at about 7.7^{-6}. Chebyshev’s [inequality](https://morrison-lab.github.io/mcs/chapters/divisibility.html#def-inequality) must hold for every [distribution](random-variables.llms.md#def-distribution), as in [Example 6](#exm-chebyshev-auto).

> **NOTE:**
>
> **Theorem 5 (Chebyshev’s inequality for a sample mean)**
>
> Let $X_1, \ldots, X_n$ be [IID](independence.llms.md#def-iid) [random variables](random-variables.llms.md#def-random-variable) with [population mean](expectation.llms.md#def-expectation) $\mu$ and [variance](variance-covariance.llms.md#def-variance) $\sigma^2\in (0, \infty)$, and let ${{\bar{X}}_{n}} \stackrel{\text{def}}{=}\frac{1}{n}\sum_{i=1}^nX_i$. Then, for every positive number $\epsilon$, the [probability](probability-basics.llms.md#def-probability) that the [sample mean](https://morrison-lab.github.io/lads/linear-algebra-vectors.html#def-mean) ${{\bar{X}}_{n}}$ lies at least $\epsilon$ away from $\mu$ is at most $\sigma^2$ divided by $n\epsilon^2$:
>
> $${\Pr\mathopen{}\left(\mathopen{}\left|{{\bar{X}}_{n}} - \mu\right|\mathclose{} \ge \epsilon\right)\mathclose{}} \le \frac{\sigma^2}{n\epsilon^2}$$

> **NOTE:**
>
> *Proof*. This is the solution to [Exercise 1](#exr-chebyshev-sample-size), worked in [Solution 1](#sol-chebyshev-sample-size). It applies [Theorem 4](#thm-chebyshev) to ${{\bar{X}}_{n}}$, whose [variance](variance-covariance.llms.md#def-variance) is $\sigma^2/n$ by [Corollary 2](#cor-mean-iid-moments).

> **NOTE:**
>
> **Lemma 1 (Hoeffding’s lemma)**
>
> Let $X$ be a [random variable](random-variables.llms.md#def-random-variable) with $X \in [0, 1]$ and [mean](expectation.llms.md#def-expectation) $\mu$. Then, for every [real number](https://morrison-lab.github.io/mcs/chapters/sets.html#def-real-numbers) $s$, the [expectation of](expectation.llms.md#def-expectation) $e^{s{\mathopen{}\left(X - \mu\right)\mathclose{}}}$ is at most $e^{s^2/8}$:
>
> $${\mathbb{E}\mathopen{}\left[e^{s{\mathopen{}\left(X - \mu\right)\mathclose{}}}\right]\mathclose{}} \le e^{s^2/8}
> \tag{14}$$

> **NOTE:**
>
> *Proof*. First [bound](https://morrison-lab.github.io/mcs/chapters/subsets.html#def-bound) $e^{sX}$ by a line. The [function](https://morrison-lab.github.io/mcs/chapters/functions.html#def-function) $x \mapsto e^{x}$ is [convex](https://morrison-lab.github.io/mds/algebra-convexity.html#def-convex-function), and for $X \in [0, 1]$ the number $sX$ is the [weighted average](https://morrison-lab.github.io/lads/linear-algebra-vectors.html#def-weighted-average) $(1 - X) \cdot 0 + X \cdot s$, so
>
> $$\begin{aligned}
> e^{sX}
> &\le (1 - X) e^{0} + X e^{s}
> && \text{(convexity of the exponential)} \\
> &= 1 - X + X e^{s}
> && \text{(} e^{0} = 1 \text{)}
> \end{aligned}$$
>
> Take the [expectation of](expectation.llms.md#def-expectation) both sides, which preserves the [inequality](https://morrison-lab.github.io/mcs/chapters/divisibility.html#def-inequality):
>
> $$\begin{aligned}
> {\mathbb{E}\mathopen{}\left[e^{sX}\right]\mathclose{}}
> &\le 1 - {\mathbb{E}\mathopen{}\left[X\right]\mathclose{}} + {\mathbb{E}\mathopen{}\left[X\right]\mathclose{}} e^{s}
> && \text{(linearity of expectation)} \\
> &= 1 - \mu+ \mu e^{s}
> && \text{(definition of } \mu\text{)}
> \end{aligned}$$
>
> The number $1 - \mu+ \mu e^{s}$ is a weighted average of $1$ and $e^{s}$ with weights $1 - \mu$ and $\mu$, so it is positive. Multiply by the constant $e^{-s\mu}$ and write the right side as a [power](https://morrison-lab.github.io/mds/algebra-basics.html#def-power) of $e$:
>
> $$\begin{aligned}
> {\mathbb{E}\mathopen{}\left[e^{s{\mathopen{}\left(X - \mu\right)\mathclose{}}}\right]\mathclose{}}
> &= e^{-s\mu} {\mathbb{E}\mathopen{}\left[e^{sX}\right]\mathclose{}}
> && \text{(} e^{-s\mu} \text{ is a constant)} \\
> &\le e^{-s\mu} \mathopen{}\left(1 - \mu+ \mu e^{s}\right)\mathclose{}
> && \text{(the bound above)} \\
> &= e^{L(s)}
> && \text{(define } L(s) \stackrel{\text{def}}{=}-s\mu+ \log\mathopen{}\left(1 - \mu+ \mu e^{s}\right)\mathclose{} \text{)}
> \end{aligned}
> \tag{15}$$
>
> It remains to show $L(s) \le s^2/8$. Write
>
> $$p(s) \stackrel{\text{def}}{=}\frac{\mu e^{s}}{1 - \mu+ \mu e^{s}},$$
>
> which lies in $[0, 1]$. The first [derivative](https://morrison-lab.github.io/mds/calculus-derivatives.html#def-derivative) of $L$ is
>
> $$\begin{aligned}
> L'(s)
> &= -\mu+ \frac{\mu e^{s}}{1 - \mu+ \mu e^{s}}
> && \text{(chain rule for the logarithm)} \\
> &= -\mu+ p(s)
> && \text{(definition of } p \text{)}
> \end{aligned}$$
>
> The derivative of $p$ is
>
> $$\begin{aligned}
> p'(s)
> &= \frac{\mu e^{s}\mathopen{}\left(1 - \mu+ \mu e^{s}\right)\mathclose{} - \mu e^{s} \cdot \mu e^{s}}{\mathopen{}\left(1 - \mu+ \mu e^{s}\right)\mathclose{}^2}
> && \text{(quotient rule)} \\
> &= \frac{\mu e^{s}\mathopen{}\left(1 - \mu\right)\mathclose{}}{\mathopen{}\left(1 - \mu+ \mu e^{s}\right)\mathclose{}^2}
> && \text{(the } \mu^2 e^{2s} \text{ terms cancel)} \\
> &= p(s)\mathopen{}\left(1 - p(s)\right)\mathclose{}
> && \text{(} 1 - p(s) = \tfrac{1 - \mu}{1 - \mu+ \mu e^{s}} \text{)}
> \end{aligned}$$
>
> so $L''(s) = p'(s) = p(s)\mathopen{}\left(1 - p(s)\right)\mathclose{}$. [Completing the square](https://morrison-lab.github.io/mds/algebra-polynomials.html#def-completing-the-square) gives
>
> $$\begin{aligned}
> p(s)\mathopen{}\left(1 - p(s)\right)\mathclose{}
> &= \frac{1}{4} - \mathopen{}\left(p(s) - \frac{1}{2}\right)\mathclose{}^2
> && \text{(complete the square)} \\
> &\le \frac{1}{4}
> && \text{(a square is not negative)}
> \end{aligned}$$
>
> At $s = 0$, $L(0) = 0 + \log 1 = 0$ and $L'(0) = -\mu+ \mu= 0$. By Taylor’s [theorem](https://morrison-lab.github.io/mcs/chapters/direct-proof.html#def-theorem) in Lagrange’s form, there is a number $\xi$ between $0$ and $s$ with
>
> $$\begin{aligned}
> L(s)
> &= L(0) + L'(0)\, s + \frac{L''(\xi)}{2} s^2
> && \text{(Taylor's theorem)} \\
> &= \frac{L''(\xi)}{2} s^2
> && \text{(} L(0) = L'(0) = 0 \text{)} \\
> &\le \frac{s^2}{8}
> && \text{(} L''(\xi) \le \tfrac{1}{4} \text{)}
> \end{aligned}$$
>
> Therefore:
>
> $$\begin{aligned}
> {\mathbb{E}\mathopen{}\left[e^{s{\mathopen{}\left(X - \mu\right)\mathclose{}}}\right]\mathclose{}}
> &\le e^{L(s)}
> && \text{(}\href{#eq-hoeffding-lemma-exponent}{\text{Equation~15}}\text{)} \\
> &\le e^{s^2/8}
> && \text{(} L(s) \le s^2/8 \text{)}
> \end{aligned}
> \tag{16}$$

> **NOTE:**
>
> *Remark*.
>
> Hoeffding [\[10\]](#ref-hoeffding1963) controls the [moment generating function](moments.llms.md#def-mgf) ${\mathbb{E}\mathopen{}\left[e^{s{\mathopen{}\left(X - \mu\right)\mathclose{}}}\right]\mathclose{}}$ in a [lemma](https://morrison-lab.github.io/mcs/chapters/direct-proof.html#def-lemma) that the literature calls Hoeffding’s lemma.

> **NOTE:**
>
> **Theorem 6 (Hoeffding’s inequality)**
>
> Let $X_1, \ldots, X_n$ be [IID](independence.llms.md#def-iid) [random variables](random-variables.llms.md#def-random-variable) with $X_i \in [0, 1]$ and [population mean](expectation.llms.md#def-expectation) $\mu$, and let ${{\bar{X}}_{n}} \stackrel{\text{def}}{=}\frac{1}{n}\sum_{i=1}^nX_i$. Let $\varepsilon$ be a positive number. Then the [probability](probability-basics.llms.md#def-probability) ${\Pr\mathopen{}\left({{\bar{X}}_{n}} - \mu\ge \varepsilon\right)\mathclose{}}$ that ${{\bar{X}}_{n}}$ is at least $\varepsilon$ above $\mu$ is at most $e^{-2n\varepsilon^2}$ [\[11\]](#ref-wikipedia_hoeffdings_inequality):
>
> $${\Pr\mathopen{}\left({{\bar{X}}_{n}} - \mu\ge \varepsilon\right)\mathclose{}} \le e^{-2n\varepsilon^2}
> \tag{17}$$

> **NOTE:**
>
> *Proof*. Let the free parameter be $s > 0$. The number $sn$ is positive, and the [exponential function](https://morrison-lab.github.io/mds/algebra-exponentials.html#def-exponential-function) is increasing. So these two [events](probability-basics.llms.md#def-event) are the same:
>
> $${\mathopen{}\left\{{{\bar{X}}_{n}} - \mu\ge \varepsilon\right\}\mathclose{}} = {\mathopen{}\left\{e^{sn{\mathopen{}\left({{\bar{X}}_{n}} - \mu\right)\mathclose{}}} \ge e^{sn\varepsilon}\right\}\mathclose{}}
> \tag{18}$$
>
> The [random variable](random-variables.llms.md#def-random-variable) $e^{sn{\mathopen{}\left({{\bar{X}}_{n}} - \mu\right)\mathclose{}}}$ is positive, so [Markov’s inequality](#thm-markov) applies:
>
> $$\begin{aligned}
> {\Pr\mathopen{}\left({{\bar{X}}_{n}} - \mu\ge \varepsilon\right)\mathclose{}}
> &= {\Pr\mathopen{}\left(e^{sn{\mathopen{}\left({{\bar{X}}_{n}} - \mu\right)\mathclose{}}} \ge e^{sn\varepsilon}\right)\mathclose{}}
> && \text{(the exponential is increasing)} \\
> &\le e^{-sn\varepsilon} {\mathbb{E}\mathopen{}\left[e^{sn{\mathopen{}\left({{\bar{X}}_{n}} - \mu\right)\mathclose{}}}\right]\mathclose{}}
> && \text{(Markov's inequality)}
> \end{aligned}
> \tag{19}$$
>
> Rewrite the [exponent](https://morrison-lab.github.io/mds/algebra-basics.html#def-power-exponent) as a [sum](https://morrison-lab.github.io/mds/algebra-sums.html#def-summation), so that the [power](https://morrison-lab.github.io/mds/algebra-basics.html#def-power) of $e$ becomes a product:
>
> $$\begin{aligned}
> e^{sn{\mathopen{}\left({{\bar{X}}_{n}} - \mu\right)\mathclose{}}}
> &= e^{s\sum_{i=1}^n{\mathopen{}\left(X_i - \mu\right)\mathclose{}}}
> && \text{(} n{{\bar{X}}_{n}} = \sum_{i=1}^nX_i \text{)} \\
> &= \prod_{i=1}^{n} e^{s{\mathopen{}\left(X_i - \mu\right)\mathclose{}}}
> && \text{(} e^{a + b} = e^{a} e^{b} \text{)}
> \end{aligned}
> \tag{20}$$
>
> Each factor is a [function](https://morrison-lab.github.io/mcs/chapters/functions.html#def-function) of one of the [independent](independence.llms.md#def-indpt) random variables, so [the factors are independent](independence.llms.md#thm-indpt-functions). The [expectation of a product of two independent random variables](covariance.llms.md#thm-indpt-uncorrelated) is the product of their [expectations](expectation.llms.md#def-expectation). Apply that [result](https://morrison-lab.github.io/mcs/chapters/direct-proof.html#def-result) one factor at a time: the product of the factors so far and the next factor are [functions of separate groups of independent random variables](independence.llms.md#thm-indpt-groups), so they are independent. That result covers [variables that are not discrete](independence.llms.md#rem-indpt-groups) too. Then apply [Lemma 1](#lem-hoeffding) to each factor:
>
> $$\begin{aligned}
> {\mathbb{E}\mathopen{}\left[e^{sn{\mathopen{}\left({{\bar{X}}_{n}} - \mu\right)\mathclose{}}}\right]\mathclose{}}
> &= \prod_{i=1}^{n} {\mathbb{E}\mathopen{}\left[e^{s{\mathopen{}\left(X_i - \mu\right)\mathclose{}}}\right]\mathclose{}}
> && \text{(independence)} \\
> &\le \prod_{i=1}^{n} e^{s^2/8}
> && \text{(Hoeffding's lemma)} \\
> &= e^{ns^2/8}
> && \text{(} n \text{ equal factors)}
> \end{aligned}
> \tag{21}$$
>
> Combining [Equation 19](#eq-hoeffding-markov) and [Equation 21](#eq-hoeffding-factors), for every $s > 0$,
>
> $${\Pr\mathopen{}\left({{\bar{X}}_{n}} - \mu\ge \varepsilon\right)\mathclose{}} \le e^{-sn\varepsilon+ ns^2/8}.$$
>
> The right side is smallest where the exponent $-sn\varepsilon+ ns^2/8$ is smallest. The exponent is a quadratic in $s$ with a positive [leading coefficient](https://morrison-lab.github.io/mds/algebra-polynomials.html#def-polynomial-leading-coefficient), so it has one [minimum](https://morrison-lab.github.io/mds/algebra-basics.html#def-minimum), where its [derivative](https://morrison-lab.github.io/mds/calculus-derivatives.html#def-derivative) is zero. Its derivative in $s$ is $-n\varepsilon+ ns/4$, which is zero at $s = 4\varepsilon$, and $4\varepsilon> 0$ is allowed. There the exponent is
>
> $$\begin{aligned}
> -4\varepsilon\cdot n\varepsilon+ \frac{n(4\varepsilon)^2}{8}
> &= -4n\varepsilon^2 + 2n\varepsilon^2
> && \text{(substitute } s = 4\varepsilon\text{)} \\
> &= -2n\varepsilon^2
> && \text{(combine like terms)}
> \end{aligned}$$
>
> which is the claim.

> **NOTE:**
>
> **Corollary 4 (Hoeffding’s inequality, two-sided)**
>
> Under the assumptions of [Theorem 6](#thm-hoeffding), [for every](https://morrison-lab.github.io/mcs/chapters/predicates-quantifiers.html#def-universal-quantifier) positive number $\varepsilon$, the [probability](probability-basics.llms.md#def-probability) that the [sample mean](https://morrison-lab.github.io/lads/linear-algebra-vectors.html#def-mean) ${{\bar{X}}_{n}}$ is at least $\varepsilon$ away from $\mu$ is at most $2e^{-2n\varepsilon^2}$:
>
> $${\Pr\mathopen{}\left(\mathopen{}\left|{{\bar{X}}_{n}} - \mu\right|\mathclose{} \ge \varepsilon\right)\mathclose{}} \le 2e^{-2n\varepsilon^2}.
> \tag{22}$$

> **NOTE:**
>
> *Proof*. The variables $1 - X_1, \ldots, 1 - X_n$ are [IID](independence.llms.md#def-iid), lie in $[0, 1]$, and have mean $1 - \mu$. Their [sample mean](https://morrison-lab.github.io/lads/linear-algebra-vectors.html#def-mean) is $1 - {{\bar{X}}_{n}}$, so [Theorem 6](#thm-hoeffding) applied to them gives
>
> $$\begin{aligned}
> &{\Pr\mathopen{}\left(\mu- {{\bar{X}}_{n}} \ge \varepsilon\right)\mathclose{}} \\
> &= {\Pr\mathopen{}\left((1 - {{\bar{X}}_{n}}) - (1 - \mu) \ge \varepsilon\right)\mathclose{}}
> && \text{(rearrange the event)} \\
> &\le e^{-2n\varepsilon^2}
> && \text{(Hoeffding's inequality for } 1 - X_i \text{)}
> \end{aligned}
> \tag{23}$$
>
> The [event](probability-basics.llms.md#def-event) ${\mathopen{}\left\{\mathopen{}\left|{{\bar{X}}_{n}} - \mu\right|\mathclose{} \ge \varepsilon\right\}\mathclose{}}$ is the [union](https://morrison-lab.github.io/mcs/chapters/set-operations.html#def-union) of ${\mathopen{}\left\{{{\bar{X}}_{n}} - \mu\ge \varepsilon\right\}\mathclose{}}$ and ${\mathopen{}\left\{\mu- {{\bar{X}}_{n}} \ge \varepsilon\right\}\mathclose{}}$. The [probability](probability-basics.llms.md#def-probability) of a union is at most the [sum](https://morrison-lab.github.io/mds/algebra-sums.html#def-summation) of the probabilities, so
>
> $$\begin{aligned}
> &{\Pr\mathopen{}\left(\mathopen{}\left|{{\bar{X}}_{n}} - \mu\right|\mathclose{} \ge \varepsilon\right)\mathclose{}} \\
> &\le {\Pr\mathopen{}\left({{\bar{X}}_{n}} - \mu\ge \varepsilon\right)\mathclose{}} + {\Pr\mathopen{}\left(\mu- {{\bar{X}}_{n}} \ge \varepsilon\right)\mathclose{}}
> && \text{(union bound)} \\
> &\le e^{-2n\varepsilon^2} + e^{-2n\varepsilon^2}
> && \text{(Hoeffding's inequality, twice)} \\
> &= 2e^{-2n\varepsilon^2}
> && \text{(combine like terms)}
> \end{aligned}
> \tag{24}$$

> **NOTE:**
>
> *Remark*.
>
> Hoeffding stated the [inequality](https://morrison-lab.github.io/mcs/chapters/divisibility.html#def-inequality) for [sums](https://morrison-lab.github.io/mds/algebra-sums.html#def-summation) of [independent](independence.llms.md#def-indpt) [bounded](https://morrison-lab.github.io/mds/algebra-convexity.html#def-bounded) [random variables](random-variables.llms.md#def-random-variable), with different [bounds](https://morrison-lab.github.io/mcs/chapters/subsets.html#def-bound) for each term [\[10\]](#ref-hoeffding1963). This page states the case of the [sample mean](https://morrison-lab.github.io/lads/linear-algebra-vectors.html#def-mean) of [IID](independence.llms.md#def-iid) variables in $[0, 1]$, which is the case that bounds the gap between a sample [proportion](https://morrison-lab.github.io/mds/algebra-sums.html#def-proportion) and the [probability](probability-basics.llms.md#def-probability) it estimates. For an [indicator](https://morrison-lab.github.io/mds/indicator-functions.html#def-indicator-function) variable, $\mu$ is the probability of the [event](probability-basics.llms.md#def-event) and ${{\bar{X}}_{n}}$ is the share of the $n$ draws in which it [occurs](probability-basics.llms.md#def-occurs).

> **NOTE:**
>
> **Example 7 (How loose is Hoeffding’s bound for the share of efficient cars?)**
>
> Take the 392 cars in the Auto data described in [Example 4](#exm-clt-auto) as the whole population, and call a car efficient if its fuel economy (`mpg`) is above $25$. Let $X_i = 1$ if the $i$th car drawn [at random](probability-basics.llms.md#def-random-choice) is efficient and $X_i = 0$ otherwise, so $\mu$ is the share of efficient cars and ${{\bar{X}}_{n}}$ is the share in a sample of $n$ draws. Each $X_i$ lies in $[0, 1]$, and the draws are made with replacement, so the $X_i$ are [IID](independence.llms.md#def-iid) and [Corollary 4](#cor-hoeffding-two-sided) applies. The code below draws $10{,}000$ samples of each size, computes the [proportion](https://morrison-lab.github.io/mds/algebra-sums.html#def-proportion) of samples whose share misses $\mu$ by at least $\varepsilon= 0.1$. It compares that proportion with the [bound](https://morrison-lab.github.io/mcs/chapters/subsets.html#def-bound) $2e^{-2n\varepsilon^2}$ of [Equation 22](#eq-hoeffding) and the bound $\sigma^2/(n\varepsilon^2)$ that Chebyshev’s [inequality](https://morrison-lab.github.io/mcs/chapters/divisibility.html#def-inequality) gives ([Theorem 5](#thm-chebyshev-sample-mean)).
>
> ``` downlit
> mpg <- read.csv("data/auto.csv")$mpg
> efficient <- as.numeric(mpg > 25)
> mu <- mean(efficient)
> sigma2 <- mean((efficient - mu)^2)
> tol <- 0.1
>
> n <- c(50, 100, 200, 400)
> set.seed(571)
> share_missed <- sapply(n, function(nn) {
>   xbar <- replicate(10000, mean(sample(efficient, nn, replace = TRUE)))
>   mean(abs(xbar - mu) >= tol)
> })
> hoeffding_bound <- pmin(1, 2 * exp(-2 * n * tol^2))
> chebyshev_bound <- pmin(1, sigma2 / (n * tol^2))
> data.frame(
>   n = n,
>   share_missed = share_missed,
>   hoeffding_bound = hoeffding_bound,
>   chebyshev_bound = chebyshev_bound
> )
> ```
>
> The simulated proportions lie below both bounds at every sample size, as they should: the bounds apply to the true [probabilities](probability-basics.llms.md#def-probability) these proportions estimate. The share of efficient cars is 0.398. For $n = 50$ and $n = 100$ Chebyshev’s bound is the smaller of the two, but the Hoeffding bound falls exponentially in $n$ while the Chebyshev bound falls only like $1/n$, so at $n = 200$ and $n = 400$ Hoeffding’s is the smaller. At $n = 400$ the Hoeffding bound is 0.00067, against 0.06 for Chebyshev, and 0 of the 10,000 samples missed. Both bounds are loose because they must hold for every [distribution](random-variables.llms.md#def-distribution) of this kind, not only for this one.

# 4 The law of large numbers

> **NOTE:**
>
> **Definition 2 (Convergence in probability)** A [sequence](https://morrison-lab.github.io/mcs/chapters/functions.html#def-sequence) of [random variables](random-variables.llms.md#def-random-variable) $Y_1, Y_2, \ldots$ **converges in probability** to a constant $c$ [\[12\]](#ref-wikipedia_convergence_of_random_variables) if, for every distance $\varepsilon > 0$, the [probability](probability-basics.llms.md#def-probability) that $Y_n$ lies at least $\varepsilon$ away from $c$ goes to zero as $n$ grows:
>
> $$\lim_{n \to \infty} {\Pr\mathopen{}\left(\mathopen{}\left|Y_n - c\right|\mathclose{} \ge \varepsilon\right)\mathclose{}} = 0$$
>
> We write $Y_n \overset{\scriptstyle p}{\longrightarrow}c$.
>
> > **NOTE:**
> >
> > Casella and Berger [\[13\]](#ref-CaseBerg01), Def. 5.5.1.

> **NOTE:**
>
> **Theorem 7 (Weak law of large numbers)** Let $X_1, X_2, \ldots$ be [IID](independence.llms.md#def-iid) [random variables](random-variables.llms.md#def-random-variable) with [population mean](expectation.llms.md#def-expectation) $\mu$ and [variance](variance-covariance.llms.md#def-variance) $\sigma^2\in (0, \infty)$, and let ${{\bar{X}}_{n}} \stackrel{\text{def}}{=}\frac{1}{n}\sum_{i=1}^nX_i$ be the [sample mean](https://morrison-lab.github.io/lads/linear-algebra-vectors.html#def-mean). Then the sample mean [converges in probability](#def-convergence-in-probability) to $\mu$ [\[14\]](#ref-wikipedia_law_of_large_numbers):
>
> $${{\bar{X}}_{n}} \overset{\scriptstyle p}{\longrightarrow}\mu$$
>
> > **NOTE:**
> >
> > Casella and Berger [\[13\]](#ref-CaseBerg01), Thm. 5.5.2.

> **NOTE:**
>
> *Proof*. By [Corollary 2](#cor-mean-iid-moments), ${\mathbb{E}\mathopen{}\left[{{\bar{X}}_{n}}\right]\mathclose{}} = \mu$ and ${\operatorname{Var}\mathopen{}\left({{\bar{X}}_{n}}\right)\mathclose{}} = \sigma^2/n$.
>
> Let the tolerance be $\varepsilon > 0$ and let the multiplier be $k \stackrel{\text{def}}{=}\varepsilon \sqrt{n} / \sigma$, so that $k \sigma/ \sqrt{n} = \varepsilon$. [Chebyshev’s inequality](#thm-chebyshev) for ${{\bar{X}}_{n}}$, whose [standard deviation](variance-covariance.llms.md#def-sd) is $\sigma/ \sqrt{n}$, gives
>
> $$\begin{aligned}
> 0 \le {\Pr\mathopen{}\left(\mathopen{}\left|{{\bar{X}}_{n}} - \mu\right|\mathclose{} \ge \varepsilon\right)\mathclose{}}
> &= {\Pr\mathopen{}\left(\mathopen{}\left|{{\bar{X}}_{n}} - \mu\right|\mathclose{} \ge k \frac{\sigma}{\sqrt{n}}\right)\mathclose{}}
> && \text{(definition of $k$)}\\
> &\le \frac{1}{k^2}
> && \text{(Chebyshev's inequality)}\\
> &= \frac{\sigma^2}{n \varepsilon^2}
> && \text{(substitute $k$)}
> \end{aligned}$$
>
> The [bound](https://morrison-lab.github.io/mcs/chapters/subsets.html#def-bound) goes to zero as $n \to \infty$, so the [probability](probability-basics.llms.md#def-probability), squeezed between zero and the bound, goes to zero. This holds for every $\varepsilon > 0$.

> **NOTE:**
>
> **Example 8 (The average fuel economy of many randomly drawn cars settles near the population mean)** Take the cars in the Auto data described in [Example 4](#exm-clt-auto) as the whole population. Let $X_i$ be the fuel economy (`mpg`) of the $i$th car drawn [at random](probability-basics.llms.md#def-random-choice), with replacement. The draws are [IID](independence.llms.md#def-iid). By [the population-mean proposition](expectation.llms.md#prp-population-mean-expectation), their population mean $\mu$ is the [average](https://morrison-lab.github.io/lads/linear-algebra-vectors.html#def-mean) `mpg` over all the cars. The code for [Figure 7](#fig-wlln-auto) draws $10{,}000$ cars. It then plots the running average ${{\bar{X}}_{n}}$ of the first $n$ draws against $n$.
>
> ``` downlit
> auto <- readr::read_csv("data/auto.csv", show_col_types = FALSE)
> mu <- mean(auto$mpg)
>
> n_draws <- 10000
> set.seed(571)
> draws <- sample(auto$mpg, size = n_draws, replace = TRUE)
> draw_number <- seq_len(n_draws)
> running <- tibble::tibble(
>   n = draw_number,
>   running_mean = cumsum(draws) / n
> )
>
> running |>
>   ggplot2::ggplot() +
>   ggplot2::aes(x = n, y = running_mean) +
>   ggplot2::geom_line() +
>   ggplot2::geom_hline(yintercept = mu, linetype = "dashed") +
>   ggplot2::scale_x_log10() +
>   ggplot2::labs(x = "Number of draws n", y = "Running average mpg")
> ```
>
> > **NOTE:**
> >
> > [![A line plot with the number of draws on a logarithmic horizontal axis from 1 to 10,000 and the running average miles per gallon on the vertical axis. The line swings by several miles per gallon over the first few draws, then narrows and stays close to a dashed horizontal line at the population mean, about 23.4.](limit-theorems_files/figure-html/fig-wlln-auto-1.png)](limit-theorems_files/figure-html/fig-wlln-auto-1.png "Figure 7: Running average of the fuel economy of cars drawn at random, with replacement, from the Auto data. The dashed line is the population mean.")
> >
> > Figure 7: Running average of the fuel economy of cars drawn at random, with replacement, from the Auto data. The dashed line is the population mean.
>
> The population mean is $\mu=$ 23.45 miles per gallon. Over the first $10$ draws, the running average misses it by as much as 5.45 miles per gallon. From draw $1{,}000$ on, it never misses by more than 0.24.

> **NOTE:**
>
> *Remark 2* (The expectation is the long-run average of repeated draws). The [weak law of large numbers](#thm-wlln) gives the [expectation](expectation.llms.md#def-expectation) a second reading. Draw $X_1, X_2, \ldots$ [independently](independence.llms.md#def-indpt) from the [distribution](random-variables.llms.md#def-distribution) of $X$, so that they are [IID](independence.llms.md#def-iid) with [population mean](expectation.llms.md#def-expectation) ${\mathbb{E}\mathopen{}\left[X\right]\mathclose{}}$. The [sample mean](https://morrison-lab.github.io/lads/linear-algebra-vectors.html#def-mean) of the first $n$ draws then [converges in probability](#def-convergence-in-probability) to ${\mathbb{E}\mathopen{}\left[X\right]\mathclose{}}$: for a large $n$, the [average](https://morrison-lab.github.io/lads/linear-algebra-vectors.html#def-mean) of the draws is very probably close to ${\mathbb{E}\mathopen{}\left[X\right]\mathclose{}}$. So the expectation is the value that the average of many repeated draws settles near.
>
> For a [finite](https://morrison-lab.github.io/mcs/chapters/cardinality.html#def-finite-set) population, the two readings agree. [The population-mean proposition](expectation.llms.md#prp-population-mean-expectation) shows that ${\mathbb{E}\mathopen{}\left[X\right]\mathclose{}}$ is the average over the whole population when $X$ is the value of one unit [chosen at random](probability-basics.llms.md#def-random-choice). Units drawn [at random](probability-basics.llms.md#def-random-choice) with replacement are IID, so the average over many draws settles near that population average.

# 5 Convergence to a constant

> **NOTE:**
>
> **Exercise 6 (Deriving convergence in distribution from convergence in probability)**
>
> Let $X_1, X_2, \ldots$ be [random variables](random-variables.llms.md#def-random-variable) that [converge in probability](#def-convergence-in-probability) to a constant $c$. Let $X$ have the [point mass](point-masses.llms.md#def-point-mass) at $c$ as its [distribution](random-variables.llms.md#def-distribution).
>
> Show that $X_n$ [converges in distribution](#def-convergence-in-distribution) to $X$.

> **NOTE:**
>
> *Solution 6*.
>
> The [CDF](cumulative-distributions.llms.md#def-cdf) of $X$ is $0$ below $c$ and $1$ from $c$ on, so $c$ is the only number where that CDF is not [continuous](https://morrison-lab.github.io/mds/calculus-integration.html#def-continuous). Take any other number $x$, and let $\varepsilon\stackrel{\text{def}}{=}\mathopen{}\left|x- c\right|\mathclose{}$, which is positive.
>
> *Below the constant.* Let $x< c$, so that $x= c- \varepsilon$. If $X_n \le x$, then $X_n$ is at least $\varepsilon$ away from $c$. So [Theorem: An event has at least the probability of every event inside it](probability-basics.llms.md#thm-prob-monotone) gives:
>
> $$\begin{aligned}
> 0 \le {\Pr\mathopen{}\left(X_n \le x\right)\mathclose{}}
> &\le {\Pr\mathopen{}\left(\mathopen{}\left|X_n - c\right|\mathclose{} \ge \varepsilon\right)\mathclose{}}
> && \text{(one event implies the other)} \\
> &\to 0
> && \text{(convergence in probability)}
> \end{aligned}
> \tag{25}$$
>
> *Above the constant.* Let $x> c$, so that $x= c+ \varepsilon$. If $X_n > x$, then $X_n$ is again at least $\varepsilon$ away from $c$. So [Theorem: An event has at least the probability of every event inside it](probability-basics.llms.md#thm-prob-monotone) gives:
>
> $$\begin{aligned}
> 1 \ge {\Pr\mathopen{}\left(X_n \le x\right)\mathclose{}}
> &= 1 - {\Pr\mathopen{}\left(X_n > x\right)\mathclose{}}
> && \text{(complement rule)} \\
> &\ge 1 - {\Pr\mathopen{}\left(\mathopen{}\left|X_n - c\right|\mathclose{} \ge \varepsilon\right)\mathclose{}}
> && \text{(one event implies the other)} \\
> &\to 1
> && \text{(convergence in probability)}
> \end{aligned}
> \tag{26}$$
>
> Below and above $c$, ${\Pr\mathopen{}\left(X_n \le x\right)\mathclose{}}$ approaches ${\Pr\mathopen{}\left(X\le x\right)\mathclose{}}$, so $X_n \overset{\scriptstyle d}{\longrightarrow}X$.

> **NOTE:**
>
> **Theorem 8 (Convergence in probability to a constant implies convergence in distribution to that constant)**
>
> If the [random variables](random-variables.llms.md#def-random-variable) $X_1, X_2, \ldots$ [converge in probability](#def-convergence-in-probability) to a constant $c$, then they [converge in distribution](#def-convergence-in-distribution) to a random variable $X$ whose [distribution](random-variables.llms.md#def-distribution) is the [point mass](point-masses.llms.md#def-point-mass) at $c$ [\[1, Theorem 25.3\]](#ref-billingsley1995probability):
>
> $$\mathopen{}\left(X_n \overset{\scriptstyle p}{\longrightarrow}c\right)\mathclose{} \implies \mathopen{}\left(X_n \overset{\scriptstyle d}{\longrightarrow}X\right)\mathclose{}
> \quad \text{if } {\Pr\mathopen{}\left(X= c\right)\mathclose{}} = 1
> \tag{27}$$

> **NOTE:**
>
> *Proof*. Let $x$ be any number other than $c$. Suppose that $\mathopen{}\left|X_n - c\right|\mathclose{} < \mathopen{}\left|x- c\right|\mathclose{}$. Then $X_n$ and $c$ are on the same side of $x$, so $X_n \le x$ [exactly when](https://morrison-lab.github.io/mcs/chapters/propositional-logic.html#def-iff) $c\le x$. The [indicators](https://morrison-lab.github.io/mds/indicator-functions.html#def-indicator-function) of these two [inequalities](https://morrison-lab.github.io/mcs/chapters/divisibility.html#def-inequality) can therefore differ only when $\mathopen{}\left|X_n - c\right|\mathclose{} \ge \mathopen{}\left|x- c\right|\mathclose{}$:
>
> $$\begin{aligned}
> &\mathopen{}\left|{\Pr\mathopen{}\left(X_n \le x\right)\mathclose{}} - {\Pr\mathopen{}\left(X\le x\right)\mathclose{}}\right|\mathclose{} \\
> &= \mathopen{}\left|{\Pr\mathopen{}\left(X_n \le x\right)\mathclose{}} - {\mathbb{1}\mathopen{}\left(c\le x\right)\mathclose{}}\right|\mathclose{}
> && \text{(point mass at } c\text{)} \\
> &\le {\Pr\mathopen{}\left(\mathopen{}\left|X_n - c\right|\mathclose{} \ge \mathopen{}\left|x- c\right|\mathclose{}\right)\mathclose{}}
> && \text{(the indicators differ only then)} \\
> &\to 0
> && \text{(convergence in probability)}
> \end{aligned}
> \tag{28}$$
>
> The [CDF](cumulative-distributions.llms.md#def-cdf) of $X$ is [continuous at](https://morrison-lab.github.io/mds/calculus-integration.html#def-continuous) every number except $c$, so [Equation 28](#eq-in-probability-in-distribution-gap) is what [Definition 1](#def-convergence-in-distribution) requires.

> **NOTE:**
>
> **Example 9 (The CDF of a sample share approaches a single jump at the share of all the cars)**
>
> Draw cars from the [Auto data](#exm-clt-auto) as in [Example 5](#exm-clt-in-distribution), and let ${{\bar{X}}_{n}} = S_n / n$ be the share of the first $n$ draws that have eight cylinders. [Theorem 7](#thm-wlln) says that ${{\bar{X}}_{n}}$ [converges in probability](#def-convergence-in-probability) to the share $\pi$ of all the cars in the data. Then [Theorem 8](#thm-in-probability-in-distribution) says that ${{\bar{X}}_{n}}$ [converges in distribution](#def-convergence-in-distribution) to the [point mass](point-masses.llms.md#def-point-mass) at $\pi$.
>
> Since $S_n \sim {\operatorname{Bin}\mathopen{}\left(n, \pi\right)\mathclose{}}$, the code can calculate each [CDF](cumulative-distributions.llms.md#def-cdf) exactly:
>
> $${\Pr\mathopen{}\left({{\bar{X}}_{n}} \le x\right)\mathclose{}} = {\Pr\mathopen{}\left(S_n \le nx\right)\mathclose{}}
> \tag{29}$$
>
> Show code
>
> ``` downlit
> auto <- readr::read_csv("data/auto.csv", show_col_types = FALSE)
> eight_share <- mean(auto$cylinders == 8)
> sizes <- c(10, 100, 1000)
>
> # one flat piece of each staircase per count; before the first count it is 0
> share_pieces <-
>   tibble::tibble(draws = sizes) |>
>   dplyr::reframe(
>     .by = draws,
>     count = -1:draws,
>     dot_size = dplyr::if_else(draws == 10, 1.5, 0.6),
>     cdf = pbinom(count, draws, eight_share),
>     from = dplyr::if_else(count < 0, -Inf, count / draws),
>     to = dplyr::if_else(count == draws, Inf, (count + 1) / draws)
>   ) |>
>   dplyr::mutate(n = factor(draws, levels = sizes))
> closed_ends <- dplyr::filter(share_pieces, draws < 1000, count >= 0)
> open_ends <- dplyr::filter(share_pieces, draws < 1000, count < draws)
> share_limits <- c(0, 0.7)
> share_label <- "Share of draws with eight cylinders (x)"
> cdf_label <- "Cumulative probability"
>
> share_plot <-
>   share_pieces |>
>   ggplot2::ggplot() +
>   ggplot2::aes(
>     y = cdf,
>     colour = n
>   ) +
>   ggplot2::geom_vline(
>     xintercept = eight_share,
>     linetype = "dashed"
>   ) +
>   ggplot2::geom_segment(
>     ggplot2::aes(
>       x = from,
>       xend = to,
>       yend = cdf
>     )
>   ) +
>   ggplot2::geom_point(
>     data = closed_ends,
>     ggplot2::aes(
>       x = from,
>       size = dot_size
>     )
>   ) +
>   ggplot2::geom_point(
>     data = open_ends,
>     ggplot2::aes(
>       x = to,
>       size = dot_size
>     ),
>     shape = 21,
>     stroke = 0.3,
>     fill = "white"
>   ) +
>   ggplot2::scale_colour_viridis_d(end = 0.85) +
>   ggplot2::scale_size_identity() +
>   ggplot2::coord_cartesian(xlim = share_limits) +
>   ggplot2::labs(
>     x = share_label,
>     y = cdf_label
>   ) +
>   ggplot2::theme(legend.position = "bottom")
>
> print(share_plot)
> ```
>
> > **NOTE:**
> >
> > [![Three sets of flat steps that rise past height one half near a dashed vertical line at 0.26. The steps for 10 draws are wide, from about 0.05 at x equal to 0 to almost 1 at x equal to 0.6. The steps for 1000 draws go from near 0 to near 1 within about 0.05 on each side of the line.](limit-theorems_files/figure-html/fig-in-probability-in-distribution-1.png)](limit-theorems_files/figure-html/fig-in-probability-in-distribution-1.png "Figure 8: CDFs of the share of eight-cylinder cars in n draws, with the share of all the cars dashed. At each jump, the closed dot is the value of the CDF; the dots are too close to draw for n = 1000")
> >
> > Figure 8: CDFs of the share of eight-cylinder cars in n draws, with the share of all the cars dashed. At each jump, the closed dot is the value of the CDF; the dots are too close to draw for n = 1000
>
> At $n = 1000$, the CDF in [Figure 8](#fig-in-probability-in-distribution) is already 0.0001 at $\pi- 0.05$ and 0.9998 at $\pi+ 0.05$. At $\pi$ itself it is 0.49, far from the value $1$ of the point mass there. [Definition 1](#def-convergence-in-distribution) does not use that number, because the CDF of the point mass jumps there.

> **NOTE:**
>
> **Exercise 7 (Deriving convergence in probability from convergence in distribution)**
>
> Let $X$ have the [point mass](point-masses.llms.md#def-point-mass) at a constant $c$ as its [distribution](random-variables.llms.md#def-distribution). Let $X_1, X_2, \ldots$ be [random variables](random-variables.llms.md#def-random-variable) that [converge in distribution](#def-convergence-in-distribution) to $X$.
>
> Show that $X_n$ [converges in probability](#def-convergence-in-probability) to $c$.

> **NOTE:**
>
> *Solution 7*.
>
> Let $\varepsilon> 0$. If $X_n$ is at least $\varepsilon$ away from $c$, then $X_n \le c- \varepsilon$ or $X_n > c+ \frac{\varepsilon}{2}$. Therefore:
>
> $$\begin{aligned}
> &{\Pr\mathopen{}\left(\mathopen{}\left|X_n - c\right|\mathclose{} \ge \varepsilon\right)\mathclose{}} \\
> &\;\le {\Pr\mathopen{}\left(X_n \le c- \varepsilon\right)\mathclose{}} + {\Pr\mathopen{}\left(X_n > c+ \tfrac{\varepsilon}{2}\right)\mathclose{}}
> && \text{(union bound)} \\
> &\;= {\Pr\mathopen{}\left(X_n \le c- \varepsilon\right)\mathclose{}} + 1 - {\Pr\mathopen{}\left(X_n \le c+ \tfrac{\varepsilon}{2}\right)\mathclose{}}
> && \text{(complement rule)}
> \end{aligned}
> \tag{30}$$
>
> The [CDF](cumulative-distributions.llms.md#def-cdf) of $X$ is $0$ at $c- \varepsilon$ and $1$ at $c+ \frac{\varepsilon}{2}$. It is [continuous at](https://morrison-lab.github.io/mds/calculus-integration.html#def-continuous) both numbers, because its only jump is at $c$. So [convergence in distribution](#def-convergence-in-distribution) gives the [limit](https://morrison-lab.github.io/mds/algebra-polynomials.html#def-sequence-limit) of each term:
>
> $$\begin{aligned}
> &{\Pr\mathopen{}\left(X_n \le c- \varepsilon\right)\mathclose{}} + 1 - {\Pr\mathopen{}\left(X_n \le c+ \tfrac{\varepsilon}{2}\right)\mathclose{}} \\
> &\;\to 0 + 1 - 1
> && \text{(limit of each term)} \\
> &\;= 0
> && \text{(subtract)}
> \end{aligned}
> \tag{31}$$
>
> The [probability](probability-basics.llms.md#def-probability) ${\Pr\mathopen{}\left(\mathopen{}\left|X_n - c\right|\mathclose{} \ge \varepsilon\right)\mathclose{}}$ is never negative, so it approaches $0$ too. The number $\varepsilon> 0$ was arbitrary, so $X_n \overset{\scriptstyle p}{\longrightarrow}c$.

> **NOTE:**
>
> **Theorem 9 (Convergence in distribution to a constant implies convergence in probability to that constant)**
>
> If the [random variables](random-variables.llms.md#def-random-variable) $X_1, X_2, \ldots$ [converge in distribution](#def-convergence-in-distribution) to a random variable $X$ whose [distribution](random-variables.llms.md#def-distribution) is the [point mass](point-masses.llms.md#def-point-mass) at a constant $c$, then they [converge in probability](#def-convergence-in-probability) to $c$ [\[1, Theorem 25.3\]](#ref-billingsley1995probability):
>
> $$\mathopen{}\left(X_n \overset{\scriptstyle d}{\longrightarrow}X\right)\mathclose{} \implies \mathopen{}\left(X_n \overset{\scriptstyle p}{\longrightarrow}c\right)\mathclose{}
> \quad \text{if } {\Pr\mathopen{}\left(X= c\right)\mathclose{}} = 1
> \tag{32}$$

> **NOTE:**
>
> *Proof*. Let $\varepsilon> 0$. The [interval](https://morrison-lab.github.io/mcs/chapters/subsets.html#def-interval) $(c- \varepsilon, c+ \varepsilon)$ holds the numbers that are less than $\varepsilon$ away from $c$. It contains the smaller interval $(c- \varepsilon, c+ \frac{\varepsilon}{2}]$. So [Theorem: An event has at least the probability of every event inside it](probability-basics.llms.md#thm-prob-monotone) gives:
>
> $$\begin{aligned}
> 1 &\ge {\Pr\mathopen{}\left(X_n \in (c- \varepsilon, c+ \varepsilon)\right)\mathclose{}}
> && \text{(a probability is at most 1)} \\
> &\ge {\Pr\mathopen{}\left(X_n \in \left(c- \varepsilon, c+ \tfrac{\varepsilon}{2}\right]\right)\mathclose{}}
> && \text{(a smaller interval)} \\
> &= {\Pr\mathopen{}\left(X_n \le c+ \tfrac{\varepsilon}{2}\right)\mathclose{}} - {\Pr\mathopen{}\left(X_n \le c- \varepsilon\right)\mathclose{}}
> && \text{(additivity)} \\
> &\to 1 - 0
> && \text{(convergence in distribution)}
> \end{aligned}
> \tag{33}$$
>
> The [CDF](cumulative-distributions.llms.md#def-cdf) of $X$ is $0$ below $c$ and $1$ from $c$ on, so its values at the two ends of the smaller interval are $0$ and $1$. It is [continuous at](https://morrison-lab.github.io/mds/calculus-integration.html#def-continuous) both ends, because its only jump is at $c$. So the [probability](probability-basics.llms.md#def-probability) that $X_n$ is less than $\varepsilon$ away from $c$ approaches $1$. The [complement rule](probability-basics.llms.md#cor-p-neg0) then says that ${\Pr\mathopen{}\left(\mathopen{}\left|X_n - c\right|\mathclose{} \ge \varepsilon\right)\mathclose{}}$ approaches $0$.

> **NOTE:**
>
> **Example 10 (The smallest of many uniform random numbers converges in probability to 0)**
>
> Let $U_1, U_2, \ldots$ be [IID](independence.llms.md#def-iid) [random variables](random-variables.llms.md#def-random-variable) with the [uniform distribution](random-variables.llms.md#def-uniform) $\text{Uniform}(0, 1)$. Let $X_n$ be the [smallest](https://morrison-lab.github.io/mds/algebra-basics.html#def-minimum) of $U_1, \ldots, U_n$. For $x\in \mathopen{}\left[0, 1\right]\mathclose{}$, [Theorem: The survival function of the smallest of independent variables is the product of their survival functions](largest-smallest.llms.md#thm-survival-smallest) gives the second equality:
>
> $$\begin{aligned}
> {\Pr\mathopen{}\left(X_n \le x\right)\mathclose{}}
> &= 1 - {\Pr\mathopen{}\left(X_n > x\right)\mathclose{}}
> && \text{(complement rule)} \\
> &= 1 - \prod_{i=1}^n{{\Pr\mathopen{}\left(U_i > x\right)\mathclose{}}}
> && \text{(independence)} \\
> &= 1 - (1 - x)^n
> && \text{(uniform distribution)}
> \end{aligned}
> \tag{34}$$
>
> If $x\in (0, 1]$, then $(1 - x)^n$ approaches $0$, so ${\Pr\mathopen{}\left(X_n \le x\right)\mathclose{}}$ approaches $1$. If $x> 1$, then ${\Pr\mathopen{}\left(X_n \le x\right)\mathclose{}} = 1$, and if $x< 0$, then ${\Pr\mathopen{}\left(X_n \le x\right)\mathclose{}} = 0$. So at every number except $0$, the [CDF](cumulative-distributions.llms.md#def-cdf) of $X_n$ approaches the CDF of the [point mass](point-masses.llms.md#def-point-mass) at $0$ ([Figure 9](#fig-in-distribution-in-probability)). Therefore $X_n$ [converges in distribution](#def-convergence-in-distribution) to that point mass, and [Theorem 9](#thm-in-distribution-in-probability) gives $X_n \overset{\scriptstyle p}{\longrightarrow}0$.
>
> Show code
>
> ``` downlit
> sizes <- c(1, 5, 50)
> minimum_cdfs <-
>   tidyr::expand_grid(
>     n = sizes,
>     step = 0:500
>   ) |>
>   dplyr::mutate(
>     x = step / 500,
>     cdf = 1 - (1 - x)^n,
>     n = factor(n, levels = sizes)
>   )
> jump_cdf <- tibble::tribble(
>   ~from, ~to, ~cdf,
>   -0.2, 0, 0,
>   0, 1, 1
> )
> jump_ends <- tibble::tribble(
>   ~x, ~cdf, ~included,
>   0, 0, "no",
>   0, 1, "yes"
> )
> dot_shapes <- c(
>   no = 21,
>   yes = 16
> )
> x_label <- "Value (x)"
> cdf_label <- "Cumulative probability"
>
> minimum_plot <-
>   minimum_cdfs |>
>   ggplot2::ggplot() +
>   ggplot2::geom_line(
>     ggplot2::aes(
>       x = x,
>       y = cdf,
>       colour = n
>     )
>   ) +
>   ggplot2::geom_segment(
>     data = jump_cdf,
>     ggplot2::aes(
>       x = from,
>       xend = to,
>       y = cdf,
>       yend = cdf
>     ),
>     linetype = "dashed"
>   ) +
>   ggplot2::geom_point(
>     data = jump_ends,
>     ggplot2::aes(
>       x = x,
>       y = cdf,
>       shape = included
>     ),
>     size = 3,
>     fill = "white",
>     show.legend = FALSE
>   ) +
>   ggplot2::scale_shape_manual(values = dot_shapes) +
>   ggplot2::scale_colour_viridis_d(end = 0.85) +
>   ggplot2::labs(
>     x = x_label,
>     y = cdf_label
>   ) +
>   ggplot2::theme(legend.position = "bottom")
>
> print(minimum_plot)
> ```
>
> > **NOTE:**
> >
> > [![Three curves rise from 0 at x equal to 0 to 1 at x equal to 1. The curve for n equal to 1 is a straight line. The curves for 5 and 50 bend toward the top left corner, and the one for 50 is almost at 1 by x equal to 0.1. The dashed CDF of the point mass jumps at 0, from an open dot at 0 to a closed dot at 1.](limit-theorems_files/figure-html/fig-in-distribution-in-probability-1.png)](limit-theorems_files/figure-html/fig-in-distribution-in-probability-1.png "Figure 9: CDFs of the smallest of n uniform random numbers, with the CDF of the point mass at 0 dashed. The closed dot is the value of the dashed CDF at 0")
> >
> > Figure 9: CDFs of the smallest of n uniform random numbers, with the CDF of the point mass at 0 dashed. The closed dot is the value of the dashed CDF at 0

> **NOTE:**
>
> **Example 11 (Coin flips converge in distribution but not in probability)**
>
> [Theorem 9](#thm-in-distribution-in-probability) applies only when $X$ has a [point mass](point-masses.llms.md#def-point-mass) as its [distribution](random-variables.llms.md#def-distribution). Let $X_1, X_2, \ldots$ be [independent](independence.llms.md#def-indpt) flips of a fair coin, with $1$ for heads and $0$ for tails. This example is adapted from Billingsley [\[1, p. 331\]](#ref-billingsley1995probability). Every flip has the same [CDF](cumulative-distributions.llms.md#def-cdf), so ${\Pr\mathopen{}\left(X_n \le x\right)\mathclose{}} = {\Pr\mathopen{}\left(X_1 \le x\right)\mathclose{}}$ for every $n$ and every $x$. Therefore $X_n \overset{\scriptstyle d}{\longrightarrow}X_1$.
>
> But the flips do not [converge in probability](#def-convergence-in-probability) to any constant $c$. The numbers $0$ and $1$ differ by $1$, so at least one of them is at least $\frac{1}{2}$ away from $c$. Each flip lands on that number with [probability](probability-basics.llms.md#def-probability) $\frac{1}{2}$, so for every $n$:
>
> $${\Pr\mathopen{}\left(\mathopen{}\left|X_n - c\right|\mathclose{} \ge \tfrac{1}{2}\right)\mathclose{}} \ge \tfrac{1}{2}
> \tag{35}$$
>
> This probability does not approach $0$.

# 6 Further reading

> **TIP:**
>
> Evans and Rosenthal’s free textbook [\[15\]](#ref-evans2010probability) covers sampling, the [law of large numbers](#thm-wlln) and the [central limit theorem](#thm-clt) in Chapter 4.

> **TIP:**
>
> - [EECE 502, Random Processes](https://catalog.wwu.edu/preview_course_nopop.php?catoid=23&coid=167016) covers [convergence](#def-convergence-in-probability) of [sequences](https://morrison-lab.github.io/mcs/chapters/functions.html#def-sequence) of [random variables](random-variables.llms.md#def-random-variable), [minimum](https://morrison-lab.github.io/mds/algebra-basics.html#def-minimum) [mean squared error](loss-risk.llms.md#def-squared-error-risk) estimation, and Markov processes.

# Definitions on this page

- [Definition 1 (Convergence in distribution, convergence in law)](#def-convergence-in-distribution)
- [Definition 2 (Convergence in probability)](#def-convergence-in-probability)

# References

\[1\]

P. Billingsley, *Probability and measure*, 3rd ed. in Wiley series in probability and mathematical statistics. New York: Wiley, 1995.

\[2\]

Wikipedia contributors, “Central limit theorem — Wikipedia, the free encyclopedia.” 2026. Available: <https://en.wikipedia.org/wiki/Central_limit_theorem>

\[3\]

5MinuteAI, “Probability & statistics.” Video playlist on YouTube. Accessed: Oct. 12, 2026. \[Online\]. Available: <https://www.youtube.com/playlist?list=PLeB45KifGiuHesi4PALNZSYZFhViVGQJK>

\[4\]

Wikipedia contributors, “Markov’s inequality — Wikipedia, the free encyclopedia.” 2026. Available: <https://en.wikipedia.org/wiki/Markov%27s_inequality>

\[5\]

I.-J. Bienaymé, “Considérations à l’appui de la découverte de Laplace sur la loi de probabilité dans la méthode des moindres carrés,” *Comptes Rendus de l’Académie des Sciences*, vol. 37, pp. 309–324, 1853, Available: <https://www.numdam.org/item/JMPA_1867_2_12__158_0/>

\[6\]

P. L. Tchébychef, “Des valeurs moyennes,” *Journal de mathématiques pures et appliquées*, vol. 12, pp. 177–184, 1867, Available: <https://www.numdam.org/item/JMPA_1867_2_12__177_0/>

\[7\]

E. Seneta, “A tricentenary history of the law of large numbers,” *Bernoulli*, vol. 19, no. 4, pp. 1088–1121, 2013, doi: [10.3150/12-BEJSP12](https://doi.org/10.3150/12-BEJSP12).

\[8\]

J. K. Blitzstein and J. Hwang, *Introduction to probability*, 2nd ed. Chapman and Hall/CRC, 2019. doi: [10.1201/9780429428357](https://doi.org/10.1201/9780429428357).

\[9\]

Wikipedia contributors, “Chebyshev’s inequality — Wikipedia, the free encyclopedia.” 2026. Available: <https://en.wikipedia.org/wiki/Chebyshev%27s_inequality>

\[10\]

W. Hoeffding, “Probability inequalities for sums of bounded random variables,” *Journal of the American Statistical Association*, vol. 58, no. 301, pp. 13–30, 1963, doi: [10.1080/01621459.1963.10500830](https://doi.org/10.1080/01621459.1963.10500830).

\[11\]

Wikipedia contributors, “Hoeffding’s inequality — Wikipedia, the free encyclopedia.” 2026. Available: <https://en.wikipedia.org/wiki/Hoeffding%27s_inequality>

\[12\]

Wikipedia contributors, “Convergence of random variables — Wikipedia, the free encyclopedia.” 2026. Available: <https://en.wikipedia.org/wiki/Convergence_of_random_variables>

\[13\]

G. Casella and R. Berger, *Statistical inference*, 2nd ed. Cengage Learning, 2002. Available: <https://www.cengage.com/c/statistical-inference-2e-casella-berger/9780534243128/>

\[14\]

Wikipedia contributors, “Law of large numbers — Wikipedia, the free encyclopedia.” 2026. Available: <https://en.wikipedia.org/wiki/Law_of_large_numbers>

\[15\]

M. J. Evans and J. S. Rosenthal, *Probability and statistics: The science of uncertainty*, 2nd ed. Freeman, 2010. Available: <https://utstat.utoronto.ca/mikevans/jeffrosenthal/>

Back to top
