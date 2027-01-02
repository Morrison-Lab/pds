# Simulating random variables

Code

Published

Last modified: 2027-01-01 18:28:24 (PST)

A computer draws numbers that behave like [uniform](random-variables.llms.md#def-uniform) numbers between 0 and 1. This page turns such numbers into draws from any other [distribution](random-variables.llms.md#def-distribution). It also shows how draws from one distribution can estimate an [expectation](expectation.llms.md#def-expectation) under another.

# 1 Turning a uniform number into any distribution

> **NOTE:**
>
> **Lemma 1 (A quantile is at most a number exactly when its level is at most the CDF there)**
>
> Let $X$ be a [random variable](random-variables.llms.md#def-random-variable) with [CDF](cumulative-distributions.llms.md#def-cdf) $\mathbb{F}$ and [quantile function](cumulative-distributions.llms.md#def-quantile-function) $\mathbb{Q}$. For a level $p$ in $(0, 1)$ and a [real number](https://morrison-lab.github.io/mcs/chapters/sets.html#def-real-numbers) $t$, the [quantile](cumulative-distributions.llms.md#def-quantile-function) ${\mathbb{Q}\mathopen{}\left(p\right)\mathclose{}}$ is at most $t$ [exactly when](https://morrison-lab.github.io/mcs/chapters/propositional-logic.html#def-iff) $p$ is at most ${\mathbb{F}\mathopen{}\left(t\right)\mathclose{}}$:
>
> $$\mathopen{}\left({\mathbb{Q}\mathopen{}\left(p\right)\mathclose{}} \le t\right)\mathclose{} \iff \mathopen{}\left(p \le {\mathbb{F}\mathopen{}\left(t\right)\mathclose{}}\right)\mathclose{}
> \tag{1}$$

> **NOTE:**
>
> *Proof*. Let $S$ be the [set](https://morrison-lab.github.io/mcs/chapters/sets.html#def-set) ${{\mathopen{}\left\{s : {\mathbb{F}\mathopen{}\left(s\right)\mathclose{}} \ge p\right\}\mathclose{}}}$, whose [infimum](https://morrison-lab.github.io/mds/algebra-convexity.html#def-infimum) is ${\mathbb{Q}\mathopen{}\left(p\right)\mathclose{}}$. This infimum is a number, because ${\mathbb{F}\mathopen{}\left(s\right)\mathclose{}}$ approaches $1$ as $s$ grows and approaches $0$ as $s$ falls, as [Theorem: Properties of a CDF](cumulative-distributions.llms.md#thm-cdf-properties) shows.
>
> **From right to left.** If $p \le {\mathbb{F}\mathopen{}\left(t\right)\mathclose{}}$, then $t$ is in $S$, so the infimum of $S$ is at most $t$.
>
> **From left to right.** First, the set $S$ contains its infimum. Let $q_n \stackrel{\text{def}}{=}{\mathbb{Q}\mathopen{}\left(p\right)\mathclose{}} + \frac{1}{n}$. Some [element](https://morrison-lab.github.io/mcs/chapters/sets.html#def-element) of $S$ is smaller than $q_n$, and $\mathbb{F}$ does not decrease, so ${\mathbb{F}\mathopen{}\left(q_n\right)\mathclose{}}$ is at least $p$. Let $D_n$ be the [event](probability-basics.llms.md#def-event) that $X$ is larger than ${\mathbb{Q}\mathopen{}\left(p\right)\mathclose{}}$ and at most $q_n$. These events decrease as $n$ grows, and no [outcome](probability-basics.llms.md#def-experiment-outcome) is in all of them. The [continuity of probability](probability-basics.llms.md#thm-continuity-probability) shows that ${\Pr\mathopen{}\left(D_n\right)\mathclose{}}$ [converges to](https://morrison-lab.github.io/mds/algebra-polynomials.html#def-sequence-limit) $0$. For each $n$:
>
> $$\begin{aligned}
> {\mathbb{F}\mathopen{}\left({\mathbb{Q}\mathopen{}\left(p\right)\mathclose{}}\right)\mathclose{}}
> &= {\mathbb{F}\mathopen{}\left(q_n\right)\mathclose{}} - {\Pr\mathopen{}\left(D_n\right)\mathclose{}}
> && \text{(split the event } {\mathopen{}\left\{X \le q_n\right\}\mathclose{}} \text{)} \\
> &\ge p - {\Pr\mathopen{}\left(D_n\right)\mathclose{}}
> && \text{(} {\mathbb{F}\mathopen{}\left(q_n\right)\mathclose{}} \ge p \text{)}
> \end{aligned}
> \tag{2}$$
>
> The left side does not depend on $n$, so it is at least $p$.
>
> Now suppose that ${\mathbb{Q}\mathopen{}\left(p\right)\mathclose{}} \le t$. Then ${\mathbb{F}\mathopen{}\left(t\right)\mathclose{}}$ is at least ${\mathbb{F}\mathopen{}\left({\mathbb{Q}\mathopen{}\left(p\right)\mathclose{}}\right)\mathclose{}}$, which is at least $p$.

> **NOTE:**
>
> **Example 1 (The median of a coin flip and the CDF at 0)**
>
> A fair coin flip has the values $0$ and $1$, and its [CDF](cumulative-distributions.llms.md#def-cdf) is $0.5$ at $0$. [Lemma 1](#lem-quantile-cdf) with $t = 0$ says which [quantiles](cumulative-distributions.llms.md#def-quantile-function) are at most $0$:
>
> $$\mathopen{}\left({\mathbb{Q}\mathopen{}\left(p\right)\mathclose{}} \le 0\right)\mathclose{} \iff \mathopen{}\left(p \le 0.5\right)\mathclose{}, \quad p \in (0, 1)
> \tag{3}$$
>
> The median is the quantile at level $0.5$, so it is at most $0$. The coin flip has no smaller value, so the median is $0$. The quantile at level $0.51$ is larger than $0$, so it is $1$.

> **NOTE:**
>
> **Theorem 1 (The quantile function of a distribution, at a uniform number, has that distribution)**
>
> Let $\mathbb{F}$ be the [CDF](cumulative-distributions.llms.md#def-cdf) of a [distribution](random-variables.llms.md#def-distribution), with [quantile function](cumulative-distributions.llms.md#def-quantile-function) $\mathbb{Q}$, and let $U \sim \text{Uniform}(0, 1)$ be a [uniform](random-variables.llms.md#def-uniform) variable. The [random variable](random-variables.llms.md#def-random-variable) ${\mathbb{Q}\mathopen{}\left(U\right)\mathclose{}}$ has the CDF $\mathbb{F}$ [\[1\]](#ref-wikipedia_inverse_transform_sampling):
>
> $${\Pr\mathopen{}\left({\mathbb{Q}\mathopen{}\left(U\right)\mathclose{}} \le t\right)\mathclose{}} = {\mathbb{F}\mathopen{}\left(t\right)\mathclose{}}, \quad t \in \mathbb{R}
> \tag{4}$$

> **NOTE:**
>
> *Proof*. The values $0$ and $1$ of $U$ have [probability](probability-basics.llms.md#def-probability) $0$, so take $U$ in $(0, 1)$. For each [real number](https://morrison-lab.github.io/mcs/chapters/sets.html#def-real-numbers) $t$:
>
> $$\begin{aligned}
> {\Pr\mathopen{}\left({\mathbb{Q}\mathopen{}\left(U\right)\mathclose{}} \le t\right)\mathclose{}}
> &= {\Pr\mathopen{}\left(U \le {\mathbb{F}\mathopen{}\left(t\right)\mathclose{}}\right)\mathclose{}}
> && \text{(}\href{#lem-quantile-cdf}{\text{Lemma~1}}\text{)} \\
> &= {\mathbb{F}\mathopen{}\left(t\right)\mathclose{}}
> && \text{(the uniform CDF on } \mathopen{}\left[0, 1\right]\mathclose{} \text{)}
> \end{aligned}
> \tag{5}$$

> **NOTE:**
>
> **Example 2 (A uniform number picks a symbol with the right probability)**
>
> A sender picks the symbol 1 with [probability](probability-basics.llms.md#def-probability) $0.5$, the symbol 2 with probability $0.3$, and the symbol 3 with probability $0.2$. The [CDF](cumulative-distributions.llms.md#def-cdf) has the heights $0.5$, $0.8$, and $1$ at the three symbols. So the [quantile function](cumulative-distributions.llms.md#def-quantile-function) cuts the [interval](https://morrison-lab.github.io/mcs/chapters/subsets.html#def-interval) from $0$ to $1$ into three pieces:
>
> $${\mathbb{Q}\mathopen{}\left(U\right)\mathclose{}} = \begin{cases}
> 1, & U \in (0, 0.5] \\
> 2, & U \in (0.5, 0.8] \\
> 3, & U \in (0.8, 1)
> \end{cases}
> \tag{6}$$
>
> Each piece is as long as the probability of its symbol. For example, $U = 0.62$ gives the symbol 2, as [Figure 1](#fig-quantile-transform-symbols) shows.
>
> > **NOTE:**
> >
> > Show code
> >
> > ``` downlit
> > symbol_steps <- tibble::tribble(
> >   ~from, ~to, ~height, ~closed,
> >   0, 1, 0, FALSE,
> >   1, 2, 0.5, TRUE,
> >   2, 3, 0.8, TRUE,
> >   3, 4, 1, TRUE
> > )
> > symbol_dots <- dplyr::filter(symbol_steps, closed)
> > symbol_gaps <- dplyr::filter(symbol_steps, to < 4)
> > symbol_arrows <- tibble::tribble(
> >   ~x, ~y, ~xend, ~yend,
> >   0, 0.62, 2, 0.62,
> >   2, 0.62, 2, 0
> > )
> > arrow_length <- grid::unit(0.1, "inches")
> > arrow_style <- grid::arrow(length = arrow_length)
> > symbol_label <- "Symbol (t)"
> > height_label <- "CDF at t, or uniform number"
> >
> > symbol_plot <-
> >   symbol_steps |>
> >   ggplot2::ggplot() +
> >   ggplot2::aes(y = height) +
> >   ggplot2::geom_segment(
> >     ggplot2::aes(
> >       x = from,
> >       xend = to,
> >       yend = height
> >     )
> >   ) +
> >   ggplot2::geom_point(
> >     data = symbol_dots,
> >     ggplot2::aes(x = from)
> >   ) +
> >   ggplot2::geom_point(
> >     data = symbol_gaps,
> >     ggplot2::aes(x = to),
> >     shape = 21,
> >     fill = "white"
> >   ) +
> >   ggplot2::geom_segment(
> >     data = symbol_arrows,
> >     ggplot2::aes(
> >       x = x,
> >       y = y,
> >       xend = xend,
> >       yend = yend
> >     ),
> >     arrow = arrow_style,
> >     color = "firebrick"
> >   ) +
> >   ggplot2::labs(
> >     x = symbol_label,
> >     y = height_label
> >   )
> >
> > print(symbol_plot)
> > ```
> >
> > [![The CDF of the symbol, with jumps to 0.5, 0.8, and 1 at the symbols 1, 2, and 3. An arrow runs from 0.62 on the vertical axis to the jump at 2, and a second arrow runs down from there to the symbol 2.](simulation_files/figure-html/unnamed-chunk-1-1.png)](simulation_files/figure-html/unnamed-chunk-1-1.png "Figure 1: The CDF of the symbol. At each jump, the closed dot marks the height that the CDF takes. The arrows lead from the uniform number 0.62 to the symbol 2.")
> >
> > Figure 1: The [CDF](cumulative-distributions.llms.md#def-cdf) of the symbol. At each jump, the closed dot marks the height that the CDF takes. The arrows lead from the uniform number $0.62$ to the symbol 2.

> **NOTE:**
>
> **Example 3 (One logarithm turns a uniform number into an exponential one)**
>
> The [exponential distribution with rate](random-variables.llms.md#def-exponential) ${\lambda}$ has the [CDF](cumulative-distributions.llms.md#def-cdf) $1 - \text{e}^{-{\lambda}t}$ for $t \ge 0$, and $0$ for $t < 0$. Take a level $p$ in $(0, 1)$. Find the number $t$ at which the CDF is $p$:
>
> $$\begin{aligned}
> 1 - \text{e}^{-{\lambda}t} &= p \\
> \text{e}^{-{\lambda}t} &= 1 - p
> && \text{(rearrange)} \\
> -{\lambda}t &= {\operatorname{log}\mathopen{}\left\{1 - p\right\}\mathclose{}}
> && \text{(take logarithms)} \\
> t &= -\frac{{\operatorname{log}\mathopen{}\left\{1 - p\right\}\mathclose{}}}{{\lambda}}
> && \text{(divide by } -{\lambda}\text{)}
> \end{aligned}
> \tag{7}$$
>
> The CDF is smaller than $p$ at every smaller number, so this $t$ is the [quantile](cumulative-distributions.llms.md#def-quantile-function) ${\mathbb{Q}\mathopen{}\left(p\right)\mathclose{}}$. Then ${\mathbb{Q}\mathopen{}\left(U\right)\mathclose{}} = -{\operatorname{log}\mathopen{}\left\{1 - U\right\}\mathclose{}} / {\lambda}$ has this [exponential distribution](random-variables.llms.md#def-exponential), by [Theorem 1](#thm-quantile-transform). [Figure 2](#fig-quantile-transform-exponential) compares 10,000 such draws with the [density](random-variables.llms.md#def-pdf), for ${\lambda}= 1$. The bars have a width of 0.25, as a compromise: bars with a width of 1 would hide the steep start of the curve, and bars with a width of 0.05 would be jagged.
>
> > **NOTE:**
> >
> > Show code
> >
> > ``` downlit
> > set.seed(848)
> > uniforms <- stats::runif(10000)
> > exponentials <- -log(1 - uniforms)
> > exponential_draws <- tibble::tibble(value = exponentials)
> > value_label <- "Value (t)"
> > density_label <- "Density"
> >
> > exponential_plot <-
> >   exponential_draws |>
> >   ggplot2::ggplot() +
> >   ggplot2::aes(x = value) +
> >   ggplot2::geom_histogram(
> >     ggplot2::aes(y = ggplot2::after_stat(density)),
> >     binwidth = 0.25,
> >     boundary = 0,
> >     fill = "grey75",
> >     color = "white"
> >   ) +
> >   ggplot2::geom_function(fun = stats::dexp) +
> >   ggplot2::labs(
> >     x = value_label,
> >     y = density_label
> >   )
> >
> > print(exponential_plot)
> > ```
> >
> > [![A histogram of 10,000 simulated values, highest near 0 and falling towards 0 by about 7. A curve for the exponential density runs along the tops of the bars.](simulation_files/figure-html/unnamed-chunk-2-1.png)](simulation_files/figure-html/unnamed-chunk-2-1.png "Figure 2: Histogram of -{\operatorname{log}\mathopen{}\left\{1 - U\right\}\mathclose{}} for 10\,000 simulated uniform numbers U, with the density of the exponential distribution with rate 1 (curve)")
> >
> > Figure 2: Histogram of $-{\operatorname{log}\mathopen{}\left\{1 - U\right\}\mathclose{}}$ for $10\,000$ simulated [uniform](random-variables.llms.md#def-uniform) numbers $U$, with the [density](random-variables.llms.md#def-pdf) of the [exponential distribution with rate](random-variables.llms.md#def-exponential) 1 (curve)

> **NOTE:**
>
> **Exercise 1 (Simulating the largest of ten uniform numbers with one uniform number)**
>
> Let $M$ be the [largest](https://morrison-lab.github.io/mds/algebra-basics.html#def-maximum) of ten [independent](independence.llms.md#def-indpt) variables with the [uniform distribution](random-variables.llms.md#def-uniform) on $\mathopen{}\left[0, 1\right]\mathclose{}$.
>
> Find a [function](https://morrison-lab.github.io/mcs/chapters/functions.html#def-function) of a single uniform variable $U$ that has the same [distribution](random-variables.llms.md#def-distribution) as $M$.

> **NOTE:**
>
> *Solution 1* (Simulating the largest of ten uniform numbers with one uniform number).
>
> Let $U_1, \ldots, U_{10}$ be the ten variables. For $t$ in $\mathopen{}\left[0, 1\right]\mathclose{}$, [Theorem: The CDF of the largest of independent variables is the product of their CDFs](largest-smallest.llms.md#thm-cdf-largest) gives the [CDF](cumulative-distributions.llms.md#def-cdf) of $M$:
>
> $$\begin{aligned}
> {\Pr\mathopen{}\left(M \le t\right)\mathclose{}}
> &= \prod_{i=1}^{10} {\Pr\mathopen{}\left(U_i \le t\right)\mathclose{}}
> && \text{(independence)} \\
> &= t^{10}
> && \text{(uniform CDF)}
> \end{aligned}
> \tag{8}$$
>
> Take a level $p$ in $(0, 1)$. On $\mathopen{}\left[0, 1\right]\mathclose{}$, the CDF $t^{10}$ reaches $p$ first at $t = p^{1/10}$, so this number is the [quantile](cumulative-distributions.llms.md#def-quantile-function) at level $p$. [Theorem 1](#thm-quantile-transform) then shows that $U^{1/10}$ has the [distribution](random-variables.llms.md#def-distribution) of $M$.

# 2 Turning a variable back into a uniform number

> **NOTE:**
>
> **Theorem 2 (The CDF of a variable, at the variable itself, is uniform if the CDF is continuous)**
>
> Let $X$ be a [random variable](random-variables.llms.md#def-random-variable) whose [CDF](cumulative-distributions.llms.md#def-cdf) $\mathbb{F}$ is a [continuous function](https://morrison-lab.github.io/mds/calculus-integration.html#def-continuous). The random variable ${\mathbb{F}\mathopen{}\left(X\right)\mathclose{}}$ has the [uniform distribution](random-variables.llms.md#def-uniform) on $\mathopen{}\left[0, 1\right]\mathclose{}$ [\[2\]](#ref-wikipedia_probability_integral_transform):
>
> $${\Pr\mathopen{}\left({\mathbb{F}\mathopen{}\left(X\right)\mathclose{}} \le p\right)\mathclose{}} = p, \quad p \in (0, 1)
> \tag{9}$$

> **NOTE:**
>
> *Proof*. Take $p$ in $(0, 1)$, and let $\mathbb{Q}$ be the [quantile function](cumulative-distributions.llms.md#def-quantile-function) of $X$.
>
> First find the [CDF](cumulative-distributions.llms.md#def-cdf) at ${\mathbb{Q}\mathopen{}\left(p\right)\mathclose{}}$. It is at least $p$, by [Lemma 1](#lem-quantile-cdf) with $t = {\mathbb{Q}\mathopen{}\left(p\right)\mathclose{}}$. The same [lemma](https://morrison-lab.github.io/mcs/chapters/direct-proof.html#def-lemma) shows that ${\mathbb{F}\mathopen{}\left(t\right)\mathclose{}}$ is less than $p$ at each $t < {\mathbb{Q}\mathopen{}\left(p\right)\mathclose{}}$. Let $t$ increase to ${\mathbb{Q}\mathopen{}\left(p\right)\mathclose{}}$. The CDF is a [continuous function](https://morrison-lab.github.io/mds/calculus-integration.html#def-continuous), so its value at ${\mathbb{Q}\mathopen{}\left(p\right)\mathclose{}}$ is at most $p$. Together, these two facts give:
>
> $${\mathbb{F}\mathopen{}\left({\mathbb{Q}\mathopen{}\left(p\right)\mathclose{}}\right)\mathclose{}} = p
> \tag{10}$$
>
> For a positive number $h$, the [probability](probability-basics.llms.md#def-probability) ${\Pr\mathopen{}\left(X = x\right)\mathclose{}}$ is at most ${\mathbb{F}\mathopen{}\left(x\right)\mathclose{}} - {\mathbb{F}\mathopen{}\left(x - h\right)\mathclose{}}$, by [Theorem: An event has at least the probability of every event inside it](probability-basics.llms.md#thm-prob-monotone). This [difference](https://morrison-lab.github.io/mds/algebra-basics.html#def-signed-difference) goes to $0$ with $h$, because the CDF has no jumps. So $X$ takes each single value $x$ with probability $0$:
>
> $$\begin{aligned}
> {\Pr\mathopen{}\left({\mathbb{F}\mathopen{}\left(X\right)\mathclose{}} < p\right)\mathclose{}}
> &= {\Pr\mathopen{}\left(X < {\mathbb{Q}\mathopen{}\left(p\right)\mathclose{}}\right)\mathclose{}}
> && \text{(}\href{#lem-quantile-cdf}{\text{Lemma~1}}\text{)} \\
> &= {\Pr\mathopen{}\left(X \le {\mathbb{Q}\mathopen{}\left(p\right)\mathclose{}}\right)\mathclose{}}
> && \text{(} {\Pr\mathopen{}\left(X = {\mathbb{Q}\mathopen{}\left(p\right)\mathclose{}}\right)\mathclose{}} = 0 \text{)} \\
> &= {\mathbb{F}\mathopen{}\left({\mathbb{Q}\mathopen{}\left(p\right)\mathclose{}}\right)\mathclose{}}
> && \text{(definition of the CDF)} \\
> &= p
> && \text{(}\href{#eq-prf-cdf-uniform-quantile}{\text{Equation~10}}\text{)}
> \end{aligned}
> \tag{11}$$
>
> The [event](probability-basics.llms.md#def-event) ${\mathopen{}\left\{{\mathbb{F}\mathopen{}\left(X\right)\mathclose{}} \le p\right\}\mathclose{}}$ contains the event ${\mathopen{}\left\{{\mathbb{F}\mathopen{}\left(X\right)\mathclose{}} < p\right\}\mathclose{}}$. [For every](https://morrison-lab.github.io/mcs/chapters/predicates-quantifiers.html#def-universal-quantifier) $u$ in $(p, 1)$, the event ${\mathopen{}\left\{{\mathbb{F}\mathopen{}\left(X\right)\mathclose{}} < u\right\}\mathclose{}}$ contains both. So [Theorem: An event has at least the probability of every event inside it](probability-basics.llms.md#thm-prob-monotone) gives:
>
> $$\begin{aligned}
> p
> &= {\Pr\mathopen{}\left({\mathbb{F}\mathopen{}\left(X\right)\mathclose{}} < p\right)\mathclose{}}
> && \text{(}\href{#eq-prf-cdf-uniform}{\text{Equation~11}}\text{)} \\
> &\le {\Pr\mathopen{}\left({\mathbb{F}\mathopen{}\left(X\right)\mathclose{}} \le p\right)\mathclose{}}
> && \text{(a larger event)} \\
> &\le {\Pr\mathopen{}\left({\mathbb{F}\mathopen{}\left(X\right)\mathclose{}} < u\right)\mathclose{}}
> && \text{(a larger event)} \\
> &= u
> && \text{(}\href{#eq-prf-cdf-uniform}{\text{Equation~11}}\text{ at } u \text{)}
> \end{aligned}
> \tag{12}$$
>
> The number $u$ can be as close to $p$ as we like, so the probability in the second line is $p$. The variable ${\mathbb{F}\mathopen{}\left(X\right)\mathclose{}}$ is always in $\mathopen{}\left[0, 1\right]\mathclose{}$, and the [probability](probability-basics.llms.md#def-probability) that it is at most $0$ is smaller than every positive $p$, so this probability is $0$. The CDF of ${\mathbb{F}\mathopen{}\left(X\right)\mathclose{}}$ therefore agrees at every number with the CDF of the [uniform distribution](random-variables.llms.md#def-uniform) on $\mathopen{}\left[0, 1\right]\mathclose{}$, and the [CDF determines the distribution](cumulative-distributions.llms.md#thm-cdf-characterizes).

> **NOTE:**
>
> **Example 4 (The CDF at a Gaussian variable is uniform, unlike the CDF at a coin flip)**
>
> Let $X$ be a [standard Gaussian](random-variables.llms.md#def-normal) variable with [CDF](cumulative-distributions.llms.md#def-cdf) $\mathbb{F}$. This CDF is a [continuous function](https://morrison-lab.github.io/mds/calculus-integration.html#def-continuous), so ${\mathbb{F}\mathopen{}\left(X\right)\mathclose{}}$ has the [uniform distribution](random-variables.llms.md#def-uniform) on $\mathopen{}\left[0, 1\right]\mathclose{}$, by [Theorem 2](#thm-cdf-uniform). For instance, ${\mathbb{F}\mathopen{}\left(X\right)\mathclose{}}$ is at most $0.05$ with [probability](probability-basics.llms.md#def-probability) $0.05$.
>
> Now let $X$ be a fair coin flip with the values $0$ and $1$. Its CDF jumps to $0.5$ at $0$, and to $1$ at $1$. So ${\mathbb{F}\mathopen{}\left(X\right)\mathclose{}}$ takes only the values $0.5$ and $1$, each with probability $0.5$:
>
> $${\Pr\mathopen{}\left({\mathbb{F}\mathopen{}\left(X\right)\mathclose{}} \le 0.05\right)\mathclose{}} = 0 \ne 0.05
> \tag{13}$$
>
> [Theorem 2](#thm-cdf-uniform) does not apply here, because this CDF has jumps.

# 3 Borrowing draws from another distribution

> **NOTE:**
>
> **Theorem 3 (An expectation under one distribution is a weighted expectation under another)**
>
> Let $p$ and $q$ be two [probability mass functions](random-variables.llms.md#def-pmf) on the same values, or two [probability density functions](random-variables.llms.md#def-pdf). Let $h$ be a [function](https://morrison-lab.github.io/mcs/chapters/functions.html#def-function) whose [expectation](expectation.llms.md#def-expectation) under $p$ is a [real number](https://morrison-lab.github.io/mcs/chapters/sets.html#def-real-numbers). Suppose that $q(x)$ is positive at every $x$ where $h(x) \, p(x)$ is not $0$. Count the [ratio](https://morrison-lab.github.io/mds/algebra-sums.html#def-ratio) $p(x) / q(x)$ as $0$ where $q(x)$ is $0$. The [expectation of](expectation.llms.md#def-expectation) $h(X)$ under $p$ is the expectation under $q$ of $h(X)$ times the ratio $p(X) / q(X)$ [\[3, Sec. 9.1\]](#ref-owen2013montecarlo):
>
> $${\mathbb{E}_{X \sim p}\mathopen{}\left[h(X)\right]\mathclose{}} = {\mathbb{E}_{X \sim q}\mathopen{}\left[h(X) \, \frac{p(X)}{q(X)}\right]\mathclose{}}
> \tag{14}$$

> **NOTE:**
>
> *Proof*. Take two [mass functions](random-variables.llms.md#def-pmf) first. Under $q$, the variable $X$ takes only values with $q(x) > 0$:
>
> $$\begin{aligned}
> & {\mathbb{E}_{X \sim q}\mathopen{}\left[h(X) \, \frac{p(X)}{q(X)}\right]\mathclose{}} \\
> &= \sum_{x : q(x) > 0} h(x) \, \frac{p(x)}{q(x)} \, q(x)
> && \text{(expectation of a function of } X \text{)} \\
> &= \sum_{x : q(x) > 0} h(x) \, p(x)
> && \text{(cancel } q(x) \text{)} \\
> &= \sum_x h(x) \, p(x)
> && \text{(the other terms are } 0 \text{)} \\
> &= {\mathbb{E}_{X \sim p}\mathopen{}\left[h(X)\right]\mathclose{}}
> && \text{(expectation of a function of } X \text{)}
> \end{aligned}
> \tag{15}$$
>
> The first and last lines use the [law of the unconscious statistician](expectation.llms.md#thm-lotus). The same lines with $\mathopen{}\left|h\right|\mathclose{}$ in place of $h$ show that the [expectation](expectation.llms.md#def-expectation) under $q$ is a [real number](https://morrison-lab.github.io/mcs/chapters/sets.html#def-real-numbers) too. For two [densities](random-variables.llms.md#def-pdf), the same lines hold with [integrals](https://morrison-lab.github.io/mds/measures-integrals.html#def-integral) in place of the [sums](https://morrison-lab.github.io/mds/algebra-sums.html#def-summation).

> **NOTE:**
>
> **Example 5 (Flips of a biased coin give the payout of a fair one)**
>
> A game pays 10 dollars for heads and nothing for tails. With a fair coin, the [expectation of](expectation.llms.md#def-expectation) the payout $h(X)$ is $5$ dollars.
>
> Flip a biased coin instead, which shows heads with [probability](probability-basics.llms.md#def-probability) $0.9$. The weight of a flip is its probability under the fair coin divided by its probability under the biased coin. So heads has weight $\frac{0.5}{0.9}$, and tails has weight $\frac{0.5}{0.1}$. The expectation of the weighted payout is again $5$ dollars:
>
> $$0.9 \cdot 10 \cdot\frac{0.5}{0.9} + 0.1 \cdot 0 \cdot\frac{0.5}{0.1} = 5
> \tag{16}$$

> **NOTE:**
>
> **Definition 1 (Importance sampling)**
>
> Let $p$, $q$, and $h$ be as in [Theorem 3](#thm-importance-sampling), and let $X_1, \ldots, X_n$ be [IID](independence.llms.md#def-iid) draws from $q$. **Importance sampling** is the method that estimates the [expectation of](expectation.llms.md#def-expectation) $h(X)$ under $p$ by an [average](https://morrison-lab.github.io/lads/linear-algebra-vectors.html#def-mean) $A_n$ of the values $h(X_i)$, each weighted by the [ratio](https://morrison-lab.github.io/mds/algebra-sums.html#def-ratio) of $p$ to $q$ [\[4\]](#ref-wikipedia_importance_sampling):
>
> $$A_n \stackrel{\text{def}}{=}\frac{1}{n}\sum_{i=1}^nh(X_i) \, \frac{p(X_i)}{q(X_i)}
> \tag{17}$$

> **NOTE:**
>
> **Example 6 (Ten thousand draws find a probability of 3 in 100,000)**
>
> A [standard Gaussian](random-variables.llms.md#def-normal) variable is larger than $4$ with [probability](probability-basics.llms.md#def-probability) about $0.0000317$. Ten thousand standard Gaussian draws contain no such value at all with probability about $0.73$.
>
> Draw instead from $q$, the [Gaussian density](random-variables.llms.md#def-normal) with mean $4$ and [variance](variance-covariance.llms.md#def-variance) $1$. About half of these draws are larger than $4$. With $p$ the [standard Gaussian density](random-variables.llms.md#def-normal), each draw $x$ has this weight:
>
> $$\begin{aligned}
> \frac{p(x)}{q(x)}
> &= \frac{\text{e}^{-x^2 / 2}}{\text{e}^{-(x - 4)^2 / 2}}
> && \text{(the constants cancel)} \\
> &= \text{e}^{-x^2 / 2 + (x - 4)^2 / 2}
> && \text{(subtract exponents)} \\
> &= \text{e}^{8 - 4x}
> && \text{(expand the square)}
> \end{aligned}
> \tag{18}$$
>
> [Definition 1](#def-importance-sampling) with $h(x) = \mathbb{1}_{{\mathopen{}\left\{x > 4\right\}\mathclose{}}}$ adds up the weights of the draws larger than $4$, and takes the [ratio](https://morrison-lab.github.io/mds/algebra-sums.html#def-ratio) of this total to the number of all draws. [Figure 3](#fig-importance-sampling) compares the two kinds of estimate.
>
> > **NOTE:**
> >
> > Show code
> >
> > ``` downlit
> > set.seed(8480)
> > n_runs <- 5
> > n_draws <- 10000
> > run_numbers <- seq_len(n_runs)
> > draw_numbers <- seq_len(n_draws)
> > tail_probability <- stats::pnorm(4, lower.tail = FALSE)
> > centers <- c(0, 4)
> > panel_names <- c(
> >   "Standard Gaussian draws",
> >   "Draws centered at 4, with weights"
> > )
> > shown_range <- c(0, 5)
> >
> > tail_estimates <-
> >   tidyr::expand_grid(
> >     center = centers,
> >     run = run_numbers,
> >     draw = draw_numbers
> >   ) |>
> >   dplyr::mutate(
> >     noise = stats::rnorm(dplyr::n()),
> >     value = center + noise,
> >     weight = exp(center^2 / 2 - center * value),
> >     term = weight * (value > 4)
> >   ) |>
> >   dplyr::mutate(
> >     estimate = cumsum(term) / draw,
> >     .by = c("center", "run")
> >   ) |>
> >   dplyr::mutate(
> >     Run = factor(run),
> >     multiple = estimate / tail_probability,
> >     panel = factor(
> >       center,
> >       labels = panel_names
> >     )
> >   )
> >
> > draws_label <- "Number of draws (n)"
> > estimate_label <- "Estimate / exact probability"
> >
> > tail_plot <-
> >   tail_estimates |>
> >   dplyr::filter(draw >= 100) |>
> >   ggplot2::ggplot() +
> >   ggplot2::aes(
> >     x = draw,
> >     y = multiple,
> >     color = Run
> >   ) +
> >   ggplot2::geom_hline(
> >     yintercept = 1,
> >     linetype = "dashed"
> >   ) +
> >   ggplot2::geom_line() +
> >   ggplot2::facet_wrap("panel") +
> >   ggplot2::coord_cartesian(ylim = shown_range) +
> >   ggplot2::theme(legend.position = "bottom") +
> >   ggplot2::labs(
> >     x = draws_label,
> >     y = estimate_label
> >   )
> >
> > print(tail_plot)
> > ```
> >
> > [![Two panels of estimates, as multiples of the exact probability, against the number of draws from 100 to 10,000, with five runs in each. With standard Gaussian draws, three lines stay at 0 throughout. The other two jump above 5 at their first value above 4, and then fall together to about 3.2. With draws centered at 4, all five lines settle near the dashed line at 1.](simulation_files/figure-html/unnamed-chunk-3-1.png)](simulation_files/figure-html/unnamed-chunk-3-1.png "Figure 3: Estimates of the probability that a standard Gaussian variable is larger than 4, in five runs of each kind, divided by the exact probability. An exact estimate lies on the dashed line. Estimates of more than five times the probability are outside the panel. In the left panel, three runs find no value above 4 and lie on top of each other at 0. The other two find one value each.")
> >
> > Figure 3: Estimates of the [probability](probability-basics.llms.md#def-probability) that a [standard Gaussian](random-variables.llms.md#def-normal) variable is larger than $4$, in five runs of each kind, divided by the exact probability. An exact estimate lies on the dashed line. Estimates of more than five times the probability are outside the panel. In the left panel, three runs find no value above $4$ and lie on top of each other at $0$. The other two find one value each.

> **NOTE:**
>
> **Exercise 2 (Averaging the weights)**
>
> Let $p$ and $q$ be two [probability mass functions](random-variables.llms.md#def-pmf) on the same values, or two [probability density functions](random-variables.llms.md#def-pdf). Suppose that $q(x)$ is positive at every $x$ where $p(x)$ is positive.
>
> Find the [expectation of](expectation.llms.md#def-expectation) the weight $p(X) / q(X)$ when $X$ is drawn from $q$.

> **NOTE:**
>
> *Solution 2* (Averaging the weights).
>
> Take the [constant function](https://morrison-lab.github.io/mds/algebra-polynomials.html#def-constant-function) $h(x) = 1$ in [Theorem 3](#thm-importance-sampling):
>
> $$\begin{aligned}
> {\mathbb{E}_{X \sim q}\mathopen{}\left[\frac{p(X)}{q(X)}\right]\mathclose{}}
> &= {\mathbb{E}_{X \sim p}\mathopen{}\left[1\right]\mathclose{}}
> && \text{(}\href{#eq-importance-sampling}{\text{Equation~14}}\text{)} \\
> &= 1
> && \text{(expectation of a constant)}
> \end{aligned}
> \tag{19}$$

# 4 Choosing the distribution to draw from

> **NOTE:**
>
> **Theorem 4 (The variance of an importance sampling average depends on the weights where the function is not zero)**
>
> Let $p$, $q$, and $h$ be as in [Theorem 3](#thm-importance-sampling), and let $\mu$ be the [expectation of](expectation.llms.md#def-expectation) $h(X)$ under $p$. Suppose that ${\mathbb{E}_{X \sim p}\mathopen{}\left[h(X)^2 \, p(X) / q(X)\right]\mathclose{}}$ is less than $\infty$. Let $A_n$ be the average in [Definition 1](#def-importance-sampling). Its [expectation](expectation.llms.md#def-expectation) ${\mathbb{E}\mathopen{}\left[A_n\right]\mathclose{}}$ is $\mu$, and its [variance](variance-covariance.llms.md#def-variance) ${\operatorname{Var}\mathopen{}\left(A_n\right)\mathclose{}}$ is this multiple of $\frac{1}{n}$ [\[3, Sec. 9.1\]](#ref-owen2013montecarlo):
>
> $${\operatorname{Var}\mathopen{}\left(A_n\right)\mathclose{}}
> = \frac{1}{n} \mathopen{}\left({\mathbb{E}_{X \sim p}\mathopen{}\left[h(X)^2 \, \frac{p(X)}{q(X)}\right]\mathclose{}} - \mu^2\right)\mathclose{}
> \tag{20}$$

> **NOTE:**
>
> *Proof*. Each term $Y_i \stackrel{\text{def}}{=}h(X_i) \, p(X_i) / q(X_i)$ has the [expectation](expectation.llms.md#def-expectation) $\mu$, as [Theorem 3](#thm-importance-sampling) shows. Apply [Theorem 3](#thm-importance-sampling) again, to the [function](https://morrison-lab.github.io/mcs/chapters/functions.html#def-function) $h(x)^2 \, p(x) / q(x)$ in place of $h$:
>
> $$\begin{aligned}
> {\mathbb{E}\mathopen{}\left[Y_i^2\right]\mathclose{}}
> &= {\mathbb{E}_{X \sim q}\mathopen{}\left[h(X)^2 \, \frac{p(X)}{q(X)} \cdot\frac{p(X)}{q(X)}\right]\mathclose{}}
> && \text{(square)} \\
> &= {\mathbb{E}_{X \sim p}\mathopen{}\left[h(X)^2 \, \frac{p(X)}{q(X)}\right]\mathclose{}}
> && \text{(}\href{#thm-importance-sampling}{\text{Theorem~3}}\text{)}
> \end{aligned}
> \tag{21}$$
>
> The [variance](variance-covariance.llms.md#def-variance) of $Y_i$ is ${\mathbb{E}\mathopen{}\left[Y_i^2\right]\mathclose{}} - \mu^2$, by [Theorem: Simplified expression for variance](variance-covariance.llms.md#thm-variance). The average $A_n$ is the [sum](https://morrison-lab.github.io/mds/algebra-sums.html#def-summation) of the terms $\frac{1}{n} Y_i$, so ${\mathbb{E}\mathopen{}\left[A_n\right]\mathclose{}} = \mu$ by [Lemma: Linearity of expectation for finite sums](expectation.llms.md#lem-linearity-finite-sum).
>
> For two different draws $X_i$ and $X_j$, the [independence](independence.llms.md#def-indpt) makes $q(x) \, q(y)$ their [joint density](joint-conditional.llms.md#def-joint-pdf) or [joint mass function](joint-conditional.llms.md#def-joint-pmf). Take [densities](random-variables.llms.md#def-pdf):
>
> $$\begin{aligned}
> & {\mathbb{E}\mathopen{}\left[Y_i Y_j\right]\mathclose{}} \\
> &= \int \mathopen{}\left(\int h(x) \, \frac{p(x)}{q(x)} \cdot h(y) \, \frac{p(y)}{q(y)} \, q(x) \, q(y) \, dy\right)\mathclose{} dx
> && \text{(Fubini)} \\
> &= \mathopen{}\left(\int h(x) \, \frac{p(x)}{q(x)} \, q(x) \, dx\right)\mathclose{}
> \mathopen{}\left(\int h(y) \, \frac{p(y)}{q(y)} \, q(y) \, dy\right)\mathclose{}
> && \text{(factor out)} \\
> &= {\mathbb{E}\mathopen{}\left[Y_i\right]\mathclose{}} \, {\mathbb{E}\mathopen{}\left[Y_j\right]\mathclose{}}
> && \text{(LOTUS)} \\
> &= \mu^2
> && \text{(each is } \mu\text{)}
> \end{aligned}
> \tag{22}$$
>
> The first line is [Corollary: Joint-distribution form (without independence; corollary of Fubini–Tonelli)](fubini-tonelli.llms.md#cor-fubini-joint). Its [condition](https://morrison-lab.github.io/mcs/chapters/propositional-logic.html#def-predicate) (b) holds, because the same lines with [absolute values](https://morrison-lab.github.io/mds/algebra-basics.html#def-absolute-value) give a product of two [real numbers](https://morrison-lab.github.io/mcs/chapters/sets.html#def-real-numbers). For [mass functions](random-variables.llms.md#def-pmf), sums replace the [integrals](https://morrison-lab.github.io/mds/measures-integrals.html#def-integral).
>
> So the [covariance](covariance.llms.md#def-cov) of $Y_i$ and $Y_j$ is $\mu^2 - \mu\cdot\mu= 0$, by [Theorem: Alternative formula for covariance](covariance.llms.md#thm-alt-cov). Use [Theorem: Variance of a linear combination](covariance-matrix.llms.md#thm-var-lincom) with every $a_i = \frac{1}{n}$. Only the $n$ variances are left:
>
> $$\begin{aligned}
> {\operatorname{Var}\mathopen{}\left(A_n\right)\mathclose{}}
> &= \sum_{i=1}^n\frac{1}{n^2} \, {\operatorname{Var}\mathopen{}\left(Y_i\right)\mathclose{}}
> && \text{(the covariances are } 0 \text{)} \\
> &= \frac{1}{n} \, {\operatorname{Var}\mathopen{}\left(Y_1\right)\mathclose{}}
> && \text{(} n \text{ equal terms)} \\
> &= \frac{1}{n} \mathopen{}\left({\mathbb{E}\mathopen{}\left[Y_1^2\right]\mathclose{}} - \mu^2\right)\mathclose{}
> && \text{(variance of } Y_1 \text{)}
> \end{aligned}
> \tag{23}$$

> **NOTE:**
>
> **Example 7 (The shifted draws do the work of 7000 times as many direct draws)**
>
> Compare the two kinds of estimate of [Example 6](#exm-importance-sampling), with $\mu\approx 3.167 \times 10^{-5}$.
>
> **Direct draws.** Every weight is $1$. The values of $h$ are $0$ and $1$, so $h$ is its own [square](https://morrison-lab.github.io/mds/algebra-basics.html#def-square). Then [Theorem 4](#thm-importance-variance) with $q = p$ gives a [variance](variance-covariance.llms.md#def-variance) of $(\mu- \mu^2) / n$, which is about $3.17 \times 10^{-5} / n$.
>
> **Draws centered at 4.** The weight is $\text{e}^{8 - 4x}$:
>
> $$\begin{aligned}
> {\mathbb{E}_{X \sim p}\mathopen{}\left[h(X)^2 \, \frac{p(X)}{q(X)}\right]\mathclose{}}
> &= \int_4^\infty \frac{\text{e}^{-x^2 / 2}}{\sqrt{2 \pi}} \, \text{e}^{8 - 4x} \, dx
> && \text{(}\href{#eq-exm-importance-weight}{\text{Equation~18}}\text{)} \\
> &= \text{e}^{16} \int_4^\infty \frac{\text{e}^{-(x + 4)^2 / 2}}{\sqrt{2 \pi}} \, dx
> && \text{(complete the square)} \\
> &= \text{e}^{16} \, {\Pr\mathopen{}\left(X > 8\right)\mathclose{}}
> && \text{(shift by 4)} \\
> &\approx 5.53 \times 10^{-9}
> && \text{(compute)}
> \end{aligned}
> \tag{24}$$
>
> Here $X$ is a [standard Gaussian](random-variables.llms.md#def-normal) variable. Subtract $\mu^2 \approx 1.00 \times 10^{-9}$: the variance is about $4.52 \times 10^{-9} / n$. The [ratio](https://morrison-lab.github.io/mds/algebra-sums.html#def-ratio) of the two variances is about $7000$.

> **NOTE:**
>
> **Corollary 1 (The variance of the weight is an exponential of the Rényi divergence of order 2, minus 1)**
>
> Let $p$ and $q$ be [probability mass functions](random-variables.llms.md#def-pmf) on ${\mathopen{}\left\{1, \ldots, K\right\}\mathclose{}}$, all of whose values are positive. For $X$ drawn from $q$, the [variance](variance-covariance.llms.md#def-variance) of the weight $p(X) / q(X)$ is the [exponential](https://morrison-lab.github.io/mds/algebra-exponentials.html#def-exponential-function) of the [Rényi divergence](divergences.llms.md#def-renyi-divergence) of order $2$ of $q$ from $p$, minus $1$:
>
> $${\operatorname{Var}\mathopen{}\left(\frac{p(X)}{q(X)}\right)\mathclose{}} = {\operatorname{exp}\mathopen{}\left\{{D_{2}\mathopen{}\left(p \,\Vert\, q\right)\mathclose{}}\right\}\mathclose{}} - 1
> \tag{25}$$

> **NOTE:**
>
> *Proof*. Use [Theorem 4](#thm-importance-variance) with $n = 1$ and $h(x) = 1$, so that $\mu= 1$. The last line uses [Definition: Rényi divergence](divergences.llms.md#def-renyi-divergence) with $\alpha = 2$:
>
> $$\begin{aligned}
> {\operatorname{Var}\mathopen{}\left(\frac{p(X)}{q(X)}\right)\mathclose{}}
> &= {\mathbb{E}_{X \sim p}\mathopen{}\left[\frac{p(X)}{q(X)}\right]\mathclose{}} - 1
> && \text{(}\href{#eq-importance-variance}{\text{Equation~20}}\text{)} \\
> &= {\operatorname{exp}\mathopen{}\left\{{D_{2}\mathopen{}\left(p \,\Vert\, q\right)\mathclose{}}\right\}\mathclose{}} - 1
> && \text{(definition of } {D_{2}\mathopen{}\left(p \,\Vert\, q\right)\mathclose{}} \text{)}
> \end{aligned}
> \tag{26}$$

> **NOTE:**
>
> **Example 8 (Draws from a coin that rarely shows tails give uneven weights)**
>
> Let $p$ be the [mass function](random-variables.llms.md#def-pmf) of a fair coin. Draw from a coin $q$ that shows heads with [probability](probability-basics.llms.md#def-probability) $0.9$. The weight of heads is $\frac{0.5}{0.9}$. The weight of tails is $\frac{0.5}{0.1}$:
>
> $$\begin{aligned}
> {\operatorname{Var}\mathopen{}\left(\frac{p(X)}{q(X)}\right)\mathclose{}}
> &= 0.5 \cdot\frac{0.5}{0.9} + 0.5 \cdot\frac{0.5}{0.1} - 1 \\
> &\approx 1.78
> \end{aligned}
> \tag{27}$$
>
> With heads at probability $0.6$ instead, the same calculation gives about $0.04$. Weights with a large [variance](variance-covariance.llms.md#def-variance) can still give an estimate with a small one. The weights in [Example 7](#exm-importance-variance) vary far more than the weights here. The estimate there still has a variance about $7000$ times smaller than direct draws give, because its $q$ draws often where $h$ is not $0$.

> **NOTE:**
>
> **Example 9 (Draws from a narrow bell curve give weights with an infinite second moment)**
>
> Let $p$ be the [standard Gaussian density](random-variables.llms.md#def-normal), and let $q$ be the [Gaussian density](random-variables.llms.md#def-normal) with mean $0$ and [variance](variance-covariance.llms.md#def-variance) $\frac{1}{4}$. The weight grows quickly with $x$:
>
> $$\begin{aligned}
> \frac{p(x)}{q(x)}
> &= \frac{\text{e}^{-x^2 / 2}}{2 \, \text{e}^{-2 x^2}}
> && \text{(} 2 \text{ is one over the square root of } \tfrac{1}{4} \text{)} \\
> &= \tfrac{1}{2} \, \text{e}^{3 x^2 / 2}
> && \text{(subtract exponents)}
> \end{aligned}
> \tag{28}$$
>
> The [expectation of](expectation.llms.md#def-expectation) the weight is $1$ under $q$. But the expectation of its [square](https://morrison-lab.github.io/mds/algebra-basics.html#def-square) is infinite:
>
> $$\begin{aligned}
> {\mathbb{E}_{X \sim q}\mathopen{}\left[\mathopen{}\left(\frac{p(X)}{q(X)}\right)\mathclose{}^2\right]\mathclose{}}
> &= \int \frac{p(x)}{q(x)} \, p(x) \, dx
> && \text{(cancel one } q(x) \text{)} \\
> &= \int \tfrac{1}{2} \, \text{e}^{3 x^2 / 2} \cdot\frac{\text{e}^{-x^2 / 2}}{\sqrt{2 \pi}} \, dx
> && \text{(}\href{#eq-exm-importance-infinite-weight}{\text{Equation~28}}\text{)} \\
> &= \int \frac{\text{e}^{x^2}}{2 \sqrt{2 \pi}} \, dx
> && \text{(add exponents)} \\
> &= \infty
> && \text{(the integrand grows)}
> \end{aligned}
> \tag{29}$$
>
> So the weight has no variance in the sense of [Definition: Variance](variance-covariance.llms.md#def-variance), and [Theorem 4](#thm-importance-variance) does not apply to an [average](https://morrison-lab.github.io/lads/linear-algebra-vectors.html#def-mean) of weights. One draw far from $0$ can move such an average noticeably, even after many draws.
>
> If $h(x)$ is not $0$ far from $0$, choose a $q$ that falls no faster than $p$ there. The weights far from $0$ then stay below a fixed number.

# Definitions on this page

- [Definition 1 (Importance sampling)](#def-importance-sampling)

# References

\[1\]

Wikipedia contributors, “Inverse transform sampling — Wikipedia, the free encyclopedia.” 2027. Available: <https://en.wikipedia.org/wiki/Inverse_transform_sampling>

\[2\]

Wikipedia contributors, “Probability integral transform — Wikipedia, the free encyclopedia.” 2027. Available: <https://en.wikipedia.org/wiki/Probability_integral_transform>

\[3\]

A. B. Owen, “Monte Carlo theory, methods and examples.” 2013. Available: <https://artowen.su.domains/mc/>

\[4\]

Wikipedia contributors, “Importance sampling — Wikipedia, the free encyclopedia.” 2027. Available: <https://en.wikipedia.org/wiki/Importance_sampling>

Back to top
