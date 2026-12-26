# Point masses

Code

- [Show All Code](javascript:void(0))

- [Hide All Code](javascript:void(0))

- 

  ------------------------------------------------------------------------

- [View Source](javascript:void(0))

Published

Last modified: 2026-12-25 18:21:55 (PST)

> **NOTE:**
>
> **Definition 1 (Point mass, Dirac measure)** Let $c$ be a [real number](https://morrison-lab.github.io/mcs/chapters/sets.html#def-real-numbers). The **point mass** at $c$, or **Dirac measure** at $c$, is the [distribution](random-variables.llms.md#def-distribution) that assigns [probability](probability-basics.llms.md#def-probability) $1$ to every [set](https://morrison-lab.github.io/mcs/chapters/sets.html#def-set) that contains $c$ and probability $0$ to every set that does not [\[1\]](#ref-wiktionary_point_mass), [\[2\]](#ref-wikipedia_dirac_measure). In symbols, a [random variable](random-variables.llms.md#def-random-variable) $X$ has this distribution when, for every set $A$ for which ${\mathopen{}\left\{X\in A\right\}\mathclose{}}$ is an [event](probability-basics.llms.md#def-event), its probability is the [indicator](https://morrison-lab.github.io/mds/indicator-functions.html#def-indicator-function) of $c\in A$:
>
> $$\Pr(X\in A) = {\mathbb{1}\mathopen{}\left(c\in A\right)\mathclose{}}
> \tag{1}$$

> **NOTE:**
>
> **Example 1 (A die with a 4 on every face)** Roll a die that has a $4$ on all six faces, and let $X$ be the number rolled. Then $X= 4$ on every [outcome](probability-basics.llms.md#def-experiment-outcome), so the [distribution](random-variables.llms.md#def-distribution) of $X$ is the [point mass](#def-point-mass) at $4$:
>
> $$\begin{aligned}
> \Pr(X\in {\mathopen{}\left\{4, 5, 6\right\}\mathclose{}}) &= {\mathbb{1}\mathopen{}\left(4 \in {\mathopen{}\left\{4, 5, 6\right\}\mathclose{}}\right)\mathclose{}} = 1 \\
> \Pr(X\in {\mathopen{}\left\{1, 2, 3\right\}\mathclose{}}) &= {\mathbb{1}\mathopen{}\left(4 \in {\mathopen{}\left\{1, 2, 3\right\}\mathclose{}}\right)\mathclose{}} = 0
> \end{aligned}
> \tag{2}$$
>
> Its [cumulative distribution function](cumulative-distributions.llms.md#def-cdf) at $x$ is the [probability](probability-basics.llms.md#def-probability) of the [set](https://morrison-lab.github.io/mcs/chapters/sets.html#def-set) of numbers up to $x$, which contains $4$ exactly when $x\ge 4$. So the whole probability of $1$ arrives in one jump at $4$ ([Figure 1](#fig-point-mass-cdf)).
>
> Show code
>
> ``` downlit
> cdf_pieces <- tibble::tribble(
>   ~from, ~to, ~cdf,
>   1, 4, 0,
>   4, 7, 1
> )
> jump_ends <- tibble::tribble(
>   ~x, ~cdf, ~included,
>   4, 0, "no",
>   4, 1, "yes"
> )
> dot_shapes <- c(no = 1, yes = 16)
> x_label <- latex2exp::TeX("$x$")
> cdf_label <- latex2exp::TeX("$\\Pr(X \\leq x)$")
>
> point_mass_plot <-
>   cdf_pieces |>
>   ggplot2::ggplot() +
>   ggplot2::geom_segment(
>     ggplot2::aes(x = from, xend = to, y = cdf, yend = cdf)
>   ) +
>   ggplot2::geom_point(
>     data = jump_ends,
>     ggplot2::aes(x = x, y = cdf, shape = included),
>     size = 3,
>     show.legend = FALSE
>   ) +
>   ggplot2::scale_shape_manual(values = dot_shapes) +
>   ggplot2::labs(x = x_label, y = cdf_label)
>
> print(point_mass_plot)
> ```
>
> > **NOTE:**
> >
> > [![The CDF is 0 below 4, with an open dot at 4, and 1 from 4 on, starting at a closed dot.](point-masses_files/figure-html/fig-point-mass-cdf-1.png)](point-masses_files/figure-html/fig-point-mass-cdf-1.png "Figure 1: The CDF of the point mass at 4")
> >
> > Figure 1: The CDF of the point mass at 4

> **NOTE:**
>
> **Example 2 (Uniform densities that narrow toward a point mass)** Let $c$ be a [real number](https://morrison-lab.github.io/mcs/chapters/sets.html#def-real-numbers), let $\varepsilon> 0$, and let $X\sim \text{Uniform}(c- \varepsilon, c+ \varepsilon)$. By the definition of the [uniform distribution](random-variables.llms.md#def-uniform), the [density](random-variables.llms.md#def-pdf) of $X$ on that [interval](https://morrison-lab.github.io/mcs/chapters/subsets.html#def-interval) is:
>
> $$\begin{aligned}
> \mathbb{f}_{X}(x)
> &= \frac{1}{(c+ \varepsilon) - (c- \varepsilon)}
> && \text{(uniform density)} \\
> &= \frac{1}{2 \varepsilon}
> && \text{(subtract)}
> \end{aligned}
> \tag{3}$$
>
> The interval has length $2 \varepsilon$, so the total [probability](probability-basics.llms.md#def-probability) is $2 \varepsilon\cdot\frac{1}{2 \varepsilon} = 1$ for every $\varepsilon$. Each time $\varepsilon$ halves, the height $\frac{1}{2 \varepsilon}$ doubles, so a small enough $\varepsilon$ makes the density as high as we like, while the area under it stays $1$ ([Figure 2](#fig-narrowing-uniform)).
>
> Show code
>
> ``` downlit
> center <- 4
> half_widths <- c(1, 1 / 2, 1 / 4, 1 / 8)
> x_label <- latex2exp::TeX("$x$")
> density_label <- latex2exp::TeX("$f_X(x)$")
> # In R figures, \epsilon prints the same letter as \varepsilon in the caption;
> # R has no \varepsilon.
> half_width_label <- latex2exp::TeX("$\\epsilon$")
>
> uniform_outlines <-
>   tibble::tibble(half_width = half_widths) |>
>   dplyr::reframe(
>     .by = half_width,
>     x = center + c(-1.5, -half_width, -half_width, half_width, half_width, 1.5),
>     density = c(0, 0, 1, 1, 0, 0) / (2 * half_width)
>   ) |>
>   dplyr::mutate(half_width = factor(half_width, levels = half_widths))
>
> narrowing_plot <-
>   uniform_outlines |>
>   ggplot2::ggplot() +
>   ggplot2::aes(x = x, y = density, colour = half_width) +
>   ggplot2::geom_path() +
>   ggplot2::scale_colour_viridis_d(end = 0.85) +
>   ggplot2::labs(x = x_label, y = density_label, colour = half_width_label) +
>   ggplot2::theme(legend.position = "bottom")
>
> print(narrowing_plot)
> ```
>
> > **NOTE:**
> >
> > [![Four rectangles centered at 4. Each time the half-width halves, the rectangle is half as wide and twice as tall.](point-masses_files/figure-html/fig-narrowing-uniform-1.png)](point-masses_files/figure-html/fig-narrowing-uniform-1.png "Figure 2: Uniform densities centered at 4, by half-width \varepsilon")
> >
> > Figure 2: Uniform densities centered at 4, by half-width $\varepsilon$
>
> The [cumulative distribution function](cumulative-distributions.llms.md#def-cdf) of the [point mass](#def-point-mass) at $c$ is $0$ below $c$ and $1$ from $c$ on. As $\varepsilon$ shrinks, the cumulative distribution function of $X$ becomes equal to that of the point mass at every number except $c$ itself:
>
> - If $x< c$, then $\Pr(X\le x) = 0$ as soon as $\varepsilon\le c- x$.
> - If $x> c$, then $\Pr(X\le x) = 1$ as soon as $\varepsilon\le x- c$.
> - At $x= c$, $\Pr(X\le c) = \frac{1}{2}$ for every $\varepsilon$, because $c$ is the middle of the interval, but the point mass gives $1$ there.

> **NOTE:**
>
> **Theorem 1 (A distribution with a positive probability at one point does not have a density with respect to Lebesgue measure)** Let $X$ be a [random variable](random-variables.llms.md#def-random-variable) that takes the value $c$, a [real number](https://morrison-lab.github.io/mcs/chapters/sets.html#def-real-numbers), with positive [probability](probability-basics.llms.md#def-probability) $\Pr(X= c) > 0$. Then the [distribution](random-variables.llms.md#def-distribution) of $X$ does not have a [density](random-variables.llms.md#def-density-measure) $\mathbb{f}$ with respect to [Lebesgue measure](https://morrison-lab.github.io/mds/measures-measure-spaces.html#def-lebesgue-measure) $\lambda$. In symbols, every non-negative [measurable function](https://morrison-lab.github.io/mds/measures-integrals.html#def-measurable-function) $\mathbb{f}$ on the [range](random-variables.llms.md#def-range) $\mathcal{R}(X)$ fails at some [measurable set](https://morrison-lab.github.io/mds/measures-measure-spaces.html#def-measurable-set) $A\subseteq \mathcal{R}(X)$:
>
> $$\Pr(X\in A) \ne \int_A\mathbb{f}(x) \, d\lambda(x)
> \tag{4}$$

> **NOTE:**
>
> *Proof*. Suppose that $\mathbb{f}$ were a [density](random-variables.llms.md#def-density-measure) of the [distribution](random-variables.llms.md#def-distribution) of $X$ with respect to [Lebesgue measure](https://morrison-lab.github.io/mds/measures-measure-spaces.html#def-lebesgue-measure) $\lambda$. The value $c$ is in $\mathcal{R}(X)$, because $\Pr(X= c) > 0$, so $\mathbb{f}(c)$ is defined and:
>
> $$\begin{aligned}
> \Pr(X= c)
> &= \Pr(X\in {\mathopen{}\left\{c\right\}\mathclose{}})
> && \text{(} X= c\text{ exactly when } X\in {\mathopen{}\left\{c\right\}\mathclose{}} \text{)} \\
> &= \int_{{\mathopen{}\left\{c\right\}\mathclose{}}} \mathbb{f}(x) \, d\lambda(x)
> && \text{(definition of a density)} \\
> &= \mathbb{f}(c) \cdot\lambda({\mathopen{}\left\{c\right\}\mathclose{}})
> && \text{(} \mathbb{f}\text{ is constant on } {\mathopen{}\left\{c\right\}\mathclose{}} \text{)} \\
> &= \mathbb{f}(c) \cdot 0
> && \text{(} \lambda({\mathopen{}\left\{c\right\}\mathclose{}}) = 0 \text{)} \\
> &= 0
> && \text{(multiply)}
> \end{aligned}
> \tag{5}$$
>
> The fourth step is the [measure of a single point](https://morrison-lab.github.io/mds/measures-measure-spaces.html#exm-measure-zero). The result contradicts $\Pr(X= c) > 0$, so there is no such $\mathbb{f}$: every candidate already fails at $A= {\mathopen{}\left\{c\right\}\mathclose{}}$.

> **NOTE:**
>
> **Example 3 (Neither the all-4 die nor the number of heads has a density with respect to Lebesgue measure)**
>
> The die in [Example 1](#exm-point-mass) has $\Pr(X= 4) = 1 > 0$. The [number of heads in two fair coin flips](random-variables.llms.md#exm-pmf) has $\Pr(X= 0) = \frac{1}{4} > 0$. So by [Theorem 1](#thm-point-probability-no-density), neither [distribution](random-variables.llms.md#def-distribution) has a [density with respect to](random-variables.llms.md#def-density-measure) [Lebesgue measure](https://morrison-lab.github.io/mds/measures-measure-spaces.html#def-lebesgue-measure).

> **NOTE:**
>
> **Theorem 2 (A discrete distribution is a weighted sum of point masses)** Let $X$ be a [discrete random variable](random-variables.llms.md#def-discrete-rv) with [PMF](random-variables.llms.md#def-pmf) $\mathbb{f}_{X}$. Then for every [set](https://morrison-lab.github.io/mcs/chapters/sets.html#def-set) $A$ for which ${\mathopen{}\left\{X\in A\right\}\mathclose{}}$ is an [event](probability-basics.llms.md#def-event):
>
> $$\Pr(X\in A) = \sum_{x\in \mathcal{R}(X)} \mathbb{f}_{X}(x) \cdot{\mathbb{1}\mathopen{}\left(x\in A\right)\mathclose{}}
> \tag{6}$$
>
> Here, the [indicator](https://morrison-lab.github.io/mds/indicator-functions.html#def-indicator-function) ${\mathbb{1}\mathopen{}\left(x\in A\right)\mathclose{}}$ is the [probability](probability-basics.llms.md#def-probability) that the [point mass](#def-point-mass) at $x$ gives $A$, and $\mathbb{f}_{X}(x)$ is the weight of that point mass.

> **NOTE:**
>
> *Proof*. The [range](random-variables.llms.md#def-range) $\mathcal{R}(X)$ is [countable](https://morrison-lab.github.io/mcs/chapters/cardinality.html#def-countable-set), because $X$ is [discrete](random-variables.llms.md#def-discrete-rv). So the [event](probability-basics.llms.md#def-event) ${\mathopen{}\left\{X\in A\right\}\mathclose{}}$ is the [union](https://morrison-lab.github.io/mcs/chapters/set-operations.html#def-union) of the [countably many](https://morrison-lab.github.io/mcs/chapters/cardinality.html#def-countable-set) [disjoint](https://morrison-lab.github.io/mcs/chapters/set-operations.html#def-disjoint-sets) events ${\mathopen{}\left\{X= x\right\}\mathclose{}}$ for $x\in A\cap \mathcal{R}(X)$:
>
> $$\begin{aligned}
> \Pr(X\in A)
> &= \sum_{x\in A\cap \mathcal{R}(X)} \Pr(X= x)
> && \text{(countable additivity)} \\
> &= \sum_{x\in A\cap \mathcal{R}(X)} \mathbb{f}_{X}(x)
> && \text{(definition of the PMF)} \\
> &= \sum_{x\in \mathcal{R}(X)} \mathbb{f}_{X}(x) \cdot{\mathbb{1}\mathopen{}\left(x\in A\right)\mathclose{}}
> && \text{(the added terms are } 0 \text{)}
> \end{aligned}
> \tag{7}$$
>
> The first step is [countable additivity](https://morrison-lab.github.io/mds/measures-additivity.html#def-countable-additivity). The last step adds the terms with $x\notin A$, where ${\mathbb{1}\mathopen{}\left(x\in A\right)\mathclose{}} = 0$.

> **NOTE:**
>
> **Example 4 (The number of heads as three point masses)** The [number of heads](random-variables.llms.md#exm-pmf) $X$ in two fair coin flips has the [PMF](random-variables.llms.md#def-pmf) values $\frac{1}{4}$, $\frac{1}{2}$, and $\frac{1}{4}$ at $0$, $1$, and $2$. So its [distribution](random-variables.llms.md#def-distribution) is a weighted [sum](https://morrison-lab.github.io/mds/algebra-sums.html#def-summation) of the [point masses](#def-point-mass) at $0$, $1$, and $2$, with the PMF values as the weights ([Figure 3](#fig-discrete-point-masses)).
>
> Show code
>
> ``` downlit
> heads_masses <- tibble::tribble(
>   ~heads, ~weight,
>   "0", 1 / 4,
>   "1", 1 / 2,
>   "2", 1 / 4
> )
> heads_label <- latex2exp::TeX("Number of heads, $x$")
> weight_label <- latex2exp::TeX("Weight, $f_X(x)$")
>
> masses_plot <-
>   heads_masses |>
>   ggplot2::ggplot() +
>   ggplot2::aes(x = heads, y = weight) +
>   ggplot2::geom_segment(ggplot2::aes(xend = heads, yend = 0)) +
>   ggplot2::geom_point(size = 3) +
>   ggplot2::labs(x = heads_label, y = weight_label)
>
> print(masses_plot)
> ```
>
> > **NOTE:**
> >
> > [![Vertical lines at 0, 1, and 2 with heights one quarter, one half, and one quarter.](point-masses_files/figure-html/fig-discrete-point-masses-1.png)](point-masses_files/figure-html/fig-discrete-point-masses-1.png "Figure 3: The three point masses that make up the distribution of the number of heads")
> >
> > Figure 3: The three point masses that make up the distribution of the number of heads
>
> For the [set](https://morrison-lab.github.io/mcs/chapters/sets.html#def-set) $A= {\mathopen{}\left\{1, 2\right\}\mathclose{}}$, at least one head:
>
> $$\begin{aligned}
> \Pr(X\in A)
> &= \tfrac{1}{4} \cdot{\mathbb{1}\mathopen{}\left(0 \in A\right)\mathclose{}}
> + \tfrac{1}{2} \cdot{\mathbb{1}\mathopen{}\left(1 \in A\right)\mathclose{}}
> + \tfrac{1}{4} \cdot{\mathbb{1}\mathopen{}\left(2 \in A\right)\mathclose{}} \\
> &= \tfrac{1}{4} \cdot 0 + \tfrac{1}{2} \cdot 1 + \tfrac{1}{4} \cdot 1 \\
> &= \tfrac{3}{4}
> \end{aligned}
> \tag{8}$$
>
> The first step is [Theorem 2](#thm-discrete-point-masses), and the second uses $0 \notin A$, $1 \in A$, and $2 \in A$. The total agrees with [counting the outcomes with at least one head](random-variables.llms.md#exm-distribution).

> **NOTE:**
>
> *Remark 1* (A point mass is a singularity, like the center of a black hole). In the standard model of a black hole that does not rotate, all of its mass sits at a single point, the singularity. A positive mass in a region of zero volume can be thought of as having infinite [density](https://en.wikipedia.org/wiki/Density) [\[3\]](#ref-wikipedia_gravitational_singularity).
>
> A [point mass](#def-point-mass) does the same with [probability](probability-basics.llms.md#def-probability). It puts a probability of $1$ on a [set](https://morrison-lab.github.io/mcs/chapters/sets.html#def-set) of length $0$. The narrowing [densities](random-variables.llms.md#def-pdf) in [Example 2](#exm-narrowing-uniform) show the density growing past every limit as their probability closes in on one value. By [Theorem 2](#thm-discrete-point-masses), a [discrete distribution](random-variables.llms.md#def-discrete-rv) has one such singularity at each value of positive probability.
>
> Infinite density describes the comparison with length, [Lebesgue measure](https://morrison-lab.github.io/mds/measures-measure-spaces.html#def-lebesgue-measure). [Counting measure](https://morrison-lab.github.io/mds/measures-measure-spaces.html#def-counting-measure) gives a set with one element the value $1$ rather than $0$, so a discrete distribution does have a [density with respect to](random-variables.llms.md#def-density-measure) counting measure: [its PMF](random-variables.llms.md#prp-pmf-density-counting).

> **NOTE:**
>
> *Remark 2* (One integral covers both discrete and continuous distributions). The [integral of a function](random-variables.llms.md#def-distribution-integral) $g$ against the distribution of $X$, $\int_{\mathbb{R}} {g\mathopen{}\left(x\right)\mathclose{}} \, \Pr(X\in dx)$, uses the [distribution](random-variables.llms.md#def-distribution) itself. So it does not need a [density with respect to](random-variables.llms.md#def-density-measure) [Lebesgue measure](https://morrison-lab.github.io/mds/measures-measure-spaces.html#def-lebesgue-measure), and it covers both cases:
>
> - A [discrete](random-variables.llms.md#def-discrete-rv) $X$ has none, by [Theorem 1](#thm-point-probability-no-density), because the [probabilities](probability-basics.llms.md#def-probability) $\Pr(X= x)$ add up to $1$ and so cannot all be $0$. Each [point mass](#def-point-mass) contributes the value of $g$ there times its weight, so the [integral](https://morrison-lab.github.io/mds/measures-integrals.html#def-integral) is $\sum_{x\in \mathcal{R}(X)} {g\mathopen{}\left(x\right)\mathclose{}} \cdot\mathbb{f}_{X}(x)$.
> - A [continuous](random-variables.llms.md#def-continuous-rv) $X$ with [PDF](random-variables.llms.md#def-pdf) $\mathbb{f}_{X}$ has $\Pr(X\in dx) = \mathbb{f}_{X}(x) \, dx$, so the integral is $\int_{\mathbb{R}} {g\mathopen{}\left(x\right)\mathclose{}} \cdot\mathbb{f}_{X}(x) \, dx$.

# Definitions on this page

- [Definition 1 (Point mass, Dirac measure)](#def-point-mass)

# References

\[1\]

Wiktionary contributors, “Point mass — Wiktionary, the free dictionary.” 2026. Available: <https://en.wiktionary.org/wiki/point_mass>

\[2\]

Wikipedia contributors, “Dirac measure — Wikipedia, the free encyclopedia.” 2026. Available: <https://en.wikipedia.org/wiki/Dirac_measure>

\[3\]

Wikipedia contributors, “Gravitational singularity — Wikipedia, the free encyclopedia.” 2026. Available: <https://en.wikipedia.org/wiki/Gravitational_singularity>

Back to top
