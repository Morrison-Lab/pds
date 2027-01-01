# Moments

Code

- [Show All Code](javascript:void(0))

- [Hide All Code](javascript:void(0))

- 

  ------------------------------------------------------------------------

- [View Source](javascript:void(0))

Published

Last modified: 2027-01-01 04:22:18 (PST)

# 1 Powers of a random variable

> **NOTE:**
>
> **Definition 1 (Raw moment)** The $k$-th raw moment of a [random variable](random-variables.llms.md#def-random-variable) $X$, for a [positive integer](https://morrison-lab.github.io/mcs/chapters/sets.html#def-positive-integer) $k$ with ${\mathbb{E}\mathopen{}\left[\mathopen{}\left|X\right|\mathclose{}^k\right]\mathclose{}} < \infty$, is the [expectation](expectation.llms.md#def-expectation) of $X^k$:
>
> $${\mathbb{E}\mathopen{}\left[X^k\right]\mathclose{}}$$

> **NOTE:**
>
> **Example 1 (Raw moments of a die roll)** Let $X$ be the number shown by one roll of a fair six-sided die, so that $\mathbb{P}(X = x) = 1/6$ for each $x \in {\mathopen{}\left\{1, 2, 3, 4, 5, 6\right\}\mathclose{}}$. The first [raw moment](#def-moment) is the [expectation](expectation.llms.md#def-expectation) ${\mathbb{E}\mathopen{}\left[X\right]\mathclose{}}$, and the second is ${\mathbb{E}\mathopen{}\left[X^2\right]\mathclose{}}$:
>
> $$\begin{aligned}
> {\mathbb{E}\mathopen{}\left[X\right]\mathclose{}}
> &= \sum_{x=1}^{6} x \cdot\frac{1}{6}
> && \text{(average the faces)} \\
> &= \frac{21}{6}
> && \text{(add the six faces)} \\
> &= \frac{7}{2}
> && \text{(simplify)} \\
> {\mathbb{E}\mathopen{}\left[X^2\right]\mathclose{}}
> &= \sum_{x=1}^{6} x^2 \cdot\frac{1}{6}
> && \text{(average the squares)} \\
> &= \frac{91}{6}
> && \text{(add the six squares)}
> \end{aligned}
> \tag{1}$$
>
> [Figure 1](#fig-moment-die) marks both [raw moments](#def-moment) on the number line of the die. The second moment is in squared units, so the figure marks its [square root](https://morrison-lab.github.io/mds/algebra-basics.html#def-square-root), $\sqrt{91/6} \approx 3.9$. The square root is larger than the mean because ${\mathbb{E}\mathopen{}\left[X^2\right]\mathclose{}} - ({\mathbb{E}\mathopen{}\left[X\right]\mathclose{}})^2 = {\operatorname{Var}\mathopen{}\left(X\right)\mathclose{}}$, which is positive for a die roll.
>
> Show code
>
> ``` downlit
> faces <- 1:6
> die_roll <- dplyr::tibble(x = faces, probability = 1 / 6)
> first_moment <- mean(faces)
> second_moment <- mean(faces^2)
> root_second_moment <- sqrt(second_moment)
> line_types <- c("dashed", "solid")
> line_colors <- c("#0072b2", "#d55e00")
> die_moments <- dplyr::tribble(
>   ~moment, ~position,
>   "first moment", first_moment,
>   "square root of the second moment", root_second_moment
> )
>
> die_roll |>
>   ggplot2::ggplot() +
>   ggplot2::aes(x = x, y = probability) +
>   ggplot2::geom_segment(ggplot2::aes(yend = 0), color = "gray60") +
>   ggplot2::geom_point(size = 2.5) +
>   ggplot2::geom_vline(
>     data = die_moments,
>     ggplot2::aes(xintercept = position, linetype = moment, color = moment)
>   ) +
>   ggplot2::scale_linetype_manual(values = line_types) +
>   ggplot2::scale_color_manual(values = line_colors) +
>   ggplot2::scale_x_continuous(breaks = faces) +
>   ggplot2::expand_limits(y = 0) +
>   ggplot2::theme_minimal() +
>   ggplot2::theme(legend.position = "bottom")
> ```
>
> > **NOTE:**
> >
> > [![Six points of equal height, one sixth, at the numbers 1 to 6, each on a thin vertical line. A dashed line stands at 3.5, and a solid line just to its right, at 3.9.](moments_files/figure-html/fig-moment-die-1.png)](moments_files/figure-html/fig-moment-die-1.png "Figure 1: The probabilities of a die roll, with its first raw moment and the square root of its second raw moment")
> >
> > Figure 1: The probabilities of a die roll, with its first raw moment and the square root of its second raw moment

> **NOTE:**
>
> **Definition 2 (Central moment)** The $k$-th central moment of a [random variable](random-variables.llms.md#def-random-variable) $X$, for a [positive integer](https://morrison-lab.github.io/mcs/chapters/sets.html#def-positive-integer) $k$ with ${\mathbb{E}\mathopen{}\left[\mathopen{}\left|X\right|\mathclose{}^k\right]\mathclose{}} < \infty$, is the [expectation](expectation.llms.md#def-expectation) of the [deviation from the mean](variance-covariance.llms.md#def-deviation-pop-mean) raised to the [power](https://morrison-lab.github.io/mds/algebra-basics.html#def-power-integer) $k$:
>
> $${\mathbb{E}\mathopen{}\left[[\mathbb{d}(X)]^k\right]\mathclose{}}$$

> **NOTE:**
>
> **Example 2 (The third central moment of a Bernoulli random variable)**
>
> Let $X \sim \operatorname{Ber}(\pi)$, so ${\mathbb{E}\mathopen{}\left[X\right]\mathclose{}} = \pi$ and $\mathbb{d}(X) = X - \pi$. The third [central moment](#def-central-moment) is:
>
> $$\begin{aligned}
> {\mathbb{E}\mathopen{}\left[[\mathbb{d}(X)]^3\right]\mathclose{}}
> &= \sum_{x \in {\mathopen{}\left\{0,1\right\}\mathclose{}}} {\mathopen{}\left(x - \pi\right)\mathclose{}}^3 \cdot\mathbb{P}(X = x)
> && \text{(expectation of a function)} \\
> &= (0 - \pi)^3 (1 - \pi) + (1 - \pi)^3 \pi
> && \text{(Bernoulli probabilities)} \\
> &= \pi(1 - \pi)\mathopen{}\left((1 - \pi)^2 - \pi^2\right)\mathclose{}
> && \text{(factor out } \pi(1 - \pi) \text{)} \\
> &= \pi(1 - \pi)(1 - 2\pi)
> && \text{(difference of squares)}
> \end{aligned}
> \tag{2}$$
>
> For a fair coin ($\pi= 1/2$), the third central moment is $0$.

> **NOTE:**
>
> **Example 3 (The third central moment of a car’s horsepower)** Pick one of the models of the Auto data from the [car model](probability-basics.llms.md#exm-random-experiment) example [at random](probability-basics.llms.md#def-random-choice), and let $X$ be its horsepower. Each model has the same [probability](probability-basics.llms.md#def-probability), so each [expectation](expectation.llms.md#def-expectation) is an [average](https://morrison-lab.github.io/lads/linear-algebra-vectors.html#def-mean) over the models. The third [central moment](#def-central-moment) ${\mathbb{E}\mathopen{}\left[[\mathbb{d}(X)]^3\right]\mathclose{}}$ is the average of the cubes of the [deviations from the mean](variance-covariance.llms.md#def-deviation-pop-mean). A cube keeps its sign, so a model with more horsepower than the [mean](https://morrison-lab.github.io/lads/linear-algebra-vectors.html#def-mean) adds to the moment and a model with less horsepower subtracts from it:
>
> ## Python
>
> Show code
>
> ``` python
> import pandas as pd
>
> auto = pd.read_csv("data/auto.csv")
> deviation = auto["horsepower"] - auto["horsepower"].mean()
> above = deviation > 0
> cube = deviation**3
> part_above = cube.where(above, 0).mean()
> part_below = cube.where(~above, 0).mean()
> third_moment = cube.mean()
>
> print(f"above the mean:       {part_above:,.0f}")
> #> above the mean:       79,603
> print(f"below the mean:       {part_below:,.0f}")
> #> below the mean:       -18,069
> print(f"third central moment: {third_moment:,.0f}")
> #> third central moment: 61,534
> ```
>
> ## R
>
> Show code
>
> ``` downlit
> auto <- readr::read_csv("data/auto.csv", show_col_types = FALSE)
> cubes <- auto |>
>   dplyr::mutate(
>     deviation = horsepower - mean(horsepower),
>     side = dplyr::if_else(deviation > 0, "above", "below"),
>     cube = deviation^3
>   )
> parts <- cubes |>
>   dplyr::summarize(total = sum(cube), models = dplyr::n(), .by = side) |>
>   dplyr::mutate(part = total / sum(models)) |>
>   dplyr::select(side, models, part)
> parts
> ```
>
> Show code
>
> ``` downlit
>
> third_moment <- mean(cubes$cube)
> round(third_moment)
> #> [1] 61534
> ```
>
> The two parts add to about 61,534, in units of horsepower cubed. More models are below the mean (244) than above it (148), but the third central moment is positive. [Figure 2](#fig-central-moment-horsepower) shows why. The largest [deviation](variance-covariance.llms.md#def-deviation) above the mean is 126 horsepower, and the largest one below it is 58. Cubing makes the large deviations count the most.
>
> Each bin of the histogram is 10 horsepower wide, because then each one holds exactly one multiple of 10. In these data, 35% of the models have such a rounded value, and narrower bins would show that rounding rather than the long tail.
>
> > **NOTE:**
> >
> > Show code
> >
> > ``` python
> > import matplotlib.pyplot as plt
> > import numpy as np
> >
> > bin_edges = np.arange(40, 240, 10)
> > mean_horsepower = auto["horsepower"].mean()
> > fig, ax = plt.subplots(figsize=(6, 3.5), layout="constrained")
> > bars = ax.hist(
> >     auto["horsepower"], bins=bin_edges,
> >     color="#56B4E9", edgecolor="white",
> > )
> > mean_line = ax.axvline(
> >     mean_horsepower,
> >     color="#D55E00", linestyle="dashed", label="mean",
> > )
> > ax.set_xlabel("horsepower")
> > ax.set_ylabel("number of car models")
> > legend = ax.legend()
> > plt.show()
> > ```
> >
> > Show code
> >
> > ``` downlit
> > bin_edges <- seq(40, 230, by = 10)
> > count_label <- "number of car models"
> > mean_line <- dplyr::summarize(auto, mean = mean(horsepower))
> > auto |>
> >   ggplot2::ggplot() +
> >   ggplot2::aes(x = horsepower) +
> >   ggplot2::geom_histogram(
> >     # The prose gives the reason for bins of 10 horsepower.
> >     breaks = bin_edges, # check-unexplained-choices: allow
> >     closed = "left",
> >     fill = "#56B4E9",
> >     color = "white"
> >   ) +
> >   ggplot2::geom_vline(
> >     data = mean_line,
> >     ggplot2::aes(xintercept = mean, linetype = "mean"),
> >     color = "#D55E00"
> >   ) +
> >   ggplot2::scale_linetype_manual(name = NULL, values = "dashed") +
> >   ggplot2::ylab(count_label) +
> >   ggplot2::theme_minimal()
> > ```
> >
> > ## Python
> >
> > [![Histogram of horsepower from 40 to 230. Most models are between 60 and 110, on both sides of a dashed line at the mean, about 104. A second, lower peak is near 150, and a long tail of models reaches 230 on the right. No model is below 40 on the left.](moments_files/figure-html/central-moment-horsepower-py-1.png)](moments_files/figure-html/central-moment-horsepower-py-1.png "Figure 2: The horsepower of the car models of the Auto data, in bins 10 horsepower wide. The dashed line is the mean.")
> >
> > ## R
> >
> > [![Histogram of horsepower from 40 to 230. Most models are between 60 and 110, on both sides of a dashed line at the mean, about 104. A second, lower peak is near 150, and a long tail of models reaches 230 on the right. No model is below 40 on the left.](moments_files/figure-html/central-moment-horsepower-r-3.png)](moments_files/figure-html/central-moment-horsepower-r-3.png "Figure 2: The horsepower of the car models of the Auto data, in bins 10 horsepower wide. The dashed line is the mean.")
> >
> > Figure 2: The horsepower of the car models of the Auto data, in bins 10 horsepower wide. The dashed line is the [mean](https://morrison-lab.github.io/lads/linear-algebra-vectors.html#def-mean).

> **NOTE:**
>
> **Theorem 1 (The second central moment is the variance)**
>
> For any [random variable](random-variables.llms.md#def-random-variable) $X$ whose [second moment](#def-moment) ${\mathbb{E}\mathopen{}\left[X^2\right]\mathclose{}}$ is less than $\infty$, the second [central moment](#def-central-moment) of $X$ is its [variance](variance-covariance.llms.md#def-variance):
>
> $${\mathbb{E}\mathopen{}\left[[\mathbb{d}(X)]^2\right]\mathclose{}} = {\operatorname{Var}\mathopen{}\left(X\right)\mathclose{}}
> \tag{3}$$

> **NOTE:**
>
> *Proof*. The second [central moment](#def-central-moment) is ${\mathbb{E}\mathopen{}\left[[\mathbb{d}(X)]^2\right]\mathclose{}}$ by [Definition 2](#def-central-moment), which is ${\operatorname{Var}\mathopen{}\left(X\right)\mathclose{}}$ by [Definition: Variance](variance-covariance.llms.md#def-variance).

> **NOTE:**
>
> **Example 4 (The variance of a die roll as a central moment)** For the die roll $X$ of [Example 1](#exm-moment-die), ${\mathbb{E}\mathopen{}\left[X\right]\mathclose{}} = 7/2$ and ${\mathbb{E}\mathopen{}\left[X^2\right]\mathclose{}} = 91/6$. By [Theorem 1](#thm-moments-low-order), the second [central moment](#def-central-moment) of $X$ is the [variance](variance-covariance.llms.md#def-variance) ${\operatorname{Var}\mathopen{}\left(X\right)\mathclose{}}$, which [Theorem: Simplified expression for variance](variance-covariance.llms.md#thm-variance) gives as:
>
> $$\begin{aligned}
> {\operatorname{Var}\mathopen{}\left(X\right)\mathclose{}}
> &= {\mathbb{E}\mathopen{}\left[X^2\right]\mathclose{}} - {\mathopen{}\left({\mathbb{E}\mathopen{}\left[X\right]\mathclose{}}\right)\mathclose{}}^{2}
> && \text{(simplified expression for variance)} \\
> &= \frac{91}{6} - \mathopen{}\left(\frac{7}{2}\right)\mathclose{}^2
> && \text{(substitute the raw moments)} \\
> &= \frac{182}{12} - \frac{147}{12}
> && \text{(common denominator)} \\
> &= \frac{35}{12}
> && \text{(subtract)}
> \end{aligned}$$

# 2 Moment generating functions

> **NOTE:**
>
> **Definition 3 (Moment generating function)** The **moment generating function** of a [random variable](random-variables.llms.md#def-random-variable) $X$ is the [function](https://morrison-lab.github.io/mcs/chapters/functions.html#def-function) $M_X$ of a [real number](https://morrison-lab.github.io/mcs/chapters/sets.html#def-real-numbers) $t$ that gives the [expectation](expectation.llms.md#def-expectation) of $\text{e}^{tX}$, defined at every $t$ with ${\mathbb{E}\mathopen{}\left[\text{e}^{tX}\right]\mathclose{}} < \infty$:
>
> $$M_X(t) \stackrel{\text{def}}{=}{\mathbb{E}\mathopen{}\left[\text{e}^{tX}\right]\mathclose{}}$$

> **NOTE:**
>
> **Example 5 (Moment generating function of a Bernoulli random variable)**
>
> Let $X \sim \operatorname{Ber}(\pi)$, so $\mathbb{P}(X = 1) = \pi$ and $\mathbb{P}(X = 0) = 1 - \pi$. For every $t$:
>
> $$\begin{aligned}
> M_X(t)
> &= {\mathbb{E}\mathopen{}\left[\text{e}^{tX}\right]\mathclose{}}
> && \text{(moment generating function)} \\
> &= \sum_{x \in {\mathopen{}\left\{0,1\right\}\mathclose{}}} \text{e}^{tx} \cdot\mathbb{P}(X = x)
> && \text{(expectation of a function)} \\
> &= \text{e}^{0} \cdot(1 - \pi) + \text{e}^{t} \cdot\pi
> && \text{(substitute the Bernoulli probabilities)} \\
> &= 1 - \pi+ \pi\,\text{e}^{t}
> && \text{(} \text{e}^{0} = 1 \text{)}
> \end{aligned}
> \tag{4}$$

> **NOTE:**
>
> **Theorem 2 (Moments from the moment generating function)**
>
> If $M_X(t)$ is defined at every $t$ in some [open interval](https://morrison-lab.github.io/mcs/chapters/subsets.html#def-open-interval) around $0$, then for every [positive integer](https://morrison-lab.github.io/mcs/chapters/divisibility.html#def-positive-integer) $k$, the $k$-th [raw moment](#def-moment) of $X$ is the $k$-th [derivative](https://morrison-lab.github.io/mds/calculus-derivatives.html#def-derivative) of $M_X$ at $0$:
>
> $${\mathbb{E}\mathopen{}\left[X^k\right]\mathclose{}} = M_X^{(k)}(0) \tag{5}$$

> **NOTE:**
>
> *Proof*. Let $h > 0$ be such that $M_X(t)$ is defined for every $\mathopen{}\left|t\right|\mathclose{} < h$. For any such $t$, the [series](https://morrison-lab.github.io/mds/algebra-polynomials.html#def-infinite-sum) of the [exponential](random-variables.llms.md#def-exponential) gives:
>
> $$\text{e}^{tX} = \sum_{k=0}^{\infty} \frac{t^k X^k}{k!} \tag{6}$$
>
> The [absolute value](https://morrison-lab.github.io/mds/algebra-basics.html#def-absolute-value) of each summand is at most the matching summand of $\text{e}^{\mathopen{}\left|tX\right|\mathclose{}}$. Also, $\text{e}^{\mathopen{}\left|tX\right|\mathclose{}} \le \text{e}^{tX} + \text{e}^{-tX}$, and $M_X(t)$ and $M_X(-t)$ are both defined, so ${\mathbb{E}\mathopen{}\left[\text{e}^{\mathopen{}\left|tX\right|\mathclose{}}\right]\mathclose{}} < \infty$. This domination lets the [expectation](expectation.llms.md#def-expectation) pass through the series, by the [Fubini–Tonelli](https://morrison-lab.github.io/mds/calculus-double-integrals.html#thm-fubini-tonelli) exchange:
>
> $$\begin{aligned}
> M_X(t)
> &= {\mathbb{E}\mathopen{}\left[\sum_{k=0}^{\infty} \frac{t^k X^k}{k!}\right]\mathclose{}}
> && \text{(power series of the exponential)} \\
> &= \sum_{k=0}^{\infty} \frac{t^k}{k!}{\mathbb{E}\mathopen{}\left[X^k\right]\mathclose{}}
> && \text{(Fubini--Tonelli, linearity)}
> \end{aligned}
> \tag{7}$$
>
> A [Taylor series](https://morrison-lab.github.io/mds/calculus-taylor-series.html#def-taylor-series) can be differentiated one summand at a time inside the [open interval](https://morrison-lab.github.io/mcs/chapters/subsets.html#def-open-interval) where it [converges](https://morrison-lab.github.io/mds/calculus-taylor-series.html#def-taylor-series). The $k$-th [derivative](https://morrison-lab.github.io/mds/calculus-derivatives.html#def-derivative) at $0$ keeps only the summand with $t^k$, and that summand’s [coefficient](https://morrison-lab.github.io/mds/algebra-polynomials.html#def-polynomial-coefficient) is multiplied by $k!$. So $M_X^{(k)}(0) = k! \cdot\frac{{\mathbb{E}\mathopen{}\left[X^k\right]\mathclose{}}}{k!} = {\mathbb{E}\mathopen{}\left[X^k\right]\mathclose{}}$.

> **NOTE:**
>
> **Example 6 (Moments of a Bernoulli random variable from its moment generating function)** For $X \sim \operatorname{Ber}(\pi)$, [Example 5](#exm-mgf-bernoulli) gives $M_X(t) = 1 - \pi+ \pi\,\text{e}^{t}$ for every $t$, so $M_X^{(k)}(t) = \pi\,\text{e}^{t}$ for every $k \ge 1$. By [Theorem 2](#thm-mgf-moments), for every $k \ge 1$:
>
> $$\begin{aligned}
> {\mathbb{E}\mathopen{}\left[X^k\right]\mathclose{}}
> &= M_X^{(k)}(0)
> && \text{(moments from the moment generating function)} \\
> &= \pi\,\text{e}^{0}
> && \text{(} M_X^{(k)}(t) = \pi\,\text{e}^{t} \text{)} \\
> &= \pi
> && \text{(} \text{e}^{0} = 1 \text{)}
> \end{aligned}$$
>
> This agrees with the direct computation of ${\mathbb{E}\mathopen{}\left[X^2\right]\mathclose{}}$ for a [Bernoulli](random-variables.llms.md#def-bernoulli) variable on the [expectation page](expectation.llms.md#exm-lotus).

> **NOTE:**
>
> **Theorem 3 (Moment generating function of a sum of independent random variables)**
>
> Let $X$ and $Y$ be [independent](independence.llms.md#def-indpt) [random variables](random-variables.llms.md#def-random-variable), and let $t$ be a number where their [moment generating functions](#def-mgf) $M_X$ and $M_Y$ are both defined. Then the moment generating function of the [sum](https://morrison-lab.github.io/mds/algebra-sums.html#def-summation) $X + Y$ at $t$ is $M_X(t)$ times $M_Y(t)$:
>
> $$M_{X+Y}(t) = M_X(t) \, M_Y(t)
> \tag{8}$$

> **NOTE:**
>
> *Proof*. [Functions](https://morrison-lab.github.io/mcs/chapters/functions.html#def-function) of [independent](independence.llms.md#def-indpt) variables are independent, so $\text{e}^{tX}$ and $\text{e}^{tY}$ are independent. [Independent variables](covariance.llms.md#thm-indpt-uncorrelated) $A$ and $B$ satisfy ${\mathbb{E}\mathopen{}\left[AB\right]\mathclose{}} = {\mathbb{E}\mathopen{}\left[A\right]\mathclose{}}\,{\mathbb{E}\mathopen{}\left[B\right]\mathclose{}}$, so:
>
> $$\begin{aligned}
> M_{X+Y}(t)
> &= {\mathbb{E}\mathopen{}\left[\text{e}^{t(X+Y)}\right]\mathclose{}}
> && \text{(definition of the moment generating function)} \\
> &= {\mathbb{E}\mathopen{}\left[\text{e}^{tX}\,\text{e}^{tY}\right]\mathclose{}}
> && \text{(} \text{e}^{a+b} = \text{e}^{a}\,\text{e}^{b} \text{)} \\
> &= {\mathbb{E}\mathopen{}\left[\text{e}^{tX}\right]\mathclose{}}\,{\mathbb{E}\mathopen{}\left[\text{e}^{tY}\right]\mathclose{}}
> && \text{(expectation of a product of independent variables)} \\
> &= M_X(t)\,M_Y(t)
> && \text{(definition of the moment generating function)}
> \end{aligned}$$

> **NOTE:**
>
> **Example 7 (Moment generating function of a binomial random variable)**
>
> By the [sum of Bernoulli variables](distributions.llms.md#thm-binomial-sum-bernoulli), a [binomial](distributions.llms.md#def-binomial) [random variable](random-variables.llms.md#def-random-variable) $S \sim {\operatorname{Bin}\mathopen{}\left(n, \pi\right)\mathclose{}}$ is a [sum](https://morrison-lab.github.io/mds/algebra-sums.html#def-summation) $S = \sum_{i=1}^n X_i$ of $n$ [independent](independence.llms.md#def-indpt) $\operatorname{Ber}(\pi)$ variables. Each has [moment generating function](#def-mgf) $1 - \pi+ \pi\,\text{e}^{t}$ ([Example 5](#exm-mgf-bernoulli)). Applying [Theorem 3](#thm-mgf-sum) one summand at a time:
>
> $$\begin{aligned}
> M_S(t)
> &= \prod_{i=1}^{n} M_{X_i}(t)
> && \text{(}\href{#thm-mgf-sum}{\text{Theorem~3}}\text{)} \\
> &= \mathopen{}\left(1 - \pi+ \pi\,\text{e}^{t}\right)\mathclose{}^n
> && \text{(}\href{#exm-mgf-bernoulli}{\text{Example~5}}\text{)}
> \end{aligned}
> \tag{9}$$

# Definitions on this page

- [Definition 1 (Raw moment)](#def-moment)
- [Definition 2 (Central moment)](#def-central-moment)
- [Definition 3 (Moment generating function)](#def-mgf)

# References

Back to top
