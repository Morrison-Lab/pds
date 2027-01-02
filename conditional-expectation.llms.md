# Conditional expectation

Code

- [Show All Code](javascript:void(0))

- [Hide All Code](javascript:void(0))

- 

  ------------------------------------------------------------------------

- [View Source](javascript:void(0))

Published

Last modified: 2027-01-01 18:05:48 (PST)

# 1 Conditioning on a value

> **NOTE:**
>
> **Definition 1 (Conditional expectation)**
>
> Let $X$ and $Y$ be [jointly distributed random variables](joint-conditional.llms.md#def-jointly-distributed), and $x$ a value at which the [conditional distribution](joint-conditional.llms.md#def-cond-distribution) of $Y$ given $X = x$ is defined. The **conditional expectation** of $Y$ given $X = x$ is the mean of $Y$’s possible values, each weighted by its [probability](probability-basics.llms.md#def-probability) given $X = x$ [\[1\]](#ref-wikipedia_conditional_expectation). It is the [integral of](joint-conditional.llms.md#def-cond-distribution-integral) $y$ against the conditional distribution of $Y$ given $X = x$:
>
> $${{\mathbb{E}\mathopen{}\left[Y \mid X = x\right]\mathclose{}}} \stackrel{\text{def}}{=}\int_{\mathcal{R}(Y)} y \, {{\Pr\mathopen{}\left(Y \in dy \mid X = x\right)\mathclose{}}} \tag{1}$$
>
> The conditional expectation is defined only when this integral [converges absolutely](https://morrison-lab.github.io/mds/measures-integrals.html#def-absolutely-integrable).

> **NOTE:**
>
> **Example 1 (Conditional expectation from real trial and birthweight data)** **[Discrete](random-variables.llms.md#def-discrete-rv) case.** Continuing the [vaccine trial example](joint-conditional.llms.md#exm-cond-pmf), score the vaccine trial’s response levels $\text{small} = 1$, $\text{moderate} = 2$, $\text{large} = 3$. The [conditional PMF](joint-conditional.llms.md#def-cond-pmf) of $Y$ given $X = \text{placebo}$ is:
>
> $$\begin{aligned}
> {{\mathbb{P}\mathopen{}\left(Y = \text{small} \mid X = \text{placebo}\right)\mathclose{}}} &= \tfrac{25}{38}
> \\
> {{\mathbb{P}\mathopen{}\left(Y = \text{moderate} \mid X = \text{placebo}\right)\mathclose{}}} &= \tfrac{8}{38}
> \\
> {{\mathbb{P}\mathopen{}\left(Y = \text{large} \mid X = \text{placebo}\right)\mathclose{}}} &= \tfrac{5}{38}
> \end{aligned}
> \tag{2}$$
>
> The conditional PMF is a [conditional density](joint-conditional.llms.md#def-cond-density) with respect to [counting measure](https://morrison-lab.github.io/mds/measures-measure-spaces.html#def-counting-measure), and an [integral](https://morrison-lab.github.io/mds/measures-integrals.html#def-integral) against counting measure is a [sum](https://morrison-lab.github.io/mds/algebra-sums.html#def-summation), so [Definition 1](#def-cond-expectation) and [the integral against the conditional density](joint-conditional.llms.md#thm-cond-distribution-integral) give:
>
> $$\begin{aligned}
> &{{\mathbb{E}\mathopen{}\left[Y \mid X = \text{placebo}\right]\mathclose{}}}
> \\&= 1 \cdot\tfrac{25}{38}
> + 2 \cdot\tfrac{8}{38}
> + 3 \cdot\tfrac{5}{38}
> && \text{(sum against the conditional PMF)}
> \\&= \frac{56}{38}
> && \text{(common denominator)}
> \\&\approx 1.47
> && \text{(divide)}
> \end{aligned}
> \tag{3}$$
>
> [Figure 1](#fig-cond-expectation-vaccine) marks the [conditional expectation](#def-cond-expectation) on the conditional PMF.
>
> > **NOTE:**
> >
> > Show code
> >
> > ``` downlit
> > n_total <- sum(n_placebo)
> > score <- 1:3
> > placebo_pmf <- tibble::tibble(
> >   `response score y` = score,
> >   `Conditional probability, P(Y = y | placebo)` = n_placebo / n_total
> > )
> > score_total <- sum(score * n_placebo)
> > mean_score <- score_total / n_total
> >
> > placebo_pmf |>
> >   ggplot2::ggplot() +
> >   ggplot2::aes(
> >     x = `response score y`,
> >     y = `Conditional probability, P(Y = y | placebo)`
> >   ) +
> >   ggplot2::geom_col(width = 0.6) +
> >   ggplot2::geom_vline(xintercept = mean_score, linetype = "dashed")
> > ```
> >
> > [![Bar chart of the placebo group's conditional PMF over scores 1 to 3, with a dashed vertical line at the mean, between scores 1 and 2.](conditional-expectation_files/figure-html/cond-expectation-vaccine-plot-1.png)](conditional-expectation_files/figure-html/cond-expectation-vaccine-plot-1.png "Figure 1: Conditional mean response score in the placebo group (dashed line)")
> >
> > Figure 1: [Conditional mean](#def-cond-expectation) response score in the placebo group (dashed line)
>
> **[Continuous](random-variables.llms.md#def-continuous-rv) case.** Continuing the [birthweight example](joint-conditional.llms.md#exm-cond-pdf), $Y \mid X = 40 \sim {\operatorname{N}\mathopen{}\left(3136.15,\, 188.37^2\right)\mathclose{}}$. The mean of a [normal distribution](random-variables.llms.md#def-normal) is its location parameter (Casella and Berger [\[2\]](#ref-CaseBerg01)), so integrating $y$ against this conditional density, as [the integral against the conditional density](joint-conditional.llms.md#thm-cond-distribution-integral) allows with [Lebesgue measure](https://morrison-lab.github.io/mds/measures-measure-spaces.html#def-lebesgue-measure), gives:
>
> $$\begin{aligned}
> &{{\mathbb{E}\mathopen{}\left[Y \mid X = 40\right]\mathclose{}}}
> \\&= \int_{-\infty}^{\infty} y \cdot{{\mathbb{p}\mathopen{}\left(Y=y \mid X=40\right)\mathclose{}}}\,dy
> && \text{(integral against the conditional PDF)}
> \\&= 3136.15 \text{ g}
> && \text{(location parameter)}
> \end{aligned}
> \tag{4}$$
>
> matching the fitted regression line’s prediction at $x=40$ weeks exactly, because the [conditional mean](#def-cond-expectation) in this bivariate Gaussian model *is* the linear regression of $Y$ on $X$.
>
> [Figure 2](#fig-cond-expectation-birthweight) marks the [conditional expectation](#def-cond-expectation) on the conditional density.
>
> > **NOTE:**
> >
> > Show code
> >
> > ``` downlit
> > y_min <- cond_mean - 4 * cond_sd
> > y_max <- cond_mean + 4 * cond_sd
> > y_grid <- seq(y_min, y_max, length.out = 200)
> > density_at_y <- dnorm(y_grid, mean = cond_mean, sd = cond_sd)
> > cond_curve <- tibble::tibble(
> >   `birthweight y (g)` = y_grid,
> >   `Conditional density, p(Y = y | X = 40)` = density_at_y
> > )
> >
> > cond_curve |>
> >   ggplot2::ggplot() +
> >   ggplot2::aes(
> >     x = `birthweight y (g)`,
> >     y = `Conditional density, p(Y = y | X = 40)`
> >   ) +
> >   ggplot2::geom_line() +
> >   ggplot2::geom_vline(xintercept = cond_mean, linetype = "dashed")
> > ```
> >
> > [![Bell-shaped density of birthweight at 40 weeks, with a dashed vertical line through its peak, which is the mean.](conditional-expectation_files/figure-html/cond-expectation-birthweight-plot-1.png)](conditional-expectation_files/figure-html/cond-expectation-birthweight-plot-1.png "Figure 2: Conditional mean birthweight at 40 weeks (dashed line)")
> >
> > Figure 2: [Conditional mean](#def-cond-expectation) birthweight at 40 weeks (dashed line)

> **NOTE:**
>
> **Definition 2 (Conditional density of a continuous variable given a discrete one)**
>
> Let $X$ be a [discrete random variable](random-variables.llms.md#def-discrete-rv) and $Y$ a [continuous random variable](random-variables.llms.md#def-continuous-rv) with [joint density-mass function](joint-conditional.llms.md#def-joint-density-mass) $\mathbb{p}(X = x,\, Y = y)$. For each value $x$ with $\mathbb{P}(X = x) > 0$, the **[conditional density](joint-conditional.llms.md#def-cond-density)** of $Y$ given $X = x$ is:
>
> $$\mathbb{p}(Y = y \mid X = x) \stackrel{\text{def}}{=}\frac{\mathbb{p}(X = x,\, Y = y)}{\mathbb{P}(X = x)}.
> \tag{5}$$

> **NOTE:**
>
> **Example 2 (The density of a waiting time given a coin flip)** Take the coin flip $X$ and the waiting time $Y$ from [the joint density-mass example](joint-conditional.llms.md#exm-joint-density-mass), where $\mathbb{p}(X = 1,\, Y = y) = 1/4$ for $y \in \mathopen{}\left[0, 2\right]\mathclose{}$ and $\mathbb{P}(X = 1) = 1/2$. For $y \in \mathopen{}\left[0, 2\right]\mathclose{}$, the [conditional density](#def-cond-mixed) of $Y$ given $X = 1$ is:
>
> $$\begin{aligned}
> \mathbb{p}(Y = y \mid X = 1)
> &= \frac{\mathbb{p}(X = 1,\, Y = y)}{\mathbb{P}(X = 1)}
> && \text{(}\href{#eq-def-cond-mixed}{\text{Equation~5}}\text{)}
> \\&= \frac{1/4}{1/2}
> && \text{(substitute)}
> \\&= \frac{1}{2}
> && \text{(divide)}
> \end{aligned}
> \tag{6}$$
>
> So, given $X = 1$, the waiting time is [uniform](random-variables.llms.md#def-uniform) on $\mathopen{}\left[0, 2\right]\mathclose{}$. In the same way, given $X = 0$, the waiting time is uniform on $\mathopen{}\left[0, 1\right]\mathclose{}$. [Figure 3](#fig-cond-mixed-density) draws both [densities](random-variables.llms.md#def-pdf).
>
> > **NOTE:**
> >
> > Show code
> >
> > ``` downlit
> > flip_densities <- tibble::tribble(
> >   ~flip, ~`Waiting time (y)`, ~`Conditional density`, ~width,
> >   "X = 0", 0.5, 1, 1,
> >   "X = 1", 1, 1 / 2, 2
> > )
> > flip_colors <- c("#0072B2", "#D55E00")
> > flip_densities |>
> >   ggplot2::ggplot() +
> >   ggplot2::aes(
> >     x = `Waiting time (y)`,
> >     y = `Conditional density`,
> >     width = width,
> >     fill = flip
> >   ) +
> >   ggplot2::geom_col(show.legend = FALSE) +
> >   ggplot2::facet_wrap("flip") +
> >   ggplot2::scale_fill_manual(values = flip_colors)
> > ```
> >
> > [![Two flat densities over the waiting time. Given a flip of 0, the density is 1 from 0 to 1. Given a flip of 1, the density is one half from 0 to 2.](conditional-expectation_files/figure-html/cond-mixed-density-plot-1.png)](conditional-expectation_files/figure-html/cond-mixed-density-plot-1.png "Figure 3: The conditional density of the waiting time, given each value of the flip. Each shaded region has area 1.")
> >
> > Figure 3: The [conditional density](#def-cond-mixed) of the waiting time, given each value of the flip. Each shaded region has area $1$.

> **NOTE:**
>
> **Definition 3 (Conditional probability mass function of a discrete variable given a continuous one)**
>
> Let $X$ be a [continuous random variable](random-variables.llms.md#def-continuous-rv) and $Y$ a [discrete random variable](random-variables.llms.md#def-discrete-rv). Let $\mathbb{p}(X = x,\, Y = y)$ be their [joint density-mass function](joint-conditional.llms.md#def-joint-density-mass). For each fixed $y$, it is a [probability density](random-variables.llms.md#def-pdf) in $x$. For each value $x$ with $\mathbb{p}(X = x) > 0$, the **[conditional probability mass function](joint-conditional.llms.md#def-cond-density)** of $Y$ given $X = x$ is:
>
> $$\mathbb{P}(Y = y \mid X = x) \stackrel{\text{def}}{=}\frac{\mathbb{p}(X = x,\, Y = y)}{\mathbb{p}(X = x)}.
> \tag{7}$$
>
> Here $\mathbb{p}(X = x) = \sum_{y \in \mathcal{R}(Y)} \mathbb{p}(X = x,\, Y = y)$ is a [density](random-variables.llms.md#def-pdf) of $X$.

> **NOTE:**
>
> **Example 3 (The probability of a coin flip given a waiting time)** Take the coin flip $X$ and the waiting time $Y$ from [the joint density-mass example](joint-conditional.llms.md#exm-joint-density-mass), where $\mathbb{p}(X = 0,\, Y = y) = 1/2$ for $y \in \mathopen{}\left[0, 1\right]\mathclose{}$ and $\mathbb{p}(X = 1,\, Y = y) = 1/4$ for $y \in \mathopen{}\left[0, 2\right]\mathclose{}$. The given variable is the waiting time $Y$, so $X$ and $Y$ exchange the roles that they have in [Definition 3](#def-cond-mixed-pmf). The [density](random-variables.llms.md#def-pdf) of $Y$ at $1/2$ is:
>
> $$\begin{aligned}
> &{\mathbb{p}\mathopen{}\left(Y = \tfrac{1}{2}\right)\mathclose{}}
> \\&= {\mathbb{p}\mathopen{}\left(X = 0,\, Y = \tfrac{1}{2}\right)\mathclose{}} + {\mathbb{p}\mathopen{}\left(X = 1,\, Y = \tfrac{1}{2}\right)\mathclose{}}
> && \text{(sum over the values of } X \text{)}
> \\&= \tfrac{1}{2} + \tfrac{1}{4}
> && \text{(substitute)}
> \\&= \tfrac{3}{4}
> && \text{(add)}
> \end{aligned}
> \tag{8}$$
>
> The [conditional mass function](#def-cond-mixed-pmf) then gives the [probability](probability-basics.llms.md#def-probability) that the flip is $1$:
>
> $$\begin{aligned}
> {\mathbb{P}\mathopen{}\left(X = 1 \mid Y = \tfrac{1}{2}\right)\mathclose{}}
> &= \frac{{\mathbb{p}\mathopen{}\left(X = 1,\, Y = \tfrac{1}{2}\right)\mathclose{}}}{{\mathbb{p}\mathopen{}\left(Y = \tfrac{1}{2}\right)\mathclose{}}}
> && \text{(}\href{#eq-def-cond-mixed-pmf}{\text{Equation~7}}\text{)}
> \\&= \frac{1/4}{3/4}
> && \text{(substitute, with }\href{#eq-exm-cond-mixed-pmf-density}{\text{Equation~8}}\text{)}
> \\&= \frac{1}{3}
> && \text{(divide)}
> \end{aligned}
> \tag{9}$$
>
> [Figure 4](#fig-cond-mixed-pmf) shows this probability for every waiting time. Only the flip $X = 1$ allows a waiting time above $1$, so the probability is $1$ there.
>
> > **NOTE:**
> >
> > Show code
> >
> > ``` downlit
> > curve <- tibble::tribble(
> >   ~piece, ~`Waiting time (y)`, ~`Probability that X = 1`,
> >   "up to 1", 0, 1 / 3,
> >   "up to 1", 1, 1 / 3,
> >   "above 1", 1, 1,
> >   "above 1", 2, 1
> > )
> > at_one <- dplyr::filter(curve, `Waiting time (y)` == 1)
> > dot_fills <- c("white", "black")
> > curve |>
> >   ggplot2::ggplot() +
> >   ggplot2::aes(
> >     x = `Waiting time (y)`,
> >     y = `Probability that X = 1`,
> >     group = piece
> >   ) +
> >   ggplot2::geom_line(linewidth = 1) +
> >   ggplot2::geom_point(
> >     ggplot2::aes(fill = piece),
> >     data = at_one,
> >     shape = 21,
> >     size = 3,
> >     show.legend = FALSE
> >   ) +
> >   ggplot2::scale_fill_manual(values = dot_fills) +
> >   ggplot2::expand_limits(y = 0)
> > ```
> >
> > [![Two flat pieces over waiting times from 0 to 2. The first has height one third up to and including 1. The second has height 1 above 1.](conditional-expectation_files/figure-html/cond-mixed-pmf-plot-1.png)](conditional-expectation_files/figure-html/cond-mixed-pmf-plot-1.png "Figure 4: The probability that the flip is 1, given each waiting time. The filled dot marks the value at y = 1.")
> >
> > Figure 4: The [probability](probability-basics.llms.md#def-probability) that the flip is $1$, given each waiting time. The filled dot marks the value at $y = 1$.

> **NOTE:**
>
> **Corollary 1 (The conditional expectation of a discrete or continuous** $Y$ is a sum or an integral) Let $X$ and $Y$ be [jointly distributed random variables](joint-conditional.llms.md#def-jointly-distributed), each [discrete](random-variables.llms.md#def-discrete-rv) or [continuous](random-variables.llms.md#def-continuous-rv), and $x$ a value at which the [conditional PMF](joint-conditional.llms.md#def-cond-pmf) or [PDF](joint-conditional.llms.md#def-cond-pdf) of $Y$ given $X = x$ is defined. When exactly one of $X$ and $Y$ is discrete, [Definition 2](#def-cond-mixed) and [Definition 3](#def-cond-mixed-pmf) define them.
>
> **Discrete** $Y$. The [conditional expectation](#def-cond-expectation) of $Y$ given $X = x$ is the [sum](https://morrison-lab.github.io/mds/algebra-sums.html#def-summation) of the values of $Y$, each weighted by its conditional PMF:
>
> $${{\mathbb{E}\mathopen{}\left[Y \mid X = x\right]\mathclose{}}} = \sum_{y \in \mathcal{R}(Y)} y \cdot{{\mathbb{P}\mathopen{}\left(Y = y \mid X = x\right)\mathclose{}}} \tag{10}$$
>
> **Continuous** $Y$. The conditional expectation of $Y$ given $X = x$ is the [integral](https://morrison-lab.github.io/mds/measures-integrals.html#def-integral) of the values of $Y$, each weighted by its [conditional PDF](joint-conditional.llms.md#def-cond-pdf):
>
> $${{\mathbb{E}\mathopen{}\left[Y \mid X = x\right]\mathclose{}}} = \int_{\mathcal{R}(Y)} y \cdot{{\mathbb{p}\mathopen{}\left(Y = y \mid X = x\right)\mathclose{}}}\,dy \tag{11}$$
>
> In each case, the [conditional expectation](#def-cond-expectation) is defined [exactly when](https://morrison-lab.github.io/mcs/chapters/propositional-logic.html#def-iff) the sum or integral [converges absolutely](https://morrison-lab.github.io/mds/measures-integrals.html#def-absolutely-integrable).

> **NOTE:**
>
> *Proof*. Take [counting measure](https://morrison-lab.github.io/mds/measures-measure-spaces.html#def-counting-measure) as the reference [measure](https://morrison-lab.github.io/mds/measures-measure-spaces.html#def-measure) for $X$ or $Y$ when it is [discrete](random-variables.llms.md#def-discrete-rv), and [Lebesgue measure](https://morrison-lab.github.io/mds/measures-measure-spaces.html#def-lebesgue-measure) when it is [continuous](random-variables.llms.md#def-continuous-rv). The [joint PMF](joint-conditional.llms.md#def-joint-pmf), [joint PDF](joint-conditional.llms.md#def-joint-pdf) or [joint density-mass function](joint-conditional.llms.md#def-joint-density-mass) of $X$ and $Y$ is then a [density](random-variables.llms.md#def-density-measure) of their [joint distribution](joint-conditional.llms.md#def-joint-distribution) with respect to the [product measure](https://morrison-lab.github.io/mds/measures-product.html#def-product-measure), and its [integral](https://morrison-lab.github.io/mds/measures-integrals.html#def-integral) over $y$ is ${\mathbb{P}\mathopen{}\left(X = x\right)\mathclose{}}$ or ${\mathbb{p}\mathopen{}\left(X = x\right)\mathclose{}}$. So the [conditional PMF](joint-conditional.llms.md#def-cond-pmf) or [PDF](joint-conditional.llms.md#def-cond-pdf) of $Y$ given $X = x$ is its [conditional density](joint-conditional.llms.md#def-cond-density). With $g(y) = y$, [the integral against the conditional density](joint-conditional.llms.md#thm-cond-distribution-integral) turns [Equation 1](#eq-cond-expectation) into an integral of $y$ times that conditional density, and one integral [converges absolutely](https://morrison-lab.github.io/mds/measures-integrals.html#def-absolutely-integrable) [exactly when](https://morrison-lab.github.io/mcs/chapters/propositional-logic.html#def-iff) the other does. That integral is a [sum](https://morrison-lab.github.io/mds/algebra-sums.html#def-summation) against counting measure, which gives [Equation 10](#eq-cond-expectation-discrete), and an ordinary integral against Lebesgue measure, which gives [Equation 11](#eq-cond-expectation-continuous).

> **NOTE:**
>
> **Example 4 (Conditional expectation of a continuous variable given a discrete one)** The `plasma` dataset in the `dobson` package (Dobson and Barnett [\[3\]](#ref-dobson4e), Table 6.25) records plasma inorganic phosphate levels (mg/dL) one hour after a glucose tolerance test, for hyperinsulinemic obese (`H-O`) and control (`C`) participants. Let $X$ be group and $Y$ be phosphate level.
>
> Show code
>
> ``` downlit
> plasma_summary <-
>   dobson::plasma |>
>   dplyr::filter(Group %in% c("H-O", "C")) |>
>   dplyr::summarise(
>     .by = Group,
>     n = dplyr::n(),
>     mean = mean(phosphate),
>     sd = sd(phosphate)
>   )
> group_stat <- function(group, stat) {
>   plasma_summary[[stat]][plasma_summary[["Group"]] == group]
> }
> n_ho <- group_stat("H-O", "n")
> n_c <- group_stat("C", "n")
> mean_ho <- group_stat("H-O", "mean")
> sd_ho <- group_stat("H-O", "sd")
> mean_c <- group_stat("C", "mean")
> sd_c <- group_stat("C", "sd")
> pander::pander(plasma_summary)
> ```
>
> | Group |  n  | mean  |   sd   |
> |:-----:|:---:|:-----:|:------:|
> |  H-O  | 11  | 3.945 | 0.7776 |
> |   C   | 12  | 2.783 | 0.4086 |
>
> Modeling phosphate as approximately [normal](random-variables.llms.md#def-normal) within each group, with parameters set equal to each group’s [sample mean](https://morrison-lab.github.io/lads/linear-algebra-vectors.html#def-mean) and SD, and ${\mathbb{P}\mathopen{}\left(X = \text{H-O}\right)\mathclose{}} = 11/23$:
>
> $$\begin{aligned}
> Y \mid X = \text{H-O} &\sim {\operatorname{N}\mathopen{}\left(3.95,\, 0.78^2\right)\mathclose{}}
> \\
> Y \mid X = \text{C} &\sim {\operatorname{N}\mathopen{}\left(2.78,\, 0.41^2\right)\mathclose{}}
> \end{aligned}
> \tag{12}$$
>
> The mean of a [Gaussian distribution](random-variables.llms.md#def-normal) is its location parameter, so [Equation 11](#eq-cond-expectation-continuous) gives:
>
> $$\begin{aligned}
> {{\mathbb{E}\mathopen{}\left[Y \mid X = \text{H-O}\right]\mathclose{}}} &= 3.95 \text{ mg/dL}
> \\
> {{\mathbb{E}\mathopen{}\left[Y \mid X = \text{C}\right]\mathclose{}}} &= 2.78 \text{ mg/dL}
> \end{aligned}
> \tag{13}$$
>
> [Figure 5](#fig-cond-mixed-phosphate) marks each mean on its [conditional density](joint-conditional.llms.md#def-cond-density).
>
> > **NOTE:**
> >
> > Show code
> >
> > ``` downlit
> > grid_min <- min(mean_ho - 4 * sd_ho, mean_c - 4 * sd_c)
> > grid_max <- max(mean_ho + 4 * sd_ho, mean_c + 4 * sd_c)
> > y_grid <- seq(grid_min, grid_max, length.out = 200)
> > density_ho <- dnorm(y_grid, mean = mean_ho, sd = sd_ho)
> > density_c <- dnorm(y_grid, mean = mean_c, sd = sd_c)
> > curve_ho <- tibble::tibble(
> >   group = "H-O",
> >   `phosphate level y (mg/dL)` = y_grid,
> >   `Conditional density, p(Y = y | X = group)` = density_ho
> > )
> > curve_c <- tibble::tibble(
> >   group = "C",
> >   `phosphate level y (mg/dL)` = y_grid,
> >   `Conditional density, p(Y = y | X = group)` = density_c
> > )
> > group_curves <- dplyr::bind_rows(curve_ho, curve_c)
> > group_means <- dplyr::tribble(
> >   ~group, ~mean,
> >   "H-O", mean_ho,
> >   "C", mean_c
> > )
> > mean_mapping <- ggplot2::aes(xintercept = mean, color = group)
> >
> > group_curves |>
> >   ggplot2::ggplot() +
> >   ggplot2::aes(
> >     x = `phosphate level y (mg/dL)`,
> >     y = `Conditional density, p(Y = y | X = group)`,
> >     color = group
> >   ) +
> >   ggplot2::geom_line() +
> >   ggplot2::geom_vline(
> >     mapping = mean_mapping, data = group_means, linetype = "dashed"
> >   )
> > ```
> >
> > [![Two overlapping bell curves, one per group, each with a dashed vertical line at its mean. The hyperinsulinemic obese curve sits farther right.](conditional-expectation_files/figure-html/cond-mixed-phosphate-plot-1.png)](conditional-expectation_files/figure-html/cond-mixed-phosphate-plot-1.png "Figure 5: Conditional densities of phosphate level, with means (dashed)")
> >
> > Figure 5: [Conditional densities](joint-conditional.llms.md#def-cond-density) of phosphate level, with [means](expectation.llms.md#def-expectation) (dashed)

> **NOTE:**
>
> **Example 5 (Conditional expectation of a discrete variable given a continuous one)** The `senility` dataset in the `dobson` package (Dobson and Barnett [\[3\]](#ref-dobson4e), Table 7.8) records, for 54 elderly people, a WAIS (Wechsler Adult Intelligence Scale) score and whether symptoms of senility were present. Let $X$ be WAIS score and $Y$ indicate senility symptoms.
>
> Show code
>
> ``` downlit
> senility_fit <- glm(s ~ x, data = dobson::senility, family = binomial)
> senility_coefs <- coef(senility_fit)
> b0 <- senility_coefs[["(Intercept)"]]
> b1 <- senility_coefs[["x"]]
> pander::pander(senility_coefs)
> ```
>
> > **NOTE:**
> >
> > | (Intercept) |    x    |
> > |:-----------:|:-------:|
> > |    2.404    | -0.3235 |
> >
> > Table 1: Fitted coefficients for senility symptoms by WAIS score
>
> Modeling ${{\Pr\mathopen{}\left(Y= 1 \mid X= x\right)\mathclose{}}}$ with the [fitted](https://morrison-lab.github.io/sds/model-validation.html#def-fitted-model) [logistic regression](https://morrison-lab.github.io/rme/chapters/logistic-regression.html#def-logistic-regression):
>
> $$\operatorname{logit}{{\Pr\mathopen{}\left(Y= 1 \mid X= x\right)\mathclose{}}} = 2.4040 - 0.3235\, x \tag{14}$$
>
> By the [discrete](random-variables.llms.md#def-discrete-rv) case of [Corollary 1](#cor-cond-expectation-pmf-pdf), since $Y$ given $X= x$ is [Bernoulli](random-variables.llms.md#def-bernoulli):
>
> $$\begin{aligned}
> &{{\mathbb{E}\mathopen{}\left[Y \mid X= x\right]\mathclose{}}}
> \\&= 0 \cdot{{\Pr\mathopen{}\left(Y= 0 \mid X= x\right)\mathclose{}}} + 1 \cdot{{\Pr\mathopen{}\left(Y= 1 \mid X= x\right)\mathclose{}}}
> && \text{(definition)}
> \\&= {{\Pr\mathopen{}\left(Y= 1 \mid X= x\right)\mathclose{}}}
> && \text{(simplify)}
> \\&= \frac{1}{1 + \text{e}^{-(2.4040 - 0.3235\, x)}}
> && \text{(invert the logit)}
> \end{aligned}
> \tag{15}$$
>
> Show code
>
> ``` downlit
> marked_scores <- tibble::tribble(~x, 10, 15)
> marked_probs <- predict(
>   senility_fit,
>   newdata = marked_scores,
>   type = "response"
> )
> senility_p10 <- marked_probs[[1]]
> senility_p15 <- marked_probs[[2]]
> ```
>
> At $x= 10$: ${{\mathbb{E}\mathopen{}\left[Y \mid X= 10\right]\mathclose{}}} = 0.3$. At $x= 15$: ${{\mathbb{E}\mathopen{}\left[Y \mid X= 15\right]\mathclose{}}} = 0.08$ — a smaller WAIS score is associated with higher predicted [probability](probability-basics.llms.md#def-probability) of senility symptoms.
>
> [Figure 6](#fig-cond-mixed-senility) plots this [conditional expectation](#def-cond-expectation) as a [function](https://morrison-lab.github.io/mcs/chapters/functions.html#def-function) of the WAIS score.
>
> > **NOTE:**
> >
> > Show code
> >
> > ``` downlit
> > score_min <- min(dobson::senility[["x"]])
> > score_max <- max(dobson::senility[["x"]])
> > score_grid <- seq(score_min, score_max, length.out = 100)
> > wais <- tibble::tibble(x = score_grid)
> > fitted_prob <- predict(senility_fit, newdata = wais, type = "response")
> > fitted_curve <- tibble::tibble(
> >   `WAIS score x` = wais[["x"]],
> >   `Probability of symptoms, P(Y = 1 | X = x)` = fitted_prob
> > )
> > observed <- dplyr::rename(
> >   dobson::senility,
> >   `WAIS score x` = x,
> >   `Probability of symptoms, P(Y = 1 | X = x)` = s
> > )
> > marked <- dplyr::tribble(
> >   ~`WAIS score x`, ~`Probability of symptoms, P(Y = 1 | X = x)`,
> >   10, senility_p10,
> >   15, senility_p15
> > )
> >
> > fitted_curve |>
> >   ggplot2::ggplot() +
> >   ggplot2::aes(
> >     x = `WAIS score x`,
> >     y = `Probability of symptoms, P(Y = 1 | X = x)`
> >   ) +
> >   ggplot2::geom_line() +
> >   ggplot2::geom_point(data = observed, alpha = 0.3) +
> >   ggplot2::geom_point(data = marked, shape = 18, size = 5, color = "#D55E00")
> > ```
> >
> > [![A falling S-shaped curve over the observed responses, which sit at 0 or 1, with the points at WAIS scores 10 and 15 marked on the curve.](conditional-expectation_files/figure-html/cond-mixed-senility-plot-1.png)](conditional-expectation_files/figure-html/cond-mixed-senility-plot-1.png "Figure 6: Fitted probability of senility symptoms by WAIS score")
> >
> > Figure 6: Fitted [probability](probability-basics.llms.md#def-probability) of senility symptoms by WAIS score

# 2 The conditional expectation function

> **NOTE:**
>
> **Definition 4 (Conditional expectation function)**
>
> The **conditional expectation function** of $Y$ given $X$ is the [function](https://morrison-lab.github.io/mcs/chapters/functions.html#def-function) $\mu_{Y \mid X}$ whose value at each $x$ is the [conditional expectation of](#def-cond-expectation) $Y$ given $X = x$ [\[1\]](#ref-wikipedia_conditional_expectation):
>
> $${\mu_{Y \mid X}\mathopen{}\left(x\right)\mathclose{}} \stackrel{\text{def}}{=}{{\mathbb{E}\mathopen{}\left[Y \mid X = x\right]\mathclose{}}}.
> \tag{16}$$

> **NOTE:**
>
> **Example 6 (The conditional expectation function of the birthweight model)** Continuing the [birthweight example](joint-conditional.llms.md#exm-cond-pdf) and [Example 1](#exm-cond-expectation), $(X, Y)$ (gestational age, birthweight) is modeled as bivariate normal. The general form of the [conditional mean](#def-cond-expectation-function) derived in the [birthweight example](joint-conditional.llms.md#exm-cond-pdf), evaluated at an arbitrary $x$ instead of just $x=40$, gives the [conditional expectation function](#def-cond-expectation-function) directly:
>
> $$\begin{aligned}
> {\mu_{Y \mid X}\mathopen{}\left(x\right)\mathclose{}} &= \mu_Y + \rho\frac{\sigma_Y}{\sigma_X}(x-\mu_X)
> \\&= -1484.9846 + 115.5283\, x
> \end{aligned}
> \tag{17}$$
>
> which is exactly the fitted regression line (the general algebraic [identity](https://morrison-lab.github.io/mds/algebra-basics.html#def-identity) $\mu_Y + \rho\frac{\sigma_Y}{\sigma_X}(x-\mu_X) = \mathopen{}\left(\mu_Y - \rho\frac{\sigma_Y}{\sigma_X}\mu_X\right)\mathclose{} + \rho\frac{\sigma_Y}{\sigma_X}x$ is what makes the bivariate-normal conditional mean linear in $x$). As a check, evaluating at $x = 40$ recovers the value in [Example 1](#exm-cond-expectation):
>
> $${\mu_{Y \mid X}\mathopen{}\left(40\right)\mathclose{}} = -1484.9846 + 115.5283 \times 40 = 3136.15 \text{ g}
> \tag{18}$$
>
> [Figure 7](#fig-cond-expectation-function) plots this [conditional expectation function](#def-cond-expectation-function) over the data.
>
> > **NOTE:**
> >
> > Show code
> >
> > ``` downlit
> > observed <- tibble::tibble(
> >   `gestational age x (weeks)` = ga,
> >   `birthweight y (g)` = wt
> > )
> >
> > observed |>
> >   ggplot2::ggplot() +
> >   ggplot2::aes(x = `gestational age x (weeks)`, y = `birthweight y (g)`) +
> >   ggplot2::geom_point() +
> >   ggplot2::geom_abline(intercept = intercept, slope = beta, color = "#0072B2") +
> >   ggplot2::annotate(
> >     "point",
> >     x = x0, y = cond_mean,
> >     shape = 18, size = 5, color = "#D55E00"
> >   )
> > ```
> >
> > [![Scatter plot of birthweight against gestational age with a rising straight line through the points and one marked point on the line at 40 weeks.](conditional-expectation_files/figure-html/cond-expectation-function-plot-1.png)](conditional-expectation_files/figure-html/cond-expectation-function-plot-1.png "Figure 7: Conditional expectation function of birthweight, over the data")
> >
> > Figure 7: [Conditional expectation function](#def-cond-expectation-function) of birthweight, over the data

> **NOTE:**
>
> **Example 7 (The mean fuel economy of each model year)** Pick one of the models of the Auto data from the [car model](probability-basics.llms.md#exm-random-experiment) example [at random](probability-basics.llms.md#def-random-choice). Let $X$ be its model year, and let $Y$ be its fuel economy in miles per gallon. Let $x_i$ and $y_i$ be the model year and the fuel economy of model $i$, and let $n_x$ be the number of models of year $x$. Given $X = x$, each of those models has [conditional probability](probability-basics.llms.md#def-conditional-prob) $1/n_x$. So the [integral against the conditional distribution](joint-conditional.llms.md#def-cond-distribution-integral) in [Equation 1](#eq-cond-expectation) is the [average](https://morrison-lab.github.io/lads/linear-algebra-vectors.html#def-mean) of their fuel economies:
>
> $${\mu_{Y \mid X}\mathopen{}\left(x\right)\mathclose{}} = \frac{1}{n_x} \sum_{i : x_i = x} y_i
> \tag{19}$$
>
> The code computes this average for each year:
>
> ## Python
>
> Show code
>
> ``` python
> import pandas as pd
>
> auto = pd.read_csv("data/auto.csv")
> auto["model_year"] = 1900 + auto["year"]
> by_year = auto.groupby("model_year")["mpg"].agg(["size", "mean"])
> print(by_year.round(1).to_string())
> #>             size  mean
> #> model_year            
> #> 1970          29  17.7
> #> 1971          27  21.1
> #> 1972          28  18.7
> #> 1973          40  17.1
> #> 1974          26  22.8
> #> 1975          30  20.3
> #> 1976          34  21.6
> #> 1977          28  23.4
> #> 1978          36  24.1
> #> 1979          29  25.1
> #> 1980          27  33.8
> #> 1981          28  30.2
> #> 1982          30  32.0
> ```
>
> ## R
>
> Show code
>
> ``` downlit
> auto <- readr::read_csv("data/auto.csv", show_col_types = FALSE) |>
>   dplyr::mutate(model_year = 1900 + year)
> by_year <- auto |>
>   dplyr::summarize(
>     size = dplyr::n(),
>     mean = mean(mpg),
>     .by = model_year
>   ) |>
>   dplyr::arrange(model_year)
> by_year
> ```
>
> The [conditional expectation function](#def-cond-expectation-function) is lowest in 1973, with 17.1 miles per gallon, and highest in 1980, with 33.8. The straight line of [Example 6](#exm-cond-expectation-function) came from a model of the birthweights. Here the data alone give the values, and the [function](https://morrison-lab.github.io/mcs/chapters/functions.html#def-function) in [Figure 8](#fig-cond-expectation-function-auto) is not a line: it falls from one year to the next 4 times. It has a value only at the 13 years in the data.
>
> > **NOTE:**
> >
> > Show code
> >
> > ``` python
> > import matplotlib.pyplot as plt
> >
> > fig, ax = plt.subplots(figsize=(6, 3.8), layout="constrained")
> > dots = ax.scatter(
> >     auto["model_year"], auto["mpg"],
> >     s=10, color="#56B4E9", alpha=0.6, label="car model",
> > )
> > diamonds = ax.scatter(
> >     by_year.index, by_year["mean"],
> >     s=60, marker="D", color="#D55E00", label="mean of its year",
> > )
> > ax.set_xlabel("model year")
> > ax.set_ylabel("miles per gallon")
> > legend = fig.legend(loc="outside lower center", ncols=2)
> > plt.show()
> > ```
> >
> > Show code
> >
> > ``` downlit
> > dots <- auto |>
> >   dplyr::select(model_year, mpg) |>
> >   dplyr::mutate(kind = "car model")
> > diamonds <- by_year |>
> >   dplyr::select(model_year, mpg = mean) |>
> >   dplyr::mutate(kind = "mean of its year")
> > kinds <- c("car model", "mean of its year")
> > colors <- c("#56B4E9", "#D55E00") |>
> >   purrr::set_names(kinds)
> > year_label <- "model year"
> > labelled_years <- seq(1970, 1982, by = 2)
> > economy_label <- "miles per gallon"
> >
> > dots |>
> >   ggplot2::ggplot() +
> >   ggplot2::aes(
> >     x = model_year,
> >     y = mpg,
> >     color = kind
> >   ) +
> >   ggplot2::geom_point(
> >     size = 1,
> >     alpha = 0.6
> >   ) +
> >   ggplot2::geom_point(
> >     data = diamonds,
> >     shape = 18,
> >     size = 4
> >   ) +
> >   ggplot2::scale_color_manual(
> >     name = NULL,
> >     values = colors
> >   ) +
> >   # whole years only: the default labels include 1972.5
> >   ggplot2::scale_x_continuous(breaks = labelled_years) +
> >   ggplot2::xlab(year_label) +
> >   ggplot2::ylab(economy_label) +
> >   ggplot2::theme_minimal() +
> >   ggplot2::theme(legend.position = "bottom")
> > ```
> >
> > ## Python
> >
> > [![Fuel economy against model year, 1970 to 1982, one dot per car model. A diamond marks the mean of each year. The diamonds go up and down between 17 and 23 until 1976, rise to about 25 in 1979, jump to about 34 in 1980, and stay above 30 in 1981 and 1982. The dots of each year spread over at least 16 miles per gallon.](conditional-expectation_files/figure-html/cond-expectation-function-auto-py-1.png)](conditional-expectation_files/figure-html/cond-expectation-function-auto-py-1.png "Figure 8: The fuel economy of the car models of the Auto data, by model year. The diamonds are the values of the conditional expectation function.")
> >
> > ## R
> >
> > [![Fuel economy against model year, 1970 to 1982, one dot per car model. A diamond marks the mean of each year. The diamonds go up and down between 17 and 23 until 1976, rise to about 25 in 1979, jump to about 34 in 1980, and stay above 30 in 1981 and 1982. The dots of each year spread over at least 16 miles per gallon.](conditional-expectation_files/figure-html/cond-expectation-function-auto-r-3.png)](conditional-expectation_files/figure-html/cond-expectation-function-auto-r-3.png "Figure 8: The fuel economy of the car models of the Auto data, by model year. The diamonds are the values of the conditional expectation function.")
> >
> > Figure 8: The fuel economy of the car models of the Auto data, by model year. The diamonds are the values of the [conditional expectation function](#def-cond-expectation-function).

> **NOTE:**
>
> **Definition 5 (Conditional expectation of** $Y$ given $X$) The **conditional expectation of** $Y$ given $X$ is the [random variable](random-variables.llms.md#def-random-variable) obtained by evaluating the [conditional expectation function](#def-cond-expectation-function) $\mu_{Y \mid X}$ at $X$ [\[1\]](#ref-wikipedia_conditional_expectation). ${{\mathbb{E}\mathopen{}\left[Y \mid X\right]\mathclose{}}}$ [denotes](https://morrison-lab.github.io/mcs/chapters/expressions-algorithms.html#def-denotes) this random variable:
>
> $${{\mathbb{E}\mathopen{}\left[Y \mid X\right]\mathclose{}}} \stackrel{\text{def}}{=}{\mu_{Y \mid X}\mathopen{}\left(X\right)\mathclose{}}.
> \tag{20}$$

> **NOTE:**
>
> **Example 8 (The conditional expectation of birthweight given gestational age)** Evaluating the [conditional expectation function](#def-cond-expectation-function) of [Example 6](#exm-cond-expectation-function) at the gestational age $X$ gives the [conditional expectation of birthweight given gestational age](#def-cond-expectation-rv):
>
> $${{\mathbb{E}\mathopen{}\left[Y \mid X\right]\mathclose{}}} = -1484.9846 + 115.5283\, X,
> \tag{21}$$
>
> a [random variable](random-variables.llms.md#def-random-variable) whose value depends on which baby’s gestational age we observe. At the 24 observed gestational ages, its [realizations](random-variables.llms.md#def-realization) run from 2559 g to 3367 g, while the observed birthweights run from 2412 g to 3473 g. [Figure 9](#fig-cond-expectation-rv) plots both.
>
> > **NOTE:**
> >
> > Show code
> >
> > ``` downlit
> > baby <- seq_along(ga)
> > cond_means <- tibble::tibble(
> >   baby = baby,
> >   `gestational age (weeks)` = ga,
> >   `birthweight (g)` = cond_mean_obs,
> >   quantity = "E[Y | X]"
> > )
> > birthweights <- tibble::tibble(
> >   baby = baby,
> >   `gestational age (weeks)` = ga,
> >   `birthweight (g)` = wt,
> >   quantity = "Y"
> > )
> > values <- dplyr::bind_rows(cond_means, birthweights)
> > quantity_colors <- c(`E[Y | X]` = "#0072B2", Y = "#D55E00")
> >
> > values |>
> >   ggplot2::ggplot() +
> >   ggplot2::aes(
> >     x = `gestational age (weeks)`,
> >     y = `birthweight (g)`,
> >     color = quantity,
> >     group = baby
> >   ) +
> >   ggplot2::geom_line(color = "gray70") +
> >   ggplot2::geom_point() +
> >   ggplot2::scale_color_manual(values = quantity_colors) +
> >   ggplot2::theme(legend.position = "bottom")
> > ```
> >
> > [![Scatter plot of birthweight in grams against gestational age in weeks. Each baby has two points at its gestational age: its observed birthweight, and the conditional mean birthweight, which lies on a rising straight line. A gray vertical segment joins each pair.](conditional-expectation_files/figure-html/cond-expectation-rv-plot-1.png)](conditional-expectation_files/figure-html/cond-expectation-rv-plot-1.png "Figure 9: Realizations of the conditional expectation of birthweight given gestational age, and the observed birthweights, against gestational age. A gray segment joins each baby’s birthweight to the realization at its gestational age.")
> >
> > Figure 9: [Realizations](random-variables.llms.md#def-realization) of the [conditional expectation of birthweight given gestational age](#def-cond-expectation-rv), and the observed birthweights, against gestational age. A gray segment joins each baby’s birthweight to the realization at its gestational age.

# 3 Conditional expectation of a function of both variables

> **NOTE:**
>
> **Definition 6 (Conditional expectation of a function of** $X$ and $Y$)
>
> Let $X$ and $Y$ be [jointly distributed random variables](joint-conditional.llms.md#def-jointly-distributed), $h$ a [function](https://morrison-lab.github.io/mcs/chapters/functions.html#def-function) of two [arguments](https://morrison-lab.github.io/mcs/chapters/functions.html#def-argument), and $x$ a value at which the [conditional distribution](joint-conditional.llms.md#def-cond-distribution) of $Y$ given $X = x$ is defined. The **conditional expectation** of $h(X, Y)$ given $X = x$ is the [integral of](joint-conditional.llms.md#def-cond-distribution-integral) $h(x, y)$ against the conditional distribution of $Y$ given $X = x$:
>
> $${{\mathbb{E}\mathopen{}\left[h(X, Y) \mid X = x\right]\mathclose{}}} \stackrel{\text{def}}{=}\int_{\mathcal{R}(Y)} h(x, y) \, {{\Pr\mathopen{}\left(Y \in dy \mid X = x\right)\mathclose{}}} \tag{22}$$
>
> when this integral [converges absolutely](https://morrison-lab.github.io/mds/measures-integrals.html#def-absolutely-integrable). Evaluating this function of $x$ at $X$ gives the [random variable](random-variables.llms.md#def-random-variable) ${{\mathbb{E}\mathopen{}\left[h(X, Y) \mid X\right]\mathclose{}}}$.

> **NOTE:**
>
> **Example 9 (The second flip, given the first)**
>
> In the [joint PMF of two coin flips](joint-conditional.llms.md#exm-joint-pmf), let $X$ be the first flip and $Y$ the total number of heads. Given $X = 1$, $Y$ is $1$ or $2$ with [conditional probability](probability-basics.llms.md#def-conditional-prob) $1/2$ each, and $Y - X$ is the second flip. With $h(x, y) = (y - x)^2$, [Definition 6](#def-cond-expectation-general) and [the integral against the conditional density](joint-conditional.llms.md#thm-cond-distribution-integral), with [counting measure](https://morrison-lab.github.io/mds/measures-measure-spaces.html#def-counting-measure), under which an integral is a [sum](https://morrison-lab.github.io/mds/algebra-sums.html#def-summation), give:
>
> $$\begin{aligned}
> &{{\mathbb{E}\mathopen{}\left[(Y - X)^2 \mid X = 1\right]\mathclose{}}}
> \\&= (1 - 1)^2 \cdot\tfrac{1}{2} + (2 - 1)^2 \cdot\tfrac{1}{2}
> && \text{(sum over the values of } Y \text{)} \\
> &= 0 + \tfrac{1}{2}
> && \text{(evaluate each term)} \\
> &= \tfrac{1}{2}
> && \text{(add)}
> \end{aligned}
> \tag{23}$$

> **NOTE:**
>
> **Corollary 2 (The conditional expectation of** $h(X, Y)$ is ${{\mathbb{E}\mathopen{}\left[Y \mid X = x\right]\mathclose{}}}$ when $h(x, y) = y$)
>
> Let $X$ and $Y$ be [jointly distributed random variables](joint-conditional.llms.md#def-jointly-distributed), and let $h(x, y) = y$. Then the [conditional expectation of the function](#def-cond-expectation-general) $h(X, Y)$ given $X = x$ is the [conditional expectation of](#def-cond-expectation) $Y$ given $X = x$:
>
> $${{\mathbb{E}\mathopen{}\left[h(X, Y) \mid X = x\right]\mathclose{}}} = {{\mathbb{E}\mathopen{}\left[Y \mid X = x\right]\mathclose{}}}
> \tag{24}$$

> **NOTE:**
>
> *Proof*. $$\begin{aligned}
> &{{\mathbb{E}\mathopen{}\left[h(X, Y) \mid X = x\right]\mathclose{}}}
> \\&= \int_{\mathcal{R}(Y)} h(x, y) \, {{\Pr\mathopen{}\left(Y \in dy \mid X = x\right)\mathclose{}}}
> && \text{(}\href{#def-cond-expectation-general}{\text{Definition~6}}\text{)} \\
> &= \int_{\mathcal{R}(Y)} y \, {{\Pr\mathopen{}\left(Y \in dy \mid X = x\right)\mathclose{}}}
> && \text{(} h(x, y) = y \text{)} \\
> &= {{\mathbb{E}\mathopen{}\left[Y \mid X = x\right]\mathclose{}}}
> && \text{(conditional expectation)}
> \end{aligned}
> \tag{25}$$

# 4 Properties of conditional expectation

> **NOTE:**
>
> **Theorem 1 (Conditional LOTUS, discrete case)** Let $X$ and $Y$ be [jointly distributed](joint-conditional.llms.md#def-jointly-distributed) [discrete random variables](random-variables.llms.md#def-discrete-rv), $h$ a [function](https://morrison-lab.github.io/mcs/chapters/functions.html#def-function) of two [arguments](https://morrison-lab.github.io/mcs/chapters/functions.html#def-argument), $W \stackrel{\text{def}}{=}h(X, Y)$, and $x$ a value that $X$ takes with positive [probability](probability-basics.llms.md#def-probability), that is, ${\mathbb{P}\mathopen{}\left(X = x\right)\mathclose{}} > 0$. Then $W$ is [discrete](random-variables.llms.md#def-discrete-rv), that is, the [range of](random-variables.llms.md#def-range) $W$ is [countable](https://morrison-lab.github.io/mcs/chapters/cardinality.html#def-countable-set):
>
> $${\mathopen{}\left|\mathcal{R}(W)\right|\mathclose{}} \le {\mathopen{}\left|{\mathbb{Z}_{> 0}}\right|\mathclose{}}
> \tag{26}$$
>
> The [sum](https://morrison-lab.github.io/mds/algebra-sums.html#def-summation) for ${{\mathbb{E}\mathopen{}\left[W \mid X = x\right]\mathclose{}}}$ in the discrete case of [Corollary 1](#cor-cond-expectation-pmf-pdf) [converges absolutely](https://morrison-lab.github.io/mds/measures-integrals.html#def-absolutely-integrable) [exactly when](https://morrison-lab.github.io/mcs/chapters/propositional-logic.html#def-iff) the sum for ${{\mathbb{E}\mathopen{}\left[h(X, Y) \mid X = x\right]\mathclose{}}}$ that [Definition 6](#def-cond-expectation-general) gives, with [counting measure](https://morrison-lab.github.io/mds/measures-measure-spaces.html#def-counting-measure) as the reference [measure](https://morrison-lab.github.io/mds/measures-measure-spaces.html#def-measure) for $Y$, converges absolutely:
>
> $$\sum_{w \in \mathcal{R}(W)} \mathopen{}\left|w\right|\mathclose{} \cdot{{\mathbb{P}\mathopen{}\left(W = w \mid X = x\right)\mathclose{}}} < \infty
> \iff
> \sum_{y \in \mathcal{R}(Y)} \mathopen{}\left|h(x, y)\right|\mathclose{} \cdot{{\mathbb{P}\mathopen{}\left(Y = y \mid X = x\right)\mathclose{}}} < \infty
> \tag{27}$$
>
> When both sums [converge absolutely](https://morrison-lab.github.io/mds/measures-integrals.html#def-absolutely-integrable), ${{\mathbb{E}\mathopen{}\left[h(X, Y) \mid X = x\right]\mathclose{}}}$ from [Definition 6](#def-cond-expectation-general) equals ${{\mathbb{E}\mathopen{}\left[W \mid X = x\right]\mathclose{}}}$ from [Definition 1](#def-cond-expectation):
>
> $$\sum_{y \in \mathcal{R}(Y)} h(x, y) \cdot{{\mathbb{P}\mathopen{}\left(Y = y \mid X = x\right)\mathclose{}}}
> = \sum_{w \in \mathcal{R}(W)} w \cdot{{\mathbb{P}\mathopen{}\left(W = w \mid X = x\right)\mathclose{}}}
> \tag{28}$$

> **NOTE:**
>
> *Proof*. $W$ is [discrete](random-variables.llms.md#def-discrete-rv) because its [range](random-variables.llms.md#def-range) is contained in ${\mathopen{}\left\{h(u, y) : u \in \mathcal{R}(X),\, y \in \mathcal{R}(Y)\right\}\mathclose{}}$, which is [countable](https://morrison-lab.github.io/mcs/chapters/cardinality.html#def-countable-set). For each $w \in \mathcal{R}(W)$, the [event](probability-basics.llms.md#def-event) ${\mathopen{}\left\{X = x,\, W = w\right\}\mathclose{}}$ is the [disjoint](https://morrison-lab.github.io/mcs/chapters/set-operations.html#def-disjoint-sets) [union](https://morrison-lab.github.io/mcs/chapters/set-operations.html#def-union) of the events ${\mathopen{}\left\{X = x,\, Y = y\right\}\mathclose{}}$ over the values $y \in \mathcal{R}(Y)$ with $h(x, y) = w$, so:
>
> $$\begin{aligned}
> &{{\mathbb{P}\mathopen{}\left(W = w \mid X = x\right)\mathclose{}}}
> \\&= \frac{{\mathbb{P}\mathopen{}\left(X = x,\, W = w\right)\mathclose{}}}{{\mathbb{P}\mathopen{}\left(X = x\right)\mathclose{}}}
> && \text{(conditional PMF of } W \text{)} \\
> &= \frac{1}{{\mathbb{P}\mathopen{}\left(X = x\right)\mathclose{}}} \sum_{\substack{y \in \mathcal{R}(Y) \\ h(x, y) = w}} {\mathbb{P}\mathopen{}\left(X = x,\, Y = y\right)\mathclose{}}
> && \text{(countable additivity)} \\
> &= \sum_{\substack{y \in \mathcal{R}(Y) \\ h(x, y) = w}} {{\mathbb{P}\mathopen{}\left(Y = y \mid X = x\right)\mathclose{}}}
> && \text{(conditional PMF of } Y \text{)}
> \end{aligned}
> \tag{29}$$
>
> Take a value $y$ of $Y$ whose [conditional PMF](joint-conditional.llms.md#def-cond-pmf) is positive. Some [outcome](probability-basics.llms.md#def-experiment-outcome) gives $(X, Y) = (x, y)$, so $h(x, y)$ is a value of $W$. The other values of $y$ contribute terms equal to $0$. The groups ${\mathopen{}\left\{y \in \mathcal{R}(Y) : h(x, y) = w\right\}\mathclose{}}$, over $w \in \mathcal{R}(W)$, therefore contain every $y$ with a non-zero term, each exactly once:
>
> $$\begin{aligned}
> &{{\mathbb{E}\mathopen{}\left[W \mid X = x\right]\mathclose{}}}
> \\&= \sum_{w \in \mathcal{R}(W)} w \cdot{{\mathbb{P}\mathopen{}\left(W = w \mid X = x\right)\mathclose{}}}
> && \text{(definition)} \\
> &= \sum_{w \in \mathcal{R}(W)} w \cdot\sum_{\substack{y \in \mathcal{R}(Y) \\ h(x, y) = w}} {{\mathbb{P}\mathopen{}\left(Y = y \mid X = x\right)\mathclose{}}}
> && \text{(}\href{#eq-cond-lotus-pmf}{\text{Equation~29}}\text{)} \\
> &= \sum_{w \in \mathcal{R}(W)} \sum_{\substack{y \in \mathcal{R}(Y) \\ h(x, y) = w}} w \cdot{{\mathbb{P}\mathopen{}\left(Y = y \mid X = x\right)\mathclose{}}}
> && \text{(distribute } w \text{)} \\
> &= \sum_{w \in \mathcal{R}(W)} \sum_{\substack{y \in \mathcal{R}(Y) \\ h(x, y) = w}} h(x, y) \cdot{{\mathbb{P}\mathopen{}\left(Y = y \mid X = x\right)\mathclose{}}}
> && \text{(} w = h(x, y) \text{)} \\
> &= \sum_{y \in \mathcal{R}(Y)} h(x, y) \cdot{{\mathbb{P}\mathopen{}\left(Y = y \mid X = x\right)\mathclose{}}}
> && \text{(join the groups)} \\
> &= {{\mathbb{E}\mathopen{}\left[h(X, Y) \mid X = x\right]\mathclose{}}}
> && \text{(counting measure)}
> \end{aligned}
> \tag{30}$$
>
> The same calculation with $\mathopen{}\left|w\right|\mathclose{}$ and $\mathopen{}\left|h(x, y)\right|\mathclose{}$ in place of $w$ and $h(x, y)$ regroups a [sum](https://morrison-lab.github.io/mds/algebra-sums.html#def-summation) of non-negative terms, which is valid even when the total is infinite, so one sum [converges absolutely](https://morrison-lab.github.io/mds/measures-integrals.html#def-absolutely-integrable) [exactly when](https://morrison-lab.github.io/mcs/chapters/propositional-logic.html#def-iff) the other does, and then the regrouping above is valid too.

> **NOTE:**
>
> *Remark*. [Definition 6](#def-cond-expectation-general) extends [LOTUS](expectation.llms.md#thm-lotus) to [conditional probabilities](probability-basics.llms.md#def-conditional-prob) given $X = x$. For [discrete](random-variables.llms.md#def-discrete-rv) $X$, it is LOTUS applied under the [probability measure](https://morrison-lab.github.io/mds/measures-measure-spaces.html#def-probability-measure) ${{\Pr\mathopen{}\left(\cdot \mid X = x\right)\mathclose{}}}$. When $X$ and $Y$ are both discrete, let $W = h(X, Y)$. As [Theorem 1](#thm-cond-lotus) shows, ${{\mathbb{E}\mathopen{}\left[h(X, Y) \mid X = x\right]\mathclose{}}}$ then equals ${{\mathbb{E}\mathopen{}\left[W \mid X = x\right]\mathclose{}}}$, so each [theorem](https://morrison-lab.github.io/mcs/chapters/direct-proof.html#def-theorem) about ${{\mathbb{E}\mathopen{}\left[W \mid X\right]\mathclose{}}}$ applies to ${{\mathbb{E}\mathopen{}\left[h(X, Y) \mid X\right]\mathclose{}}}$. $Y$ can also be a [pair](https://morrison-lab.github.io/mcs/chapters/cartesian-products.html#def-ordered-pair) $(Y, Z)$, with the [sum](https://morrison-lab.github.io/mds/algebra-sums.html#def-summation) or [integral](https://morrison-lab.github.io/mds/measures-integrals.html#def-integral) taken over both.

> **NOTE:**
>
> **Theorem 2 (Conditional expectation is linear)** Let $X$ and $Y$ be [jointly distributed random variables](joint-conditional.llms.md#def-jointly-distributed), and let $a$ and $b$ be [constants](https://morrison-lab.github.io/mcs/chapters/functions.html#def-constant). Let $h_1$ and $h_2$ be [functions](https://morrison-lab.github.io/mcs/chapters/functions.html#def-function) whose [conditional expectations](#def-cond-expectation-general) given $X = x$ are defined. Then the conditional expectation ${{\mathbb{E}\mathopen{}\left[\cdot \mid X = x\right]\mathclose{}}}$ of a [linear combination](https://morrison-lab.github.io/lads/linear-algebra-vectors.html#def-linear-combination) of the two functions is the same linear combination of their conditional expectations:
>
> $$\begin{aligned}
> &{{\mathbb{E}\mathopen{}\left[a h_1(X, Y) + b h_2(X, Y) \mid X = x\right]\mathclose{}}}
> \\&= a{{\mathbb{E}\mathopen{}\left[h_1(X, Y) \mid X = x\right]\mathclose{}}} + b{{\mathbb{E}\mathopen{}\left[h_2(X, Y) \mid X = x\right]\mathclose{}}}
> \end{aligned}
> \tag{31}$$
>
> Evaluating both sides at $X$ gives the same equation for the [random variables](random-variables.llms.md#def-random-variable):
>
> $$\begin{aligned}
> &{{\mathbb{E}\mathopen{}\left[a h_1(X, Y) + b h_2(X, Y) \mid X\right]\mathclose{}}}
> \\&= a{{\mathbb{E}\mathopen{}\left[h_1(X, Y) \mid X\right]\mathclose{}}} + b{{\mathbb{E}\mathopen{}\left[h_2(X, Y) \mid X\right]\mathclose{}}}
> \end{aligned}
> \tag{32}$$

> **NOTE:**
>
> *Proof*. For [discrete](random-variables.llms.md#def-discrete-rv) $Y$:
>
> $$\begin{aligned}
> &{{\mathbb{E}\mathopen{}\left[a h_1(X, Y) + b h_2(X, Y) \mid X = x\right]\mathclose{}}}
> \\&= \sum_{y \in \mathcal{R}(Y)} \mathopen{}\left(a h_1(x, y) + b h_2(x, y)\right)\mathclose{} \cdot{{\mathbb{P}\mathopen{}\left(Y = y \mid X = x\right)\mathclose{}}}
> && \text{(conditional PMF)}
> \\&= a \sum_{y \in \mathcal{R}(Y)} h_1(x, y) \cdot{{\mathbb{P}\mathopen{}\left(Y = y \mid X = x\right)\mathclose{}}}
> \\&\quad + b \sum_{y \in \mathcal{R}(Y)} h_2(x, y) \cdot{{\mathbb{P}\mathopen{}\left(Y = y \mid X = x\right)\mathclose{}}}
> && \text{(linearity of the sum)}
> \\&= a{{\mathbb{E}\mathopen{}\left[h_1(X, Y) \mid X = x\right]\mathclose{}}} + b{{\mathbb{E}\mathopen{}\left[h_2(X, Y) \mid X = x\right]\mathclose{}}}
> && \text{(conditional PMF)}
> \end{aligned}
> \tag{33}$$
>
> Splitting the [sum](https://morrison-lab.github.io/mds/algebra-sums.html#def-summation) is valid because both sums [converge absolutely](https://morrison-lab.github.io/mds/measures-integrals.html#def-absolutely-integrable). For [continuous](random-variables.llms.md#def-continuous-rv) $Y$, [Equation 33](#eq-cond-linearity-proof) holds with [integrals](https://morrison-lab.github.io/mds/measures-integrals.html#def-integral) over $y$ in place of the sums, by linearity of the integral. Unlike in [Theorem: Linearity of expectation](expectation.llms.md#thm-linearity-expectation), the integral is over one variable, $y$, against one [conditional density](joint-conditional.llms.md#def-cond-density).

> **NOTE:**
>
> **Example 10 (Linearity, given the first flip)**
>
> Take the coin counts from [Example 9](#exm-cond-expectation-general). The two values of $Y$ given $X = 1$ each have [conditional probability](probability-basics.llms.md#def-conditional-prob) $1/2$. The [conditional expectations](#def-cond-expectation-general) of $Y$ and $Y^2$ are:
>
> $$\begin{aligned}
> {{\mathbb{E}\mathopen{}\left[Y \mid X = 1\right]\mathclose{}}}
> &= 1 \cdot\tfrac{1}{2} + 2 \cdot\tfrac{1}{2}
> && \text{(sum over the values of } Y \text{)} \\
> &= \tfrac{3}{2}
> && \text{(add)}
> \end{aligned}
> \tag{34}$$
>
> $$\begin{aligned}
> {{\mathbb{E}\mathopen{}\left[Y^2 \mid X = 1\right]\mathclose{}}}
> &= 1^2 \cdot\tfrac{1}{2} + 2^2 \cdot\tfrac{1}{2}
> && \text{(sum over the values of } Y \text{)} \\
> &= \tfrac{5}{2}
> && \text{(add)}
> \end{aligned}
> \tag{35}$$
>
> Take these [functions](https://morrison-lab.github.io/mcs/chapters/functions.html#def-function) and [constants](https://morrison-lab.github.io/mcs/chapters/functions.html#def-constant) in [Theorem 2](#thm-cond-linearity):
>
> $$\begin{aligned}
> h_1(x, y) &= y \\
> h_2(x, y) &= y^2 \\
> a &= 1 \\
> b &= 1
> \end{aligned}
> \tag{36}$$
>
> [Equation 31](#eq-cond-linearity) then gives the conditional expectation of $Y + Y^2$:
>
> $$\begin{aligned}
> {{\mathbb{E}\mathopen{}\left[Y + Y^2 \mid X = 1\right]\mathclose{}}}
> &= {{\mathbb{E}\mathopen{}\left[Y \mid X = 1\right]\mathclose{}}} + {{\mathbb{E}\mathopen{}\left[Y^2 \mid X = 1\right]\mathclose{}}}
> && \text{(linearity)} \\
> &= \tfrac{3}{2} + \tfrac{5}{2}
> && \text{(substitute)} \\
> &= 4
> && \text{(add)}
> \end{aligned}
> \tag{37}$$
>
> The [sum](https://morrison-lab.github.io/mds/algebra-sums.html#def-summation) over the values of $Y$ gives the same number:
>
> $$\begin{aligned}
> {{\mathbb{E}\mathopen{}\left[Y + Y^2 \mid X = 1\right]\mathclose{}}}
> &= (1 + 1^2) \cdot\tfrac{1}{2} + (2 + 2^2) \cdot\tfrac{1}{2}
> && \text{(sum over the values of } Y \text{)} \\
> &= 1 + 3
> && \text{(multiply)} \\
> &= 4
> && \text{(add)}
> \end{aligned}
> \tag{38}$$

> **NOTE:**
>
> **Theorem 3 (A function of** $X$ factors out of a conditional expectation given $X$) Let $X$ and $Y$ be [jointly distributed random variables](joint-conditional.llms.md#def-jointly-distributed), let $g$ be a [function](https://morrison-lab.github.io/mcs/chapters/functions.html#def-function) of one [argument](https://morrison-lab.github.io/mcs/chapters/functions.html#def-argument), and let $h$ be a function of two arguments whose [conditional expectation](#def-cond-expectation-general) given $X = x$ is defined. Then $g(x)$ factors out of the conditional expectation ${{\mathbb{E}\mathopen{}\left[\cdot \mid X = x\right]\mathclose{}}}$ of the product:
>
> $${{\mathbb{E}\mathopen{}\left[g(X)\,h(X, Y) \mid X = x\right]\mathclose{}}} = g(x) \cdot{{\mathbb{E}\mathopen{}\left[h(X, Y) \mid X = x\right]\mathclose{}}}
> \tag{39}$$
>
> Evaluating both sides at $X$ gives:
>
> $${{\mathbb{E}\mathopen{}\left[g(X)\,h(X, Y) \mid X\right]\mathclose{}}} = g(X) \cdot{{\mathbb{E}\mathopen{}\left[h(X, Y) \mid X\right]\mathclose{}}}
> \tag{40}$$
>
> With $h = 1$, the last factor is $1$, and this equation is ${{\mathbb{E}\mathopen{}\left[g(X) \mid X\right]\mathclose{}}} = g(X)$.

> **NOTE:**
>
> *Proof*. For [discrete](random-variables.llms.md#def-discrete-rv) $Y$:
>
> $$\begin{aligned}
> &{{\mathbb{E}\mathopen{}\left[g(X)\,h(X, Y) \mid X = x\right]\mathclose{}}}
> \\&= \sum_{y \in \mathcal{R}(Y)} g(x)\,h(x, y) \cdot{{\mathbb{P}\mathopen{}\left(Y = y \mid X = x\right)\mathclose{}}}
> && \text{(conditional PMF)} \\
> &= g(x) \sum_{y \in \mathcal{R}(Y)} h(x, y) \cdot{{\mathbb{P}\mathopen{}\left(Y = y \mid X = x\right)\mathclose{}}}
> && \text{(} g(x) \text{ does not depend on } y \text{)} \\
> &= g(x) \cdot{{\mathbb{E}\mathopen{}\left[h(X, Y) \mid X = x\right]\mathclose{}}}
> && \text{(conditional PMF)}
> \end{aligned}
> \tag{41}$$
>
> For $h = 1$, the remaining [sum](https://morrison-lab.github.io/mds/algebra-sums.html#def-summation) is $1$:
>
> $$\begin{aligned}
> &\sum_{y \in \mathcal{R}(Y)} {{\mathbb{P}\mathopen{}\left(Y = y \mid X = x\right)\mathclose{}}}
> \\&= \sum_{y \in \mathcal{R}(Y)} \frac{{\mathbb{P}\mathopen{}\left(X = x,\, Y = y\right)\mathclose{}}}{{\mathbb{P}\mathopen{}\left(X = x\right)\mathclose{}}}
> && \text{(definition of the conditional PMF)} \\
> &= \frac{{\mathbb{P}\mathopen{}\left(X = x\right)\mathclose{}}}{{\mathbb{P}\mathopen{}\left(X = x\right)\mathclose{}}}
> && \text{(marginal PMF)} \\
> &= 1
> && \text{(divide)}
> \end{aligned}
> \tag{42}$$
>
> When $X$ is [continuous](random-variables.llms.md#def-continuous-rv), its [density](random-variables.llms.md#def-pdf) ${\mathbb{p}\mathopen{}\left(X = x\right)\mathclose{}}$ replaces ${\mathbb{P}\mathopen{}\left(X = x\right)\mathclose{}}$ here, as in [Definition 3](#def-cond-mixed-pmf).
>
> For continuous $Y$, [Equation 41](#eq-cond-pull-out-proof) holds with [integrals](https://morrison-lab.github.io/mds/measures-integrals.html#def-integral) over $y$ in place of the sums. The [conditional density](joint-conditional.llms.md#def-cond-density) integrates to $1$ by [the marginal density theorem](joint-conditional.llms.md#thm-marginal-density). When $X$ is discrete, [Corollary: Marginal PMF from a joint density-mass function](joint-conditional.llms.md#cor-joint-density-mass-marginal) gives the same integral.

> **NOTE:**
>
> *Remark*. This [result](https://morrison-lab.github.io/mcs/chapters/direct-proof.html#def-result) is often summarized as “taking out what is known” (e.g., Ross [\[4\]](#ref-ross-probsim), Section 5.6.4): given $X = x$, any [function](https://morrison-lab.github.io/mcs/chapters/functions.html#def-function) of $X$ is the known constant $g(x)$.

> **NOTE:**
>
> **Example 11 (Taking out the first flip)**
>
> Continue [Example 10](#exm-cond-linearity), with $g(x) = x$ and $h(x, y) = y$. Given $X = 1$, [Theorem 3](#thm-cond-pull-out) gives:
>
> $$\begin{aligned}
> {{\mathbb{E}\mathopen{}\left[XY \mid X = 1\right]\mathclose{}}}
> &= 1 \cdot{{\mathbb{E}\mathopen{}\left[Y \mid X = 1\right]\mathclose{}}}
> && \text{(a function of } X \text{ factors out)} \\
> &= \tfrac{3}{2}
> && \text{(}\href{#eq-exm-cond-linearity-first}{\text{Equation~34}}\text{)}
> \end{aligned}
> \tag{43}$$
>
> Given $X = 0$, it gives:
>
> $$\begin{aligned}
> {{\mathbb{E}\mathopen{}\left[XY \mid X = 0\right]\mathclose{}}}
> &= 0 \cdot{{\mathbb{E}\mathopen{}\left[Y \mid X = 0\right]\mathclose{}}}
> && \text{(a function of } X \text{ factors out)} \\
> &= 0
> && \text{(multiply)}
> \end{aligned}
> \tag{44}$$
>
> [Equation 43](#eq-exm-cond-pull-out-one) can also be checked directly: given $X = 1$, the product $XY$ equals $Y$, so its [conditional expectation](#def-cond-expectation) is that of $Y$, which is $\tfrac{3}{2}$.

# Definitions on this page

- [Definition 1 (Conditional expectation)](#def-cond-expectation)
- [Definition 2 (Conditional density of a continuous variable given a discrete one)](#def-cond-mixed)
- [Definition 3 (Conditional probability mass function of a discrete variable given a continuous one)](#def-cond-mixed-pmf)
- [Definition 4 (Conditional expectation function)](#def-cond-expectation-function)
- [Definition 5 (Conditional expectation of](#def-cond-expectation-rv) $Y$ given $X$)
- [Definition 6 (Conditional expectation of a function of](#def-cond-expectation-general) $X$ and $Y$)

# References

\[1\]

Wikipedia contributors, “Conditional expectation — Wikipedia, the free encyclopedia.” 2026. Available: <https://en.wikipedia.org/wiki/Conditional_expectation>

\[2\]

G. Casella and R. Berger, *Statistical inference*, 2nd ed. Cengage Learning, 2002. Available: <https://www.cengage.com/c/statistical-inference-2e-casella-berger/9780534243128/>

\[3\]

A. J. Dobson and A. G. Barnett, *An introduction to generalized linear models*, 4th ed. CRC press, 2018. doi: [10.1201/9781315182780](https://doi.org/10.1201/9781315182780).

\[4\]

K. Ross, “An introduction to probability and simulation.” Bookdown, 2022. Available: <https://bookdown.org/kevin_davisross/probsim-book/>

Back to top
