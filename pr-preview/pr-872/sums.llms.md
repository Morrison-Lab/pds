# Sums of independent random variables

Code

Published

Last modified: 2027-01-01 15:57:54 (PST)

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
> *Remark 1* (Convolution of functions with negative values).
>
> [Convolution](#def-convolution) also makes sense when $f$ and $g$ have negative values, as long as the [integral](https://morrison-lab.github.io/mds/measures-integrals.html#def-integral) in [Equation 6](#eq-def-convolution) has a value [\[1\]](#ref-wikipedia_convolution). This page needs only [densities](random-variables.llms.md#def-pdf), which are never negative, and for them the integral always has a value.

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

# 3 Gaussian variables

> **NOTE:**
>
> **Exercise 3 (The variance of a signal with interference)** A sensor receives a signal plus interference. The signal has a [Gaussian distribution](random-variables.llms.md#def-normal) with [mean](expectation.llms.md#def-expectation) $0$ and [variance](variance-covariance.llms.md#def-variance) $4$. The interference has a Gaussian distribution with mean $0$ and variance $1$, and is [independent](independence.llms.md#def-indpt) of the signal.
>
> What is the variance of what the sensor receives?

> **NOTE:**
>
> *Solution 3*.
>
> Let $X$ be the signal and $Y$ the interference. The sensor receives $X + Y$. [Corollary: Variance of a sum of independent random variables](covariance-matrix.llms.md#cor-var-sum-indpt) says that the [variances](variance-covariance.llms.md#def-variance) of [independent](independence.llms.md#def-indpt) variables add up when both variances are less than $\infty$:
>
> $$\begin{aligned}
> {\operatorname{Var}\mathopen{}\left(X + Y\right)\mathclose{}}
> &= {\operatorname{Var}\mathopen{}\left(X\right)\mathclose{}} + {\operatorname{Var}\mathopen{}\left(Y\right)\mathclose{}}
> && \text{(independence)} \\
> &= 4 + 1
> && \text{(the two variances)} \\
> &= 5
> && \text{(add)}
> \end{aligned}
> \tag{12}$$
>
> The variance is $5$.

> **NOTE:**
>
> **Theorem 3 (The sum of two independent Gaussian variables is Gaussian)**
>
> Let $X \sim {\operatorname{N}\mathopen{}\left(\mu_X, a\right)\mathclose{}}$ and $Y \sim {\operatorname{N}\mathopen{}\left(\mu_Y, b\right)\mathclose{}}$ be [independent](independence.llms.md#def-indpt) [random variables](random-variables.llms.md#def-random-variable), with [variances](variance-covariance.llms.md#def-variance) $a$ and $b$. Then $X + Y$ has the [Gaussian distribution](random-variables.llms.md#def-normal) with [mean](expectation.llms.md#def-expectation) $\mu_X + \mu_Y$ and [variance](variance-covariance.llms.md#def-variance) $a + b$:
>
> $$X + Y \sim {\operatorname{N}\mathopen{}\left(\mu_X + \mu_Y, a + b\right)\mathclose{}}
> \tag{13}$$

> **NOTE:**
>
> *Proof*. Let $U \stackrel{\text{def}}{=}X - \mu_X$, $V \stackrel{\text{def}}{=}Y - \mu_Y$, and $c \stackrel{\text{def}}{=}a + b$. [Theorem: Gaussian distributions are closed under affine transformations](cumulative-distributions.llms.md#thm-normal-affine) gives $U \sim {\operatorname{N}\mathopen{}\left(0, a\right)\mathclose{}}$ and $V \sim {\operatorname{N}\mathopen{}\left(0, b\right)\mathclose{}}$. The two are [independent](independence.llms.md#def-indpt), as [Theorem: Functions of separate independent random variables are independent](independence.llms.md#thm-indpt-functions) shows.
>
> **[Completing the square](https://morrison-lab.github.io/mds/algebra-polynomials.html#def-completing-the-square).** Put the parts with $x$ into a single term:
>
> $$\frac{x^2}{a} + \frac{(s - x)^2}{b}
> = \frac{s^2}{c} + \frac{c}{a b} \mathopen{}\left(x - \frac{a s}{c}\right)\mathclose{}^2
> \tag{14}$$
>
> To check [Equation 14](#eq-gaussian-sum-square), compare the two sides as [polynomials](https://morrison-lab.github.io/mds/algebra-polynomials.html#def-polynomial) in $x$. On both sides, the [coefficient](https://morrison-lab.github.io/mds/algebra-polynomials.html#def-polynomial-coefficient) of $x^2$ is $\tfrac{1}{a} + \tfrac{1}{b} = \tfrac{c}{a b}$. On both sides, the coefficient of $x$ is $-\tfrac{2 s}{b}$. The parts without $x$ agree too. On the right side they are:
>
> $$\begin{aligned}
> \frac{s^2}{c} + \frac{c}{a b} \cdot\frac{a^2 s^2}{c^2}
> &= \frac{s^2}{c} + \frac{a s^2}{b c}
> && \text{(cancel } a \text{ and } c \text{)} \\
> &= \frac{(b + a) s^2}{b c}
> && \text{(common denominator)} \\
> &= \frac{s^2}{b}
> && \text{(} a + b = c \text{)}
> \end{aligned}
> \tag{15}$$
>
> The left side has the same part $\tfrac{s^2}{b}$.
>
> **The [density](random-variables.llms.md#def-pdf).** [Theorem 2](#thm-density-sum) gives a [density of](random-variables.llms.md#def-pdf) $U + V$:
>
> $$\begin{aligned}
> &\mathbb{f}_{U + V}(s) \\
> &= \int_{-\infty}^{\infty} \frac{1}{\sqrt{2\pi a}} \text{e}^{-\frac{x^2}{2a}} \cdot\frac{1}{\sqrt{2\pi b}} \text{e}^{-\frac{(s - x)^2}{2b}} \, dx
> && \text{(two Gaussian densities)} \\
> &= \frac{1}{2\pi \sqrt{a b}} \, \text{e}^{-\frac{s^2}{2c}} \int_{-\infty}^{\infty} \text{e}^{-\frac{c}{2 a b} \mathopen{}\left(x - \frac{a s}{c}\right)\mathclose{}^2} \, dx
> && \text{(}\href{#eq-gaussian-sum-square}{\text{Equation~14}}\text{)} \\
> &= \frac{1}{2\pi \sqrt{a b}} \, \text{e}^{-\frac{s^2}{2c}} \cdot\sqrt{2\pi \cdot\frac{a b}{c}}
> && \text{(Gaussian integral)} \\
> &= \frac{1}{\sqrt{2\pi c}} \, \text{e}^{-\frac{s^2}{2c}}
> && \text{(cancel } \sqrt{2 \pi a b} \text{)}
> \end{aligned}
> \tag{16}$$
>
> The second equality multiplies both sides of [Equation 14](#eq-gaussian-sum-square) by $-\tfrac{1}{2}$. The third equality uses [Theorem: The normal density integrates to 1](random-variables.llms.md#thm-normal-density) with [mean](expectation.llms.md#def-expectation) $a s / c$ and [variance](variance-covariance.llms.md#def-variance) $a b / c$. The last line is the density of ${\operatorname{N}\mathopen{}\left(0, c\right)\mathclose{}}$, so $U + V \sim {\operatorname{N}\mathopen{}\left(0, c\right)\mathclose{}}$.
>
> **The [means](expectation.llms.md#def-expectation).** $X + Y$ is $U + V$ plus the number $\mu_X + \mu_Y$, so [Theorem: Gaussian distributions are closed under affine transformations](cumulative-distributions.llms.md#thm-normal-affine) gives [Equation 13](#eq-gaussian-sum).

> **NOTE:**
>
> **Example 4 (Interference spreads out the received signal, which stays Gaussian)**
>
> Let $X \sim {\operatorname{N}\mathopen{}\left(0, 4\right)\mathclose{}}$ be the signal and $Y \sim {\operatorname{N}\mathopen{}\left(0, 1\right)\mathclose{}}$ the interference of [Exercise 3](#exr-noisy-signal). [Theorem 3](#thm-gaussian-sum) gives the whole [distribution](random-variables.llms.md#def-distribution) of what the sensor receives, not only its [variance](variance-covariance.llms.md#def-variance):
>
> $$X + Y \sim {\operatorname{N}\mathopen{}\left(0, 5\right)\mathclose{}}
> \tag{17}$$
>
> [Figure 5](#fig-gaussian-sum) shows the three [densities](random-variables.llms.md#def-pdf). The received curve is flatter and wider than both of the others.
>
> > **NOTE:**
> >
> > Show code
> >
> > ``` downlit
> > curves <-
> >   tibble::tribble(
> >     ~Variable, ~variance,
> >     "Signal", 4,
> >     "Interference", 1,
> >     "Received", 5
> >   ) |>
> >   tidyr::expand_grid(value = -80:80 / 10) |>
> >   dplyr::mutate(
> >     density = stats::dnorm(
> >       value,
> >       sd = sqrt(variance)
> >     )
> >   )
> >
> > value_label <- "Value"
> > density_label <- "Density"
> >
> > curves_plot <-
> >   curves |>
> >   ggplot2::ggplot() +
> >   ggplot2::aes(
> >     x = value,
> >     y = density,
> >     color = Variable,
> >     linetype = Variable
> >   ) +
> >   ggplot2::geom_line() +
> >   ggplot2::labs(
> >     x = value_label,
> >     y = density_label
> >   )
> >
> > print(curves_plot)
> > ```
> >
> > [![Three bell curves centered at 0. The interference is tall and narrow, with a peak near 0.4. The signal peaks near 0.2. The received sum is a little lower and wider than the signal, with a peak near 0.18.](sums_files/figure-html/unnamed-chunk-5-1.png)](sums_files/figure-html/unnamed-chunk-5-1.png "Figure 5: Densities of the signal, the interference, and the received total.")
> >
> > Figure 5: [Densities](random-variables.llms.md#def-pdf) of the signal, the interference, and the received total.

# 4 Gamma variables

> **NOTE:**
>
> **Exercise 4 (No second call in the first hour)** Calls reach a help line at a [rate](distributions.llms.md#def-event-rate) of $2$ per hour. The time to the first call and the time from the first call to the second are [independent](independence.llms.md#def-indpt), and each has the [exponential distribution with rate](random-variables.llms.md#def-exponential) $2$.
>
> What is the [probability](probability-basics.llms.md#def-probability) that the second call comes after more than $1$ hour?

> **NOTE:**
>
> *Solution 4*.
>
> Let $X$ and $Y$ be the two times in hours. The second call comes at the time $X + Y$. For $s > 0$, [Theorem 2](#thm-density-sum) gives its [density](random-variables.llms.md#def-pdf):
>
> $$\begin{aligned}
> \mathbb{f}_{X + Y}(s)
> &= \int_0^s 2 \text{e}^{-2x} \cdot 2 \text{e}^{-2(s - x)} \, dx
> && \text{(no time is negative)} \\
> &= \int_0^s 4 \text{e}^{-2s} \, dx
> && \text{(add the exponents)} \\
> &= 4 s \, \text{e}^{-2s}
> && \text{(constant in } x \text{)}
> \end{aligned}
> \tag{18}$$
>
> An [antiderivative](https://morrison-lab.github.io/mds/calculus-integration.html#def-antiderivative) of $4 s \, \text{e}^{-2s}$ is $-(2s + 1) \text{e}^{-2s}$, which goes to $0$ as $s$ grows:
>
> $$\begin{aligned}
> {\Pr\mathopen{}\left(X + Y > 1\right)\mathclose{}}
> &= \int_1^{\infty} 4 s \, \text{e}^{-2s} \, ds
> && \text{(}\href{#eq-sol-second-call-density}{\text{Equation~18}}\text{)} \\
> &= 0 - \mathopen{}\left(-(2 \cdot 1 + 1) \text{e}^{-2 \cdot 1}\right)\mathclose{}
> && \text{(use the antiderivative)} \\
> &= 3 \text{e}^{-2}
> && \text{(multiply)} \\
> &\approx 0.406
> && \text{(round)}
> \end{aligned}
> \tag{19}$$
>
> The [probability](probability-basics.llms.md#def-probability) is about $0.406$.

> **NOTE:**
>
> **Theorem 4 (The sum of two independent gamma variables with the same rate is gamma)**
>
> Let $X \sim {\operatorname{Gam}\mathopen{}\left(\alpha, {\lambda}\right)\mathclose{}}$ and $Y \sim {\operatorname{Gam}\mathopen{}\left(\beta, {\lambda}\right)\mathclose{}}$ be [independent](independence.llms.md#def-indpt) [random variables](random-variables.llms.md#def-random-variable). Then $X + Y$ has the [gamma distribution](distributions.llms.md#def-gamma) with the same [rate](distributions.llms.md#def-event-rate) ${\lambda}$, and its shape is the [sum](https://morrison-lab.github.io/mds/algebra-sums.html#def-summation) $\alpha+ \beta$ of the two shapes:
>
> $$X + Y \sim {\operatorname{Gam}\mathopen{}\left(\alpha+ \beta, {\lambda}\right)\mathclose{}}
> \tag{20}$$

> **NOTE:**
>
> *Proof*. Both [densities](random-variables.llms.md#def-pdf) are $0$ at every negative number, so for $s > 0$ only the values $x \in (0, s)$ count in [Equation 8](#eq-density-sum):
>
> $$\begin{aligned}
> &\mathbb{f}_{X + Y}(s) \\
> &= \int_0^s \frac{{\lambda}^{\alpha}}{\Gamma(\alpha)} \, x^{\alpha- 1} \text{e}^{-{\lambda}x}
> \\
> &\qquad \cdot\frac{{\lambda}^{\beta}}{\Gamma(\beta)} \, (s - x)^{\beta- 1} \text{e}^{-{\lambda}(s - x)} \, dx
> && \text{(two gamma densities)} \\
> &= \frac{{\lambda}^{\alpha+ \beta} \, \text{e}^{-{\lambda}s}}{\Gamma(\alpha)\,\Gamma(\beta)} \int_0^s x^{\alpha- 1} (s - x)^{\beta- 1} \, dx
> && \text{(collect constants)} \\
> &= \frac{{\lambda}^{\alpha+ \beta} \, \text{e}^{-{\lambda}s}}{\Gamma(\alpha)\,\Gamma(\beta)} \, s^{\alpha+ \beta- 1} \, B(\alpha, \beta)
> && \text{(beta function)} \\
> &= \frac{{\lambda}^{\alpha+ \beta}}{\Gamma(\alpha+ \beta)} \, s^{\alpha+ \beta- 1} \text{e}^{-{\lambda}s}
> && \text{(ratio of gamma functions)}
> \end{aligned}
> \tag{21}$$
>
> The third equality substitutes $x = s t$, which turns the [integral](https://morrison-lab.github.io/mds/measures-integrals.html#def-integral) into $s^{\alpha+ \beta- 1}$ times the [beta function](beta-distribution.llms.md#def-beta-function) $B(\alpha, \beta)$. The last equality is [Theorem: The beta function is a ratio of gamma functions](beta-distribution.llms.md#thm-beta-function-gamma). For $s < 0$ the product in [Equation 8](#eq-density-sum) is $0$ [for every](https://morrison-lab.github.io/mcs/chapters/predicates-quantifiers.html#def-universal-quantifier) $x$. The value at $s = 0$ changes no [probability](probability-basics.llms.md#def-probability). So the [density of](random-variables.llms.md#def-pdf) $X + Y$ is the one in [Definition: Gamma distribution](distributions.llms.md#def-gamma) with shape $\alpha+ \beta$ and [rate](distributions.llms.md#def-event-rate) ${\lambda}$.

> **NOTE:**
>
> **Example 5 (The time to the third call has a gamma distribution)**
>
> This example goes on from [Exercise 4](#exr-second-call) to the third call. Let $T_1$ be the time to the first call, and let $T_2$ and $T_3$ be the next two times between calls. Suppose that all three are [independent](independence.llms.md#def-indpt), and that each has the [exponential distribution with rate](random-variables.llms.md#def-exponential) $2$. [Corollary: The gamma distribution with shape 1 is the exponential](distributions.llms.md#cor-gamma-exponential) says that this [distribution](random-variables.llms.md#def-distribution) is ${\operatorname{Gam}\mathopen{}\left(1, 2\right)\mathclose{}}$.
>
> [Theorem 4](#thm-gamma-sum) gives the time to the second call:
>
> $$T_1 + T_2 \sim {\operatorname{Gam}\mathopen{}\left(2, 2\right)\mathclose{}}
> \tag{22}$$
>
> Its [density](random-variables.llms.md#def-pdf) $4 s \, \text{e}^{-2s}$ is the one in [Solution 4](#sol-second-call). $T_1 + T_2$ and $T_3$ are independent by [Theorem: Functions of separate groups of independent random variables are independent](independence.llms.md#thm-indpt-groups), which [also holds for continuous variables](independence.llms.md#rem-indpt-groups). So [Theorem 4](#thm-gamma-sum) applies once more, to the third call:
>
> $$T_1 + T_2 + T_3 \sim {\operatorname{Gam}\mathopen{}\left(3, 2\right)\mathclose{}}
> \tag{23}$$
>
> The [mean](expectation.llms.md#def-expectation) time to the third call is $\tfrac{3}{2}$ hours, because [Corollary: Mean of the gamma distribution](distributions.llms.md#cor-gamma-mean) says that the mean is the shape $3$ divided by the [rate](distributions.llms.md#def-event-rate) $2$. [Figure 6](#fig-gamma-sum) compares the three densities with simulated calls.
>
> > **NOTE:**
> >
> > Show code
> >
> > ``` downlit
> > set.seed(1)
> > n_days <- 10000
> > call_rate <- 2
> >
> > calls <-
> >   tidyr::expand_grid(
> >     day = 1:n_days,
> >     call = 1:3
> >   ) |>
> >   dplyr::mutate(
> >     wait = stats::rexp(
> >       n_days * 3,
> >       rate = call_rate
> >     )
> >   ) |>
> >   dplyr::mutate(
> >     time = cumsum(wait),
> >     .by = day
> >   ) |>
> >   dplyr::mutate(panel = paste("Call", call))
> >
> > call_curves <-
> >   tidyr::expand_grid(
> >     call = 1:3,
> >     time = 1:400 / 100
> >   ) |>
> >   dplyr::mutate(
> >     density = stats::dgamma(
> >       time,
> >       shape = call,
> >       rate = call_rate
> >     ),
> >     panel = paste("Call", call)
> >   )
> >
> > time_limits <- c(0, 4)
> > time_label <- "Time of the call (hours)"
> > density_label <- "Density"
> >
> > calls_plot <-
> >   calls |>
> >   ggplot2::ggplot() +
> >   ggplot2::geom_histogram(
> >     mapping = ggplot2::aes(
> >       x = time,
> >       y = ggplot2::after_stat(density)
> >     ),
> >     binwidth = 0.1,
> >     boundary = 0,
> >     fill = "grey75",
> >     colour = "grey75"
> >   ) +
> >   ggplot2::geom_line(
> >     data = call_curves,
> >     mapping = ggplot2::aes(
> >       x = time,
> >       y = density
> >     )
> >   ) +
> >   ggplot2::facet_wrap(facets = ggplot2::vars(panel)) +
> >   ggplot2::coord_cartesian(xlim = time_limits) +
> >   ggplot2::labs(
> >     x = time_label,
> >     y = density_label
> >   )
> >
> > print(calls_plot)
> > ```
> >
> > [![Three panels of histograms with curves over them, for the time to the first, second, and third call. The first falls from a height near 2. The second peaks at half an hour, and the third has a lower peak at one hour. Each panel has a longer tail than the one before. Each curve follows its bars.](sums_files/figure-html/unnamed-chunk-6-1.png)](sums_files/figure-html/unnamed-chunk-6-1.png "Figure 6: Histograms of the times of the first three calls on 10,000 simulated days. The lines are the densities of {\operatorname{Gam}\mathopen{}\left(1, 2\right)\mathclose{}}, {\operatorname{Gam}\mathopen{}\left(2, 2\right)\mathclose{}}, and {\operatorname{Gam}\mathopen{}\left(3, 2\right)\mathclose{}}.")
> >
> > Figure 6: Histograms of the times of the first three calls on 10,000 simulated days. The lines are the [densities](random-variables.llms.md#def-pdf) of ${\operatorname{Gam}\mathopen{}\left(1, 2\right)\mathclose{}}$, ${\operatorname{Gam}\mathopen{}\left(2, 2\right)\mathclose{}}$, and ${\operatorname{Gam}\mathopen{}\left(3, 2\right)\mathclose{}}$.
>
> The bin width is 0.1 hours because wider bins hide the steep fall in the first panel. The horizontal axis stops at 4 hours, because few third calls come later.

# 5 Further reading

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
