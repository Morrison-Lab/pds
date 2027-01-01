# Additive noise

Code

- [Show All Code](javascript:void(0))

- [Hide All Code](javascript:void(0))

- 

  ------------------------------------------------------------------------

- [View Source](javascript:void(0))

Published

Last modified: 2027-01-01 14:02:31 (PST)

An [outcome](loss-risk.llms.md#def-outcome) differs from its [conditional mean](conditional-expectation.llms.md#def-cond-expectation) by its [noise](variance-covariance.llms.md#rem-conditional-marginal-noise).

- The first section splits the outcome into these two parts.
- The second section gives the noise’s [conditional distribution](joint-conditional.llms.md#def-cond-distribution).
- The third section adds the noise to another [random variable](random-variables.llms.md#def-random-variable).

# 1 Additive noise decomposition

> **NOTE:**
>
> **Definition 1 (Additive noise decomposition)** For [random variables](random-variables.llms.md#def-random-variable) $Y$ and $X$, the **additive noise decomposition** expresses the [outcome](loss-risk.llms.md#def-outcome) $Y$ as its [conditional expectation](conditional-expectation.llms.md#def-cond-expectation) ${{\mathbb{E}\mathopen{}\left[Y \mid X\right]\mathclose{}}}$ given $X$ plus the [conditional noise](variance-covariance.llms.md#rem-conditional-marginal-noise) $\varepsilon= Y- {{\mathbb{E}\mathopen{}\left[Y \mid X\right]\mathclose{}}}$ [\[1\]](#ref-wikipedia_additive_noise), [\[2\]](#ref-wiktionary_decomposition):
>
> $$Y= {{\mathbb{E}\mathopen{}\left[Y \mid X\right]\mathclose{}}} + \varepsilon
> \tag{1}$$

> **NOTE:**
>
> **Example 1 (Additive noise decomposition for a line)**
>
> Suppose ${{\mathbb{E}\mathopen{}\left[Y \mid X\right]\mathclose{}}} = 1 + 2X$. Given $X= 3$, the [conditional expectation](conditional-expectation.llms.md#def-cond-expectation) is $1 + 2 \cdot 3 = 7$, so an [outcome](loss-risk.llms.md#def-outcome) of $Y= 8$ has [noise](variance-covariance.llms.md#rem-conditional-marginal-noise) $\varepsilon= 8 - 7 = 1$, and $8 = 7 + 1$ is [Equation 1](#eq-additive-noise-decomposition) at that outcome.

Because the [noise](variance-covariance.llms.md#rem-conditional-marginal-noise) is measured from that [conditional expectation](conditional-expectation.llms.md#def-cond-expectation), it has [mean](expectation.llms.md#def-expectation) zero given every value of $X$ by [definition](https://morrison-lab.github.io/mcs/chapters/direct-proof.html#def-definition), as [the remark on noise given a covariate or value](variance-covariance.llms.md#rem-noise-given-covariate-or-value) shows. A model assumes something about the noise’s [variance](variance-covariance.llms.md#def-variance) or [distribution](random-variables.llms.md#def-distribution), such as a constant variance $\sigma^2$, and never about its mean.

> **NOTE:**
>
> **Proposition 1 (A prediction function’s error is its gap from the conditional mean plus the noise)** Let $Y$ and $X$ be [random variables](random-variables.llms.md#def-random-variable) with [conditional mean](conditional-expectation.llms.md#def-cond-expectation) ${\mu\mathopen{}\left(x\right)\mathclose{}} = {{\mathbb{E}\mathopen{}\left[Y \mid X= x\right]\mathclose{}}}$, let $\varepsilon= Y- {\mu\mathopen{}\left(X\right)\mathclose{}}$ be the [conditional noise](variance-covariance.llms.md#rem-conditional-marginal-noise) of $Y$, and let $m$ be any [function](https://morrison-lab.github.io/mcs/chapters/functions.html#def-function) of a value of $X$. Then the error $Y- {m\mathopen{}\left(X\right)\mathclose{}}$ of $m$ is its gap ${\mu\mathopen{}\left(X\right)\mathclose{}} - {m\mathopen{}\left(X\right)\mathclose{}}$ from the conditional mean plus the noise:
>
> $$Y- {m\mathopen{}\left(X\right)\mathclose{}} = {\mathopen{}\left({\mu\mathopen{}\left(X\right)\mathclose{}} - {m\mathopen{}\left(X\right)\mathclose{}}\right)\mathclose{}} + \varepsilon
> \tag{2}$$
>
> Given $X= x$, the error has [conditional expectation](conditional-expectation.llms.md#def-cond-expectation) ${\mu\mathopen{}\left(x\right)\mathclose{}} - {m\mathopen{}\left(x\right)\mathclose{}}$, which is zero for every value $x$ [exactly when](https://morrison-lab.github.io/mcs/chapters/propositional-logic.html#def-iff) $m$ is the conditional mean $\mu$.

> **NOTE:**
>
> *Proof*. Start from the right side of [Equation 2](#eq-prediction-error-gap). Its [noise](variance-covariance.llms.md#rem-conditional-marginal-noise) is $\varepsilon= Y- {\mu\mathopen{}\left(X\right)\mathclose{}}$ by [definition](https://morrison-lab.github.io/mcs/chapters/direct-proof.html#def-definition), and each later row applies one operation, named at its right end:
>
> $$\begin{aligned}
> &{\mathopen{}\left({\mu\mathopen{}\left(X\right)\mathclose{}} - {m\mathopen{}\left(X\right)\mathclose{}}\right)\mathclose{}} + \varepsilon\\
> &= {\mathopen{}\left({\mu\mathopen{}\left(X\right)\mathclose{}} - {m\mathopen{}\left(X\right)\mathclose{}}\right)\mathclose{}} + {\mathopen{}\left(Y - {\mu\mathopen{}\left(X\right)\mathclose{}}\right)\mathclose{}} && \text{(definition of the noise)} \\
> &= {\mu\mathopen{}\left(X\right)\mathclose{}} - {m\mathopen{}\left(X\right)\mathclose{}} + Y- {\mu\mathopen{}\left(X\right)\mathclose{}} && \text{(removing the parentheses)} \\
> &= Y+ {\mu\mathopen{}\left(X\right)\mathclose{}} - {\mu\mathopen{}\left(X\right)\mathclose{}} - {m\mathopen{}\left(X\right)\mathclose{}} && \text{(reordering the terms)} \\
> &= Y+ {\mathopen{}\left({\mu\mathopen{}\left(X\right)\mathclose{}} - {\mu\mathopen{}\left(X\right)\mathclose{}}\right)\mathclose{}} - {m\mathopen{}\left(X\right)\mathclose{}} && \text{(grouping the like terms)} \\
> &= Y+ 0 - {m\mathopen{}\left(X\right)\mathclose{}} && \text{(a quantity minus itself is zero)} \\
> &= Y- {m\mathopen{}\left(X\right)\mathclose{}} && \text{(adding zero changes nothing)}
> \end{aligned}
> \tag{3}$$
>
> The last line is the left side of [Equation 2](#eq-prediction-error-gap).
>
> Given $X= x$, the gap ${\mu\mathopen{}\left(x\right)\mathclose{}} - {m\mathopen{}\left(x\right)\mathclose{}}$ is a constant, so its [expectation](expectation.llms.md#def-expectation) is itself. The [noise](variance-covariance.llms.md#rem-conditional-marginal-noise) has expectation zero given $X= x$ by the remark on [noise given a covariate or value](variance-covariance.llms.md#rem-noise-given-covariate-or-value). By [linearity of conditional expectation](conditional-expectation.llms.md#thm-cond-linearity), the [expectation of](expectation.llms.md#def-expectation) the [sum](https://morrison-lab.github.io/mds/algebra-sums.html#def-summation) is the sum of these two expectations, which is ${\mu\mathopen{}\left(x\right)\mathclose{}} - {m\mathopen{}\left(x\right)\mathclose{}}$. The gap is zero for every $x$ [exactly when](https://morrison-lab.github.io/mcs/chapters/propositional-logic.html#def-iff) ${m\mathopen{}\left(x\right)\mathclose{}} = {\mu\mathopen{}\left(x\right)\mathclose{}}$ for every $x$.

> **NOTE:**
>
> **Example 2 (A line through the origin has error with a nonzero mean)**
>
> Suppose ${\mu\mathopen{}\left(x\right)\mathclose{}} = 1 + 2x$ and ${m\mathopen{}\left(x\right)\mathclose{}} = 2x$. Given $X= 3$, the [conditional mean](conditional-expectation.llms.md#def-cond-expectation) is $1 + 2 \cdot 3 = 7$ and the [prediction](loss-risk.llms.md#def-prediction) is $2 \cdot 3 = 6$, so the gap is $7 - 6 = 1$. An [outcome](loss-risk.llms.md#def-outcome) of $Y= 8$ has error $8 - 6 = 2$, which is the gap $1$ plus the [noise](variance-covariance.llms.md#rem-conditional-marginal-noise) $8 - 7 = 1$, as [Equation 2](#eq-prediction-error-gap) says. The error has mean $1$ given $X= 3$ because $m$ is not the conditional mean.

That the noise has mean zero gives one [identity](https://morrison-lab.github.io/mds/algebra-basics.html#def-identity), used repeatedly across statistical modeling and machine learning.

> **NOTE:**
>
> *Remark 1* (Requiring mean zero restricts only the function). Suppose an [outcome](loss-risk.llms.md#def-outcome) is written as a [function](https://morrison-lab.github.io/mcs/chapters/functions.html#def-function) of the [input](loss-risk.llms.md#def-input) plus a [random](random-variables.llms.md#def-random-variable) term whose mean given the input is not zero, and that mean may depend on the input. That term differs from the [noise](variance-covariance.llms.md#rem-conditional-marginal-noise). The data identify only the [sum](https://morrison-lab.github.io/mds/algebra-sums.html#def-summation) of the function and the term’s mean given the input. That sum is the mean of the outcome given the input. The noise is the [deviation](variance-covariance.llms.md#def-deviation) of the term from its own mean given the input. So requiring mean zero does not change which [distributions](random-variables.llms.md#def-distribution) the data can have. It restricts the model for the function only when the function cannot take the value of the outcome’s mean given the input, as with a regression through the origin, and then the restriction is on the function alone, as [Example 2](#exm-prediction-error-gap) shows.

# 2 The conditional distribution of the noise

> **NOTE:**
>
> **Exercise 1 (The conditional distribution of the noise)** Let $Y$ and $X$ be [random variables](random-variables.llms.md#def-random-variable), with [conditional mean](conditional-expectation.llms.md#def-cond-expectation) ${\mu\mathopen{}\left(x\right)\mathclose{}} = {{\mathbb{E}\mathopen{}\left[Y \mid X= x\right]\mathclose{}}}$ at each value $x$ of $X$, and let $\varepsilon= Y- {\mu\mathopen{}\left(X\right)\mathclose{}}$ be the [conditional noise](variance-covariance.llms.md#rem-conditional-marginal-noise) of $Y$, and fix a [real number](https://morrison-lab.github.io/mcs/chapters/sets.html#def-real-numbers) $t$.
>
> Find ${{\Pr\mathopen{}\left(\varepsilon\le t \mid X= x\right)\mathclose{}}}$ as a [conditional probability](probability-basics.llms.md#def-conditional-prob) about $Y$ alone.

> **NOTE:**
>
> *Solution 1*. Given $X= x$, the value ${\mu\mathopen{}\left(X\right)\mathclose{}}$ is the constant ${\mu\mathopen{}\left(x\right)\mathclose{}}$. Moving that constant across the inequality turns a statement about the [noise](variance-covariance.llms.md#rem-conditional-marginal-noise) into one about the [outcome](loss-risk.llms.md#def-outcome).
>
> $$\begin{aligned}
> &{{\Pr\mathopen{}\left(\varepsilon\le t \mid X= x\right)\mathclose{}}} \\
> &= {{\Pr\mathopen{}\left(Y- {\mu\mathopen{}\left(X\right)\mathclose{}} \le t \mid X= x\right)\mathclose{}}}
> && \text{(definition of the noise)} \\
> &= {{\Pr\mathopen{}\left(Y- {\mu\mathopen{}\left(x\right)\mathclose{}} \le t \mid X= x\right)\mathclose{}}}
> && \text{(substitute } X= x\text{)} \\
> &= {{\Pr\mathopen{}\left(Y\le {\mu\mathopen{}\left(x\right)\mathclose{}} + t \mid X= x\right)\mathclose{}}}
> && \text{(add } {\mu\mathopen{}\left(x\right)\mathclose{}} \text{ to both sides)}
> \end{aligned}
> \tag{4}$$
>
> So the noise at $t$ has the [probability](probability-basics.llms.md#def-probability) that the [outcome](loss-risk.llms.md#def-outcome) has at ${\mu\mathopen{}\left(x\right)\mathclose{}} + t$: the noise’s [conditional distribution](joint-conditional.llms.md#def-cond-distribution) is the outcome’s, moved left by ${\mu\mathopen{}\left(x\right)\mathclose{}}$.

> **NOTE:**
>
> **Theorem 1 (The noise’s conditional distribution is the outcome’s, shifted by the mean)** Let $Y$ and $X$ be [random variables](random-variables.llms.md#def-random-variable) with [conditional mean](conditional-expectation.llms.md#def-cond-expectation) ${\mu\mathopen{}\left(x\right)\mathclose{}} = {{\mathbb{E}\mathopen{}\left[Y \mid X= x\right]\mathclose{}}}$, and let $\varepsilon= Y- {\mu\mathopen{}\left(X\right)\mathclose{}}$ be the [conditional noise](variance-covariance.llms.md#rem-conditional-marginal-noise) of $Y$. Then, given any value $x$ of $X$, the noise has the same [conditional distribution](joint-conditional.llms.md#def-cond-distribution) as the [outcome](loss-risk.llms.md#def-outcome) shifted down by its conditional mean ${\mu\mathopen{}\left(x\right)\mathclose{}}$: the [probability](probability-basics.llms.md#def-probability) ${{\Pr\mathopen{}\left(\varepsilon\le t \mid X= x\right)\mathclose{}}}$ that the noise is at most a [real number](https://morrison-lab.github.io/mcs/chapters/sets.html#def-real-numbers) $t$ equals the probability ${{\Pr\mathopen{}\left(Y\le {\mu\mathopen{}\left(x\right)\mathclose{}} + t \mid X= x\right)\mathclose{}}}$ that the outcome is at most ${\mu\mathopen{}\left(x\right)\mathclose{}} + t$,
>
> $${{\Pr\mathopen{}\left(\varepsilon\le t \mid X= x\right)\mathclose{}}} = {{\Pr\mathopen{}\left(Y\le {\mu\mathopen{}\left(x\right)\mathclose{}} + t \mid X= x\right)\mathclose{}}}
> \tag{5}$$
>
> Reading [Equation 5](#eq-noise-shift) from right to left gives the [converse](https://morrison-lab.github.io/mcs/chapters/propositional-logic.html#def-converse): the outcome’s conditional distribution [function](https://morrison-lab.github.io/mcs/chapters/functions.html#def-function) at $y$ is the noise’s at $y- {\mu\mathopen{}\left(x\right)\mathclose{}}$.

> **NOTE:**
>
> *Proof*. Substituting the [definition](https://morrison-lab.github.io/mcs/chapters/direct-proof.html#def-definition) of the [noise](variance-covariance.llms.md#rem-conditional-marginal-noise), the [event](probability-basics.llms.md#def-event) $\{\varepsilon\le t\}$ is the event $\{Y- {\mu\mathopen{}\left(X\right)\mathclose{}} \le t\}$. Given $X= x$, ${\mu\mathopen{}\left(X\right)\mathclose{}}$ is the constant ${\mu\mathopen{}\left(x\right)\mathclose{}}$. Adding this constant to both sides turns the event into $\{Y\le {\mu\mathopen{}\left(x\right)\mathclose{}} + t\}$, which gives [Equation 5](#eq-noise-shift). Each step is an equivalence, so the same steps in reverse prove the [converse](https://morrison-lab.github.io/mcs/chapters/propositional-logic.html#def-converse), with $y= {\mu\mathopen{}\left(x\right)\mathclose{}} + t$. These steps are the solution to [Exercise 1](#exr-noise-distribution-shift), worked in [Solution 1](#sol-noise-distribution-shift).

> **NOTE:**
>
> **Example 3 (A Gaussian outcome has Gaussian noise)** Let ${\mu\mathopen{}\left(x\right)\mathclose{}} = 1 + 2x$, and suppose that given $X= x$ the [outcome](loss-risk.llms.md#def-outcome) $Y$ has the [Gaussian distribution](random-variables.llms.md#def-normal) ${\operatorname{N}\mathopen{}\left({\mu\mathopen{}\left(x\right)\mathclose{}}, 1\right)\mathclose{}}$. By [Theorem 1](#thm-noise-distribution-shift), the [noise](variance-covariance.llms.md#rem-conditional-marginal-noise)’s [conditional distribution](joint-conditional.llms.md#def-cond-distribution) [function](https://morrison-lab.github.io/mcs/chapters/functions.html#def-function) at $t$ is the outcome’s at ${\mu\mathopen{}\left(x\right)\mathclose{}} + t$, which is the [standard Gaussian distribution](random-variables.llms.md#def-normal) function at $t$ for every $x$. So the noise has the [standard Gaussian distribution](random-variables.llms.md#def-normal) given every value of $X$. Conversely, if the noise has that [distribution](random-variables.llms.md#def-distribution) given every value of $X$, then the [converse](https://morrison-lab.github.io/mcs/chapters/propositional-logic.html#def-converse) in [Theorem 1](#thm-noise-distribution-shift) says $Y= {\mu\mathopen{}\left(X\right)\mathclose{}} + \varepsilon$ has the distribution ${\operatorname{N}\mathopen{}\left({\mu\mathopen{}\left(x\right)\mathclose{}}, 1\right)\mathclose{}}$ given $X= x$, because adding the constant ${\mu\mathopen{}\left(x\right)\mathclose{}}$ moves the mean of a [Gaussian distribution](random-variables.llms.md#def-normal) and leaves its [variance](variance-covariance.llms.md#def-variance) unchanged.
>
> So each assumption [implies](https://morrison-lab.github.io/mcs/chapters/propositional-logic.html#def-implies) the other. [Figure 1](#fig-noise-distribution-shift) shows the shift.
>
> > **NOTE:**
> >
> > Code: plot the density of the outcome and of the noise at three values of the input
> >
> > ``` python
> > import numpy as np
> > import matplotlib.pyplot as plt
> >
> > inputs = [0, 1, 2]
> > colors = ["#1f77b4", "#ff7f0e", "#2ca02c"]
> > values = np.linspace(-4, 8, 400)
> >
> >
> > def normal_density(z):
> >     return np.exp(-(z**2) / 2) / np.sqrt(2 * np.pi)
> >
> >
> > fig, axes = plt.subplots(
> >     1, 2, figsize=(7, 3.5), sharey=True, layout="constrained"
> > )
> > for x, color in zip(inputs, colors):
> >     mean = 1 + 2 * x
> >     noise = values - mean
> >     density = normal_density(noise)
> >     axes[0].plot(values, density, color=color, label=f"x = {x}")
> >     axes[1].plot(noise, density, color=color, linestyle="--")
> > axes[0].set_title("outcome given x")
> > axes[1].set_title("noise given x")
> > axes[0].set_xlabel("outcome")
> > axes[1].set_xlabel("noise")
> > axes[0].set_ylabel("density")
> > axes[0].legend()
> > plt.show()
> > ```
> >
> > Code: plot the outcome and noise densities
> >
> > ``` downlit
> > input_values <- c(0, 1, 2)
> > inputs <- dplyr::tibble(x = input_values)
> > value_seq <- seq(-4, 8, length.out = 400)
> > grid <- dplyr::tibble(value = value_seq)
> > curves <- dplyr::cross_join(inputs, grid)
> > curves <- dplyr::mutate(
> >   curves,
> >   mean = 1 + 2 * x,
> >   density = dnorm(value - mean)
> > )
> > outcome_curves <- dplyr::transmute(
> >   curves,
> >   x = factor(x),
> >   `outcome or noise` = value,
> >   density,
> >   quantity = "outcome given x"
> > )
> > noise_curves <- dplyr::transmute(
> >   curves,
> >   x = factor(x),
> >   `outcome or noise` = value - mean,
> >   density,
> >   quantity = "noise given x"
> > )
> > both <- dplyr::bind_rows(outcome_curves, noise_curves)
> > quantity_order <- c("outcome given x", "noise given x")
> > both <- dplyr::mutate(
> >   both,
> >   quantity = factor(quantity, levels = quantity_order)
> > )
> >
> > both |>
> >   ggplot2::ggplot() +
> >   ggplot2::aes(x = `outcome or noise`, y = density, colour = x) +
> >   ggplot2::geom_line() +
> >   ggplot2::facet_wrap(ggplot2::vars(quantity)) +
> >   ggplot2::theme_minimal()
> > ```
> >
> > ## Python
> >
> > [![Two panels side by side. The left panel shows three bell curves of the outcome, centered at 1, 3 and 5, one for each input value 0, 1 and 2. The right panel shows the noise: the same three curves, each moved to be centered at 0, so that they lie exactly on top of one another.](noise-models_files/figure-html/noise-distribution-shift-py-1.png)](noise-models_files/figure-html/noise-distribution-shift-py-1.png "Figure 1: The conditional densities of the outcome, and of the noise, given three values of the input. Moving each outcome curve left by its conditional mean lays it exactly on the noise curve, which is the same for every value of the input.")
> >
> > ## R
> >
> > [![Two panels side by side. The left panel shows three bell curves of the outcome, centered at 1, 3 and 5, one for each input value 0, 1 and 2. The right panel shows the noise: the same three curves, each moved to be centered at 0, so that they lie exactly on top of one another.](noise-models_files/figure-html/noise-distribution-shift-r-1.png)](noise-models_files/figure-html/noise-distribution-shift-r-1.png "Figure 1: The conditional densities of the outcome, and of the noise, given three values of the input. Moving each outcome curve left by its conditional mean lays it exactly on the noise curve, which is the same for every value of the input.")
> >
> > Figure 1: The [conditional densities](joint-conditional.llms.md#def-cond-distribution) of the [outcome](loss-risk.llms.md#def-outcome), and of the [noise](variance-covariance.llms.md#rem-conditional-marginal-noise), given three values of the [input](loss-risk.llms.md#def-input). Moving each outcome curve left by its [conditional mean](conditional-expectation.llms.md#def-cond-expectation) lays it exactly on the noise curve, which is the same for every value of the input.

> **NOTE:**
>
> **Example 4 (The noise in fuel economy, given the number of cylinders)** Pick one of the models of the Auto data from the [car model](probability-basics.llms.md#exm-random-experiment) example [at random](probability-basics.llms.md#def-random-choice). Let $X$ be its number of cylinders, and let $Y$ be its fuel economy in miles per gallon. Each model has the same [probability](probability-basics.llms.md#def-probability), so the [conditional mean](conditional-expectation.llms.md#def-cond-expectation) ${\mu\mathopen{}\left(x\right)\mathclose{}}$ is the [mean](https://morrison-lab.github.io/lads/linear-algebra-vectors.html#def-mean) fuel economy of the models with $x$ cylinders. The [noise](variance-covariance.llms.md#rem-conditional-marginal-noise) of a model is its fuel economy minus that mean.
>
> [Theorem 1](#thm-noise-distribution-shift) holds for these data. The code checks it at $t = 5$, separately for each number of cylinders:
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
> auto["conditional_mean"] = groups.transform("mean")
> auto["noise"] = auto["mpg"] - auto["conditional_mean"]
>
> threshold = 5
> auto["noise_below"] = auto["noise"] <= threshold
> shifted_threshold = auto["conditional_mean"] + threshold
> auto["outcome_below"] = auto["mpg"] <= shifted_threshold
>
> noise_by_count = auto.groupby("cylinders").agg(
>     conditional_mean=("mpg", "mean"),
>     noise_sd=("noise", lambda noise: noise.std(ddof=0)),
>     noise_below=("noise_below", "mean"),
>     outcome_below=("outcome_below", "mean"),
> )
> print(noise_by_count.round(3).to_string())
> #>            conditional_mean  noise_sd  noise_below  outcome_below
> #> cylinders                                                        
> #> 3                    20.550     2.221        1.000          1.000
> #> 4                    29.284     5.656        0.814          0.814
> #> 5                    27.367     6.718        0.667          0.667
> #> 6                    19.973     3.806        0.916          0.916
> #> 8                    14.963     2.822        0.951          0.951
> ```
>
> ## R
>
> Show code
>
> ``` downlit
> auto <- readr::read_csv("data/auto.csv", show_col_types = FALSE)
> threshold <- 5
> auto <- auto |>
>   dplyr::mutate(
>     conditional_mean = mean(mpg),
>     noise = mpg - conditional_mean,
>     .by = cylinders
>   )
>
> noise_by_count <- auto |>
>   dplyr::summarize(
>     noise_sd = sqrt(mean(noise^2)),
>     noise_below = mean(noise <= threshold),
>     outcome_below = mean(mpg <= conditional_mean + threshold),
>     .by = c(cylinders, conditional_mean)
>   ) |>
>   dplyr::arrange(cylinders)
> noise_by_count
> ```
>
> The code prints the two sides of [Equation 5](#eq-noise-shift) as `noise_below` and `outcome_below`, and they are equal for every number of cylinders.
>
> The noise has conditional mean zero for every number of cylinders, but its [conditional distribution](joint-conditional.llms.md#def-cond-distribution) depends on that number. Its [standard deviation](variance-covariance.llms.md#def-sd) is 5.7 miles per gallon among the models with 4 cylinders, and 2.8 among the models with 8. So this noise is not [independent](independence.llms.md#def-indpt) of the number of cylinders. [Figure 2](#fig-noise-auto) shows the [outcome](loss-risk.llms.md#def-outcome) and the noise.
>
> > **NOTE:**
> >
> > Code: plot the fuel economy and its noise
> >
> > ``` python
> > import matplotlib.pyplot as plt
> > import numpy as np
> >
> > generator = np.random.default_rng(1)
> > models = len(auto)
> > jitter = generator.uniform(-0.2, 0.2, size=models)
> > positions = auto["cylinders"] + jitter
> > counts = noise_by_count.index
> > centers = noise_by_count["conditional_mean"]
> >
> > fig, axes = plt.subplots(
> >     1, 2, figsize=(6.5, 3.8), layout="constrained"
> > )
> > dots = axes[0].scatter(
> >     positions, auto["mpg"],
> >     s=10, color="#56B4E9", alpha=0.6, label="car model",
> > )
> > diamonds = axes[0].scatter(
> >     counts, centers,
> >     s=60, marker="D", color="#D55E00", label="conditional mean",
> > )
> > noise_dots = axes[1].scatter(
> >     positions, auto["noise"],
> >     s=10, color="#56B4E9", alpha=0.6,
> > )
> > noise_diamonds = axes[1].scatter(
> >     counts, 0 * centers,
> >     s=60, marker="D", color="#D55E00",
> > )
> > axes[0].set_title("outcome")
> > axes[1].set_title("noise")
> > axes[0].set_ylabel("miles per gallon")
> > axes[0].set_xlabel("number of cylinders")
> > axes[1].set_xlabel("number of cylinders")
> > legend = fig.legend(loc="outside lower center", ncols=2)
> > plt.show()
> > ```
> >
> > Code: plot the fuel economy and its noise
> >
> > ``` downlit
> > set.seed(1)
> > panels <- c("outcome", "noise")
> > dots <- auto |>
> >   dplyr::select(cylinders, outcome = mpg, noise) |>
> >   tidyr::pivot_longer(
> >     cols = !cylinders,
> >     names_to = "panel"
> >   ) |>
> >   dplyr::mutate(
> >     panel = factor(panel, levels = panels),
> >     kind = "car model"
> >   )
> > diamonds <- dots |>
> >   dplyr::summarize(
> >     value = mean(value),
> >     .by = c(cylinders, panel)
> >   ) |>
> >   dplyr::mutate(kind = "conditional mean")
> > colors <- c(
> >   "car model" = "#56B4E9",
> >   "conditional mean" = "#D55E00"
> > )
> > count_label <- "number of cylinders"
> > economy_label <- "miles per gallon"
> >
> > dots |>
> >   ggplot2::ggplot() +
> >   ggplot2::aes(
> >     x = cylinders,
> >     y = value,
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
> >   ggplot2::facet_wrap(
> >     ggplot2::vars(panel),
> >     scales = "free_y"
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
> > [![Two panels with one dot per car model, against the number of cylinders. The left panel shows fuel economy, with a diamond at the mean of each number of cylinders: about 21 at 3 cylinders, 29 at 4, 27 at 5, 20 at 6, and 15 at 8. The right panel shows the noise: each column of dots has moved so that its diamond is at 0. The dots at 4 cylinders spread more widely than the dots at 8 cylinders in both panels.](noise-models_files/figure-html/noise-auto-py-1.png)](noise-models_files/figure-html/noise-auto-py-1.png "Figure 2: The fuel economy of the car models of the Auto data, and its noise given the number of cylinders. The dots are moved sideways by random amounts so that fewer of them overlap.")
> >
> > ## R
> >
> > [![Two panels with one dot per car model, against the number of cylinders. The left panel shows fuel economy, with a diamond at the mean of each number of cylinders: about 21 at 3 cylinders, 29 at 4, 27 at 5, 20 at 6, and 15 at 8. The right panel shows the noise: each column of dots has moved so that its diamond is at 0. The dots at 4 cylinders spread more widely than the dots at 8 cylinders in both panels.](noise-models_files/figure-html/noise-auto-r-3.png)](noise-models_files/figure-html/noise-auto-r-3.png "Figure 2: The fuel economy of the car models of the Auto data, and its noise given the number of cylinders. The dots are moved sideways by random amounts so that fewer of them overlap.")
> >
> > Figure 2: The fuel economy of the car models of the Auto data, and its [noise](variance-covariance.llms.md#rem-conditional-marginal-noise) given the number of cylinders. The dots are moved sideways by [random](probability-basics.llms.md#def-random-choice) amounts so that fewer of them overlap.

# 3 Independent noise plus a random variable

> **NOTE:**
>
> **Exercise 2 (The average squared error of pure noise)** Let $\varepsilon$ be a [random variable](random-variables.llms.md#def-random-variable) with $\mathbb{E}[\varepsilon] = 0$ and ${\operatorname{Var}\mathopen{}\left(\varepsilon\right)\mathclose{}} = \sigma^2$.
>
> Find $\mathbb{E}[\varepsilon^2]$ in terms of $\sigma^2$, and say which earlier [result](https://morrison-lab.github.io/mcs/chapters/direct-proof.html#def-result) you used.

> **NOTE:**
>
> *Solution 2*. [The simplified expression for variance](variance-covariance.llms.md#thm-variance) says ${\operatorname{Var}\mathopen{}\left(X\right)\mathclose{}} = \mathbb{E}[X^2] - (\mathbb{E}[X])^2$ for any $X$. Taking $X = \varepsilon$ and substituting $\mathbb{E}[\varepsilon] = 0$,
>
> $$\begin{aligned}
> \mathbb{E}[\varepsilon^2]
> &= {\operatorname{Var}\mathopen{}\left(\varepsilon\right)\mathclose{}} + 0^2 \\
> &= \sigma^2
> \end{aligned}
> \tag{6}$$
>
> so for mean-zero [noise](https://morrison-lab.github.io/sds/model-validation.html#def-noise) the average squared value *is* the [variance](variance-covariance.llms.md#def-variance).
>
> The identity looks slight and does a lot of work. [Equation 6](#eq-noise-second-moment) is the step that produces the [residual variance](https://morrison-lab.github.io/sds/model-validation.html#def-irreducible-error) term in regression and statistical modeling: it converts a [statement](https://morrison-lab.github.io/mcs/chapters/propositional-logic.html#def-proposition) about the *spread* of the noise, which is what a model of the world gives you, into a statement about *[squared error](loss-risk.llms.md#def-squared-error-loss)*, which is what the fitting objective measures.

> **NOTE:**
>
> **Theorem 2 (The second moment of mean-zero noise)** Let $\varepsilon$ be a [random variable](random-variables.llms.md#def-random-variable) with [mean](expectation.llms.md#def-expectation) $\mathbb{E}[\varepsilon] = 0$ and [variance](variance-covariance.llms.md#def-variance) ${\operatorname{Var}\mathopen{}\left(\varepsilon\right)\mathclose{}} = \sigma^2$. Then the [second moment](moments.llms.md#def-moment) of $\varepsilon$ is its variance:
>
> $$\mathbb{E}[\varepsilon^2] = \sigma^2
> \tag{7}$$

> **NOTE:**
>
> *Proof*. This is the solution to [Exercise 2](#exr-noise-second-moment), worked in [Solution 2](#sol-noise-second-moment). It rearranges [the simplified expression for variance](variance-covariance.llms.md#thm-variance), using $\mathbb{E}[\varepsilon] = 0$.

> **NOTE:**
>
> **Theorem 3 (The second moment of independent noise plus a random variable)** Let $\varepsilon$ be a [random variable](random-variables.llms.md#def-random-variable) with [mean](expectation.llms.md#def-expectation) ${\mathbb{E}\mathopen{}\left[\varepsilon\right]\mathclose{}} = 0$ and [variance](variance-covariance.llms.md#def-variance) ${\operatorname{Var}\mathopen{}\left(\varepsilon\right)\mathclose{}} = \sigma^2$. Let $X$ be a random variable that is [independent](independence.llms.md#def-indpt) of $\varepsilon$, with a [second moment](moments.llms.md#def-moment) ${\mathbb{E}\mathopen{}\left[X^2\right]\mathclose{}}$ less than $\infty$. Then the second moment of their [sum](https://morrison-lab.github.io/mds/algebra-sums.html#def-summation) is the variance of $\varepsilon$, plus the variance of $X$, plus the [square](https://morrison-lab.github.io/mds/algebra-basics.html#def-square) of the mean of $X$:
>
> $${\mathbb{E}\mathopen{}\left[\mathopen{}\left(\varepsilon+ X\right)\mathclose{}^2\right]\mathclose{}} = \sigma^2+ {\operatorname{Var}\mathopen{}\left(X\right)\mathclose{}} + {\mathopen{}\left({\mathbb{E}\mathopen{}\left[X\right]\mathclose{}}\right)\mathclose{}}^{2}
> \tag{8}$$

> **NOTE:**
>
> *Proof*. Expanding the [square](https://morrison-lab.github.io/mds/algebra-basics.html#def-square) and using [linearity of expectation](expectation.llms.md#thm-linearity-expectation), first for the [expectation](expectation.llms.md#def-expectation) of a [sum](https://morrison-lab.github.io/mds/algebra-sums.html#def-summation) and then for a constant factor,
>
> $$\begin{aligned}
> {\mathbb{E}\mathopen{}\left[\mathopen{}\left(\varepsilon+ X\right)\mathclose{}^2\right]\mathclose{}}
> &= {\mathbb{E}\mathopen{}\left[\varepsilon^2 + 2 \varepsilon X+ X^2\right]\mathclose{}}
> && \text{(expand: } \mathopen{}\left(a + b\right)\mathclose{}^2 = a^2 + 2ab + b^2 \text{)} \\
> &= {\mathbb{E}\mathopen{}\left[\varepsilon^2\right]\mathclose{}} + {\mathbb{E}\mathopen{}\left[2 \varepsilon X\right]\mathclose{}} + {\mathbb{E}\mathopen{}\left[X^2\right]\mathclose{}}
> && \text{(expectation of a sum)} \\
> &= {\mathbb{E}\mathopen{}\left[\varepsilon^2\right]\mathclose{}} + 2{\mathbb{E}\mathopen{}\left[\varepsilon X\right]\mathclose{}} + {\mathbb{E}\mathopen{}\left[X^2\right]\mathclose{}}
> && \text{(constant factor 2)}
> \end{aligned}$$
>
> Each of the three terms is evaluated in turn.
>
> - ${\mathbb{E}\mathopen{}\left[\varepsilon^2\right]\mathclose{}} = \sigma^2$, by [Theorem 2](#thm-noise-second-moment).
>
> - Because $\varepsilon$ and $X$ are [independent](independence.llms.md#def-indpt), the expectation of the product is the product of the expectations:
>
>   $$\begin{aligned}
>   {\mathbb{E}\mathopen{}\left[\varepsilon X\right]\mathclose{}}
>   &= {\mathbb{E}\mathopen{}\left[\varepsilon\right]\mathclose{}}{\mathbb{E}\mathopen{}\left[X\right]\mathclose{}}
>   && \text{(independence)} \\
>   &= 0 \cdot {\mathbb{E}\mathopen{}\left[X\right]\mathclose{}}
>   && \text{(} {\mathbb{E}\mathopen{}\left[\varepsilon\right]\mathclose{}} = 0 \text{)} \\
>   &= 0
>   && \text{(zero times a number)}
>   \end{aligned}$$
>
> - ${\mathbb{E}\mathopen{}\left[X^2\right]\mathclose{}} = {\operatorname{Var}\mathopen{}\left(X\right)\mathclose{}} + {\mathopen{}\left({\mathbb{E}\mathopen{}\left[X\right]\mathclose{}}\right)\mathclose{}}^{2}$, by [the simplified expression for variance](variance-covariance.llms.md#thm-variance).
>
> Substituting the three terms gives
>
> $$\begin{aligned}
> {\mathbb{E}\mathopen{}\left[\mathopen{}\left(\varepsilon+ X\right)\mathclose{}^2\right]\mathclose{}}
> &= \sigma^2+ 2 \cdot 0 + \mathopen{}\left({\operatorname{Var}\mathopen{}\left(X\right)\mathclose{}} + {\mathopen{}\left({\mathbb{E}\mathopen{}\left[X\right]\mathclose{}}\right)\mathclose{}}^{2}\right)\mathclose{}
> && \text{(the three terms above)} \\
> &= \sigma^2+ {\operatorname{Var}\mathopen{}\left(X\right)\mathclose{}} + {\mathopen{}\left({\mathbb{E}\mathopen{}\left[X\right]\mathclose{}}\right)\mathclose{}}^{2}
> && \text{(drop } 2 \cdot 0 \text{)}
> \end{aligned}$$

> **NOTE:**
>
> *Remark 2* (Link to the bias, variance, and noise decomposition). Let $\varepsilon$ be the [noise](https://morrison-lab.github.io/sds/model-validation.html#def-noise) in a new [outcome](loss-risk.llms.md#def-outcome), and let $X$ be the [difference](https://morrison-lab.github.io/mds/algebra-basics.html#def-signed-difference) between the true mean and a [prediction](loss-risk.llms.md#def-prediction) of that outcome, where the prediction is [independent](independence.llms.md#def-indpt) of $\varepsilon$. Then [Theorem 3](#thm-second-moment-noise-sum) gives the [expected](expectation.llms.md#def-expectation) squared [prediction error](loss-risk.llms.md#def-prediction-error) as the [residual variance](https://morrison-lab.github.io/sds/model-validation.html#def-irreducible-error) plus the [variance](variance-covariance.llms.md#def-variance) of the prediction plus the squared [bias](https://morrison-lab.github.io/sds/model-validation.html#def-prediction-bias) of the prediction. The [bias, variance, and noise decomposition](https://morrison-lab.github.io/sds/model-validation.html#thm-epe-decomposition) states this [identity](https://morrison-lab.github.io/mds/algebra-basics.html#def-identity) in full, with the training data that the prediction depends on.

# Definitions on this page

- [Definition 1 (Additive noise decomposition)](#def-additive-noise-decomposition)

# References

\[1\]

Wikipedia contributors, “Additive noise — Wikipedia, the free encyclopedia.” 2026. Available: <https://en.wikipedia.org/wiki/Additive_noise>

\[2\]

Wiktionary contributors, “Decomposition — Wiktionary, the free dictionary.” 2026. Available: <https://en.wiktionary.org/wiki/decomposition>

Back to top
