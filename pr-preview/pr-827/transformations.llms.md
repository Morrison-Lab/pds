# Functions of a random variable

Code

- [Show All Code](javascript:void(0))

- [Hide All Code](javascript:void(0))

- 

  ------------------------------------------------------------------------

- [View Source](javascript:void(0))

Published

Last modified: 2026-12-31 23:58:41 (PST)

# 1 Increasing and decreasing functions

> **NOTE:**
>
> **Exercise 1 (Finding the density of an increasing function of a random variable)**
>
> Let $X$ be a [continuous random variable](random-variables.llms.md#def-continuous-rv) whose values fall in an [open interval](https://morrison-lab.github.io/mcs/chapters/subsets.html#def-open-interval) $I$, which may be [unbounded](https://morrison-lab.github.io/mcs/chapters/subsets.html#def-unbounded-interval). Let its [density](random-variables.llms.md#def-pdf) $\mathbb{f}$ be [continuous on](https://morrison-lab.github.io/mds/calculus-integration.html#def-continuous-on-interval) $I$. Let $g$ [map](https://morrison-lab.github.io/mcs/chapters/functions.html#def-function) $I$ onto another [open interval](https://morrison-lab.github.io/mcs/chapters/subsets.html#def-open-interval) $J$ and be increasing: if $x_1 < x_2$, then $g(x_1) < g(x_2)$. Let the [inverse function](https://morrison-lab.github.io/mcs/chapters/functions.html#def-inverse-function) $h : J \to I$ of $g$ have a [derivative](https://morrison-lab.github.io/mds/calculus-derivatives.html#def-derivative) $h'$ that is continuous on $J$.
>
> Find a density of $Y \stackrel{\text{def}}{=}g(X)$.

> **NOTE:**
>
> *Solution 1*.
>
> Let $\mathbb{F}$ be the [CDF](cumulative-distributions.llms.md#def-cdf) of $X$. Take any two numbers $c < d$ in $J$. Since $g$ is increasing, so is $h$. Therefore $Y \in (c, d]$ [exactly when](https://morrison-lab.github.io/mcs/chapters/propositional-logic.html#def-iff) $X \in (h(c), h(d)]$:
>
> $$\begin{aligned}
> {\Pr\mathopen{}\left(Y \in (c, d]\right)\mathclose{}}
> &= {\Pr\mathopen{}\left(X \in (h(c), h(d)]\right)\mathclose{}}
> && \text{(} h \text{ is increasing)} \\
> &= {\mathbb{F}\mathopen{}\left(h(d)\right)\mathclose{}} - {\mathbb{F}\mathopen{}\left(h(c)\right)\mathclose{}}
> && \text{(additivity)} \\
> &= \int_c^d \frac{\partial}{\partial y} {\mathbb{F}\mathopen{}\left(h(y)\right)\mathclose{}} \, dy
> && \text{(fundamental theorem of calculus)} \\
> &= \int_c^d \mathbb{f}(h(y)) \, h'(y) \, dy
> && \text{(chain rule)}
> \end{aligned}
> \tag{1}$$
>
> The last line uses $\mathbb{F}' = \mathbb{f}$ on $I$, which [Theorem: The derivative of the CDF is the density where the density is continuous](cumulative-distributions.llms.md#thm-cdf-derivative-is-density) gives because $\mathbb{f}$ is [continuous on](https://morrison-lab.github.io/mds/calculus-integration.html#def-continuous-on-interval) $I$.
>
> The [random variable](random-variables.llms.md#def-random-variable) $Y$ never falls outside $J$, so its [density](random-variables.llms.md#def-pdf) can be $0$ there. An [interval](https://morrison-lab.github.io/mcs/chapters/subsets.html#def-interval) that reaches an end of $J$ is a limiting case of [Equation 1](#eq-density-increasing-function-steps), with $c$ or $d$ moving toward that end. A density of $Y$ is therefore:
>
> $$\mathbb{f}_Y(y) = \begin{cases}
> \mathbb{f}(h(y)) \, h'(y), & y \in J \\
> 0, & \text{otherwise}
> \end{cases}
> \tag{2}$$

> **NOTE:**
>
> **Theorem 1 (The density of an increasing or decreasing function of a random variable includes the derivative of the inverse function)**
>
> Let $X$ be a [continuous random variable](random-variables.llms.md#def-continuous-rv) whose values fall in an [open interval](https://morrison-lab.github.io/mcs/chapters/subsets.html#def-open-interval) $I$, which may be [unbounded](https://morrison-lab.github.io/mcs/chapters/subsets.html#def-unbounded-interval). Let $X$ have a [density](random-variables.llms.md#def-pdf) $\mathbb{f}$ that is [continuous on](https://morrison-lab.github.io/mds/calculus-integration.html#def-continuous-on-interval) $I$. Let $g$ [map](https://morrison-lab.github.io/mcs/chapters/functions.html#def-function) $I$ onto another [open interval](https://morrison-lab.github.io/mcs/chapters/subsets.html#def-open-interval) $J$. Let $g$ be either increasing (a larger number $x_2 > x_1$ gives a larger value $g(x_2) > g(x_1)$) or decreasing (a larger number $x_2 > x_1$ gives a smaller value $g(x_2) < g(x_1)$). If the [inverse function](https://morrison-lab.github.io/mcs/chapters/functions.html#def-inverse-function) $h : J \to I$ of $g$ has a [derivative](https://morrison-lab.github.io/mds/calculus-derivatives.html#def-derivative) $h'$ that is continuous on $J$, then $Y \stackrel{\text{def}}{=}g(X)$ has the density [\[1, Equation 20.16\]](#ref-billingsley1995probability):
>
> $$\mathbb{f}_Y(y) = \begin{cases}
> \mathbb{f}(h(y)) \, \mathopen{}\left|h'(y)\right|\mathclose{}, & y \in J \\
> 0, & \text{otherwise}
> \end{cases}
> \tag{3}$$

> **NOTE:**
>
> *Proof*. Let $\mathbb{F}$ be the [CDF](cumulative-distributions.llms.md#def-cdf) of $X$, and take any two numbers $c < d$ in $J$. Since $\mathbb{f}$ is [continuous on](https://morrison-lab.github.io/mds/calculus-integration.html#def-continuous-on-interval) $I$, [Theorem: The derivative of the CDF is the density where the density is continuous](cumulative-distributions.llms.md#thm-cdf-derivative-is-density) gives $\mathbb{F}' = \mathbb{f}$ there. So by the [chain rule](https://morrison-lab.github.io/mds/calculus-derivatives.html#thm-chain-rule):
>
> $$\frac{\partial}{\partial y} {\mathbb{F}\mathopen{}\left(h(y)\right)\mathclose{}} = \mathbb{f}(h(y)) \, h'(y)
> \tag{4}$$
>
> - **Increasing** $g$. Then $h$ is increasing too, so $h'(y) \ge 0$:
>
>   $$\begin{aligned}
>   {\Pr\mathopen{}\left(Y \in (c, d]\right)\mathclose{}}
>   &= {\Pr\mathopen{}\left(X \in (h(c), h(d)]\right)\mathclose{}}
>   && \text{(} h \text{ is increasing)} \\
>   &= {\mathbb{F}\mathopen{}\left(h(d)\right)\mathclose{}} - {\mathbb{F}\mathopen{}\left(h(c)\right)\mathclose{}}
>   && \text{(additivity)} \\
>   &= \int_c^d \mathbb{f}(h(y)) \, h'(y) \, dy
>   && \text{(fundamental theorem)} \\
>   &= \int_c^d \mathbb{f}(h(y)) \, \mathopen{}\left|h'(y)\right|\mathclose{} \, dy
>   && \text{(} h'(y) \ge 0 \text{)}
>   \end{aligned}
>   \tag{5}$$
>
> - **Decreasing** $g$. Then $h$ is decreasing too, so $h'(y) \le 0$:
>
>   $$\begin{aligned}
>   {\Pr\mathopen{}\left(Y \in [c, d)\right)\mathclose{}}
>   &= {\Pr\mathopen{}\left(X \in (h(d), h(c)]\right)\mathclose{}}
>   && \text{(} h \text{ is decreasing)} \\
>   &= {\mathbb{F}\mathopen{}\left(h(c)\right)\mathclose{}} - {\mathbb{F}\mathopen{}\left(h(d)\right)\mathclose{}}
>   && \text{(additivity)} \\
>   &= -\int_c^d \mathbb{f}(h(y)) \, h'(y) \, dy
>   && \text{(fundamental theorem)} \\
>   &= \int_c^d \mathbb{f}(h(y)) \, \mathopen{}\left|h'(y)\right|\mathclose{} \, dy
>   && \text{(} h'(y) \le 0 \text{)}
>   \end{aligned}
>   \tag{6}$$
>
> A single number has [probability](probability-basics.llms.md#def-probability) $0$ under $X$, by [Theorem: Points have zero probability in continuous distributions](random-variables.llms.md#thm-zero-point-prob), so it has probability $0$ under $Y$ too. Whether the ends $c$ and $d$ are included therefore does not matter, and in both cases:
>
> $${\Pr\mathopen{}\left(Y \in \mathopen{}\left[c, d\right]\mathclose{}\right)\mathclose{}} = \int_c^d \mathbb{f}_Y(y) \, dy
> \tag{7}$$
>
> Now let $[a, b]$ be any [interval](https://morrison-lab.github.io/mcs/chapters/subsets.html#def-interval) that reaches or passes an end of $J$ and overlaps $J$. The part of $[a, b]$ inside $J$ is the [union](https://morrison-lab.github.io/mcs/chapters/set-operations.html#def-union) of growing intervals $\mathopen{}\left[c_n, d_n\right]\mathclose{}$ inside $J$. As $n$ grows, the part of $J \cap [a, b]$ that $\mathopen{}\left[c_n, d_n\right]\mathclose{}$ leaves out shrinks to nothing, so [Theorem: Continuity of probability](probability-basics.llms.md#thm-continuity-probability) gives the first line, and $\mathbb{f}_Y$ is $0$ outside $J$:
>
> $$\begin{aligned}
> {\Pr\mathopen{}\left(Y \in \mathopen{}\left[a, b\right]\mathclose{}\right)\mathclose{}}
> &= \lim_{n \to \infty} {\Pr\mathopen{}\left(Y \in \mathopen{}\left[c_n, d_n\right]\mathclose{}\right)\mathclose{}}
> && \text{(continuity of probability)} \\
> &= \lim_{n \to \infty} \int_{c_n}^{d_n} \mathbb{f}_Y(y) \, dy
> && \text{(the case inside } J \text{)} \\
> &= \int_a^b \mathbb{f}_Y(y) \, dy
> && \text{(monotone convergence, since } \mathbb{f}_Y \ge 0 \text{)}
> \end{aligned}
> \tag{8}$$
>
> If $[a, b]$ does not overlap $J$, both sides are $0$. So $\mathbb{f}_Y$ gives the probability of every interval, as [Definition: Probability density function (PDF)](random-variables.llms.md#def-pdf) requires.

> **NOTE:**
>
> **Example 1 (If the log of a car’s fuel economy is Gaussian, then the fuel economy has a skewed density)**
>
> Model the natural log $X$ of a car’s fuel economy in the Auto data with a [Gaussian distribution](random-variables.llms.md#def-normal) ${\operatorname{N}\mathopen{}\left(\mu, \sigma^2\right)\mathclose{}}$, and let $\mathbb{f}$ be its [density](random-variables.llms.md#def-pdf). The fuel economy itself is $Y = \text{e}^{X}$, in miles per gallon. Here $g(x) = \text{e}^{x}$ is increasing and [maps](https://morrison-lab.github.io/mcs/chapters/functions.html#def-function) all the [real numbers](https://morrison-lab.github.io/mcs/chapters/sets.html#def-real-numbers) onto $(0, \infty)$. Its [inverse function](https://morrison-lab.github.io/mcs/chapters/functions.html#def-inverse-function) is $h(y) = {\operatorname{log}\mathopen{}\left\{y\right\}\mathclose{}}$, with $h'(y) = \frac{1}{y}$. Then [Theorem 1](#thm-density-monotone-function) gives the density of $Y$ for $y > 0$:
>
> $$\begin{aligned}
> \mathbb{f}_Y(y)
> &= \mathbb{f}({\operatorname{log}\mathopen{}\left\{y\right\}\mathclose{}}) \, \mathopen{}\left|\frac{1}{y}\right|\mathclose{}
> && \text{(substitute } h \text{ and } h' \text{)} \\
> &= \frac{1}{y} \cdot\frac{1}{\sigma\sqrt{2\pi}} \text{e}^{-\frac{{\mathopen{}\left({\operatorname{log}\mathopen{}\left\{y\right\}\mathclose{}} - \mu\right)\mathclose{}}^2}{2\sigma^2}}
> && \text{(Gaussian density, } y > 0 \text{)}
> \end{aligned}
> \tag{9}$$
>
> Show code
>
> ``` downlit
> auto <- readr::read_csv("data/auto.csv", show_col_types = FALSE)
> log_economy <- log(auto$mpg)
> log_mean <- mean(log_economy)
> log_sd <- sd(log_economy)
> mean_log_economy <- exp(log_mean)
>
> economy_density <-
>   tibble::tibble(economy = 50:500 / 10) |>
>   dplyr::mutate(
>     log_value = log(economy),
>     density = dnorm(log_value, log_mean, log_sd) / economy
>   )
>
> x_label <- "Fuel economy (miles per gallon)"
> density_label <- "Density"
>
> economy_plot <-
>   auto |>
>   ggplot2::ggplot() +
>   ggplot2::geom_histogram(
>     ggplot2::aes(
>       x = mpg,
>       y = ggplot2::after_stat(density)
>     ),
>     binwidth = 2.5,
>     boundary = 0,
>     fill = "grey75",
>     colour = "white"
>   ) +
>   ggplot2::geom_line(
>     data = economy_density,
>     ggplot2::aes(
>       x = economy,
>       y = density
>     )
>   ) +
>   ggplot2::geom_vline(
>     xintercept = mean_log_economy,
>     linetype = "dashed"
>   ) +
>   ggplot2::expand_limits(x = 0) +
>   ggplot2::labs(
>     x = x_label,
>     y = density_label
>   )
>
> print(economy_plot)
> ```
>
> > **NOTE:**
> >
> > [![A histogram of miles per gallon from about 9 to 47, with its tallest bars near 14 and 19 and a long right tail. A smooth curve follows it, peaks near 20, and falls slowly to the right. A dashed vertical line near 22 is to the right of the peak.](transformations_files/figure-html/fig-density-monotone-function-exp-1.png)](transformations_files/figure-html/fig-density-monotone-function-exp-1.png "Figure 1: Histogram of fuel economy in the Auto data, with the density from the Gaussian model of its natural log. The dashed line is at the exponential of the mean log")
> >
> > Figure 1: Histogram of fuel economy in the Auto data, with the density from the Gaussian model of its natural log. The dashed line is at the exponential of the mean log
>
> [Figure 1](#fig-density-monotone-function-exp) draws this density, with $\mu$ and $\sigma$ estimated from the logs in the data. The density of $X$ is highest at $\mu$, but the figure shows that the density of $Y$ is not highest at $\text{e}^{\mu}$, the dashed line. The factor $\frac{1}{y}$ in [Equation 9](#eq-density-monotone-function-exp) moves the peak to the left. The bin width is 2.5 miles per gallon because it puts about 25 cars in the average bin: narrower bins make the outline jagged, and wider bins hide the long right tail.

# 2 Linear functions

> **NOTE:**
>
> **Corollary 1 (Multiplying a random variable by a constant divides its density by the size of the constant)**
>
> Let $X$ be a [continuous random variable](random-variables.llms.md#def-continuous-rv) whose values fall in an [open interval](https://morrison-lab.github.io/mcs/chapters/subsets.html#def-open-interval), with a [density](random-variables.llms.md#def-pdf) $\mathbb{f}$ that is [continuous](https://morrison-lab.github.io/mds/calculus-integration.html#def-continuous-on-interval) there and $0$ elsewhere. Then for any [constants](https://morrison-lab.github.io/mcs/chapters/functions.html#def-constant) $a \ne 0$ and $b$, a density of $Y \stackrel{\text{def}}{=}aX + b$ is:
>
> $$\mathbb{f}_Y(y) = \frac{1}{\mathopen{}\left|a\right|\mathclose{}} \mathbb{f}\mathopen{}\left(\frac{y - b}{a}\right)\mathclose{}
> \tag{10}$$

> **NOTE:**
>
> *Proof*. The [function](https://morrison-lab.github.io/mcs/chapters/functions.html#def-function) $g(x) = ax + b$ is increasing if $a > 0$ and decreasing if $a < 0$. Its [inverse function](https://morrison-lab.github.io/mcs/chapters/functions.html#def-inverse-function) is $h(y) = \frac{y - b}{a}$, with $h'(y) = \frac{1}{a}$. It [maps](https://morrison-lab.github.io/mcs/chapters/functions.html#def-function) the [open interval](https://morrison-lab.github.io/mcs/chapters/subsets.html#def-open-interval) onto another one. Since the [density](random-variables.llms.md#def-pdf) $\mathbb{f}$ is $0$ outside the first, [Equation 10](#eq-density-linear-function) gives $0$ outside the second. Substitute both into [Theorem 1](#thm-density-monotone-function).

> **NOTE:**
>
> **Example 2 (Doubling a uniform random number halves its density)**
>
> Let $X \sim \text{Uniform}(0, 1)$, so that $\mathbb{f}(x) = 1$ for $x \in (0, 1)$. Let $Y \stackrel{\text{def}}{=}2X$. Take $a = 2$ and $b = 0$ in [Corollary 1](#cor-density-linear-function):
>
> $$\mathbb{f}_{Y}(y) = \frac{1}{2} \mathbb{f}\mathopen{}\left(\frac{y}{2}\right)\mathclose{}
> \tag{11}$$
>
> The values of $Y$ cover an [interval](https://morrison-lab.github.io/mcs/chapters/subsets.html#def-interval) that is twice as long, so the [density](random-variables.llms.md#def-pdf) has to be half as high for its [integral](https://morrison-lab.github.io/mds/measures-integrals.html#def-integral) to stay $1$ ([Figure 2](#fig-density-linear-function)).
>
> Show code
>
> ``` downlit
> variable_order <- c("X", "2X")
> uniform_boxes <-
>   tibble::tribble(
>     ~variable, ~upper, ~height,
>     "X", 1, 1,
>     "2X", 2, 0.5
>   ) |>
>   dplyr::mutate(variable = factor(variable, levels = variable_order))
>
> x_label <- "Value"
> density_label <- "Density"
>
> uniform_plot <-
>   uniform_boxes |>
>   ggplot2::ggplot() +
>   ggplot2::geom_rect(
>     ggplot2::aes(
>       xmin = 0,
>       xmax = upper,
>       ymin = 0,
>       ymax = height
>     ),
>     fill = "grey75",
>     colour = "black"
>   ) +
>   ggplot2::facet_wrap(~variable) +
>   ggplot2::labs(
>     x = x_label,
>     y = density_label
>   )
>
> print(uniform_plot)
> ```
>
> > **NOTE:**
> >
> > [![Two panels with a shaded rectangle each. On the left it goes from 0 to 1 and is 1 high. On the right it goes from 0 to 2 and is one half high.](transformations_files/figure-html/fig-density-linear-function-1.png)](transformations_files/figure-html/fig-density-linear-function-1.png "Figure 2: Densities of a uniform random number between 0 and 1 and of its double. Both shaded areas are 1")
> >
> > Figure 2: Densities of a uniform random number between 0 and 1 and of its double. Both shaded areas are 1

# 3 Functions that are not monotone

> **NOTE:**
>
> **Example 3 (The square of a standard Gaussian random variable has a density without an upper bound)**
>
> Let $Z \sim {\operatorname{N}\mathopen{}\left(0, 1\right)\mathclose{}}$ and $Y \stackrel{\text{def}}{=}Z^2$. The [square](https://morrison-lab.github.io/mds/algebra-basics.html#def-square) is neither increasing nor decreasing on the [real numbers](https://morrison-lab.github.io/mcs/chapters/sets.html#def-real-numbers), so [Theorem 1](#thm-density-monotone-function) does not apply. Start from the [CDF](cumulative-distributions.llms.md#def-cdf) instead. A square is never negative, and it is $0$ with [probability](probability-basics.llms.md#def-probability) $0$, so the CDF is $0$ up to and including $y = 0$. For $y > 0$:
>
> $$\begin{aligned}
> {\Pr\mathopen{}\left(Y \le y\right)\mathclose{}}
> &= {\Pr\mathopen{}\left(Z \in \mathopen{}\left[-\sqrt{y}, \sqrt{y}\right]\mathclose{}\right)\mathclose{}}
> && \text{(square root)} \\
> &= \Phi\mathopen{}\left(\sqrt{y}\right)\mathclose{} - \Phi\mathopen{}\left(-\sqrt{y}\right)\mathclose{}
> && \text{(additivity)} \\
> &= 2\Phi\mathopen{}\left(\sqrt{y}\right)\mathclose{} - 1
> && \text{(symmetry about 0)}
> \end{aligned}
> \tag{12}$$
>
> The last line approaches $2 \cdot\frac{1}{2} - 1 = 0$ as $y$ falls to $0$, so the CDF is [continuous](https://morrison-lab.github.io/mds/calculus-integration.html#def-continuous) everywhere. Its [derivative](https://morrison-lab.github.io/mds/calculus-derivatives.html#def-derivative) is continuous everywhere except at $0$, so [Theorem: A piecewise-smooth CDF has its derivative as a density](cumulative-distributions.llms.md#thm-cdf-derivative-density) shows that the derivative is a [density](random-variables.llms.md#def-pdf) of $Y$. The derivative is $0$ for $y < 0$, and for $y > 0$ it is:
>
> $$\begin{aligned}
> \mathbb{f}_Y(y)
> &= 2 \cdot\frac{1}{\sqrt{2\pi}} \text{e}^{-\frac{y}{2}} \cdot\frac{1}{2\sqrt{y}}
> && \text{(chain rule, with } \Phi' \text{ the density of } Z \text{)} \\
> &= \frac{1}{\sqrt{2\pi y}} \text{e}^{-\frac{y}{2}}
> && \text{(cancel the 2s)}
> \end{aligned}
> \tag{13}$$
>
> The density has no [upper bound](https://morrison-lab.github.io/mds/algebra-convexity.html#def-upper-bound) near $0$ ([Figure 3](#fig-density-square)). The bin width is 0.2 because wider bins hide the rise near $0$. This example is adapted from Billingsley [\[1, Example 20.1\]](#ref-billingsley1995probability).
>
> Show code
>
> ``` downlit
> set.seed(1)
> squares <- tibble::tibble(square = rnorm(10000)^2)
> square_density <-
>   tibble::tibble(square = 2:600 / 100) |>
>   dplyr::mutate(density = exp(-square / 2) / sqrt(2 * pi * square))
> square_limits <- c(0, 6)
>
> x_label <- "Squared value"
> density_label <- "Density"
>
> square_plot <-
>   squares |>
>   ggplot2::ggplot() +
>   ggplot2::geom_histogram(
>     ggplot2::aes(
>       x = square,
>       y = ggplot2::after_stat(density)
>     ),
>     binwidth = 0.2,
>     boundary = 0,
>     fill = "grey75",
>     colour = "white"
>   ) +
>   ggplot2::geom_line(
>     data = square_density,
>     ggplot2::aes(
>       x = square,
>       y = density
>     )
>   ) +
>   ggplot2::coord_cartesian(xlim = square_limits) +
>   ggplot2::labs(
>     x = x_label,
>     y = density_label
>   )
>
> print(square_plot)
> ```
>
> > **NOTE:**
> >
> > [![A histogram whose tallest bar is next to 0 and whose bars get shorter to the right. A smooth curve follows the bars, and rises steeply toward 0, to a height of about 2.8 where it starts.](transformations_files/figure-html/fig-density-square-1.png)](transformations_files/figure-html/fig-density-square-1.png "Figure 3: Histogram of the squares of 10,000 simulated standard Gaussian values, with the density of the square. The horizontal axis stops at 6")
> >
> > Figure 3: Histogram of the squares of 10,000 simulated standard Gaussian values, with the density of the square. The horizontal axis stops at 6

# References

\[1\]

P. Billingsley, *Probability and measure*, 3rd ed. in Wiley series in probability and mathematical statistics. New York: Wiley, 1995.

Back to top
