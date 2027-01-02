# Key distributions

Code

- [Show All Code](javascript:void(0))

- [Hide All Code](javascript:void(0))

- 

  ------------------------------------------------------------------------

- [View Source](javascript:void(0))

Published

Last modified: 2027-01-01 22:29:00 (PST)

> **NOTE:**
>
> *Remark*. Some [distributions](random-variables.llms.md#def-distribution) are typically used for [outcome](loss-risk.llms.md#def-outcome) models ([Table 1](#tbl-outcome-distns)); other distributions are typically used for test statistics ([Table 2](#tbl-test-stat-distns)).

> **NOTE:**
>
> | [Distribution](random-variables.llms.md#def-distribution) | Uses |
> |----|----|
> | [Bernoulli](random-variables.llms.md#def-bernoulli) | Binary [outcomes](loss-risk.llms.md#def-outcome) |
> | [Binomial](#def-binomial) | [Sums](https://morrison-lab.github.io/mds/algebra-sums.html#def-summation) of Bernoulli outcomes |
> | [Poisson](#def-poisson) | Unbounded count outcomes |
> | [Geometric](geometric-distribution.llms.md#def-geometric-dist) | Numbers of trials until an [event](probability-basics.llms.md#def-event) [occurs](probability-basics.llms.md#def-occurs) |
> | [Negative binomial](mixture-distributions.llms.md) | Count outcomes with a [variance](variance-covariance.llms.md#def-variance) greater than their mean, counts of non-events until a given number of events occurs |
> | [Normal (Gaussian)](random-variables.llms.md#def-normal) | [Continuous](random-variables.llms.md#def-continuous-rv) outcomes without a more specific distribution |
> | [Multivariate normal](multivariate-gaussian.llms.md) | Vectors of continuous outcomes |
> | [Mixtures](mixture-distributions.llms.md) | Outcomes from several groups, when the group of each outcome is not observed |
> | [Exponential](random-variables.llms.md#def-exponential) | Time to event outcomes |
> | [Gamma](#def-gamma) | Time to event outcomes |
> | Weibull | Time to event outcomes |
> | Log-normal | Time to event outcomes |
>
> Table 1: Distributions typically used for outcome models

> **NOTE:**
>
> | [Distribution](random-variables.llms.md#def-distribution) | Uses |
> |----|----|
> | $\chi^2$ | Regression comparisons (asymptotic), contingency table [independence](independence.llms.md#def-indpt) tests, goodness-of-fit tests |
> | $F$ | [Gaussian](random-variables.llms.md#def-normal) model comparisons (exact) |
> | $Z$ (standard [normal](random-variables.llms.md#def-normal)) | [Proportions](https://morrison-lab.github.io/mds/algebra-sums.html#def-proportion), [means](expectation.llms.md#def-expectation), regression [coefficients](https://morrison-lab.github.io/mds/algebra-polynomials.html#def-polynomial-coefficient) (asymptotic) |
> | $t$ (Student’s) | Means, regression coefficients in Gaussian [outcome](loss-risk.llms.md#def-outcome) models (exact) |
>
> Table 2: Distributions typically used for test statistics

# 1 The Bernoulli distribution

> **NOTE:**
>
> **Example 1 (A coin flip)** The [Bernoulli distribution](random-variables.llms.md#def-bernoulli) describes a binary [outcome](loss-risk.llms.md#def-outcome). The [indicator](https://morrison-lab.github.io/mds/indicator-functions.html#def-indicator-function) of heads on one flip of a fair coin is $\operatorname{Ber}(1/2)$. By the [expectation of the Bernoulli distribution](expectation.llms.md#thm-bernoulli-mean), $X \sim \operatorname{Ber}(\pi)$ has mean $\pi$, and by the [variance of a Bernoulli random variable](variance-covariance.llms.md#exm-variance-bernoulli), it has variance $\pi(1 - \pi)$.

# 2 The binomial distribution

> **NOTE:**
>
> **Definition 1 (Binomial distribution)** A [discrete](random-variables.llms.md#def-discrete-rv) random variable $X$ has the **binomial [distribution](random-variables.llms.md#def-distribution)** with number of trials $n \in {\mathopen{}\left\{1, 2, \dots\right\}\mathclose{}}$ and [event](probability-basics.llms.md#def-event) [probability](probability-basics.llms.md#def-probability) $\pi\in [0, 1]$, written $X \sim {\operatorname{Bin}\mathopen{}\left(n, \pi\right)\mathclose{}}$ [\[1\]](#ref-wikipedia_binomial_distribution), if:
>
> $$\mathbb{P}(X = x) \stackrel{\text{def}}{=}\binom{n}{x} \pi^x (1 - \pi)^{n - x},
> \quad x \in {\mathopen{}\left\{0, 1, \dots, n\right\}\mathclose{}}
> \tag{1}$$
>
> where $\binom{n}{x} = \frac{n!}{x!\,(n - x)!}$ is the number of ways to choose $x$ of the $n$ trials.

> **NOTE:**
>
> *Remark*. Casella and Berger [\[2, Sec. 3.2\]](#ref-CaseBerg01) defines the [binomial distribution](#def-binomial) the same way. With $n = 1$, [Equation 1](#eq-binom-pmf) is the [Bernoulli PMF](random-variables.llms.md#def-bernoulli): ${\operatorname{Bin}\mathopen{}\left(1, \pi\right)\mathclose{}}$ and $\operatorname{Ber}(\pi)$ are the same [distribution](random-variables.llms.md#def-distribution).

> **NOTE:**
>
> **Example 2 (Two heads in three flips)**
>
> Let $X \sim {\operatorname{Bin}\mathopen{}\left(3, 1/2\right)\mathclose{}}$ be the number of heads in three flips of a fair coin. The value $x = 2$ in [Equation 1](#eq-binom-pmf) gives:
>
> $$\begin{aligned}
> \mathbb{P}(X = 2)
> &= \binom{3}{2} \mathopen{}\left(\frac{1}{2}\right)\mathclose{}^2 \mathopen{}\left(1 - \frac{1}{2}\right)\mathclose{}^{3 - 2}
> && \text{(binomial PMF)} \\
> &= \frac{3!}{2!\,1!} \mathopen{}\left(\frac{1}{2}\right)\mathclose{}^2 \mathopen{}\left(\frac{1}{2}\right)\mathclose{}^1
> && \text{(factorials; } 1 - 1/2 = 1/2 \text{)} \\
> &= 3 \cdot\frac{1}{4} \cdot\frac{1}{2}
> && \text{(evaluate each factor)} \\
> &= \frac{3}{8}
> && \text{(multiply)}
> \end{aligned}
> \tag{2}$$
>
> The three [outcomes](probability-basics.llms.md#def-experiment-outcome) with two heads are $HHT$, $HTH$, and $THH$, each with [probability](probability-basics.llms.md#def-probability) $1/8$.

> **NOTE:**
>
> **Example 3 (Draws without replacement are not binomial)**
>
> An urn holds two red balls and two blue balls. Draw two balls without replacement. Let $R_1$ be the [event](probability-basics.llms.md#def-event) that the first ball is red, let $R_2$ be the event that the second ball is red, and let $X$ be the number of red balls drawn. Both events have [probability](probability-basics.llms.md#def-probability) $1/2$. But $X$ is not ${\operatorname{Bin}\mathopen{}\left(2, 1/2\right)\mathclose{}}$, because the two draws are not [independent](independence.llms.md#def-indpt):
>
> $$\begin{aligned}
> {\mathbb{P}\mathopen{}\left(X = 2\right)\mathclose{}}
> &= {\Pr\mathopen{}\left(R_1 \cap R_2\right)\mathclose{}}
> && \text{(both balls are red)}
> \\&= {\Pr\mathopen{}\left(R_1\right)\mathclose{}} \cdot{{\Pr\mathopen{}\left(R_2 \mid R_1\right)\mathclose{}}}
> && \text{(multiplication rule)}
> \\&= \frac{2}{4} \cdot\frac{1}{3}
> && \text{(one red ball is left among three)}
> \\&= \frac{1}{6}
> && \text{(multiply)}
> \end{aligned}
> \tag{3}$$
>
> If $X$ were ${\operatorname{Bin}\mathopen{}\left(2, 1/2\right)\mathclose{}}$, [Equation 1](#eq-binom-pmf) would give a different probability:
>
> $$\begin{aligned}
> {\mathbb{P}\mathopen{}\left(X = 2\right)\mathclose{}}
> &= \binom{2}{2} \mathopen{}\left(\frac{1}{2}\right)\mathclose{}^2 \mathopen{}\left(\frac{1}{2}\right)\mathclose{}^0
> && \text{(binomial PMF)}
> \\&= \frac{1}{4}
> && \text{(multiply)}
> \end{aligned}
> \tag{4}$$

> **NOTE:**
>
> **Theorem 1 (A sum of IID Bernoulli variables is binomial)**
>
> If $X_1, \ldots, X_n$ are [IID](independence.llms.md#def-iid) $\operatorname{Ber}(\pi)$ [random variables](random-variables.llms.md#def-random-variable), then their [sum](https://morrison-lab.github.io/mds/algebra-sums.html#def-summation) $S = \sum_{i=1}^nX_i$ has the ${\operatorname{Bin}\mathopen{}\left(n, \pi\right)\mathclose{}}$ [distribution](random-variables.llms.md#def-distribution):
>
> $$S \sim {\operatorname{Bin}\mathopen{}\left(n, \pi\right)\mathclose{}}
> \tag{5}$$

> **NOTE:**
>
> *Proof*. Each $X_i$ is $0$ or $1$, so $S$ takes values in ${\mathopen{}\left\{0, 1, \dots, n\right\}\mathclose{}}$. Let $x \in {\mathopen{}\left\{0, 1, \dots, n\right\}\mathclose{}}$ be a value of $S$, and let $A_x$ be the [set](https://morrison-lab.github.io/mcs/chapters/sets.html#def-set) of [sequences](https://morrison-lab.github.io/mcs/chapters/functions.html#def-finite-sequence) $(s_1, \ldots, s_n) \in {\mathopen{}\left\{0, 1\right\}\mathclose{}}^n$ with exactly $x$ ones. The [event](probability-basics.llms.md#def-event) ${\mathopen{}\left\{S = x\right\}\mathclose{}}$ is the [disjoint](https://morrison-lab.github.io/mcs/chapters/set-operations.html#def-disjoint-sets) [union](https://morrison-lab.github.io/mcs/chapters/set-operations.html#def-union) of the events ${\mathopen{}\left\{X_1 = s_1, \ldots, X_n = s_n\right\}\mathclose{}}$ over $(s_1, \ldots, s_n) \in A_x$. For one such sequence, whose [sum](https://morrison-lab.github.io/mds/algebra-sums.html#def-summation) is $x$:
>
> $$\begin{aligned}
> \mathbb{P}(X_1 = s_1, \ldots, X_n = s_n)
> &= \prod_{i=1}^n \mathbb{P}(X_i = s_i)
> && \text{(independence)} \\
> &= \prod_{i=1}^n \pi^{s_i} (1 - \pi)^{1 - s_i}
> && \text{(Bernoulli PMF)} \\
> &= \pi^{\sum_{i=1}^ns_i} (1 - \pi)^{\sum_{i=1}^n(1 - s_i)}
> && \text{(collect exponents)} \\
> &= \pi^x (1 - \pi)^{n - x}
> && \text{(} \textstyle\sum_{i=1}^ns_i = x \text{)}
> \end{aligned}
> \tag{6}$$
>
> Choosing which $x$ of the $n$ positions hold the ones determines the sequence, so $A_x$ has $\binom{n}{x}$ [elements](https://morrison-lab.github.io/mcs/chapters/sets.html#def-element). Therefore:
>
> $$\begin{aligned}
> \mathbb{P}(S = x)
> &= \sum_{(s_1, \ldots, s_n) \in A_x} \mathbb{P}(X_1 = s_1, \ldots, X_n = s_n)
> && \text{(additivity over disjoint events)} \\
> &= \sum_{(s_1, \ldots, s_n) \in A_x} \pi^x (1 - \pi)^{n - x}
> && \text{(probability of one sequence)} \\
> &= \binom{n}{x} \pi^x (1 - \pi)^{n - x}
> && \text{(} A_x \text{ has } \tbinom{n}{x} \text{ elements)}
> \end{aligned}$$
>
> which is [Equation 1](#eq-binom-pmf).

> **NOTE:**
>
> **Example 4 (Counting treatment responders)**
>
> Suppose five patients each respond to a treatment with [probability](probability-basics.llms.md#def-probability) $0.2$, [independently](independence.llms.md#def-indpt) of one another, and let $X_i = 1$ if patient $i$ responds and $X_i = 0$ otherwise. By [Theorem 1](#thm-binomial-sum-bernoulli), the number of responders $S = \sum_{i=1}^5 X_i$ is ${\operatorname{Bin}\mathopen{}\left(5, 0.2\right)\mathclose{}}$, so the value $x = 0$ in [Equation 1](#eq-binom-pmf) gives the probability that nobody responds:
>
> $$\begin{aligned}
> \mathbb{P}(S = 0)
> &= \binom{5}{0} (0.2)^0 (1 - 0.2)^{5 - 0}
> && \text{(binomial PMF)} \\
> &= 1 \cdot 1 \cdot(0.8)^5
> && \text{(} \tbinom{5}{0} = 1 \text{ and } (0.2)^0 = 1 \text{)} \\
> &= 0.32768
> && \text{(evaluate the power)}
> \end{aligned}
> \tag{7}$$

> **NOTE:**
>
> **Theorem 2 (Mean and variance of the binomial distribution)**
>
> If $X \sim {\operatorname{Bin}\mathopen{}\left(n, \pi\right)\mathclose{}}$, then the [mean](expectation.llms.md#def-expectation) of $X$ is $n$ times $\pi$, and its [variance](variance-covariance.llms.md#def-variance) is $n$ times $\pi$ times $1 - \pi$:
>
> $$\begin{aligned}
> {\mathbb{E}\mathopen{}\left[X\right]\mathclose{}} &= n\pi\\
> {\operatorname{Var}\mathopen{}\left(X\right)\mathclose{}} &= n\pi(1 - \pi)
> \end{aligned}
> \tag{8}$$

> **NOTE:**
>
> *Proof*. The mean and [variance](variance-covariance.llms.md#def-variance) of $X$ depend only on its [distribution](random-variables.llms.md#def-distribution), so by [Theorem 1](#thm-binomial-sum-bernoulli) we can compute them for $S = \sum_{i=1}^nX_i$, where $X_1, \ldots, X_n$ are [IID](independence.llms.md#def-iid) $\operatorname{Ber}(\pi)$. For the mean, apply [linearity of expectation](expectation.llms.md#thm-linearity-expectation) $n - 1$ times, then the [Bernoulli mean](expectation.llms.md#thm-bernoulli-mean):
>
> $$\begin{aligned}
> {\mathbb{E}\mathopen{}\left[S\right]\mathclose{}}
> &= {\mathbb{E}\mathopen{}\left[\sum_{i=1}^nX_i\right]\mathclose{}}
> && \text{(definition of } S \text{)} \\
> &= \sum_{i=1}^n{\mathbb{E}\mathopen{}\left[X_i\right]\mathclose{}}
> && \text{(linearity of expectation)} \\
> &= \sum_{i=1}^n\pi
> && \text{(Bernoulli mean)} \\
> &= n\pi
> && \text{(sum of } n \text{ copies of } \pi\text{)}
> \end{aligned}$$
>
> For the variance, apply the [variance of a linear combination](covariance-matrix.llms.md#thm-var-lincom) with $a_1 = \cdots = a_n = 1$, then [independent components give a diagonal variance matrix](covariance-matrix.llms.md#cor-vcov-indpt-diagonal), then the [Bernoulli variance](variance-covariance.llms.md#exm-variance-bernoulli):
>
> $$\begin{aligned}
> {\operatorname{Var}\mathopen{}\left(S\right)\mathclose{}}
> &= \sum_{i=1}^n\sum_{j=1}^n {\operatorname{Cov}\mathopen{}\left(X_i, X_j\right)\mathclose{}}
> && \text{(variance of a linear combination with } a_i = 1 \text{)} \\
> &= \sum_{i=1}^n{\operatorname{Cov}\mathopen{}\left(X_i, X_i\right)\mathclose{}}
> && \text{(} {\operatorname{Cov}\mathopen{}\left(X_i, X_j\right)\mathclose{}} = 0 \text{ for } i \neq j \text{, by independence)} \\
> &= \sum_{i=1}^n{\operatorname{Var}\mathopen{}\left(X_i\right)\mathclose{}}
> && \text{(} {\operatorname{Cov}\mathopen{}\left(X_i, X_i\right)\mathclose{}} = {\operatorname{Var}\mathopen{}\left(X_i\right)\mathclose{}} \text{)} \\
> &= \sum_{i=1}^n\pi(1 - \pi)
> && \text{(Bernoulli variance)} \\
> &= n\pi(1 - \pi)
> && \text{(sum of } n \text{ copies of } \pi(1 - \pi) \text{)}
> \end{aligned}$$

> **NOTE:**
>
> **Example 5 (Expected number of responders)** In [Example 4](#exm-binomial-sum-bernoulli), $S \sim {\operatorname{Bin}\mathopen{}\left(5, 0.2\right)\mathclose{}}$. By [Theorem 2](#thm-binomial-moments):
>
> $$\begin{aligned}
> {\mathbb{E}\mathopen{}\left[S\right]\mathclose{}} &= 5 \cdot 0.2 && \text{(} n\pi\text{)} \\
> &= 1 && \text{(multiply)} \\
> {\operatorname{Var}\mathopen{}\left(S\right)\mathclose{}} &= 5 \cdot 0.2 \cdot(1 - 0.2) && \text{(} n\pi(1 - \pi) \text{)} \\
> &= 0.8 && \text{(multiply)}
> \end{aligned}$$
>
> On average, one of the five patients responds.

# 3 The Poisson distribution

> **NOTE:**
>
> **Definition 2 (Poisson distribution)** A [random variable](random-variables.llms.md#def-random-variable) $Y$ has the **Poisson [distribution](random-variables.llms.md#def-distribution)** with [mean](expectation.llms.md#def-expectation) parameter $\mu> 0$, written $Y \sim \operatorname{Pois}(\mu)$ [\[3\]](#ref-wikipedia_poisson_distribution), [\[4\]](#ref-wiktionary_poisson_distribution), if:
>
> $$\mathbb{P}(Y = y) \stackrel{\text{def}}{=}\frac{\mu^{y} \text{e}^{-\mu}}{y!} \, \text{1}_{y \in {\mathbb{Z}_{\geq 0}}}, \quad y \in \mathbb{R} \tag{9}$$
>
> where ${\mathbb{Z}_{\geq 0}}= {\mathopen{}\left\{0, 1, 2, \dots\right\}\mathclose{}}$ is the [set](https://morrison-lab.github.io/mcs/chapters/sets.html#def-set) of [non-negative integers](https://morrison-lab.github.io/mcs/chapters/sets.html#def-nonnegative-integers). The [indicator](https://morrison-lab.github.io/mds/indicator-functions.html#def-indicator-function) makes the [mass](random-variables.llms.md#def-pmf) $0$ outside ${\mathbb{Z}_{\geq 0}}$, where $y!$ is undefined.

> **NOTE:**
>
> **Example 6 (A larger mean moves a Poisson distribution to larger counts and spreads it out)** [Figure 1](#fig-pois-pmf) draws the [mass function](random-variables.llms.md#def-pmf) of the [Poisson distribution](#def-poisson) for six [means](expectation.llms.md#def-expectation).
>
> - **Mean** $0.5$: the most likely count is 0, with [probability](probability-basics.llms.md#def-probability) about 0.61. The counts 0 and 1 together have probability about 0.91.
> - **Mean** $20$: the most likely counts are 19 and 20, each with probability about 0.09. Those two counts together have probability only about 0.18, and many other counts share the rest.
>
> > **NOTE:**
> >
> > Show code
> >
> > ``` python
> > import matplotlib.pyplot as plt
> > import numpy as np
> > import scipy.stats
> >
> > poisson_means = [0.5, 1, 2, 5, 10, 20]
> > counts = np.arange(31)
> >
> > fig, axes = plt.subplots(
> >     2, 3, figsize=(6.5, 4.2),
> >     sharex=True, sharey=True, layout="constrained",
> > )
> > for panel, poisson_mean in enumerate(poisson_means):
> >     ax = axes.flat[panel]
> >     masses = scipy.stats.poisson.pmf(counts, poisson_mean)
> >     mass_lines = ax.vlines(counts, 0, masses, color="#0072B2")
> >     panel_title = ax.set_title(f"mean {poisson_mean}")
> > count_label = fig.supxlabel("count")
> > mass_label = fig.supylabel("probability of the count")
> > plt.show()
> > ```
> >
> > Show code
> >
> > ``` downlit
> > poisson_means <- c(0.5, 1, 2, 5, 10, 20)
> > panel_names <- paste("mean", poisson_means)
> > poisson_masses <- tibble::tibble(poisson_mean = poisson_means) |>
> >   dplyr::reframe(
> >     .by = poisson_mean,
> >     count = 0:30
> >   ) |>
> >   dplyr::mutate(
> >     mass = dpois(count, lambda = poisson_mean),
> >     panel = paste("mean", poisson_mean),
> >     panel = factor(panel, levels = panel_names)
> >   )
> > count_label <- "count"
> > mass_label <- "probability of the count"
> >
> > poisson_masses |>
> >   ggplot2::ggplot() +
> >   ggplot2::aes(
> >     x = count,
> >     y = mass
> >   ) +
> >   ggplot2::geom_segment(
> >     yend = 0,
> >     colour = "#0072B2"
> >   ) +
> >   ggplot2::facet_wrap("panel") +
> >   ggplot2::labs(
> >     x = count_label,
> >     y = mass_label
> >   ) +
> >   ggplot2::theme_minimal()
> > ```
> >
> > ## Python
> >
> > [![Six panels, one for each mean 0.5, 1, 2, 5, 10 and 20. Each has one vertical line per count from 0 to 30, as tall as the probability of that count. For the mean 0.5 the tallest line is at 0 and reaches about 0.6. As the mean grows, the tallest lines move right and get shorter, and more counts have visible lines. For the mean 20 the tallest lines are at 19 and 20, and they reach about 0.09.](distributions_files/figure-html/pois-pmf-py-1.png)](distributions_files/figure-html/pois-pmf-py-1.png "Figure 1: The mass functions of six Poisson distributions, for the counts from 0 to 30.")
> >
> > ## R
> >
> > [![Six panels, one for each mean 0.5, 1, 2, 5, 10 and 20. Each has one vertical line per count from 0 to 30, as tall as the probability of that count. For the mean 0.5 the tallest line is at 0 and reaches about 0.6. As the mean grows, the tallest lines move right and get shorter, and more counts have visible lines. For the mean 20 the tallest lines are at 19 and 20, and they reach about 0.09.](distributions_files/figure-html/pois-pmf-r-3.png)](distributions_files/figure-html/pois-pmf-r-3.png "Figure 1: The mass functions of six Poisson distributions, for the counts from 0 to 30.")
> >
> > Figure 1: The [mass functions](random-variables.llms.md#def-pmf) of six [Poisson distributions](#def-poisson), for the counts from 0 to 30.

> **NOTE:**
>
> **Exercise 1** What is the [range](random-variables.llms.md#def-range) of possible values for a [Poisson distribution](#def-poisson)?

> **NOTE:**
>
> *Solution 1*. $$\begin{aligned}
> \mathcal{R}(Y)
> &= {\mathopen{}\left\{0, 1, 2, \dots\right\}\mathclose{}} \\
> &= {\mathbb{Z}_{\geq 0}}
> \end{aligned}
> \tag{10}$$

> **NOTE:**
>
> **Theorem 3 (CDF of Poisson distribution)**
>
> Let $Y \sim \operatorname{Pois}(\mu)$. The [CDF](cumulative-distributions.llms.md#def-cdf) of $Y$ at a [real number](https://morrison-lab.github.io/mcs/chapters/sets.html#def-real-numbers) $y$ adds the [Poisson](#def-poisson) [probabilities](probability-basics.llms.md#def-probability) of the whole numbers from $0$ up to $y$:
>
> $$\mathbb{P}(Y \le y) = e^{-\mu} \sum_{j=0}^{\mathopen{}\left\lfloor y\right\rfloor\mathclose{}}\frac{\mu^j}{j!}
> \tag{11}$$

> **NOTE:**
>
> *Proof*. For $y < 0$, both sides are $0$ (the [sum](https://morrison-lab.github.io/mds/algebra-sums.html#def-summation) is empty). For any $y \ge 0$, the [event](probability-basics.llms.md#def-event) $\{Y \le y\}$ is the [disjoint](https://morrison-lab.github.io/mcs/chapters/set-operations.html#def-disjoint-sets) [union](https://morrison-lab.github.io/mcs/chapters/set-operations.html#def-union) of events $\{Y = j\}$ [for all](https://morrison-lab.github.io/mcs/chapters/predicates-quantifiers.html#def-universal-quantifier) [non-negative integers](https://morrison-lab.github.io/mcs/chapters/sets.html#def-nonnegative-integers) $j \le \mathopen{}\left\lfloor y\right\rfloor\mathclose{}$. Applying the [Poisson](#def-poisson) [PMF](random-variables.llms.md#def-pmf) ([Equation 9](#eq-pois-pmf)) and factoring out the common term $e^{-\mu}$:
>
> $$\begin{aligned}
> \mathbb{P}(Y \le y)
> &= \sum_{j=0}^{\mathopen{}\left\lfloor y\right\rfloor\mathclose{}} \mathbb{P}(Y = j) && (\text{disjoint union of events } Y = j) \\
> &= \sum_{j=0}^{\mathopen{}\left\lfloor y\right\rfloor\mathclose{}} \frac{\mu^j e^{-\mu}}{j!} && (\text{definition of Poisson PMF}) \\
> &= e^{-\mu} \sum_{j=0}^{\mathopen{}\left\lfloor y\right\rfloor\mathclose{}} \frac{\mu^j}{j!} && (\text{factoring out } e^{-\mu} \text{ constant wrt } j)
> \end{aligned}$$

> **NOTE:**
>
> **Example 7 (Computing Poisson cumulative probabilities)**
>
> For a [Poisson](#def-poisson) [random variable](random-variables.llms.md#def-random-variable) $X \sim \operatorname{Pois}(\mu= 2)$, the [probability](probability-basics.llms.md#def-probability) of observing at most 2 events is computed as:
>
> $$\begin{aligned}
> \mathbb{P}(X \le 2)
> &= e^{-2} \sum_{j=0}^{2} \frac{2^j}{j!} && (\text{apply CDF formula with } \mu= 2, y = 2) \\
> &= e^{-2} \mathopen{}\left(\frac{2^0}{0!} + \frac{2^1}{1!} + \frac{2^2}{2!}\right)\mathclose{} && (\text{expand terms for } j = 0, 1, 2) \\
> &= e^{-2} \mathopen{}\left(1 + 2 + 2\right)\mathclose{} && (\text{simplify factorials and powers}) \\
> &= 5 e^{-2} \approx 0.677 && (\text{evaluate numerical value})
> \end{aligned}$$

> **NOTE:**
>
> **Example 8 (A larger mean lowers every cumulative probability of a Poisson count)** [Figure 2](#fig-pois-cdfs) draws the [CDF](cumulative-distributions.llms.md#def-cdf) of the [Poisson distribution](#def-poisson) for the six [means](expectation.llms.md#def-expectation) in [Example 6](#exm-poisson-shapes). The dashed line in each panel marks the count 5. The [probability](probability-basics.llms.md#def-probability) of a count of at most 5 is about:
>
> - 0.98 for the mean $2$,
> - 0.62 for the mean $5$, and
> - 0.07 for the mean $10$.
>
> At every count in the figure, a larger mean gives a lower CDF.
>
> > **NOTE:**
> >
> > Show code
> >
> > ``` python
> > import matplotlib.pyplot as plt
> > import numpy as np
> > import scipy.stats
> >
> > poisson_means = [0.5, 1, 2, 5, 10, 20]
> > counts = np.arange(31)
> > next_counts = counts + 1
> >
> > fig, axes = plt.subplots(
> >     2, 3, figsize=(6.5, 4.2),
> >     sharex=True, sharey=True, layout="constrained",
> > )
> > for panel, poisson_mean in enumerate(poisson_means):
> >     ax = axes.flat[panel]
> >     heights = scipy.stats.poisson.cdf(counts, poisson_mean)
> >     pieces = ax.hlines(heights, counts, next_counts, color="#0072B2")
> >     dots = ax.scatter(counts, heights, s=5, color="#0072B2")
> >     marker = ax.axvline(5, color="#D55E00", linestyle="dashed")
> >     panel_title = ax.set_title(f"mean {poisson_mean}")
> > count_label = fig.supxlabel("count")
> > height_label = fig.supylabel("cumulative probability")
> > plt.show()
> > ```
> >
> > Show code
> >
> > ``` downlit
> > poisson_means <- c(0.5, 1, 2, 5, 10, 20)
> > panel_names <- paste("mean", poisson_means)
> > cdf_pieces <- tibble::tibble(poisson_mean = poisson_means) |>
> >   dplyr::reframe(
> >     .by = poisson_mean,
> >     count = 0:30
> >   ) |>
> >   dplyr::mutate(
> >     next_count = count + 1,
> >     height = ppois(count, lambda = poisson_mean),
> >     panel = paste("mean", poisson_mean),
> >     panel = factor(panel, levels = panel_names)
> >   )
> >
> > count_label <- "count"
> > height_label <- "cumulative probability"
> >
> > cdf_pieces |>
> >   ggplot2::ggplot() +
> >   ggplot2::aes(
> >     x = count,
> >     y = height
> >   ) +
> >   ggplot2::geom_vline(
> >     xintercept = 5,
> >     colour = "#D55E00",
> >     linetype = "dashed"
> >   ) +
> >   ggplot2::geom_segment(
> >     ggplot2::aes(
> >       xend = next_count,
> >       yend = height
> >     ),
> >     colour = "#0072B2"
> >   ) +
> >   ggplot2::geom_point(
> >     colour = "#0072B2",
> >     size = 0.8
> >   ) +
> >   ggplot2::facet_wrap("panel") +
> >   ggplot2::labs(
> >     x = count_label,
> >     y = height_label
> >   ) +
> >   ggplot2::theme_minimal()
> > ```
> >
> > ## Python
> >
> > [![Six panels, one for each mean 0.5, 1, 2, 5, 10 and 20. Each shows flat pieces that rise toward 1 as the count goes from 0 to 30, with a dot at the left end of each piece and a dashed vertical line at 5. At the dashed line the pieces are almost at 1 for the means 0.5, 1 and 2, at about 0.6 for the mean 5, at about 0.07 for the mean 10, and almost at 0 for the mean 20.](distributions_files/figure-html/pois-cdfs-py-1.png)](distributions_files/figure-html/pois-cdfs-py-1.png "Figure 2: The CDFs of six Poisson distributions, for the counts from 0 to 30.")
> >
> > ## R
> >
> > [![Six panels, one for each mean 0.5, 1, 2, 5, 10 and 20. Each shows flat pieces that rise toward 1 as the count goes from 0 to 30, with a dot at the left end of each piece and a dashed vertical line at 5. At the dashed line the pieces are almost at 1 for the means 0.5, 1 and 2, at about 0.6 for the mean 5, at about 0.07 for the mean 10, and almost at 0 for the mean 20.](distributions_files/figure-html/pois-cdfs-r-3.png)](distributions_files/figure-html/pois-cdfs-r-3.png "Figure 2: The CDFs of six Poisson distributions, for the counts from 0 to 30.")
> >
> > Figure 2: The [CDFs](cumulative-distributions.llms.md#def-cdf) of six [Poisson distributions](#def-poisson), for the counts from 0 to 30.

> **NOTE:**
>
> **Exercise 2 (The probability of one value of a Poisson count)** Let the [random variable](random-variables.llms.md#def-random-variable) $X$ have a [Poisson distribution](#def-poisson) with [mean](expectation.llms.md#def-expectation) $\mu= 3.75$.
>
> What is ${\Pr\mathopen{}\left(X= 4\right)\mathclose{}}$?

> **NOTE:**
>
> *Solution 2*. The [probability](probability-basics.llms.md#def-probability) is a value of the [Poisson](#def-poisson) [mass function](random-variables.llms.md#def-pmf):
>
> $${\Pr\mathopen{}\left(X= 4\right)\mathclose{}} = \frac{\mu^4 \, {\operatorname{exp}\mathopen{}\left\{-\mu\right\}\mathclose{}}}{4!}
> \tag{12}$$
>
> The R [function](https://morrison-lab.github.io/mcs/chapters/functions.html#def-function) [`dpois()`](https://rdrr.io/r/stats/Poisson.html) calculates it:
>
> Show code
>
> ``` downlit
> dpois(
>   x = 4,
>   lambda = 3.75
> )
> #> [1] 0.1937803
> ```

> **NOTE:**
>
> **Exercise 3 (The probability of at most seven)** Take $X$ from [Exercise 2](#exr-pois-dist-funs).
>
> What is ${\Pr\mathopen{}\left(X\le 7\right)\mathclose{}}$?

> **NOTE:**
>
> *Solution 3*.
>
> The [probability](probability-basics.llms.md#def-probability) is a value of the [CDF](cumulative-distributions.llms.md#def-cdf), which adds the probabilities of the values up to $7$:
>
> $${\Pr\mathopen{}\left(X\le 7\right)\mathclose{}} = \sum_{k = 0}^{7} \frac{\mu^k \, {\operatorname{exp}\mathopen{}\left\{-\mu\right\}\mathclose{}}}{k!}
> \tag{13}$$
>
> The R [function](https://morrison-lab.github.io/mcs/chapters/functions.html#def-function) [`ppois()`](https://rdrr.io/r/stats/Poisson.html) calculates it:
>
> Show code
>
> ``` downlit
> ppois(
>   q = 7,
>   lambda = 3.75
> )
> #> [1] 0.9623787
> ```

> **NOTE:**
>
> **Exercise 4 (The probability of more than five)** Take $X$ from [Exercise 2](#exr-pois-dist-funs).
>
> What is ${\Pr\mathopen{}\left(X> 5\right)\mathclose{}}$?

> **NOTE:**
>
> *Solution 4*. A [Poisson](#def-poisson) count is either at most $5$ or more than $5$, so the two [probabilities](probability-basics.llms.md#def-probability) add up to $1$:
>
> $${\Pr\mathopen{}\left(X> 5\right)\mathclose{}} = 1 - {\Pr\mathopen{}\left(X\le 5\right)\mathclose{}}
> \tag{14}$$
>
> The R [function](https://morrison-lab.github.io/mcs/chapters/functions.html#def-function) [`ppois()`](https://rdrr.io/r/stats/Poisson.html) calculates the left side when `lower.tail = FALSE`:
>
> Show code
>
> ``` downlit
> ppois(
>   q = 5,
>   lambda = 3.75,
>   lower.tail = FALSE
> )
> #> [1] 0.1771172
> ```

> **NOTE:**
>
> **Theorem 4 (Mean and variance of the Poisson distribution)**
>
> If $X$ has the [Poisson distribution](#def-poisson) with mean parameter $\mu$, then its [expectation](expectation.llms.md#def-expectation) $\mathbb{E}[X]$ and its [variance](variance-covariance.llms.md#def-variance) $\operatorname{Var}(X)$ are both equal to $\mu$:
>
> $$\mathbb{E}[X] = \mu\qquad \text{and} \qquad \operatorname{Var}(X) = \mu \tag{15}$$

> **NOTE:**
>
> *Proof*. **Mean.**
>
> $$\begin{aligned}
> \mathbb{E}[X]
> &= \sum_{x=0}^\infty x \cdot \mathbb{P}(X=x) && (\text{definition of expected value}) \\
> &= 0 \cdot \mathbb{P}(X=0) + \sum_{x=1}^{\infty} x \cdot \mathbb{P}(X=x) && (\text{separate } x=0 \text{ term}) \\
> &= \sum_{x=1}^{\infty} x \cdot \frac{\mu^x e^{-\mu}}{x!} && (\text{substitute Poisson PMF}) \\
> &= \sum_{x=1}^{\infty} x \cdot \frac{\mu^x e^{-\mu}}{x \cdot (x-1)!} && (\text{definition of factorial } x!) \\
> &= \sum_{x=1}^{\infty} \frac{\mu^x e^{-\mu}}{(x-1)!} && (\text{cancel factor of } x) \\
> &= \mu\cdot \sum_{x=1}^{\infty} \frac{\mu^{x-1} e^{-\mu}}{(x-1)!} && (\text{factor out one power of } \mu) \\
> &= \mu\cdot \sum_{y=0}^\infty \frac{\mu^y e^{-\mu}}{y!} && (\text{change index variable } y \stackrel{\text{def}}{=}x-1) \\
> &= \mu\cdot 1 && (\text{PMF sums to 1 over state space}) \\
> &= \mu&& (\text{simplify})
> \end{aligned}$$
>
> **[Variance](variance-covariance.llms.md#def-variance).** The same calculation, canceling two factors instead of one, gives ${\mathbb{E}\mathopen{}\left[X(X-1)\right]\mathclose{}}$:
>
> $$\begin{aligned}
> {\mathbb{E}\mathopen{}\left[X(X-1)\right]\mathclose{}}
> &= \sum_{x=2}^\infty x(x-1) \cdot \frac{\mu^x e^{-\mu}}{x!} && (\text{LOTUS; the } x = 0, 1 \text{ terms are } 0) \\
> &= \sum_{x=2}^\infty \frac{\mu^x e^{-\mu}}{(x-2)!} && (\text{cancel } x(x-1) \text{ against } x!) \\
> &= \mu^2 \cdot \sum_{y=0}^\infty \frac{\mu^y e^{-\mu}}{y!} && (\text{factor out } \mu^2 \text{; } y \stackrel{\text{def}}{=}x - 2) \\
> &= \mu^2 && (\text{PMF sums to 1})
> \end{aligned}$$
>
> Then, by the [simplified expression for variance](variance-covariance.llms.md#thm-variance) and [linearity of expectation](expectation.llms.md#thm-linearity-expectation):
>
> $$\begin{aligned}
> \operatorname{Var}(X)
> &= {\mathbb{E}\mathopen{}\left[X^2\right]\mathclose{}} - {\mathopen{}\left({\mathbb{E}\mathopen{}\left[X\right]\mathclose{}}\right)\mathclose{}}^{2} && (\text{simplified expression for variance}) \\
> &= {\mathbb{E}\mathopen{}\left[X(X-1)\right]\mathclose{}} + {\mathbb{E}\mathopen{}\left[X\right]\mathclose{}} - {\mathopen{}\left({\mathbb{E}\mathopen{}\left[X\right]\mathclose{}}\right)\mathclose{}}^{2} && (X^2 = X(X-1) + X \text{; linearity}) \\
> &= \mu^2 + \mu- \mu^2 && (\text{substitute}) \\
> &= \mu&& (\text{simplify})
> \end{aligned}$$
>
> See also <https://statproofbook.github.io/P/poiss-mean> and <https://statproofbook.github.io/P/poiss-var>.

> **NOTE:**
>
> **Theorem 5 (Ratio of consecutive Poisson probabilities, and the mode)**
>
> Let $X \sim \operatorname{Pois}(\mu)$. [For every](https://morrison-lab.github.io/mcs/chapters/predicates-quantifiers.html#def-universal-quantifier) [positive integer](https://morrison-lab.github.io/mcs/chapters/sets.html#def-positive-integer) $x$, the [probability](probability-basics.llms.md#def-probability) that $X = x$ is $\mu/ x$ times the probability that $X = x - 1$:
>
> $$\mathbb{P}(X = x) = \frac{\mu}{x} \mathbb{P}(X = x - 1)
> \tag{16}$$
>
> As $x$ runs through the positive integers, the probabilities [strictly](https://morrison-lab.github.io/mds/algebra-basics.html#def-strict-inequality) increase while $x$ is less than $\mu$, and strictly decrease once $x$ is more than $\mu$:
>
> $$\begin{aligned}
> \mathbb{P}(X = x) &> \mathbb{P}(X = x - 1) && \text{if } x < \mu\\
> \mathbb{P}(X = x) &= \mathbb{P}(X = x - 1) && \text{if } x = \mu\\
> \mathbb{P}(X = x) &< \mathbb{P}(X = x - 1) && \text{if } x > \mu
> \end{aligned}
> \tag{17}$$
>
> If $\mu$ is not an [integer](https://morrison-lab.github.io/mcs/chapters/sets.html#def-integers), the [largest](https://morrison-lab.github.io/mds/algebra-basics.html#def-maximum) probability is at $\mathopen{}\left\lfloor\mu\right\rfloor\mathclose{}$ alone. If $\mu$ is an integer, it is at both $\mu- 1$ and $\mu$:
>
> $$\arg \max_{x} \mathbb{P}(X = x) =
> \begin{cases}
> {\mathopen{}\left\{\mathopen{}\left\lfloor\mu\right\rfloor\mathclose{}\right\}\mathclose{}} & \text{if } \mu\text{ is not an integer} \\
> {\mathopen{}\left\{\mu- 1, \mu\right\}\mathclose{}} & \text{if } \mu\text{ is an integer}
> \end{cases}
> \tag{18}$$

> **NOTE:**
>
> *Proof*. **[Ratio](https://morrison-lab.github.io/mds/algebra-sums.html#def-ratio) of consecutive [probabilities](probability-basics.llms.md#def-probability).** For $x \in {\mathopen{}\left\{1, 2, \dots\right\}\mathclose{}}$:
>
> $$\begin{aligned}
> \frac{\mathbb{P}(X = x)}{\mathbb{P}(X = x - 1)}
> &= \frac{\mu^x e^{-\mu} / x!}{\mu^{x-1} e^{-\mu} / (x-1)!} && (\text{substitute Poisson PMF}) \\
> &= \frac{\mu}{x} && (\text{cancel } \mu^{x-1} e^{-\mu} \text{ and } (x-1)!)
> \end{aligned}$$
>
> This ratio is greater than, equal to, or less than 1 as $x$ is less than, equal to, or greater than $\mu$, which gives the three comparisons. So $\mathbb{P}(X = x)$ increases while $x < \mu$ and decreases once $x > \mu$. If $\mu$ is not an [integer](https://morrison-lab.github.io/mcs/chapters/sets.html#def-integers), the last increase is at $x = \mathopen{}\left\lfloor\mu\right\rfloor\mathclose{}$, which is therefore the unique [mode](random-variables.llms.md#def-mode). If $\mu$ is an integer, $\mathbb{P}(X = \mu) = \mathbb{P}(X = \mu- 1)$, and both are modes.

> **NOTE:**
>
> **Example 9 (Mode of a Poisson distribution)** For $X \sim \operatorname{Pois}(2.5)$, $\mathbb{P}(X = 2) = \frac{2.5}{2}\mathbb{P}(X = 1) > \mathbb{P}(X = 1)$ and $\mathbb{P}(X = 3) = \frac{2.5}{3}\mathbb{P}(X = 2) < \mathbb{P}(X = 2)$, so the [mode](random-variables.llms.md#def-mode) is $\mathopen{}\left\lfloor 2.5\right\rfloor\mathclose{} = 2$. For $X \sim \operatorname{Pois}(2)$, $\mathbb{P}(X = 2) = \frac{2}{2}\mathbb{P}(X = 1)$, so $1$ and $2$ are both modes, each with [probability](probability-basics.llms.md#def-probability) $2 e^{-2} \approx 0.271$.

> **NOTE:**
>
> **Definition 3 (Exposure magnitude)**
>
> For many count [outcomes](loss-risk.llms.md#def-outcome), there is some sense of an **exposure magnitude**, such as population size or duration of observation, which multiplicatively rescales the [expected](expectation.llms.md#def-expectation) (mean) count. For a count $Y$ with exposure magnitude $t$, the expected count is $t$ times a factor ${\lambda}$ that does not depend on $t$:
>
> $${\mathbb{E}\mathopen{}\left[Y\right]\mathclose{}} = {\lambda}\, t.
> \tag{19}$$

> **NOTE:**
>
> **Exercise 5** What are some examples of [exposure magnitudes](#def-exposure)?

> **NOTE:**
>
> *Solution*.
>
> > **NOTE:**
> >
> > | [outcome](loss-risk.llms.md#def-outcome) | exposure units |
> > |----|----|
> > | disease incidence | number of individuals exposed; time at risk |
> > | car accidents | miles driven |
> > | worksite accidents | person-hours worked |
> > | population size | size of habitat |
> >
> > Table 3: Examples of exposure units

> **NOTE:**
>
> *Remark*. Exposure units are similar to the number of trials in a [binomial distribution](#def-binomial), but **in non-binomial count [outcomes](loss-risk.llms.md#def-outcome), there can be more than one event per unit of exposure**.
>
> We can use $t$ to represent continuous-valued exposures/observation durations, and $n$ to represent discrete-valued exposures.

> **NOTE:**
>
> **Definition 4 (Event rate)** For a count $Y$ observed over a fixed, known [exposure magnitude](#def-exposure) $t > 0$, the **event rate**, [denoted](https://morrison-lab.github.io/mcs/chapters/expressions-algorithms.html#def-denotes) ${\lambda}$, is the mean of $Y$ divided by the exposure magnitude:
>
> $${\lambda}\stackrel{\text{def}}{=}\frac{{\mathbb{E}\mathopen{}\left[Y\right]\mathclose{}}}{t} \tag{20}$$

> **NOTE:**
>
> *Remark*. The [event rate](#def-event-rate) is a [function](https://morrison-lab.github.io/mcs/chapters/functions.html#def-function) of the mean: it removes the [exposure magnitude](#def-exposure) from the mean, so counts observed over different exposures can be compared on one scale. Regression models for counts use the same decomposition, with the [rate](#def-event-rate) depending on [covariates](loss-risk.llms.md#def-input) and the exposure magnitude known (see [rme’s count-regression chapter](https://morrison-lab.github.io/rme/chapters/count-regression.html)).

> **NOTE:**
>
> **Theorem 6 (Transformation function from event rate to mean)** If a count $Y$ is observed over [exposure magnitude](#def-exposure) $t > 0$ with [event rate](#def-event-rate) ${\lambda}$, then its mean $\mu\stackrel{\text{def}}{=}{\mathbb{E}\mathopen{}\left[Y\right]\mathclose{}}$ is:
>
> $$\mu= {\lambda}\cdot t \tag{21}$$

> **NOTE:**
>
> *Proof*. By [Definition 4](#def-event-rate):
>
> $$\begin{aligned}
> {\lambda}&\stackrel{\text{def}}{=}\frac{{\mathbb{E}\mathopen{}\left[Y\right]\mathclose{}}}{t} && (\text{definition of event rate}) \\
> {\mathbb{E}\mathopen{}\left[Y\right]\mathclose{}} &= {\lambda}\cdot t && (\text{multiply both sides by } t > 0) \\
> \mu&= {\lambda}\cdot t && (\mu\stackrel{\text{def}}{=}{\mathbb{E}\mathopen{}\left[Y\right]\mathclose{}})
> \end{aligned}$$

> **NOTE:**
>
> **Example 10 (Calculating expected counts from event rates)** Suppose a city records a disease [event rate](#def-event-rate) of ${\lambda}= 0.05$ cases per person-year. For a [subpopulation](https://morrison-lab.github.io/sds/exploratory-descriptive.html#def-subpopulation) with an [exposure magnitude](#def-exposure) of $t = 100$ [person-years](https://morrison-lab.github.io/mds/algebra-sums.html#def-person-years), the [expected](expectation.llms.md#def-expectation) count of cases is, by [Theorem 6](#thm-mean-vs-event-rate):
>
> $$\begin{aligned}
> \mu&= {\lambda}\cdot t && (\text{transformation from event rate to mean}) \\
> &= 0.05 \times 100 && (\text{substitute } {\lambda}= 0.05 \text{ and } t = 100) \\
> &= 5 \text{ cases} && (\text{evaluate expected count})
> \end{aligned}$$

> **NOTE:**
>
> **Theorem 7 (No exposure means no expected events)**
>
> For each [exposure magnitude](#def-exposure) $t \ge 0$, let $Y_t$ be the count observed over exposure $t$. If the mean count is [proportional](https://morrison-lab.github.io/mds/algebra-sums.html#def-proportional) to the exposure magnitude, ${\mathbb{E}\mathopen{}\left[Y_t\right]\mathclose{}} = {\lambda}\cdot t$ [for all](https://morrison-lab.github.io/mcs/chapters/predicates-quantifiers.html#def-universal-quantifier) $t \ge 0$ with one [rate](#def-event-rate) ${\lambda}$ that is a [real number](https://morrison-lab.github.io/mcs/chapters/sets.html#def-real-numbers), then there are no [expected](expectation.llms.md#def-expectation) events without exposure:
>
> $${\mathbb{E}\mathopen{}\left[Y_0\right]\mathclose{}} = 0$$

> **NOTE:**
>
> *Proof*. $$\begin{aligned}
> {\mathbb{E}\mathopen{}\left[Y_0\right]\mathclose{}}
> &= {\lambda}\cdot 0 && (\text{evaluate } {\mathbb{E}\mathopen{}\left[Y_t\right]\mathclose{}} = {\lambda}t \text{ at } t = 0) \\
> &= 0 && (\text{multiplication by zero; } {\lambda}\text{ is finite})
> \end{aligned}$$

> **NOTE:**
>
> *Remark*. The [hypothesis](https://morrison-lab.github.io/mcs/chapters/propositional-logic.html#def-implication-premise) carries the content here. [Definition 4](#def-event-rate) alone cannot give ${\mathbb{E}\mathopen{}\left[Y_0\right]\mathclose{}} = 0$, since ${\lambda}= {\mathbb{E}\mathopen{}\left[Y\right]\mathclose{}}/t$ is undefined at $t = 0$; the [result](https://morrison-lab.github.io/mcs/chapters/direct-proof.html#def-result) holds for a model that assumes one [rate](#def-event-rate) ${\lambda}$ shared across [exposure magnitudes](#def-exposure), including $t = 0$.

> **NOTE:**
>
> **Example 11 (Zero exposure time)**
>
> If a subject is observed for $t = 0$ [person-years](https://morrison-lab.github.io/mds/algebra-sums.html#def-person-years), no [follow-up](https://morrison-lab.github.io/mds/algebra-sums.html#def-follow-up) time has elapsed, so under a constant-rate model the [expected](expectation.llms.md#def-expectation) number of incident events is ${\mathbb{E}\mathopen{}\left[Y_0\right]\mathclose{}} = 0$.

> **IMPORTANT:**
>
> A mean [proportional](https://morrison-lab.github.io/mds/algebra-sums.html#def-proportional) to exposure, ${\mathbb{E}\mathopen{}\left[Y_t\right]\mathclose{}} = {\lambda}t$, has no term that stays nonzero at $t = 0$: a model of this form says that with no exposure, no events are [expected](expectation.llms.md#def-expectation). A mean with an added constant, such as ${\mathbb{E}\mathopen{}\left[Y_t\right]\mathclose{}} = c + {\lambda}t$ with $c > 0$, would expect $c$ events even with no exposure. Regression models for counts keep the proportional form when they add [covariates](loss-risk.llms.md#def-input) (see [rme’s count-regression chapter](https://morrison-lab.github.io/rme/chapters/count-regression.html)).

> **NOTE:**
>
> **Theorem 8 (Exposure is additive on the log scale)**
>
> Let the [mean](expectation.llms.md#def-expectation) $\mu= {\lambda}\cdot t$ be a positive [rate](#def-event-rate) ${\lambda}$ times a positive [exposure](#def-exposure) $t$. Then the [logarithm](https://morrison-lab.github.io/mds/algebra-exponentials.html#def-logarithm) of the mean is the logarithm of the rate plus the logarithm of the exposure:
>
> $$\log{\mu} = \log{{\lambda}} + \log{t}
> \tag{22}$$

> **NOTE:**
>
> *Proof*. $$\begin{aligned}
> \log{\mu}
> &= \log({\lambda}\cdot t) && (\text{substitute } \mu= {\lambda}\cdot t) \\
> &= \log{{\lambda}} + \log{t} && (\text{logarithm product rule})
> \end{aligned}$$

> **NOTE:**
>
> **Example 12 (Log-linear representation of expected counts)**
>
> If a clinic sees an [event rate](#def-event-rate) of ${\lambda}= 0.02$ events/day and $t = 30$ days of observation:
>
> $$\begin{aligned}
> \log{\mu}
> &= \log(0.02) + \log(30) && (\text{apply log-scale formula}) \\
> &= -3.912 + 3.401 && (\text{evaluate natural logarithms}) \\
> &= -0.511 && (\text{sum terms})
> \end{aligned}$$
>
> Exponentiating yields $\mu= {\operatorname{exp}\mathopen{}\left\{-0.511\right\}\mathclose{}} \approx 0.60$ [expected](expectation.llms.md#def-expectation) events.

> **NOTE:**
>
> **Definition 5 (Offset)**
>
> In a model whose linear part contains a term with no unknown [coefficient](https://morrison-lab.github.io/mds/algebra-polynomials.html#def-polynomial-coefficient), that term is called an **offset**: it shifts the linear part by a known amount. In a count model with [exposure magnitude](#def-exposure) $t$, the offset is the known term $\log{t}$ in the log-scale decomposition of the [mean](expectation.llms.md#def-expectation) ([8](#thm-exposure-log-scale)),
>
> $$\log{\mu} = \log{{\lambda}} + \log{t}.$$

> **NOTE:**
>
> *Remark*. The [offset](#def-offset) needs no [covariates](loss-risk.llms.md#def-input): with a single exposure $t$ and an unknown [rate](#def-event-rate) ${\lambda}$, $\log{t}$ is already an offset. Regression models for counts keep the same term and add covariate terms beside it (see [rme’s count-regression chapter](https://morrison-lab.github.io/rme/chapters/count-regression.html)).

> **NOTE:**
>
> **Example 13 (The offset for a clinic’s event count)** In [Example 12](#exm-exposure-log-scale), the clinic was observed for $t = 30$ days, so the [offset](#def-offset) is $\log{30} \approx 3.401$. Only $\log{{\lambda}}$ is unknown before the data are seen; the offset is fixed by the length of observation. A clinic observed for $t = 60$ days has offset $\log{60} \approx 4.094$, which raises $\log{\mu}$ by $\log{2} \approx 0.693$ at the same [event rate](#def-event-rate).

> **NOTE:**
>
> **Theorem 9 (Sum of independent Poisson random variables)**
>
> If $X$ and $Y$ are [independent](independence.llms.md#def-indpt) [Poisson](#def-poisson) [random variables](random-variables.llms.md#def-random-variable) with [means](expectation.llms.md#def-expectation) $\mu_X$ and $\mu_Y$, then their [sum](https://morrison-lab.github.io/mds/algebra-sums.html#def-summation) $Z = X + Y$ is also a Poisson random variable, with mean $\mu_X + \mu_Y$:
>
> $$Z \sim \operatorname{Pois}(\mu_X + \mu_Y) \tag{23}$$

> **NOTE:**
>
> *Proof*. The [event](probability-basics.llms.md#def-event) $\{Z = z\}$ is the [disjoint](https://morrison-lab.github.io/mcs/chapters/set-operations.html#def-disjoint-sets) [union](https://morrison-lab.github.io/mcs/chapters/set-operations.html#def-union) of the events $\{X = k, Y = z - k\}$ for $k = 0, 1, \ldots, z$ (since $X$ and $Y$ are [non-negative integers](https://morrison-lab.github.io/mcs/chapters/sets.html#def-nonnegative-integers)), so:
>
> $$\begin{aligned}
> \mathbb{P}(Z = z)
> &= \sum_{k=0}^z \mathbb{P}(X = k,\, Y = z - k) && (\text{countable additivity}) \\
> &= \sum_{k=0}^z \mathbb{P}(X = k) \mathbb{P}(Y = z - k) && (\text{independence}) \\
> &= \sum_{k=0}^z \frac{\mu_X^k e^{-\mu_X}}{k!} \frac{\mu_Y^{z-k} e^{-\mu_Y}}{(z-k)!} && (\text{substitute Poisson PMFs}) \\
> &= e^{-(\mu_X + \mu_Y)} \sum_{k=0}^z \frac{\mu_X^k \mu_Y^{z-k}}{k!(z-k)!} && (\text{factor out } e^{-\mu_X} e^{-\mu_Y}) \\
> &= \frac{e^{-(\mu_X + \mu_Y)}}{z!} \sum_{k=0}^z \frac{z!}{k!(z-k)!} \mu_X^k \mu_Y^{z-k} && (\text{multiply and divide by } z!) \\
> &= \frac{e^{-(\mu_X + \mu_Y)}}{z!} (\mu_X + \mu_Y)^z && (\text{binomial theorem})
> \end{aligned}$$
>
> This [probability](probability-basics.llms.md#def-probability) [expression](https://morrison-lab.github.io/mcs/chapters/expressions-algorithms.html#def-expression) matches the [PMF](random-variables.llms.md#def-pmf) of a $\operatorname{Pois}(\mu_X + \mu_Y)$ [random variable](random-variables.llms.md#def-random-variable) (see also <https://web.stanford.edu/class/archive/cs/cs109/cs109.1206/lectureNotes/LN12_independent_rvs.pdf>, Example 3).

> **NOTE:**
>
> **Example 14 (Aggregating independent region counts)** Suppose Region A records $X \sim \operatorname{Pois}(\mu_X = 12)$ cases and Region B records $Y \sim \operatorname{Pois}(\mu_Y = 18)$ cases [independently](independence.llms.md#def-indpt). By [Theorem 9](#thm-sum-pois), the combined total count $Z = X + Y$ follows a [Poisson distribution](#def-poisson):
>
> $$\begin{aligned}
> Z &\sim \operatorname{Pois}(\mu_X + \mu_Y) && (\text{sum of independent Poissons}) \\
> &= \operatorname{Pois}(12 + 18) && (\text{substitute region means}) \\
> &= \operatorname{Pois}(30) && (\text{evaluate sum})
> \end{aligned}$$

# 4 The Laplace distribution

> **NOTE:**
>
> **Definition 6 (Laplace distribution)** A [random variable](random-variables.llms.md#def-random-variable) $Y$ has the **Laplace [distribution](random-variables.llms.md#def-distribution)** with location parameter $\mu\in \mathbb{R}$ and scale parameter $b > 0$, written $Y \sim {\operatorname{Laplace}\mathopen{}\left(\mu, b\right)\mathclose{}}$ [\[5\]](#ref-wikipedia_laplace_distribution), if $Y$ is [continuous](random-variables.llms.md#def-continuous-rv) with [density](random-variables.llms.md#def-pdf):
>
> $$\mathbb{p}(Y=y) \stackrel{\text{def}}{=}\frac{1}{2b} \text{e}^{-\frac{\mathopen{}\left|y - \mu\right|\mathclose{}}{b}}, \quad y \in \mathbb{R} \tag{24}$$

> **NOTE:**
>
> *Remark*.
>
> The [Gaussian density](random-variables.llms.md#def-normal) has the squared [distance](https://morrison-lab.github.io/lads/linear-algebra-orthogonality.html#def-euclidean-distance) ${\mathopen{}\left(y - \mu\right)\mathclose{}}^2$ in its [exponent](https://morrison-lab.github.io/mds/algebra-basics.html#def-power-exponent). The [Laplace density](#def-laplace) has the [absolute](https://morrison-lab.github.io/mds/algebra-basics.html#def-absolute-value) distance $\mathopen{}\left|y - \mu\right|\mathclose{}$ instead. Both [densities](random-variables.llms.md#def-pdf) are symmetric about $\mu$, but the Laplace density has a sharp peak at $\mu$ and decays more slowly in the tails.

> **NOTE:**
>
> **Example 15 (Laplace density values)**
>
> Let $Y$ have the [Laplace distribution](#def-laplace) ${\operatorname{Laplace}\mathopen{}\left(3, 2\right)\mathclose{}}$, so $\mu= 3$ and $b = 2$. At the location, $\mathopen{}\left|y - \mu\right|\mathclose{} = 0$, so the [density](random-variables.llms.md#def-pdf) is $\frac{1}{2b}$. At a point $y = 5$, the distance is
>
> $$\begin{aligned}
> \mathopen{}\left|5 - 3\right|\mathclose{} &= 2 \\
> &= b,
> \end{aligned}$$
>
> so the density is $\frac{1}{2b}\text{e}^{-1}$. Here are both values:
>
> ``` downlit
> b <- 2
> c(
>   at_mu = 1 / (2 * b),
>   at_mu_plus_2 = exp(-1) / (2 * b)
> ) |>
>   round(3)
> #>        at_mu at_mu_plus_2 
> #>        0.250        0.092
> ```
>
> The density at $\mu+ b$ is the density at $\mu$ times $\text{e}^{-1}$, and the same holds at $\mu- b$, because the density depends only on the distance from $\mu$.

> **NOTE:**
>
> **Theorem 10 (Mean and variance of the Laplace distribution)**
>
> If $Y$ has the [Laplace distribution](#def-laplace) ${\operatorname{Laplace}\mathopen{}\left(\mu, b\right)\mathclose{}}$, then the [mean](expectation.llms.md#def-expectation) ${\mathbb{E}\mathopen{}\left[Y\right]\mathclose{}}$ is $\mu$, and the [variance](variance-covariance.llms.md#def-variance) ${\operatorname{Var}\mathopen{}\left(Y\right)\mathclose{}}$ is twice the [square](https://morrison-lab.github.io/mds/algebra-basics.html#def-square) of $b$:
>
> $${\mathbb{E}\mathopen{}\left[Y\right]\mathclose{}} = \mu\quad \text{and} \quad {\operatorname{Var}\mathopen{}\left(Y\right)\mathclose{}} = 2b^2. \tag{25}$$

> **NOTE:**
>
> *Proof*. Write $U = Y - \mu$. By [Equation 24](#eq-laplace-pdf), $U$ has [density](random-variables.llms.md#def-pdf) $\frac{1}{2b}\text{e}^{-\mathopen{}\left|u\right|\mathclose{}/b}$, which is symmetric about $0$.
>
> For the [mean](expectation.llms.md#def-expectation), the [integrand](https://morrison-lab.github.io/mds/calculus-integration.html#def-integrand) $u \cdot \frac{1}{2b}\text{e}^{-\mathopen{}\left|u\right|\mathclose{}/b}$ is an [odd function](https://morrison-lab.github.io/mds/algebra-polynomials.html#def-odd-function), so the two [improper integrals](https://morrison-lab.github.io/mds/calculus-improper-integrals.html#def-improper-integral-real-line) on either side of $0$ are opposite numbers. Both exist, because the integrand decays exponentially. So ${\mathbb{E}\mathopen{}\left[U\right]\mathclose{}}$, the [sum](https://morrison-lab.github.io/mds/calculus-improper-integrals.html#def-improper-integral-real-line) of the two, is $0$. Then
>
> $$\begin{aligned}
> {\mathbb{E}\mathopen{}\left[Y\right]\mathclose{}} &= \mu+ {\mathbb{E}\mathopen{}\left[U\right]\mathclose{}} \\
> &= \mu.
> \end{aligned}$$
>
> For the [variance](variance-covariance.llms.md#def-variance),
>
> $$\begin{aligned}
> {\operatorname{Var}\mathopen{}\left(Y\right)\mathclose{}} &= {\operatorname{Var}\mathopen{}\left(U\right)\mathclose{}} \\
> &= {\mathbb{E}\mathopen{}\left[U^2\right]\mathclose{}}
> \end{aligned}$$
>
> because ${\mathbb{E}\mathopen{}\left[U\right]\mathclose{}} = 0$. The integrand $u^2 \cdot \frac{1}{2b}\text{e}^{-\mathopen{}\left|u\right|\mathclose{}/b}$ is an [even function](https://morrison-lab.github.io/mds/algebra-polynomials.html#def-even-function), so its integral over $\mathbb{R}$ is twice its integral over the positive numbers. [Integrate by parts](https://morrison-lab.github.io/mds/calculus-improper-integrals.html#thm-improper-by-parts) twice, with boundary terms equal to $0$:
>
> $$\begin{aligned}
> {\mathbb{E}\mathopen{}\left[U^2\right]\mathclose{}}
> &= 2 \int_0^\infty u^2 \frac{1}{2b} \text{e}^{-u/b} \, du
> && \text{(even integrand)} \\
> &= \frac{1}{b} \int_0^\infty u^2 \text{e}^{-u/b} \, du
> && \text{(multiplying the constants)} \\
> &= \frac{1}{b} \mathopen{}\left(2b \int_0^\infty u \text{e}^{-u/b} \, du\right)\mathclose{}
> && \text{(integrate by parts)} \\
> &= \frac{1}{b} \mathopen{}\left(2b \cdot b^2\right)\mathclose{}
> && \text{(integrate by parts)} \\
> &= 2b^2.
> && \text{(multiplying the constants)}
> \end{aligned}
> \tag{26}$$

> **NOTE:**
>
> **Example 16 (Laplace and normal tails with the same mean and variance)**
>
> A Laplace variable $Y \sim {\operatorname{Laplace}\mathopen{}\left(0, b\right)\mathclose{}}$ has [variance](variance-covariance.llms.md#def-variance) $2b^2$ ([Theorem 10](#thm-laplace-moments)). Choosing $b = 1/\sqrt{2}$ gives mean $0$ and variance $1$. The [standard Gaussian distribution](random-variables.llms.md#def-std-normal) has the same two values. [Figure 3](#fig-laplace-vs-normal) compares the two [densities](random-variables.llms.md#def-pdf). The [Laplace density](#def-laplace) is larger at the center and in the far tails, and smaller in between.
>
> Show code
>
> ``` downlit
> b <- 1 / sqrt(2)
> grid <- seq(-4, 4, length.out = 801)
> dlaplace <- function(y, mu = 0, b = 1) exp(-abs(y - mu) / b) / (2 * b)
> densities <- tibble::tibble(
>   y = rep(grid, times = 2),
>   distribution = rep(c("Laplace", "Normal"), each = length(grid)),
>   density = c(dlaplace(grid, b = b), dnorm(grid))
> )
> ggplot2::ggplot(densities) +
>   ggplot2::aes(x = y, y = density, colour = distribution) +
>   ggplot2::geom_line() +
>   ggplot2::labs(colour = NULL)
> ```
>
> > **NOTE:**
> >
> > [![Two symmetric curves over y from minus 4 to 4. The standard normal is a smooth bell. The Laplace curve with the same variance peaks higher at 0 with a sharp point, falls below the normal curve at moderate distances, and stays above it in the far tails.](distributions_files/figure-html/fig-laplace-vs-normal-1.png)](distributions_files/figure-html/fig-laplace-vs-normal-1.png "Figure 3: Laplace and standard normal densities with the same mean (0) and variance (1)")
> >
> > Figure 3: Laplace and standard normal densities with the same mean (0) and variance (1)
>
> The [probability](probability-basics.llms.md#def-probability) of landing more than $3$ [standard deviations](variance-covariance.llms.md#def-sd) from the mean shows how the tails differ. For the [Laplace distribution](#def-laplace), $\mathbb{P}(\mathopen{}\left|Y\right|\mathclose{} > t) = \text{e}^{-t/b}$, because each tail has probability $\frac{1}{2}\text{e}^{-t/b}$ by integrating [Equation 24](#eq-laplace-pdf).
>
> ``` downlit
> t <- 3
> c(
>   Laplace = exp(-t / b),
>   Normal = 2 * pnorm(-t)
> )
> #>     Laplace      Normal 
> #> 0.014369596 0.002699796
> ```
>
> The Laplace distribution puts about 5.3 times as much probability beyond $3$ standard deviations as the [normal distribution](random-variables.llms.md#def-normal) does.

# 5 The gamma distribution

> **NOTE:**
>
> **Definition 7 (Gamma distribution)**
>
> A non-negative [random variable](random-variables.llms.md#def-random-variable) $T$ has the **gamma [distribution](random-variables.llms.md#def-distribution)** with shape $\alpha> 0$ and [rate](#def-event-rate) ${\lambda}> 0$, [denoted](https://morrison-lab.github.io/mcs/chapters/expressions-algorithms.html#def-denotes) $T \sim {\operatorname{Gam}\mathopen{}\left(\alpha, {\lambda}\right)\mathclose{}}$, if $T$ is [continuous](random-variables.llms.md#def-continuous-rv) with this [density](random-variables.llms.md#def-pdf) [\[6\]](#ref-wikipedia_gamma_distribution), [\[7\]](#ref-wiktionary_gamma_distribution):
>
> $$\mathbb{f}(t) \stackrel{\text{def}}{=}\begin{cases}
> \frac{{\lambda}^{\alpha}}{\Gamma(\alpha)} \, t^{\alpha- 1} \text{e}^{-{\lambda}t}, & t > 0 \\
> 0, & t \le 0
> \end{cases}
> \tag{27}$$
>
> where $\Gamma$ is the [gamma function](https://morrison-lab.github.io/mds/calculus-improper-integrals.html#def-gamma-function).

> **NOTE:**
>
> **Example 17 (Gamma density with shape 2)**
>
> If $T \sim {\operatorname{Gam}\mathopen{}\left(2, {\lambda}\right)\mathclose{}}$, then $\Gamma(2) = 1$, so the [density](#def-gamma) is:
>
> $$\mathbb{f}(t) = {\lambda}^2 \, t \, \text{e}^{-{\lambda}t}, \quad t > 0
> \tag{28}$$
>
> The density is $0$ at $t = 0$, rises to a peak at $t = 1/{\lambda}$, and then decays. [Figure 4](#fig-gamma-density) shows it for three values of ${\lambda}$.
>
> Show code
>
> ``` downlit
> rates <- c(0.5, 1, 2)
> t_grid <- seq(0, 8, length.out = 400)
> rate_label <- latex2exp::TeX("$\\lambda$")
> value_label <- "Value (t)"
> density_label <- "Density"
>
> gamma_densities <-
>   dplyr::tibble(rate = rates) |>
>   dplyr::reframe(
>     .by = rate,
>     t = t_grid
>   ) |>
>   dplyr::mutate(
>     density = dgamma(
>       t,
>       shape = 2,
>       rate = rate
>     ),
>     rate = factor(rate)
>   )
>
> gamma_plot <-
>   gamma_densities |>
>   ggplot2::ggplot() +
>   ggplot2::aes(
>     x = t,
>     y = density,
>     col = rate
>   ) +
>   ggplot2::geom_line() +
>   ggplot2::labs(
>     x = value_label,
>     y = density_label,
>     col = rate_label
>   ) +
>   ggplot2::theme(legend.position = "bottom")
>
> print(gamma_plot)
> ```
>
> > **NOTE:**
> >
> > [![Gamma densities with shape 2 rise from zero, peak, then decay.](distributions_files/figure-html/fig-gamma-density-1.png)](distributions_files/figure-html/fig-gamma-density-1.png "Figure 4: Gamma densities with shape 2, by rate {\lambda}")
> >
> > Figure 4: Gamma densities with shape 2, by rate ${\lambda}$

> **NOTE:**
>
> **Theorem 11 (Moments of the gamma distribution)**
>
> If $T \sim {\operatorname{Gam}\mathopen{}\left(\alpha, {\lambda}\right)\mathclose{}}$, then [for every](https://morrison-lab.github.io/mcs/chapters/predicates-quantifiers.html#def-universal-quantifier) [integer](https://morrison-lab.github.io/mcs/chapters/sets.html#def-integers) $k \ge 0$, the [expectation of](expectation.llms.md#def-expectation) $T^k$ is the [gamma function](https://morrison-lab.github.io/mds/calculus-improper-integrals.html#def-gamma-function) at $\alpha+ k$, divided by both the gamma function at $\alpha$ and ${\lambda}^k$:
>
> $${\mathbb{E}\mathopen{}\left[T^k\right]\mathclose{}} = \frac{\Gamma(\alpha+ k)}{\Gamma(\alpha) \, {\lambda}^k}
> \tag{29}$$

> **NOTE:**
>
> *Proof*. Let $T$ have the [density](random-variables.llms.md#def-pdf) of [Definition 7](#def-gamma). The substitution $u = {\lambda}t$ reduces the [expectation](expectation.llms.md#def-expectation) to the [gamma function](https://morrison-lab.github.io/mds/calculus-improper-integrals.html#def-gamma-function):
>
> $$\begin{aligned}
> {\mathbb{E}\mathopen{}\left[T^k\right]\mathclose{}}
> &= \int_0^\infty t^k \, \frac{{\lambda}^{\alpha}}{\Gamma(\alpha)} \, t^{\alpha- 1} \text{e}^{-{\lambda}t} \, dt
> && \text{(expectation of a function)} \\
> &= \frac{{\lambda}^{\alpha}}{\Gamma(\alpha)} \int_0^\infty t^{\alpha+ k - 1} \text{e}^{-{\lambda}t} \, dt
> && \text{(add the exponents of } t \text{)} \\
> &= \frac{{\lambda}^{\alpha}}{\Gamma(\alpha) \, {\lambda}^{\alpha+ k}} \int_0^\infty u^{\alpha+ k - 1} \text{e}^{-u} \, du
> && (\text{substitute } u = {\lambda}t) \\
> &= \frac{{\lambda}^{\alpha}}{\Gamma(\alpha)} \cdot \frac{\Gamma(\alpha+ k)}{{\lambda}^{\alpha+ k}}
> && (\text{definition of } \Gamma) \\
> &= \frac{\Gamma(\alpha+ k)}{\Gamma(\alpha) \, {\lambda}^k}
> && \text{(cancel } {\lambda}^{\alpha} \text{)}
> \end{aligned}
> \tag{30}$$

> **NOTE:**
>
> **Corollary 1 (Mean of the gamma distribution)**
>
> If $T \sim {\operatorname{Gam}\mathopen{}\left(\alpha, {\lambda}\right)\mathclose{}}$, then the [expectation of](expectation.llms.md#def-expectation) $T$ is $\alpha$ divided by ${\lambda}$:
>
> $${\mathbb{E}\mathopen{}\left[T\right]\mathclose{}} = \frac{\alpha}{{\lambda}}
> \tag{31}$$

> **NOTE:**
>
> *Proof*. By [Theorem 11](#thm-gamma-moments) with $k = 1$:
>
> $$\begin{aligned}
> {\mathbb{E}\mathopen{}\left[T\right]\mathclose{}}
> &= \frac{\Gamma(\alpha+ 1)}{\Gamma(\alpha) \, {\lambda}}
> && (\text{moment formula with } k = 1) \\
> &= \frac{\alpha\, \Gamma(\alpha)}{\Gamma(\alpha) \, {\lambda}}
> && (\Gamma(\alpha+ 1) = \alpha\, \Gamma(\alpha)) \\
> &= \frac{\alpha}{{\lambda}}
> && (\text{cancel } \Gamma(\alpha))
> \end{aligned}$$

> **NOTE:**
>
> **Corollary 2 (Variance of the gamma distribution)**
>
> If $T \sim {\operatorname{Gam}\mathopen{}\left(\alpha, {\lambda}\right)\mathclose{}}$, then the [variance](variance-covariance.llms.md#def-variance) of $T$ is $\alpha$ divided by the [square](https://morrison-lab.github.io/mds/algebra-basics.html#def-square) of ${\lambda}$:
>
> $${\operatorname{Var}\mathopen{}\left(T\right)\mathclose{}} = \frac{\alpha}{{\lambda}^2}
> \tag{32}$$

> **NOTE:**
>
> *Proof*. First, the second moment, by [Theorem 11](#thm-gamma-moments) with $k = 2$:
>
> $$\begin{aligned}
> {\mathbb{E}\mathopen{}\left[T^2\right]\mathclose{}}
> &= \frac{\Gamma(\alpha+ 2)}{\Gamma(\alpha) \, {\lambda}^2}
> && (\text{moment formula with } k = 2) \\
> &= \frac{(\alpha+ 1) \, \Gamma(\alpha+ 1)}{\Gamma(\alpha) \, {\lambda}^2}
> && (\Gamma(\alpha+ 2) = (\alpha+ 1) \, \Gamma(\alpha+ 1)) \\
> &= \frac{(\alpha+ 1) \, \alpha\, \Gamma(\alpha)}{\Gamma(\alpha) \, {\lambda}^2}
> && (\Gamma(\alpha+ 1) = \alpha\, \Gamma(\alpha)) \\
> &= \frac{\alpha(\alpha+ 1)}{{\lambda}^2}
> && (\text{cancel } \Gamma(\alpha))
> \end{aligned}$$
>
> Then, by the [simplified expression for variance](variance-covariance.llms.md#thm-variance) and [Corollary 1](#cor-gamma-mean):
>
> $$\begin{aligned}
> {\operatorname{Var}\mathopen{}\left(T\right)\mathclose{}}
> &= {\mathbb{E}\mathopen{}\left[T^2\right]\mathclose{}} - {\mathopen{}\left({\mathbb{E}\mathopen{}\left[T\right]\mathclose{}}\right)\mathclose{}}^{2}
> && (\text{simplified expression for variance}) \\
> &= \frac{\alpha(\alpha+ 1)}{{\lambda}^2} - \frac{\alpha^2}{{\lambda}^2}
> && (\text{mean of the gamma distribution}) \\
> &= \frac{\alpha^2 + \alpha- \alpha^2}{{\lambda}^2}
> && (\text{expand } \alpha(\alpha+ 1) \text{ and combine fractions}) \\
> &= \frac{\alpha}{{\lambda}^2}
> && (\alpha^2 - \alpha^2 = 0)
> \end{aligned}$$

> **NOTE:**
>
> **Corollary 3 (The gamma distribution with shape 1 is the exponential)**
>
> If $T \sim {\operatorname{Gam}\mathopen{}\left(1, {\lambda}\right)\mathclose{}}$, then $T$ has the [exponential distribution with rate](random-variables.llms.md#def-exponential) ${\lambda}$, which has this [density](random-variables.llms.md#def-pdf):
>
> $$\mathbb{f}(t) = \begin{cases}
> {\lambda}\text{e}^{-{\lambda}t}, & t > 0 \\
> 0, & t \le 0
> \end{cases}
> \tag{33}$$

> **NOTE:**
>
> *Proof*. For $t > 0$:
>
> $$\begin{aligned}
> \mathbb{f}(t)
> &= \frac{{\lambda}^{1}}{\Gamma(1)} \, t^{1 - 1} \text{e}^{-{\lambda}t}
> && (\text{gamma density with } \alpha= 1) \\
> &= {\lambda}\, t^{0} \text{e}^{-{\lambda}t}
> && (\Gamma(1) = 1 \text{ and } 1 - 1 = 0) \\
> &= {\lambda}\text{e}^{-{\lambda}t}
> && (t^0 = 1)
> \end{aligned}
> \tag{34}$$
>
> and $\mathbb{f}(t) = 0$ for $t \le 0$. This [density](random-variables.llms.md#def-pdf) differs from the [exponential density with rate](random-variables.llms.md#def-exponential) ${\lambda}$ only at $t = 0$. There it is $0$ instead of ${\lambda}$. [Theorem: A density is not unique](random-variables.llms.md#thm-density-not-unique) shows that two densities that differ at one number belong to the same [distribution](random-variables.llms.md#def-distribution).

# 6 Weibull distribution

> **NOTE:**
>
> **Definition 8 (Weibull distribution)** A non-negative [random variable](random-variables.llms.md#def-random-variable) $T$ has the **Weibull [distribution](random-variables.llms.md#def-distribution)** with shape $\alpha> 0$ and rate ${\lambda}> 0$ [\[8\]](#ref-wikipedia_weibull_distribution) if its [survival function](survival-hazard.llms.md#def-surv-fn) is:
>
> $$\mathbb{S}(t) \stackrel{\text{def}}{=}\text{e}^{-{\lambda}t^\alpha}, \quad t \ge 0$$

> **NOTE:**
>
> **Theorem 12 (The Weibull hazard is a multiple of a power of time)**
>
> Let $T$ have the [Weibull distribution](#def-weibull) with shape $\alpha$ and rate ${\lambda}$. At every time $t > 0$, the [hazard](survival-hazard.llms.md#def-hazard) of $T$ is $\alpha{\lambda}$ times the [power](https://morrison-lab.github.io/mds/algebra-exponentials.html#def-real-power) $t^{\alpha-1}$, and the [density](random-variables.llms.md#def-pdf) of $T$ is the hazard times the [survival function](survival-hazard.llms.md#def-surv-fn):
>
> $$\begin{aligned}
> \mathbb{f}(t) &= \alpha{\lambda}t^{\alpha-1}\text{e}^{-{\lambda}t^\alpha} \\
> {\mathbb{h}}(t) &= \alpha{\lambda}t^{\alpha-1}
> \end{aligned}
> \tag{35}$$

> **NOTE:**
>
> *Proof*. [Theorem: The survival function is one minus the CDF](survival-hazard.llms.md#thm-survival-expressions-1) gives the [CDF](cumulative-distributions.llms.md#def-cdf) of $T$ as ${\mathbb{F}\mathopen{}\left(t\right)\mathclose{}} = 1 - \mathbb{S}(t)$, which is $0$ for $t < 0$ and $1 - \text{e}^{-{\lambda}t^\alpha}$ for $t \ge 0$. This $\mathbb{F}$ is [continuous](https://morrison-lab.github.io/mds/calculus-integration.html#def-continuous) everywhere, with a continuous [derivative](https://morrison-lab.github.io/mds/calculus-derivatives.html#def-derivative) everywhere except possibly $t = 0$, so [its derivative is a density](cumulative-distributions.llms.md#thm-cdf-derivative-density) of $T$:
>
> $$\begin{aligned}
> \mathbb{f}&= \mathbb{F}' \\
> &= -\mathbb{S}'
> \end{aligned}
> \tag{36}$$
>
> The [density function](random-variables.llms.md#def-pdf) $\mathbb{f}$ is [continuous at](https://morrison-lab.github.io/mds/calculus-integration.html#def-continuous) every $t > 0$, so [Theorem: The hazard equals the density over the survival function](survival-hazard.llms.md#thm-hazard-dens-surv) gives the [hazard](survival-hazard.llms.md#def-hazard) there:
>
> $$\begin{aligned}
> \mathbb{f}(t)
> &= -\frac{d}{dt}\text{e}^{-{\lambda}t^\alpha}
> && \text{(} \mathbb{f}= -\mathbb{S}' \text{)} \\
> &= \alpha{\lambda}t^{\alpha-1}\text{e}^{-{\lambda}t^\alpha}
> && \text{(chain rule)} \\
> {\mathbb{h}}(t)
> &= \frac{\alpha{\lambda}t^{\alpha-1}\text{e}^{-{\lambda}t^\alpha}}{\text{e}^{-{\lambda}t^\alpha}}
> && \text{(hazard is density over survival)} \\
> &= \alpha{\lambda}t^{\alpha-1}
> && \text{(cancel)}
> \end{aligned}
> \tag{37}$$

> **NOTE:**
>
> **Theorem 13 (Weibull mean)**
>
> If $T$ has the [Weibull distribution](#def-weibull) with shape $\alpha$ and rate ${\lambda}$, then the [mean](expectation.llms.md#def-expectation) of $T$ is the [gamma function](https://morrison-lab.github.io/mds/calculus-improper-integrals.html#def-gamma-function) at $1 + 1/\alpha$, times ${\lambda}$ to the [power](https://morrison-lab.github.io/mds/algebra-basics.html#def-power-exponent) $-1/\alpha$:
>
> $${\mathbb{E}\mathopen{}\left[T\right]\mathclose{}} = \Gamma(1 + 1/\alpha) \cdot{\lambda}^{-1/\alpha}
> \tag{38}$$

> **NOTE:**
>
> *Proof*. For the mean, use the [survival-function formula for the mean](fubini-tonelli.llms.md#thm-surv-mean) and substitute $u = {\lambda}t^\alpha$, so that $t = (u/{\lambda})^{1/\alpha}$ and $dt = \frac{1}{\alpha}{\lambda}^{-1/\alpha} u^{1/\alpha- 1}\,du$:
>
> $$\begin{aligned}
> {\mathbb{E}\mathopen{}\left[T\right]\mathclose{}}
> &= \int_0^\infty \text{e}^{-{\lambda}t^\alpha}\,dt
> && (\text{expectation via the survival function}) \\
> &= \frac{1}{\alpha}{\lambda}^{-1/\alpha} \int_0^\infty u^{1/\alpha- 1} \text{e}^{-u}\,du
> && (\text{substitute } u = {\lambda}t^\alpha) \\
> &= \frac{1}{\alpha}{\lambda}^{-1/\alpha}\,\Gamma(1/\alpha)
> && (\text{definition of the gamma function}) \\
> &= \Gamma(1 + 1/\alpha)\,{\lambda}^{-1/\alpha}
> && (\Gamma(1 + a) = a\,\Gamma(a))
> \end{aligned}
> \tag{39}$$

> **NOTE:**
>
> **Corollary 4 (The Weibull with shape 1 is the exponential)**
>
> If $T$ has the [Weibull distribution](#def-weibull) with shape $\alpha= 1$ and [rate](#def-event-rate) ${\lambda}$, then $T$ has the [exponential distribution with rate](random-variables.llms.md#def-exponential) ${\lambda}$, whose [density](random-variables.llms.md#def-pdf) at $t \ge 0$ is:
>
> $$\mathbb{f}(t) = {\lambda}\text{e}^{-{\lambda}t} \tag{40}$$

> **NOTE:**
>
> *Proof*. [Theorem 12](#thm-weibull) with $\alpha= 1$ gives the [density](random-variables.llms.md#def-pdf) $\mathbb{f}$ of $T$ at every $t > 0$:
>
> $$\begin{aligned}
> \mathbb{f}(t)
> &= \alpha{\lambda}t^{\alpha-1}\text{e}^{-{\lambda}t^\alpha}
> && (\text{Weibull density}) \\
> &= 1 \cdot {\lambda}t^{0}\text{e}^{-{\lambda}t^1}
> && (\text{substitute } \alpha= 1) \\
> &= {\lambda}\text{e}^{-{\lambda}t}
> && (t^0 = 1 \text{ and } t^1 = t)
> \end{aligned}
> \tag{41}$$
>
> For $t < 0$, the density is $\mathbb{f}(t) = 0$, because $T$ is non-negative. This density matches the [exponential density](random-variables.llms.md#def-exponential) at every $t \ne 0$. Changing a density at the single point $t = 0$ does not change its [integral](https://morrison-lab.github.io/mds/measures-integrals.html#def-integral) over any [set](https://morrison-lab.github.io/mcs/chapters/sets.html#def-set), so $T$ has the [exponential distribution with rate](random-variables.llms.md#def-exponential) ${\lambda}$.

> **NOTE:**
>
> **Corollary 5 (The Weibull shape sets the direction of the hazard)**
>
> Let $T$ have the [Weibull distribution](#def-weibull) with shape $\alpha$ and rate ${\lambda}$. Then on the positive times, its [hazard](survival-hazard.llms.md#def-hazard) $\mathbb{h}(t)$ [strictly](https://morrison-lab.github.io/mds/algebra-basics.html#def-strict-inequality) increases if $\alpha$ is more than one, stays constant if $\alpha$ is one, and strictly decreases if $\alpha$ is less than one. [For every](https://morrison-lab.github.io/mcs/chapters/predicates-quantifiers.html#def-universal-quantifier) positive time $s$ and every later time $t$:
>
> $$\begin{aligned}
> \mathbb{h}(s) &< \mathbb{h}(t) && \text{if } \alpha> 1 \\
> \mathbb{h}(s) &= \mathbb{h}(t) && \text{if } \alpha= 1 \\
> \mathbb{h}(s) &> \mathbb{h}(t) && \text{if } \alpha< 1
> \end{aligned}
> \tag{42}$$

> **NOTE:**
>
> *Proof*. By [Theorem 12](#thm-weibull), $\mathbb{h}(t) = \alpha{\lambda}t^{\alpha-1}$ for $t > 0$, so:
>
> $$\begin{aligned}
> \frac{d}{dt}\mathbb{h}(t)
> &= \frac{d}{dt} \alpha{\lambda}t^{\alpha-1}
> && (\text{Weibull hazard}) \\
> &= \alpha(\alpha- 1){\lambda}t^{\alpha-2}
> && (\text{power rule})
> \end{aligned}$$
>
> For $t > 0$, the factors $\alpha$, ${\lambda}$, and $t^{\alpha-2}$ are all positive, so $\frac{d}{dt}\mathbb{h}(t)$ has the sign of $\alpha- 1$: positive for $\alpha> 1$, zero for $\alpha= 1$, and negative for $\alpha< 1$. A [function](https://morrison-lab.github.io/mcs/chapters/functions.html#def-function) with a positive (negative) [derivative](https://morrison-lab.github.io/mds/calculus-derivatives.html#def-derivative) on an [interval](https://morrison-lab.github.io/mcs/chapters/subsets.html#def-interval) is [strictly](https://morrison-lab.github.io/mds/algebra-basics.html#def-strict-inequality) increasing (decreasing) there, and one with a zero derivative is constant.

> **NOTE:**
>
> *Remark*. The [exponential distribution](random-variables.llms.md#def-exponential)’s [hazard](survival-hazard.llms.md#def-hazard) is constant, so the Weibull’s choice of an increasing, constant, or decreasing hazard ([Corollary 5](#cor-weibull-hazard-monotone)) provides more flexibility than the [exponential](random-variables.llms.md#def-exponential).

> **NOTE:**
>
> **Example 18 (Exponential as a special case)** With $\alpha= 1$, [Theorem 12](#thm-weibull) gives $\mathbb{h}(t) = {\lambda}$ and
>
> $$\begin{aligned}
> {\mathbb{E}\mathopen{}\left[T\right]\mathclose{}} &= \Gamma(2){\lambda}^{-1} \\
> &= 1/{\lambda},
> \end{aligned}$$
>
> matching the [exponential distribution](random-variables.llms.md#def-exponential)’s constant [hazard](survival-hazard.llms.md#def-hazard) and mean. With $\alpha= 2$ and ${\lambda}= 1$, $\mathbb{h}(t) = 2t$ increases with $t$, and
>
> $$\begin{aligned}
> {\mathbb{E}\mathopen{}\left[T\right]\mathclose{}} &= \Gamma(3/2) \\
> &= \sqrt{\pi}/2 \\
> &\approx 0.886.
> \end{aligned}$$

# 7 Distribution functions in R

R names its [function](https://morrison-lab.github.io/mcs/chapters/functions.html#def-function)s by a prefix that says what the function computes, followed by a short name for the [family](https://morrison-lab.github.io/mcs/chapters/subsets.html#def-indexed-family) ([Table 4](#tbl-r-prefixes) and [Table 5](#tbl-r-families)).

> **NOTE:**
>
> | Prefix | Computes | Example |
> |:---|:---|:---|
> | `d` | the [mass function](random-variables.llms.md#def-pmf) or [density](random-variables.llms.md#def-pdf) | [`dnorm()`](https://rdrr.io/r/stats/Normal.html) |
> | `p` | the [cumulative distribution function](cumulative-distributions.llms.md#def-cdf) | [`pnorm()`](https://rdrr.io/r/stats/Normal.html) |
> | `q` | the [quantile function](cumulative-distributions.llms.md#def-quantile-function) | [`qnorm()`](https://rdrr.io/r/stats/Normal.html) |
> | `r` | [random](notation.llms.md#def-random) draws | [`rnorm()`](https://rdrr.io/r/stats/Normal.html) |
>
> Table 4: Prefixes of R’s [function](https://morrison-lab.github.io/mcs/chapters/functions.html#def-function) names, with the [Gaussian](random-variables.llms.md#def-normal) family as the example.

> **NOTE:**
>
> | Family | R name | Parameters, in R’s order |
> |:---|:---|:---|
> | [Bernoulli](random-variables.llms.md#def-bernoulli) | `binom` with `size = 1` | `prob` |
> | [Binomial](#def-binomial) | `binom` | `size`, `prob` |
> | [Poisson](#def-poisson) | `pois` | `lambda` |
> | [Uniform](random-variables.llms.md#def-uniform) | `unif` | `min`, `max` |
> | [Gaussian](random-variables.llms.md#def-normal) | `norm` | `mean`, `sd` |
> | [Exponential](random-variables.llms.md#def-exponential) | `exp` | `rate` |
>
> Table 5: R names for some families in this chapter.

R has no separate [Bernoulli](random-variables.llms.md#def-bernoulli) family: use the [binomial](#def-binomial) [function](https://morrison-lab.github.io/mcs/chapters/functions.html#def-function)s with `size = 1`. The next chunk evaluates each prefix for the standard [Gaussian distribution](random-variables.llms.md#def-normal) and for a [binomial distribution](#def-binomial) with three trials ([Table 6](#tbl-r-calls)).

``` downlit
set.seed(1)
gaussian_density <- dnorm(0)
gaussian_cdf <- pnorm(1.96)
gaussian_quantile <- qnorm(0.975)
gaussian_draw <- rnorm(1)
binomial_mass <- dbinom(2, size = 3, prob = 1 / 2)
binomial_cdf <- pbinom(2, size = 3, prob = 1 / 2)
binomial_quantile <- qbinom(0.5, size = 3, prob = 1 / 2)
binomial_draw <- rbinom(1, size = 3, prob = 1 / 2)

call_text <- c(
  "dnorm(0)",
  "pnorm(1.96)",
  "qnorm(0.975)",
  "rnorm(1)",
  "dbinom(2, size = 3, prob = 1 / 2)",
  "pbinom(2, size = 3, prob = 1 / 2)",
  "qbinom(0.5, size = 3, prob = 1 / 2)",
  "rbinom(1, size = 3, prob = 1 / 2)"
)

call_values <- c(
  gaussian_density,
  gaussian_cdf,
  gaussian_quantile,
  gaussian_draw,
  binomial_mass,
  binomial_cdf,
  binomial_quantile,
  binomial_draw
)

calls <- dplyr::tibble(call = call_text, value = call_values)

knitr::kable(calls, digits = 4)
```

> **NOTE:**
>
> | call                                |   value |
> |:------------------------------------|--------:|
> | dnorm(0)                            |  0.3989 |
> | pnorm(1.96)                         |  0.9750 |
> | qnorm(0.975)                        |  1.9600 |
> | rnorm(1)                            | -0.6265 |
> | dbinom(2, size = 3, prob = 1 / 2)   |  0.3750 |
> | pbinom(2, size = 3, prob = 1 / 2)   |  0.8750 |
> | qbinom(0.5, size = 3, prob = 1 / 2) |  1.0000 |
> | rbinom(1, size = 3, prob = 1 / 2)   |  2.0000 |
>
> Table 6: The four prefixes applied to two families

The value of `dbinom(2, size = 3, prob = 1 / 2)` is $3/8 = 0.375$, which matches the [two heads in three flips](#exm-binomial-pmf) example.

# Definitions on this page

- [Definition 1 (Binomial distribution)](#def-binomial)
- [Definition 2 (Poisson distribution)](#def-poisson)
- [Definition 3 (Exposure magnitude)](#def-exposure)
- [Definition 4 (Event rate)](#def-event-rate)
- [Definition 5 (Offset)](#def-offset)
- [Definition 6 (Laplace distribution)](#def-laplace)
- [Definition 7 (Gamma distribution)](#def-gamma)
- [Definition 8 (Weibull distribution)](#def-weibull)

# References

\[1\]

Wikipedia contributors, “Binomial distribution — Wikipedia, the free encyclopedia.” 2026. Available: <https://en.wikipedia.org/wiki/Binomial_distribution>

\[2\]

G. Casella and R. Berger, *Statistical inference*, 2nd ed. Cengage Learning, 2002. Available: <https://www.cengage.com/c/statistical-inference-2e-casella-berger/9780534243128/>

\[3\]

Wikipedia contributors, “Poisson distribution — Wikipedia, the free encyclopedia.” 2026. Available: <https://en.wikipedia.org/wiki/Poisson_distribution>

\[4\]

Wiktionary contributors, “Poisson distribution — Wiktionary, the free dictionary.” 2026. Available: <https://en.wiktionary.org/wiki/Poisson_distribution>

\[5\]

Wikipedia contributors, “Laplace distribution — Wikipedia, the free encyclopedia.” 2026. Available: <https://en.wikipedia.org/wiki/Laplace_distribution>

\[6\]

Wikipedia contributors, “Gamma distribution — Wikipedia, the free encyclopedia.” 2026. Available: <https://en.wikipedia.org/wiki/Gamma_distribution>

\[7\]

Wiktionary contributors, “Gamma distribution — Wiktionary, the free dictionary.” 2026. Available: <https://en.wiktionary.org/wiki/gamma_distribution>

\[8\]

Wikipedia contributors, “Weibull distribution — Wikipedia, the free encyclopedia.” 2026. Available: <https://en.wikipedia.org/wiki/Weibull_distribution>

Back to top
