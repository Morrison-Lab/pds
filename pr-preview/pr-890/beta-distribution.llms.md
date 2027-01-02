# Beta distribution

Code

- [Show All Code](javascript:void(0))

- [Hide All Code](javascript:void(0))

- 

  ------------------------------------------------------------------------

- [View Source](javascript:void(0))

Published

Last modified: 2027-01-01 20:47:22 (PST)

# 1 The beta function

> **NOTE:**
>
> **Definition 1 (Beta function)**
>
> The **beta function** $B$ is the [function](https://morrison-lab.github.io/mcs/chapters/functions.html#def-function) defined for positive numbers $\alpha$ and $\beta$ by this [integral](https://morrison-lab.github.io/mds/measures-integrals.html#def-integral) [\[1\]](#ref-wikipedia_beta_function), [\[2\]](#ref-wiktionary_beta_function):
>
> $$B(\alpha, \beta) \stackrel{\text{def}}{=}\int_0^1 x^{\alpha- 1} (1 - x)^{\beta- 1} \, dx
> \tag{1}$$

> **NOTE:**
>
> **Example 1 (The beta function at 2 and 3 is one twelfth)**
>
> Put $\alpha= 2$ and $\beta= 3$ in [Equation 1](#eq-def-beta-function):
>
> $$\begin{aligned}
> B(2, 3)
> &= \int_0^1 x (1 - x)^2 \, dx
> && \text{(}\href{#eq-def-beta-function}{\text{Equation~1}}\text{)} \\
> &= \int_0^1 \mathopen{}\left(x - 2x^2 + x^3\right)\mathclose{} \, dx
> && \text{(multiply out)} \\
> &= \frac{1}{2} - \frac{2}{3} + \frac{1}{4}
> && \text{(integrate each power)} \\
> &= \frac{1}{12}
> && \text{(common denominator)}
> \end{aligned}
> \tag{2}$$
>
> So the shaded area in [Figure 1](#fig-beta-function) is $B(2, 3) = \frac{1}{12}$, where $B$ is the [beta function](#def-beta-function).
>
> Show code
>
> ``` downlit
> integrand_curve <-
>   tibble::tibble(x = 0:200 / 200) |>
>   dplyr::mutate(height = x * (1 - x)^2)
>
> height_axis_label <- "Integrand"
>
> integrand_plot <-
>   integrand_curve |>
>   ggplot2::ggplot() +
>   ggplot2::aes(
>     x = x,
>     y = height
>   ) +
>   ggplot2::geom_area(
>     fill = "grey75",
>     colour = "black"
>   ) +
>   ggplot2::labs(y = height_axis_label)
>
> print(integrand_plot)
> ```
>
> > **NOTE:**
> >
> > [![A curve over the interval from 0 to 1 that starts at 0, peaks at a height of about 0.15 where x is one third, and falls back to 0. The region between the curve and the horizontal axis is shaded.](beta-distribution_files/figure-html/fig-beta-function-1.png)](beta-distribution_files/figure-html/fig-beta-function-1.png "Figure 1: The curve of the integrand x(1 - x)^2 from 0 to 1. The shaded area under it is one twelfth")
> >
> > Figure 1: The curve of the integrand x(1 - x)^2 from 0 to 1. The shaded area under it is one twelfth

> **NOTE:**
>
> **Theorem 1 (The beta function is a ratio of gamma functions)**
>
> Let $\alpha$ and $\beta$ be positive numbers. The value $B(\alpha, \beta)$ of the [beta function](#def-beta-function) is a [real number](https://morrison-lab.github.io/mcs/chapters/sets.html#def-real-numbers). It equals the product of the [gamma function](https://morrison-lab.github.io/mds/calculus-improper-integrals.html#def-gamma-function) at $\alpha$ and at $\beta$, divided by the gamma function at $\alpha+ \beta$:
>
> $$B(\alpha, \beta) = \frac{\Gamma(\alpha) \, \Gamma(\beta)}{\Gamma(\alpha+ \beta)}
> \tag{3}$$

> **NOTE:**
>
> *Proof*. Express the product of the two [gamma functions](https://morrison-lab.github.io/mds/calculus-improper-integrals.html#def-gamma-function) as one [iterated integral](https://morrison-lab.github.io/mds/calculus-double-integrals.html#def-iterated-integral). Then change its variables one at a time:
>
> $$\begin{aligned}
> \Gamma(\alpha) \, \Gamma(\beta)
> &= \int_0^\infty x^{\alpha- 1} \text{e}^{-x} \, dx \cdot\int_0^\infty y^{\beta- 1} \text{e}^{-y} \, dy
> && \text{(definition of } \Gamma\text{)} \\
> &= \int_0^\infty \int_0^\infty x^{\alpha- 1} y^{\beta- 1} \text{e}^{-(x + y)} \, dy \, dx
> && \text{(move one factor inside)} \\
> &= \int_0^\infty \int_x^\infty x^{\alpha- 1} (s - x)^{\beta- 1} \text{e}^{-s} \, ds \, dx
> && \text{(} s = x + y \text{, for each } x \text{)} \\
> &= \int_0^\infty \text{e}^{-s} \int_0^s x^{\alpha- 1} (s - x)^{\beta- 1} \, dx \, ds
> && \text{(change the order)}
> \end{aligned}
> \tag{4}$$
>
> [Tonelli’s theorem](https://morrison-lab.github.io/mds/calculus-double-integrals.html#thm-tonelli-measure) allows the change of order because the [integrand](https://morrison-lab.github.io/mds/calculus-integration.html#def-integrand) is never negative. In both orders, $x$ runs over $(0, s)$ for each positive $s$.
>
> For each $s > 0$, put $x = s t$ in the inner [integral](https://morrison-lab.github.io/mds/measures-integrals.html#def-integral). Then $dx = s \, dt$:
>
> $$\begin{aligned}
> &\int_0^s x^{\alpha- 1} (s - x)^{\beta- 1} \, dx \\
> &= \int_0^1 (s t)^{\alpha- 1} (s - s t)^{\beta- 1} s \, dt
> && \text{(} x = s t \text{)} \\
> &= s^{\alpha+ \beta- 1} \int_0^1 t^{\alpha- 1} (1 - t)^{\beta- 1} \, dt
> && \text{(collect the powers of } s \text{)} \\
> &= s^{\alpha+ \beta- 1} \, B(\alpha, \beta)
> && \text{(}\href{#eq-def-beta-function}{\text{Equation~1}}\text{)}
> \end{aligned}
> \tag{5}$$
>
> Put this value back in the last line of [Equation 4](#eq-beta-function-gamma-order):
>
> $$\begin{aligned}
> \Gamma(\alpha) \, \Gamma(\beta)
> &= \int_0^\infty \text{e}^{-s} s^{\alpha+ \beta- 1} \, B(\alpha, \beta) \, ds
> && \text{(}\href{#eq-beta-function-gamma-inner}{\text{Equation~5}}\text{)} \\
> &= B(\alpha, \beta) \int_0^\infty s^{\alpha+ \beta- 1} \text{e}^{-s} \, ds
> && \text{(constant factor)} \\
> &= B(\alpha, \beta) \, \Gamma(\alpha+ \beta)
> && \text{(definition of } \Gamma\text{)}
> \end{aligned}
> \tag{6}$$
>
> The left side is a [real number](https://morrison-lab.github.io/mcs/chapters/sets.html#def-real-numbers). The factor $\Gamma(\alpha+ \beta)$ is positive, because its integrand is positive. So $B(\alpha, \beta)$ is a real number too. Dividing both sides by $\Gamma(\alpha+ \beta)$ gives [Equation 3](#eq-beta-function-gamma).

> **NOTE:**
>
> **Example 2 (R gives the same value of the beta function in two ways)**
>
> In R, [`beta()`](https://rdrr.io/r/base/Special.html) computes the [beta function](#def-beta-function) $B$, and [`gamma()`](https://rdrr.io/r/base/Special.html) computes the [gamma function](https://morrison-lab.github.io/mds/calculus-improper-integrals.html#def-gamma-function) $\Gamma$. [Listing 1](#lst-beta-function-two-ways) computes $B(2, 3)$ with each of them, using [Theorem 1](#thm-beta-function-gamma) for the second. Both numbers are $\frac{1}{12}$, as in [Example 1](#exm-beta-function).
>
> Show code
>
> ``` downlit
> directly <- beta(2, 3)
> from_gamma <- gamma(2) * gamma(3) / gamma(5)
> c(directly, from_gamma)
> #> [1] 0.08333333 0.08333333
> ```
>
> Listing 1: The beta function at 2 and 3, computed in two ways

> **NOTE:**
>
> **Lemma 1 (Adding 1 to the first argument of the beta function multiplies its value by that argument’s share of the sum)**
>
> Let $\alpha$ and $\beta$ be positive numbers. The value of the [beta function](#def-beta-function) $B$ at $\alpha+ 1$ and $\beta$ is its value at $\alpha$ and $\beta$, times the share $\alpha/ (\alpha+ \beta)$:
>
> $$B(\alpha+ 1, \beta) = \frac{\alpha}{\alpha+ \beta} \, B(\alpha, \beta)
> \tag{7}$$

> **NOTE:**
>
> *Proof*. [Theorem 1](#thm-beta-function-gamma) shows that every value of $B$ used here is a [real number](https://morrison-lab.github.io/mcs/chapters/sets.html#def-real-numbers).
>
> First, add $B(\alpha+ 1, \beta)$ and $B(\alpha, \beta+ 1)$:
>
> $$\begin{aligned}
> &B(\alpha+ 1, \beta) + B(\alpha, \beta+ 1) \\
> &\quad = \int_0^1 x^{\alpha} (1 - x)^{\beta- 1} \, dx + \int_0^1 x^{\alpha- 1} (1 - x)^{\beta} \, dx
> && \text{(}\href{#eq-def-beta-function}{\text{Equation~1}}\text{)} \\
> &\quad = \int_0^1 x^{\alpha- 1} (1 - x)^{\beta- 1} \mathopen{}\left(x + (1 - x)\right)\mathclose{} \, dx
> && \text{(common factor)} \\
> &\quad = B(\alpha, \beta)
> && \text{(} x + (1 - x) = 1 \text{)}
> \end{aligned}
> \tag{8}$$
>
> Second, the [product rule](https://morrison-lab.github.io/mds/calculus-derivatives.html#thm-product-rule), the [power rule](https://morrison-lab.github.io/mds/calculus-derivatives.html#thm-deriv-polynomial), and the [chain rule](https://morrison-lab.github.io/mds/calculus-derivatives.html#thm-chain-rule) give this [derivative](https://morrison-lab.github.io/mds/calculus-derivatives.html#def-derivative) for $x \in (0, 1)$:
>
> $$\frac{\partial}{\partial x} \mathopen{}\left(x^{\alpha} (1 - x)^{\beta}\right)\mathclose{}
> = \alpha\, x^{\alpha- 1} (1 - x)^{\beta} - \beta\, x^{\alpha} (1 - x)^{\beta- 1}
> \tag{9}$$
>
> Take any $c$ and $d$ in $(0, 1)$ with $c < d$. The derivative is [continuous on](https://morrison-lab.github.io/mds/calculus-integration.html#def-continuous-on-interval) $[c, d]$, so the [fundamental theorem of calculus](https://morrison-lab.github.io/mds/calculus-ftc.html#thm-ftc-part2) gives its [integral](https://morrison-lab.github.io/mds/measures-integrals.html#def-integral) there:
>
> $$\int_c^d \mathopen{}\left(\alpha\, x^{\alpha- 1} (1 - x)^{\beta} - \beta\, x^{\alpha} (1 - x)^{\beta- 1}\right)\mathclose{} \, dx
> = d^{\alpha} (1 - d)^{\beta} - c^{\alpha} (1 - c)^{\beta}
> \tag{10}$$
>
> Let $c$ fall to $0$. Let $d$ rise to $1$. Both products on the right side go to $0$. On the left side, split the integral into its two parts. Neither [integrand](https://morrison-lab.github.io/mds/calculus-integration.html#def-integrand) is ever negative, so each part rises to its value over all of $(0, 1)$. These values are $\alpha\, B(\alpha, \beta+ 1)$ and $\beta\, B(\alpha+ 1, \beta)$:
>
> $$\begin{aligned}
> 0
> &= \alpha\, B(\alpha, \beta+ 1) - \beta\, B(\alpha+ 1, \beta)
> && \text{(both sides of }\href{#eq-beta-function-step-inside}{\text{Equation~10}}\text{)} \\
> &= \alpha\mathopen{}\left(B(\alpha, \beta) - B(\alpha+ 1, \beta)\right)\mathclose{} - \beta\, B(\alpha+ 1, \beta)
> && \text{(}\href{#eq-beta-function-step-sum}{\text{Equation~8}}\text{)} \\
> &= \alpha\, B(\alpha, \beta) - (\alpha+ \beta) \, B(\alpha+ 1, \beta)
> && \text{(collect)}
> \end{aligned}
> \tag{11}$$
>
> Moving $(\alpha+ \beta) \, B(\alpha+ 1, \beta)$ to the left side, and then dividing both sides by $\alpha+ \beta$, gives [Equation 7](#eq-beta-function-step).

> **NOTE:**
>
> **Example 3 (One step from the beta function at 2 and 3)**
>
> [Example 1](#exm-beta-function) shows that the [beta function](#def-beta-function) at $2$ and $3$ is $\frac{1}{12}$. [Lemma 1](#lem-beta-function-step) gives its value at $3$ and $3$ without another [integral](https://morrison-lab.github.io/mds/measures-integrals.html#def-integral):
>
> $$\begin{aligned}
> B(3, 3)
> &= \frac{2}{2 + 3} \, B(2, 3)
> && \text{(}\href{#lem-beta-function-step}{\text{Lemma~1}}\text{)} \\
> &= \frac{2}{5} \cdot\frac{1}{12}
> && \text{(}\href{#exm-beta-function}{\text{Example~1}}\text{)} \\
> &= \frac{1}{30}
> && \text{(multiply)}
> \end{aligned}
> \tag{12}$$

# 2 The beta distribution

> **NOTE:**
>
> **Definition 2 (Beta distribution)**
>
> Let $\alpha$ and $\beta$ be positive numbers. A [continuous random variable](random-variables.llms.md#def-continuous-rv) $X$ has the **beta [distribution](random-variables.llms.md#def-distribution)** with shapes $\alpha$ and $\beta$, [denoted](https://morrison-lab.github.io/mcs/chapters/expressions-algorithms.html#def-denotes) $X \sim {\operatorname{Beta}\mathopen{}\left(\alpha, \beta\right)\mathclose{}}$, if $X$ has this [density](random-variables.llms.md#def-pdf) [\[3\]](#ref-wikipedia_beta_distribution), [\[4\]](#ref-wiktionary_beta_distribution), where $B$ is the [beta function](#def-beta-function):
>
> $$\mathbb{f}(x) \stackrel{\text{def}}{=}\begin{cases}
> \frac{1}{B(\alpha, \beta)} \, x^{\alpha- 1} (1 - x)^{\beta- 1}, & x \in (0, 1) \\
> 0, & \text{otherwise}
> \end{cases}
> \tag{13}$$
>
> The [integral](https://morrison-lab.github.io/mds/measures-integrals.html#def-integral) of $\mathbb{f}$ is $1$, because $B(\alpha, \beta)$ is the integral of $x^{\alpha- 1} (1 - x)^{\beta- 1}$ from $0$ to $1$. That number is positive, and [Theorem 1](#thm-beta-function-gamma) shows that it is a [real number](https://morrison-lab.github.io/mcs/chapters/sets.html#def-real-numbers). See also Casella and Berger [\[5, Sec. 3.3\]](#ref-CaseBerg01).

> **NOTE:**
>
> **Example 4 (The two shapes decide where a beta density is high)**
>
> [Example 1](#exm-beta-function) shows that $B(2, 3) = \frac{1}{12}$, so the [density](random-variables.llms.md#def-pdf) of the [beta distribution](#def-beta-dist) ${\operatorname{Beta}\mathopen{}\left(2, 3\right)\mathclose{}}$ is:
>
> $$\mathbb{f}(x) = 12 x (1 - x)^2, \quad x \in (0, 1)
> \tag{14}$$
>
> [Figure 2](#fig-beta-dist) shows this density and three others. When both shapes are $1$, both [exponents](https://morrison-lab.github.io/mds/algebra-basics.html#def-power-exponent) in [Equation 13](#eq-def-beta-dist) are $0$. A [power with exponent](https://morrison-lab.github.io/mds/algebra-basics.html#def-power-integer) $0$ is $1$:
>
> $$\begin{aligned}
> \mathbb{f}(x)
> &= \frac{1}{B(1, 1)} \, x^0 (1 - x)^0
> && \text{(}\href{#eq-def-beta-dist}{\text{Equation~13}}\text{)} \\
> &= \frac{1}{B(1, 1)}
> && \text{(} x^0 = 1 \text{ and } (1 - x)^0 = 1 \text{)} \\
> &= 1
> && \text{(} B(1, 1) \text{ is the integral of 1)}
> \end{aligned}
> \tag{15}$$
>
> The [uniform distribution](random-variables.llms.md#def-uniform) on $[0, 1]$ has the same density inside $(0, 1)$. The two densities differ only at the ends $0$ and $1$. Values at the two ends do not change any [probability](probability-basics.llms.md#def-probability), so ${\operatorname{Beta}\mathopen{}\left(1, 1\right)\mathclose{}}$ is that uniform distribution.
>
> With both shapes equal to $0.5$, $\mathbb{f}(x)$ goes to $\infty$ as $x$ goes to $0$ and as $x$ goes to $1$.
>
> Show code
>
> ``` downlit
> beta_shapes <- dplyr::tribble(
>   ~shape_1, ~shape_2,
>   0.5, 0.5,
>   1, 1,
>   2, 3,
>   8, 4
> )
> proportion_grid <- 1:99 / 100
>
> beta_densities <-
>   beta_shapes |>
>   dplyr::reframe(
>     .by = c(shape_1, shape_2),
>     proportion = proportion_grid
>   ) |>
>   dplyr::mutate(
>     density = dbeta(proportion, shape_1, shape_2),
>     shapes = paste("Shapes", shape_1, "and", shape_2)
>   )
>
> x_label <- "Value (x)"
> density_label <- "Density"
>
> beta_plot <-
>   beta_densities |>
>   ggplot2::ggplot() +
>   ggplot2::aes(
>     x = proportion,
>     y = density
>   ) +
>   ggplot2::geom_line() +
>   ggplot2::facet_wrap(ggplot2::vars(shapes)) +
>   ggplot2::expand_limits(y = 0) +
>   ggplot2::labs(
>     x = x_label,
>     y = density_label
>   )
>
> print(beta_plot)
> ```
>
> > **NOTE:**
> >
> > [![Four panels. With shapes 0.5 and 0.5 the curve is U-shaped. With 1 and 1 it is flat at height 1. With 2 and 3 it is a hump that peaks at one third. With 8 and 4 it is a taller hump that peaks at 0.7.](beta-distribution_files/figure-html/fig-beta-dist-1.png)](beta-distribution_files/figure-html/fig-beta-dist-1.png "Figure 2: Four beta densities. Each panel title gives the two shapes, in order. The density with shapes 0.5 and 0.5 has no upper bound near 0 or 1, so its curve stops at 0.01 and 0.99")
> >
> > Figure 2: Four beta densities. Each panel title gives the two shapes, in order. The density with shapes 0.5 and 0.5 has no upper bound near 0 or 1, so its curve stops at 0.01 and 0.99

# 3 Mean and variance

> **NOTE:**
>
> **Exercise 1 (Finding the mean of a beta distribution)**
>
> Let $X \sim {\operatorname{Beta}\mathopen{}\left(\alpha, \beta\right)\mathclose{}}$ have a [beta distribution](#def-beta-dist).
>
> Find the [expectation](expectation.llms.md#def-expectation) ${\mathbb{E}\mathopen{}\left[X\right]\mathclose{}}$.

> **NOTE:**
>
> *Solution 1*.
>
> The [expectation](expectation.llms.md#def-expectation) is the [integral](https://morrison-lab.github.io/mds/measures-integrals.html#def-integral) of $x$ times the [density](random-variables.llms.md#def-pdf). The extra factor $x$ turns $x^{\alpha- 1}$ into $x^{\alpha}$, so the integral is another value of the [beta function](#def-beta-function) $B$:
>
> $$\begin{aligned}
> {\mathbb{E}\mathopen{}\left[X\right]\mathclose{}}
> &= \int_0^1 x \cdot\frac{1}{B(\alpha, \beta)} \, x^{\alpha- 1} (1 - x)^{\beta- 1} \, dx
> && \text{(}\href{expectation.html#cor-expectation-continuous}{\text{Corollary on another page}}\text{)} \\
> &= \frac{1}{B(\alpha, \beta)} \int_0^1 x^{\alpha} (1 - x)^{\beta- 1} \, dx
> && \text{(constant factor)} \\
> &= \frac{B(\alpha+ 1, \beta)}{B(\alpha, \beta)}
> && \text{(}\href{#eq-def-beta-function}{\text{Equation~1}}\text{)} \\
> &= \frac{\alpha}{\alpha+ \beta}
> && \text{(}\href{#lem-beta-function-step}{\text{Lemma~1}}\text{)}
> \end{aligned}
> \tag{16}$$

> **NOTE:**
>
> **Theorem 2 (The mean of a beta distribution is the first shape divided by the sum of the shapes)**
>
> If $X \sim {\operatorname{Beta}\mathopen{}\left(\alpha, \beta\right)\mathclose{}}$ has a [beta distribution](#def-beta-dist), then its [expectation](expectation.llms.md#def-expectation) ${\mathbb{E}\mathopen{}\left[X\right]\mathclose{}}$ is the first shape $\alpha$ divided by the [sum](https://morrison-lab.github.io/mds/algebra-sums.html#def-summation) $\alpha+ \beta$ of the two shapes:
>
> $${\mathbb{E}\mathopen{}\left[X\right]\mathclose{}} = \frac{\alpha}{\alpha+ \beta}
> \tag{17}$$

> **NOTE:**
>
> *Proof*. The [expectation](expectation.llms.md#def-expectation) ${\mathbb{E}\mathopen{}\left[X\right]\mathclose{}}$ is the [integral](https://morrison-lab.github.io/mds/measures-integrals.html#def-integral) of $x$ times the [density](random-variables.llms.md#def-pdf). It is a [ratio](https://morrison-lab.github.io/mds/algebra-sums.html#def-ratio) of two values of the [beta function](#def-beta-function) $B$:
>
> $$\begin{aligned}
> {\mathbb{E}\mathopen{}\left[X\right]\mathclose{}}
> &= \int_0^1 x \cdot\frac{1}{B(\alpha, \beta)} \, x^{\alpha- 1} (1 - x)^{\beta- 1} \, dx
> && \text{(}\href{expectation.html#cor-expectation-continuous}{\text{Corollary on another page}}\text{)} \\
> &= \frac{1}{B(\alpha, \beta)} \int_0^1 x^{\alpha} (1 - x)^{\beta- 1} \, dx
> && \text{(constant factor)} \\
> &= \frac{B(\alpha+ 1, \beta)}{B(\alpha, \beta)}
> && \text{(}\href{#eq-def-beta-function}{\text{Equation~1}}\text{)} \\
> &= \frac{\alpha}{\alpha+ \beta}
> && \text{(}\href{#lem-beta-function-step}{\text{Lemma~1}}\text{)}
> \end{aligned}
> \tag{18}$$

> **NOTE:**
>
> **Example 5 (Multiplying both shapes by 10 keeps the mean and narrows the density)**
>
> Let $X \sim {\operatorname{Beta}\mathopen{}\left(2, 3\right)\mathclose{}}$ and $Y \sim {\operatorname{Beta}\mathopen{}\left(20, 30\right)\mathclose{}}$ have [beta distributions](#def-beta-dist). [Theorem 2](#thm-beta-mean) gives both the same [expectation](expectation.llms.md#def-expectation):
>
> $$\begin{aligned}
> {\mathbb{E}\mathopen{}\left[X\right]\mathclose{}}
> &= \frac{2}{2 + 3} \\
> &= 0.4 \\
> {\mathbb{E}\mathopen{}\left[Y\right]\mathclose{}}
> &= \frac{20}{20 + 30} \\
> &= 0.4
> \end{aligned}
> \tag{19}$$
>
> The two [densities](random-variables.llms.md#def-pdf) differ: the density of $Y$ is concentrated much closer to $0.4$ ([Figure 3](#fig-beta-mean)).
>
> Show code
>
> ``` downlit
> same_mean_shapes <- dplyr::tribble(
>   ~shape_1, ~shape_2,
>   2, 3,
>   20, 30
> )
> value_grid <- 0:200 / 200
>
> same_mean_densities <-
>   same_mean_shapes |>
>   dplyr::reframe(
>     .by = c(shape_1, shape_2),
>     value = value_grid
>   ) |>
>   dplyr::mutate(
>     density = dbeta(value, shape_1, shape_2),
>     Shapes = paste(shape_1, "and", shape_2)
>   )
>
> value_label <- "Value (x)"
> height_label <- "Density"
>
> same_mean_plot <-
>   same_mean_densities |>
>   ggplot2::ggplot() +
>   ggplot2::aes(
>     x = value,
>     y = density,
>     colour = Shapes
>   ) +
>   ggplot2::geom_vline(
>     xintercept = 0.4,
>     linetype = "dotted",
>     colour = "black"
>   ) +
>   ggplot2::geom_line() +
>   ggplot2::labs(
>     x = value_label,
>     y = height_label
>   ) +
>   ggplot2::theme(legend.position = "bottom")
>
> print(same_mean_plot)
> ```
>
> > **NOTE:**
> >
> > [![Two curves over the interval from 0 to 1, with a dotted vertical line at 0.4. The curve with shapes 2 and 3 is low and wide. The curve with shapes 20 and 30 is a narrow peak about 5.7 high, close to the dotted line.](beta-distribution_files/figure-html/fig-beta-mean-1.png)](beta-distribution_files/figure-html/fig-beta-mean-1.png "Figure 3: Two beta densities with the same mean, 0.4, which the dotted vertical line marks")
> >
> > Figure 3: Two beta densities with the same mean, 0.4, which the dotted vertical line marks

> **NOTE:**
>
> **Theorem 3 (The variance of a beta distribution depends on its mean and the sum of its shapes)**
>
> Let $X \sim {\operatorname{Beta}\mathopen{}\left(\alpha, \beta\right)\mathclose{}}$ have a [beta distribution](#def-beta-dist), and let $\mu$ be its [expectation](expectation.llms.md#def-expectation). Then the [variance](variance-covariance.llms.md#def-variance) of $X$ is $\mu(1 - \mu)$ divided by $\alpha+ \beta+ 1$:
>
> $${\operatorname{Var}\mathopen{}\left(X\right)\mathclose{}} = \frac{\mu(1 - \mu)}{\alpha+ \beta+ 1}
> \tag{20}$$

> **NOTE:**
>
> *Proof*. First find ${\mathbb{E}\mathopen{}\left[X^2\right]\mathclose{}}$, with $\mu= \frac{\alpha}{\alpha+ \beta}$ from [Theorem 2](#thm-beta-mean):
>
> $$\begin{aligned}
> {\mathbb{E}\mathopen{}\left[X^2\right]\mathclose{}}
> &= \int_0^1 x^2 \cdot\frac{1}{B(\alpha, \beta)} \, x^{\alpha- 1} (1 - x)^{\beta- 1} \, dx
> && \text{(}\href{expectation.html#thm-lotus}{\text{Theorem on another page}}\text{)} \\
> &= \frac{1}{B(\alpha, \beta)} \int_0^1 x^{\alpha+ 1} (1 - x)^{\beta- 1} \, dx
> && \text{(constant factor)} \\
> &= \frac{B(\alpha+ 2, \beta)}{B(\alpha, \beta)}
> && \text{(}\href{#eq-def-beta-function}{\text{Equation~1}}\text{)} \\
> &= \frac{\alpha+ 1}{\alpha+ \beta+ 1} \cdot\frac{B(\alpha+ 1, \beta)}{B(\alpha, \beta)}
> && \text{(}\href{#lem-beta-function-step}{\text{Lemma~1}}\text{ at } \alpha+ 1 \text{)} \\
> &= \frac{\alpha+ 1}{\alpha+ \beta+ 1} \cdot\mu
> && \text{(}\href{#lem-beta-function-step}{\text{Lemma~1}}\text{ at } \alpha\text{)}
> \end{aligned}
> \tag{21}$$
>
> Then [Theorem: Simplified expression for variance](variance-covariance.llms.md#thm-variance) gives the [variance](variance-covariance.llms.md#def-variance):
>
> $$\begin{aligned}
> {\operatorname{Var}\mathopen{}\left(X\right)\mathclose{}}
> &= {\mathbb{E}\mathopen{}\left[X^2\right]\mathclose{}} - \mu^2
> && \text{(variance formula)} \\
> &= \frac{\alpha+ 1}{\alpha+ \beta+ 1} \cdot\mu- \mu^2
> && \text{(}\href{#eq-beta-variance-second-moment}{\text{Equation~21}}\text{)} \\
> &= \mu\mathopen{}\left(\frac{\alpha+ 1}{\alpha+ \beta+ 1} - \mu\right)\mathclose{}
> && \text{(common factor)} \\
> &= \mu\cdot\frac{\alpha+ 1 - (\alpha+ \beta) \mu- \mu}{\alpha+ \beta+ 1}
> && \text{(common denominator)} \\
> &= \mu\cdot\frac{\alpha+ 1 - \alpha- \mu}{\alpha+ \beta+ 1}
> && \text{(} (\alpha+ \beta) \mu= \alpha\text{)} \\
> &= \frac{\mu(1 - \mu)}{\alpha+ \beta+ 1}
> && \text{(} \alpha- \alpha= 0 \text{)}
> \end{aligned}
> \tag{22}$$

> **NOTE:**
>
> **Example 6 (Larger shapes with the same mean give a smaller variance)**
>
> Let $X \sim {\operatorname{Beta}\mathopen{}\left(2, 3\right)\mathclose{}}$ and $Y \sim {\operatorname{Beta}\mathopen{}\left(20, 30\right)\mathclose{}}$ have the two [beta distributions](#def-beta-dist) in [Figure 3](#fig-beta-mean). Both have mean $0.4$, so only the [sums](https://morrison-lab.github.io/mds/algebra-sums.html#def-summation) of the shapes make the [variances](variance-covariance.llms.md#def-variance) differ:
>
> $$\begin{aligned}
> {\operatorname{Var}\mathopen{}\left(X\right)\mathclose{}}
> &= \frac{0.4 \cdot 0.6}{2 + 3 + 1}
> && \text{(}\href{#thm-beta-variance}{\text{Theorem~3}}\text{)} \\
> &= 0.04
> && \text{(} 0.24 / 6 \text{)} \\
> {\operatorname{Var}\mathopen{}\left(Y\right)\mathclose{}}
> &= \frac{0.4 \cdot 0.6}{20 + 30 + 1}
> && \text{(}\href{#thm-beta-variance}{\text{Theorem~3}}\text{)} \\
> &\approx 0.0047
> && \text{(} 0.24 / 51 \text{)}
> \end{aligned}
> \tag{23}$$

> **NOTE:**
>
> **Example 7 (A beta model for the share of farmers in Swiss provinces)**
>
> R’s [`swiss`](https://stat.ethz.ch/R-manual/R-devel/library/datasets/html/swiss.html) data give the [percent](https://morrison-lab.github.io/mds/algebra-basics.html#def-percent) of men who worked in agriculture in each of 47 French-speaking provinces of Switzerland, around 1888. This site has a copy of those percents at [`data/swiss-agriculture.csv`](data/swiss-agriculture.csv).
>
> Pick a province [at random](probability-basics.llms.md#def-random-choice), and let $X$ be its share of men in agriculture. A share is between 0 and 1, so a [beta distribution](#def-beta-dist) is a natural model for it. The code finds the two shapes that give the model the same [mean](expectation.llms.md#def-expectation) $\mu$ and the same [variance](variance-covariance.llms.md#def-variance) as $X$:
>
> - [Theorem 3](#thm-beta-variance), solved for the [sum](https://morrison-lab.github.io/mds/algebra-sums.html#def-summation) of the shapes, gives $\alpha+ \beta= \frac{\mu(1 - \mu)}{{\operatorname{Var}\mathopen{}\left(X\right)\mathclose{}}} - 1$.
> - [Theorem 2](#thm-beta-mean) then gives $\alpha= \mu(\alpha+ \beta)$.
>
> ## Python
>
> Show code
>
> ``` python
> import pandas as pd
>
> provinces = pd.read_csv("data/swiss-agriculture.csv")
> share = provinces["agriculture_percent"] / 100
> mean = share.mean()
> variance = share.var(ddof=0)
> shape_sum = mean * (1 - mean) / variance - 1
> first_shape = mean * shape_sum
> second_shape = shape_sum - first_shape
> print(f"mean {mean:.3f}, variance {variance:.4f}")
> #> mean 0.507, variance 0.0505
> print(f"shapes {first_shape:.2f} and {second_shape:.2f}")
> #> shapes 2.00 and 1.95
> ```
>
> ## R
>
> Show code
>
> ``` downlit
> swiss_provinces <- readr::read_csv(
>   "data/swiss-agriculture.csv",
>   show_col_types = FALSE
> )
> farm_beta <- swiss_provinces |>
>   dplyr::mutate(
>     share = agriculture_percent / 100,
>     deviation = share - mean(share)
>   ) |>
>   dplyr::summarize(
>     mean = mean(share),
>     variance = mean(deviation^2)
>   ) |>
>   dplyr::mutate(
>     shape_sum = mean * (1 - mean) / variance - 1,
>     first_shape = mean * shape_sum,
>     second_shape = shape_sum - first_shape
>   )
> farm_beta
> ```
>
> Let $Y$ be a [random variable](random-variables.llms.md#def-random-variable) that has the model’s [distribution](random-variables.llms.md#def-distribution). With the shapes rounded for display only, $Y \sim {\operatorname{Beta}\mathopen{}\left(2, 1.95\right)\mathclose{}}$. The data enter it only through the mean and the variance. [Figure 4](#fig-beta-swiss) is a check of the model, comparing the [CDF](cumulative-distributions.llms.md#def-cdf) of $Y$ with the CDF of $X$. The largest gap between the two is about 0.08. For example, 17% of the provinces have a share of at most $0.25$, and the model gives that [event](probability-basics.llms.md#def-event) [probability](probability-basics.llms.md#def-probability) 0.15.
>
> > **NOTE:**
> >
> > Show code
> >
> > ``` python
> > import matplotlib.pyplot as plt
> > import numpy as np
> > import scipy.stats
> >
> > # The CDF of X is flat between two shares that occur in the data.
> > jumps = share.value_counts(normalize=True).sort_index()
> > totals = jumps.cumsum()
> > heights = np.append(0, totals)
> > starts = np.append(0, jumps.index)
> > ends = np.append(jumps.index, 1)
> >
> > grid = np.linspace(0, 1, 201)
> > model_cdf = scipy.stats.beta.cdf(grid, first_shape, second_shape)
> > fig, ax = plt.subplots(figsize=(6, 3.8), layout="constrained")
> > pieces = ax.hlines(
> >     heights, starts, ends, color="#D55E00", label="47 provinces"
> > )
> > dots = ax.plot(starts[1:], heights[1:], "o", color="#D55E00", markersize=3)
> > curve = ax.plot(
> >     grid, model_cdf,
> >     color="#0072B2", linestyle="dashed", label="beta model",
> > )
> > limits = ax.set_xlim(0, 1)
> > ax.set_xlabel("share of men in agriculture")
> > ax.set_ylabel("cumulative probability")
> > legend = fig.legend(loc="outside lower center", ncols=2)
> > plt.show()
> > ```
> >
> > Show code
> >
> > ``` downlit
> > # The CDF of X is flat between two shares that occur in the data.
> > pieces <- swiss_provinces |>
> >   dplyr::mutate(start = agriculture_percent / 100) |>
> >   dplyr::count(start) |>
> >   dplyr::mutate(
> >     running = cumsum(n),
> >     height = running / sum(n),
> >     end = dplyr::lead(start, default = 1)
> >   )
> > first_jump <- min(pieces$start)
> > first_piece <- tibble::tibble(
> >   start = 0,
> >   height = 0,
> >   end = first_jump
> > )
> > all_pieces <- dplyr::bind_rows(first_piece, pieces)
> > share_grid <- 0:200 / 200
> > model_height <- pbeta(
> >   share_grid,
> >   farm_beta$first_shape,
> >   farm_beta$second_shape
> > )
> > model_curve <- tibble::tibble(
> >   share = share_grid,
> >   height = model_height
> > )
> > curve_colors <- c(
> >   "47 provinces" = "#D55E00",
> >   "beta model" = "#0072B2"
> > )
> > share_label <- "share of men in agriculture"
> > cumulative_label <- "cumulative probability"
> >
> > pieces |>
> >   ggplot2::ggplot() +
> >   ggplot2::aes(
> >     x = start,
> >     y = height,
> >     color = "47 provinces"
> >   ) +
> >   ggplot2::geom_segment(
> >     data = all_pieces,
> >     ggplot2::aes(
> >       xend = end,
> >       yend = height
> >     )
> >   ) +
> >   ggplot2::geom_point(size = 1) +
> >   ggplot2::geom_line(
> >     data = model_curve,
> >     ggplot2::aes(
> >       x = share,
> >       color = "beta model"
> >     ),
> >     linetype = "dashed"
> >   ) +
> >   ggplot2::scale_color_manual(
> >     name = NULL,
> >     values = curve_colors
> >   ) +
> >   ggplot2::xlab(share_label) +
> >   ggplot2::ylab(cumulative_label) +
> >   ggplot2::theme_minimal() +
> >   ggplot2::theme(legend.position = "bottom")
> > ```
> >
> > ## Python
> >
> > [![Two graphs that rise from 0 to 1 as the share of men in agriculture goes from 0 to 1. The one for the 47 provinces is a set of short flat pieces, each with a dot at its left end. The one for the beta model is a smooth curve, and it stays close to the flat pieces everywhere, with the largest gap about 0.08.](beta-distribution_files/figure-html/beta-swiss-py-1.png)](beta-distribution_files/figure-html/beta-swiss-py-1.png "Figure 4: The CDF of the share of men in agriculture for the provinces, and the CDF of the beta model.")
> >
> > ## R
> >
> > [![Two graphs that rise from 0 to 1 as the share of men in agriculture goes from 0 to 1. The one for the 47 provinces is a set of short flat pieces, each with a dot at its left end. The one for the beta model is a smooth curve, and it stays close to the flat pieces everywhere, with the largest gap about 0.08.](beta-distribution_files/figure-html/beta-swiss-r-3.png)](beta-distribution_files/figure-html/beta-swiss-r-3.png "Figure 4: The CDF of the share of men in agriculture for the provinces, and the CDF of the beta model.")
> >
> > Figure 4: The [CDF](cumulative-distributions.llms.md#def-cdf) of the share of men in agriculture for the provinces, and the CDF of the beta model.

# Definitions on this page

- [Definition 1 (Beta function)](#def-beta-function)
- [Definition 2 (Beta distribution)](#def-beta-dist)

# References

\[1\]

Wikipedia contributors, “Beta function — Wikipedia, the free encyclopedia.” 2026. Available: <https://en.wikipedia.org/wiki/Beta_function>

\[2\]

Wiktionary contributors, “Beta function — Wiktionary, the free dictionary.” 2026. Available: <https://en.wiktionary.org/wiki/beta_function>

\[3\]

Wikipedia contributors, “Beta distribution — Wikipedia, the free encyclopedia.” 2026. Available: <https://en.wikipedia.org/wiki/Beta_distribution>

\[4\]

Wiktionary contributors, “Beta distribution — Wiktionary, the free dictionary.” 2026. Available: <https://en.wiktionary.org/wiki/beta_distribution>

\[5\]

G. Casella and R. Berger, *Statistical inference*, 2nd ed. Cengage Learning, 2002. Available: <https://www.cengage.com/c/statistical-inference-2e-casella-berger/9780534243128/>

Back to top
