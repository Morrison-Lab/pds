# Dirichlet distribution

Code

Published

Last modified: 2027-01-02 00:29:57 (PST)

The [beta distribution](beta-distribution.llms.md#def-beta-dist) describes an unknown [probability](probability-basics.llms.md#def-probability) of heads. A text has more than two symbols, and one unknown probability for each of them. These probabilities add up to $1$, and one [joint density](joint-conditional.llms.md#def-joint-pdf) describes them together.

# 1 An integral over numbers that add up to 1

> **NOTE:**
>
> **Exercise 1 (The integral of the third of three numbers that add up to 1)**
>
> Let $D_3$ be the [set](https://morrison-lab.github.io/mcs/chapters/sets.html#def-set) of all $(q_1, q_2)$ for which $q_1$ and $q_2$ are positive and $q_1 + q_2 < 1$. Let $q_3 \stackrel{\text{def}}{=}1 - q_1 - q_2$.
>
> What is the [integral](https://morrison-lab.github.io/mds/measures-integrals.html#def-integral) of $q_3$ over $D_3$?

> **NOTE:**
>
> *Solution 1*.
>
> For each $q_1$ in $(0, 1)$, the number $q_2$ runs from $0$ to $1 - q_1$. So the [integral](https://morrison-lab.github.io/mds/measures-integrals.html#def-integral) over $D_3$ is an [iterated integral](https://morrison-lab.github.io/mds/calculus-double-integrals.html#def-iterated-integral):
>
> $$\begin{aligned}
> &\int_0^1 \int_0^{1 - q_1} (1 - q_1 - q_2) \, dq_2 \, dq_1 \\
> &= \int_0^1 \frac{(1 - q_1)^2}{2} \, dq_1
> && \text{(inner integral)} \\
> &= \frac{1}{6}
> && \text{(outer integral)}
> \end{aligned}
> \tag{1}$$

> **NOTE:**
>
> **Theorem 1 (The gamma function gives the integral of a product of powers of numbers that add up to 1)**
>
> Let $K$ be an [integer](https://morrison-lab.github.io/mcs/chapters/sets.html#def-integers) that is at least $2$, and let $\alpha_1, \ldots, \alpha_K$ be positive numbers, called the shapes, with the [sum](https://morrison-lab.github.io/mds/algebra-sums.html#def-summation) $\alpha_0$. Let $D_K$ be the [set](https://morrison-lab.github.io/mcs/chapters/sets.html#def-set) of all $(q_1, \ldots, q_{K - 1})$ with positive entries that add up to less than $1$. For each of them, let $q_K \stackrel{\text{def}}{=}1 - q_1 - \cdots - q_{K - 1}$. The [integral](https://morrison-lab.github.io/mds/measures-integrals.html#def-integral) over $D_K$ of the product of the [powers](https://morrison-lab.github.io/mds/algebra-basics.html#def-power-exponent) $q_k^{\alpha_k - 1}$ is a [ratio](https://morrison-lab.github.io/mds/algebra-sums.html#def-ratio) of values of the [gamma function](https://morrison-lab.github.io/mds/calculus-improper-integrals.html#def-gamma-function) $\Gamma$:
>
> $$\int_{D_K} \prod_{k=1}^{K} q_k^{\alpha_k - 1} \, dq_1 \cdots dq_{K - 1}
> = \frac{\Gamma(\alpha_1) \cdots \Gamma(\alpha_K)}{\Gamma(\alpha_0)}
> \tag{2}$$

> **NOTE:**
>
> *Proof*. Use [induction](https://morrison-lab.github.io/mcs/chapters/induction.html#def-proof-by-induction) on $K$.
>
> **The case** $K = 2$. Here $q_1$ runs over $(0, 1)$, and $q_2$ is $1 - q_1$. So the left side is the value $B(\alpha_1, \alpha_2)$ of the [beta function](beta-distribution.llms.md#def-beta-function), and [Theorem: The beta function is a ratio of gamma functions](beta-distribution.llms.md#thm-beta-function-gamma) gives [Equation 2](#eq-dirichlet-integral).
>
> **From** $K - 1$ to $K$. Let $K$ be at least $3$. Suppose that [Equation 2](#eq-dirichlet-integral) holds for $K - 1$ numbers. The [integrand](https://morrison-lab.github.io/mds/calculus-integration.html#def-integrand) is never negative, so [Tonelli’s theorem](https://morrison-lab.github.io/mds/calculus-double-integrals.html#thm-tonelli-measure) lets us take the [integral](https://morrison-lab.github.io/mds/measures-integrals.html#def-integral) over $q_{K - 1}$ first. Hold $q_1, \ldots, q_{K - 2}$ fixed, and let $r \stackrel{\text{def}}{=}1 - q_1 - \cdots - q_{K - 2}$ be the rest. The number $q_{K - 1}$ runs from $0$ to $r$, and $q_K$ is $r - q_{K - 1}$. Put $q_{K - 1} = r t$:
>
> $$\begin{aligned}
> &\int_0^r q_{K - 1}^{\alpha_{K - 1} - 1} (r - q_{K - 1})^{\alpha_K - 1} \, dq_{K - 1} \\
> &= r^{\alpha_{K - 1} + \alpha_K - 1} \int_0^1 t^{\alpha_{K - 1} - 1} (1 - t)^{\alpha_K - 1} \, dt
> && \text{(} q_{K - 1} = r t \text{)} \\
> &= r^{\alpha_{K - 1} + \alpha_K - 1} \, \frac{\Gamma(\alpha_{K - 1}) \, \Gamma(\alpha_K)}{\Gamma(\alpha_{K - 1} + \alpha_K)}
> && \text{(the case } K = 2 \text{)}
> \end{aligned}
> \tag{3}$$
>
> What is left is an integral over $D_{K - 1}$. Its $K - 1$ numbers are $q_1, \ldots, q_{K - 2}$ together with $r$. The shape that belongs to $r$ is $\alpha_{K - 1} + \alpha_K$. The shapes still add up to $\alpha_0$. [Equation 2](#eq-dirichlet-integral) for $K - 1$ numbers gives this integral:
>
> $$\int_{D_{K - 1}} r^{\alpha_{K - 1} + \alpha_K - 1} \prod_{k=1}^{K - 2} q_k^{\alpha_k - 1} \, dq_1 \cdots dq_{K - 2}
> = \frac{\Gamma(\alpha_1) \cdots \Gamma(\alpha_{K - 2}) \, \Gamma(\alpha_{K - 1} + \alpha_K)}{\Gamma(\alpha_0)}
> \tag{4}$$
>
> Multiply by the factors at the end of [Equation 3](#eq-dirichlet-integral-inner). The factor $\Gamma(\alpha_{K - 1} + \alpha_K)$ cancels, which leaves [Equation 2](#eq-dirichlet-integral).

> **NOTE:**
>
> **Example 1 (Two integrals over a triangle)**
>
> The [integrand](https://morrison-lab.github.io/mds/calculus-integration.html#def-integrand) $q_3$ in [Exercise 1](#exr-triangle-integral) is $q_1^0 \, q_2^0 \, q_3^1$. So its shapes are $1$, $1$, and $2$, with the [sum](https://morrison-lab.github.io/mds/algebra-sums.html#def-summation) $4$. [Theorem 1](#thm-dirichlet-integral) gives the value that [Solution 1](#sol-triangle-integral) found:
>
> $$\begin{aligned}
> \int_{D_3} q_3 \, dq_1 \, dq_2
> &= \frac{\Gamma(1) \, \Gamma(1) \, \Gamma(2)}{\Gamma(4)}
> && \text{(}\href{#thm-dirichlet-integral}{\text{Theorem~1}}\text{)} \\
> &= \frac{1}{6}
> && \text{(} \Gamma(4) = 3! \text{)}
> \end{aligned}
> \tag{5}$$
>
> With all three shapes equal to $1$, the integrand is $1$. The [integral](https://morrison-lab.github.io/mds/measures-integrals.html#def-integral) is then $\Gamma(1)^3 / \Gamma(3) = \tfrac{1}{2}$, the size of a right triangle whose two shorter sides have length $1$.

# 2 The Dirichlet distribution

> **NOTE:**
>
> **Definition 1 (Dirichlet distribution)**
>
> Let $K$ be an [integer](https://morrison-lab.github.io/mcs/chapters/sets.html#def-integers) that is at least $2$, and let $\alpha_1, \ldots, \alpha_K$ be positive numbers with the [sum](https://morrison-lab.github.io/mds/algebra-sums.html#def-summation) $\alpha_0$. Let $Q_1, \ldots, Q_K$ be [jointly distributed random variables](joint-conditional.llms.md#def-jointly-distributed) that always add up to $1$. They have the **Dirichlet [distribution](random-variables.llms.md#def-distribution)** with shapes $\alpha_1, \ldots, \alpha_K$ if the first $K - 1$ of them have this [joint density](joint-conditional.llms.md#def-joint-pdf) [\[1\]](#ref-wikipedia_dirichlet_distribution), [\[2\]](#ref-wiktionary_dirichlet_distribution), [\[3, Sec. 23.5\]](#ref-mackay2003information):
>
> $$\mathbb{f}(q_1, \ldots, q_{K - 1}) \stackrel{\text{def}}{=}
> \begin{cases}
> \dfrac{\Gamma(\alpha_0)}{\Gamma(\alpha_1) \cdots \Gamma(\alpha_K)} \, \prod_{k=1}^{K} q_k^{\alpha_k - 1}, & (q_1, \ldots, q_{K - 1}) \in D_K \\
> 0, & \text{otherwise}
> \end{cases}
> \tag{6}$$
>
> Here $\Gamma$ is the [gamma function](https://morrison-lab.github.io/mds/calculus-improper-integrals.html#def-gamma-function). The region $D_K$ and the number $q_K = 1 - q_1 - \cdots - q_{K - 1}$ are as in [Theorem 1](#thm-dirichlet-integral), which shows that the [integral](https://morrison-lab.github.io/mds/measures-integrals.html#def-integral) of $\mathbb{f}$ is $1$.

> **NOTE:**
>
> **Example 2 (The three shapes decide where a Dirichlet density is high)**
>
> A machine prints the letters a, b, and c. Their [probabilities](probability-basics.llms.md#def-probability) $Q_1$, $Q_2$, and $Q_3$ are unknown, and a [Dirichlet distribution](#def-dirichlet-dist) describes them. For the shapes $2$, $3$, and $5$, the factor in front is $\Gamma(10) / (\Gamma(2) \, \Gamma(3) \, \Gamma(5)) = 7560$. The [joint density of](joint-conditional.llms.md#def-joint-pdf) $Q_1$ and $Q_2$ is:
>
> $$\mathbb{f}(q_1, q_2) = 7560 \, q_1 \, q_2^2 \, (1 - q_1 - q_2)^4, \quad (q_1, q_2) \in D_3
> \tag{7}$$
>
> [Figure 1](#fig-dirichlet-dist) shows this [density](joint-conditional.llms.md#def-joint-pdf), and the densities for two more choices of the shapes. With all shapes equal to $1$, the [joint density](joint-conditional.llms.md#def-joint-pdf) is $2$ everywhere in the triangle $D_3$, so no values of the three probabilities are favored.
>
> > **NOTE:**
> >
> > Show code
> >
> > ``` downlit
> > shape_table <- dplyr::tribble(
> >   ~shape_1, ~shape_2, ~shape_3,
> >   1, 1, 1,
> >   2, 2, 2,
> >   2, 3, 5
> > )
> > # Middles of cells of width 0.02
> > cell_middles <- seq(0.01, 0.99, by = 0.02)
> > cells <- tidyr::expand_grid(
> >   q_1 = cell_middles,
> >   q_2 = cell_middles
> > )
> > dirichlet_cells <-
> >   shape_table |>
> >   tidyr::expand_grid(cells) |>
> >   dplyr::mutate(q_3 = 1 - q_1 - q_2) |>
> >   dplyr::filter(q_3 > 1e-9) |>
> >   dplyr::mutate(
> >     log_factor = lgamma(shape_1 + shape_2 + shape_3) -
> >       lgamma(shape_1) - lgamma(shape_2) - lgamma(shape_3),
> >     height = exp(log_factor) * q_1^(shape_1 - 1) *
> >       q_2^(shape_2 - 1) * q_3^(shape_3 - 1),
> >     shape_list = paste(shape_1, shape_2, shape_3, sep = ", "),
> >     shapes = paste("Shapes", shape_list)
> >   )
> > a_label <- "Probability of a"
> > b_label <- "Probability of b"
> > fill_label <- "Density"
> > panel_gap <- ggplot2::unit(1.5, "lines")
> >
> > dirichlet_cells |>
> >   ggplot2::ggplot() +
> >   ggplot2::aes(
> >     x = q_1,
> >     y = q_2,
> >     fill = height
> >   ) +
> >   ggplot2::geom_raster() +
> >   ggplot2::facet_wrap(ggplot2::vars(shapes)) +
> >   ggplot2::coord_fixed() +
> >   ggplot2::scale_fill_viridis_c(name = fill_label) +
> >   ggplot2::labs(
> >     x = a_label,
> >     y = b_label
> >   ) +
> >   ggplot2::theme_minimal() +
> >   ggplot2::theme(
> >     legend.position = "bottom",
> >     panel.spacing = panel_gap
> >   )
> > ```
> >
> > [![Three panels, each a right triangle with the probability of a on the horizontal axis and the probability of b on the vertical axis. With shapes 1, 1, 1 the whole triangle has one color. With 2, 2, 2 the color is brightest in the middle, where all three probabilities are one third. With 2, 3, 5 it is brightest near 0.14 for a and 0.29 for b.](dirichlet-distribution_files/figure-html/unnamed-chunk-1-1.png)](dirichlet-distribution_files/figure-html/unnamed-chunk-1-1.png "Figure 1: The joint density of the first two probabilities for three choices of the shapes. The probability of c is what is left, so it is large near the corner where the other two are 0.")
> >
> > Figure 1: The [joint density of](joint-conditional.llms.md#def-joint-pdf) the first two [probabilities](probability-basics.llms.md#def-probability) for three choices of the shapes. The probability of c is what is left, so it is large near the corner where the other two are $0$.

# 3 Reordering and adding the variables

> **NOTE:**
>
> **Theorem 2 (Variables with a Dirichlet distribution have a Dirichlet distribution in any other order)**
>
> Let $Q_1, \ldots, Q_K$ have the [Dirichlet distribution](#def-dirichlet-dist) with shapes $\alpha_1, \ldots, \alpha_K$, whose [sum](https://morrison-lab.github.io/mds/algebra-sums.html#def-summation) is $\alpha_0$. Put the variables in another order, $Q_{j_1}, \ldots, Q_{j_K}$. They have the Dirichlet distribution with shapes $\alpha_{j_1}, \ldots, \alpha_{j_K}$: each variable keeps its own shape. In symbols, the first $K - 1$ of them have this [joint density](joint-conditional.llms.md#def-joint-pdf) when their values are in $D_K$:
>
> $$\mathbb{f}(q_{j_1}, \ldots, q_{j_{K - 1}}) = \frac{\Gamma(\alpha_0)}{\Gamma(\alpha_1) \cdots \Gamma(\alpha_K)} \, \prod_{k=1}^{K} q_{j_k}^{\alpha_{j_k} - 1}
> \tag{8}$$

> **NOTE:**
>
> *Proof*. Swapping two variables at a time leads to every order, so it is enough to swap two.
>
> **Swapping two of the first** $K - 1$ places. The product in [Equation 6](#eq-def-dirichlet-dist) has the same factors after the swap, and the region $D_K$ stays the same. So the swap only gives the variables of [integration](https://morrison-lab.github.io/mds/measures-integrals.html#def-integral) other names.
>
> **Swapping the first and the last place.** Let $A$ be a region of $\mathbb{R}^{K - 1}$. Hold $q_2, \ldots, q_{K - 1}$ fixed, and let $r \stackrel{\text{def}}{=}1 - q_2 - \cdots - q_{K - 1}$. For $K = 2$ there is nothing to hold fixed, and $r$ is $1$. The value of $Q_K$ is $r - q_1$. The substitution $q_1 = r - t$ turns the [integral](https://morrison-lab.github.io/mds/measures-integrals.html#def-integral) over $q_1$ into one over $t$:
>
> $$\begin{aligned}
> &\int_0^r {\mathbb{1}\mathopen{}\left((r - q_1, q_2, \ldots, q_{K - 1}) \in A\right)\mathclose{}} \; q_1^{\alpha_1 - 1} (r - q_1)^{\alpha_K - 1} \, dq_1 \\
> &= \int_0^r {\mathbb{1}\mathopen{}\left((t, q_2, \ldots, q_{K - 1}) \in A\right)\mathclose{}} \; t^{\alpha_K - 1} (r - t)^{\alpha_1 - 1} \, dt
> \end{aligned}
> \tag{9}$$
>
> Multiply both sides by the other factors of the [joint density](joint-conditional.llms.md#def-joint-pdf), and take the integral over $q_2, \ldots, q_{K - 1}$. The left side becomes the [probability](probability-basics.llms.md#def-probability) that $(Q_K, Q_2, \ldots, Q_{K - 1})$ is in $A$. The right side becomes the integral over $A$ of the joint density in [Equation 8](#eq-dirichlet-order), with $t$ as the value of $Q_K$ and $r - t$ as the value of $Q_1$. So $(Q_K, Q_2, \ldots, Q_{K - 1})$ has this joint density.
>
> **Swapping place** $j$ and the last place. Swap the variables in places $1$ and $j$. Then swap those in places $1$ and $K$, and then those in places $1$ and $j$ again. The cases above cover each of these three swaps. Together they swap only places $j$ and $K$.

> **NOTE:**
>
> **Example 3 (The letters of a machine in another order)**
>
> In [Example 2](#exm-dirichlet-dist), the [probabilities](probability-basics.llms.md#def-probability) $Q_1$, $Q_2$, and $Q_3$ of the letters a, b, and c have the [Dirichlet distribution](#def-dirichlet-dist) with shapes $2$, $3$, and $5$. Put the letters in the order c, a, b. [Theorem 2](#thm-dirichlet-order) says that $Q_3$, $Q_1$, and $Q_2$ have the Dirichlet distribution with shapes $5$, $2$, and $3$. The [joint density of](joint-conditional.llms.md#def-joint-pdf) $Q_3$ and $Q_1$ is:
>
> $$\mathbb{f}(q_3, q_1) = 7560 \, q_3^4 \, q_1 \, (1 - q_3 - q_1)^2, \quad (q_3, q_1) \in D_3
> \tag{10}$$

> **NOTE:**
>
> **Theorem 3 (Adding two variables of a Dirichlet distribution adds their shapes)**
>
> Let $K$ be an [integer](https://morrison-lab.github.io/mcs/chapters/sets.html#def-integers) that is at least $3$. Let $Q_1, \ldots, Q_K$ have the [Dirichlet distribution](#def-dirichlet-dist) with shapes $\alpha_1, \ldots, \alpha_K$, whose [sum](https://morrison-lab.github.io/mds/algebra-sums.html#def-summation) is $\alpha_0$. Replace the last two variables by their sum $Q_{K - 1} + Q_K$. The $K - 1$ variables now have the Dirichlet distribution with shapes $\alpha_1, \ldots, \alpha_{K - 2}$ and $\alpha_{K - 1} + \alpha_K$. In symbols, $Q_1, \ldots, Q_{K - 2}$ have this [joint density](joint-conditional.llms.md#def-joint-pdf) when their values are in $D_{K - 1}$, where $r = 1 - q_1 - \cdots - q_{K - 2}$:
>
> $$\mathbb{f}(q_1, \ldots, q_{K - 2}) = \frac{\Gamma(\alpha_0)}{\Gamma(\alpha_1) \cdots \Gamma(\alpha_{K - 2}) \, \Gamma(\alpha_{K - 1} + \alpha_K)} \, r^{\alpha_{K - 1} + \alpha_K - 1} \prod_{k=1}^{K - 2} q_k^{\alpha_k - 1}
> \tag{11}$$

> **NOTE:**
>
> *Proof*. All $K$ variables add up to $1$, so the [sum](https://morrison-lab.github.io/mds/algebra-sums.html#def-summation) $Q_{K - 1} + Q_K$ has the value $r$ when the others have the values $q_1, \ldots, q_{K - 2}$. The [joint density of](joint-conditional.llms.md#def-joint-pdf) $Q_1, \ldots, Q_{K - 2}$ is the [integral](https://morrison-lab.github.io/mds/measures-integrals.html#def-integral) of [Equation 6](#eq-def-dirichlet-dist) over $q_{K - 1}$, for the same reason as in [Theorem: Marginal density from a joint density](joint-conditional.llms.md#thm-marginal-density). [Equation 3](#eq-dirichlet-integral-inner) gives this integral:
>
> $$\begin{aligned}
> &\mathbb{f}(q_1, \ldots, q_{K - 2}) \\
> &= \frac{\Gamma(\alpha_0)}{\Gamma(\alpha_1) \cdots \Gamma(\alpha_K)} \prod_{k=1}^{K - 2} q_k^{\alpha_k - 1}
> \cdot r^{\alpha_{K - 1} + \alpha_K - 1} \, \frac{\Gamma(\alpha_{K - 1}) \, \Gamma(\alpha_K)}{\Gamma(\alpha_{K - 1} + \alpha_K)}
> \end{aligned}
> \tag{12}$$
>
> The factors $\Gamma(\alpha_{K - 1})$ and $\Gamma(\alpha_K)$ cancel, which leaves [Equation 11](#eq-dirichlet-merge).

> **NOTE:**
>
> **Example 4 (A die with two red faces and four blue faces)**
>
> A die may be unfair. The [probabilities](probability-basics.llms.md#def-probability) $Q_1, \ldots, Q_6$ of its faces have the [Dirichlet distribution](#def-dirichlet-dist) with all six shapes equal to $1$. Faces 1 and 2 are red, and the other four are blue [\[3, Exercise 23.3\]](#ref-mackay2003information).
>
> [Theorem 2](#thm-dirichlet-order) lets us put any two faces last, so [Theorem 3](#thm-dirichlet-merge) can add any two of the probabilities. Add the two red ones. Then add the blue ones, one at a time. The probabilities of red and blue have the Dirichlet distribution with shapes $1 + 1 = 2$ and $1 + 1 + 1 + 1 = 4$. For $q \in (0, 1)$, the [density of](random-variables.llms.md#def-pdf) the probability of red is:
>
> $$\begin{aligned}
> \mathbb{f}(q)
> &= \frac{\Gamma(6)}{\Gamma(2) \, \Gamma(4)} \, q \, (1 - q)^3
> && \text{(}\href{#eq-def-dirichlet-dist}{\text{Equation~6}}\text{)} \\
> &= 20 \, q \, (1 - q)^3
> && \text{(} 120 / 6 = 20 \text{)}
> \end{aligned}
> \tag{13}$$

# 4 One of the variables

> **NOTE:**
>
> **Exercise 2 (The density of one of three flat probabilities)**
>
> Let $Q_1$, $Q_2$, and $Q_3$ have the [Dirichlet distribution](#def-dirichlet-dist) with all three shapes equal to $1$.
>
> What is the [density of](random-variables.llms.md#def-pdf) $Q_1$?

> **NOTE:**
>
> *Solution 2*.
>
> The [joint density of](joint-conditional.llms.md#def-joint-pdf) $Q_1$ and $Q_2$ is $2$ on the triangle $D_3$ of [Exercise 1](#exr-triangle-integral). For $q_1 \in (0, 1)$, [Theorem: Marginal density from a joint density](joint-conditional.llms.md#thm-marginal-density) gives the [density of](random-variables.llms.md#def-pdf) $Q_1$:
>
> $$\begin{aligned}
> \mathbb{f}(q_1)
> &= \int_0^{1 - q_1} 2 \, dq_2
> && \text{(}\href{joint-conditional.html#thm-marginal-density}{\text{Theorem: Marginal density from a joint density}}\text{)} \\
> &= 2 (1 - q_1)
> && \text{(integrate)}
> \end{aligned}
> \tag{14}$$
>
> It is largest near $0$, although no values of the three variables together are favored.

> **NOTE:**
>
> **Theorem 4 (One variable of a Dirichlet distribution has a beta distribution)**
>
> Let $Q_1, \ldots, Q_K$ have the [Dirichlet distribution](#def-dirichlet-dist) with shapes $\alpha_1, \ldots, \alpha_K$, whose [sum](https://morrison-lab.github.io/mds/algebra-sums.html#def-summation) is $\alpha_0$. Each $Q_k$ has the [beta distribution](beta-distribution.llms.md#def-beta-dist) with shapes $\alpha_k$ and $\alpha_0 - \alpha_k$. In symbols, $Q_k$ has this [density](random-variables.llms.md#def-pdf) for $q \in (0, 1)$:
>
> $$\mathbb{f}(q) = \frac{\Gamma(\alpha_0)}{\Gamma(\alpha_k) \, \Gamma(\alpha_0 - \alpha_k)} \, q^{\alpha_k - 1} (1 - q)^{\alpha_0 - \alpha_k - 1}
> \tag{15}$$

> **NOTE:**
>
> *Proof*. [Theorem 2](#thm-dirichlet-order) lets us put $Q_k$ first. [Theorem 3](#thm-dirichlet-merge) then adds the last two variables again and again, until only two variables are left: $Q_k$, and the [sum](https://morrison-lab.github.io/mds/algebra-sums.html#def-summation) $1 - Q_k$ of all the others. The shape of $1 - Q_k$ is the sum $\alpha_0 - \alpha_k$ of the other shapes.
>
> With two variables, [Equation 6](#eq-def-dirichlet-dist) is [Equation 15](#eq-dirichlet-marginal). [Theorem: The beta function is a ratio of gamma functions](beta-distribution.llms.md#thm-beta-function-gamma) says that its first factor is $1 / B(\alpha_k, \alpha_0 - \alpha_k)$, where $B$ is the [beta function](beta-distribution.llms.md#def-beta-function). So it is the [density of](random-variables.llms.md#def-pdf) the [beta distribution](beta-distribution.llms.md#def-beta-dist) with these shapes.

> **NOTE:**
>
> **Example 5 (The probability of each letter has a beta distribution)**
>
> In [Example 2](#exm-dirichlet-dist), the [probabilities](probability-basics.llms.md#def-probability) $Q_1$, $Q_2$, and $Q_3$ of the letters a, b, and c have the [Dirichlet distribution](#def-dirichlet-dist) with shapes $2$, $3$, and $5$. The [sum](https://morrison-lab.github.io/mds/algebra-sums.html#def-summation) of the shapes is $10$. [Theorem 4](#thm-dirichlet-marginal) gives each of the three a [beta distribution](beta-distribution.llms.md#def-beta-dist):
>
> $$\begin{aligned}
> Q_1 &\sim {\operatorname{Beta}\mathopen{}\left(2, 8\right)\mathclose{}} \\
> Q_2 &\sim {\operatorname{Beta}\mathopen{}\left(3, 7\right)\mathclose{}} \\
> Q_3 &\sim {\operatorname{Beta}\mathopen{}\left(5, 5\right)\mathclose{}}
> \end{aligned}
> \tag{16}$$
>
> [Figure 2](#fig-dirichlet-marginal) shows the three [densities](random-variables.llms.md#def-pdf).
>
> > **NOTE:**
> >
> > Show code
> >
> > ``` downlit
> > letter_shapes <- dplyr::tribble(
> >   ~letter, ~shape,
> >   "a", 2,
> >   "b", 3,
> >   "c", 5
> > )
> > shape_total <- sum(letter_shapes$shape)
> > value_grid <- 0:200 / 200
> > letter_densities <-
> >   letter_shapes |>
> >   dplyr::reframe(
> >     .by = c(letter, shape),
> >     value = value_grid
> >   ) |>
> >   dplyr::mutate(density = dbeta(value, shape, shape_total - shape))
> > letter_colors <- c("#0072B2", "#D55E00", "#009E73")
> > value_label <- "Probability of the letter"
> > density_label <- "Density"
> > legend_label <- "Letter"
> >
> > letter_densities |>
> >   ggplot2::ggplot() +
> >   ggplot2::aes(
> >     x = value,
> >     y = density,
> >     color = letter,
> >     linetype = letter
> >   ) +
> >   ggplot2::geom_line() +
> >   ggplot2::scale_color_manual(
> >     name = legend_label,
> >     values = letter_colors
> >   ) +
> >   ggplot2::scale_linetype_discrete(name = legend_label) +
> >   ggplot2::labs(
> >     x = value_label,
> >     y = density_label
> >   ) +
> >   ggplot2::theme_minimal() +
> >   ggplot2::theme(legend.position = "bottom")
> > ```
> >
> > [![Three curves over the values from 0 to 1. The curve for a is the highest and peaks near 0.13. The curve for b peaks at 0.25. The curve for c is the lowest and widest, with its peak at 0.5.](dirichlet-distribution_files/figure-html/unnamed-chunk-3-1.png)](dirichlet-distribution_files/figure-html/unnamed-chunk-3-1.png "Figure 2: The density of the probability of each letter.")
> >
> > Figure 2: The [density of](random-variables.llms.md#def-pdf) the [probability](probability-basics.llms.md#def-probability) of each letter.

> **NOTE:**
>
> **Theorem 5 (The mean of one variable of a Dirichlet distribution is its share of the sum of the shapes)**
>
> Let $Q_1, \ldots, Q_K$ have the [Dirichlet distribution](#def-dirichlet-dist) with shapes $\alpha_1, \ldots, \alpha_K$. For each variable, the [expectation](expectation.llms.md#def-expectation) ${\mathbb{E}\mathopen{}\left[Q_k\right]\mathclose{}}$ is its shape $\alpha_k$ divided by the [sum](https://morrison-lab.github.io/mds/algebra-sums.html#def-summation) $\alpha_0$ of all the shapes:
>
> $${\mathbb{E}\mathopen{}\left[Q_k\right]\mathclose{}} = \frac{\alpha_k}{\alpha_0}
> \tag{17}$$

> **NOTE:**
>
> *Proof*. [Theorem 4](#thm-dirichlet-marginal) says that $Q_k$ has the [beta distribution](beta-distribution.llms.md#def-beta-dist) with shapes $\alpha_k$ and $\alpha_0 - \alpha_k$. [Theorem: The mean of a beta distribution is the first shape divided by the sum of the shapes](beta-distribution.llms.md#thm-beta-mean) says that its [expectation](expectation.llms.md#def-expectation) is the first shape divided by the [sum](https://morrison-lab.github.io/mds/algebra-sums.html#def-summation) of the two, which is $\alpha_k / \alpha_0$.

> **NOTE:**
>
> **Example 6 (Shapes that are 10 times as large keep the means and lower the variances)**
>
> For the shapes $2$, $3$, and $5$ of [Example 2](#exm-dirichlet-dist), [Theorem 5](#thm-dirichlet-mean) gives these [expectations](expectation.llms.md#def-expectation):
>
> $$\begin{aligned}
> {\mathbb{E}\mathopen{}\left[Q_1\right]\mathclose{}} &= \tfrac{2}{10} \\
> {\mathbb{E}\mathopen{}\left[Q_2\right]\mathclose{}} &= \tfrac{3}{10} \\
> {\mathbb{E}\mathopen{}\left[Q_3\right]\mathclose{}} &= \tfrac{5}{10}
> \end{aligned}
> \tag{18}$$
>
> The shapes $20$, $30$, and $50$ give the same expectations. [Theorem 4](#thm-dirichlet-marginal) and [Theorem: The variance of a beta distribution depends on its mean and the sum of its shapes](beta-distribution.llms.md#thm-beta-variance) give the two [variances](variance-covariance.llms.md#def-variance) of $Q_1$:
>
> $$\begin{aligned}
> \frac{2 \cdot 8}{10^2 \cdot 11} &\approx 0.0145 \\
> \frac{20 \cdot 80}{100^2 \cdot 101} &\approx 0.0016
> \end{aligned}
> \tag{19}$$
>
> So the shapes $20$, $30$, and $50$ describe more certainty about $Q_1$ than the shapes $2$, $3$, and $5$ do.

# Definitions on this page

- [Definition 1 (Dirichlet distribution)](#def-dirichlet-dist)

# References

\[1\]

Wikipedia contributors, “Dirichlet distribution — Wikipedia, the free encyclopedia.” 2027. Available: <https://en.wikipedia.org/wiki/Dirichlet_distribution>

\[2\]

Wiktionary contributors, “Dirichlet distribution — Wiktionary, the free dictionary.” 2027. Available: <https://en.wiktionary.org/wiki/Dirichlet_distribution>

\[3\]

D. J. C. MacKay, *Information theory, inference, and learning algorithms*. Cambridge University Press, 2003.

Back to top
