# Mixture distributions

Code

- [Show All Code](javascript:void(0))

- [Hide All Code](javascript:void(0))

- 

  ------------------------------------------------------------------------

- [View Source](javascript:void(0))

Published

Last modified: 2026-12-31 11:28:10 (PST)

# 1 Mixtures of densities

> **NOTE:**
>
> **Definition 1 (Mixture density)** Let ${\mathbb{p}_1}, \ldots, {\mathbb{p}_K}$ be [densities](random-variables.llms.md#def-pdf) on $\mathbb{R}$, and let $w_1, \ldots, w_K$ be numbers with:
>
> - $w_c \ge 0$ for every $c$, and
> - $\sum_{c=1}^{K} w_c = 1$.
>
> The **mixture** of ${\mathbb{p}_1}, \ldots, {\mathbb{p}_K}$ that uses the numbers $w_1, \ldots, w_K$ is the [function](https://morrison-lab.github.io/mcs/chapters/functions.html#def-function) [\[1\]](#ref-wikipedia_mixture_distribution):
>
> $${\mathbb{p}_{\text{mix}}}(x) \stackrel{\text{def}}{=}\sum_{c=1}^{K} w_c \, {\mathbb{p}_c}(x), \quad x \in \mathbb{R}.
> \tag{1}$$

> **NOTE:**
>
> **Definition 2 (Mixture component)** The **components** of a [mixture](#def-mixture) ${\mathbb{p}_{\text{mix}}}$ are the [densities](random-variables.llms.md#def-pdf) that it combines:
>
> $$\text{components of } {\mathbb{p}_{\text{mix}}} \stackrel{\text{def}}{=}{\mathopen{}\left\{{\mathbb{p}_1}, \ldots, {\mathbb{p}_K}\right\}\mathclose{}}.
> \tag{2}$$

> **NOTE:**
>
> **Definition 3 (Mixing weights)** Let ${\mathbb{p}_{\text{mix}}}$ be the [mixture](#def-mixture) of ${\mathbb{p}_1}, \ldots, {\mathbb{p}_K}$ that uses the numbers $w_1, \ldots, w_K$. The **mixing weights** of ${\mathbb{p}_{\text{mix}}}$ are these numbers, which multiply its [components](#def-mixture-component):
>
> $$\text{mixing weights of } {\mathbb{p}_{\text{mix}}} \stackrel{\text{def}}{=}\mathopen{}\left(w_1, \ldots, w_K\right)\mathclose{}.
> \tag{3}$$

> **NOTE:**
>
> **Example 1 (The components and the mixing weights of a mixture of two uniform densities)** Let ${\mathbb{p}_1}$ be the [uniform density](random-variables.llms.md#def-uniform) on $\mathopen{}\left[0, 1\right]\mathclose{}$, and let ${\mathbb{p}_2}$ be the uniform density on $\mathopen{}\left[0, 2\right]\mathclose{}$. Consider the [mixture](#def-mixture)
>
> $${\mathbb{p}_{\text{mix}}}(x) = \tfrac{1}{4} {\mathbb{p}_1}(x) + \tfrac{3}{4} {\mathbb{p}_2}(x).
> \tag{4}$$
>
> Its [components](#def-mixture-component) are ${\mathbb{p}_1}$ and ${\mathbb{p}_2}$, and its [mixing weights](#def-mixing-weights) are $w_1 = 1/4$ and $w_2 = 3/4$. The value of the mixture at $x = 1/2$ is:
>
> $$\begin{aligned}
> {\mathbb{p}_{\text{mix}}}\mathopen{}\left(\tfrac{1}{2}\right)\mathclose{}
> &= \tfrac{1}{4} {\mathbb{p}_1}\mathopen{}\left(\tfrac{1}{2}\right)\mathclose{} + \tfrac{3}{4} {\mathbb{p}_2}\mathopen{}\left(\tfrac{1}{2}\right)\mathclose{}
> && \text{(}\href{#eq-exm-mixing-weights}{\text{Equation~4}}\text{)}
> \\&= \tfrac{1}{4} \cdot 1 + \tfrac{3}{4} \cdot\tfrac{1}{2}
> && \text{(uniform densities)}
> \\&= \tfrac{5}{8}
> && \text{(add)}
> \end{aligned}
> \tag{5}$$
>
> [Figure 1](#fig-mixing-weights) stacks the two weighted components. The area of each part is its mixing weight.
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
> > [![A wide low block of height three eighths from 0 to 2, with a narrow block of height one quarter on top of it from 0 to 1.](mixture-distributions_files/figure-html/mixing-weights-plot-1.png)](mixture-distributions_files/figure-html/mixing-weights-plot-1.png "Figure 1: The mixture density is the top edge of the stack.")
> >
> > Figure 1: The [mixture density](#def-mixture) is the top edge of the stack.

> **NOTE:**
>
> **Theorem 1 (A mixture is the density of a two-stage random variable)**
>
> Let ${\mathbb{p}_{\text{mix}}}$ be the [mixture](#def-mixture) of the [densities](random-variables.llms.md#def-pdf) ${\mathbb{p}_1}, \ldots, {\mathbb{p}_K}$ with [mixing weights](#def-mixing-weights) $w_1, \ldots, w_K$. Let $C$ be a [discrete random variable](random-variables.llms.md#def-discrete-rv), and let $X$ be a [continuous random variable](random-variables.llms.md#def-continuous-rv). Let the value at $c$ and $x$ of their [joint density-mass function](joint-conditional.llms.md#def-joint-density-mass) be the $c$th mixing weight times the $c$th [component](#def-mixture-component) at $x$, for every $c \in {\mathopen{}\left\{1, \ldots, K\right\}\mathclose{}}$:
>
> $${\mathbb{p}\mathopen{}\left(C = c,\, X = x\right)\mathclose{}} = w_c \, {\mathbb{p}_c}(x)
> \tag{6}$$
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
> && \text{(marginal PMF, }\href{#eq-mixture-two-stage}{\text{Equation~6}}\text{)}
> \\&= w_c \cdot\int_{-\infty}^{\infty} {\mathbb{p}_c}(x)\,dx
> && \text{(constant factor)}
> \\&= w_c
> && \text{(} {\mathbb{p}_c} \text{ is a density)}
> \end{aligned}
> \tag{7}$$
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
> && \text{(}\href{#eq-mixture-two-stage}{\text{Equation~6}}\text{, }\href{#eq-mixture-label}{\text{Equation~7}}\text{)}
> \\&= {\mathbb{p}_c}(x)
> && \text{(cancel } w_c \text{)}
> \end{aligned}
> \tag{8}$$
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
> \tag{9}$$
>
> The [mixture](#def-mixture) is also non-negative, because every weight and every component is non-negative. So it is a [density](random-variables.llms.md#def-pdf) of $X$.

> **NOTE:**
>
> *Remark*. [Theorem 1](#thm-mixture-two-stage) describes how to generate a draw from a mixture: first draw a component label $C$ with $\mathbb{P}(C = c) = w_c$, then draw $X$ from the component density ${\mathbb{p}_C}$. In applications, $C$ is often an unobserved [subpopulation](https://morrison-lab.github.io/sds/exploratory-descriptive.html#def-subpopulation), such as a disease subtype. Mixtures of multivariate densities, such as mixtures of [multivariate normal densities](multivariate-gaussian.llms.md#def-mvn) (Gaussian mixture models), work the same way, with $p$-variable densities in place of densities on $\mathbb{R}$. The mixture is then the density of a [random vector](random-vectors.llms.md#def-random-vector). By the [corollary](https://morrison-lab.github.io/mcs/chapters/direct-proof.html#def-corollary) [A marginal density is a weighted sum of conditional densities](random-vectors.llms.md#cor-total-prob-density), with the component label as the [discrete variable](random-variables.llms.md#def-discrete-rv), the [mixture density](#def-mixture) is the [sum](https://morrison-lab.github.io/mds/algebra-sums.html#def-summation) of the component densities, each multiplied by the [probability](probability-basics.llms.md#def-probability) of its label.

> **NOTE:**
>
> **Theorem 2 (The mean of a mixture is the weighted mean of the component means)** If $X$ has density ${\mathbb{p}_{\text{mix}}}$ ([Definition 1](#def-mixture)), and each component ${\mathbb{p}_c}$ has a defined mean $\mu_c = \int_{-\infty}^{\infty} x \, {\mathbb{p}_c}(x)\,dx$, then:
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
> \tag{10}$$
>
> The first step is the [expectation of a continuous random variable](expectation.llms.md#cor-expectation-continuous).

> **NOTE:**
>
> **Theorem 3 (The conditional probability of a component is its share of the mixture density)**
>
> Let $C$ and $X$ be the number of the [component](#def-mixture-component) and the value in [Theorem 1](#thm-mixture-two-stage), and let $x$ be a value where the [mixture density](#def-mixture) ${\mathbb{p}_{\text{mix}}}(x)$ is positive. Then the [conditional probability](conditional-expectation.llms.md#def-cond-mixed-pmf) ${{\mathbb{P}\mathopen{}\left(C = c \mid X = x\right)\mathclose{}}}$ of a component is the [term](https://morrison-lab.github.io/mds/algebra-sums.html#def-term) of that component in ${\mathbb{p}_{\text{mix}}}(x)$ divided by ${\mathbb{p}_{\text{mix}}}(x)$:
>
> $${{\mathbb{P}\mathopen{}\left(C = c \mid X = x\right)\mathclose{}}} = \frac{w_c \, {\mathbb{p}_c}(x)}{\sum_{k=1}^{K} w_k \, {\mathbb{p}_k}(x)}
> \tag{11}$$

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
> && \text{(}\href{#eq-mixture-two-stage}{\text{Equation~6}}\text{)}
> \end{aligned}
> \tag{12}$$
>
> The [denominator](https://morrison-lab.github.io/mds/algebra-sums.html#def-denominator) of the last line is ${\mathbb{p}_{\text{mix}}}(x)$, which is positive.

> **NOTE:**
>
> *Remark*. [Theorem 3](#thm-mixture-posterior) has the form of [Bayes’ theorem](probability-basics.llms.md#thm-bayes), with densities in place of some probabilities: the prior probability $w_c$ of component $c$ is multiplied by the component density ${\mathbb{p}_c}(x)$ at the [observed value](random-variables.llms.md#def-realization) $x$ and divided by the overall density ${\mathbb{p}_{\text{mix}}}(x)$, which plays the role of the [law of total probability](probability-basics.llms.md#thm-total-prob-conditional).

> **NOTE:**
>
> **Definition 4 (Responsibility of a mixture component)** In the setting of [Theorem 3](#thm-mixture-posterior), the **responsibility** of [component](#def-mixture-component) $c$ for $x$ is the [conditional probability mass](conditional-expectation.llms.md#def-cond-mixed-pmf) of that component given $x$ [\[2, in section 9.2, equation 9.13, p. 432\]](#ref-bishop2006prml):
>
> $$\text{responsibility of } c \text{ for } x \stackrel{\text{def}}{=}{\mathbb{P}\mathopen{}\left(C = c \mid X = x\right)\mathclose{}}.
> \tag{13}$$

> **NOTE:**
>
> **Example 2 (A two-component normal mixture)**
>
> Let ${\mathbb{p}_1}$ be the ${\operatorname{N}\mathopen{}\left(0, 1\right)\mathclose{}}$ density and ${\mathbb{p}_2}$ the ${\operatorname{N}\mathopen{}\left(6, 1\right)\mathclose{}}$ density, with mixing weights $w_1 = 0.3$ and $w_2 = 0.7$, and let $X$ have density ${\mathbb{p}_{\text{mix}}} = 0.3\,{\mathbb{p}_1} + 0.7\,{\mathbb{p}_2}$. [Figure 2](#fig-mixture-gaussian) plots ${\mathbb{p}_{\text{mix}}}$.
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
> > [![A curve over x from minus 3 to 9 with two bell-shaped peaks, a lower one at 0 and a taller one at 6, and a trough near zero density around 3. A dashed vertical line at 4.2 marks the mean, on the left slope of the taller peak, where the density is low.](mixture-distributions_files/figure-html/fig-mixture-gaussian-1.png)](mixture-distributions_files/figure-html/fig-mixture-gaussian-1.png "Figure 2: Density of the two-component normal mixture with weights 0.3 on N(0, 1) and 0.7 on N(6, 1); the dashed line marks the mean, 4.2")
> >
> > Figure 2: Density of the two-component normal mixture with weights 0.3 on N(0, 1) and 0.7 on N(6, 1); the dashed line marks the mean, 4.2
>
> - **Mean.** By [Theorem 2](#thm-mixture-mean) and the [normal means](random-variables.llms.md#thm-normal-moments),
>
>   $$\begin{aligned}
>   {\mathbb{E}\mathopen{}\left[X\right]\mathclose{}} &= 0.3 \cdot 0 + 0.7 \cdot 6 \\
>   &= 4.2.
>   \end{aligned}$$
>
> - **Density.** ${\mathbb{p}_{\text{mix}}}$ has peaks near the two component means, ${\mathbb{p}_{\text{mix}}}(0) \approx 0.120$ and ${\mathbb{p}_{\text{mix}}}(6) \approx 0.279$, with a trough between them, ${\mathbb{p}_{\text{mix}}}(3) \approx 0.004$. The density at the mean, ${\mathbb{p}_{\text{mix}}}(4.2) \approx 0.055$, is less than half its value at either peak.
>
> - **Responsibilities.** The value $x = 3$ is halfway between the two component means, and the two components have the same [variance](variance-covariance.llms.md#def-variance). So ${\mathbb{p}_1}(3) = {\mathbb{p}_2}(3)$, and [Theorem 3](#thm-mixture-posterior) gives:
>
>   $$\begin{aligned}
>   {{\mathbb{P}\mathopen{}\left(C = 2 \mid X = 3\right)\mathclose{}}}
>   &= \frac{0.7\,{\mathbb{p}_2}(3)}{0.3\,{\mathbb{p}_1}(3) + 0.7\,{\mathbb{p}_2}(3)}
>   && \text{(}\href{#eq-mixture-posterior}{\text{Equation~11}}\text{)}
>   \\&= \frac{0.7}{0.3 + 0.7}
>   && \text{(cancel } {\mathbb{p}_1}(3) = {\mathbb{p}_2}(3) \text{)}
>   \\&= 0.7
>   && \text{(add)}
>   \end{aligned}
>   \tag{14}$$
>
>   This [probability](probability-basics.llms.md#def-probability) is the [mixing weight](#def-mixing-weights) of the second component, so the value $3$ says nothing about which [component](#def-mixture-component) it came from. At $x = 4.2$, [Equation 11](#eq-mixture-posterior) gives ${{\mathbb{P}\mathopen{}\left(C = 2 \mid X = 4.2\right)\mathclose{}}} \approx 0.9997$.

> **NOTE:**
>
> *Remark*. [Example 2](#exm-mixture-gaussian) shows that the mean of a mixture can fall where an [observed value](random-variables.llms.md#def-realization) is unlikely to land, so a single normal distribution fitted to such data would describe them poorly.

> **NOTE:**
>
> **Example 3 (The fuel economy of cars as a mixture)** Pick one of the models with 4, 6, or 8 cylinders in the Auto data from the [car model](probability-basics.llms.md#exm-random-experiment) example [at random](probability-basics.llms.md#def-random-choice). Let $C$ be its number of cylinders, and let $X$ be its fuel economy in miles per gallon (mpg). Model $X$ as a [mixture](#def-mixture) with one [component](#def-mixture-component) for each number of cylinders:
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
> - **Density.** [Figure 3](#fig-mixture-mpg) compares the mixture with the data. The component for 8 cylinders makes the peak near 16 mpg, and the component for 4 cylinders makes the long right side.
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
> > [![Histogram of fuel economy from 7.5 to 47.5 mpg with four curves. The solid black curve, the mixture, peaks near 16 mpg and falls slowly to the right. Below it are the three weighted components: a narrow one for 8 cylinders with its peak at 15, a low one for 6 cylinders with its peak at 20, and a wide one for 4 cylinders with its peak at 29.](mixture-distributions_files/figure-html/mixture-mpg-py-1.png)](mixture-distributions_files/figure-html/mixture-mpg-py-1.png "Figure 3: The fuel economy of the models with 4, 6, or 8 cylinders, with the mixture density and its three weighted components.")
> >
> > ## R
> >
> > [![Histogram of fuel economy from 7.5 to 47.5 mpg with four curves. The solid black curve, the mixture, peaks near 16 mpg and falls slowly to the right. Below it are the three weighted components: a narrow one for 8 cylinders with its peak at 15, a low one for 6 cylinders with its peak at 20, and a wide one for 4 cylinders with its peak at 29.](mixture-distributions_files/figure-html/mixture-mpg-r-3.png)](mixture-distributions_files/figure-html/mixture-mpg-r-3.png "Figure 3: The fuel economy of the models with 4, 6, or 8 cylinders, with the mixture density and its three weighted components.")
> >
> > Figure 3: The fuel economy of the models with 4, 6, or 8 cylinders, with the [mixture density](#def-mixture) and its three weighted [components](#def-mixture-component).

# 2 The Negative-Binomial distribution

> **NOTE:**
>
> **Definition 5 (Negative binomial distribution)** A [random variable](random-variables.llms.md#def-random-variable) $Y$ has the **negative binomial [distribution](random-variables.llms.md#def-distribution)** with mean $\mu> 0$ and overdispersion parameter $\rho> 0$, written $Y \sim \operatorname{NegBin}(\mu, \rho)$ [\[3\]](#ref-wikipedia_negative_binomial_distribution), if, for $y \in {\mathopen{}\left\{0, 1, 2, \dots\right\}\mathclose{}}$:
>
> $$\mathbb{P}(Y=y)
> \stackrel{\text{def}}{=}\frac{\mu^y}{y!}
> \cdot \frac{\Gamma(\rho+ y)}{\Gamma(\rho) \cdot (\rho+ \mu)^y}
> \cdot \mathopen{}\left(1+\frac{\mu}{\rho}\right)\mathclose{}^{-\rho}$$
>
> where $\Gamma$ is the [gamma function](https://morrison-lab.github.io/mds/calculus-ftc.html#def-gamma-function), which satisfies $\Gamma(x) = (x-1)!$ for positive integers $x$.

> **NOTE:**
>
> **Theorem 4 (The negative binomial converges to the Poisson)** Let the population [mean](expectation.llms.md#def-expectation) be $\mu> 0$, and let $Y_\rho\sim \operatorname{NegBin}(\mu, \rho)$. Then for each $y \in {\mathopen{}\left\{0, 1, 2, \dots\right\}\mathclose{}}$, as $\rho\rightarrow \infty$, the [negative binomial](#def-nb) [PMF](random-variables.llms.md#def-pmf) [converges](https://morrison-lab.github.io/mds/algebra-polynomials.html#def-convergent-sequence) to the [Poisson](distributions.llms.md#def-poisson) [PMF](distributions.llms.md#eq-pois-pmf):
>
> $$\lim_{\rho\rightarrow \infty} \mathbb{P}(Y_\rho= y) = \frac{\mu^{y} e^{-\mu}}{y!}$$

> **NOTE:**
>
> *Proof*. Choose a value $y$ of $Y_\rho$. In [Definition 5](#def-nb), the first factor $\mu^y / y!$ does not depend on $\rho$. For the second factor, $\Gamma(\rho+ y) = \Gamma(\rho) \prod_{k=0}^{y-1} (\rho+ k)$, by applying $\Gamma(x + 1) = x\,\Gamma(x)$ $y$ times (for $y = 0$, the product is empty and equals 1), so:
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
> **Theorem 5 (Mean and variance of the negative binomial distribution)** If $Y \sim \operatorname{NegBin}(\mu, \rho)$, then:
>
> - $\mathbb{E}[Y] = \mu$
> - ${\operatorname{Var}\mathopen{}\left(Y\right)\mathclose{}} = \mu+ \frac{\mu^2}{\rho} > \mu$

> **NOTE:**
>
> *Proof*. The negative binomial distribution is a gamma mixture of Poisson distributions: if $\Lambda$ has the gamma density $g({\lambda}) = \frac{(\rho/\mu)^\rho}{\Gamma(\rho)} {\lambda}^{\rho- 1} e^{-\rho{\lambda}/\mu}$ for ${\lambda}> 0$, which has mean $\mu$ and variance $\mu^2/\rho$ [\[4\]](#ref-CaseBerg01), and $Y \mid \Lambda= {\lambda}\sim \operatorname{Pois}({\lambda})$, then $Y \sim \operatorname{NegBin}(\mu, \rho)$. To check this, integrate the joint density over ${\lambda}$:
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
> ([Theorem: Mean and variance of the Poisson distribution](distributions.llms.md#thm-poisson-properties)):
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
> **Example 4 (Overdispersion relative to the Poisson)** With $\mu= 4$ and $\rho= 2$,
>
> $$\begin{aligned}
> {\operatorname{Var}\mathopen{}\left(Y\right)\mathclose{}} &= 4 + 16/2 \\
> &= 12,
> \end{aligned}$$
>
> three times the variance of a $\operatorname{Pois}(4)$ count with the same mean.

> **NOTE:**
>
> **Example 5 (The negative binomial as a continuous mixture)** The [negative binomial distribution](#def-nb) is a mixture of Poisson distributions with a continuum of components, one for each mean ${\lambda}> 0$: its PMF is $\mathbb{P}(Y = y) = \int_0^\infty g({\lambda})\,\frac{{\lambda}^y e^{-{\lambda}}}{y!}\,d{\lambda}$, where the gamma density $g$ plays the role of the mixing weights and the integral replaces the sum in [Definition 1](#def-mixture) (see the proof of [Theorem 5](#thm-nb)).

> **NOTE:**
>
> **Exercise 1 (Choosing a distribution for a research question)** A clinic wants to describe the number of emergency visits it receives each week.
>
> Which [distribution](random-variables.llms.md#def-distribution) fits this research question, and why?

> **NOTE:**
>
> *Solution 1*. A weekly visit count is a non-negative whole number with no largest value. The [Poisson distribution](distributions.llms.md#def-poisson) is a natural first choice for such a count, because its values are $0, 1, 2, \ldots$. A [Bernoulli](random-variables.llms.md#def-bernoulli) variable takes only the values $0$ and $1$, and a [Gaussian](random-variables.llms.md#def-normal) count can be negative or fractional, so neither matches the weekly count.
>
> If the weekly counts vary more than a [Poisson](distributions.llms.md#def-poisson) count allows, the [negative binomial distribution](#def-nb) is the next candidate.

# Definitions on this page

- [Definition 1 (Mixture density)](#def-mixture)
- [Definition 2 (Mixture component)](#def-mixture-component)
- [Definition 3 (Mixing weights)](#def-mixing-weights)
- [Definition 4 (Responsibility of a mixture component)](#def-responsibility)
- [Definition 5 (Negative binomial distribution)](#def-nb)

# References

\[1\]

Wikipedia contributors, “Mixture distribution — Wikipedia, the free encyclopedia.” 2026. Available: <https://en.wikipedia.org/wiki/Mixture_distribution>

\[2\]

C. M. Bishop, *Pattern recognition and machine learning*. in Information science and statistics. New York: Springer, 2006.

\[3\]

Wikipedia contributors, “Negative binomial distribution — Wikipedia, the free encyclopedia.” 2026. Available: <https://en.wikipedia.org/wiki/Negative_binomial_distribution>

\[4\]

G. Casella and R. Berger, *Statistical inference*, 2nd ed. Cengage Learning, 2002. Available: <https://www.cengage.com/c/statistical-inference-2e-casella-berger/9780534243128/>

Back to top
