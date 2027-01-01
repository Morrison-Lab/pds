# Cumulative distributions and quantiles

Code

- [Show All Code](javascript:void(0))

- [Hide All Code](javascript:void(0))

- 

  ------------------------------------------------------------------------

- [View Source](javascript:void(0))

Published

Last modified: 2026-12-31 19:20:45 (PST)

# 1 Cumulative distribution functions

> **NOTE:**
>
> **Definition 1 (Cumulative distribution function (CDF))** For a [random variable](random-variables.llms.md#def-random-variable) $X$ ([discrete](random-variables.llms.md#def-discrete-rv) or [continuous](random-variables.llms.md#def-continuous-rv)), its **cumulative distribution function** [\[1\]](#ref-wikipedia_cumulative_distribution_function) is:
>
> $${\mathbb{F}\mathopen{}\left(t\right)\mathclose{}} \stackrel{\text{def}}{=}\Pr(X\le t), \quad t\in\mathbb{R}.$$

> **NOTE:**
>
> *Remark*. The [CDF](#def-cdf) is always defined, whether $X$ is [discrete](random-variables.llms.md#def-discrete-rv) or [continuous](random-variables.llms.md#def-continuous-rv).

> **NOTE:**
>
> **Example 1 (CDF of the number of heads)** Summing the [PMF](random-variables.llms.md#def-pmf) in [Example: PMF of the number of heads](random-variables.llms.md#exm-pmf) over values at or below $t$:
>
> $${\mathbb{F}\mathopen{}\left(t\right)\mathclose{}} = \begin{cases}
> 0, & t < 0 \\
> \tfrac{1}{4}, & 0 \le t < 1 \\
> \tfrac{3}{4}, & 1 \le t < 2 \\
> 1, & t \ge 2
> \end{cases}$$

> **NOTE:**
>
> **Theorem 1 (Properties of a CDF)**
>
> Let $X$ be a [random variable](random-variables.llms.md#def-random-variable) with [CDF](#def-cdf) $\mathbb{F}$. Then $\mathbb{F}$ is non-decreasing, ${\mathbb{F}\mathopen{}\left(t\right)\mathclose{}}$ approaches 0 as $t$ goes to $-\infty$, and ${\mathbb{F}\mathopen{}\left(t\right)\mathclose{}}$ approaches 1 as $t$ goes to $\infty$:
>
> $$\begin{aligned}
> s < t &\implies {\mathbb{F}\mathopen{}\left(s\right)\mathclose{}} \le {\mathbb{F}\mathopen{}\left(t\right)\mathclose{}} \\
> \lim_{t \to -\infty} {\mathbb{F}\mathopen{}\left(t\right)\mathclose{}} &= 0 \\
> \lim_{t \to \infty} {\mathbb{F}\mathopen{}\left(t\right)\mathclose{}} &= 1
> \end{aligned}
> \tag{1}$$

> **NOTE:**
>
> *Proof*. *Non-decreasing.* For $s < t$, $\{X \le t\}$ is the [disjoint](https://morrison-lab.github.io/mcs/chapters/set-operations.html#def-disjoint-sets) [union](https://morrison-lab.github.io/mcs/chapters/set-operations.html#def-union) of $\{X \le s\}$ and $\{s < X \le t\}$, so [finite additivity](probability-basics.llms.md#cor-probability-finitely-additive) gives:
>
> $$\begin{aligned}
> {\mathbb{F}\mathopen{}\left(t\right)\mathclose{}}
> &= \Pr(X \le s) + \Pr(s < X \le t)
> && \text{(additivity, and the definition of the CDF)} \\
> &\ge \Pr(X \le s)
> && \text{(probabilities are non-negative)} \\
> &= {\mathbb{F}\mathopen{}\left(s\right)\mathclose{}}
> && \text{(definition of the CDF)}
> \end{aligned}$$
>
> *Limit at* $-\infty$. The [events](probability-basics.llms.md#def-event) $A_n = \{X \le -n\}$, $n = 1, 2, \ldots$, are decreasing, and their [intersection](https://morrison-lab.github.io/mcs/chapters/set-operations.html#def-intersection) is empty, because every [outcome](probability-basics.llms.md#def-experiment-outcome) $\omega$ has $X(\omega) > -n$ once $n > -X(\omega)$. By [continuity of probability](probability-basics.llms.md#thm-continuity-probability), ${\mathbb{F}\mathopen{}\left(-n\right)\mathclose{}} = \Pr(A_n) \to 0$. For $t \le -n$, $0 \le {\mathbb{F}\mathopen{}\left(t\right)\mathclose{}} \le {\mathbb{F}\mathopen{}\left(-n\right)\mathclose{}}$, because $\mathbb{F}$ is non-decreasing, so ${\mathbb{F}\mathopen{}\left(t\right)\mathclose{}} \to 0$ as $t \to -\infty$.
>
> *Limit at* $\infty$. The events $B_n = \{X > n\}$ are decreasing, and their intersection is empty, because every outcome $\omega$ has $X(\omega) \le n$ once $n \ge X(\omega)$. By continuity of probability, $\Pr(B_n) \to 0$, so, by the [complement rule](probability-basics.llms.md#cor-p-neg0):
>
> $$\begin{aligned}
> {\mathbb{F}\mathopen{}\left(n\right)\mathclose{}}
> &= 1 - \Pr(X > n)
> && \text{(complement rule)} \\
> &\to 1 - 0
> && \text{(} \Pr(B_n) \to 0 \text{)}
> \end{aligned}$$
>
> For $t \ge n$, ${\mathbb{F}\mathopen{}\left(n\right)\mathclose{}} \le {\mathbb{F}\mathopen{}\left(t\right)\mathclose{}} \le 1$, because $\mathbb{F}$ is non-decreasing, so ${\mathbb{F}\mathopen{}\left(t\right)\mathclose{}} \to 1$ as $t \to \infty$.

> **NOTE:**
>
> **Theorem 2 (The CDF determines the distribution)** If [random variables](random-variables.llms.md#def-random-variable) $X$ and $Y$ have the same [CDF](#def-cdf), then $\Pr(X \in B) = \Pr(Y \in B)$ for every [Borel set](https://en.wikipedia.org/wiki/Borel_set) $B \subseteq \mathbb{R}$, which includes every [interval](https://morrison-lab.github.io/mcs/chapters/subsets.html#def-interval), and every [set](https://morrison-lab.github.io/mcs/chapters/sets.html#def-set) built from intervals by [countably many](https://morrison-lab.github.io/mcs/chapters/cardinality.html#def-countable-set) [unions](https://morrison-lab.github.io/mcs/chapters/set-operations.html#def-union), [intersections](https://morrison-lab.github.io/mcs/chapters/set-operations.html#def-intersection), and [complements](https://morrison-lab.github.io/mcs/chapters/set-operations.html#def-complement).

> **NOTE:**
>
> *Remark*. The [proof](https://morrison-lab.github.io/mcs/chapters/direct-proof.html#def-proof) needs [measure](https://morrison-lab.github.io/mds/measures-measure-spaces.html#def-measure) theory beyond these notes [\[1\]](#ref-wikipedia_cumulative_distribution_function), [\[2\]](#ref-billingsley1995probability).

# 2 Quantile functions

> **NOTE:**
>
> **Definition 2 (Quantile function (population inverse CDF))** For a [random variable](random-variables.llms.md#def-random-variable) $X$ with [cumulative distribution function (CDF)](#def-cdf) $\mathbb{F}$, its population **quantile function** (generalized [inverse](https://morrison-lab.github.io/mcs/chapters/functions.html#def-inverse-function) of $\mathbb{F}$) is [\[3\]](#ref-wikipedia_quantile_function):
>
> $${\mathbb{Q}\mathopen{}\left(p\right)\mathclose{}} \stackrel{\text{def}}{=}\inf {\mathopen{}\left\{t : {\mathbb{F}\mathopen{}\left(t\right)\mathclose{}} \ge p\right\}\mathclose{}}, \quad p \in (0, 1).$$

> **NOTE:**
>
> *Remark*.
>
> The restriction to $p \in (0, 1)$ makes ${\mathbb{Q}\mathopen{}\left(p\right)\mathclose{}}$ a [real number](https://morrison-lab.github.io/mcs/chapters/sets.html#def-real-numbers): for $p = 1$, the [set](https://morrison-lab.github.io/mcs/chapters/sets.html#def-set) ${{\mathopen{}\left\{t : {\mathbb{F}\mathopen{}\left(t\right)\mathclose{}} \ge 1\right\}\mathclose{}}}$ is empty whenever ${\mathbb{F}\mathopen{}\left(t\right)\mathclose{}} < 1$ for every $t$, as for a [Gaussian distribution](random-variables.llms.md#def-normal), and the [infimum](https://morrison-lab.github.io/mds/algebra-convexity.html#def-infimum) of the [empty set](https://morrison-lab.github.io/mcs/chapters/sets.html#def-empty-set) is $+\infty$.

> **NOTE:**
>
> **Example 2 (Median of the number of heads)** From [Example 1](#exm-cdf), ${\mathbb{F}\mathopen{}\left(t\right)\mathclose{}} \ge 0.5$ first holds at $t = 1$, so the median of the number of heads is ${\mathbb{Q}\mathopen{}\left(0.5\right)\mathclose{}} = 1$.

> **NOTE:**
>
> **Example 3 (CDF and quartiles of fuel economy in the Auto data)** In the Auto data of the [car model](probability-basics.llms.md#exm-random-experiment) example, pick a car model [at random](probability-basics.llms.md#def-random-choice), and let $X$ [denote](https://morrison-lab.github.io/mcs/chapters/expressions-algorithms.html#def-denotes) its fuel economy in miles per gallon. Each car model has the same [probability](probability-basics.llms.md#def-probability) of being picked. By [Definition 1](#def-cdf), ${\mathbb{F}\mathopen{}\left(t\right)\mathclose{}}$ is therefore the [fraction](https://morrison-lab.github.io/mds/algebra-sums.html#def-fraction) of car models with fuel economy at most $t$. For example, ${\mathbb{F}\mathopen{}\left(20\right)\mathclose{}}$ is:
>
> ## Python
>
> Show code
>
> ``` python
> import pandas as pd
>
> auto = pd.read_csv("data/auto.csv")
> mpg = auto["mpg"].to_numpy()
>
> is_at_most_20 = mpg <= 20
> is_at_most_20.mean().item()
> #> 0.40816326530612246
> ```
>
> ## R
>
> Show code
>
> ``` downlit
> auto <- readr::read_csv("data/auto.csv", show_col_types = FALSE)
>
> cdf_mpg <- stats::ecdf(auto$mpg)
> cdf_mpg(20)
> #> [1] 0.4081633
> ```
>
> By [Definition 2](#def-quantile-function), ${\mathbb{Q}\mathopen{}\left(p\right)\mathclose{}}$ is the smallest fuel economy at which $\mathbb{F}$ reaches $p$. The three quartiles are ${\mathbb{Q}\mathopen{}\left(0.25\right)\mathclose{}}$, ${\mathbb{Q}\mathopen{}\left(0.5\right)\mathclose{}}$, and ${\mathbb{Q}\mathopen{}\left(0.75\right)\mathclose{}}$:
>
> ## Python
>
> Show code
>
> ``` python
> import numpy as np
>
> probabilities = [0.25, 0.5, 0.75]
> quartiles = np.quantile(mpg, probabilities, method="inverted_cdf")
> quartiles.tolist()
> #> [17.0, 22.5, 29.0]
> ```
>
> ## R
>
> Show code
>
> ``` downlit
> # type = 1 inverts the CDF, as the definition does
> probabilities <- c(0.25, 0.5, 0.75)
> quartiles <- stats::quantile(auto$mpg, probabilities, type = 1)
> quartiles
> #>  25%  50%  75% 
> #> 17.0 22.5 29.0
> ```
>
> [Figure 1](#fig-quantile-function-auto) shows $\mathbb{F}$ and the quartiles. $\mathbb{F}$ jumps at each fuel economy in the data, and each closed dot marks its value at the jump. Each dashed line starts at a height $p$ on the vertical axis, meets a jump that reaches $p$, and drops to ${\mathbb{Q}\mathopen{}\left(p\right)\mathclose{}}$ on the horizontal axis.
>
> > **NOTE:**
> >
> > Show code
> >
> > ``` python
> > import matplotlib.pyplot as plt
> >
> > values, counts = np.unique(mpg, return_counts=True)
> > heights = counts.cumsum() / mpg.size
> > # the last piece runs to 50, past the largest value
> > next_values = np.append(values[1:], 50)
> > lowest = values[0]
> >
> > fig, ax = plt.subplots(figsize=(6, 3.5), layout="constrained")
> > ax.hlines(heights, values, next_values, colors="#0072B2")
> > ax.scatter(values, heights, s=6, color="#0072B2")
> > ax.hlines(
> >     probabilities, lowest, quartiles,
> >     colors="#D55E00", linestyles="dashed",
> > )
> > ax.vlines(
> >     quartiles, 0, probabilities,
> >     colors="#D55E00", linestyles="dashed",
> > )
> > ax.set_xlabel("fuel economy t (miles per gallon)")
> > ax.set_ylabel("fraction of models at or below t")
> > plt.show()
> > ```
> >
> > Show code
> >
> > ``` downlit
> > # the last piece runs to 50, past the largest value
> > cdf_pieces <- auto |>
> >   dplyr::count(mpg) |>
> >   dplyr::mutate(
> >     height = cumsum(n) / sum(n),
> >     next_mpg = dplyr::lead(mpg, default = 50)
> >   )
> > lowest <- min(cdf_pieces$mpg)
> > quartile_lines <- tibble::tibble(
> >   height = probabilities,
> >   value = quartiles,
> >   start = lowest
> > )
> >
> > cdf_pieces |>
> >   dplyr::rename(
> >     `fuel economy t (miles per gallon)` = mpg,
> >     `fraction of models at or below t` = height
> >   ) |>
> >   ggplot2::ggplot() +
> >   ggplot2::aes(
> >     x = `fuel economy t (miles per gallon)`,
> >     y = `fraction of models at or below t`
> >   ) +
> >   ggplot2::geom_segment(
> >     ggplot2::aes(
> >       xend = next_mpg,
> >       yend = `fraction of models at or below t`
> >     ),
> >     colour = "#0072B2"
> >   ) +
> >   ggplot2::geom_point(colour = "#0072B2", size = 0.8) +
> >   ggplot2::geom_segment(
> >     data = quartile_lines,
> >     ggplot2::aes(x = start, xend = value, y = height, yend = height),
> >     colour = "#D55E00",
> >     linetype = "dashed"
> >   ) +
> >   ggplot2::geom_segment(
> >     data = quartile_lines,
> >     ggplot2::aes(x = value, xend = value, y = 0, yend = height),
> >     colour = "#D55E00",
> >     linetype = "dashed"
> >   ) +
> >   ggplot2::theme_minimal()
> > ```
> >
> > ## Python
> >
> > [![Flat pieces that rise from 0 at 9 miles per gallon to 1 at about 47, each with a closed dot at its left end. Dashed lines from the heights 0.25, 0.5 and 0.75 meet the jumps and drop to 17, 22.5 and 29 miles per gallon.](cumulative-distributions_files/figure-html/quantile-function-auto-py-1.png)](cumulative-distributions_files/figure-html/quantile-function-auto-py-1.png "Figure 1: CDF of the fuel economy of a car model picked at random from the Auto data, with its three quartiles.")
> >
> > ## R
> >
> > [![Flat pieces that rise from 0 at 9 miles per gallon to 1 at about 47, each with a closed dot at its left end. Dashed lines from the heights 0.25, 0.5 and 0.75 meet the jumps and drop to 17, 22.5 and 29 miles per gallon.](cumulative-distributions_files/figure-html/quantile-function-auto-r-3.png)](cumulative-distributions_files/figure-html/quantile-function-auto-r-3.png "Figure 1: CDF of the fuel economy of a car model picked at random from the Auto data, with its three quartiles.")
> >
> > Figure 1: [CDF](#def-cdf) of the fuel economy of a car model picked [at random](probability-basics.llms.md#def-random-choice) from the Auto data, with its three quartiles.
>
> The second of the three, ${\mathbb{Q}\mathopen{}\left(0.5\right)\mathclose{}}$, is 22.5 miles per gallon. At least half of the car models have a fuel economy at or below it.

> **NOTE:**
>
> *Remark*. [Figure 2](#fig-pmf-cdf-quantile) shows the [mass function](random-variables.llms.md#def-pmf), [CDF](#def-cdf) and [quantile function](#def-quantile-function) of the number of heads in two fair coin flips (top row), beside the [density](random-variables.llms.md#def-pdf), CDF and quantile function of a standard [normal](random-variables.llms.md#def-normal) variable (bottom row).

> **NOTE:**
>
> Show code
>
> ``` downlit
> # One ggplot2 figure serves every format:
> # qnp::interactive_plot() turns it into an interactive plotly widget
> # in HTML formats,
> # with the alt text as the aria-label,
> # and the handout and other formats draw it as it is.
> # Top row: X = number of heads in two fair coin flips,
> # so the pmf is 1/4, 1/2, 1/4 on 0, 1, 2, as in the examples above.
> # Bottom row: the standard normal distribution;
> # the density is shaded up to t = 1
> # to show that the CDF at t is the area to its left.
> local({
>   library(ggplot2)
>
>   heads <- 0:2
>   pmf <- c(1, 2, 1) / 4
>   cdf_steps <- cumsum(pmf)
>   shade_at <- 1
>   z <- seq(-3.5, 3.5, length.out = 300)
>   p_grid <- seq(0.005, 0.995, length.out = 300)
>   z_shade <- z[z <= shade_at]
>   blue <- "#1f77b4"
>
>   panel_names <- c(
>     "Coin flips: mass function",
>     "Coin flips: CDF",
>     "Coin flips: quantile function",
>     "Normal: density",
>     "Normal: CDF",
>     "Normal: quantile function"
>   )
>   panel_data <- function(panel, x, y) {
>     data.frame(
>       panel = factor(panel, levels = panel_names),
>       x = x,
>       y = y
>     )
>   }
>
>   # A discrete CDF is a right-continuous step function:
>   # it takes the upper value at each jump,
>   # so the closed dot is at the top of the jump.
>   # A discrete quantile function is left-continuous:
>   # it takes the lower value at each jump,
>   # so the closed dot is at the bottom.
>   # Each flat piece is a segment, with no vertical connector.
>   cdf_levels <- c(0, cdf_steps)
>   cdf_below <- head(cdf_levels, -1)
>   jump_probs <- head(cdf_steps, -1)
>   heads_below <- head(heads, -1)
>   heads_above <- tail(heads, -1)
>   cdf_left <- min(heads) - 1
>   cdf_right <- max(heads) + 1
>   cdf_starts <- c(cdf_left, heads)
>   cdf_ends <- c(heads, cdf_right)
>   quantile_starts <- c(0, jump_probs)
>   quantile_ends <- c(jump_probs, 1)
>   cdf_panel <- factor(panel_names[2], levels = panel_names)
>   quantile_panel <- factor(panel_names[3], levels = panel_names)
>
>   bars <- panel_data(panel_names[1], heads, pmf)
>   cdf_segments <- tibble::tibble(
>     panel = cdf_panel,
>     x = cdf_starts,
>     xend = cdf_ends,
>     y = cdf_levels,
>     yend = cdf_levels
>   )
>   quantile_segments <- tibble::tibble(
>     panel = quantile_panel,
>     x = quantile_starts,
>     xend = quantile_ends,
>     y = heads,
>     yend = heads
>   )
>   segments <- dplyr::bind_rows(cdf_segments, quantile_segments)
>   closed_cdf <- panel_data(panel_names[2], heads, cdf_steps)
>   closed_quantile <- panel_data(panel_names[3], jump_probs, heads_below)
>   closed_dots <- dplyr::bind_rows(closed_cdf, closed_quantile)
>   open_cdf <- panel_data(panel_names[2], heads, cdf_below)
>   open_quantile <- panel_data(panel_names[3], jump_probs, heads_above)
>   open_dots <- dplyr::bind_rows(open_cdf, open_quantile)
>   curves <- rbind(
>     panel_data(panel_names[4], z, dnorm(z)),
>     panel_data(panel_names[5], z, pnorm(z)),
>     panel_data(panel_names[6], p_grid, qnorm(p_grid))
>   )
>   shaded <- panel_data(
>     panel_names[4],
>     c(z_shade, shade_at),
>     c(dnorm(z_shade), 0)
>   )
>   marked <- panel_data(panel_names[5], shade_at, pnorm(shade_at))
>
>   pmf_cdf_quantile <- ggplot(mapping = aes(x = x, y = y)) +
>     geom_col(
>       data = bars,
>       fill = blue,
>       width = 0.6
>     ) +
>     geom_segment(
>       data = segments,
>       mapping = aes(xend = xend, yend = yend),
>       colour = blue
>     ) +
>     geom_point(
>       data = open_dots,
>       shape = 21,
>       fill = "white",
>       colour = blue
>     ) +
>     geom_point(
>       data = closed_dots,
>       colour = blue
>     ) +
>     geom_line(
>       data = curves,
>       colour = blue
>     ) +
>     geom_ribbon(
>       data = shaded,
>       mapping = aes(ymin = 0, ymax = y),
>       fill = blue,
>       alpha = 0.3
>     ) +
>     geom_point(
>       data = marked,
>       colour = blue
>     ) +
>     facet_wrap(
>       ~panel,
>       nrow = 2,
>       scales = "free"
>     ) +
>     labs(
>       x = NULL,
>       y = NULL
>     ) +
>     theme_minimal() +
>     theme(panel.spacing = unit(2, "lines"))
>
>   qnp::interactive_plot(
>     plot = pmf_cdf_quantile,
>     alt = fig_alt
>   )
> })
> ```
>
> Figure 2: A [probability mass function](random-variables.llms.md#def-pmf), [cumulative distribution function](#def-cdf) and [quantile function](#def-quantile-function) for a [discrete random variable](random-variables.llms.md#def-discrete-rv) (top row: the number of heads in two fair coin flips) and a [continuous](random-variables.llms.md#def-continuous-rv) one (bottom row: the [standard normal distribution](random-variables.llms.md#def-std-normal)). The shaded area under the [normal density](random-variables.llms.md#def-normal) up to a point equals the [CDF](#def-cdf) at that point. The quantile function reverses the CDF: its axes are the CDF’s, swapped. At each jump of a [discrete](random-variables.llms.md#def-discrete-rv) CDF, a closed dot marks the value the CDF takes at that point and an open dot marks the value it does not take there. The CDF takes the value at the top of each jump. The discrete quantile function jumps at the same [probabilities](probability-basics.llms.md#def-probability), with the closed dot at the bottom of each jump and the open dot at the top.

# 3 Densities from cumulative distribution functions

> **NOTE:**
>
> **Theorem 3 (A density integrates to the CDF)**
>
> If $X$ is a [continuous random variable](random-variables.llms.md#def-continuous-rv) with [density](random-variables.llms.md#def-pdf) $f$ and [CDF](#def-cdf) $\mathbb{F}$, then for every $t$, the value ${\mathbb{F}\mathopen{}\left(t\right)\mathclose{}}$ is the [integral](https://morrison-lab.github.io/mds/measures-integrals.html#def-integral) of $f$ from $-\infty$ to $t$:
>
> $${\mathbb{F}\mathopen{}\left(t\right)\mathclose{}} = \int_{-\infty}^{t} f(x)\,dx \tag{2}$$

> **NOTE:**
>
> *Proof*. For any $a < t$, $\{X \le t\}$ is the [disjoint](https://morrison-lab.github.io/mcs/chapters/set-operations.html#def-disjoint-sets) [union](https://morrison-lab.github.io/mcs/chapters/set-operations.html#def-union) of $\{X \le a\}$ and $\{a < X \le t\}$, and $\Pr(X = a) = 0$ because $X$ is [continuous](random-variables.llms.md#def-continuous-rv). So:
>
> $$\begin{aligned}
> {\mathbb{F}\mathopen{}\left(t\right)\mathclose{}}
> &= \Pr(X \le a) + \Pr(a < X \le t)
> && \text{(additivity, and the definition of the CDF)} \\
> &= {\mathbb{F}\mathopen{}\left(a\right)\mathclose{}} + \Pr(a \le X \le t)
> && \text{(definition of the CDF; } \Pr(X = a) = 0 \text{)} \\
> &= {\mathbb{F}\mathopen{}\left(a\right)\mathclose{}} + \int_a^t f(x)\,dx
> && \text{(definition of the density)}
> \end{aligned}$$
>
> Letting $a \to -\infty$, ${\mathbb{F}\mathopen{}\left(a\right)\mathclose{}} \to 0$ ([Theorem 1](#thm-cdf-properties)), which gives ${\mathbb{F}\mathopen{}\left(t\right)\mathclose{}} = \int_{-\infty}^{t} f(x)\,dx$.

> **NOTE:**
>
> **Theorem 4 (The derivative of the CDF is the density where the density is continuous)** If $X$ is a [continuous random variable](random-variables.llms.md#def-continuous-rv) with [density](random-variables.llms.md#def-pdf) $f$ and [CDF](#def-cdf) $\mathbb{F}$, then at every $t$ where $f$ is [continuous](https://morrison-lab.github.io/mds/calculus-integration.html#def-continuous):
>
> $$f(t) = \frac{\partial}{\partial t} {\mathbb{F}\mathopen{}\left(t\right)\mathclose{}}$$

> **NOTE:**
>
> *Proof*. By [Theorem 3](#thm-density-vs-CDF), ${\mathbb{F}\mathopen{}\left(t\right)\mathclose{}} = \int_{-\infty}^{t} f(x)\,dx$. The fundamental [theorem](https://morrison-lab.github.io/mcs/chapters/direct-proof.html#def-theorem) of calculus then gives $\frac{\partial}{\partial t} \int_{-\infty}^{t} f(x)\,dx = f(t)$ at every $t$ where $f$ is [continuous](https://morrison-lab.github.io/mds/calculus-integration.html#def-continuous).

> **NOTE:**
>
> **Corollary 1 (A CDF has its density as derivative at all but finitely many points)** If $X$ is a [continuous random variable](random-variables.llms.md#def-continuous-rv) with [CDF](#def-cdf) $\mathbb{F}$ and a [density](random-variables.llms.md#def-pdf) $f$ that is [continuous at](https://morrison-lab.github.io/mds/calculus-integration.html#def-continuous) all but [finitely many](https://morrison-lab.github.io/mcs/chapters/cardinality.html#def-finite-set) points, then $\mathbb{F}$ is [differentiable](https://morrison-lab.github.io/mds/calculus-derivatives.html#def-differentiable) with $\mathbb{F}' = f$ at all but finitely many points.

> **NOTE:**
>
> *Proof*. At every point $t$ where $f$ is [continuous](https://morrison-lab.github.io/mds/calculus-integration.html#def-continuous), [Theorem 4](#thm-cdf-derivative-is-density) gives $\mathbb{F}'(t) = f(t)$, and by assumption those are all but [finitely many](https://morrison-lab.github.io/mcs/chapters/cardinality.html#def-finite-set) points.

> **NOTE:**
>
> *Remark*. Every [density](random-variables.llms.md#def-pdf) in these notes is [continuous at](https://morrison-lab.github.io/mds/calculus-integration.html#def-continuous) all but [finitely many](https://morrison-lab.github.io/mcs/chapters/cardinality.html#def-finite-set) points, so [Corollary 1](#cor-cdf-derivative-density-ae) applies to each of them.

> **NOTE:**
>
> **Example 4 (CDF and density of a uniform random variable)**
>
> For $X \sim \text{Uniform}(0, 1)$ with the [density](random-variables.llms.md#def-pdf) $f$ of [Definition: Uniform distribution on an interval](random-variables.llms.md#def-uniform), and $t \in [0, 1]$:
>
> $$\begin{aligned}
> {\mathbb{F}\mathopen{}\left(t\right)\mathclose{}}
> &= \int_{-\infty}^{t} f(x)\,dx
> && \text{(the CDF is the integral of the density)} \\
> &= \int_{-\infty}^{0} 0\,dx + \int_{0}^{t} 1\,dx
> && \text{(split at 0, and substitute } f \text{)} \\
> &= t
> && \text{(integrate)}
> \end{aligned}$$
>
> For $t \in (0, 1)$, where $f$ is [continuous](https://morrison-lab.github.io/mds/calculus-integration.html#def-continuous),
>
> $$\begin{aligned}
> \frac{\partial}{\partial t} {\mathbb{F}\mathopen{}\left(t\right)\mathclose{}} &= 1 \\
> &= f(t).
> \end{aligned}$$
>
> At $t = 1$, $f$ jumps from 1 to 0, and $\mathbb{F}$ has no [derivative](https://morrison-lab.github.io/mds/calculus-derivatives.html#def-derivative): its [slope](https://morrison-lab.github.io/mds/algebra-polynomials.html#def-slope) is 1 on the left and 0 on the right.

> **NOTE:**
>
> **Theorem 5 (A piecewise-smooth CDF has its derivative as a density)** If the [CDF](#def-cdf) $\mathbb{F}$ of a [random variable](random-variables.llms.md#def-random-variable) $X$ is [continuous](https://morrison-lab.github.io/mds/calculus-integration.html#def-continuous) everywhere, and has a continuous [derivative](https://morrison-lab.github.io/mds/calculus-derivatives.html#def-derivative) at all but [finitely many](https://morrison-lab.github.io/mcs/chapters/cardinality.html#def-finite-set) points, then $X$ is [continuous](random-variables.llms.md#def-continuous-rv), and $\mathbb{F}'$ (given any values at the finitely many exceptional points) is a [density](random-variables.llms.md#def-pdf) of $X$.

> **NOTE:**
>
> *Proof*. For [events](probability-basics.llms.md#def-event) $A \subseteq B$, $B$ is the [disjoint](https://morrison-lab.github.io/mcs/chapters/set-operations.html#def-disjoint-sets) [union](https://morrison-lab.github.io/mcs/chapters/set-operations.html#def-union) of $A$ and $B \setminus A$, so additivity gives $\Pr(A) \le \Pr(B)$. For any $x$ and $\Delta> 0$, $\{X = x\} \subseteq \{x - \Delta< X \le x\}$, so:
>
> $$\begin{aligned}
> 0
> &\le \Pr(X = x)
> && \text{(probabilities are non-negative)} \\
> &\le \Pr(x - \Delta< X \le x)
> && \text{(} \{X = x\} \subseteq \{x - \Delta< X \le x\} \text{)} \\
> &= {\mathbb{F}\mathopen{}\left(x\right)\mathclose{}} - {\mathbb{F}\mathopen{}\left(x - \Delta\right)\mathclose{}}
> && \text{(additivity, and the definition of the CDF)}
> \end{aligned}$$
>
> and ${\mathbb{F}\mathopen{}\left(x\right)\mathclose{}} - {\mathbb{F}\mathopen{}\left(x - \Delta\right)\mathclose{}} \to 0$ as $\Delta\downarrow 0$, because $\mathbb{F}$ is [continuous](https://morrison-lab.github.io/mds/calculus-integration.html#def-continuous). So $\Pr(X = x) = 0$ for every $x$, and $X$ is continuous. Then, for $a \le b$:
>
> $$\begin{aligned}
> \Pr(a \le X \le b)
> &= \Pr(a < X \le b)
> && \text{(} \Pr(X = a) = 0 \text{)} \\
> &= {\mathbb{F}\mathopen{}\left(b\right)\mathclose{}} - {\mathbb{F}\mathopen{}\left(a\right)\mathclose{}}
> && \text{(additivity, and the definition of the CDF)} \\
> &= \int_a^b \mathbb{F}'(x)\,dx
> && \text{(fundamental theorem of calculus)}
> \end{aligned}$$
>
> The last equality applies the fundamental [theorem](https://morrison-lab.github.io/mcs/chapters/direct-proof.html#def-theorem) of calculus on each piece of $[a, b]$ between exceptional points, where $\mathbb{F}'$ is continuous, and joins the pieces using the [continuity](https://morrison-lab.github.io/mds/calculus-integration.html#def-continuous) of $\mathbb{F}$ at the exceptional points. Finally, $\mathbb{F}' \ge 0$ wherever it is defined, because [every CDF is non-decreasing](#thm-cdf-properties).
>
> In detail, let $a = t_0 < t_1 < \cdots < t_m = b$ be $a$, $b$, and the exceptional points between them. The [derivative](https://morrison-lab.github.io/mds/calculus-derivatives.html#def-derivative) $\mathbb{F}'$ can have no [upper bound](https://morrison-lab.github.io/mds/algebra-convexity.html#def-upper-bound) next to an exceptional point, as for ${\mathbb{F}\mathopen{}\left(t\right)\mathclose{}} = \sqrt{t}$ on $[0, 1]$, whose derivative $1 / (2 \sqrt{t})$ has no upper bound near $0$. So the [fundamental theorem of calculus](https://morrison-lab.github.io/mds/calculus-ftc.html#thm-ftc-part2) is applied on a slightly smaller piece $[t_{j - 1} + \Delta, t_j - \Delta]$, where $\mathbb{F}'$ is continuous, for $\Delta\in (0, (t_j - t_{j - 1}) / 2)$:
>
> $$\begin{aligned}
> {\mathbb{F}\mathopen{}\left(t_j\right)\mathclose{}} - {\mathbb{F}\mathopen{}\left(t_{j - 1}\right)\mathclose{}}
> &= \lim_{\Delta\downarrow 0} \mathopen{}\left[{\mathbb{F}\mathopen{}\left(t_j - \Delta\right)\mathclose{}} - {\mathbb{F}\mathopen{}\left(t_{j - 1} + \Delta\right)\mathclose{}}\right]\mathclose{}
> && \text{(} \mathbb{F}\text{ is continuous at } t_{j - 1} \text{ and } t_j \text{)} \\
> &= \lim_{\Delta\downarrow 0} \int_{t_{j - 1} + \Delta}^{t_j - \Delta} \mathbb{F}'(x)\,dx
> && \text{(fundamental theorem of calculus)} \\
> &= \int_{t_{j - 1}}^{t_j} \mathbb{F}'(x)\,dx
> && \text{(monotone convergence, since } \mathbb{F}' \ge 0 \text{)}
> \end{aligned}
> \tag{3}$$
>
> The integral on a piece is finite, because it equals ${\mathbb{F}\mathopen{}\left(t_j\right)\mathclose{}} - {\mathbb{F}\mathopen{}\left(t_{j - 1}\right)\mathclose{}}$.
>
> Summing over the pieces gives the last step:
>
> $$\begin{aligned}
> {\mathbb{F}\mathopen{}\left(b\right)\mathclose{}} - {\mathbb{F}\mathopen{}\left(a\right)\mathclose{}}
> &= \sum_{j=1}^{m} \mathopen{}\left[{\mathbb{F}\mathopen{}\left(t_j\right)\mathclose{}} - {\mathbb{F}\mathopen{}\left(t_{j - 1}\right)\mathclose{}}\right]\mathclose{}
> && \text{(the sum telescopes)} \\
> &= \sum_{j=1}^{m} \int_{t_{j - 1}}^{t_j} \mathbb{F}'(x)\,dx
> && \text{(the result for each piece)} \\
> &= \int_a^b \mathbb{F}'(x)\,dx
> && \text{(additivity of the integral over adjacent intervals)}
> \end{aligned}
> \tag{4}$$

> **NOTE:**
>
> **Example 5 (A density from a CDF with a corner)** Let $X$ have [CDF](#def-cdf) ${\mathbb{F}\mathopen{}\left(t\right)\mathclose{}} = 0$ for $t < 0$, ${\mathbb{F}\mathopen{}\left(t\right)\mathclose{}} = t^2$ for $0 \le t \le 1$, and ${\mathbb{F}\mathopen{}\left(t\right)\mathclose{}} = 1$ for $t > 1$. This $\mathbb{F}$ is [continuous](https://morrison-lab.github.io/mds/calculus-integration.html#def-continuous) everywhere, and has a continuous [derivative](https://morrison-lab.github.io/mds/calculus-derivatives.html#def-derivative) everywhere except $t = 1$, where its [slope](https://morrison-lab.github.io/mds/algebra-polynomials.html#def-slope) drops from 2 to 0. By [Theorem 5](#thm-cdf-derivative-density), $X$ is continuous with [density](random-variables.llms.md#def-pdf) $f(t) = 2t$ for $0 \le t < 1$ and $f(t) = 0$ otherwise. As a check, $\int_0^1 2t\,dt = 1$.

> **NOTE:**
>
> **Theorem 6 (A density as a limit of interval probabilities)**
>
> If $X$ is a [continuous random variable](random-variables.llms.md#def-continuous-rv) with [density](random-variables.llms.md#def-pdf) $f$, and $f$ is [continuous at](https://morrison-lab.github.io/mds/calculus-integration.html#def-continuous) $x$, then $f(x)$ is the [limit](https://morrison-lab.github.io/mds/calculus-derivatives.html#def-limit) of the [probability](probability-basics.llms.md#def-probability) that $X$ falls in an [interval](https://morrison-lab.github.io/mcs/chapters/subsets.html#def-interval) starting at $x$, divided by the width of that interval, as that width shrinks to 0:
>
> $$f(x) = \lim_{\Delta\downarrow 0} \frac{\Pr(x \le X < x + \Delta)}{\Delta}$$

> **NOTE:**
>
> *Proof*. For $\Delta> 0$:
>
> $$\begin{aligned}
> \frac{\Pr(x \le X < x + \Delta)}{\Delta}
> &= \frac{\Pr(x < X \le x + \Delta)}{\Delta}
> && \text{(} \Pr(X = x) = 0 \text{ and } \Pr(X = x + \Delta) = 0 \text{)} \\
> &= \frac{{\mathbb{F}\mathopen{}\left(x + \Delta\right)\mathclose{}} - {\mathbb{F}\mathopen{}\left(x\right)\mathclose{}}}{\Delta}
> && \text{(additivity, and the definition of the CDF)}
> \end{aligned}$$
>
> By [Theorem 4](#thm-cdf-derivative-is-density), $\mathbb{F}$ is [differentiable at](https://morrison-lab.github.io/mds/calculus-derivatives.html#def-differentiable) $x$ with $\mathbb{F}'(x) = f(x)$, so this [difference quotient](https://morrison-lab.github.io/mds/calculus-derivatives.html#def-difference-quotient) [tends to](https://morrison-lab.github.io/mds/calculus-derivatives.html#def-limit) $f(x)$ as $\Delta\downarrow 0$.

> **NOTE:**
>
> *Remark*. For small $\Delta> 0$, $f(x) \cdot\Delta\approx \Pr(x \le X < x + \Delta)$. Although a [density](random-variables.llms.md#def-pdf) is not unique ([Theorem: A density is not unique](random-variables.llms.md#thm-density-not-unique)), this [limit](https://morrison-lab.github.io/mds/calculus-derivatives.html#def-limit) pins down its value at every point where it is [continuous](https://morrison-lab.github.io/mds/calculus-integration.html#def-continuous).
>
> See also Rothman et al. [\[4\]](#ref-me4) (Chapter 22, p. 535).

> **NOTE:**
>
> **Example 6 (The uniform density as a limit)**
>
> For $X \sim \text{Uniform}(0, 1)$ and $x \in [0, 1)$, $\Pr(x \le X < x + \Delta) = \Delta$ once $\Delta\le 1 - x$, so:
>
> $$\begin{aligned}
> f(x)
> &= \lim_{\Delta\downarrow 0} \frac{\Delta}{\Delta} \\
> &= 1
> \end{aligned}$$
>
> For $x < 0$ or $x > 1$, the [interval](https://morrison-lab.github.io/mcs/chapters/subsets.html#def-interval) eventually misses $[0, 1]$, so the [limit](https://morrison-lab.github.io/mds/calculus-derivatives.html#def-limit) is $0$. Both agree with the [density](random-variables.llms.md#def-pdf) of [Definition: Uniform distribution on an interval](random-variables.llms.md#def-uniform).

> **NOTE:**
>
> **Proposition 1 (The density limit is the right derivative of the CDF)** If $X$ is a [continuous random variable](random-variables.llms.md#def-continuous-rv) with [CDF](#def-cdf) $\mathbb{F}$, then for every $x$:
>
> $$\lim_{\Delta\downarrow 0} \frac{\Pr(x \le X < x + \Delta)}{\Delta}
> = \lim_{\Delta\downarrow 0} \frac{{\mathbb{F}\mathopen{}\left(x + \Delta\right)\mathclose{}} - {\mathbb{F}\mathopen{}\left(x\right)\mathclose{}}}{\Delta}$$
>
> whenever either [limit exists](https://morrison-lab.github.io/mds/calculus-derivatives.html#def-limit); the right-hand side is the right [derivative](https://morrison-lab.github.io/mds/calculus-derivatives.html#def-derivative) of $\mathbb{F}$ at $x$.

> **NOTE:**
>
> *Proof*. The first two lines of the [proof](https://morrison-lab.github.io/mcs/chapters/direct-proof.html#def-proof) of [Theorem 6](#thm-density-limit) use only that $X$ is [continuous](random-variables.llms.md#def-continuous-rv), so for every $\Delta> 0$ the two [quotients](https://morrison-lab.github.io/mds/algebra-sums.html#def-quotient) are equal. Equal [functions](https://morrison-lab.github.io/mcs/chapters/functions.html#def-function) of $\Delta$ have the same [limit](https://morrison-lab.github.io/mds/calculus-derivatives.html#def-limit) as $\Delta\downarrow 0$, or both have none.

> **NOTE:**
>
> **Example 7 (The density limit at a jump)**
>
> At a point where $f$ is not [continuous](https://morrison-lab.github.io/mds/calculus-integration.html#def-continuous), the [limit](https://morrison-lab.github.io/mds/calculus-derivatives.html#def-limit) can differ from the chosen value $f(x)$. For $X \sim \text{Uniform}(0, 1)$ with the [density](random-variables.llms.md#def-pdf) $f$ of [Definition: Uniform distribution on an interval](random-variables.llms.md#def-uniform), which has $f(1) = 1$ and $f(x) = 0$ for $x > 1$, and for $\Delta> 0$:
>
> $$\begin{aligned}
> \Pr(1 \le X < 1 + \Delta)
> &= \Pr(1 \le X \le 1 + \Delta)
> && \text{(} \Pr(X = 1 + \Delta) = 0 \text{)} \\
> &= \int_1^{1 + \Delta} f(x)\,dx
> && \text{(definition of the density)} \\
> &= 0
> && \text{(} f = 0 \text{ on } (1, 1 + \Delta] \text{; one point does not change an integral)}
> \end{aligned}$$
>
> So the limit of $\Pr(1 \le X < 1 + \Delta) / \Delta$ at $x = 1$ is 0, although $f(1) = 1$. By [Proposition 1](#prp-density-limit-right-derivative), 0 is also the right [derivative](https://morrison-lab.github.io/mds/calculus-derivatives.html#def-derivative) of $\mathbb{F}$ at 1, matching the [slope](https://morrison-lab.github.io/mds/algebra-polynomials.html#def-slope) of 0 on the right in [Example 4](#exm-density-vs-CDF).

> **NOTE:**
>
> **Theorem 7 (Density functions integrate to 1)** If $X$ is a [continuous random variable](random-variables.llms.md#def-continuous-rv) with [density](random-variables.llms.md#def-pdf) $f$:
>
> $$\int_{-\infty}^{\infty} f(x)\, dx = 1$$

> **NOTE:**
>
> *Proof*. $$\begin{aligned}
> \int_{-\infty}^{\infty} f(x)\, dx
> &= \lim_{b \to \infty} \int_{-\infty}^{b} f(x)\, dx
> && \text{(definition of an improper integral)} \\
> &= \lim_{b \to \infty} {\mathbb{F}\mathopen{}\left(b\right)\mathclose{}}
> && \text{(the CDF is the integral of the density)} \\
> &= 1
> && \text{(limit of a CDF)}
> \end{aligned}$$
>
> The last equality is [Theorem 1](#thm-cdf-properties).

> **NOTE:**
>
> **Example 8 (The uniform density integrates to 1)** For $X \sim \text{Uniform}(0, 1)$ ([Definition: Uniform distribution on an interval](random-variables.llms.md#def-uniform)),
>
> $$\begin{aligned}
> \int_{-\infty}^{\infty} f(x)\,dx &= \int_0^1 1\,dx \\
> &= 1.
> \end{aligned}$$

# 4 Linear functions of a Gaussian random variable

> **NOTE:**
>
> **Theorem 8 (Gaussian distributions are closed under affine transformations)**
>
> Let $X$ have a [Gaussian distribution](random-variables.llms.md#def-normal) with parameters $\mu$ and $\sigma^2$, $X \sim {\operatorname{N}\mathopen{}\left(\mu, \sigma^2\right)\mathclose{}}$. Let $a$ and $b$ be numbers, where $a$ is not zero. Then $aX + b$ has a Gaussian distribution with parameters $a\mu+ b$ and $a^2\sigma^2$:
>
> $$aX + b \sim {\operatorname{N}\mathopen{}\left(a\mu+ b, a^2\sigma^2\right)\mathclose{}}
> \tag{5}$$

> **NOTE:**
>
> *Proof*. Let $Y = aX + b$. Let $f$ be the [density](random-variables.llms.md#def-pdf) of $X$. The [CDF](cumulative-distributions.llms.md#def-cdf) of $Y$ is $\mathbb{F}_Y\mathopen{}\left(y\right)\mathclose{} = \Pr(aX + b \le y)$. The density $f$ is [continuous](https://morrison-lab.github.io/mds/calculus-integration.html#def-continuous) everywhere. So at every $y$, the [derivative](https://morrison-lab.github.io/mds/calculus-derivatives.html#def-derivative) of $\mathbb{F}_Y\mathopen{}\left(y\right)\mathclose{}$ is the density of $Y$, by [the derivative of the CDF is the density](cumulative-distributions.llms.md#thm-cdf-derivative-is-density). To differentiate $\mathbb{F}_Y\mathopen{}\left(y\right)\mathclose{}$, write it through the CDF $\mathbb{F}_X$ of $X$. There are two cases, by the sign of $a$.
>
> - **Case** $a > 0$. Dividing by $a > 0$ leaves $\le$ as $\le$, so:
>
>   $$\begin{aligned}
>   \mathbb{F}_Y\mathopen{}\left(y\right)\mathclose{}
>   &= {\Pr\mathopen{}\left(X \le \frac{y-b}{a}\right)\mathclose{}}
>   && \text{(} aX + b \le y \iff X \le (y-b)/a \text{)} \\
>   &= \mathbb{F}_X\mathopen{}\left(\frac{y-b}{a}\right)\mathclose{}
>   && \text{(definition of the CDF)}
>   \end{aligned}$$
>
>   The [chain rule](https://morrison-lab.github.io/mds/calculus-derivatives.html#thm-chain-rule) gives the derivative:
>
>   $$\frac{\partial}{\partial y} \mathbb{F}_Y\mathopen{}\left(y\right)\mathclose{}
>   = \frac{1}{a} f\mathopen{}\left(\frac{y-b}{a}\right)\mathclose{}
>   = \frac{1}{\mathopen{}\left|a\right|\mathclose{}} f\mathopen{}\left(\frac{y-b}{a}\right)\mathclose{}
>   \quad \text{(} \mathopen{}\left|a\right|\mathclose{} = a \text{)}$$
>
> - **Case** $a < 0$. Dividing by $a < 0$ turns $\le$ into $\ge$, and $\Pr(X = x) = 0$ for a [continuous random variable](random-variables.llms.md#def-continuous-rv) $X$, so:
>
>   $$\begin{aligned}
>   \mathbb{F}_Y\mathopen{}\left(y\right)\mathclose{}
>   &= {\Pr\mathopen{}\left(X \ge \frac{y-b}{a}\right)\mathclose{}}
>   && \text{(} aX + b \le y \iff X \ge (y-b)/a \text{)} \\
>   &= 1 - \mathbb{F}_X\mathopen{}\left(\frac{y-b}{a}\right)\mathclose{}
>   && \text{(complement, and } \Pr(X = (y-b)/a) = 0 \text{)}
>   \end{aligned}$$
>
>   The chain rule gives the derivative:
>
>   $$\frac{\partial}{\partial y} \mathbb{F}_Y\mathopen{}\left(y\right)\mathclose{}
>   = -\frac{1}{a} f\mathopen{}\left(\frac{y-b}{a}\right)\mathclose{}
>   = \frac{1}{\mathopen{}\left|a\right|\mathclose{}} f\mathopen{}\left(\frac{y-b}{a}\right)\mathclose{}
>   \quad \text{(} \mathopen{}\left|a\right|\mathclose{} = -a \text{)}$$
>
> In both cases, $Y$ has density $\mathbb{p}(Y=y) = f\mathopen{}\left((y-b)/a\right)\mathclose{} / \mathopen{}\left|a\right|\mathclose{}$. Substitute the [Gaussian](random-variables.llms.md#def-normal) density of $X$:
>
> $$\begin{aligned}
> \mathbb{p}(Y=y)
> &= \frac{1}{\mathopen{}\left|a\right|\mathclose{}} \cdot\frac{1}{\sigma\sqrt{2\pi}} \text{e}^{-\frac{{\mathopen{}\left((y-b)/a - \mu\right)\mathclose{}}^2}{2\sigma^2}}
> && \text{(Gaussian density of } X \text{)} \\
> &= \frac{1}{\mathopen{}\left|a\right|\mathclose{}\sigma\sqrt{2\pi}} \text{e}^{-\frac{\mathopen{}\left((y-b-a\mu)/a\right)\mathclose{}^2}{2\sigma^2}}
> && \text{(common denominator } a \text{)} \\
> &= \frac{1}{\mathopen{}\left|a\right|\mathclose{}\sigma\sqrt{2\pi}} \text{e}^{-\frac{{\mathopen{}\left(y - \mathopen{}\left(a\mu+b\right)\mathclose{}\right)\mathclose{}}^2}{2a^2\sigma^2}}
> && \text{(} (u/a)^2 = u^2/a^2 \text{)} \\
> &= \frac{1}{\sqrt{a^2\sigma^2}\sqrt{2\pi}} \text{e}^{-\frac{{\mathopen{}\left(y - \mathopen{}\left(a\mu+b\right)\mathclose{}\right)\mathclose{}}^2}{2a^2\sigma^2}}
> && \text{(} \mathopen{}\left|a\right|\mathclose{}\sigma= \sqrt{a^2\sigma^2} \text{)}
> \end{aligned}
> \tag{6}$$
>
> The last line is the density of ${\operatorname{N}\mathopen{}\left(a\mu+ b, a^2\sigma^2\right)\mathclose{}}$ because $a^2\sigma^2> 0$.

> **NOTE:**
>
> **Example 9 (Standardizing a Gaussian random variable)**
>
> Let $X \sim {\operatorname{N}\mathopen{}\left(\mu, \sigma^2\right)\mathclose{}}$ with $\sigma> 0$, and let $Z = {\mathopen{}\left(X - \mu\right)\mathclose{}} / \sigma$. Then $Z = aX + b$ with $a = 1 / \sigma$ and $b = -\mu/ \sigma$, and $a \ne 0$. By [Theorem 8](#thm-normal-affine), $Z$ is [Gaussian](random-variables.llms.md#def-normal) with parameters:
>
> $$\begin{aligned}
> a\mu+ b
> &= \frac{\mu}{\sigma} - \frac{\mu}{\sigma}
> && \text{(substitute } a \text{ and } b \text{)} \\
> &= 0
> && \text{(} u - u = 0 \text{)}
> \\
> a^2\sigma^2
> &= \frac{\sigma^2}{\sigma^2}
> && \text{(} a^2 = 1/\sigma^2\text{)} \\
> &= 1
> && \text{(} u/u = 1 \text{)}
> \end{aligned}$$
>
> So $Z \sim {\operatorname{N}\mathopen{}\left(0, 1\right)\mathclose{}}$.

# Definitions on this page

- [Definition 1 (Cumulative distribution function (CDF))](#def-cdf)
- [Definition 2 (Quantile function (population inverse CDF))](#def-quantile-function)

# References

\[1\]

Wikipedia contributors, “Cumulative distribution function — Wikipedia, the free encyclopedia.” 2026. Available: <https://en.wikipedia.org/wiki/Cumulative_distribution_function>

\[2\]

P. Billingsley, *Probability and measure*, 3rd ed. in Wiley series in probability and mathematical statistics. New York: Wiley, 1995.

\[3\]

Wikipedia contributors, “Quantile function — Wikipedia, the free encyclopedia.” 2026. Available: <https://en.wikipedia.org/wiki/Quantile_function>

\[4\]

K. J. Rothman, T. L. Lash, T. J. VanderWeele, and S. Haneuse, *Modern epidemiology*, Fourth edition. Philadelphia: Wolters Kluwer, 2021.

Back to top
