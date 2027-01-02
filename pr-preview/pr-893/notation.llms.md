# Notation

Code

Published

Last modified: 2027-01-01 21:26:18 (PST)

This page follows the notation used throughout the [Morrison Lab’s course materials](https://morrison-lab.github.io/rme/), summarized here.

- **Random variables** are denoted with uppercase letters ($X$, $Y$, $Z$), and their realized (observed) values with the matching lowercase letters ($x$, $y$, $z$).
- **Probability** is denoted $\Pr()$ or $\mathbb{P}()$ for the probability of an event, or for a probability mass function (PMF), and $\mathbb{p}()$ for a density.
- **Shorthand for a [mass function](random-variables.llms.md#def-pmf) or density evaluated at a [realization](random-variables.llms.md#def-realization):** we write $\mathbb{P}(y) \stackrel{\text{def}}{=}\mathbb{P}(Y = y)$ for a probability mass function, and $\mathbb{p}(y)$ for the density of $Y$ evaluated at $y$. The lowercase letter in the parentheses names the random variable, so $\mathbb{P}(y)$ is the probability mass function of $Y$, not of any other random variable.
- **Expectation** is denoted ${\mathbb{E}\mathopen{}\left[\cdot\right]\mathclose{}}$, with square brackets.
- **Independence** is denoted $\perp\!\!\!\perp$ (read “$X \perp\!\!\!\perp Y$” as “$X$ is independent of $Y$”).
- **Complements** of events are denoted $\neg A$ (“not $A$”).
- We write $\stackrel{\text{def}}{=}$ for an equality that holds **by definition**, to distinguish it from an equality that follows from other facts.
- Other sources often use other symbols for these. The [notation choices page](https://morrison-lab.github.io/macros/notation-choices.html#sec-probability-notation) lists the alternatives; always check a new source’s own notation section before assuming ours.
- The full macro list, with more notational variants, is in [`latex-macros`](https://github.com/Morrison-Lab/macros).

# 1 Stochastic vs. probabilistic vs. random

> **NOTE:**
>
> *Remark*. The terms “stochastic”, “probabilistic”, and “random” are frequently used in statistics and probability theory, often interchangeably in everyday conversation, but each has its own technical meaning.

### 1.0.1 Key distinction: modeling approach vs. phenomena

> **NOTE:**
>
> *Remark*. As noted in [Wikipedia](https://en.wikipedia.org/wiki/Stochastic):
>
> > *Stochasticity* and *randomness* are technically distinct concepts: the former refers to a modeling approach, while the latter describes phenomena; in everyday conversation these terms are often used interchangeably.

> **NOTE:**
>
> **Definition 1 (Random)** Something is **random** when it occurs by chance, without a deterministic pattern: its outcome cannot be predicted precisely, only probabilistically. It is the most general of the three terms, used to describe variables or occurrences rather than whole processes or modeling approaches.

> **NOTE:**
>
> *Remark*. The term “random” is sometimes used as shorthand for a uniform distribution (especially the discrete uniform distribution), but it can refer to any probability distribution.

> **NOTE:**
>
> **Example 1 (A random variable)** The result of a single die roll is [random](#def-random): it cannot be predicted with certainty, only described by the probability $1/6$ for each face. We speak of a “random variable” and a “random event” for exactly this kind of single outcome.

> **NOTE:**
>
> *Remark 1* (The word “stochastic”). The word “stochastic” comes from the Greek $\sigma\tau\acute{o}\chi o\varsigma$ (*stókhos*), meaning “aim” or “guess” (see [etymology](https://www.etymonline.com/search?q=stochastic)). The term is almost always used for processes or systems evolving in time or space under uncertain rules, rather than for a single variable or event.

> **NOTE:**
>
> **Definition 2 (Probabilistic)** A model, method, or line of reasoning is **probabilistic** when it explicitly involves probability theory: it assigns probabilities to events or outcomes, and focuses on quantifying and reasoning about uncertainty based on known or estimated distributions. While every stochastic model is probabilistic (since it uses probabilities), not every probabilistic model needs to describe a process evolving in time.

> **NOTE:**
>
> **Example 2 (A linear regression model)** A linear regression model with [Gaussian](random-variables.llms.md#def-normal) errors is [probabilistic](#def-probabilistic):
>
> $$Y= \beta_{0} + \beta_{1} x+ \varepsilon,
> \qquad
> \varepsilon\sim {\operatorname{N}\mathopen{}\left(0, \sigma^2\right)\mathclose{}}.
> \tag{1}$$
>
> Let $x$ be the weight of a car and $Y$ its fuel economy. For each weight, the model assigns a [probability distribution](random-variables.llms.md#def-distribution) to the fuel economy. [Figure 1](#fig-probabilistic-regression) shows three of them for the cars in the [Auto data](data/auto.csv).
>
> > **NOTE:**
> >
> > Show code
> >
> > ``` python
> > import matplotlib.pyplot as plt
> > import numpy as np
> > import pandas as pd
> >
> > auto = pd.read_csv("data/auto.csv")
> > weight = auto["weight"].to_numpy(dtype=float) / 1000
> > mpg = auto["mpg"].to_numpy(dtype=float)
> > slope, intercept = np.polyfit(weight, mpg, deg=1)
> > residuals = mpg - intercept - slope * weight
> > sd_error = np.sqrt(np.sum(residuals**2) / (len(mpg) - 2))
> > ends = np.array([weight.min(), weight.max()])
> > offsets = np.linspace(-3 * sd_error, 3 * sd_error, 101)
> > bell = 0.4 * np.exp(-0.5 * (offsets / sd_error) ** 2)
> >
> > fig, ax = plt.subplots(figsize=(6, 3.8), layout="constrained")
> > ax.scatter(weight, mpg, color="gray", alpha=0.35, s=10)
> > ax.plot(ends, intercept + slope * ends, color="#0072B2")
> > for center in (2, 3, 4):
> >     mean_mpg = intercept + slope * center
> >     ax.plot(center + bell, mean_mpg + offsets, color="#D55E00")
> >     ax.vlines(
> >         center,
> >         mean_mpg - 3 * sd_error,
> >         mean_mpg + 3 * sd_error,
> >         color="#D55E00",
> >         linestyle="dotted",
> >     )
> > ax.set_xlabel("weight (thousands of pounds)")
> > ax.set_ylabel("miles per gallon")
> > plt.show()
> > ```
> >
> > Show code
> >
> > ``` downlit
> > auto <- readr::read_csv("data/auto.csv", show_col_types = FALSE) |>
> >   dplyr::mutate(
> >     `weight (thousands of pounds)` = weight / 1000,
> >     `miles per gallon` = mpg
> >   )
> > auto_fit <- lm(
> >   `miles per gallon` ~ `weight (thousands of pounds)`,
> >   data = auto
> > )
> > sd_error <- sigma(auto_fit)
> > z_grid <- seq(-3, 3, by = 0.06)
> > bells <- tidyr::expand_grid(center = 2:4, z = z_grid) |>
> >   dplyr::mutate(
> >     mean_mpg = coef(auto_fit)[[1]] + coef(auto_fit)[[2]] * center,
> >     `miles per gallon` = mean_mpg + sd_error * z,
> >     `weight (thousands of pounds)` = center + 0.4 * exp(-0.5 * z^2)
> >   )
> >
> > auto |>
> >   ggplot2::ggplot() +
> >   ggplot2::aes(x = `weight (thousands of pounds)`, y = `miles per gallon`) +
> >   ggplot2::geom_point(colour = "gray40", alpha = 0.35, size = 1) +
> >   ggplot2::geom_smooth(
> >     method = "lm",
> >     formula = y ~ x,
> >     se = FALSE,
> >     colour = "#0072B2",
> >     linewidth = 0.7
> >   ) +
> >   ggplot2::geom_path(
> >     ggplot2::aes(group = center),
> >     data = bells,
> >     colour = "#D55E00"
> >   ) +
> >   ggplot2::geom_line(
> >     ggplot2::aes(x = center, group = center),
> >     data = bells,
> >     colour = "#D55E00",
> >     linetype = "dotted"
> >   ) +
> >   ggplot2::theme_minimal()
> > ```
> >
> > ## Python
> >
> > [![A scatter plot of miles per gallon against weight with a falling line. At 2, 3, and 4 thousand pounds, a sideways bell curve of the same width is centered on the line.](notation_files/figure-html/probabilistic-regression-py-1.png)](notation_files/figure-html/probabilistic-regression-py-1.png "Figure 1: A linear regression model of fuel economy given weight in the Auto data. The blue line shows the estimated mean at each weight. The orange curves show the Gaussian distribution  that the model assigns to fuel economy at three weights.")
> >
> > ## R
> >
> > [![A scatter plot of miles per gallon against weight with a falling line. At 2, 3, and 4 thousand pounds, a sideways bell curve of the same width is centered on the line.](notation_files/figure-html/probabilistic-regression-r-3.png)](notation_files/figure-html/probabilistic-regression-r-3.png "Figure 1: A linear regression model of fuel economy given weight in the Auto data. The blue line shows the estimated mean at each weight. The orange curves show the Gaussian distribution  that the model assigns to fuel economy at three weights.")
> >
> > Figure 1: A linear regression model of fuel economy given weight in the Auto data. The blue line shows the estimated mean at each weight. The orange curves show the [Gaussian distribution](random-variables.llms.md#def-normal) that the model assigns to fuel economy at three weights.
>
> The model is not a [stochastic process](random-variables.llms.md#def-stochastic-process), because it describes the fuel economy at a given weight rather than a process evolving in time.

> **NOTE:**
>
> *Remark*. The model is probabilistic because of its error distribution, not because of the method used to fit it. The same model is probabilistic whether its parameters are estimated by maximum likelihood or by Bayesian inference. Bayesian inference additionally assigns a probability distribution to the parameters themselves, which makes the inference method probabilistic too.

### 1.0.2 Summary of usage

> **NOTE:**
>
> | Term | What it describes | Typical use | Example |
> |----|----|----|----|
> | Random | Single variable or event | Random variable, random outcome | Coin toss, die roll |
> | Stochastic | System or process over times or locations | [Stochastic process](random-variables.llms.md#def-stochastic-process) | Stock price evolution, Markov chain |
> | Probabilistic | Approach/model using probability | Probabilistic model/reasoning | Regression model, Bayesian inference |
>
> Table 1: Comparison of “random”, “stochastic”, and “probabilistic”

> **NOTE:**
>
> *Remark*. While some sources treat “stochastic” and “random” as practically synonymous, a common convention is to use “random” for variables and events, and “stochastic” for processes, especially to highlight temporal or spatial structure in the modeling.

### 1.0.3 Additional resources

> **NOTE:**
>
> *Remark*.
>
> - [Wikipedia: Stochastic](https://en.wikipedia.org/wiki/Stochastic)
> - [Wikipedia: Stochastic process](https://en.wikipedia.org/wiki/Stochastic_process)
> - [Mathematics Stack Exchange: What’s the difference between stochastic and random?](https://math.stackexchange.com/questions/114373/whats-the-difference-between-stochastic-and-random)
> - [Cross Validated: Probability model vs statistical model vs stochastic model](https://stats.stackexchange.com/questions/421462/probability-model-vs-statistical-model-vs-stochastic-model)

# Definitions on this page

- [Definition 1 (Random)](#def-random)
- [Definition 2 (Probabilistic)](#def-probabilistic)

# References

Back to top
