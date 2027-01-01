# Simulating random variables

Code

Published

Last modified: 2027-01-01 09:23:47 (PST)

A computer draws numbers that behave like [uniform](random-variables.llms.md#def-uniform) numbers between 0 and 1. This page turns such numbers into draws from any other [distribution](random-variables.llms.md#def-distribution).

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
> Let $U_1, \ldots, U_{10}$ be the ten variables. For $t$ in $\mathopen{}\left[0, 1\right]\mathclose{}$, the [CDF](cumulative-distributions.llms.md#def-cdf) of $M$ is:
>
> $$\begin{aligned}
> {\Pr\mathopen{}\left(M \le t\right)\mathclose{}}
> &= {\Pr\mathopen{}\left(U_1 \le t, \ldots, U_{10} \le t\right)\mathclose{}}
> && \text{(the largest is at most } t \text{)} \\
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
> For a positive number $h$, the [probability](probability-basics.llms.md#def-probability) ${\Pr\mathopen{}\left(X = x\right)\mathclose{}}$ is at most ${\mathbb{F}\mathopen{}\left(x\right)\mathclose{}} - {\mathbb{F}\mathopen{}\left(x - h\right)\mathclose{}}$. This [difference](https://morrison-lab.github.io/mds/algebra-basics.html#def-signed-difference) goes to $0$ with $h$, because the CDF has no jumps. So $X$ takes each single value $x$ with probability $0$:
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
> The [event](probability-basics.llms.md#def-event) ${\mathopen{}\left\{{\mathbb{F}\mathopen{}\left(X\right)\mathclose{}} \le p\right\}\mathclose{}}$ is at least as large as ${\mathopen{}\left\{{\mathbb{F}\mathopen{}\left(X\right)\mathclose{}} < p\right\}\mathclose{}}$. [For every](https://morrison-lab.github.io/mcs/chapters/predicates-quantifiers.html#def-universal-quantifier) $u$ in $(p, 1)$:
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

# References

\[1\]

Wikipedia contributors, “Inverse transform sampling — Wikipedia, the free encyclopedia.” 2027. Available: <https://en.wikipedia.org/wiki/Inverse_transform_sampling>

\[2\]

Wikipedia contributors, “Probability integral transform — Wikipedia, the free encyclopedia.” 2027. Available: <https://en.wikipedia.org/wiki/Probability_integral_transform>

Back to top
