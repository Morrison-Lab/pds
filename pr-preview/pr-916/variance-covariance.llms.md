# Deviations and variance

Code

- [Show All Code](javascript:void(0))

- [Hide All Code](javascript:void(0))

- 

  ------------------------------------------------------------------------

- [View Source](javascript:void(0))

Published

Last modified: 2027-01-02 06:52:12 (PST)

# 1 Deviation, error, and noise

> **NOTE:**
>
> **Definition 1 (Discrepancy)**
>
> Let $z$ and $r$ be [real numbers](https://morrison-lab.github.io/mcs/chapters/sets.html#def-real-numbers), where $r$ is a reference value. The **discrepancy** of $z$ from $r$ is the [signed difference](https://morrison-lab.github.io/mds/algebra-basics.html#def-signed-difference) of $z$ from $r$ [\[1\]](#ref-wiktionary_discrepancy):
>
> $$\text{discrepancy of } z \text{ from } r \stackrel{\text{def}}{=}z - r.
> \tag{1}$$

> **NOTE:**
>
> **Example 1 (Discrepancy of a birth weight from a reference weight)**
>
> A newborn weighs 3,200 g, and the reference weight is 3,500 g. The [discrepancy](#def-discrepancy) of the newborn’s weight from the reference weight is:
>
> $$\begin{aligned}
> \text{discrepancy of } 3200 \text{ from } 3500
> &= 3200 - 3500
> && \text{(}\href{#eq-def-discrepancy}{\text{Equation~1}}\text{)}
> \\&= -300 \text{ g}
> && \text{(subtract)}
> \end{aligned}
> \tag{2}$$

> **NOTE:**
>
> **Definition 2 (Deviation)**
>
> Let $c$ be the center of a group of values or of a [distribution](random-variables.llms.md#def-distribution), such as its [mean](expectation.llms.md#def-expectation) or its median, the [quantile](cumulative-distributions.llms.md#def-quantile-function) at $1/2$. The **deviation** of a value $z$ from the center $c$ is the [discrepancy](#def-discrepancy) of $z$ from $c$ [\[2\]](#ref-wiktionary_deviation):
>
> $$\text{deviation of } z \text{ from } c \stackrel{\text{def}}{=}z - c.
> \tag{3}$$
>
> When the text names no center, the center is the mean.

> **NOTE:**
>
> *Remark*. In [probability](probability-basics.llms.md#def-probability) and statistics, “[deviation](#def-deviation)” usually refers to [deviation from a population mean](#def-deviation-pop-mean).
>
> See: [Wikipedia: Deviation (statistics)](https://en.wikipedia.org/wiki/Deviation_(statistics))

> **NOTE:**
>
> **Example 2 (Deviations of a travel time from the mean and from the median)** Three trips took 10, 12, and 20 minutes. Their [mean](https://morrison-lab.github.io/lads/linear-algebra-vectors.html#def-mean) is $14$ minutes. Their median is the middle time, $12$ minutes. The [deviation](#def-deviation) of the longest trip from the mean is:
>
> $$\begin{aligned}
> \text{deviation of } 20 \text{ from } 14
> &= 20 - 14
> && \text{(}\href{#eq-def-deviation}{\text{Equation~3}}\text{)}
> \\&= 6 \text{ minutes}
> && \text{(subtract)}
> \end{aligned}
> \tag{4}$$
>
> The deviation of the longest trip from the median is:
>
> $$\begin{aligned}
> \text{deviation of } 20 \text{ from } 12
> &= 20 - 12
> && \text{(}\href{#eq-def-deviation}{\text{Equation~3}}\text{)}
> \\&= 8 \text{ minutes}
> && \text{(subtract)}
> \end{aligned}
> \tag{5}$$
>
> [Figure 1](#fig-deviation) draws both deviations as arrows.
>
> > **NOTE:**
> >
> > Show code
> >
> > ``` downlit
> > trips <- c(10, 12, 20)
> > trip_mean <- mean(trips)
> > trip_median <- median(trips)
> > arrows <- tibble::tribble(
> >   ~Center, ~`Travel time (minutes)`, ~longest,
> >   "Mean", trip_mean, 20,
> >   "Median", trip_median, 20
> > )
> > dots <- tidyr::expand_grid(
> >   Center = arrows$Center,
> >   `Travel time (minutes)` = trips
> > )
> > head_length <- ggplot2::unit(0.3, "cm")
> > arrow_head <- ggplot2::arrow(length = head_length)
> > center_colors <- c("#0072B2", "#D55E00")
> > ggplot2::ggplot() +
> >   ggplot2::aes(
> >     x = `Travel time (minutes)`,
> >     y = Center
> >   ) +
> >   ggplot2::geom_segment(
> >     ggplot2::aes(
> >       xend = longest,
> >       yend = Center,
> >       color = Center
> >     ),
> >     data = arrows,
> >     arrow = arrow_head,
> >     linewidth = 1,
> >     show.legend = FALSE
> >   ) +
> >   ggplot2::geom_point(
> >     data = dots,
> >     size = 3
> >   ) +
> >   ggplot2::scale_color_manual(values = center_colors)
> > ```
> >
> > [![Three dots at travel times of 10, 12, and 20 minutes in each of two rows. In the top row an arrow runs from the median, 12, to the dot at 20. In the bottom row an arrow runs from the mean, 14, to the dot at 20.](variance-covariance_files/figure-html/deviation-plot-1.png)](variance-covariance_files/figure-html/deviation-plot-1.png "Figure 1: Each arrow starts at a center and ends at the longest trip. Its length is the deviation of the longest trip from that center.")
> >
> > Figure 1: Each arrow starts at a center and ends at the longest trip. Its length is the [deviation](#def-deviation) of the longest trip from that center.

> **NOTE:**
>
> **Definition 3 (Deviation from a population or subpopulation mean)** The **deviation from the mean** of a [random variable](random-variables.llms.md#def-random-variable) $Y$ is its [deviation](#def-deviation) from its [expectation](expectation.llms.md#def-expectation):
>
> $$\mathbb{d}(Y) \stackrel{\text{def}}{=}Y - {\mathbb{E}\mathopen{}\left[Y\right]\mathclose{}}$$
>
> For an [observed value](random-variables.llms.md#def-realization) $y$ of $Y$:
>
> $$\mathbb{d}(y) \stackrel{\text{def}}{=}y - {\mathbb{E}\mathopen{}\left[Y\right]\mathclose{}}$$

> **NOTE:**
>
> *Remark*.
>
> Other sources often call this quantity an **error** or **noise term** [\[3\]](#ref-wikipedia_errors_and_residuals). In regression settings, the reference mean is often conditional on covariates: $\mathbb{d}(y_i) = y_i - {{\mathbb{E}\mathopen{}\left[Y_i \mid X_i = x_i\right]\mathclose{}}}$.
>
> These notes prefer “[deviation](#def-deviation)” for the [deviation from the mean](#def-deviation-pop-mean), and keep “error” and “noise” for two other quantities:
>
> - The error of a numerical estimate is its [discrepancy](#def-discrepancy) from the quantity that it estimates.
> - The [noise](https://morrison-lab.github.io/sds/model-validation.html#def-noise) is the deviation of an outcome from its mean given the covariates, the deviation from the [conditional expectation](conditional-expectation.llms.md#def-cond-expectation) in [Remark 1](#rem-conditional-marginal-noise).
>
> The Morrison Lab’s regression notes use “residual” (defined in their [Linear regression chapter](https://morrison-lab.github.io/rme/chapters/Linear-models-overview.html#def-resid-fitted)) for the discrepancies of [observed values](random-variables.llms.md#def-realization) from the values that a model gives, [denote](https://morrison-lab.github.io/mcs/chapters/expressions-algorithms.html#def-denotes) these discrepancies by $\mathbb{d}(\cdot)$, and reserve ${\mathbb{e}\mathopen{}\left(\cdot\right)\mathclose{}}$ for the errors of estimates (see [Estimation](https://morrison-lab.github.io/sds/estimation.html#def-estimation-error)).
>
> See:
>
> - [Wikipedia: Errors and residuals](https://en.wikipedia.org/wiki/Errors_and_residuals)
> - [Wikipedia: Deviation (statistics)](https://en.wikipedia.org/wiki/Deviation_(statistics))
> - [Wikipedia: Linear regression — Notation and terminology](https://en.wikipedia.org/wiki/Linear_regression#Notation_and_terminology)

> **NOTE:**
>
> **Example 3 (Deviation of a die roll from its mean)** A fair die roll $Y$ has ${\mathbb{E}\mathopen{}\left[Y\right]\mathclose{}} = 3.5$ (computed on the [expectation page](expectation.llms.md#exm-linearity-expectation)), so a roll of $y = 5$ has [deviation](#def-deviation)
>
> $$\begin{aligned}
> \mathbb{d}(5) &= 5 - 3.5 \\
> &= 1.5,
> \end{aligned}$$
>
> and a roll of $y = 2$ has deviation
>
> $$\begin{aligned}
> \mathbb{d}(2) &= 2 - 3.5 \\
> &= -1.5.
> \end{aligned}$$

# 2 Variance and related characteristics

> **NOTE:**
>
> **Definition 4 (Variance)** The **variance** of a [random variable](random-variables.llms.md#def-random-variable) $X$ with ${\mathbb{E}\mathopen{}\left[X^2\right]\mathclose{}} < \infty$ is the [expectation](expectation.llms.md#def-expectation) of the squared [deviation from the mean](#def-deviation-pop-mean) [\[4\]](#ref-wikipedia_variance); that is:
>
> $${\operatorname{Var}\mathopen{}\left(X\right)\mathclose{}} \stackrel{\text{def}}{=}{\mathbb{E}\mathopen{}\left[[\mathbb{d}(X)]^2\right]\mathclose{}}$$

> **NOTE:**
>
> **Theorem 1 (Variance as expected squared deviation from the mean)**
>
> Let $X$ be a [random variable](random-variables.llms.md#def-random-variable), where $X^2$ has an [expectation](expectation.llms.md#def-expectation) ${\mathbb{E}\mathopen{}\left[X^2\right]\mathclose{}}$ that is less than infinity. Then the [variance](#def-variance) of $X$ is the [expected value](expectation.llms.md#def-expectation) of its squared [deviation from the mean](#def-deviation-pop-mean) ${\mathbb{E}\mathopen{}\left[X\right]\mathclose{}}$:
>
> $${\operatorname{Var}\mathopen{}\left(X\right)\mathclose{}} = {\mathbb{E}\mathopen{}\left[{\mathopen{}\left(X - {\mathbb{E}\mathopen{}\left[X\right]\mathclose{}}\right)\mathclose{}}^2\right]\mathclose{}}
> \tag{6}$$

> **NOTE:**
>
> *Proof*. Substituting the [definition](https://morrison-lab.github.io/mcs/chapters/direct-proof.html#def-definition) of $\mathbb{d}(X)$ from [Definition 3](#def-deviation-pop-mean) into [Definition 4](#def-variance):
>
> $${\operatorname{Var}\mathopen{}\left(X\right)\mathclose{}} \stackrel{\text{def}}{=}{\mathbb{E}\mathopen{}\left[[\mathbb{d}(X)]^2\right]\mathclose{}} = {\mathbb{E}\mathopen{}\left[{\mathopen{}\left(X - {\mathbb{E}\mathopen{}\left[X\right]\mathclose{}}\right)\mathclose{}}^2\right]\mathclose{}}.
> \tag{7}$$

> **NOTE:**
>
> *Remark*. The expanded form is the more commonly seen [definition](https://morrison-lab.github.io/mcs/chapters/direct-proof.html#def-definition) of the [variance](#def-variance), and the canonical starting point in most treatments; it’s given here as a [theorem](https://morrison-lab.github.io/mcs/chapters/direct-proof.html#def-theorem) rather than the primary definition to keep $\mathbb{d}(X)$ as the definition’s single building block, matching the notation of [Definition 3](#def-deviation-pop-mean).

> **NOTE:**
>
> **Theorem 2 (Simplified expression for variance)**
>
> The [variance](#def-variance) of a [random variable](random-variables.llms.md#def-random-variable) $X$ is the [expectation of](expectation.llms.md#def-expectation) $X^2$ minus the [square](https://morrison-lab.github.io/mds/algebra-basics.html#def-square) of the expectation of $X$:
>
> $${\operatorname{Var}\mathopen{}\left(X\right)\mathclose{}}={\mathbb{E}\mathopen{}\left[X^2\right]\mathclose{}} - {\mathopen{}\left({\mathbb{E}\mathopen{}\left[X\right]\mathclose{}}\right)\mathclose{}}^{2} \tag{8}$$

> **NOTE:**
>
> *Proof*. Let $\mu= {\mathbb{E}\mathopen{}\left[X\right]\mathclose{}}$ be the [population mean](expectation.llms.md#def-expectation) of $X$. It is a constant, so [linearity of expectation](expectation.llms.md#thm-linearity-expectation) applies with $\mu$ as a [coefficient](https://morrison-lab.github.io/mds/algebra-polynomials.html#def-polynomial-coefficient):
>
> $$\begin{aligned}
> {\operatorname{Var}\mathopen{}\left(X\right)\mathclose{}}
> &\stackrel{\text{def}}{=}{\mathbb{E}\mathopen{}\left[[\mathbb{d}(X)]^2\right]\mathclose{}} && \text{(definition of variance)} \\
> &= {\mathbb{E}\mathopen{}\left[(X-\mu)^2\right]\mathclose{}} && \text{(deviation from the mean)} \\
> &={\mathbb{E}\mathopen{}\left[X^2 - 2X\mu+ {\mathopen{}\left(\mu\right)\mathclose{}}^{2}\right]\mathclose{}} && \text{(expand binomial square)} \\
> &={\mathbb{E}\mathopen{}\left[X^2\right]\mathclose{}} - 2\mu{\mathbb{E}\mathopen{}\left[X\right]\mathclose{}} + {\mathopen{}\left(\mu\right)\mathclose{}}^{2} && \text{(linearity of expectation)} \\
> &={\mathbb{E}\mathopen{}\left[X^2\right]\mathclose{}} - 2{\mathopen{}\left(\mu\right)\mathclose{}}^{2} + {\mathopen{}\left(\mu\right)\mathclose{}}^{2} && \text{(} {\mathbb{E}\mathopen{}\left[X\right]\mathclose{}} = \mu\text{)} \\
> &={\mathbb{E}\mathopen{}\left[X^2\right]\mathclose{}} - {\mathopen{}\left(\mu\right)\mathclose{}}^{2} && \text{(combine like terms)} \\
> &={\mathbb{E}\mathopen{}\left[X^2\right]\mathclose{}} - {\mathopen{}\left({\mathbb{E}\mathopen{}\left[X\right]\mathclose{}}\right)\mathclose{}}^{2} && \text{(} \mu= {\mathbb{E}\mathopen{}\left[X\right]\mathclose{}} \text{)}
> \end{aligned}
> \tag{9}$$

> **NOTE:**
>
> **Example 4 (Variance of a Bernoulli random variable)** Let $X \sim \operatorname{Ber}(\pi)$. Then ${\mathbb{E}\mathopen{}\left[X\right]\mathclose{}} = \pi$ and ${\mathbb{E}\mathopen{}\left[X^2\right]\mathclose{}} = \pi$ (both computed on the [expectation page](expectation.llms.md#exm-lotus)), so:
>
> $$\begin{aligned}
> {\operatorname{Var}\mathopen{}\left(X\right)\mathclose{}}
> &= {\mathbb{E}\mathopen{}\left[X^2\right]\mathclose{}} - {\mathopen{}\left({\mathbb{E}\mathopen{}\left[X\right]\mathclose{}}\right)\mathclose{}}^{2}
> && \text{(simplified expression for variance)} \\
> &= \pi- \pi^2
> && \text{(substitute)} \\
> &= \pi(1 - \pi)
> && \text{(factor)}
> \end{aligned}$$
>
> For a fair coin ($\pi= 1/2$), ${\operatorname{Var}\mathopen{}\left(X\right)\mathclose{}} = 1/4$. [Figure 2](#fig-bernoulli-variance) graphs ${\operatorname{Var}\mathopen{}\left(X\right)\mathclose{}}$ against $\pi$.

> **NOTE:**
>
> ## Python
>
> ``` python
> import numpy as np
> import matplotlib.pyplot as plt
>
> prob = np.linspace(0, 1, 201)
> variance = prob * (1 - prob)
>
> fig, ax = plt.subplots(figsize=(6, 3.5), layout="constrained")
> ax.plot(prob, variance, color="#1f77b4")
> ax.plot(0.5, 0.5 * (1 - 0.5), "o", color="#ff7f0e")
> ax.set_xlabel("probability of a 1")
> ax.set_ylabel("variance")
> plt.show()
> ```
>
> [![A dome-shaped curve of the variance of a Bernoulli random variable against its probability, for probabilities from 0 to 1. The curve is 0 at both ends and peaks at 0.25 when the probability is 0.5, which a dot marks.](variance-covariance_files/figure-html/bernoulli-variance-py-1.png)](variance-covariance_files/figure-html/bernoulli-variance-py-1.png "Figure 2: The variance \pi(1 - \pi) of a Bernoulli random variable, against its probability \pi. It is 0 at \pi= 0 and \pi= 1, where the outcome is certain. It is largest, 1/4, at \pi= 1/2 (dot), where the outcome is least predictable.")
>
> ## R
>
> ``` downlit
> library(ggplot2)
>
> prob <- seq(0, 1, length.out = 201)
> bernoulli <- data.frame(prob = prob, variance = prob * (1 - prob))
> mid <- data.frame(prob = 0.5, variance = 0.5 * (1 - 0.5))
>
> ggplot(bernoulli, aes(x = prob, y = variance)) +
>   geom_line(colour = "#1f77b4") +
>   geom_point(data = mid, colour = "#ff7f0e", size = 2) +
>   labs(x = "probability of a 1", y = "variance") +
>   theme_minimal()
> ```
>
> [![A dome-shaped curve of the variance of a Bernoulli random variable against its probability, for probabilities from 0 to 1. The curve is 0 at both ends and peaks at 0.25 when the probability is 0.5, which a dot marks.](variance-covariance_files/figure-html/bernoulli-variance-r-1.png)](variance-covariance_files/figure-html/bernoulli-variance-r-1.png "Figure 2: The variance \pi(1 - \pi) of a Bernoulli random variable, against its probability \pi. It is 0 at \pi= 0 and \pi= 1, where the outcome is certain. It is largest, 1/4, at \pi= 1/2 (dot), where the outcome is least predictable.")
>
> Figure 2: The [variance](#def-variance) $\pi(1 - \pi)$ of a [Bernoulli](random-variables.llms.md#def-bernoulli) [random variable](random-variables.llms.md#def-random-variable), against its [probability](probability-basics.llms.md#def-probability) $\pi$. It is 0 at $\pi= 0$ and $\pi= 1$, where the [outcome](probability-basics.llms.md#def-experiment-outcome) is certain. It is largest, $1/4$, at $\pi= 1/2$ (dot), where the outcome is least predictable.

> **NOTE:**
>
> **Theorem 3 (The variance of a random variable is unchanged by adding a constant)** Let $X$ be a [random variable](random-variables.llms.md#def-random-variable) whose [square](https://morrison-lab.github.io/mds/algebra-basics.html#def-square) has an [expected value](expectation.llms.md#def-expectation) less than $\infty$ (${\mathbb{E}\mathopen{}\left[X^2\right]\mathclose{}} < \infty$), and let $c$ be a [constant](https://morrison-lab.github.io/mds/algebra-polynomials.html#def-constant-function). Then the [variance](#def-variance) of $X + c$ equals the variance of $X$:
>
> $${\operatorname{Var}\mathopen{}\left(X + c\right)\mathclose{}} = {\operatorname{Var}\mathopen{}\left(X\right)\mathclose{}} \tag{10}$$

> **NOTE:**
>
> *Proof*. The [population mean](expectation.llms.md#def-expectation) of $X + c$ is ${\mathbb{E}\mathopen{}\left[X\right]\mathclose{}} + c$, by [linearity of expectation](expectation.llms.md#cor-linearity-affine) with $a = 1$, so the [constant](https://morrison-lab.github.io/mds/algebra-polynomials.html#def-constant-function) cancels from the [deviation from the mean](#def-deviation-pop-mean):
>
> $$\begin{aligned}
> {\operatorname{Var}\mathopen{}\left(X + c\right)\mathclose{}}
> &\stackrel{\text{def}}{=}{\mathbb{E}\mathopen{}\left[{\mathopen{}\left(\mathbb{d}(X + c)\right)\mathclose{}}^{2}\right]\mathclose{}}
> && \text{(definition of variance)} \\
> &= {\mathbb{E}\mathopen{}\left[{\mathopen{}\left({\mathopen{}\left(X + c - {\mathbb{E}\mathopen{}\left[X + c\right]\mathclose{}}\right)\mathclose{}}\right)\mathclose{}}^{2}\right]\mathclose{}}
> && \text{(deviation from the mean)} \\
> &= {\mathbb{E}\mathopen{}\left[{\mathopen{}\left({\mathopen{}\left(X + c - \mathopen{}\left({\mathbb{E}\mathopen{}\left[X\right]\mathclose{}} + c\right)\mathclose{}\right)\mathclose{}}\right)\mathclose{}}^{2}\right]\mathclose{}}
> && \text{(linearity of expectation)} \\
> &= {\mathbb{E}\mathopen{}\left[{\mathopen{}\left({\mathopen{}\left(X - {\mathbb{E}\mathopen{}\left[X\right]\mathclose{}}\right)\mathclose{}}\right)\mathclose{}}^{2}\right]\mathclose{}}
> && \text{(cancel } c \text{)} \\
> &= {\mathbb{E}\mathopen{}\left[{\mathopen{}\left(\mathbb{d}(X)\right)\mathclose{}}^{2}\right]\mathclose{}}
> && \text{(deviation from the mean)} \\
> &= {\operatorname{Var}\mathopen{}\left(X\right)\mathclose{}}
> && \text{(definition of variance)}
> \end{aligned}
> \tag{11}$$

> **NOTE:**
>
> **Example 5 (Variance of a shifted Bernoulli random variable)** Let $X \sim \operatorname{Ber}(\pi)$, as in [Example 4](#exm-variance-bernoulli), and let $Y = X + 3$, so $Y$ is 4 with [probability](probability-basics.llms.md#def-probability) $\pi$ and 3 otherwise. By [Theorem 3](#thm-variance-shift) with $c = 3$:
>
> $${\operatorname{Var}\mathopen{}\left(Y\right)\mathclose{}} = {\operatorname{Var}\mathopen{}\left(X + 3\right)\mathclose{}} = {\operatorname{Var}\mathopen{}\left(X\right)\mathclose{}} = \pi(1 - \pi) .
> \tag{12}$$
>
> For a fair coin ($\pi= 1/2$), ${\operatorname{Var}\mathopen{}\left(Y\right)\mathclose{}} = 1/4$, the same as ${\operatorname{Var}\mathopen{}\left(X\right)\mathclose{}}$. The shift moves both values, and the [population mean](expectation.llms.md#def-expectation), up by 3, so each [deviation from the mean](#def-deviation-pop-mean) is the same as before, as [Figure 3](#fig-variance-shift) shows for $\pi= 0.3$.
>
> > **NOTE:**
> >
> > Code: plot the mass functions of X and X + 3 with their means
> >
> > ``` python
> > import matplotlib.pyplot as plt
> >
> > prob = 0.3
> > values = [0, 1]
> > masses = [1 - prob, prob]
> > shift = 3
> >
> > fig, ax = plt.subplots(figsize=(6, 3.5), layout="constrained")
> > ax.bar(values, masses, width=0.3, color="#1f77b4", label="X")
> > ax.bar([v + shift for v in values], masses, width=0.3, color="#ff7f0e", label="X + 3")
> > ax.axvline(prob, color="#1f77b4", linestyle="--")
> > ax.axvline(prob + shift, color="#ff7f0e", linestyle="--")
> > ax.set_xlabel("value")
> > ax.set_ylabel("probability")
> > ax.legend()
> > plt.show()
> > ```
> >
> > Code: plot the mass functions of X and X + 3 with their means
> >
> > ``` downlit
> > pmfs <- dplyr::tribble(
> >   ~value, ~probability, ~`random variable`,
> >   0, 0.7, "X",
> >   1, 0.3, "X",
> >   3, 0.7, "X + 3",
> >   4, 0.3, "X + 3"
> > )
> > means <- dplyr::tribble(
> >   ~mean, ~`random variable`,
> >   0.3, "X",
> >   3.3, "X + 3"
> > )
> >
> > pmfs |>
> >   ggplot2::ggplot() +
> >   ggplot2::aes(x = value, y = probability, fill = `random variable`) +
> >   ggplot2::geom_col(width = 0.3) +
> >   ggplot2::geom_vline(
> >     data = means,
> >     mapping = ggplot2::aes(xintercept = mean, colour = `random variable`),
> >     linetype = "dashed"
> >   ) +
> >   ggplot2::theme_minimal()
> > ```
> >
> > ## Python
> >
> > [![Two pairs of probability bars on one axis. The left pair, for a Bernoulli random variable with probability 0.3 of a 1, sits at 0 (height 0.7) and 1 (height 0.3), with a dashed line at its mean, 0.3. The right pair, for the same variable plus 3, has the same heights at 3 and 4, with a dashed line at its mean, 3.3. Each bar is the same distance from its own mean in both pairs.](variance-covariance_files/figure-html/variance-shift-py-1.png)](variance-covariance_files/figure-html/variance-shift-py-1.png "Figure 3: The probability mass functions of X \sim \operatorname{Ber}(0.3) and of X + 3, with each population mean dashed. Adding 3 moves the values and the population mean together, so each deviation from the mean, and so the variance, is unchanged.")
> >
> > ## R
> >
> > [![Two pairs of probability bars on one axis. The left pair, for a Bernoulli random variable with probability 0.3 of a 1, sits at 0 (height 0.7) and 1 (height 0.3), with a dashed line at its mean, 0.3. The right pair, for the same variable plus 3, has the same heights at 3 and 4, with a dashed line at its mean, 3.3. Each bar is the same distance from its own mean in both pairs.](variance-covariance_files/figure-html/variance-shift-r-1.png)](variance-covariance_files/figure-html/variance-shift-r-1.png "Figure 3: The probability mass functions of X \sim \operatorname{Ber}(0.3) and of X + 3, with each population mean dashed. Adding 3 moves the values and the population mean together, so each deviation from the mean, and so the variance, is unchanged.")
> >
> > Figure 3: The [probability mass functions](random-variables.llms.md#def-pmf) of $X \sim \operatorname{Ber}(0.3)$ and of $X + 3$, with each [population mean](expectation.llms.md#def-expectation) dashed. Adding 3 moves the values and the population mean together, so each [deviation from the mean](#def-deviation-pop-mean), and so the [variance](#def-variance), is unchanged.

> **NOTE:**
>
> **Exercise 1 (The top and the bottom of a die)**
>
> On a standard die, two numbers on opposite faces add to 7 [\[5\]](#ref-wikipedia_dice). Roll the die, and let $X$ be the number on the top plus the number on the bottom.
>
> What is the [variance](#def-variance) of $X$?

> **NOTE:**
>
> *Solution 1*.
>
> Every roll gives $X = 7$, so the mean of $X$ is $7$. Its [deviation from the mean](#def-deviation-pop-mean) is always $0$, and so is its [square](https://morrison-lab.github.io/mds/algebra-basics.html#def-square):
>
> $$\begin{aligned}
> {\operatorname{Var}\mathopen{}\left(X\right)\mathclose{}}
> &= {\mathbb{E}\mathopen{}\left[{\mathopen{}\left(\mathbb{d}(X)\right)\mathclose{}}^{2}\right]\mathclose{}}
> && \text{(definition of variance)} \\
> &= {\mathbb{E}\mathopen{}\left[0^2\right]\mathclose{}}
> && \text{(the deviation is always } 0 \text{)} \\
> &= 0
> && \text{(mean of a constant)}
> \end{aligned}
> \tag{13}$$

> **NOTE:**
>
> **Theorem 4 (The variance of a random variable is 0 exactly when the variable equals its mean with probability 1)**
>
> Let $X$ be a [random variable](random-variables.llms.md#def-random-variable) whose [square](https://morrison-lab.github.io/mds/algebra-basics.html#def-square) has a mean ${\mathbb{E}\mathopen{}\left[X^2\right]\mathclose{}}$ that is less than $\infty$. Its [variance](#def-variance) is $0$ [exactly when](https://morrison-lab.github.io/mcs/chapters/propositional-logic.html#def-biconditional) $X$ equals its [expectation](expectation.llms.md#def-expectation) ${\mathbb{E}\mathopen{}\left[X\right]\mathclose{}}$ with [probability](probability-basics.llms.md#def-probability) $1$:
>
> $$({\operatorname{Var}\mathopen{}\left(X\right)\mathclose{}} = 0) \iff (\Pr(X = {\mathbb{E}\mathopen{}\left[X\right]\mathclose{}}) = 1)
> \tag{14}$$

> **NOTE:**
>
> *Proof*. The [variance](#def-variance) is the mean of the squared [deviation](#def-deviation-pop-mean) ${\mathopen{}\left(\mathbb{d}(X)\right)\mathclose{}}^{2}$, which is never negative. The mean of $X^2$ is less than $\infty$, so the variance is defined. So [the variance is](expectation.llms.md#thm-zero-mean) $0$ [exactly when](https://morrison-lab.github.io/mcs/chapters/propositional-logic.html#def-biconditional) the squared deviation is $0$ with [probability](probability-basics.llms.md#def-probability) $1$. The squared deviation is $0$ exactly when $X = {\mathbb{E}\mathopen{}\left[X\right]\mathclose{}}$.

> **NOTE:**
>
> **Example 6 (A coin with variance 0 lands on one side with probability 1)**
>
> A coin lands heads with [probability](probability-basics.llms.md#def-probability) $\pi$. Let $X$ be $1$ for heads and $0$ for tails, so $X \sim \operatorname{Ber}(\pi)$, as in [Example 4](#exm-variance-bernoulli). Its [variance](#def-variance) $\pi(1 - \pi)$ is $0$ only for $\pi= 0$ and $\pi= 1$. For $\pi= 1$, the mean is $1$, and the coin lands heads with probability $1$. For $\pi= 0$, the mean is $0$, and the coin lands tails with probability $1$. For any other $\pi$, the variance is positive, and the coin can land on either side. So the variance is $0$ only when $X$ equals its mean with probability $1$, as [Theorem 4](#thm-variance-zero) says.

> **NOTE:**
>
> **Definition 5 (Conditional variance)**
>
> The **conditional variance** of $Y$ given $X = x$ is the [variance](#def-variance) of $Y$ under its [conditional distribution](joint-conditional.llms.md#def-cond-distribution) given $X = x$ [\[6\]](#ref-wikipedia_conditional_variance):
>
> $${{\operatorname{Var}\mathopen{}\left(Y \mid X = x\right)\mathclose{}}} \stackrel{\text{def}}{=}{{\mathbb{E}\mathopen{}\left[{\mathopen{}\left(Y - {{\mathbb{E}\mathopen{}\left[Y \mid X = x\right]\mathclose{}}}\right)\mathclose{}}^2 \mid X = x\right]\mathclose{}}}
> \tag{15}$$
>
> Evaluating this [function](https://morrison-lab.github.io/mcs/chapters/functions.html#def-function) of $x$ at $X$ gives the [random variable](random-variables.llms.md#def-random-variable) ${{\operatorname{Var}\mathopen{}\left(Y \mid X\right)\mathclose{}}}$, just as the [conditional expectation function](conditional-expectation.llms.md#def-cond-expectation-function) at $X$ gives ${{\mathbb{E}\mathopen{}\left[Y \mid X\right]\mathclose{}}}$.

> **NOTE:**
>
> **Example 7 (Conditional variance of a binary outcome)**
>
> Let $X$ and $Y$ have the [joint PMF](joint-conditional.llms.md#def-joint-pmf) of [Exercise: Expectation of a sum, given a joint PMF](fubini-tonelli.llms.md#exr-fubini-joint-disc):
>
> $$\begin{aligned}
> {\mathbb{P}\mathopen{}\left(X=0,\, Y=0\right)\mathclose{}} &= 0.2 \\
> {\mathbb{P}\mathopen{}\left(X=0,\, Y=1\right)\mathclose{}} &= 0.3 \\
> {\mathbb{P}\mathopen{}\left(X=1,\, Y=0\right)\mathclose{}} &= 0.1 \\
> {\mathbb{P}\mathopen{}\left(X=1,\, Y=1\right)\mathclose{}} &= 0.4
> \end{aligned}
> \tag{16}$$
>
> **Given** $X=0$. $Y$ is $0$ or $1$, so its [conditional expectation](conditional-expectation.llms.md#def-cond-expectation) is the [conditional probability](joint-conditional.llms.md#def-cond-pmf) that it is $1$:
>
> $$\begin{aligned}
> &{{\mathbb{E}\mathopen{}\left[Y \mid X=0\right]\mathclose{}}}
> \\&= {{\mathbb{P}\mathopen{}\left(Y=1 \mid X=0\right)\mathclose{}}}
> && \text{(} Y \text{ is } 0 \text{ or } 1 \text{)}
> \\&= \frac{0.3}{0.2 + 0.3}
> && \text{(}\href{#eq-exm-cond-variance-pmf}{\text{Equation~16}}\text{)}
> \\&= 0.6
> && \text{(divide)}
> \end{aligned}
> \tag{17}$$
>
> [Definition 5](#def-cond-variance) then gives the [conditional variance](#def-cond-variance):
>
> $$\begin{aligned}
> &{{\operatorname{Var}\mathopen{}\left(Y \mid X=0\right)\mathclose{}}}
> \\&= (0 - 0.6)^2 \cdot 0.4 + (1 - 0.6)^2 \cdot 0.6
> && \text{(}\href{#eq-cond-variance}{\text{Equation~15}}\text{)}
> \\&= 0.144 + 0.096
> && \text{(multiply)}
> \\&= 0.24
> && \text{(add)}
> \end{aligned}
> \tag{18}$$
>
> **Given** $X=1$. The conditional expectation is larger:
>
> $$\begin{aligned}
> &{{\mathbb{E}\mathopen{}\left[Y \mid X=1\right]\mathclose{}}}
> \\&= \frac{0.4}{0.1 + 0.4}
> && \text{(}\href{#eq-exm-cond-variance-pmf}{\text{Equation~16}}\text{)}
> \\&= 0.8
> && \text{(divide)}
> \end{aligned}
> \tag{19}$$
>
> The conditional variance is smaller:
>
> $$\begin{aligned}
> &{{\operatorname{Var}\mathopen{}\left(Y \mid X=1\right)\mathclose{}}}
> \\&= (0 - 0.8)^2 \cdot 0.2 + (1 - 0.8)^2 \cdot 0.8
> && \text{(}\href{#eq-cond-variance}{\text{Equation~15}}\text{)}
> \\&= 0.128 + 0.032
> && \text{(multiply)}
> \\&= 0.16
> && \text{(add)}
> \end{aligned}
> \tag{20}$$

> **NOTE:**
>
> **Definition 6 (Homoskedasticity)**
>
> A [random variable](random-variables.llms.md#def-random-variable) $Y$ is **homoskedastic** with respect to a random variable or [random vector](random-vectors.llms.md#def-random-vector) $X$ if the [conditional variance](#def-cond-variance) of $Y$ given $X = x$ is the same number $\sigma^2$ [for all](https://morrison-lab.github.io/mcs/chapters/predicates-quantifiers.html#def-universal-quantifier) values $x$ [\[7\]](#ref-wiktionary_homoskedasticity), [\[8\]](#ref-wikipedia_homoskedasticity):
>
> $${{\operatorname{Var}\mathopen{}\left(Y \mid X = x\right)\mathclose{}}} = \sigma^2
> \tag{21}$$

> **NOTE:**
>
> **Example 8 (A homoskedastic total)**
>
> Flip two fair coins. Let $X_1$ be $1$ if the first coin lands heads and $0$ otherwise, and let $Y$ be the total number of heads.
>
> - Given $X_1 = 0$, $Y$ is $0$ or $1$ with [probability](probability-basics.llms.md#def-probability) $1/2$ each, so ${{\mathbb{E}\mathopen{}\left[Y \mid X_1 = 0\right]\mathclose{}}} = 1/2$.
> - Given $X_1 = 1$, $Y$ is $1$ or $2$ with probability $1/2$ each, so ${{\mathbb{E}\mathopen{}\left[Y \mid X_1 = 1\right]\mathclose{}}} = 3/2$.
>
> In both cases, $Y$ is always $1/2$ away from its [conditional expectation](conditional-expectation.llms.md#def-cond-expectation). Its [conditional variance](#def-cond-variance) is therefore the same in both cases:
>
> $$\begin{aligned}
> {{\operatorname{Var}\mathopen{}\left(Y \mid X_1 = 0\right)\mathclose{}}} &= {\mathopen{}\left(\tfrac{1}{2}\right)\mathclose{}}^{2} \\
> &= \tfrac{1}{4} \\
> {{\operatorname{Var}\mathopen{}\left(Y \mid X_1 = 1\right)\mathclose{}}} &= {\mathopen{}\left(\tfrac{1}{2}\right)\mathclose{}}^{2} \\
> &= \tfrac{1}{4}
> \end{aligned}
> \tag{22}$$
>
> So $Y$ is [homoskedastic](#def-homosked) with respect to $X_1$, with $\sigma^2= 1/4$.

> **NOTE:**
>
> **Definition 7 (Heteroskedasticity)** A [random variable](random-variables.llms.md#def-random-variable) $Y$ is **heteroskedastic** with respect to $X$ if it is not [homoskedastic](#def-homosked) with respect to $X$: that is, if the [conditional variance](#def-cond-variance) differs between some two values $x$ and $x'$ of $X$:
>
> $${{\operatorname{Var}\mathopen{}\left(Y \mid X = x\right)\mathclose{}}} \ne {{\operatorname{Var}\mathopen{}\left(Y \mid X = x'\right)\mathclose{}}}.
> \tag{23}$$

> **NOTE:**
>
> **Example 9 (A heteroskedastic binary outcome)**
>
> In [Example 7](#exm-cond-variance), the [conditional variance](#def-cond-variance) of $Y$ changes with the value of $X$:
>
> $$\begin{aligned}
> {{\operatorname{Var}\mathopen{}\left(Y \mid X = 0\right)\mathclose{}}} &= 0.24 \\
> {{\operatorname{Var}\mathopen{}\left(Y \mid X = 1\right)\mathclose{}}} &= 0.16
> \end{aligned}
> \tag{24}$$
>
> So $Y$ is [heteroskedastic](#def-heterosked) with respect to $X$.
>
> Now let $Y$ be any [random variable](random-variables.llms.md#def-random-variable) that is always $0$ or $1$. Let $\pi(x) \stackrel{\text{def}}{=}{{\Pr\mathopen{}\left(Y = 1 \mid X = x\right)\mathclose{}}}$ be its [conditional probability](probability-basics.llms.md#def-conditional-prob) of being $1$. Its conditional variance is that of a [Bernoulli](random-variables.llms.md#def-bernoulli) variable:
>
> $${{\operatorname{Var}\mathopen{}\left(Y \mid X = x\right)\mathclose{}}} = \pi(x) \cdot\mathopen{}\left(1 - \pi(x)\right)\mathclose{}
> \tag{25}$$
>
> The right side is the same for two values of $x$ only if their two [probabilities](probability-basics.llms.md#def-probability) are equal or add up to $1$. If some two values of $x$ do neither, then $Y$ is heteroskedastic with respect to $X$.

> **NOTE:**
>
> **Theorem 5 (Law of total variance (conditional variance formula, Eve’s law, variance decomposition formula))**
>
> Let $X$ and $Y$ be [jointly distributed random variables](joint-conditional.llms.md#def-jointly-distributed). Each is [discrete](random-variables.llms.md#def-discrete-rv) or [continuous](random-variables.llms.md#def-continuous-rv). Let ${\mathbb{p}\mathopen{}\left(X=x,\, Y=y\right)\mathclose{}}$ be their [joint PMF](joint-conditional.llms.md#def-joint-pmf), [joint density](joint-conditional.llms.md#def-joint-pdf), or [joint density-mass function](joint-conditional.llms.md#def-joint-density-mass). Let the [mean](expectation.llms.md#def-expectation) of $Y^2$ be less than infinity. Then the [variance](#def-variance) ${\operatorname{Var}\mathopen{}\left(Y\right)\mathclose{}}$ is the mean of the [conditional variance](#def-cond-variance) ${{\operatorname{Var}\mathopen{}\left(Y \mid X\right)\mathclose{}}}$, plus the variance of the [conditional expectation](conditional-expectation.llms.md#def-cond-expectation-rv) ${{\mathbb{E}\mathopen{}\left[Y \mid X\right]\mathclose{}}}$:
>
> $${\operatorname{Var}\mathopen{}\left(Y\right)\mathclose{}} = {\mathbb{E}\mathopen{}\left[{{\operatorname{Var}\mathopen{}\left(Y \mid X\right)\mathclose{}}}\right]\mathclose{}} + {\operatorname{Var}\mathopen{}\left({{\mathbb{E}\mathopen{}\left[Y \mid X\right]\mathclose{}}}\right)\mathclose{}}
> \tag{26}$$

> **NOTE:**
>
> *Proof*. Since $\mathopen{}\left|Y\right|\mathclose{} \le 1 + Y^2$, the [mean](expectation.llms.md#def-expectation) of $\mathopen{}\left|Y\right|\mathclose{}$ is less than infinity.
>
> **The [conditional variance](#def-cond-variance).** The [conditional distribution](joint-conditional.llms.md#def-cond-distribution) of $Y$ given $X=x$ is a [distribution](random-variables.llms.md#def-distribution), so [Theorem 2](#thm-variance) holds for the [conditional variance](#def-cond-variance) too:
>
> $${{\operatorname{Var}\mathopen{}\left(Y \mid X\right)\mathclose{}}} = {{\mathbb{E}\mathopen{}\left[Y^2 \mid X\right]\mathclose{}}} - {\mathopen{}\left({{\mathbb{E}\mathopen{}\left[Y \mid X\right]\mathclose{}}}\right)\mathclose{}}^{2}
> \tag{27}$$
>
> The left side is at least $0$, so ${\mathopen{}\left({{\mathbb{E}\mathopen{}\left[Y \mid X\right]\mathclose{}}}\right)\mathclose{}}^{2}$ on the right is at most ${{\mathbb{E}\mathopen{}\left[Y^2 \mid X\right]\mathclose{}}}$. By [Corollary: The law of iterated expectations holds for a function of](fubini-tonelli.llms.md#cor-lie-function) $X$ and $Y$ with $h(x, y) = y^2$, the mean of ${{\mathbb{E}\mathopen{}\left[Y^2 \mid X\right]\mathclose{}}}$ is ${\mathbb{E}\mathopen{}\left[Y^2\right]\mathclose{}}$. So both [terms](https://morrison-lab.github.io/mds/algebra-sums.html#def-term) on the right of [Equation 27](#eq-cond-variance-simplified) have a mean that is less than infinity.
>
> **The first term of the law:**
>
> $$\begin{aligned}
> &{\mathbb{E}\mathopen{}\left[{{\operatorname{Var}\mathopen{}\left(Y \mid X\right)\mathclose{}}}\right]\mathclose{}}
> \\&= {\mathbb{E}\mathopen{}\left[{{\mathbb{E}\mathopen{}\left[Y^2 \mid X\right]\mathclose{}}}\right]\mathclose{}} - {\mathbb{E}\mathopen{}\left[{\mathopen{}\left({{\mathbb{E}\mathopen{}\left[Y \mid X\right]\mathclose{}}}\right)\mathclose{}}^{2}\right]\mathclose{}}
> && \text{(}\href{#eq-cond-variance-simplified}{\text{Equation~27}}\text{, linearity)}
> \\&= {\mathbb{E}\mathopen{}\left[Y^2\right]\mathclose{}} - {\mathbb{E}\mathopen{}\left[{\mathopen{}\left({{\mathbb{E}\mathopen{}\left[Y \mid X\right]\mathclose{}}}\right)\mathclose{}}^{2}\right]\mathclose{}}
> && \text{(iterated expectations)}
> \end{aligned}
> \tag{28}$$
>
> **The second term of the law:**
>
> $$\begin{aligned}
> &{\operatorname{Var}\mathopen{}\left({{\mathbb{E}\mathopen{}\left[Y \mid X\right]\mathclose{}}}\right)\mathclose{}}
> \\&= {\mathbb{E}\mathopen{}\left[{\mathopen{}\left({{\mathbb{E}\mathopen{}\left[Y \mid X\right]\mathclose{}}}\right)\mathclose{}}^{2}\right]\mathclose{}} - {\mathopen{}\left({\mathbb{E}\mathopen{}\left[{{\mathbb{E}\mathopen{}\left[Y \mid X\right]\mathclose{}}}\right]\mathclose{}}\right)\mathclose{}}^{2}
> && \text{(}\href{#thm-variance}{\text{Theorem~2}}\text{)}
> \\&= {\mathbb{E}\mathopen{}\left[{\mathopen{}\left({{\mathbb{E}\mathopen{}\left[Y \mid X\right]\mathclose{}}}\right)\mathclose{}}^{2}\right]\mathclose{}} - {\mathopen{}\left({\mathbb{E}\mathopen{}\left[Y\right]\mathclose{}}\right)\mathclose{}}^{2}
> && \text{(iterated expectations)}
> \end{aligned}
> \tag{29}$$
>
> **Both terms together:**
>
> $$\begin{aligned}
> &{\mathbb{E}\mathopen{}\left[{{\operatorname{Var}\mathopen{}\left(Y \mid X\right)\mathclose{}}}\right]\mathclose{}} + {\operatorname{Var}\mathopen{}\left({{\mathbb{E}\mathopen{}\left[Y \mid X\right]\mathclose{}}}\right)\mathclose{}}
> \\&= {\mathbb{E}\mathopen{}\left[Y^2\right]\mathclose{}} - {\mathopen{}\left({\mathbb{E}\mathopen{}\left[Y\right]\mathclose{}}\right)\mathclose{}}^{2}
> && \text{(add }\href{#eq-total-variance-within}{\text{Equation~28}}\text{ and }\href{#eq-total-variance-between}{\text{Equation~29}}\text{)}
> \\&= {\operatorname{Var}\mathopen{}\left(Y\right)\mathclose{}}
> && \text{(}\href{#thm-variance}{\text{Theorem~2}}\text{)}
> \end{aligned}
> \tag{30}$$

> **NOTE:**
>
> **Example 10 (Decomposing the variance of a binary outcome)**
>
> In [Example 7](#exm-cond-variance), $X$ is $0$ or $1$ with [probability](probability-basics.llms.md#def-probability) $0.5$ each. The [law of iterated expectations](fubini-tonelli.llms.md#thm-lie) gives the [mean](expectation.llms.md#def-expectation) of $Y$:
>
> $$\begin{aligned}
> &{\mathbb{E}\mathopen{}\left[Y\right]\mathclose{}}
> \\&= 0.6 \cdot 0.5 + 0.8 \cdot 0.5
> && \text{(mean of the conditional means)}
> \\&= 0.7
> && \text{(multiply and add)}
> \end{aligned}
> \tag{31}$$
>
> The mean of the [conditional variances](#def-cond-variance) is:
>
> $$\begin{aligned}
> &{\mathbb{E}\mathopen{}\left[{{\operatorname{Var}\mathopen{}\left(Y \mid X\right)\mathclose{}}}\right]\mathclose{}}
> \\&= 0.24 \cdot 0.5 + 0.16 \cdot 0.5
> && \text{(LOTUS)}
> \\&= 0.20
> && \text{(multiply and add)}
> \end{aligned}
> \tag{32}$$
>
> The [variance](#def-variance) of the [conditional expectations](conditional-expectation.llms.md#def-cond-expectation) is:
>
> $$\begin{aligned}
> &{\operatorname{Var}\mathopen{}\left({{\mathbb{E}\mathopen{}\left[Y \mid X\right]\mathclose{}}}\right)\mathclose{}}
> \\&= (0.6 - 0.7)^2 \cdot 0.5 + (0.8 - 0.7)^2 \cdot 0.5
> && \text{(LOTUS)}
> \\&= 0.01
> && \text{(multiply and add)}
> \end{aligned}
> \tag{33}$$
>
> [Theorem 5](#thm-total-variance) adds the two:
>
> $$\begin{aligned}
> &{\operatorname{Var}\mathopen{}\left(Y\right)\mathclose{}}
> \\&= 0.20 + 0.01
> && \text{(}\href{#eq-total-variance}{\text{Equation~26}}\text{)}
> \\&= 0.21
> && \text{(add)}
> \end{aligned}
> \tag{34}$$
>
> As a check, $Y$ is [Bernoulli](random-variables.llms.md#def-bernoulli) with success probability $0.7$, and [Example 4](#exm-variance-bernoulli) gives the same variance, $0.7 \cdot 0.3 = 0.21$.

> **NOTE:**
>
> **Example 11 (The variance of fuel economy, within and between cylinder counts)** Pick one of the models of the Auto data from the [car model](probability-basics.llms.md#exm-random-experiment) example [at random](probability-basics.llms.md#def-random-choice). Let $X$ be its number of cylinders, and let $Y$ be its fuel economy in miles per gallon. Each model has the same [probability](probability-basics.llms.md#def-probability), so the [conditional expectation](conditional-expectation.llms.md#def-cond-expectation) and the [conditional variance](#def-cond-variance) of $Y$ given $X = x$ are the [mean](https://morrison-lab.github.io/lads/linear-algebra-vectors.html#def-mean) and the [variance](#def-variance) among the models with $x$ cylinders. The code computes both, and then the two terms of [Theorem 5](#thm-total-variance):
>
> ## Python
>
> Show code
>
> ``` python
> import pandas as pd
>
> auto = pd.read_csv("data/auto.csv")
> groups = auto.groupby("cylinders")["mpg"]
> by_count = pd.DataFrame({
>     "probability": groups.size() / len(auto),
>     "mean": groups.mean(),
>     "variance": groups.var(ddof=0),
> })
> print(by_count.round(3).to_string())
> #>            probability    mean  variance
> #> cylinders                               
> #> 3                0.010  20.550     4.932
> #> 4                0.508  29.284    31.994
> #> 5                0.008  27.367    45.136
> #> 6                0.212  19.973    14.483
> #> 8                0.263  14.963     7.966
>
> weight = by_count["probability"]
> overall_mean = auto["mpg"].mean()
> squared_gap = (by_count["mean"] - overall_mean) ** 2
> within = (weight * by_count["variance"]).sum()
> between = (weight * squared_gap).sum()
> total = auto["mpg"].var(ddof=0)
> print(f"mean of the variances: {within:.1f}")
> #> mean of the variances: 21.8
> print(f"variance of the means: {between:.1f}")
> #> variance of the means: 39.0
> print(f"variance of mpg:       {total:.1f}")
> #> variance of mpg:       60.8
> ```
>
> ## R
>
> Show code
>
> ``` downlit
> auto <- readr::read_csv("data/auto.csv", show_col_types = FALSE)
> by_count <- auto |>
>   dplyr::summarize(
>     models = dplyr::n(),
>     variance = mean((mpg - mean(mpg))^2),
>     mean = mean(mpg),
>     .by = cylinders
>   ) |>
>   dplyr::mutate(probability = models / sum(models)) |>
>   dplyr::arrange(cylinders)
> by_count
> ```
>
> Show code
>
> ``` downlit
>
> overall_mean <- mean(auto$mpg)
> terms <- by_count |>
>   dplyr::summarize(
>     within = sum(probability * variance),
>     between = sum(probability * (mean - overall_mean)^2)
>   ) |>
>   dplyr::mutate(total = mean((auto$mpg - overall_mean)^2))
> terms
> ```
>
> In squared miles per gallon,
>
> $$\begin{aligned}
> {\operatorname{Var}\mathopen{}\left(Y\right)\mathclose{}}
> &= {\mathbb{E}\mathopen{}\left[{{\operatorname{Var}\mathopen{}\left(Y \mid X\right)\mathclose{}}}\right]\mathclose{}} + {\operatorname{Var}\mathopen{}\left({{\mathbb{E}\mathopen{}\left[Y \mid X\right]\mathclose{}}}\right)\mathclose{}}
> \\ &\approx 21.8 + 39.0.
> \end{aligned}
> \tag{35}$$
>
> The two terms add to 60.8, the variance that the code computes from all the models at once. The second term is 64% of the variance: that share is between models with different cylinder counts, and the rest is among models with the same count. [Figure 4](#fig-total-variance-auto) shows both. The [conditional means](conditional-expectation.llms.md#def-cond-expectation) are far from the overall mean, and the models of one count spread around their own mean.
>
> > **NOTE:**
> >
> > Show code
> >
> > ``` python
> > import matplotlib.pyplot as plt
> > import numpy as np
> >
> > generator = np.random.default_rng(1)
> > models = len(auto)
> > jitter = generator.uniform(-0.2, 0.2, size=models)
> > fig, ax = plt.subplots(figsize=(6, 3.8), layout="constrained")
> > dots = ax.scatter(
> >     auto["cylinders"] + jitter, auto["mpg"],
> >     s=10, color="#56B4E9", alpha=0.6, label="car model",
> > )
> > diamonds = ax.scatter(
> >     by_count.index, by_count["mean"],
> >     s=60, marker="D", color="#D55E00", label="mean of its count",
> > )
> > mean_line = ax.axhline(
> >     overall_mean,
> >     color="black", linestyle="dashed", label="overall mean",
> > )
> > ax.set_xlabel("number of cylinders")
> > ax.set_ylabel("miles per gallon")
> > legend = fig.legend(loc="outside lower center", ncols=3)
> > plt.show()
> > ```
> >
> > Show code
> >
> > ``` downlit
> > set.seed(1)
> > dots <- auto |>
> >   dplyr::select(cylinders, mpg) |>
> >   dplyr::mutate(kind = "car model")
> > diamonds <- by_count |>
> >   dplyr::select(cylinders, mpg = mean) |>
> >   dplyr::mutate(kind = "mean of its count")
> > mean_line <- tibble::tibble(
> >   mpg = overall_mean,
> >   kind = "overall mean"
> > )
> > kinds <- c("car model", "mean of its count", "overall mean")
> > colors <- c("#56B4E9", "#D55E00", "black") |>
> >   purrr::set_names(kinds)
> > count_label <- "number of cylinders"
> > economy_label <- "miles per gallon"
> >
> > dots |>
> >   ggplot2::ggplot() +
> >   ggplot2::aes(
> >     x = cylinders,
> >     y = mpg,
> >     color = kind
> >   ) +
> >   ggplot2::geom_jitter(
> >     width = 0.2,
> >     height = 0,
> >     size = 1,
> >     alpha = 0.6
> >   ) +
> >   ggplot2::geom_point(
> >     data = diamonds,
> >     shape = 18,
> >     size = 4
> >   ) +
> >   ggplot2::geom_hline(
> >     data = mean_line,
> >     ggplot2::aes(
> >       yintercept = mpg,
> >       color = kind
> >     ),
> >     linetype = "dashed"
> >   ) +
> >   ggplot2::scale_color_manual(
> >     name = NULL,
> >     values = colors
> >   ) +
> >   ggplot2::xlab(count_label) +
> >   ggplot2::ylab(economy_label) +
> >   ggplot2::theme_minimal() +
> >   ggplot2::theme(legend.position = "bottom")
> > ```
> >
> > ## Python
> >
> > [![Fuel economy against the number of cylinders, one dot per car model. Diamonds mark the mean of each count: about 21 at 3 cylinders, 29 at 4, 27 at 5, 20 at 6, and 15 at 8. A dashed line marks the overall mean, about 23. The dots at 4 cylinders spread the widest, from 18 to 47.](variance-covariance_files/figure-html/total-variance-auto-py-1.png)](variance-covariance_files/figure-html/total-variance-auto-py-1.png "Figure 4: The fuel economy of the car models of the Auto data, by number of cylinders. The dots are moved sideways by random amounts so that fewer of them overlap.")
> >
> > ## R
> >
> > [![Fuel economy against the number of cylinders, one dot per car model. Diamonds mark the mean of each count: about 21 at 3 cylinders, 29 at 4, 27 at 5, 20 at 6, and 15 at 8. A dashed line marks the overall mean, about 23. The dots at 4 cylinders spread the widest, from 18 to 47.](variance-covariance_files/figure-html/total-variance-auto-r-3.png)](variance-covariance_files/figure-html/total-variance-auto-r-3.png "Figure 4: The fuel economy of the car models of the Auto data, by number of cylinders. The dots are moved sideways by random amounts so that fewer of them overlap.")
> >
> > Figure 4: The fuel economy of the car models of the Auto data, by number of cylinders. The dots are moved sideways by [random](probability-basics.llms.md#def-random-choice) amounts so that fewer of them overlap.

> **NOTE:**
>
> *Remark 1* (Conditional and marginal noise).
>
> For a [random variable](random-variables.llms.md#def-random-variable) $Y$ and a [covariate](https://morrison-lab.github.io/sds/model-validation.html#def-covariate) $X$, “[noise](https://morrison-lab.github.io/sds/model-validation.html#def-noise)” can name either of two [deviations](#def-deviation) of $Y$:
>
> - **[Marginal](joint-conditional.llms.md#def-marginal) noise:** the [deviation from the mean](#def-deviation-pop-mean) $Y - {\mathbb{E}\mathopen{}\left[Y\right]\mathclose{}}$, measured from ${\mathbb{E}\mathopen{}\left[Y\right]\mathclose{}}$, which [averages](expectation.llms.md#def-expectation) over every value of $X$.
> - **[Conditional](conditional-expectation.llms.md#def-cond-expectation) noise:** the deviation $Y - {{\mathbb{E}\mathopen{}\left[Y \mid X\right]\mathclose{}}}$, measured from the [conditional expectation](conditional-expectation.llms.md#def-cond-expectation) of $Y$ given $X$. The [statistics notes](https://morrison-lab.github.io/sds/model-validation.html#def-noise) use “noise” for this deviation.
>
> The two deviations differ by ${{\mathbb{E}\mathopen{}\left[Y \mid X\right]\mathclose{}}} - {\mathbb{E}\mathopen{}\left[Y\right]\mathclose{}}$, the part of the deviation of $Y$ that varies with $X$. Both have [expectation](expectation.llms.md#def-expectation) zero, by the [law of iterated expectations](fubini-tonelli.llms.md#thm-lie). Their [variances](#def-variance) differ. The marginal noise has variance ${\operatorname{Var}\mathopen{}\left(Y\right)\mathclose{}}$. The conditional noise has variance ${\mathbb{E}\mathopen{}\left[{{\operatorname{Var}\mathopen{}\left(Y \mid X\right)\mathclose{}}}\right]\mathclose{}}$, as [Corollary: The law of iterated expectations holds for a function of](fubini-tonelli.llms.md#cor-lie-function) $X$ and $Y$ gives with $h(X, Y) = {\mathopen{}\left(Y - {{\mathbb{E}\mathopen{}\left[Y \mid X\right]\mathclose{}}}\right)\mathclose{}}^2$. The two variances differ by ${\operatorname{Var}\mathopen{}\left({{\mathbb{E}\mathopen{}\left[Y \mid X\right]\mathclose{}}}\right)\mathclose{}}$, as [Theorem 5](#thm-total-variance) says. In [Example 10](#exm-total-variance), those variances are $0.21$ and $0.20$.

> **NOTE:**
>
> *Remark 2* (Noise given the covariate and given an observed value of it).
>
> Let $\varepsilon= Y - {{\mathbb{E}\mathopen{}\left[Y \mid X\right]\mathclose{}}}$ denote the [conditional](conditional-expectation.llms.md#def-cond-expectation) [noise](https://morrison-lab.github.io/sds/model-validation.html#def-noise) of [Remark 1](#rem-conditional-marginal-noise). It can be conditioned on $X$ in two ways, as a [conditional expectation](conditional-expectation.llms.md#def-cond-expectation) can:
>
> - **Given the [random variable](random-variables.llms.md#def-random-variable)** $X$: $\varepsilon$ is measured from the [conditional expectation function](conditional-expectation.llms.md#def-cond-expectation-function) evaluated at $X$. Its conditional expectation given $X$ is the random variable ${{\mathbb{E}\mathopen{}\left[Y \mid X\right]\mathclose{}}} - {{\mathbb{E}\mathopen{}\left[Y \mid X\right]\mathclose{}}}$, which is $0$ for every value of $X$, by [linearity of conditional expectation](conditional-expectation.llms.md#thm-cond-linearity) and the [pull-out property](conditional-expectation.llms.md#thm-cond-pull-out). Its [conditional variance](#def-cond-variance) given $X$ is ${{\operatorname{Var}\mathopen{}\left(Y \mid X\right)\mathclose{}}}$, which is also a random variable.
> - **Given an [observed value](random-variables.llms.md#def-realization)** $x$ of $X$: $\varepsilon$ is $Y - {{\mathbb{E}\mathopen{}\left[Y \mid X = x\right]\mathclose{}}}$, measured from the number ${{\mathbb{E}\mathopen{}\left[Y \mid X = x\right]\mathclose{}}}$. Given $X = x$, its [expectation](expectation.llms.md#def-expectation) is the number $0$, and its [variance](#def-variance) is the number ${{\operatorname{Var}\mathopen{}\left(Y \mid X = x\right)\mathclose{}}}$.
>
> The first version is the one that [averages](expectation.llms.md#def-expectation) over $X$. The variance of $\varepsilon$ is ${\operatorname{Var}\mathopen{}\left(\varepsilon\right)\mathclose{}}$, taken over $X$ as well as $Y$. As [Remark 1](#rem-conditional-marginal-noise) shows, it is ${\mathbb{E}\mathopen{}\left[{{\operatorname{Var}\mathopen{}\left(Y \mid X\right)\mathclose{}}}\right]\mathclose{}}$, the [expectation of](expectation.llms.md#def-expectation) the random variable ${{\operatorname{Var}\mathopen{}\left(Y \mid X\right)\mathclose{}}}$. The second version describes the noise of one [observation](https://morrison-lab.github.io/sds/exploratory-descriptive.html#def-observation) whose value of $X$ is known. When $Y$ is [heteroskedastic](#def-heterosked) with respect to $X$, ${{\operatorname{Var}\mathopen{}\left(Y \mid X = x\right)\mathclose{}}}$ differs between values of $x$, so that noise has a different variance for different observed values of $X$.

> **NOTE:**
>
> **Definition 8 (Precision)** The **precision** of a [random variable](random-variables.llms.md#def-random-variable) $X$, written $\kappa(X)$, $\kappa_X$, or $\kappa$ for short, is the inverse of that random variable’s [variance](#def-variance) (for ${\operatorname{Var}\mathopen{}\left(X\right)\mathclose{}} > 0$); that is:
>
> $$\kappa(X) \stackrel{\text{def}}{=}{\mathopen{}\left({\operatorname{Var}\mathopen{}\left(X\right)\mathclose{}}\right)\mathclose{}}^{-1}$$

> **NOTE:**
>
> **Definition 9 (Standard deviation)** The **standard deviation** of a [random variable](random-variables.llms.md#def-random-variable) $X$ is the [square root](https://morrison-lab.github.io/mds/algebra-basics.html#def-square-root) of the [variance](#def-variance) of $X$:
>
> $${\operatorname{SD}\mathopen{}\left(X\right)\mathclose{}} \stackrel{\text{def}}{=}\sqrt{{\operatorname{Var}\mathopen{}\left(X\right)\mathclose{}}}$$

> **NOTE:**
>
> *Remark*. The [standard deviation](#def-sd) is on the same scale as $X$ itself (unlike the [variance](#def-variance), which is on the scale of $X$’s square), which is why it is often the preferred measure of spread when reporting [results](https://morrison-lab.github.io/mcs/chapters/direct-proof.html#def-result).

> **NOTE:**
>
> **Example 12 (Precision and standard deviation of a fair coin flip)** In [Example 4](#exm-variance-bernoulli), a fair coin flip has ${\operatorname{Var}\mathopen{}\left(X\right)\mathclose{}} = 1/4$, so its [precision](#def-precision) is
>
> $$\begin{aligned}
> \kappa(X) &= 1 / (1/4) \\
> &= 4
> \end{aligned}$$
>
> and its [standard deviation](#def-sd) is
>
> $$\begin{aligned}
> {\operatorname{SD}\mathopen{}\left(X\right)\mathclose{}} &= \sqrt{1/4} \\
> &= 1/2.
> \end{aligned}$$

> **NOTE:**
>
> **Lemma 1 (The second moment is the variance plus the squared mean)**
>
> For any [random variable](random-variables.llms.md#def-random-variable) $Z$ whose [square](https://morrison-lab.github.io/mds/algebra-basics.html#def-square) has an [expectation](expectation.llms.md#def-expectation) ${\mathbb{E}\mathopen{}\left[Z^2\right]\mathclose{}}$ less than $\infty$, that expectation is the [variance](#def-variance) of $Z$ plus the square of the mean ${\mathbb{E}\mathopen{}\left[Z\right]\mathclose{}}$:
>
> $${\mathbb{E}\mathopen{}\left[Z^2\right]\mathclose{}} = {\operatorname{Var}\mathopen{}\left(Z\right)\mathclose{}} + {\mathopen{}\left({\mathbb{E}\mathopen{}\left[Z\right]\mathclose{}}\right)\mathclose{}}^{2}
> \tag{36}$$

> **NOTE:**
>
> *Proof*. Add ${\mathopen{}\left({\mathbb{E}\mathopen{}\left[Z\right]\mathclose{}}\right)\mathclose{}}^{2}$ to both sides of the [simplified expression for variance](#thm-variance), ${\operatorname{Var}\mathopen{}\left(Z\right)\mathclose{}} = {\mathbb{E}\mathopen{}\left[Z^2\right]\mathclose{}} - {\mathopen{}\left({\mathbb{E}\mathopen{}\left[Z\right]\mathclose{}}\right)\mathclose{}}^{2}$.

> **NOTE:**
>
> **Example 13 (The second moment of a Bernoulli random variable)** Let $Z$ be a [Bernoulli](random-variables.llms.md#def-bernoulli) [random variable](random-variables.llms.md#def-random-variable) with success [probability](probability-basics.llms.md#def-probability) $\pi$, so $Z \sim \operatorname{Ber}(\pi)$. Then ${\mathbb{E}\mathopen{}\left[Z^2\right]\mathclose{}} = \pi$ directly, because $Z^2 = Z$ when $Z$ is $0$ or $1$. The [lemma](#lem-second-moment-variance) gives the same value from the [mean](expectation.llms.md#def-expectation) and the [variance](#def-variance):
>
> $$\begin{aligned}
> {\operatorname{Var}\mathopen{}\left(Z\right)\mathclose{}} + {\mathopen{}\left({\mathbb{E}\mathopen{}\left[Z\right]\mathclose{}}\right)\mathclose{}}^{2}
> &= \pi(1 - \pi) + {\mathopen{}\left(\pi\right)\mathclose{}}^{2}
> && \text{(Bernoulli variance and mean)} \\
> &= \pi
> && \text{(expand and combine like terms)}
> \end{aligned}$$

> **NOTE:**
>
> 5MinuteAI explains [variance](https://www.youtube.com/watch?v=5CT1DXPp2HY) in five minutes, following the University of Washington’s CSE 312 [\[9\]](#ref-fiveminuteai_probstat).

# Definitions on this page

- [Definition 1 (Discrepancy)](#def-discrepancy)
- [Definition 2 (Deviation)](#def-deviation)
- [Definition 3 (Deviation from a population or subpopulation mean)](#def-deviation-pop-mean)
- [Definition 4 (Variance)](#def-variance)
- [Definition 5 (Conditional variance)](#def-cond-variance)
- [Definition 6 (Homoskedasticity)](#def-homosked)
- [Definition 7 (Heteroskedasticity)](#def-heterosked)
- [Definition 8 (Precision)](#def-precision)
- [Definition 9 (Standard deviation)](#def-sd)

# References

\[1\]

Wiktionary contributors, “Discrepancy — Wiktionary, the free dictionary.” 2026. Available: <https://en.wiktionary.org/wiki/discrepancy>

\[2\]

Wiktionary contributors, “Deviation — Wiktionary, the free dictionary.” 2026. Available: <https://en.wiktionary.org/wiki/deviation>

\[3\]

Wikipedia contributors, “Errors and residuals — Wikipedia, the free encyclopedia.” 2026. Available: <https://en.wikipedia.org/wiki/Errors_and_residuals>

\[4\]

Wikipedia contributors, “Variance — Wikipedia, the free encyclopedia.” 2026. Available: <https://en.wikipedia.org/wiki/Variance>

\[5\]

Wikipedia contributors, “Dice — Wikipedia, the free encyclopedia.” 2027. Available: <https://en.wikipedia.org/wiki/Dice>

\[6\]

Wikipedia contributors, “Conditional variance — Wikipedia, the free encyclopedia.” 2026. Available: <https://en.wikipedia.org/wiki/Conditional_variance>

\[7\]

Wiktionary contributors, “Homoskedasticity — Wiktionary, the free dictionary.” 2026. Available: <https://en.wiktionary.org/wiki/homoskedasticity>

\[8\]

Wikipedia contributors, “Homoscedasticity and heteroscedasticity — Wikipedia, the free encyclopedia.” 2026. Available: <https://en.wikipedia.org/wiki/Homoscedasticity_and_heteroscedasticity>

\[9\]

5MinuteAI, “Probability & statistics.” Video playlist on YouTube. Accessed: Oct. 12, 2026. \[Online\]. Available: <https://www.youtube.com/playlist?list=PLeB45KifGiuHesi4PALNZSYZFhViVGQJK>

Back to top
