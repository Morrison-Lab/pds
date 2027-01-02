# Sums of independent random variables

Code

Published

Last modified: 2027-01-01 15:59:24 (PST)

The total of two [independent](independence.llms.md#def-indpt) [random variables](random-variables.llms.md#def-random-variable) is a random variable too. This page finds its [distribution](random-variables.llms.md#def-distribution) from the distributions of the two parts.

# 1 Discrete variables

> **NOTE:**
>
> **Exercise 1 (Two dice that add up to 4)** Roll two fair six-sided dice, where the rolls are [independent](independence.llms.md#def-indpt).
>
> What is the [probability](probability-basics.llms.md#def-probability) that the two numbers add up to $4$?

> **NOTE:**
>
> *Solution 1*.
>
> Let $X$ be the first roll and $Y$ the second. Three [disjoint](https://morrison-lab.github.io/mcs/chapters/set-operations.html#def-disjoint-sets) [events](probability-basics.llms.md#def-event) give the total $4$, one for each value of $X$ that leaves a possible value for $Y$:
>
> $$\begin{aligned}
> &\mathbb{P}(X + Y = 4) \\
> &= \mathbb{P}(X = 1, Y = 3) + \mathbb{P}(X = 2, Y = 2) \\
> &\quad + \mathbb{P}(X = 3, Y = 1)
> && \text{(additivity)} \\
> &= \mathbb{P}(X = 1)\,\mathbb{P}(Y = 3) + \mathbb{P}(X = 2)\,\mathbb{P}(Y = 2) \\
> &\quad + \mathbb{P}(X = 3)\,\mathbb{P}(Y = 1)
> && \text{(independence)} \\
> &= 3 \cdot\tfrac{1}{6} \cdot\tfrac{1}{6}
> && \text{(fair dice)} \\
> &= \tfrac{1}{12}
> && \text{(multiply)}
> \end{aligned}
> \tag{1}$$
>
> The [probability](probability-basics.llms.md#def-probability) is $\tfrac{1}{12}$.

> **NOTE:**
>
> **Theorem 1 (The PMF of a sum of two independent variables adds up all the ways to reach each total)**
>
> Let $X$ and $Y$ be [independent](independence.llms.md#def-indpt) [discrete random variables](random-variables.llms.md#def-discrete-rv). Then $X + Y$ is a discrete random variable. [For every](https://morrison-lab.github.io/mcs/chapters/predicates-quantifiers.html#def-universal-quantifier) [real number](https://morrison-lab.github.io/mcs/chapters/sets.html#def-real-numbers) $s$, the [PMF](random-variables.llms.md#def-pmf) of $X + Y$ at $s$ is the [sum](https://morrison-lab.github.io/mds/algebra-polynomials.html#def-infinite-sum), over the [range of](random-variables.llms.md#def-range) $X$, [denoted](https://morrison-lab.github.io/mcs/chapters/expressions-algorithms.html#def-denotes) $\mathcal{R}(X)$, of the PMF of $X$ at $x$ times the PMF of $Y$ at $s - x$:
>
> $$\mathbb{P}(X + Y = s) = \sum_{x \in \mathcal{R}(X)} \mathbb{P}(X = x)\,\mathbb{P}(Y = s - x)
> \tag{2}$$

> **NOTE:**
>
> *Proof*. Each value of $X + Y$ is $x + y$ for a [pair](https://morrison-lab.github.io/mcs/chapters/cartesian-products.html#def-ordered-pair) $(x, y)$, where $x \in \mathcal{R}(X)$ and $y \in \mathcal{R}(Y)$. Both [ranges](random-variables.llms.md#def-range) are [countable](https://morrison-lab.github.io/mcs/chapters/cardinality.html#def-countable-set), so the [set](https://morrison-lab.github.io/mcs/chapters/sets.html#def-set) of such pairs is countable, and so is the [range of](random-variables.llms.md#def-range) $X + Y$.
>
> The [event](probability-basics.llms.md#def-event) ${\mathopen{}\left\{X + Y = s\right\}\mathclose{}}$ is the [disjoint](https://morrison-lab.github.io/mcs/chapters/set-operations.html#def-disjoint-sets) [union](https://morrison-lab.github.io/mcs/chapters/set-operations.html#def-union) of the events ${\mathopen{}\left\{X = x, Y = s - x\right\}\mathclose{}}$ over $x \in \mathcal{R}(X)$:
>
> $$\begin{aligned}
> \mathbb{P}(X + Y = s)
> &= \sum_{x \in \mathcal{R}(X)} \mathbb{P}(X = x, Y = s - x)
> && \text{(countable additivity)} \\
> &= \sum_{x \in \mathcal{R}(X)} \mathbb{P}(X = x)\,\mathbb{P}(Y = s - x)
> && \text{(independence)}
> \end{aligned}
> \tag{3}$$
>
> The first equality is [countable additivity](https://morrison-lab.github.io/mds/measures-additivity.html#def-countable-additivity), and the second is [Theorem: Independence of discrete random variables: the joint PMF factors](independence.llms.md#thm-indpt-pmf).

> **NOTE:**
>
> **Example 1 (The total of two dice is most often 7)**
>
> Let $X$ and $Y$ be the two rolls of [Exercise 1](#exr-sum-two-dice). For a total $s$ from $2$ to $12$, the term for $x$ in [Equation 2](#eq-pmf-sum) is $\tfrac{1}{6} \cdot\tfrac{1}{6}$ if both $x$ and $s - x$ are between $1$ and $6$, and $0$ otherwise. For $s \le 7$ the values of $x$ that count are $1$ to $s - 1$. For $s > 7$ they are $s - 6$ to $6$. In both cases the number of them is $6 - \mathopen{}\left|s - 7\right|\mathclose{}$:
>
> $$\mathbb{P}(X + Y = s) = \frac{6 - \mathopen{}\left|s - 7\right|\mathclose{}}{36},
> \qquad s \in {\mathopen{}\left\{2, 3, \ldots, 12\right\}\mathclose{}}
> \tag{4}$$
>
> For $s = 4$ the value is $\tfrac{3}{36} = \tfrac{1}{12}$, as in [Solution 1](#sol-sum-two-dice). The largest value is $\tfrac{6}{36}$, at $s = 7$. [Figure 1](#fig-pmf-sum) computes each term of [Equation 2](#eq-pmf-sum) and stacks the terms for each total. The axis breaks are the 11 totals from $2$ to $12$, because no other total can happen.
>
> > **NOTE:**
> >
> > Show code
> >
> > ``` downlit
> > dice_terms <-
> >   tidyr::expand_grid(
> >     first = 1:6,
> >     second = 1:6
> >   ) |>
> >   dplyr::mutate(
> >     total = first + second,
> >     `First roll` = factor(first),
> >     term = (1 / 6) * (1 / 6)
> >   )
> >
> > totals <- 2:12
> > total_label <- "Total of the two rolls"
> > probability_label <- "Probability"
> >
> > dice_plot <-
> >   dice_terms |>
> >   ggplot2::ggplot() +
> >   ggplot2::aes(
> >     x = total,
> >     y = term,
> >     fill = `First roll`
> >   ) +
> >   ggplot2::geom_col(color = "white") +
> >   ggplot2::scale_x_continuous(breaks = totals) +
> >   ggplot2::scale_fill_viridis_d() +
> >   ggplot2::labs(
> >     x = total_label,
> >     y = probability_label
> >   )
> >
> > print(dice_plot)
> > ```
> >
> > [![Stacked bars for the totals 2 to 12. The bars rise by one block at a time from one block at 2 to six blocks at 7, then fall by one block at a time to one block at 12. Each block has height 1/36, about 0.028.](sums_files/figure-html/unnamed-chunk-1-1.png)](sums_files/figure-html/unnamed-chunk-1-1.png "Figure 1: PMF of the total of two fair dice. Each colored piece of a bar is one term of Equation 2, and its color shows the first roll.")
> >
> > Figure 1: [PMF](random-variables.llms.md#def-pmf) of the total of two fair dice. Each colored piece of a bar is one term of [Equation 2](#eq-pmf-sum), and its color shows the first roll.

[Theorem: Sum of independent Poisson random variables](distributions.llms.md#thm-sum-pois) is the case of two [Poisson](distributions.llms.md#def-poisson) variables.

# 2 Continuous variables

> **NOTE:**
>
> **Exercise 2 (Two short waits)** A trip needs two buses. The wait for each bus is [uniform](random-variables.llms.md#def-uniform) between $0$ and $1$ hour, and the two waits are [independent](independence.llms.md#def-indpt).
>
> What is the [probability](probability-basics.llms.md#def-probability) that the two waits add up to at most half an hour?

> **NOTE:**
>
> *Solution 2*.
>
> Let $X$ and $Y$ be the waits in hours. Each [density](random-variables.llms.md#def-pdf) is $1$ between $0$ and $1$, so [Theorem: Independence with densities: the joint density factors](independence.llms.md#thm-indpt-density) gives the waits the [joint density](joint-conditional.llms.md#def-joint-pdf) $1$ where both $x$ and $y$ are between $0$ and $1$, and $0$ elsewhere. The [probability](probability-basics.llms.md#def-probability) is therefore the area of the part where $x + y \le \tfrac{1}{2}$ too. [Figure 2](#fig-sum-two-waits) shows that this part is half of a small box with sides of length $\tfrac{1}{2}$:
>
> $$\begin{aligned}
> {\Pr\mathopen{}\left(X + Y \le \tfrac{1}{2}\right)\mathclose{}}
> &= \tfrac{1}{2} \cdot\tfrac{1}{2} \cdot\tfrac{1}{2}
> && \text{(half of the small box)} \\
> &= \tfrac{1}{8}
> && \text{(multiply)}
> \end{aligned}
> \tag{5}$$
>
> The probability is $\tfrac{1}{8}$.
>
> > **NOTE:**
> >
> > Show code
> >
> > ``` downlit
> > short_trips <-
> >   tibble::tribble(
> >     ~first_wait, ~second_wait,
> >     0, 0,
> >     0.5, 0,
> >     0, 0.5
> >   )
> >
> > boxes <-
> >   tibble::tribble(
> >     ~side, ~border,
> >     1, "solid",
> >     0.5, "dashed"
> >   )
> >
> > first_label <- "First wait (hours)"
> > second_label <- "Second wait (hours)"
> >
> > waits_plot <-
> >   ggplot2::ggplot() +
> >   ggplot2::geom_rect(
> >     data = boxes,
> >     mapping = ggplot2::aes(
> >       xmin = 0,
> >       xmax = side,
> >       ymin = 0,
> >       ymax = side,
> >       linetype = border
> >     ),
> >     fill = NA,
> >     color = "gray20"
> >   ) +
> >   ggplot2::geom_polygon(
> >     data = short_trips,
> >     mapping = ggplot2::aes(
> >       x = first_wait,
> >       y = second_wait
> >     ),
> >     fill = "#56B4E9",
> >     alpha = 0.5
> >   ) +
> >   ggplot2::scale_linetype_identity() +
> >   ggplot2::coord_equal() +
> >   ggplot2::labs(
> >     x = first_label,
> >     y = second_label
> >   )
> >
> > print(waits_plot)
> > ```
> >
> > [![A box from 0 to 1 on both axes, with the first wait across and the second wait up. A dashed box with sides of length one half sits in its lower left corner. Its lower left half, below the line from (0, 0.5) to (0.5, 0), is shaded.](sums_files/figure-html/unnamed-chunk-2-1.png)](sums_files/figure-html/unnamed-chunk-2-1.png "Figure 2: Every trip falls in the large box. The shaded part holds the trips with a total wait of at most half an hour.")
> >
> > Figure 2: Every trip falls in the large box. The shaded part holds the trips with a total wait of at most half an hour.

> **NOTE:**
>
> **Definition 1 (Convolution)**
>
> Let $f$ and $g$ be two [measurable functions](https://morrison-lab.github.io/mds/measures-integrals.html#def-measurable-function) on the [real numbers](https://morrison-lab.github.io/mcs/chapters/sets.html#def-real-numbers), neither of them ever negative. The **convolution** of $f$ and $g$ is the [function](https://morrison-lab.github.io/mcs/chapters/functions.html#def-function) $f * g$ whose value at $s$ is the [integral](https://morrison-lab.github.io/mds/measures-integrals.html#def-integral) over $x$ of $f$ at $x$ times $g$ at $s - x$ [\[1\]](#ref-wikipedia_convolution), [\[2\]](#ref-wiktionary_convolution):
>
> $$(f * g)(s) \stackrel{\text{def}}{=}\int_{-\infty}^{\infty} f(x)\,g(s - x)\,dx
> \tag{6}$$
>
> The value can be $\infty$.

> **NOTE:**
>
> *Remark 1* (Convolution of functions with negative values).
>
> [Convolution](#def-convolution) also makes sense when $f$ and $g$ have negative values, as long as the [integral](https://morrison-lab.github.io/mds/measures-integrals.html#def-integral) in [Equation 6](#eq-def-convolution) has a value [\[1\]](#ref-wikipedia_convolution). This page needs only [densities](random-variables.llms.md#def-pdf), which are never negative, and for them the integral always has a value.

> **NOTE:**
>
> **Example 2 (The convolution of two flat densities is a triangle)**
>
> Let $f$ be the [density of](random-variables.llms.md#def-pdf) the [uniform distribution](random-variables.llms.md#def-uniform) on $\mathopen{}\left[0, 1\right]\mathclose{}$. Then $f(x)\,f(s - x)$ is $1$ if both $x$ and $s - x$ are between $0$ and $1$, and $0$ otherwise. Both hold when $x$ is between $s - 1$ and $s$, and also between $0$ and $1$. For $s \in \mathopen{}\left[0, 1\right]\mathclose{}$ these $x$ run from $0$ to $s$. For $s \in (1, 2]$ they run from $s - 1$ to $1$. For any other $s$ there are none. The [convolution](#def-convolution) $(f * f)(s)$ is the length of the [interval](https://morrison-lab.github.io/mcs/chapters/subsets.html#def-interval) of such $x$:
>
> $$(f * f)(s) =
> \begin{cases}
> s, & s \in \mathopen{}\left[0, 1\right]\mathclose{} \\
> 2 - s, & s \in (1, 2] \\
> 0, & \text{otherwise}
> \end{cases}
> \tag{7}$$
>
> For $s = 0.6$ the interval is $\mathopen{}\left[0, 0.6\right]\mathclose{}$, with length $0.6$. For $s = 1.5$ it is $\mathopen{}\left[0.5, 1\right]\mathclose{}$, with length $0.5$. [Figure 3](#fig-convolution) shows both.
>
> > **NOTE:**
> >
> > Show code
> >
> > ``` downlit
> > totals <- c(0.6, 1.5)
> > functions <- c("f(x)", "f(s - x)")
> >
> > boxes <-
> >   tidyr::expand_grid(
> >     s = totals,
> >     Function = functions
> >   ) |>
> >   dplyr::mutate(
> >     left = dplyr::if_else(
> >       condition = Function == "f(x)",
> >       true = 0,
> >       false = s - 1
> >     ),
> >     right = left + 1,
> >     Function = factor(
> >       Function,
> >       levels = functions
> >     ),
> >     panel = paste("s =", s)
> >   )
> >
> > overlaps <-
> >   boxes |>
> >   dplyr::summarize(
> >     left = max(left),
> >     right = min(right),
> >     .by = panel
> >   )
> >
> > box_lines <- c(
> >   "f(x)" = "solid",
> >   "f(s - x)" = "dashed"
> > )
> > box_x_label <- "x"
> > box_y_label <- "Value of the function"
> >
> > box_plot <-
> >   ggplot2::ggplot() +
> >   ggplot2::geom_rect(
> >     data = overlaps,
> >     mapping = ggplot2::aes(
> >       xmin = left,
> >       xmax = right,
> >       ymin = 0,
> >       ymax = 1
> >     ),
> >     fill = "#56B4E9",
> >     alpha = 0.5
> >   ) +
> >   ggplot2::geom_rect(
> >     data = boxes,
> >     mapping = ggplot2::aes(
> >       xmin = left,
> >       xmax = right,
> >       ymin = 0,
> >       ymax = 1,
> >       linetype = Function
> >     ),
> >     fill = NA,
> >     color = "gray20"
> >   ) +
> >   ggplot2::scale_linetype_manual(values = box_lines) +
> >   ggplot2::facet_wrap(facets = ggplot2::vars(panel)) +
> >   ggplot2::theme(legend.position = "bottom") +
> >   ggplot2::labs(
> >     x = box_x_label,
> >     y = box_y_label
> >   )
> >
> > print(box_plot)
> > ```
> >
> > [![Two panels, for s equal to 0.6 and 1.5. Each has a box of height 1 from 0 to 1 for the first function, and a dashed box of height 1 from s minus 1 to s for the second. The shaded overlap runs from 0 to 0.6 in the first panel and from 0.5 to 1 in the second.](sums_files/figure-html/unnamed-chunk-3-1.png)](sums_files/figure-html/unnamed-chunk-3-1.png "Figure 3: The product f(x)\,f(s - x) is 1 where the two boxes overlap (shaded). The length of the overlap is the value of f * f at s.")
> >
> > Figure 3: The product $f(x)\,f(s - x)$ is $1$ where the two boxes overlap (shaded). The length of the overlap is the value of $f * f$ at $s$.

> **NOTE:**
>
> **Theorem 2 (The density of a sum of two independent variables is the convolution of their densities)**
>
> Let $X$ and $Y$ be [independent](independence.llms.md#def-indpt) [continuous random variables](random-variables.llms.md#def-continuous-rv) with [densities](random-variables.llms.md#def-pdf) $\mathbb{f}_X$ and $\mathbb{f}_Y$. Then $X + Y$ is a continuous random variable, and the [convolution](#def-convolution) of $\mathbb{f}_X$ and $\mathbb{f}_Y$ is a [density of](random-variables.llms.md#def-pdf) $X + Y$:
>
> $$\mathbb{f}_{X + Y}(s) = \int_{-\infty}^{\infty} \mathbb{f}_X(x)\,\mathbb{f}_Y(s - x)\,dx
> \tag{8}$$
>
> At any $s$ where the [integral](https://morrison-lab.github.io/mds/measures-integrals.html#def-integral) is $\infty$, take the value $0$ instead.

> **NOTE:**
>
> *Proof*. [Theorem: Independence with densities: the joint density factors](independence.llms.md#thm-indpt-density) shows that the product $\mathbb{f}_X(x)\,\mathbb{f}_Y(y)$ is a [joint density](joint-conditional.llms.md#def-joint-pdf) of $X$ and $Y$. Let $a \le b$. The total $x + y$ is in $\mathopen{}\left[a, b\right]\mathclose{}$ [exactly when](https://morrison-lab.github.io/mcs/chapters/propositional-logic.html#def-iff) $y$ is between $a - x$ and $b - x$:
>
> $$\begin{aligned}
> &{\Pr\mathopen{}\left(X + Y \in \mathopen{}\left[a, b\right]\mathclose{}\right)\mathclose{}} \\
> &= \int_{-\infty}^{\infty} \int_{a - x}^{b - x} \mathbb{f}_X(x)\,\mathbb{f}_Y(y)\,dy\,dx
> && \text{(joint density)} \\
> &= \int_{-\infty}^{\infty} \int_{a}^{b} \mathbb{f}_X(x)\,\mathbb{f}_Y(s - x)\,ds\,dx
> && \text{(} s = x + y \text{, for each } x \text{)} \\
> &= \int_{a}^{b} \int_{-\infty}^{\infty} \mathbb{f}_X(x)\,\mathbb{f}_Y(s - x)\,dx\,ds
> && \text{(change the order)} \\
> &= \int_{a}^{b} (\mathbb{f}_X * \mathbb{f}_Y)(s)\,ds
> && \text{(}\href{#eq-def-convolution}{\text{Equation~6}}\text{)}
> \end{aligned}
> \tag{9}$$
>
> [Tonelli’s theorem](https://morrison-lab.github.io/mds/calculus-double-integrals.html#thm-tonelli-measure) allows the change of order because the [integrand](https://morrison-lab.github.io/mds/calculus-integration.html#def-integrand) is never negative.
>
> The same reasoning with $-\infty$ and $\infty$ in place of $a$ and $b$ shows that the [convolution](#def-convolution) has [integral](https://morrison-lab.github.io/mds/measures-integrals.html#def-integral) $1$ over all of $\mathbb{R}$. So it is $\infty$ only on a [set of measure](https://morrison-lab.github.io/mds/measures-measure-spaces.html#def-measure-zero) $0$, and replacing it by $0$ there changes no integral. When $a = b$, the last integral in [Equation 9](#eq-prf-density-sum) is $0$, so ${\Pr\mathopen{}\left(X + Y = a\right)\mathclose{}} = 0$, and $X + Y$ is [continuous](random-variables.llms.md#def-continuous-rv). The last line of [Equation 9](#eq-prf-density-sum) then says that the changed convolution is a [density of](random-variables.llms.md#def-pdf) $X + Y$.

> **NOTE:**
>
> **Example 3 (The total of two uniform waits is most often near one hour)**
>
> Let $X$ and $Y$ be the two waits of [Exercise 2](#exr-sum-two-waits). [Theorem 2](#thm-density-sum) and [Example 2](#exm-convolution) give the [density of](random-variables.llms.md#def-pdf) the total wait:
>
> $$\mathbb{f}_{X + Y}(s) =
> \begin{cases}
> s, & s \in \mathopen{}\left[0, 1\right]\mathclose{} \\
> 2 - s, & s \in (1, 2] \\
> 0, & \text{otherwise}
> \end{cases}
> \tag{10}$$
>
> Its largest value is $1$, at $s = 1$.
>
> [Equation 10](#eq-exm-density-sum) gives the same [probability](probability-basics.llms.md#def-probability) of a short total wait as [Solution 2](#sol-sum-two-waits):
>
> $$\begin{aligned}
> {\Pr\mathopen{}\left(X + Y \le \tfrac{1}{2}\right)\mathclose{}}
> &= \int_0^{1/2} s \, ds
> && \text{(}\href{#eq-exm-density-sum}{\text{Equation~10}}\text{)} \\
> &= \tfrac{1}{2} \cdot{\mathopen{}\left(\tfrac{1}{2}\right)\mathclose{}}^{2}
> && \text{(power rule)} \\
> &= \tfrac{1}{8}
> && \text{(multiply)}
> \end{aligned}
> \tag{11}$$
>
> [Figure 4](#fig-density-sum) compares this [density](random-variables.llms.md#def-pdf) with simulated waits. The bin width is 0.1 hours because wider bins hide the corner at 1 hour.
>
> > **NOTE:**
> >
> > Show code
> >
> > ``` downlit
> > set.seed(1)
> > n_trips <- 10000
> > first_wait <- stats::runif(n_trips)
> > second_wait <- stats::runif(n_trips)
> > trips <- tibble::tibble(total = first_wait + second_wait)
> >
> > triangle <-
> >   tibble::tribble(
> >     ~total, ~height,
> >     0, 0,
> >     1, 1,
> >     2, 0
> >   )
> >
> > wait_label <- "Total wait (hours)"
> > density_label <- "Density"
> >
> > trips_plot <-
> >   trips |>
> >   ggplot2::ggplot() +
> >   ggplot2::geom_histogram(
> >     mapping = ggplot2::aes(
> >       x = total,
> >       y = ggplot2::after_stat(density)
> >     ),
> >     binwidth = 0.1,
> >     boundary = 0,
> >     fill = "grey75",
> >     colour = "white"
> >   ) +
> >   ggplot2::geom_line(
> >     data = triangle,
> >     mapping = ggplot2::aes(
> >       x = total,
> >       y = height
> >     )
> >   ) +
> >   ggplot2::labs(
> >     x = wait_label,
> >     y = density_label
> >   )
> >
> > print(trips_plot)
> > ```
> >
> > [![A histogram of total waits from 0 to 2 hours. Its bars rise in a straight line to a height near 1 at one hour and fall in a straight line to 0 at two hours. A triangle drawn over the bars follows their tops.](sums_files/figure-html/unnamed-chunk-4-1.png)](sums_files/figure-html/unnamed-chunk-4-1.png "Figure 4: Histogram of the total wait on 10,000 simulated trips. The line is Equation 10.")
> >
> > Figure 4: Histogram of the total wait on 10,000 simulated trips. The line is [Equation 10](#eq-exm-density-sum).

# 3 Further reading

- Section 20 of Billingsley [\[3\]](#ref-billingsley1995probability) defines the [convolution](#def-convolution) of any two [distributions](random-variables.llms.md#def-distribution), with or without [densities](random-variables.llms.md#def-pdf).

# Definitions on this page

- [Definition 1 (Convolution)](#def-convolution)

# References

\[1\]

Wikipedia contributors, “Convolution — Wikipedia, the free encyclopedia.” 2027. Available: <https://en.wikipedia.org/wiki/Convolution>

\[2\]

Wiktionary contributors, “Convolution — Wiktionary, the free dictionary.” 2027. Available: <https://en.wiktionary.org/wiki/convolution>

\[3\]

P. Billingsley, *Probability and measure*, 3rd ed. in Wiley series in probability and mathematical statistics. New York: Wiley, 1995.

Back to top
