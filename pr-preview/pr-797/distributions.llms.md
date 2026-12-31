# Key distributions

Code

- [Show All Code](javascript:void(0))

- [Hide All Code](javascript:void(0))

- 

  ------------------------------------------------------------------------

- [View Source](javascript:void(0))

Published

Last modified: 2026-12-31 10:59:24 (PST)

> **NOTE:**
>
> *Remark*. Some distributions are typically used for outcome models ([Table 1](#tbl-outcome-distns)); other distributions are typically used for test statistics ([Table 2](#tbl-test-stat-distns)).

> **NOTE:**
>
> | Distribution | Uses |
> |----|----|
> | [Bernoulli](random-variables.llms.md#def-bernoulli) | Binary outcomes |
> | [Binomial](#def-binomial) | Sums of Bernoulli outcomes |
> | Poisson | Unbounded count outcomes |
> | Geometric | Counts of non-events before an event occurs |
> | Negative binomial | Mixtures of Poisson distributions, counts of non-events until a given number of events occurs |
> | [Normal (Gaussian)](random-variables.llms.md#def-normal) | Continuous outcomes without a more specific distribution |
> | [Multivariate normal](multivariate-gaussian.llms.md) | Vectors of continuous outcomes |
> | [Mixtures](#sec-mixture) | Outcomes from a [population](https://morrison-lab.github.io/sds/exploratory-descriptive.html#def-population) of unobserved [subpopulation](https://morrison-lab.github.io/sds/exploratory-descriptive.html#def-subpopulation)s |
> | [Exponential](random-variables.llms.md#def-exponential) | Time to event outcomes |
> | [Gamma](#def-gamma) | Time to event outcomes |
> | Weibull | Time to event outcomes |
> | Log-normal | Time to event outcomes |
>
> Table 1: Distributions typically used for outcome models

> **NOTE:**
>
> | Distribution | Uses |
> |----|----|
> | $\chi^2$ | Regression comparisons (asymptotic), contingency table independence tests, goodness-of-fit tests |
> | $F$ | Gaussian model comparisons (exact) |
> | $Z$ (standard normal) | Proportions, means, regression coefficients (asymptotic) |
> | $t$ (Student’s) | Means, regression coefficients in Gaussian outcome models (exact) |
>
> Table 2: Distributions typically used for test statistics

# 1 The Bernoulli distribution

> **NOTE:**
>
> **Example 1 (A coin flip)** The [Bernoulli distribution](random-variables.llms.md#def-bernoulli) describes a binary outcome. The indicator of heads on one flip of a fair coin is $\operatorname{Ber}(1/2)$. By the [expectation of the Bernoulli distribution](expectation.llms.md#thm-bernoulli-mean), $X \sim \operatorname{Ber}(\pi)$ has mean $\pi$, and by the [variance of a Bernoulli random variable](variance-covariance.llms.md#exm-variance-bernoulli), it has variance $\pi(1 - \pi)$.

# 2 The binomial distribution

> **NOTE:**
>
> **Definition 1 (Binomial distribution)** A [discrete](random-variables.llms.md#def-discrete-rv) random variable $X$ has the **binomial [distribution](random-variables.llms.md#def-distribution)** with number of trials $n \in {\mathopen{}\left\{1, 2, \dots\right\}\mathclose{}}$ and event probability $\pi\in [0, 1]$, written $X \sim {\operatorname{Bin}\mathopen{}\left(n, \pi\right)\mathclose{}}$ [\[1\]](#ref-wikipedia_binomial_distribution), if:
>
> $$\mathbb{P}(X = x) \stackrel{\text{def}}{=}\binom{n}{x} \pi^x (1 - \pi)^{n - x},
> \quad x \in {\mathopen{}\left\{0, 1, \dots, n\right\}\mathclose{}}
> \tag{1}$$
>
> where $\binom{n}{x} = \frac{n!}{x!\,(n - x)!}$ is the number of ways to choose $x$ of the $n$ trials.

> **NOTE:**
>
> *Remark*. Casella and Berger [\[2, Sec. 3.2\]](#ref-CaseBerg01) defines the binomial distribution the same way. With $n = 1$, [Equation 1](#eq-binom-pmf) is the [Bernoulli PMF](random-variables.llms.md#def-bernoulli): ${\operatorname{Bin}\mathopen{}\left(1, \pi\right)\mathclose{}}$ and $\operatorname{Ber}(\pi)$ are the same distribution.

> **NOTE:**
>
> **Example 2 (Two heads in three flips)** Let $X \sim {\operatorname{Bin}\mathopen{}\left(3, 1/2\right)\mathclose{}}$ be the number of heads in three flips of a fair coin. By [Equation 1](#eq-binom-pmf):
>
> $$\begin{aligned}
> \mathbb{P}(X = 2)
> &= \binom{3}{2} \mathopen{}\left(\frac{1}{2}\right)\mathclose{}^2 \mathopen{}\left(1 - \frac{1}{2}\right)\mathclose{}^{3 - 2}
> && \text{(binomial PMF with } n = 3,\ \pi= 1/2,\ x = 2 \text{)} \\
> &= \frac{3!}{2!\,1!} \mathopen{}\left(\frac{1}{2}\right)\mathclose{}^2 \mathopen{}\left(\frac{1}{2}\right)\mathclose{}^1
> && \text{(definition of } \tbinom{3}{2} \text{; } 1 - 1/2 = 1/2 \text{)} \\
> &= 3 \cdot\frac{1}{4} \cdot\frac{1}{2}
> && \text{(evaluate the factorials and powers)} \\
> &= \frac{3}{8}
> && \text{(multiply)}
> \end{aligned}$$
>
> The three outcomes with two heads are $HHT$, $HTH$, and $THH$, each with probability $1/8$.

> **NOTE:**
>
> **Example 3 (Draws without replacement are not binomial)** An urn holds two red balls and two blue balls. Draw two balls without replacement, and let $X$ be the number of red balls drawn. Each draw is red with probability $1/2$, but $X \not\sim {\operatorname{Bin}\mathopen{}\left(2, 1/2\right)\mathclose{}}$, because the draws are not [independent](independence.llms.md#def-indpt):
>
> $$\begin{aligned}
> \mathbb{P}(X = 2)
> &= \mathbb{P}(\text{first red}) \cdot\mathbb{P}(\text{second red} \mid \text{first red})
> && \text{(multiplication rule)} \\
> &= \frac{2}{4} \cdot\frac{1}{3}
> && \text{(one red ball is left among three)} \\
> &= \frac{1}{6}
> && \text{(multiply)}
> \end{aligned}$$
>
> whereas, by [Equation 1](#eq-binom-pmf), a ${\operatorname{Bin}\mathopen{}\left(2, 1/2\right)\mathclose{}}$ random variable has
>
> $$\begin{aligned}
> \mathbb{P}(X = 2)
> &= \binom{2}{2} \mathopen{}\left(\frac{1}{2}\right)\mathclose{}^2 \mathopen{}\left(\frac{1}{2}\right)\mathclose{}^0
> && \text{(binomial PMF with } n = 2,\ \pi= 1/2,\ x = 2 \text{)} \\
> &= \frac{1}{4}
> && \text{(evaluate)}
> \end{aligned}$$

> **NOTE:**
>
> **Theorem 1 (A sum of IID Bernoulli variables is binomial)** If $X_1, \ldots, X_n$ are [IID](independence.llms.md#def-iid) $\operatorname{Ber}(\pi)$ random variables, then their sum $S = \sum_{i=1}^nX_i$ has the ${\operatorname{Bin}\mathopen{}\left(n, \pi\right)\mathclose{}}$ distribution.

> **NOTE:**
>
> *Proof*. Each $X_i$ is $0$ or $1$, so $S$ takes values in ${\mathopen{}\left\{0, 1, \dots, n\right\}\mathclose{}}$. Let $x \in {\mathopen{}\left\{0, 1, \dots, n\right\}\mathclose{}}$ be a value of $S$, and let $A_x$ be the set of sequences $(s_1, \ldots, s_n) \in {\mathopen{}\left\{0, 1\right\}\mathclose{}}^n$ with exactly $x$ ones. The event ${\mathopen{}\left\{S = x\right\}\mathclose{}}$ is the disjoint union of the events ${\mathopen{}\left\{X_1 = s_1, \ldots, X_n = s_n\right\}\mathclose{}}$ over $(s_1, \ldots, s_n) \in A_x$. For one such sequence:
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
> && \text{(} \textstyle\sum_{i=1}^ns_i = x \text{ for a sequence in } A_x \text{)}
> \end{aligned}$$
>
> Choosing which $x$ of the $n$ positions hold the ones determines the sequence, so $A_x$ has $\binom{n}{x}$ elements. Therefore:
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
> **Example 4 (Counting treatment responders)** Suppose five patients each respond to a treatment with probability $0.2$, independently of one another, and let $X_i = 1$ if patient $i$ responds and $X_i = 0$ otherwise. By [Theorem 1](#thm-binomial-sum-bernoulli), the number of responders $S = \sum_{i=1}^5 X_i$ is ${\operatorname{Bin}\mathopen{}\left(5, 0.2\right)\mathclose{}}$, so the probability that nobody responds is:
>
> $$\begin{aligned}
> \mathbb{P}(S = 0)
> &= \binom{5}{0} (0.2)^0 (1 - 0.2)^{5 - 0}
> && \text{(binomial PMF with } n = 5,\ \pi= 0.2,\ x = 0 \text{)} \\
> &= 1 \cdot 1 \cdot(0.8)^5
> && \text{(} \tbinom{5}{0} = 1 \text{ and } (0.2)^0 = 1 \text{)} \\
> &= 0.32768
> && \text{(evaluate the power)}
> \end{aligned}$$

> **NOTE:**
>
> **Theorem 2 (Mean and variance of the binomial distribution)** If $X \sim {\operatorname{Bin}\mathopen{}\left(n, \pi\right)\mathclose{}}$, then:
>
> - ${\mathbb{E}\mathopen{}\left[X\right]\mathclose{}} = n\pi$
> - ${\operatorname{Var}\mathopen{}\left(X\right)\mathclose{}} = n\pi(1 - \pi)$

> **NOTE:**
>
> *Proof*. The mean and variance of $X$ depend only on its distribution, so by [Theorem 1](#thm-binomial-sum-bernoulli) we can compute them for $S = \sum_{i=1}^nX_i$, where $X_1, \ldots, X_n$ are IID $\operatorname{Ber}(\pi)$. For the mean, apply [linearity of expectation](expectation.llms.md#thm-linearity-expectation) $n - 1$ times, then the [Bernoulli mean](expectation.llms.md#thm-bernoulli-mean):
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
> $$\mathbb{P}(Y = y) \stackrel{\text{def}}{=}\frac{\mu^{y} \text{e}^{-\mu}}{y!} \, \text{1}_{y \in {\mathbb{Z}_{\geq 0}}}, \quad y \in \mathbb{R} \tag{2}$$
>
> where ${\mathbb{Z}_{\geq 0}}= {\mathopen{}\left\{0, 1, 2, \dots\right\}\mathclose{}}$ is the [set](https://morrison-lab.github.io/mcs/chapters/sets.html#def-set) of [non-negative integers](https://morrison-lab.github.io/mcs/chapters/sets.html#def-nonnegative-integers). The [indicator](https://morrison-lab.github.io/mds/indicator-functions.html#def-indicator-function) makes the mass $0$ outside ${\mathbb{Z}_{\geq 0}}$, where $y!$ is undefined.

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
> **Exercise 1** What is the range of possible values for a Poisson distribution?

> **NOTE:**
>
> *Solution 1*. $$\begin{aligned}
> \mathcal{R}(Y)
> &= {\mathopen{}\left\{0, 1, 2, \dots\right\}\mathclose{}} \\
> &= {\mathbb{Z}_{\geq 0}}
> \end{aligned}
> \tag{3}$$

> **NOTE:**
>
> **Theorem 3 (CDF of Poisson distribution)** If $Y \sim \operatorname{Pois}(\mu)$, then for every real number $y$:
>
> $$\mathbb{P}(Y \le y) = e^{-\mu} \sum_{j=0}^{\mathopen{}\left\lfloor y\right\rfloor\mathclose{}}\frac{\mu^j}{j!} \tag{4}$$

> **NOTE:**
>
> *Proof*. For $y < 0$, both sides are $0$ (the sum is empty). For any $y \ge 0$, the event $\{Y \le y\}$ is the disjoint union of events $\{Y = j\}$ for all non-negative integers $j \le \mathopen{}\left\lfloor y\right\rfloor\mathclose{}$. Applying the Poisson PMF ([Equation 2](#eq-pois-pmf)) and factoring out the common term $e^{-\mu}$:
>
> $$\begin{aligned}
> \mathbb{P}(Y \le y)
> &= \sum_{j=0}^{\mathopen{}\left\lfloor y\right\rfloor\mathclose{}} \mathbb{P}(Y = j) && (\text{disjoint union of events } Y = j) \\
> &= \sum_{j=0}^{\mathopen{}\left\lfloor y\right\rfloor\mathclose{}} \frac{\mu^j e^{-\mu}}{j!} && (\text{definition of Poisson PMF}) \\
> &= e^{-\mu} \sum_{j=0}^{\mathopen{}\left\lfloor y\right\rfloor\mathclose{}} \frac{\mu^j}{j!} && (\text{factoring out } e^{-\mu} \text{ constant wrt } j)
> \end{aligned}$$

> **NOTE:**
>
> **Example 7 (Computing Poisson cumulative probabilities)** For a Poisson random variable $X \sim \operatorname{Pois}(\mu= 2)$, the probability of observing at most 2 events is computed as:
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
> \tag{5}$$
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
> \tag{6}$$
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
> \tag{7}$$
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
> **Theorem 4 (Mean and variance of the Poisson distribution)** If $X \sim \operatorname{Pois}(\mu)$, then:
>
> - $\mathbb{E}[X] = \mu$
> - $\operatorname{Var}(X) = \mu$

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
> **Variance.** The same steps, canceling two factors instead of one, give ${\mathbb{E}\mathopen{}\left[X(X-1)\right]\mathclose{}}$:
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
> **Theorem 5 (Ratio of consecutive Poisson probabilities, and the mode)** If $X \sim \operatorname{Pois}(\mu)$, then:
>
> - $\mathbb{P}(X=x) = \frac{\mu}{x} \mathbb{P}(X = x-1)$ for $x \in {\mathopen{}\left\{1, 2, \dots\right\}\mathclose{}}$
> - For $x \in {\mathopen{}\left\{1, 2, \dots\right\}\mathclose{}}$ with $x < \mu$, $\mathbb{P}(X=x) > \mathbb{P}(X = x-1)$
> - For $x = \mu$ (possible only when $\mu$ is an integer), $\mathbb{P}(X=x) = \mathbb{P}(X = x-1)$
> - For $x \in {\mathopen{}\left\{1, 2, \dots\right\}\mathclose{}}$ with $x > \mu$, $\mathbb{P}(X=x) < \mathbb{P}(X = x-1)$
> - If $\mu$ is not an integer, $\arg \max_{x} \mathbb{P}(X=x) = \mathopen{}\left\lfloor\mu\right\rfloor\mathclose{}$; if $\mu$ is an integer, the maximum is attained at both $x = \mu- 1$ and $x = \mu$

> **NOTE:**
>
> *Proof*. **Ratio of consecutive probabilities.** For $x \in {\mathopen{}\left\{1, 2, \dots\right\}\mathclose{}}$:
>
> $$\begin{aligned}
> \frac{\mathbb{P}(X = x)}{\mathbb{P}(X = x - 1)}
> &= \frac{\mu^x e^{-\mu} / x!}{\mu^{x-1} e^{-\mu} / (x-1)!} && (\text{substitute Poisson PMF}) \\
> &= \frac{\mu}{x} && (\text{cancel } \mu^{x-1} e^{-\mu} \text{ and } (x-1)!)
> \end{aligned}$$
>
> This ratio is greater than, equal to, or less than 1 as $x$ is less than, equal to, or greater than $\mu$, which gives the three comparisons. So $\mathbb{P}(X = x)$ increases while $x < \mu$ and decreases once $x > \mu$. If $\mu$ is not an integer, the last increase is at $x = \mathopen{}\left\lfloor\mu\right\rfloor\mathclose{}$, which is therefore the unique mode. If $\mu$ is an integer, $\mathbb{P}(X = \mu) = \mathbb{P}(X = \mu- 1)$, and both are modes.

> **NOTE:**
>
> **Example 9 (Mode of a Poisson distribution)** For $X \sim \operatorname{Pois}(2.5)$, $\mathbb{P}(X = 2) = \frac{2.5}{2}\mathbb{P}(X = 1) > \mathbb{P}(X = 1)$ and $\mathbb{P}(X = 3) = \frac{2.5}{3}\mathbb{P}(X = 2) < \mathbb{P}(X = 2)$, so the mode is $\mathopen{}\left\lfloor 2.5\right\rfloor\mathclose{} = 2$. For $X \sim \operatorname{Pois}(2)$, $\mathbb{P}(X = 2) = \frac{2}{2}\mathbb{P}(X = 1)$, so $1$ and $2$ are both modes, each with probability $2 e^{-2} \approx 0.271$.

> **NOTE:**
>
> **Definition 3 (Exposure magnitude)**
>
> For many count outcomes, there is some sense of an **exposure magnitude**, such as population size or duration of observation, which multiplicatively rescales the [expected](expectation.llms.md#def-expectation) (mean) count. For a count $Y$ with exposure magnitude $t$, the expected count is $t$ times a factor ${\lambda}$ that does not depend on $t$:
>
> $${\mathbb{E}\mathopen{}\left[Y\right]\mathclose{}} = {\lambda}\, t.
> \tag{8}$$

> **NOTE:**
>
> **Exercise 5** What are some examples of exposure magnitudes?

> **NOTE:**
>
> *Solution*.
>
> > **NOTE:**
> >
> > | outcome            | exposure units                              |
> > |--------------------|---------------------------------------------|
> > | disease incidence  | number of individuals exposed; time at risk |
> > | car accidents      | miles driven                                |
> > | worksite accidents | person-hours worked                         |
> > | population size    | size of habitat                             |
> >
> > Table 3: Examples of exposure units

> **NOTE:**
>
> *Remark*. Exposure units are similar to the number of trials in a binomial distribution, but **in non-binomial count outcomes, there can be more than one event per unit of exposure**.
>
> We can use $t$ to represent continuous-valued exposures/observation durations, and $n$ to represent discrete-valued exposures.

> **NOTE:**
>
> **Definition 4 (Event rate)** For a count $Y$ observed over a fixed, known [exposure magnitude](#def-exposure) $t > 0$, the **event rate**, denoted ${\lambda}$, is the mean of $Y$ divided by the exposure magnitude:
>
> $${\lambda}\stackrel{\text{def}}{=}\frac{{\mathbb{E}\mathopen{}\left[Y\right]\mathclose{}}}{t} \tag{9}$$

> **NOTE:**
>
> *Remark*. The event rate is a transformation of the mean: it removes the exposure magnitude from the mean, so counts observed over different exposures can be compared on one scale. Regression models for counts use the same decomposition, with the rate depending on covariates and the exposure magnitude known (see [rme’s count-regression chapter](https://morrison-lab.github.io/rme/chapters/count-regression.html)).

> **NOTE:**
>
> **Theorem 6 (Transformation function from event rate to mean)** If a count $Y$ is observed over exposure magnitude $t > 0$ with event rate ${\lambda}$, then its mean $\mu\stackrel{\text{def}}{=}{\mathbb{E}\mathopen{}\left[Y\right]\mathclose{}}$ is:
>
> $$\mu= {\lambda}\cdot t \tag{10}$$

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
> **Example 10 (Calculating expected counts from event rates)** Suppose a city records a disease event rate of ${\lambda}= 0.05$ cases per person-year. For a [subpopulation](https://morrison-lab.github.io/sds/exploratory-descriptive.html#def-subpopulation) with an [exposure magnitude](#def-exposure) of $t = 100$ [person-years](https://morrison-lab.github.io/mds/algebra-sums.html#def-person-years), the expected count of cases is, by [Theorem 6](#thm-mean-vs-event-rate):
>
> $$\begin{aligned}
> \mu&= {\lambda}\cdot t && (\text{transformation from event rate to mean}) \\
> &= 0.05 \times 100 && (\text{substitute } {\lambda}= 0.05 \text{ and } t = 100) \\
> &= 5 \text{ cases} && (\text{evaluate expected count})
> \end{aligned}$$

> **NOTE:**
>
> **Theorem 7 (No exposure means no expected events)** For each exposure magnitude $t \ge 0$, let $Y_t$ be the count observed over exposure $t$. If the mean count is proportional to the exposure magnitude, ${\mathbb{E}\mathopen{}\left[Y_t\right]\mathclose{}} = {\lambda}\cdot t$ for all $t \ge 0$ with one finite rate ${\lambda}$, then there are no expected events without exposure:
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
> *Remark*. The hypothesis carries the content here. [Definition 4](#def-event-rate) alone cannot give ${\mathbb{E}\mathopen{}\left[Y_0\right]\mathclose{}} = 0$, since ${\lambda}= {\mathbb{E}\mathopen{}\left[Y\right]\mathclose{}}/t$ is undefined at $t = 0$; the result holds for a model that assumes one rate ${\lambda}$ shared across exposure magnitudes, including $t = 0$.

> **NOTE:**
>
> **Example 11 (Zero exposure time)** If a subject is observed for $t = 0$ person-years, no follow-up time has elapsed, so under a constant-rate model the expected number of incident events is ${\mathbb{E}\mathopen{}\left[Y_0\right]\mathclose{}} = 0$.

> **IMPORTANT:**
>
> A mean proportional to exposure, ${\mathbb{E}\mathopen{}\left[Y_t\right]\mathclose{}} = {\lambda}t$, has no term that stays nonzero at $t = 0$: a model of this form says that with no exposure, no events are expected. A mean with an added constant, such as ${\mathbb{E}\mathopen{}\left[Y_t\right]\mathclose{}} = c + {\lambda}t$ with $c > 0$, would expect $c$ events even with no exposure. Regression models for counts keep the proportional form when they add covariates (see [rme’s count-regression chapter](https://morrison-lab.github.io/rme/chapters/count-regression.html)).

> **NOTE:**
>
> **Theorem 8 (Exposure is additive on the log scale)** If $\mu= {\lambda}\cdot t$ with ${\lambda}> 0$ and $t > 0$, then:
>
> $$\log{\mu} = \log{{\lambda}} + \log{t}$$

> **NOTE:**
>
> *Proof*. $$\begin{aligned}
> \log{\mu}
> &= \log({\lambda}\cdot t) && (\text{substitute } \mu= {\lambda}\cdot t) \\
> &= \log{{\lambda}} + \log{t} && (\text{logarithm product rule})
> \end{aligned}$$

> **NOTE:**
>
> **Example 12 (Log-linear representation of expected counts)** If a clinic sees an event rate of ${\lambda}= 0.02$ events/day and $t = 30$ days of observation:
>
> $$\begin{aligned}
> \log{\mu}
> &= \log(0.02) + \log(30) && (\text{apply log-scale formula}) \\
> &= -3.912 + 3.401 && (\text{evaluate natural logarithms}) \\
> &= -0.511 && (\text{sum terms})
> \end{aligned}$$
>
> Exponentiating yields $\mu= {\operatorname{exp}\mathopen{}\left\{-0.511\right\}\mathclose{}} \approx 0.60$ expected events.

> **NOTE:**
>
> **Definition 5 (Offset)** In a model whose linear component contains a term with no unknown coefficient, that term is called an **offset**: it shifts the linear component by a known amount. In a count model with exposure magnitude $t$, the offset is the known term $\log{t}$ in the log-scale decomposition of the [mean](expectation.llms.md#def-expectation) ([8](#thm-exposure-log-scale)),
>
> $$\log{\mu} = \log{{\lambda}} + \log{t}.$$

> **NOTE:**
>
> *Remark*. The offset needs no covariates: with a single exposure $t$ and an unknown rate ${\lambda}$, $\log{t}$ is already an offset. Regression models for counts keep the same term and add covariate terms beside it (see [rme’s count-regression chapter](https://morrison-lab.github.io/rme/chapters/count-regression.html)).

> **NOTE:**
>
> **Example 13 (The offset for a clinic’s event count)** In [Example 12](#exm-exposure-log-scale), the clinic was observed for $t = 30$ days, so the offset is $\log{30} \approx 3.401$. Only $\log{{\lambda}}$ is unknown before the data are seen; the offset is fixed by the length of observation. A clinic observed for $t = 60$ days has offset $\log{60} \approx 4.094$, which raises $\log{\mu}$ by $\log{2} \approx 0.693$ at the same event rate.

> **NOTE:**
>
> **Theorem 9 (Sum of independent Poisson random variables)** If $X$ and $Y$ are [independent](independence.llms.md#def-indpt) Poisson random variables with means $\mu_X$ and $\mu_Y$, their sum, $Z=X+Y$, is also a Poisson random variable, with mean $\mu_Z = \mu_X + \mu_Y$.

> **NOTE:**
>
> *Proof*. The event $\{Z = z\}$ is the disjoint union of the events $\{X = k, Y = z - k\}$ for $k = 0, 1, \ldots, z$ (since $X$ and $Y$ are non-negative integers), so:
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
> This probability expression matches the PMF of a $\operatorname{Pois}(\mu_X + \mu_Y)$ random variable (see also <https://web.stanford.edu/class/archive/cs/cs109/cs109.1206/lectureNotes/LN12_independent_rvs.pdf>, Example 3).

> **NOTE:**
>
> **Example 14 (Aggregating independent region counts)** Suppose Region A records $X \sim \operatorname{Pois}(\mu_X = 12)$ cases and Region B records $Y \sim \operatorname{Pois}(\mu_Y = 18)$ cases independently. By [Theorem 9](#thm-sum-pois), the combined total count $Z = X + Y$ follows a Poisson distribution:
>
> $$\begin{aligned}
> Z &\sim \operatorname{Pois}(\mu_X + \mu_Y) && (\text{sum of independent Poissons}) \\
> &= \operatorname{Pois}(12 + 18) && (\text{substitute region means}) \\
> &= \operatorname{Pois}(30) && (\text{evaluate sum})
> \end{aligned}$$

# 4 The Negative-Binomial distribution

> **NOTE:**
>
> **Definition 6 (Negative binomial distribution)** A [random variable](random-variables.llms.md#def-random-variable) $Y$ has the **negative binomial [distribution](random-variables.llms.md#def-distribution)** with mean $\mu> 0$ and overdispersion parameter $\rho> 0$, written $Y \sim \operatorname{NegBin}(\mu, \rho)$ [\[5\]](#ref-wikipedia_negative_binomial_distribution), if, for $y \in {\mathopen{}\left\{0, 1, 2, \dots\right\}\mathclose{}}$:
>
> $$\mathbb{P}(Y=y)
> \stackrel{\text{def}}{=}\frac{\mu^y}{y!}
> \cdot \frac{\Gamma(\rho+ y)}{\Gamma(\rho) \cdot (\rho+ \mu)^y}
> \cdot \mathopen{}\left(1+\frac{\mu}{\rho}\right)\mathclose{}^{-\rho}$$
>
> where $\Gamma$ is the [gamma function](https://morrison-lab.github.io/mds/calculus-ftc.html#def-gamma-function), which satisfies $\Gamma(x) = (x-1)!$ for positive integers $x$.

> **NOTE:**
>
> **Theorem 10 (The negative binomial converges to the Poisson)** Let the population [mean](expectation.llms.md#def-expectation) be $\mu> 0$, and let $Y_\rho\sim \operatorname{NegBin}(\mu, \rho)$. Then for each $y \in {\mathopen{}\left\{0, 1, 2, \dots\right\}\mathclose{}}$, as $\rho\rightarrow \infty$, the negative binomial PMF converges to the [Poisson](#def-poisson) PMF ([Equation 2](#eq-pois-pmf)):
>
> $$\lim_{\rho\rightarrow \infty} \mathbb{P}(Y_\rho= y) = \frac{\mu^{y} e^{-\mu}}{y!}$$

> **NOTE:**
>
> *Proof*. Choose a value $y$ of $Y_\rho$. In [Definition 6](#def-nb), the first factor $\mu^y / y!$ does not depend on $\rho$. For the second factor, $\Gamma(\rho+ y) = \Gamma(\rho) \prod_{k=0}^{y-1} (\rho+ k)$, by applying $\Gamma(x + 1) = x\,\Gamma(x)$ $y$ times (for $y = 0$, the product is empty and equals 1), so:
>
> $$\begin{aligned}
> \frac{\Gamma(\rho+ y)}{\Gamma(\rho) \cdot (\rho+ \mu)^y}
> &= \frac{\Gamma(\rho) \prod_{k=0}^{y-1} (\rho+ k)}{\Gamma(\rho) \cdot (\rho+ \mu)^y}
> && (\Gamma(x + 1) = x\,\Gamma(x) \text{, applied } y \text{ times}) \\
> &= \prod_{k=0}^{y-1} \frac{\rho+ k}{\rho+ \mu}
> && (\text{cancel } \Gamma(\rho) \text{; one factor of } \rho+ \mu\text{ per } k) \\
> &= \prod_{k=0}^{y-1} \frac{1 + k/\rho}{1 + \mu/\rho}
> && (\text{divide each numerator and denominator by } \rho) \\
> &\rightarrow \prod_{k=0}^{y-1} \frac{1 + 0}{1 + 0}
> && (k/\rho\rightarrow 0 \text{ and } \mu/\rho\rightarrow 0 \text{; finitely many factors}) \\
> &= 1
> && (\text{simplify})
> \end{aligned}$$
>
> For the third factor, write $x \stackrel{\text{def}}{=}\mu/\rho$, so $x \rightarrow 0$ as $\rho\rightarrow \infty$, and $\rho= \mu/x$:
>
> $$\begin{aligned}
> \log\mathopen{}\left(\mathopen{}\left(1 + \frac{\mu}{\rho}\right)\mathclose{}^{-\rho}\right)\mathclose{}
> &= -\rho\log\mathopen{}\left(1 + \frac{\mu}{\rho}\right)\mathclose{}
> && (\text{log of a power}) \\
> &= -\mu\cdot \frac{\log(1 + x)}{x}
> && (\text{substitute } \rho= \mu/x) \\
> &\rightarrow -\mu\cdot 1
> && (\textstyle\lim_{x \rightarrow 0} \log(1 + x)/x = 1 \text{, the derivative of } \log(1 + x) \text{ at } x = 0) \\
> &= -\mu
> && (\text{simplify})
> \end{aligned}$$
>
> so, since the exponential function is continuous, $\mathopen{}\left(1 + \mu/\rho\right)\mathclose{}^{-\rho} \rightarrow {\operatorname{exp}\mathopen{}\left\{-\mu\right\}\mathclose{}}$. Each of the three factors has a limit, so their product does too:
>
> $$\begin{aligned}
> \lim_{\rho\rightarrow \infty} \mathbb{P}(Y_\rho= y)
> &= \frac{\mu^y}{y!} \cdot 1 \cdot {\operatorname{exp}\mathopen{}\left\{-\mu\right\}\mathclose{}}
> && (\text{limit of a product of convergent factors}) \\
> &= \frac{\mu^{y} e^{-\mu}}{y!}
> && (\text{rearrange})
> \end{aligned}$$
>
> which is the $\operatorname{Pois}(\mu)$ PMF.

> **NOTE:**
>
> **Theorem 11 (Mean and variance of the negative binomial distribution)** If $Y \sim \operatorname{NegBin}(\mu, \rho)$, then:
>
> - $\mathbb{E}[Y] = \mu$
> - ${\operatorname{Var}\mathopen{}\left(Y\right)\mathclose{}} = \mu+ \frac{\mu^2}{\rho} > \mu$

> **NOTE:**
>
> *Proof*. The negative binomial distribution is a gamma mixture of Poisson distributions: if $\Lambda$ has the gamma density $g({\lambda}) = \frac{(\rho/\mu)^\rho}{\Gamma(\rho)} {\lambda}^{\rho- 1} e^{-\rho{\lambda}/\mu}$ for ${\lambda}> 0$, which has mean $\mu$ and variance $\mu^2/\rho$ [\[2\]](#ref-CaseBerg01), and $Y \mid \Lambda= {\lambda}\sim \operatorname{Pois}({\lambda})$, then $Y \sim \operatorname{NegBin}(\mu, \rho)$. To check this, integrate the joint density over ${\lambda}$:
>
> $$\begin{aligned}
> \mathbb{P}(Y = y)
> &= \int_0^\infty \frac{{\lambda}^y e^{-{\lambda}}}{y!} \cdot\frac{(\rho/\mu)^\rho}{\Gamma(\rho)} {\lambda}^{\rho- 1} e^{-\rho{\lambda}/\mu}\,d{\lambda}
> && (\text{marginalize over } \Lambda) \\
> &= \frac{(\rho/\mu)^\rho}{y!\,\Gamma(\rho)} \int_0^\infty {\lambda}^{y + \rho- 1} e^{-{\lambda}(1 + \rho/\mu)}\,d{\lambda}
> && (\text{collect powers of } {\lambda}\text{ and exponents}) \\
> &= \frac{(\rho/\mu)^\rho}{y!\,\Gamma(\rho)} \cdot\frac{\Gamma(y + \rho)}{(1 + \rho/\mu)^{y + \rho}}
> && (\textstyle\int_0^\infty {\lambda}^{a-1} e^{-b{\lambda}}\,d{\lambda}= \Gamma(a)/b^a) \\
> &= \frac{\Gamma(y + \rho)}{y!\,\Gamma(\rho)} \mathopen{}\left(\frac{\rho}{\mu}\right)\mathclose{}^\rho\mathopen{}\left(\frac{\mu}{\mu+ \rho}\right)\mathclose{}^{y + \rho}
> && (1 + \rho/\mu= (\mu+ \rho)/\mu) \\
> &= \frac{\Gamma(y + \rho)}{y!\,\Gamma(\rho)} \mathopen{}\left(\frac{\rho}{\mu+ \rho}\right)\mathclose{}^{\rho} \mathopen{}\left(\frac{\mu}{\mu+ \rho}\right)\mathclose{}^{y}
> && (\text{combine the } \mu^\rho\text{ factors}) \\
> &= \frac{\mu^y}{y!} \cdot\frac{\Gamma(\rho+ y)}{\Gamma(\rho)\,(\rho+ \mu)^y} \cdot\mathopen{}\left(1 + \frac{\mu}{\rho}\right)\mathclose{}^{-\rho}
> && (\text{rearrange into the form of the definition})
> \end{aligned}$$
>
> Then, by the [law of iterated expectations](fubini-tonelli.llms.md#thm-lie) and the [law of total variance](variance-covariance.llms.md#thm-total-variance), using
>
> $$\begin{aligned}
> {\mathbb{E}\mathopen{}\left[Y \mid \Lambda\right]\mathclose{}} &= \operatorname{Var}(Y \mid \Lambda) \\
> &= \Lambda
> \end{aligned}$$
>
> ([Theorem 4](#thm-poisson-properties)):
>
> $$\begin{aligned}
> \mathbb{E}[Y]
> &= {\mathbb{E}\mathopen{}\left[{\mathbb{E}\mathopen{}\left[Y \mid \Lambda\right]\mathclose{}}\right]\mathclose{}}
> && (\text{law of iterated expectations}) \\
> &= {\mathbb{E}\mathopen{}\left[\Lambda\right]\mathclose{}}
> && ({\mathbb{E}\mathopen{}\left[Y \mid \Lambda\right]\mathclose{}} = \Lambda) \\
> &= \mu
> && (\text{mean of the gamma distribution}) \\
> {\operatorname{Var}\mathopen{}\left(Y\right)\mathclose{}}
> &= {\mathbb{E}\mathopen{}\left[{\operatorname{Var}\mathopen{}\left(Y \mid \Lambda\right)\mathclose{}}\right]\mathclose{}} + {\operatorname{Var}\mathopen{}\left({\mathbb{E}\mathopen{}\left[Y \mid \Lambda\right]\mathclose{}}\right)\mathclose{}}
> && (\text{law of total variance}) \\
> &= {\mathbb{E}\mathopen{}\left[\Lambda\right]\mathclose{}} + {\operatorname{Var}\mathopen{}\left(\Lambda\right)\mathclose{}}
> && ({\operatorname{Var}\mathopen{}\left(Y \mid \Lambda\right)\mathclose{}} = \Lambda\text{ and } {\mathbb{E}\mathopen{}\left[Y \mid \Lambda\right]\mathclose{}} = \Lambda) \\
> &= \mu+ \frac{\mu^2}{\rho}
> && (\text{mean and variance of the gamma distribution})
> \end{aligned}$$
>
> and $\mu^2/\rho> 0$ gives ${\operatorname{Var}\mathopen{}\left(Y\right)\mathclose{}} > \mu$.

> **NOTE:**
>
> **Example 15 (Overdispersion relative to the Poisson)** With $\mu= 4$ and $\rho= 2$,
>
> $$\begin{aligned}
> {\operatorname{Var}\mathopen{}\left(Y\right)\mathclose{}} &= 4 + 16/2 \\
> &= 12,
> \end{aligned}$$
>
> three times the variance of a $\operatorname{Pois}(4)$ count with the same mean.

# 5 The Laplace distribution

> **NOTE:**
>
> **Definition 7 (Laplace distribution)** A [random variable](random-variables.llms.md#def-random-variable) $Y$ has the **Laplace [distribution](random-variables.llms.md#def-distribution)** with location parameter $\mu\in \mathbb{R}$ and scale parameter $b > 0$, written $Y \sim {\operatorname{Laplace}\mathopen{}\left(\mu, b\right)\mathclose{}}$ [\[6\]](#ref-wikipedia_laplace_distribution), if $Y$ is continuous with [density](random-variables.llms.md#def-pdf):
>
> $$\mathbb{p}(Y=y) \stackrel{\text{def}}{=}\frac{1}{2b} \text{e}^{-\frac{\mathopen{}\left|y - \mu\right|\mathclose{}}{b}}, \quad y \in \mathbb{R} \tag{11}$$

> **NOTE:**
>
> *Remark*.
>
> The [Gaussian density](random-variables.llms.md#def-normal) has the squared [distance](https://morrison-lab.github.io/lads/linear-algebra-orthogonality.html#def-euclidean-distance) ${\mathopen{}\left(y - \mu\right)\mathclose{}}^2$ in its [exponent](https://morrison-lab.github.io/mds/algebra-basics.html#def-power-exponent). The [Laplace density](#def-laplace) has the absolute distance $\mathopen{}\left|y - \mu\right|\mathclose{}$ instead. Both densities are symmetric about $\mu$, but the Laplace density has a sharp peak at $\mu$ and decays more slowly in the tails.

> **NOTE:**
>
> **Example 16 (Laplace density values)** Let $Y \sim {\operatorname{Laplace}\mathopen{}\left(3, 2\right)\mathclose{}}$, so $\mu= 3$ and $b = 2$ ([Definition 7](#def-laplace)). At the location, $\mathopen{}\left|y - \mu\right|\mathclose{} = 0$, so the density is $\frac{1}{2b}$. At a point $y = 5$, the distance is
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
> **Theorem 12 (Mean and variance of the Laplace distribution)** If $Y \sim {\operatorname{Laplace}\mathopen{}\left(\mu, b\right)\mathclose{}}$ ([Definition 7](#def-laplace)), then
>
> $${\mathbb{E}\mathopen{}\left[Y\right]\mathclose{}} = \mu\quad \text{and} \quad {\operatorname{Var}\mathopen{}\left(Y\right)\mathclose{}} = 2b^2. \tag{12}$$

> **NOTE:**
>
> *Proof*. Write $U = Y - \mu$. By [Equation 11](#eq-laplace-pdf), $U$ has density $\frac{1}{2b}\text{e}^{-\mathopen{}\left|u\right|\mathclose{}/b}$, which is symmetric about $0$.
>
> For the [mean](expectation.llms.md#def-expectation), the [integrand](https://morrison-lab.github.io/mds/calculus-integration.html#def-integrand) $u \cdot \frac{1}{2b}\text{e}^{-\mathopen{}\left|u\right|\mathclose{}/b}$ is an [odd function](https://morrison-lab.github.io/mds/algebra-polynomials.html#def-odd-function), so its [integral](https://morrison-lab.github.io/mds/calculus-integration.html#def-riemann-integral) over $\mathbb{R}$ is $0$, by the improper-integral form of [the theorem on integrals of odd functions over symmetric intervals](https://morrison-lab.github.io/mds/calculus-ftc.html#thm-integral-odd-function). The improper-integral form applies because the integrand decays exponentially. Therefore ${\mathbb{E}\mathopen{}\left[U\right]\mathclose{}} = 0$, and
>
> $$\begin{aligned}
> {\mathbb{E}\mathopen{}\left[Y\right]\mathclose{}} &= \mu+ {\mathbb{E}\mathopen{}\left[U\right]\mathclose{}} \\
> &= \mu.
> \end{aligned}$$
>
> For the variance,
>
> $$\begin{aligned}
> {\operatorname{Var}\mathopen{}\left(Y\right)\mathclose{}} &= {\operatorname{Var}\mathopen{}\left(U\right)\mathclose{}} \\
> &= {\mathbb{E}\mathopen{}\left[U^2\right]\mathclose{}}
> \end{aligned}$$
>
> because ${\mathbb{E}\mathopen{}\left[U\right]\mathclose{}} = 0$. The integrand $u^2 \cdot \frac{1}{2b}\text{e}^{-\mathopen{}\left|u\right|\mathclose{}/b}$ is an [even function](https://morrison-lab.github.io/mds/algebra-polynomials.html#def-even-function), so
>
> $$\begin{aligned}
> {\mathbb{E}\mathopen{}\left[U^2\right]\mathclose{}}
> &= 2 \int_0^\infty u^2 \frac{1}{2b} \text{e}^{-u/b} \, du
> && \text{(even integrand)} \\
> &= \frac{1}{b} \int_0^\infty u^2 \text{e}^{-u/b} \, du
> && \text{(multiplying the constants)} \\
> &= \frac{1}{b} \mathopen{}\left(2b \int_0^\infty u \text{e}^{-u/b} \, du\right)\mathclose{}
> && \text{(integration by parts; the boundary terms are $0$)} \\
> &= \frac{1}{b} \mathopen{}\left(2b \cdot b^2\right)\mathclose{}
> && \text{(integration by parts again; the boundary terms are $0$)} \\
> &= 2b^2.
> && \text{(multiplying the constants)}
> \end{aligned}$$

> **NOTE:**
>
> **Example 17 (Laplace and normal tails with the same mean and variance)** A Laplace variable $Y \sim {\operatorname{Laplace}\mathopen{}\left(0, b\right)\mathclose{}}$ has variance $2b^2$ ([Theorem 12](#thm-laplace-moments)). Choosing $b = 1/\sqrt{2}$ gives variance $1$, the same mean and variance as a standard normal. [Figure 3](#fig-laplace-vs-normal) compares the two densities. The Laplace density is higher at the center and in the far tails, and lower in between.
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
> The probability of landing more than $3$ standard deviations from the mean shows the difference in the tails. For the Laplace distribution, $\mathbb{P}(\mathopen{}\left|Y\right|\mathclose{} > t) = \text{e}^{-t/b}$, because each tail has probability $\frac{1}{2}\text{e}^{-t/b}$ by integrating [Equation 11](#eq-laplace-pdf).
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
> The Laplace distribution puts about 5.3 times as much probability beyond $3$ standard deviations as the normal distribution does.

# 6 The gamma distribution

> **NOTE:**
>
> **Definition 8 (Gamma distribution)** A non-negative [random variable](random-variables.llms.md#def-random-variable) $T$ has the **gamma [distribution](random-variables.llms.md#def-distribution)** with shape $\alpha> 0$ and [rate](#def-event-rate) ${\lambda}> 0$, written $T \sim {\operatorname{Gam}\mathopen{}\left(\alpha, {\lambda}\right)\mathclose{}}$, if $T$ is [continuous](random-variables.llms.md#def-continuous-rv) with [density](random-variables.llms.md#def-pdf):
>
> $$f(t) \stackrel{\text{def}}{=}\begin{cases}
> \frac{{\lambda}^{\alpha}}{\Gamma(\alpha)} \, t^{\alpha- 1} \text{e}^{-{\lambda}t}, & t > 0 \\
> 0, & t \le 0
> \end{cases}$$
>
> where $\Gamma$ is the [gamma function](https://morrison-lab.github.io/mds/calculus-ftc.html#def-gamma-function).

> **NOTE:**
>
> **Example 18 (Gamma density with shape 2)** If $T \sim {\operatorname{Gam}\mathopen{}\left(2, {\lambda}\right)\mathclose{}}$, then $\Gamma(2) = 1$, so the [density](#def-gamma) is:
>
> $$f(t) = {\lambda}^2 \, t \, \text{e}^{-{\lambda}t}, \quad t > 0$$
>
> The density is $0$ at $t = 0$, rises to a peak at $t = 1/{\lambda}$, and then decays ([Figure 4](#fig-gamma-density)).
>
> Show code
>
> ``` downlit
> rates <- c(0.5, 1, 2)
> t_grid <- seq(0, 8, length.out = 400)
> rate_label <- latex2exp::TeX("$\\lambda$")
> density_label <- latex2exp::TeX("$f(t)$")
>
> gamma_densities <-
>   dplyr::tibble(rate = rates) |>
>   dplyr::reframe(.by = rate, t = t_grid) |>
>   dplyr::mutate(
>     density = dgamma(t, shape = 2, rate = rate),
>     rate = factor(rate)
>   )
>
> gamma_plot <-
>   gamma_densities |>
>   ggplot2::ggplot() +
>   ggplot2::aes(x = t, y = density, col = rate) +
>   ggplot2::geom_line() +
>   ggplot2::labs(col = rate_label, y = density_label) +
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
> **Theorem 13 (Moments of the gamma distribution)** If $T \sim {\operatorname{Gam}\mathopen{}\left(\alpha, {\lambda}\right)\mathclose{}}$, then for every [integer](https://morrison-lab.github.io/mcs/chapters/divisibility.html#def-integers) $k \ge 0$:
>
> $${\mathbb{E}\mathopen{}\left[T^k\right]\mathclose{}} = \frac{\Gamma(\alpha+ k)}{\Gamma(\alpha) \, {\lambda}^k}$$

> **NOTE:**
>
> *Proof*. The substitution below reduces the [expectation](expectation.llms.md#def-expectation) to the [gamma function](https://morrison-lab.github.io/mds/calculus-ftc.html#def-gamma-function):
>
> $$\begin{aligned}
> {\mathbb{E}\mathopen{}\left[T^k\right]\mathclose{}}
> &= \int_0^\infty t^k \, \frac{{\lambda}^{\alpha}}{\Gamma(\alpha)} \, t^{\alpha- 1} \text{e}^{-{\lambda}t} \, dt
> && (\text{expectation of a continuous random variable, with the gamma density}) \\
> &= \frac{{\lambda}^{\alpha}}{\Gamma(\alpha)} \int_0^\infty t^{\alpha+ k - 1} \text{e}^{-{\lambda}t} \, dt
> && (t^k \cdot t^{\alpha- 1} = t^{\alpha+ k - 1}) \\
> &= \frac{{\lambda}^{\alpha}}{\Gamma(\alpha)} \cdot \frac{1}{{\lambda}^{\alpha+ k}} \int_0^\infty u^{\alpha+ k - 1} \text{e}^{-u} \, du
> && (\text{substitute } u = {\lambda}t) \\
> &= \frac{{\lambda}^{\alpha}}{\Gamma(\alpha)} \cdot \frac{\Gamma(\alpha+ k)}{{\lambda}^{\alpha+ k}}
> && (\text{definition of } \Gamma) \\
> &= \frac{\Gamma(\alpha+ k)}{\Gamma(\alpha) \, {\lambda}^k}
> && ({\lambda}^{\alpha} / {\lambda}^{\alpha+ k} = {\lambda}^{-k})
> \end{aligned}
> \tag{13}$$

> **NOTE:**
>
> **Corollary 1 (Mean of the gamma distribution)** If $T \sim {\operatorname{Gam}\mathopen{}\left(\alpha, {\lambda}\right)\mathclose{}}$, then ${\mathbb{E}\mathopen{}\left[T\right]\mathclose{}} = \alpha/ {\lambda}$.

> **NOTE:**
>
> *Proof*. By [Theorem 13](#thm-gamma-moments) with $k = 1$:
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
> **Corollary 2 (Variance of the gamma distribution)** If $T \sim {\operatorname{Gam}\mathopen{}\left(\alpha, {\lambda}\right)\mathclose{}}$, then ${\operatorname{Var}\mathopen{}\left(T\right)\mathclose{}} = \alpha/ {\lambda}^2$.

> **NOTE:**
>
> *Proof*. First, the second moment, by [Theorem 13](#thm-gamma-moments) with $k = 2$:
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
> **Corollary 3 (The gamma distribution with shape 1 is the exponential)** If $T \sim {\operatorname{Gam}\mathopen{}\left(1, {\lambda}\right)\mathclose{}}$, then $T$ has the [exponential distribution](random-variables.llms.md#def-exponential) with [rate](#def-event-rate) ${\lambda}$.

> **NOTE:**
>
> *Proof*. For $t > 0$:
>
> $$\begin{aligned}
> f(t)
> &= \frac{{\lambda}^{1}}{\Gamma(1)} \, t^{1 - 1} \text{e}^{-{\lambda}t}
> && (\text{gamma density with } \alpha= 1) \\
> &= {\lambda}\, t^{0} \text{e}^{-{\lambda}t}
> && (\Gamma(1) = 1 \text{ and } 1 - 1 = 0) \\
> &= {\lambda}\text{e}^{-{\lambda}t}
> && (t^0 = 1)
> \end{aligned}$$
>
> and $f(t) = 0$ for $t \le 0$. This [density](random-variables.llms.md#def-pdf) is the [exponential density](random-variables.llms.md#def-exponential) with [rate](#def-event-rate) ${\lambda}$.

# 7 Weibull distribution

> **NOTE:**
>
> **Definition 9 (Weibull distribution)** A non-negative [random variable](random-variables.llms.md#def-random-variable) $T$ has the **Weibull [distribution](random-variables.llms.md#def-distribution)** with shape $\alpha> 0$ and rate ${\lambda}> 0$ [\[7\]](#ref-wikipedia_weibull_distribution) if its [survival function](survival-hazard.llms.md#def-surv-fn) is:
>
> $$\mathbb{S}(t) \stackrel{\text{def}}{=}\text{e}^{-{\lambda}t^\alpha}, \quad t \ge 0$$

> **NOTE:**
>
> **Theorem 14 (The Weibull hazard is a multiple of a power of time)**
>
> Let $T$ have the [Weibull distribution](#def-weibull) with shape $\alpha$ and rate ${\lambda}$. At every time $t > 0$, the [hazard](survival-hazard.llms.md#def-hazard) of $T$ is $\alpha{\lambda}$ times the [power](https://morrison-lab.github.io/mds/algebra-exponentials.html#def-real-power) $t^{\alpha-1}$, and the [density](random-variables.llms.md#def-pdf) of $T$ is the hazard times the [survival function](survival-hazard.llms.md#def-surv-fn):
>
> $$\begin{aligned}
> \mathbb{f}(t) &= \alpha{\lambda}t^{\alpha-1}\text{e}^{-{\lambda}t^\alpha} \\
> {\mathbb{h}}(t) &= \alpha{\lambda}t^{\alpha-1}
> \end{aligned}
> \tag{14}$$

> **NOTE:**
>
> *Proof*. [Theorem: The survival function is one minus the CDF](survival-hazard.llms.md#thm-survival-expressions-1) gives the [CDF](cumulative-distributions.llms.md#def-cdf) of $T$ as ${\mathbb{F}\mathopen{}\left(t\right)\mathclose{}} = 1 - \mathbb{S}(t)$, which is $0$ for $t < 0$ and $1 - \text{e}^{-{\lambda}t^\alpha}$ for $t \ge 0$. This $\mathbb{F}$ is [continuous](https://morrison-lab.github.io/mds/calculus-integration.html#def-continuous) everywhere, with a continuous derivative everywhere except possibly $t = 0$, so [its derivative is a density](cumulative-distributions.llms.md#thm-cdf-derivative-density) of $T$:
>
> $$\begin{aligned}
> \mathbb{f}&= \mathbb{F}' \\
> &= -\mathbb{S}'
> \end{aligned}
> \tag{15}$$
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
> \tag{16}$$

> **NOTE:**
>
> **Theorem 15 (Weibull mean)** If $T$ has the Weibull distribution with shape $\alpha$ and rate ${\lambda}$, then:
>
> $${\mathbb{E}\mathopen{}\left[T\right]\mathclose{}} = \Gamma(1+1/\alpha)\cdot {\lambda}^{-1/\alpha}$$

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
> \end{aligned}$$

> **NOTE:**
>
> **Corollary 4 (The Weibull with shape 1 is the exponential)**
>
> If $T$ has the [Weibull distribution](#def-weibull) with shape $\alpha= 1$ and rate ${\lambda}$, then $T$ has the [exponential distribution with rate](random-variables.llms.md#def-exponential) ${\lambda}$, whose [density](random-variables.llms.md#def-pdf) at $t \ge 0$ is:
>
> $$\mathbb{f}(t) = {\lambda}\text{e}^{-{\lambda}t} \tag{17}$$

> **NOTE:**
>
> *Proof*. [Theorem 14](#thm-weibull) with $\alpha= 1$ gives the [density](random-variables.llms.md#def-pdf) $\mathbb{f}$ of $T$ at every $t > 0$:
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
> \tag{18}$$
>
> For $t < 0$, the density is $\mathbb{f}(t) = 0$, because $T$ is non-negative. This density matches the exponential density at every $t \ne 0$. Changing a density at the single point $t = 0$ does not change its integral over any set, so $T$ has the exponential distribution with rate ${\lambda}$.

> **NOTE:**
>
> **Corollary 5 (The Weibull shape sets the direction of the hazard)** If $T$ has the [Weibull distribution](#def-weibull) with shape $\alpha$ and rate ${\lambda}$, then on $t > 0$ its hazard $\mathbb{h}(t)$ is:
>
> - strictly increasing if $\alpha> 1$
> - constant if $\alpha= 1$
> - strictly decreasing if $\alpha< 1$

> **NOTE:**
>
> *Proof*. By [Theorem 14](#thm-weibull), $\mathbb{h}(t) = \alpha{\lambda}t^{\alpha-1}$ for $t > 0$, so:
>
> $$\begin{aligned}
> \frac{d}{dt}\mathbb{h}(t)
> &= \frac{d}{dt} \alpha{\lambda}t^{\alpha-1}
> && (\text{Weibull hazard}) \\
> &= \alpha(\alpha- 1){\lambda}t^{\alpha-2}
> && (\text{power rule})
> \end{aligned}$$
>
> For $t > 0$, the factors $\alpha$, ${\lambda}$, and $t^{\alpha-2}$ are all positive, so $\frac{d}{dt}\mathbb{h}(t)$ has the sign of $\alpha- 1$: positive for $\alpha> 1$, zero for $\alpha= 1$, and negative for $\alpha< 1$. A function with a positive (negative) derivative on an interval is strictly increasing (decreasing) there, and one with a zero derivative is constant.

> **NOTE:**
>
> *Remark*. The exponential distribution’s hazard is constant, so the Weibull’s choice of an increasing, constant, or decreasing hazard ([Corollary 5](#cor-weibull-hazard-monotone)) provides more flexibility than the exponential.

> **NOTE:**
>
> **Example 19 (Exponential as a special case)** With $\alpha= 1$, [Theorem 14](#thm-weibull) gives $\mathbb{h}(t) = {\lambda}$ and
>
> $$\begin{aligned}
> {\mathbb{E}\mathopen{}\left[T\right]\mathclose{}} &= \Gamma(2){\lambda}^{-1} \\
> &= 1/{\lambda},
> \end{aligned}$$
>
> matching the exponential distribution’s constant hazard and mean. With $\alpha= 2$ and ${\lambda}= 1$, $\mathbb{h}(t) = 2t$ increases with $t$, and
>
> $$\begin{aligned}
> {\mathbb{E}\mathopen{}\left[T\right]\mathclose{}} &= \Gamma(3/2) \\
> &= \sqrt{\pi}/2 \\
> &\approx 0.886.
> \end{aligned}$$

# 8 Mixture distributions

> **NOTE:**
>
> **Definition 10 (Mixture density)** Let ${\mathbb{p}_1}, \ldots, {\mathbb{p}_K}$ be [densities](random-variables.llms.md#def-pdf) on $\mathbb{R}$, and let $w_1, \ldots, w_K$ be numbers with:
>
> - $w_c \ge 0$ for every $c$, and
> - $\sum_{c=1}^{K} w_c = 1$.
>
> The **mixture** of ${\mathbb{p}_1}, \ldots, {\mathbb{p}_K}$ that uses the numbers $w_1, \ldots, w_K$ is the [function](https://morrison-lab.github.io/mcs/chapters/functions.html#def-function) [\[8\]](#ref-wikipedia_mixture_distribution):
>
> $${\mathbb{p}_{\text{mix}}}(x) \stackrel{\text{def}}{=}\sum_{c=1}^{K} w_c \, {\mathbb{p}_c}(x), \quad x \in \mathbb{R}.
> \tag{19}$$

> **NOTE:**
>
> **Definition 11 (Mixture component)** The **components** of a [mixture](#def-mixture) ${\mathbb{p}_{\text{mix}}}$ are the [densities](random-variables.llms.md#def-pdf) that it combines:
>
> $$\text{components of } {\mathbb{p}_{\text{mix}}} \stackrel{\text{def}}{=}{\mathopen{}\left\{{\mathbb{p}_1}, \ldots, {\mathbb{p}_K}\right\}\mathclose{}}.
> \tag{20}$$

> **NOTE:**
>
> **Definition 12 (Mixing weights)** Let ${\mathbb{p}_{\text{mix}}}$ be the [mixture](#def-mixture) of ${\mathbb{p}_1}, \ldots, {\mathbb{p}_K}$ that uses the numbers $w_1, \ldots, w_K$. The **mixing weights** of ${\mathbb{p}_{\text{mix}}}$ are these numbers, which multiply its [components](#def-mixture-component):
>
> $$\text{mixing weights of } {\mathbb{p}_{\text{mix}}} \stackrel{\text{def}}{=}\mathopen{}\left(w_1, \ldots, w_K\right)\mathclose{}.
> \tag{21}$$

> **NOTE:**
>
> **Example 20 (The components and the mixing weights of a mixture of two uniform densities)** Let ${\mathbb{p}_1}$ be the [uniform density](random-variables.llms.md#def-uniform) on $\mathopen{}\left[0, 1\right]\mathclose{}$, and let ${\mathbb{p}_2}$ be the uniform density on $\mathopen{}\left[0, 2\right]\mathclose{}$. Consider the [mixture](#def-mixture)
>
> $${\mathbb{p}_{\text{mix}}}(x) = \tfrac{1}{4} {\mathbb{p}_1}(x) + \tfrac{3}{4} {\mathbb{p}_2}(x).
> \tag{22}$$
>
> Its [components](#def-mixture-component) are ${\mathbb{p}_1}$ and ${\mathbb{p}_2}$, and its [mixing weights](#def-mixing-weights) are $w_1 = 1/4$ and $w_2 = 3/4$. The value of the mixture at $x = 1/2$ is:
>
> $$\begin{aligned}
> {\mathbb{p}_{\text{mix}}}\mathopen{}\left(\tfrac{1}{2}\right)\mathclose{}
> &= \tfrac{1}{4} {\mathbb{p}_1}\mathopen{}\left(\tfrac{1}{2}\right)\mathclose{} + \tfrac{3}{4} {\mathbb{p}_2}\mathopen{}\left(\tfrac{1}{2}\right)\mathclose{}
> && \text{(}\href{#eq-exm-mixing-weights}{\text{Equation~22}}\text{)}
> \\&= \tfrac{1}{4} \cdot 1 + \tfrac{3}{4} \cdot\tfrac{1}{2}
> && \text{(uniform densities)}
> \\&= \tfrac{5}{8}
> && \text{(add)}
> \end{aligned}
> \tag{23}$$
>
> [Figure 5](#fig-mixing-weights) stacks the two weighted components. The area of each part is its mixing weight.
>
> > **NOTE:**
> >
> > Show code
> >
> > ``` downlit
> > parts <- tibble::tribble(
> >   ~Component, ~`Value (x)`, ~Density, ~width, ~height,
> >   "First, weight 1/4", 0.5, 1 / 2, 1, 1 / 4,
> >   "Second, weight 3/4", 1, 3 / 16, 2, 3 / 8
> > )
> > component_colors <- c("#D55E00", "#0072B2")
> > parts |>
> >   ggplot2::ggplot() +
> >   ggplot2::aes(
> >     x = `Value (x)`,
> >     y = Density,
> >     width = width,
> >     height = height,
> >     fill = Component
> >   ) +
> >   ggplot2::geom_tile() +
> >   ggplot2::scale_fill_manual(values = component_colors)
> > ```
> >
> > [![A wide low block of height three eighths from 0 to 2, with a narrow block of height one quarter on top of it from 0 to 1.](distributions_files/figure-html/mixing-weights-plot-1.png)](distributions_files/figure-html/mixing-weights-plot-1.png "Figure 5: The mixture density is the top edge of the stack.")
> >
> > Figure 5: The [mixture density](#def-mixture) is the top edge of the stack.

> **NOTE:**
>
> **Theorem 16 (A mixture is the density of a two-stage random variable)**
>
> Let ${\mathbb{p}_{\text{mix}}}$ be the [mixture](#def-mixture) of the [densities](random-variables.llms.md#def-pdf) ${\mathbb{p}_1}, \ldots, {\mathbb{p}_K}$ with [mixing weights](#def-mixing-weights) $w_1, \ldots, w_K$. Let $C$ be a [discrete random variable](random-variables.llms.md#def-discrete-rv), and let $X$ be a [continuous random variable](random-variables.llms.md#def-continuous-rv). Let the value at $c$ and $x$ of their [joint density-mass function](joint-conditional.llms.md#def-joint-density-mass) be the $c$th mixing weight times the $c$th [component](#def-mixture-component) at $x$, for every $c \in {\mathopen{}\left\{1, \ldots, K\right\}\mathclose{}}$:
>
> $${\mathbb{p}\mathopen{}\left(C = c,\, X = x\right)\mathclose{}} = w_c \, {\mathbb{p}_c}(x)
> \tag{24}$$
>
> Then:
>
> - the [probability mass function](random-variables.llms.md#def-pmf) ${\mathbb{P}\mathopen{}\left(C = c\right)\mathclose{}}$ is the weight $w_c$;
> - the [conditional density](conditional-expectation.llms.md#def-cond-mixed) ${{\mathbb{p}\mathopen{}\left(X = x \mid C = c\right)\mathclose{}}}$ is the component ${\mathbb{p}_c}(x)$, if the weight $w_c$ is positive;
> - the mixture ${\mathbb{p}_{\text{mix}}}$ is a density of $X$.

> **NOTE:**
>
> *Proof*. **The [component](#def-mixture-component) number.** Integrate the [joint density-mass function](joint-conditional.llms.md#def-joint-density-mass) over $x$:
>
> $$\begin{aligned}
> {\mathbb{P}\mathopen{}\left(C = c\right)\mathclose{}}
> &= \int_{-\infty}^{\infty} w_c \, {\mathbb{p}_c}(x)\,dx
> && \text{(marginal PMF, }\href{#eq-mixture-two-stage}{\text{Equation~24}}\text{)}
> \\&= w_c \cdot\int_{-\infty}^{\infty} {\mathbb{p}_c}(x)\,dx
> && \text{(constant factor)}
> \\&= w_c
> && \text{(} {\mathbb{p}_c} \text{ is a density)}
> \end{aligned}
> \tag{25}$$
>
> The first line is [Corollary: Marginal PMF from a joint density-mass function](joint-conditional.llms.md#cor-joint-density-mass-marginal).
>
> **The value given the component number.** For $w_c > 0$:
>
> $$\begin{aligned}
> {{\mathbb{p}\mathopen{}\left(X = x \mid C = c\right)\mathclose{}}}
> &= \frac{{\mathbb{p}\mathopen{}\left(C = c,\, X = x\right)\mathclose{}}}{{\mathbb{P}\mathopen{}\left(C = c\right)\mathclose{}}}
> && \text{(conditional density)}
> \\&= \frac{w_c \, {\mathbb{p}_c}(x)}{w_c}
> && \text{(}\href{#eq-mixture-two-stage}{\text{Equation~24}}\text{, }\href{#eq-mixture-label}{\text{Equation~25}}\text{)}
> \\&= {\mathbb{p}_c}(x)
> && \text{(cancel } w_c \text{)}
> \end{aligned}
> \tag{26}$$
>
> **The value.** The [events](probability-basics.llms.md#def-event) ${\mathopen{}\left\{C = 1\right\}\mathclose{}}, \ldots, {\mathopen{}\left\{C = K\right\}\mathclose{}}$ are [mutually exclusive](probability-basics.llms.md#def-mutually-exclusive). Their [probabilities](probability-basics.llms.md#def-probability) $w_1, \ldots, w_K$ add up to $1$, so with probability $1$ one of them happens. For every [interval](https://morrison-lab.github.io/mcs/chapters/subsets.html#def-interval) $B$:
>
> $$\begin{aligned}
> &\Pr(X \in B)
> \\&= \sum_{c=1}^{K} \Pr(C = c,\, X \in B)
> && \text{(additivity)}
> \\&= \sum_{c=1}^{K} \int_B w_c \, {\mathbb{p}_c}(x)\,dx
> && \text{(joint density-mass function)}
> \\&= \int_B \sum_{c=1}^{K} w_c \, {\mathbb{p}_c}(x)\,dx
> && \text{(linearity of the integral)}
> \\&= \int_B {\mathbb{p}_{\text{mix}}}(x)\,dx
> && \text{(mixture)}
> \end{aligned}
> \tag{27}$$
>
> The [mixture](#def-mixture) is also non-negative, because every weight and every component is non-negative. So it is a [density](random-variables.llms.md#def-pdf) of $X$.

> **NOTE:**
>
> *Remark*. [Theorem 16](#thm-mixture-two-stage) describes how to generate a draw from a mixture: first draw a component label $C$ with $\mathbb{P}(C = c) = w_c$, then draw $X$ from the component density ${\mathbb{p}_C}$. In applications, $C$ is often an unobserved [subpopulation](https://morrison-lab.github.io/sds/exploratory-descriptive.html#def-subpopulation), such as a disease subtype. Mixtures of multivariate densities, such as mixtures of [multivariate normal densities](multivariate-gaussian.llms.md#def-mvn) (Gaussian mixture models), work the same way, with $p$-variable densities in place of densities on $\mathbb{R}$. The mixture is then the density of a [random vector](random-vectors.llms.md#def-random-vector). By the [corollary](https://morrison-lab.github.io/mcs/chapters/direct-proof.html#def-corollary) [A marginal density is a weighted sum of conditional densities](random-vectors.llms.md#cor-total-prob-density), with the component label as the [discrete variable](random-variables.llms.md#def-discrete-rv), the [mixture density](#def-mixture) is the [sum](https://morrison-lab.github.io/mds/algebra-sums.html#def-summation) of the component densities, each multiplied by the [probability](probability-basics.llms.md#def-probability) of its label.

> **NOTE:**
>
> **Theorem 17 (The mean of a mixture is the weighted mean of the component means)** If $X$ has density ${\mathbb{p}_{\text{mix}}}$ ([Definition 10](#def-mixture)), and each component ${\mathbb{p}_c}$ has a defined mean $\mu_c = \int_{-\infty}^{\infty} x \, {\mathbb{p}_c}(x)\,dx$, then:
>
> $${\mathbb{E}\mathopen{}\left[X\right]\mathclose{}} = \sum_{c=1}^{K} w_c \, \mu_c$$

> **NOTE:**
>
> *Proof*. The integral defining ${\mathbb{E}\mathopen{}\left[X\right]\mathclose{}}$ converges absolutely, because $\int_{-\infty}^\infty \mathopen{}\left|x\right|\mathclose{} \, {\mathbb{p}_{\text{mix}}}(x)\,dx = \sum_{c=1}^{K} w_c \int_{-\infty}^\infty \mathopen{}\left|x\right|\mathclose{} \, {\mathbb{p}_c}(x)\,dx$, a finite sum of finite numbers. Then:
>
> $$\begin{aligned}
> {\mathbb{E}\mathopen{}\left[X\right]\mathclose{}}
> &= \int_{-\infty}^{\infty} x \, {\mathbb{p}_{\text{mix}}}(x)\,dx
> && \text{(expectation of a continuous random variable)} \\
> &= \int_{-\infty}^{\infty} x \sum_{c=1}^{K} w_c \, {\mathbb{p}_c}(x)\,dx
> && \text{(definition of a mixture)} \\
> &= \sum_{c=1}^{K} w_c \int_{-\infty}^{\infty} x \, {\mathbb{p}_c}(x)\,dx
> && \text{(a finite sum of integrals is the integral of the sum)} \\
> &= \sum_{c=1}^{K} w_c \, \mu_c
> && \text{(definition of } \mu_c \text{)}
> \end{aligned}
> \tag{28}$$
>
> The first step is the [expectation of a continuous random variable](expectation.llms.md#cor-expectation-continuous).

> **NOTE:**
>
> **Theorem 18 (The conditional probability of a component is its share of the mixture density)**
>
> Let $C$ and $X$ be the number of the [component](#def-mixture-component) and the value in [Theorem 16](#thm-mixture-two-stage), and let $x$ be a value where the [mixture density](#def-mixture) ${\mathbb{p}_{\text{mix}}}(x)$ is positive. Then the [conditional probability](conditional-expectation.llms.md#def-cond-mixed-pmf) ${{\mathbb{P}\mathopen{}\left(C = c \mid X = x\right)\mathclose{}}}$ of a component is the [term](https://morrison-lab.github.io/mds/algebra-sums.html#def-term) of that component in ${\mathbb{p}_{\text{mix}}}(x)$ divided by ${\mathbb{p}_{\text{mix}}}(x)$:
>
> $${{\mathbb{P}\mathopen{}\left(C = c \mid X = x\right)\mathclose{}}} = \frac{w_c \, {\mathbb{p}_c}(x)}{\sum_{k=1}^{K} w_k \, {\mathbb{p}_k}(x)}
> \tag{29}$$

> **NOTE:**
>
> *Proof*. The [conditional probability mass function](conditional-expectation.llms.md#def-cond-mixed-pmf) is the [joint density-mass function](joint-conditional.llms.md#def-joint-density-mass) divided by its [sum](https://morrison-lab.github.io/mds/algebra-sums.html#def-summation) over the [components](#def-mixture-component):
>
> $$\begin{aligned}
> {{\mathbb{P}\mathopen{}\left(C = c \mid X = x\right)\mathclose{}}}
> &= \frac{{\mathbb{p}\mathopen{}\left(C = c,\, X = x\right)\mathclose{}}}{{\mathbb{p}\mathopen{}\left(X = x\right)\mathclose{}}}
> && \text{(conditional PMF)}
> \\&= \frac{{\mathbb{p}\mathopen{}\left(C = c,\, X = x\right)\mathclose{}}}{\sum_{k=1}^{K} {\mathbb{p}\mathopen{}\left(C = k,\, X = x\right)\mathclose{}}}
> && \text{(sum over the components)}
> \\&= \frac{w_c \, {\mathbb{p}_c}(x)}{\sum_{k=1}^{K} w_k \, {\mathbb{p}_k}(x)}
> && \text{(}\href{#eq-mixture-two-stage}{\text{Equation~24}}\text{)}
> \end{aligned}
> \tag{30}$$
>
> The [denominator](https://morrison-lab.github.io/mds/algebra-sums.html#def-denominator) of the last line is ${\mathbb{p}_{\text{mix}}}(x)$, which is positive.

> **NOTE:**
>
> *Remark*. [Theorem 18](#thm-mixture-posterior) has the form of [Bayes’ theorem](probability-basics.llms.md#thm-bayes), with densities in place of some probabilities: the prior probability $w_c$ of component $c$ is multiplied by the component density ${\mathbb{p}_c}(x)$ at the [observed value](random-variables.llms.md#def-realization) $x$ and divided by the overall density ${\mathbb{p}_{\text{mix}}}(x)$, which plays the role of the [law of total probability](probability-basics.llms.md#thm-total-prob-conditional).

> **NOTE:**
>
> **Definition 13 (Responsibility of a mixture component)** In the setting of [Theorem 18](#thm-mixture-posterior), the **responsibility** of [component](#def-mixture-component) $c$ for $x$ is the [conditional probability mass](conditional-expectation.llms.md#def-cond-mixed-pmf) of that component given $x$ [\[9, in section 9.2, equation 9.13, p. 432\]](#ref-bishop2006prml):
>
> $$\text{responsibility of } c \text{ for } x \stackrel{\text{def}}{=}{\mathbb{P}\mathopen{}\left(C = c \mid X = x\right)\mathclose{}}.
> \tag{31}$$

> **NOTE:**
>
> **Example 21 (A two-component normal mixture)**
>
> Let ${\mathbb{p}_1}$ be the ${\operatorname{N}\mathopen{}\left(0, 1\right)\mathclose{}}$ density and ${\mathbb{p}_2}$ the ${\operatorname{N}\mathopen{}\left(6, 1\right)\mathclose{}}$ density, with mixing weights $w_1 = 0.3$ and $w_2 = 0.7$, and let $X$ have density ${\mathbb{p}_{\text{mix}}} = 0.3\,{\mathbb{p}_1} + 0.7\,{\mathbb{p}_2}$. [Figure 6](#fig-mixture-gaussian) plots ${\mathbb{p}_{\text{mix}}}$.
>
> Show code
>
> ``` downlit
> grid <- seq(-3, 9, length.out = 601)
> mix_density <- 0.3 * dnorm(grid, mean = 0) + 0.7 * dnorm(grid, mean = 6)
> mixture <- tibble::tibble(x = grid, density = mix_density)
> mixture |>
>   ggplot2::ggplot() +
>   ggplot2::aes(x = x, y = density) +
>   ggplot2::geom_line() +
>   ggplot2::geom_vline(xintercept = 4.2, linetype = "dashed")
> ```
>
> > **NOTE:**
> >
> > [![A curve over x from minus 3 to 9 with two bell-shaped peaks, a lower one at 0 and a taller one at 6, and a trough near zero density around 3. A dashed vertical line at 4.2 marks the mean, on the left slope of the taller peak, where the density is low.](distributions_files/figure-html/fig-mixture-gaussian-1.png)](distributions_files/figure-html/fig-mixture-gaussian-1.png "Figure 6: Density of the two-component normal mixture with weights 0.3 on N(0, 1) and 0.7 on N(6, 1); the dashed line marks the mean, 4.2")
> >
> > Figure 6: Density of the two-component normal mixture with weights 0.3 on N(0, 1) and 0.7 on N(6, 1); the dashed line marks the mean, 4.2
>
> - **Mean.** By [Theorem 17](#thm-mixture-mean) and the [normal means](random-variables.llms.md#thm-normal-moments),
>
>   $$\begin{aligned}
>   {\mathbb{E}\mathopen{}\left[X\right]\mathclose{}} &= 0.3 \cdot 0 + 0.7 \cdot 6 \\
>   &= 4.2.
>   \end{aligned}$$
>
> - **Density.** ${\mathbb{p}_{\text{mix}}}$ has peaks near the two component means, ${\mathbb{p}_{\text{mix}}}(0) \approx 0.120$ and ${\mathbb{p}_{\text{mix}}}(6) \approx 0.279$, with a trough between them, ${\mathbb{p}_{\text{mix}}}(3) \approx 0.004$. The density at the mean, ${\mathbb{p}_{\text{mix}}}(4.2) \approx 0.055$, is less than half its value at either peak.
>
> - **Responsibilities.** The value $x = 3$ is halfway between the two component means, and the two components have the same [variance](variance-covariance.llms.md#def-variance). So ${\mathbb{p}_1}(3) = {\mathbb{p}_2}(3)$, and [Theorem 18](#thm-mixture-posterior) gives:
>
>   $$\begin{aligned}
>   {{\mathbb{P}\mathopen{}\left(C = 2 \mid X = 3\right)\mathclose{}}}
>   &= \frac{0.7\,{\mathbb{p}_2}(3)}{0.3\,{\mathbb{p}_1}(3) + 0.7\,{\mathbb{p}_2}(3)}
>   && \text{(}\href{#eq-mixture-posterior}{\text{Equation~29}}\text{)}
>   \\&= \frac{0.7}{0.3 + 0.7}
>   && \text{(cancel } {\mathbb{p}_1}(3) = {\mathbb{p}_2}(3) \text{)}
>   \\&= 0.7
>   && \text{(add)}
>   \end{aligned}
>   \tag{32}$$
>
>   This [probability](probability-basics.llms.md#def-probability) is the [mixing weight](#def-mixing-weights) of the second component, so the value $3$ says nothing about which [component](#def-mixture-component) it came from. At $x = 4.2$, [Equation 29](#eq-mixture-posterior) gives ${{\mathbb{P}\mathopen{}\left(C = 2 \mid X = 4.2\right)\mathclose{}}} \approx 0.9997$.

> **NOTE:**
>
> *Remark*. [Example 21](#exm-mixture-gaussian) shows that the mean of a mixture can fall where an [observed value](random-variables.llms.md#def-realization) is unlikely to land, so a single normal distribution fitted to such data would describe them poorly.

> **NOTE:**
>
> **Example 22 (The fuel economy of cars as a mixture)** Pick one of the models with 4, 6, or 8 cylinders in the Auto data from the [car model](probability-basics.llms.md#exm-random-experiment) example [at random](probability-basics.llms.md#def-random-choice). Let $C$ be its number of cylinders, and let $X$ be its fuel economy in miles per gallon (mpg). Model $X$ as a [mixture](#def-mixture) with one [component](#def-mixture-component) for each number of cylinders:
>
> - The [mixing weight](#def-mixing-weights) $w_c$ is the [proportion](https://morrison-lab.github.io/mds/algebra-sums.html#def-proportion) of the models that have $c$ cylinders.
> - The component [density](random-variables.llms.md#def-pdf) ${\mathbb{p}_c}$ is [Gaussian](random-variables.llms.md#def-normal), with the [mean](https://morrison-lab.github.io/lads/linear-algebra-vectors.html#def-mean) and the [standard deviation](variance-covariance.llms.md#def-sd) of the fuel economy of the models that have $c$ cylinders.
>
> ## Python
>
> Show code
>
> ``` python
> import numpy as np
> import pandas as pd
> from scipy.stats import norm
>
> auto = pd.read_csv("data/auto.csv")
> has_component = auto["cylinders"].isin([4, 6, 8])
> cars = auto[has_component]
> economy = cars.groupby("cylinders")["mpg"]
> components = pd.DataFrame({
>     "weight": economy.size() / len(cars),
>     "mean": economy.mean(),
>     "sd": economy.std(ddof=0),
> })
> print(components.round(3))
> #>            weight    mean     sd
> #> cylinders                       
> #> 4           0.517  29.284  5.656
> #> 6           0.216  19.973  3.806
> #> 8           0.268  14.963  2.822
>
> mixture_mean = (components["weight"] * components["mean"]).sum()
> print(f"mean of the mixture: {mixture_mean:.2f}")
> #> mean of the mixture: 23.45
>
> at_20 = norm.pdf(20, components["mean"], components["sd"])
> joint = components["weight"] * at_20
> responsibility = joint / joint.sum()
> print("responsibilities at 20 mpg:")
> #> responsibilities at 20 mpg:
> print(responsibility.round(2).to_string())
> #> cylinders
> #> 4    0.24
> #> 6    0.57
> #> 8    0.19
> ```
>
> ## R
>
> Show code
>
> ``` downlit
> auto <- readr::read_csv("data/auto.csv", show_col_types = FALSE)
> cars <- dplyr::filter(auto, cylinders %in% c(4, 6, 8))
> components <- cars |>
>   dplyr::summarize(
>     weight = dplyr::n() / nrow(cars),
>     mean = mean(mpg),
>     # The SD of all the models, so it divides by n rather than n - 1.
>     sd = sqrt(mean((mpg - mean)^2)),
>     .by = cylinders
>   ) |>
>   dplyr::arrange(cylinders)
> components
> ```
>
> Show code
>
> ``` downlit
>
> mixture_mean <- sum(components$weight * components$mean)
> round(mixture_mean, 2)
> #> [1] 23.45
>
> responsibilities <- components |>
>   dplyr::mutate(
>     joint = weight * dnorm(20, mean = mean, sd = sd),
>     responsibility = joint / sum(joint)
>   ) |>
>   dplyr::select(cylinders, responsibility)
> responsibilities
> ```
>
> - **Mean.** ${\mathbb{E}\mathopen{}\left[X\right]\mathclose{}}$ is the weighted average of the component means. Here ${\mathbb{E}\mathopen{}\left[X\right]\mathclose{}}$ is 23.45 mpg. The mixture therefore has the same mean as the data: the mean fuel economy of the 385 models.
> - **Density.** [Figure 7](#fig-mixture-mpg) compares the mixture with the data. The component for 8 cylinders makes the peak near 16 mpg, and the component for 4 cylinders makes the long right side.
> - **Responsibilities.** Suppose that a model gets 20 mpg. [The probability of each number of cylinders is that component’s responsibility](#thm-mixture-posterior). The largest [responsibility](#def-responsibility) is 57%, for 6 cylinders. Among the 45 models that get between 19 and 21 mpg, 64% have 6 cylinders.
>
> Each bin of the histogram is 2.5 mpg wide, because then a bin holds about 24 models on [average](https://morrison-lab.github.io/lads/linear-algebra-vectors.html#def-mean), enough for its height to be compared with a curve.
>
> > **NOTE:**
> >
> > Show code
> >
> > ``` python
> > import matplotlib.pyplot as plt
> >
> > grid = np.linspace(5, 50, 451)
> > bin_edges = np.linspace(7.5, 47.5, 17)
> > styles = {
> >     4: ("#0072B2", "dashed"),
> >     6: ("#D55E00", "dashdot"),
> >     8: ("#7B3F98", "dotted"),
> > }
> >
> > fig, ax = plt.subplots(figsize=(6, 3.5), layout="constrained")
> > bars = ax.hist(
> >     cars["mpg"], bins=bin_edges, density=True,
> >     color="#D9D9D9", edgecolor="white",
> > )
> > mixture_density = 0
> > for number, component in components.iterrows():
> >     color, dashes = styles[number]
> >     curve = norm.pdf(grid, component["mean"], component["sd"])
> >     weighted = component["weight"] * curve
> >     mixture_density += weighted
> >     line = ax.plot(
> >         grid, weighted,
> >         color=color, linestyle=dashes, label=f"{number} cylinders",
> >     )
> > total = ax.plot(grid, mixture_density, color="black", label="mixture")
> > ax.set_xlabel("fuel economy (mpg)")
> > ax.set_ylabel("probability density")
> > legend = ax.legend()
> > plt.show()
> > ```
> >
> > Show code
> >
> > ``` downlit
> > bin_edges <- seq(7.5, 47.5, by = 2.5)
> > economy_label <- "fuel economy (mpg)"
> > density_label <- "probability density"
> > curve_order <- c("4 cylinders", "6 cylinders", "8 cylinders", "mixture")
> > curve_colors <- c("#0072B2", "#D55E00", "#7B3F98", "black")
> > curve_dashes <- c("dashed", "dotdash", "dotted", "solid")
> >
> > grid_values <- seq(5, 50, by = 0.1)
> > grid <- tibble::tibble(mpg = grid_values)
> > weighted <- components |>
> >   dplyr::cross_join(grid) |>
> >   dplyr::mutate(
> >     density = weight * dnorm(mpg, mean = mean, sd = sd),
> >     curve = paste(cylinders, "cylinders")
> >   )
> > total <- weighted |>
> >   dplyr::summarize(density = sum(density), .by = mpg) |>
> >   dplyr::mutate(curve = "mixture")
> > curves <- weighted |>
> >   dplyr::select(mpg, density, curve) |>
> >   dplyr::bind_rows(total) |>
> >   dplyr::mutate(curve = factor(curve, levels = curve_order))
> >
> > cars |>
> >   ggplot2::ggplot() +
> >   ggplot2::aes(x = mpg) +
> >   ggplot2::geom_histogram(
> >     ggplot2::aes(y = ggplot2::after_stat(density)),
> >     # The prose gives the reason for bins of 2.5 mpg.
> >     breaks = bin_edges, # check-unexplained-choices: allow
> >     closed = "left",
> >     fill = "#D9D9D9",
> >     color = "white"
> >   ) +
> >   ggplot2::geom_line(
> >     data = curves,
> >     ggplot2::aes(y = density, color = curve, linetype = curve)
> >   ) +
> >   ggplot2::scale_color_manual(name = NULL, values = curve_colors) +
> >   ggplot2::scale_linetype_manual(name = NULL, values = curve_dashes) +
> >   ggplot2::xlab(economy_label) +
> >   ggplot2::ylab(density_label) +
> >   ggplot2::theme_minimal()
> > ```
> >
> > ## Python
> >
> > [![Histogram of fuel economy from 7.5 to 47.5 mpg with four curves. The solid black curve, the mixture, peaks near 16 mpg and falls slowly to the right. Below it are the three weighted components: a narrow one for 8 cylinders with its peak at 15, a low one for 6 cylinders with its peak at 20, and a wide one for 4 cylinders with its peak at 29.](distributions_files/figure-html/mixture-mpg-py-1.png)](distributions_files/figure-html/mixture-mpg-py-1.png "Figure 7: The fuel economy of the models with 4, 6, or 8 cylinders, with the mixture density and its three weighted components.")
> >
> > ## R
> >
> > [![Histogram of fuel economy from 7.5 to 47.5 mpg with four curves. The solid black curve, the mixture, peaks near 16 mpg and falls slowly to the right. Below it are the three weighted components: a narrow one for 8 cylinders with its peak at 15, a low one for 6 cylinders with its peak at 20, and a wide one for 4 cylinders with its peak at 29.](distributions_files/figure-html/mixture-mpg-r-3.png)](distributions_files/figure-html/mixture-mpg-r-3.png "Figure 7: The fuel economy of the models with 4, 6, or 8 cylinders, with the mixture density and its three weighted components.")
> >
> > Figure 7: The fuel economy of the models with 4, 6, or 8 cylinders, with the [mixture density](#def-mixture) and its three weighted [components](#def-mixture-component).

> **NOTE:**
>
> **Example 23 (The negative binomial as a continuous mixture)** The [negative binomial distribution](#def-nb) is a mixture of Poisson distributions with a continuum of components, one for each mean ${\lambda}> 0$: its PMF is $\mathbb{P}(Y = y) = \int_0^\infty g({\lambda})\,\frac{{\lambda}^y e^{-{\lambda}}}{y!}\,d{\lambda}$, where the gamma density $g$ plays the role of the mixing weights and the integral replaces the sum in [Definition 10](#def-mixture) (see the proof of [Theorem 11](#thm-nb)).

> **NOTE:**
>
> **Exercise 6 (Choosing a family for a research question)** A clinic wants to describe the number of emergency visits it receives each week. Which of the families named on this page fits this research question, and why?

> **NOTE:**
>
> *Solution 5*. A weekly visit count is a non-negative whole number with no largest value. The [Poisson distribution](#def-poisson) is a natural first choice for such a count, because its values are $0, 1, 2, \ldots$. A [Bernoulli](random-variables.llms.md#def-bernoulli) variable takes only the values $0$ and $1$, and a [Gaussian](random-variables.llms.md#def-normal) count can be negative or fractional, so neither matches the weekly count.
>
> If the weekly counts vary more than a [Poisson](#def-poisson) count allows, the [negative binomial distribution](#def-nb) is the next candidate.

# 9 Distribution functions in R

R names its [function](https://morrison-lab.github.io/mcs/chapters/functions.html#def-function)s by a prefix that says what the function computes, followed by a short name for the family ([Table 4](#tbl-r-prefixes) and [Table 5](#tbl-r-families)).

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
- [Definition 6 (Negative binomial distribution)](#def-nb)
- [Definition 7 (Laplace distribution)](#def-laplace)
- [Definition 8 (Gamma distribution)](#def-gamma)
- [Definition 9 (Weibull distribution)](#def-weibull)
- [Definition 10 (Mixture density)](#def-mixture)
- [Definition 11 (Mixture component)](#def-mixture-component)
- [Definition 12 (Mixing weights)](#def-mixing-weights)
- [Definition 13 (Responsibility of a mixture component)](#def-responsibility)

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

Wikipedia contributors, “Negative binomial distribution — Wikipedia, the free encyclopedia.” 2026. Available: <https://en.wikipedia.org/wiki/Negative_binomial_distribution>

\[6\]

Wikipedia contributors, “Laplace distribution — Wikipedia, the free encyclopedia.” 2026. Available: <https://en.wikipedia.org/wiki/Laplace_distribution>

\[7\]

Wikipedia contributors, “Weibull distribution — Wikipedia, the free encyclopedia.” 2026. Available: <https://en.wikipedia.org/wiki/Weibull_distribution>

\[8\]

Wikipedia contributors, “Mixture distribution — Wikipedia, the free encyclopedia.” 2026. Available: <https://en.wikipedia.org/wiki/Mixture_distribution>

\[9\]

C. M. Bishop, *Pattern recognition and machine learning*. in Information science and statistics. New York: Springer, 2006.

Back to top
