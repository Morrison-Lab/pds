# Mixture distributions

Code

- [Show All Code](javascript:void(0))

- [Hide All Code](javascript:void(0))

- 

  ------------------------------------------------------------------------

- [View Source](javascript:void(0))

Published

Last modified: 2027-01-01 04:30:12 (PST)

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
> *Remark*. [Theorem 1](#thm-mixture-two-stage) describes how to generate a draw from a [mixture](#def-mixture): first draw a [component](#def-mixture-component) [label](https://morrison-lab.github.io/mcs/chapters/subsets.html#def-label) $C$ with $\mathbb{P}(C = c) = w_c$, then draw $X$ from the component [density](random-variables.llms.md#def-pdf) ${\mathbb{p}_C}$. In applications, $C$ is often an unobserved [subpopulation](https://morrison-lab.github.io/sds/exploratory-descriptive.html#def-subpopulation), such as a disease subtype. Mixtures of multivariate densities, such as mixtures of [multivariate normal densities](multivariate-gaussian.llms.md#def-mvn) (Gaussian mixture models), work the same way, with $p$-variable densities in place of densities on $\mathbb{R}$. The mixture is then the density of a [random vector](random-vectors.llms.md#def-random-vector). By the [corollary](https://morrison-lab.github.io/mcs/chapters/direct-proof.html#def-corollary) [A marginal density is a weighted sum of conditional densities](random-vectors.llms.md#cor-total-prob-density), with the component label as the [discrete variable](random-variables.llms.md#def-discrete-rv), the [mixture density](#def-mixture) is the [sum](https://morrison-lab.github.io/mds/algebra-sums.html#def-summation) of the component densities, each multiplied by the [probability](probability-basics.llms.md#def-probability) of its label.

> **NOTE:**
>
> **Theorem 2 (The mean of a mixture is the weighted mean of the component means)**
>
> Let $X$ have the [mixture density](#def-mixture) ${\mathbb{p}_{\text{mix}}}$, and let each [component](#def-mixture-component) ${\mathbb{p}_c}$ have a defined mean $\mu_c = \int_{-\infty}^{\infty} x \, {\mathbb{p}_c}(x)\,dx$. Then the [mean](expectation.llms.md#def-expectation) of $X$ is the [weighted sum](https://morrison-lab.github.io/lads/linear-algebra-vectors.html#def-weighted-sum) of the [means](expectation.llms.md#def-expectation) $\mu_c$ of the components, where $w_c$ is the weight of component $c$ in the mixture density:
>
> $${\mathbb{E}\mathopen{}\left[X\right]\mathclose{}} = \sum_{c=1}^{K} w_c \, \mu_c
> \tag{10}$$

> **NOTE:**
>
> *Proof*. The [integral](https://morrison-lab.github.io/mds/measures-integrals.html#def-integral) defining ${\mathbb{E}\mathopen{}\left[X\right]\mathclose{}}$ [converges absolutely](https://morrison-lab.github.io/mds/measures-integrals.html#def-absolutely-integrable), because $\int_{-\infty}^\infty \mathopen{}\left|x\right|\mathclose{} \, {\mathbb{p}_{\text{mix}}}(x)\,dx = \sum_{c=1}^{K} w_c \int_{-\infty}^\infty \mathopen{}\left|x\right|\mathclose{} \, {\mathbb{p}_c}(x)\,dx$, a [sum](https://morrison-lab.github.io/mds/algebra-sums.html#def-summation) of [finitely many](https://morrison-lab.github.io/mcs/chapters/cardinality.html#def-finite-set) [real numbers](https://morrison-lab.github.io/mcs/chapters/sets.html#def-real-numbers). Then:
>
> $$\begin{aligned}
> {\mathbb{E}\mathopen{}\left[X\right]\mathclose{}}
> &= \int_{-\infty}^{\infty} x \, {\mathbb{p}_{\text{mix}}}(x)\,dx
> && \text{(expectation from a density)} \\
> &= \int_{-\infty}^{\infty} x \sum_{c=1}^{K} w_c \, {\mathbb{p}_c}(x)\,dx
> && \text{(definition of a mixture)} \\
> &= \sum_{c=1}^{K} w_c \int_{-\infty}^{\infty} x \, {\mathbb{p}_c}(x)\,dx
> && \text{(integral of a finite sum)} \\
> &= \sum_{c=1}^{K} w_c \, \mu_c
> && \text{(definition of } \mu_c \text{)}
> \end{aligned}
> \tag{11}$$
>
> The first equality is the [expectation of a continuous random variable](expectation.llms.md#cor-expectation-continuous).

> **NOTE:**
>
> **Theorem 3 (The conditional probability of a component is its share of the mixture density)**
>
> Let $C$ and $X$ be the number of the [component](#def-mixture-component) and the value in [Theorem 1](#thm-mixture-two-stage), and let $x$ be a value where the [mixture density](#def-mixture) ${\mathbb{p}_{\text{mix}}}(x)$ is positive. Then the [conditional probability](conditional-expectation.llms.md#def-cond-mixed-pmf) ${{\mathbb{P}\mathopen{}\left(C = c \mid X = x\right)\mathclose{}}}$ of a component is the [term](https://morrison-lab.github.io/mds/algebra-sums.html#def-term) of that component in ${\mathbb{p}_{\text{mix}}}(x)$ divided by ${\mathbb{p}_{\text{mix}}}(x)$:
>
> $${{\mathbb{P}\mathopen{}\left(C = c \mid X = x\right)\mathclose{}}} = \frac{w_c \, {\mathbb{p}_c}(x)}{\sum_{k=1}^{K} w_k \, {\mathbb{p}_k}(x)}
> \tag{12}$$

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
> \tag{13}$$
>
> The [denominator](https://morrison-lab.github.io/mds/algebra-sums.html#def-denominator) of the last line is ${\mathbb{p}_{\text{mix}}}(x)$, which is positive.

> **NOTE:**
>
> *Remark*. [Theorem 3](#thm-mixture-posterior) has the form of [Bayes’ theorem](probability-basics.llms.md#thm-bayes), with [densities](random-variables.llms.md#def-pdf) in place of some [probabilities](probability-basics.llms.md#def-probability): the [prior probability](probability-basics.llms.md#def-prior-probability) $w_c$ of [component](#def-mixture-component) $c$ is multiplied by the component density ${\mathbb{p}_c}(x)$ at the [observed value](random-variables.llms.md#def-realization) $x$ and divided by the overall density ${\mathbb{p}_{\text{mix}}}(x)$, which plays the role of the [law of total probability](probability-basics.llms.md#thm-total-prob-conditional).

> **NOTE:**
>
> **Definition 4 (Responsibility of a mixture component)** In the setting of [Theorem 3](#thm-mixture-posterior), the **responsibility** of [component](#def-mixture-component) $c$ for $x$ is the [conditional probability mass](conditional-expectation.llms.md#def-cond-mixed-pmf) of that component given $x$ [\[2, in section 9.2, equation 9.13, p. 432\]](#ref-bishop2006prml):
>
> $$\text{responsibility of } c \text{ for } x \stackrel{\text{def}}{=}{\mathbb{P}\mathopen{}\left(C = c \mid X = x\right)\mathclose{}}.
> \tag{14}$$

> **NOTE:**
>
> **Example 2 (A two-component normal mixture)**
>
> Let ${\mathbb{p}_1}$ be the ${\operatorname{N}\mathopen{}\left(0, 1\right)\mathclose{}}$ [density](random-variables.llms.md#def-pdf) and ${\mathbb{p}_2}$ the ${\operatorname{N}\mathopen{}\left(6, 1\right)\mathclose{}}$ density, with [mixing weights](#def-mixing-weights) $w_1 = 0.3$ and $w_2 = 0.7$, and let $X$ have density ${\mathbb{p}_{\text{mix}}} = 0.3\,{\mathbb{p}_1} + 0.7\,{\mathbb{p}_2}$. [Figure 2](#fig-mixture-gaussian) plots ${\mathbb{p}_{\text{mix}}}$.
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
> - **Density.** ${\mathbb{p}_{\text{mix}}}$ has peaks near the two [component](#def-mixture-component) means, ${\mathbb{p}_{\text{mix}}}(0) \approx 0.120$ and ${\mathbb{p}_{\text{mix}}}(6) \approx 0.279$, with a trough between them, ${\mathbb{p}_{\text{mix}}}(3) \approx 0.004$. The density at the mean, ${\mathbb{p}_{\text{mix}}}(4.2) \approx 0.055$, is less than half its value at either peak.
>
> - **[Responsibilities](#def-responsibility).** The value $x = 3$ is halfway between the two component means, and the two components have the same [variance](variance-covariance.llms.md#def-variance). So ${\mathbb{p}_1}(3) = {\mathbb{p}_2}(3)$, and [Theorem 3](#thm-mixture-posterior) gives:
>
>   $$\begin{aligned}
>   {{\mathbb{P}\mathopen{}\left(C = 2 \mid X = 3\right)\mathclose{}}}
>   &= \frac{0.7\,{\mathbb{p}_2}(3)}{0.3\,{\mathbb{p}_1}(3) + 0.7\,{\mathbb{p}_2}(3)}
>   && \text{(}\href{#eq-mixture-posterior}{\text{Equation~12}}\text{)}
>   \\&= \frac{0.7}{0.3 + 0.7}
>   && \text{(cancel } {\mathbb{p}_1}(3) = {\mathbb{p}_2}(3) \text{)}
>   \\&= 0.7
>   && \text{(add)}
>   \end{aligned}
>   \tag{15}$$
>
>   This [probability](probability-basics.llms.md#def-probability) is the [mixing weight](#def-mixing-weights) of the second component, so the value $3$ says nothing about which [component](#def-mixture-component) it came from. At $x = 4.2$, [Equation 12](#eq-mixture-posterior) gives ${{\mathbb{P}\mathopen{}\left(C = 2 \mid X = 4.2\right)\mathclose{}}} \approx 0.9997$.

> **NOTE:**
>
> *Remark*. [Example 2](#exm-mixture-gaussian) shows that the mean of a [mixture](#def-mixture) can fall where an [observed value](random-variables.llms.md#def-realization) is unlikely to land, so a single [Gaussian distribution](random-variables.llms.md#def-normal) with the mean and [variance](variance-covariance.llms.md#def-variance) of such data would describe them poorly.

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
> - **[Responsibilities](#def-responsibility).** Suppose that a model gets 20 mpg. [The probability of each number of cylinders is that component’s responsibility](#thm-mixture-posterior). The largest [responsibility](#def-responsibility) is 57%, for 6 cylinders. Among the 45 models that get between 19 and 21 mpg, 64% have 6 cylinders.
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

# 2 The negative binomial distribution

> **NOTE:**
>
> **Definition 5 (Negative binomial distribution)** A [random variable](random-variables.llms.md#def-random-variable) $Y$ has the **negative binomial [distribution](random-variables.llms.md#def-distribution)** with mean $\mu> 0$ and overdispersion parameter $\rho> 0$, written $Y \sim \operatorname{NegBin}(\mu, \rho)$ [\[3\]](#ref-wikipedia_negative_binomial_distribution), if, for $y \in {\mathopen{}\left\{0, 1, 2, \dots\right\}\mathclose{}}$:
>
> $$\mathbb{P}(Y=y)
> \stackrel{\text{def}}{=}\frac{\mu^y}{y!}
> \cdot \frac{\Gamma(\rho+ y)}{\Gamma(\rho) \cdot (\rho+ \mu)^y}
> \cdot \mathopen{}\left(1+\frac{\mu}{\rho}\right)\mathclose{}^{-\rho}$$
>
> where $\Gamma$ is the [gamma function](https://morrison-lab.github.io/mds/calculus-ftc.html#def-gamma-function), which satisfies $\Gamma(x) = (x-1)!$ for [positive integers](https://morrison-lab.github.io/mcs/chapters/sets.html#def-positive-integer) $x$.

> **NOTE:**
>
> **Theorem 4 (The negative binomial converges to the Poisson)**
>
> Let the population [mean](expectation.llms.md#def-expectation) be $\mu> 0$, and let $Y_\rho\sim \operatorname{NegBin}(\mu, \rho)$. Then for each $y \in {\mathopen{}\left\{0, 1, 2, \dots\right\}\mathclose{}}$, as $\rho\rightarrow \infty$, the [negative binomial](#def-nb) [PMF](random-variables.llms.md#def-pmf) [converges](https://morrison-lab.github.io/mds/algebra-polynomials.html#def-convergent-sequence) to the [Poisson](distributions.llms.md#def-poisson) [PMF](distributions.llms.md#eq-pois-pmf):
>
> $$\lim_{\rho\rightarrow \infty} \mathbb{P}(Y_\rho= y) = \frac{\mu^{y} e^{-\mu}}{y!} \tag{16}$$

> **NOTE:**
>
> *Proof*. Choose a value $y$ of $Y_\rho$. In [Definition 5](#def-nb), the first factor $\mu^y / y!$ does not depend on $\rho$. For the second factor, $\Gamma(\rho+ y) = \Gamma(\rho) \prod_{k=0}^{y-1} (\rho+ k)$, by applying $\Gamma(x + 1) = x\,\Gamma(x)$ $y$ times (for $y = 0$, the product is empty and equals 1), so:
>
> $$\begin{aligned}
> \frac{\Gamma(\rho+ y)}{\Gamma(\rho) \cdot (\rho+ \mu)^y}
> &= \frac{\Gamma(\rho) \prod_{k=0}^{y-1} (\rho+ k)}{\Gamma(\rho) \cdot (\rho+ \mu)^y}
> && \text{(product for } \Gamma(\rho+ y) \text{)} \\
> &= \prod_{k=0}^{y-1} \frac{\rho+ k}{\rho+ \mu}
> && \text{(cancel } \Gamma(\rho) \text{)} \\
> &= \prod_{k=0}^{y-1} \frac{1 + k/\rho}{1 + \mu/\rho}
> && \text{(divide by } \rho\text{)} \\
> &\rightarrow \prod_{k=0}^{y-1} \frac{1 + 0}{1 + 0}
> && \text{(limit of each factor)} \\
> &= 1
> && \text{(simplify)}
> \end{aligned}
> \tag{17}$$
>
> The fourth line uses that there are only $y$ factors, and that both $k/\rho$ and $\mu/\rho$ tend to $0$.
>
> For the third factor, let $x \stackrel{\text{def}}{=}\mu/\rho$. Then $\rho= \mu/x$, and $x \rightarrow 0$ as $\rho\rightarrow \infty$. The [limit](https://morrison-lab.github.io/mds/calculus-derivatives.html#def-limit) of $\log(1 + x)/x$ as $x \rightarrow 0$ is the [derivative](https://morrison-lab.github.io/mds/calculus-derivatives.html#def-derivative) of $\log(1 + x)$ at $x = 0$, which is $1$:
>
> $$\begin{aligned}
> \log\mathopen{}\left(\mathopen{}\left(1 + \frac{\mu}{\rho}\right)\mathclose{}^{-\rho}\right)\mathclose{}
> &= -\rho\log\mathopen{}\left(1 + \frac{\mu}{\rho}\right)\mathclose{}
> && (\text{log of a power}) \\
> &= -\mu\cdot \frac{\log(1 + x)}{x}
> && (\text{substitute } \rho= \mu/x) \\
> &\rightarrow -\mu\cdot 1
> && \text{(limit of } \log(1 + x)/x \text{)} \\
> &= -\mu
> && (\text{simplify})
> \end{aligned}
> \tag{18}$$
>
> so, since the [exponential function](https://morrison-lab.github.io/mds/algebra-exponentials.html#def-exponential-function) is [continuous](https://morrison-lab.github.io/mds/calculus-integration.html#def-continuous), $\mathopen{}\left(1 + \mu/\rho\right)\mathclose{}^{-\rho} \rightarrow {\operatorname{exp}\mathopen{}\left\{-\mu\right\}\mathclose{}}$. Each of the three factors has a [limit](https://morrison-lab.github.io/mds/calculus-derivatives.html#def-limit), so their product does too:
>
> $$\begin{aligned}
> \lim_{\rho\rightarrow \infty} \mathbb{P}(Y_\rho= y)
> &= \frac{\mu^y}{y!} \cdot 1 \cdot {\operatorname{exp}\mathopen{}\left\{-\mu\right\}\mathclose{}}
> && \text{(limit of a product)} \\
> &= \frac{\mu^{y} e^{-\mu}}{y!}
> && (\text{rearrange})
> \end{aligned}
> \tag{19}$$
>
> which is the $\operatorname{Pois}(\mu)$ [PMF](random-variables.llms.md#def-pmf).

> **NOTE:**
>
> **Theorem 5 (A gamma mixture of Poisson distributions is a negative binomial distribution)**
>
> Let the mean $\mu$ and the overdispersion parameter $\rho$ be positive numbers. Let the [random variable](random-variables.llms.md#def-random-variable) $\Lambda$ have the [gamma distribution](distributions.llms.md#def-gamma) with shape $\rho$ and [rate](distributions.llms.md#def-event-rate) $\rho/ \mu$. Let $Y$ be a random variable whose [conditional distribution](joint-conditional.llms.md#def-cond-distribution) given $\Lambda= {\lambda}$ is the [Poisson distribution](distributions.llms.md#def-poisson) with mean ${\lambda}$, for every positive number ${\lambda}$. Then $Y$ has the [negative binomial distribution](#def-nb) with mean $\mu$ and overdispersion parameter $\rho$:
>
> $$Y \sim \operatorname{NegBin}(\mu, \rho)
> \tag{20}$$

> **NOTE:**
>
> *Proof*. Let $y$ be a [non-negative integer](https://morrison-lab.github.io/mcs/chapters/sets.html#def-nonnegative-integers). The [joint density-mass function](joint-conditional.llms.md#def-joint-density-mass) of $Y$ and $\Lambda$ is the [Poisson](distributions.llms.md#def-poisson) [mass](random-variables.llms.md#def-pmf) at $y$ times the [gamma](distributions.llms.md#def-gamma) [density](random-variables.llms.md#def-pdf) at ${\lambda}$:
>
> $$\begin{aligned}
> &{\mathbb{p}\mathopen{}\left(Y = y,\, \Lambda= {\lambda}\right)\mathclose{}}
> \\&= {{\mathbb{P}\mathopen{}\left(Y = y \mid\Lambda= {\lambda}\right)\mathclose{}}} \cdot{\mathbb{p}\mathopen{}\left(\Lambda= {\lambda}\right)\mathclose{}}
> && \text{(conditional PMF)}
> \\&= \frac{{\lambda}^y \text{e}^{-{\lambda}}}{y!} \cdot\frac{(\rho/\mu)^\rho}{\Gamma(\rho)} {\lambda}^{\rho- 1} \text{e}^{-\rho{\lambda}/\mu}
> && \text{(Poisson, gamma)}
> \\&= \frac{(\rho/\mu)^\rho}{y!\,\Gamma(\rho)} \cdot{\lambda}^{y + \rho- 1} \text{e}^{-(1 + \rho/\mu){\lambda}}
> && \text{(collect powers)}
> \end{aligned}
> \tag{21}$$
>
> Let $a = (\rho/\mu)^\rho/ \mathopen{}\left(y!\,\Gamma(\rho)\right)\mathclose{}$ be the first factor, and let $b = 1 + \rho/\mu$. Integrate over ${\lambda}$ with the substitution $u = b{\lambda}$:
>
> $$\begin{aligned}
> &{\mathbb{P}\mathopen{}\left(Y = y\right)\mathclose{}}
> \\&= \int_0^\infty a \cdot{\lambda}^{y + \rho- 1} \text{e}^{-b{\lambda}}\,d{\lambda}
> && \text{(marginal PMF, }\href{#eq-nb-joint}{\text{Equation~21}}\text{)}
> \\&= a \cdot\int_0^\infty \mathopen{}\left(\frac{u}{b}\right)\mathclose{}^{y + \rho- 1} \text{e}^{-u} \cdot\frac{1}{b}\,du
> && \text{(} {\lambda}= u/b \text{)}
> \\&= \frac{a}{b^{y + \rho}} \cdot\int_0^\infty u^{y + \rho- 1} \text{e}^{-u}\,du
> && \text{(collect powers of } b \text{)}
> \\&= \frac{a \cdot\Gamma(y + \rho)}{b^{y + \rho}}
> && \text{(gamma function)}
> \end{aligned}
> \tag{22}$$
>
> Since $b = (\mu+ \rho)/\mu$, the factors that hold $\mu$ and $\rho$ combine:
>
> $$\begin{aligned}
> &\mathopen{}\left(\frac{\rho}{\mu}\right)\mathclose{}^{\rho} \cdot\frac{1}{b^{y + \rho}}
> \\&= \mathopen{}\left(\frac{\rho}{\mu}\right)\mathclose{}^{\rho} \cdot\mathopen{}\left(\frac{\mu}{\mu+ \rho}\right)\mathclose{}^{\rho} \cdot\mathopen{}\left(\frac{\mu}{\mu+ \rho}\right)\mathclose{}^{y}
> && \text{(split the power)}
> \\&= \mathopen{}\left(\frac{\rho}{\mu+ \rho}\right)\mathclose{}^{\rho} \cdot\mathopen{}\left(\frac{\mu}{\mu+ \rho}\right)\mathclose{}^{y}
> && \text{(cancel } \mu\text{)}
> \\&= \mathopen{}\left(1 + \frac{\mu}{\rho}\right)\mathclose{}^{-\rho} \cdot\frac{\mu^y}{(\rho+ \mu)^y}
> && \text{(divide by } \rho\text{)}
> \end{aligned}
> \tag{23}$$
>
> Put this product into [Equation 22](#eq-nb-marginal):
>
> $${\mathbb{P}\mathopen{}\left(Y = y\right)\mathclose{}} = \frac{\mu^y}{y!} \cdot\frac{\Gamma(\rho+ y)}{\Gamma(\rho) \cdot(\rho+ \mu)^y} \cdot\mathopen{}\left(1 + \frac{\mu}{\rho}\right)\mathclose{}^{-\rho}
> \tag{24}$$
>
> This [mass function](random-variables.llms.md#def-pmf) is the one in [Definition 5](#def-nb).

> **NOTE:**
>
> **Example 4 (Counts from people with different means)**
>
> Suppose that the number of colds that a person has in ten years is a [Poisson](distributions.llms.md#def-poisson) count. Suppose also that its mean $\Lambda$ differs from person to person, with a [gamma distribution](distributions.llms.md#def-gamma) of shape $2$ and [rate](distributions.llms.md#def-event-rate) $1/2$. The shape is $\rho$ in [Theorem 5](#thm-nb-gamma-mixture), so $\rho= 2$. The rate is $\rho/\mu$, so $\mu= 4$. The count $Y$ of a person [chosen at random](probability-basics.llms.md#def-random-choice) is then $\operatorname{NegBin}(4, 2)$. [Figure 4](#fig-nb-gamma-mixture) checks this claim with simulated people:
>
> > **NOTE:**
> >
> > Show code
> >
> > ``` downlit
> > set.seed(556)
> > people <- 100000
> > person_means <- rgamma(
> >   people,
> >   shape = 2,
> >   rate = 1 / 2
> > )
> > person_counts <- rpois(people, lambda = person_means)
> > simulated <- tibble::tibble(`Count (y)` = person_counts) |>
> >   dplyr::count(`Count (y)`) |>
> >   dplyr::mutate(Probability = n / people) |>
> >   dplyr::filter(`Count (y)` <= 20)
> >
> > counts <- 0:20
> > nb_mass <- dnbinom(
> >   counts,
> >   size = 2,
> >   mu = 4
> > )
> > poisson_mass <- dpois(counts, lambda = 4)
> > mass_functions <- tibble::tibble(
> >   `Count (y)` = counts,
> >   `Negative binomial` = nb_mass,
> >   Poisson = poisson_mass
> > ) |>
> >   tidyr::pivot_longer(
> >     cols = !`Count (y)`,
> >     names_to = "Distribution",
> >     values_to = "Probability"
> >   )
> >
> > simulated |>
> >   ggplot2::ggplot() +
> >   ggplot2::aes(
> >     x = `Count (y)`,
> >     y = Probability
> >   ) +
> >   ggplot2::geom_col(fill = "gray80") +
> >   ggplot2::geom_point(
> >     data = mass_functions,
> >     mapping = ggplot2::aes(shape = Distribution)
> >   ) +
> >   ggplot2::theme_bw() +
> >   ggplot2::theme(legend.position = "bottom")
> > ```
> >
> > [![Bars show the share of simulated people with each count from 0 to 20. Dots for the negative binomial distribution sit on top of the bars. Triangles for the Poisson distribution are lower than the bars at 0 to 1 and above 8, and higher than the bars at 3 to 6.](mixture-distributions_files/figure-html/unnamed-chunk-5-1.png)](mixture-distributions_files/figure-html/unnamed-chunk-5-1.png "Figure 4: The gray bars show the proportion of 100,000 simulated people with each count. The dots and the triangles are the negative binomial and Poisson mass functions with mean 4.")
> >
> > Figure 4: The gray bars show the [proportion](https://morrison-lab.github.io/mds/algebra-sums.html#def-proportion) of 100,000 simulated people with each count. The dots and the triangles are the [negative binomial](#def-nb) and [Poisson](distributions.llms.md#def-poisson) [mass functions](random-variables.llms.md#def-pmf) with mean $4$.
>
> The simulated counts follow the [negative binomial distribution](#def-nb). They spread wider than a Poisson count with the same mean: people with few colds and people with many colds are both more common.

> **NOTE:**
>
> **Theorem 6 (The variance of a negative binomial count is greater than its mean)**
>
> Let $Y$ have the [negative binomial distribution](#def-nb) $\operatorname{NegBin}(\mu, \rho)$. Then its [mean](expectation.llms.md#def-expectation) is $\mu$:
>
> $${\mathbb{E}\mathopen{}\left[Y\right]\mathclose{}} = \mu
> \tag{25}$$
>
> Its [variance](variance-covariance.llms.md#def-variance) ${\operatorname{Var}\mathopen{}\left(Y\right)\mathclose{}}$ is greater than its mean:
>
> $${\operatorname{Var}\mathopen{}\left(Y\right)\mathclose{}} = \mu+ \frac{\mu^2}{\rho} > \mu
> \tag{26}$$

> **NOTE:**
>
> *Proof*. The [mean](expectation.llms.md#def-expectation) and the [variance](variance-covariance.llms.md#def-variance) depend only on the [distribution](random-variables.llms.md#def-distribution) of $Y$. So let $\Lambda$ have the [gamma distribution](distributions.llms.md#def-gamma) with shape $\rho$ and [rate](distributions.llms.md#def-event-rate) $\rho/\mu$, and let $Y$ be [Poisson](distributions.llms.md#def-poisson) with mean ${\lambda}$ given $\Lambda= {\lambda}$, as in [Theorem 5](#thm-nb-gamma-mixture).
>
> **The mean and the variance of** $\Lambda$. [Corollary: Mean of the gamma distribution](distributions.llms.md#cor-gamma-mean) and [Corollary: Variance of the gamma distribution](distributions.llms.md#cor-gamma-variance) give its mean and its variance:
>
> $$\begin{aligned}
> {\mathbb{E}\mathopen{}\left[\Lambda\right]\mathclose{}}
> &= \frac{\rho}{\rho/ \mu}
> && \text{(shape over rate)}
> \\&= \mu
> && \text{(cancel } \rho\text{)}
> \\ {\operatorname{Var}\mathopen{}\left(\Lambda\right)\mathclose{}}
> &= \frac{\rho}{(\rho/ \mu)^2}
> && \text{(shape over squared rate)}
> \\&= \frac{\mu^2}{\rho}
> && \text{(cancel } \rho\text{)}
> \end{aligned}
> \tag{27}$$
>
> **The count given its mean.** As [Theorem: Mean and variance of the Poisson distribution](distributions.llms.md#thm-poisson-properties) shows, the mean and the variance of a Poisson count are equal, so ${{\mathbb{E}\mathopen{}\left[Y \mid\Lambda\right]\mathclose{}}} = \Lambda$ and ${{\operatorname{Var}\mathopen{}\left(Y \mid\Lambda\right)\mathclose{}}} = \Lambda$. The mean of $Y^2$ given $\Lambda$ is therefore $\Lambda+ \Lambda^2$. The mean of $\Lambda+ \Lambda^2$ is less than infinity, because the mean and the variance of $\Lambda$ are. Since $Y^2 \ge 0$, [Corollary: Joint-distribution form (without independence; corollary of Fubini–Tonelli)](fubini-tonelli.llms.md#cor-fubini-joint) shows that ${\mathbb{E}\mathopen{}\left[Y^2\right]\mathclose{}}$ equals the mean of $\Lambda+ \Lambda^2$. So ${\mathbb{E}\mathopen{}\left[Y^2\right]\mathclose{}}$ is less than infinity, as [Theorem: Law of total variance (conditional variance formula, Eve’s law, variance decomposition formula)](variance-covariance.llms.md#thm-total-variance) needs. Since $\mathopen{}\left|Y\right|\mathclose{} \le 1 + Y^2$, ${\mathbb{E}\mathopen{}\left[\mathopen{}\left|Y\right|\mathclose{}\right]\mathclose{}}$ is also less than infinity, as [Theorem: Law of iterated expectations: the mean of a conditional expectation is the mean](fubini-tonelli.llms.md#thm-lie) needs.
>
> **The mean.** [Theorem: Law of iterated expectations: the mean of a conditional expectation is the mean](fubini-tonelli.llms.md#thm-lie) gives the first equality:
>
> $$\begin{aligned}
> {\mathbb{E}\mathopen{}\left[Y\right]\mathclose{}}
> &= {\mathbb{E}\mathopen{}\left[{{\mathbb{E}\mathopen{}\left[Y \mid\Lambda\right]\mathclose{}}}\right]\mathclose{}}
> && \text{(iterated expectations)}
> \\&= {\mathbb{E}\mathopen{}\left[\Lambda\right]\mathclose{}}
> && \text{(Poisson mean)}
> \\&= \mu
> && \text{(}\href{#eq-nb-gamma-moments}{\text{Equation~27}}\text{)}
> \end{aligned}
> \tag{28}$$
>
> **The variance.** [Theorem: Law of total variance (conditional variance formula, Eve’s law, variance decomposition formula)](variance-covariance.llms.md#thm-total-variance) gives the first equality:
>
> $$\begin{aligned}
> {\operatorname{Var}\mathopen{}\left(Y\right)\mathclose{}}
> &= {\mathbb{E}\mathopen{}\left[{{\operatorname{Var}\mathopen{}\left(Y \mid\Lambda\right)\mathclose{}}}\right]\mathclose{}} + {\operatorname{Var}\mathopen{}\left({{\mathbb{E}\mathopen{}\left[Y \mid\Lambda\right]\mathclose{}}}\right)\mathclose{}}
> && \text{(total variance)}
> \\&= {\mathbb{E}\mathopen{}\left[\Lambda\right]\mathclose{}} + {\operatorname{Var}\mathopen{}\left(\Lambda\right)\mathclose{}}
> && \text{(Poisson variance and mean)}
> \\&= \mu+ \frac{\mu^2}{\rho}
> && \text{(}\href{#eq-nb-gamma-moments}{\text{Equation~27}}\text{)}
> \end{aligned}
> \tag{29}$$
>
> The second term is positive, so the variance is greater than the mean.

> **NOTE:**
>
> **Example 5 (Overdispersion relative to the Poisson)** With $\mu= 4$ and $\rho= 2$,
>
> $$\begin{aligned}
> {\operatorname{Var}\mathopen{}\left(Y\right)\mathclose{}} &= 4 + 16/2 \\
> &= 12,
> \end{aligned}$$
>
> three times the [variance](variance-covariance.llms.md#def-variance) of a $\operatorname{Pois}(4)$ count with the same mean.

> **NOTE:**
>
> **Example 6 (The negative binomial as a continuous mixture)**
>
> Let $Y$ and $\Lambda$ be the variables of [Theorem 5](#thm-nb-gamma-mixture), so that $Y$ has a [negative binomial distribution](#def-nb). Its [mass function](random-variables.llms.md#def-pmf) has the form of a [mixture](#def-mixture), but it combines one [Poisson](distributions.llms.md#def-poisson) mass function for each positive number ${\lambda}$:
>
> $${\mathbb{P}\mathopen{}\left(Y = y\right)\mathclose{}} = \int_0^\infty {\mathbb{p}\mathopen{}\left(\Lambda= {\lambda}\right)\mathclose{}} \cdot{{\mathbb{P}\mathopen{}\left(Y = y \mid\Lambda= {\lambda}\right)\mathclose{}}}\,d{\lambda}
> \tag{30}$$
>
> The [gamma](distributions.llms.md#def-gamma) [density](random-variables.llms.md#def-pdf) ${\mathbb{p}\mathopen{}\left(\Lambda= {\lambda}\right)\mathclose{}}$ plays the role of the [mixing weights](#def-mixing-weights), and the [integral](https://morrison-lab.github.io/mds/measures-integrals.html#def-integral) replaces the [sum](https://morrison-lab.github.io/mds/algebra-sums.html#def-summation) in [Definition 1](#def-mixture).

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

Back to top
