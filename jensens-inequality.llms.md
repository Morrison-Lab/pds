# Jensen’s inequality

Code

- [Show All Code](javascript:void(0))

- [Hide All Code](javascript:void(0))

- 

  ------------------------------------------------------------------------

- [View Source](javascript:void(0))

Published

Last modified: 2027-01-01 13:28:25 (PST)

Suppose that you know the mean fuel economy of some cars, in miles per gallon. Does it tell you the mean fuel that they use to drive 100 miles? It does not, because the [expectation of](expectation.llms.md#def-expectation) a [function](https://morrison-lab.github.io/mcs/chapters/functions.html#def-function) of a [random variable](random-variables.llms.md#def-random-variable) is usually not the function of the [expectation](expectation.llms.md#def-expectation). [Jensen’s inequality](#thm-jensen-expectation) says which of the two is at least as large as the other when the function is [convex](https://morrison-lab.github.io/mds/algebra-convexity.html#def-convex-function), and [Theorem 2](#thm-jensen-equality) says when they are equal.

# 1 A line under a convex function

> **NOTE:**
>
> **Lemma 1 (Each inner point of a convex function’s graph is on a line that is never above the graph)**
>
> Let $J$ be an [interval](https://morrison-lab.github.io/mcs/chapters/subsets.html#def-interval), and let $c$ be a number in $J$ that is not an [endpoint](https://morrison-lab.github.io/mcs/chapters/subsets.html#def-interval) of $J$. Let $g: J \to \mathbb{R}$ be a [function](https://morrison-lab.github.io/mcs/chapters/functions.html#def-function) that is [convex on](https://morrison-lab.github.io/vcods/optimization-convex-sets.html#def-convex-on) $J$:
>
> $$g(t x + (1 - t) y) \le t g(x) + (1 - t) g(y)
> \quad \text{for all } x, y \in J \text{ and } t \in \mathopen{}\left[0, 1\right]\mathclose{}
> \tag{1}$$
>
> There is a line through the [point](https://morrison-lab.github.io/lads/linear-algebra-vectors.html#def-real-coordinate-space) $(c, g(c))$ that is never above the [graph](https://morrison-lab.github.io/mcs/chapters/functions.html#def-graph) of $g$ on $J$. In symbols, there is a [slope](https://morrison-lab.github.io/mds/algebra-polynomials.html#def-slope) $s$ with:
>
> $$g(x) \ge g(c) + s \cdot(x - c)
> \quad \text{for every } x \in J
> \tag{2}$$

> **NOTE:**
>
> *Proof*. Since $c$ is not an [endpoint](https://morrison-lab.github.io/mcs/chapters/subsets.html#def-interval), $J$ has numbers on both sides of $c$. Let $a$ and $b$ be any numbers in $J$ with $a < c$ and $c < b$. Then $c = t a + (1 - t) b$ for the number $t = \frac{b - c}{b - a}$, which is between $0$ and $1$. Compare the [average rate of change](https://morrison-lab.github.io/mds/calculus-derivatives.html#def-difference-quotient) of $g$ from $a$ to $c$ with its average rate of change from $c$ to $b$:
>
> $$\begin{aligned}
> g(c)
> &\le t g(a) + (1 - t) g(b)
> && \text{(convexity)} \\
> (b - a) g(c)
> &\le (b - c) g(a) + (c - a) g(b)
> && \text{(multiply by } b - a \text{)} \\
> (b - c) \mathopen{}\left[g(c) - g(a)\right]\mathclose{}
> &\le (c - a) \mathopen{}\left[g(b) - g(c)\right]\mathclose{}
> && \text{(} b - a = (b - c) + (c - a) \text{)} \\
> \frac{g(c) - g(a)}{c - a}
> &\le \frac{g(b) - g(c)}{b - c}
> && \text{(divide by } (b - c)(c - a) \text{)}
> \end{aligned}
> \tag{3}$$
>
> So every [rate](https://morrison-lab.github.io/mds/calculus-derivatives.html#def-difference-quotient) on the left of $c$ is at most every rate on the right of $c$. Any rate on the right is then an [upper bound](https://morrison-lab.github.io/mds/algebra-convexity.html#def-upper-bound) for the rates on the left, so their [supremum](https://morrison-lab.github.io/mds/algebra-convexity.html#def-supremum) is a [real number](https://morrison-lab.github.io/mcs/chapters/sets.html#def-real-numbers). Let $s$ be this supremum. No rate on the left is more than $s$, and no rate on the right is less than $s$.
>
> The rate from $x$ to $c$ is at most $s$ when $x < c$, and the rate from $c$ to $x$ is at least $s$ when $x > c$. Multiply each rate by its positive [denominator](https://morrison-lab.github.io/mds/algebra-sums.html#def-denominator):
>
> $$\begin{aligned}
> g(c) - g(x) &\le s \cdot(c - x)
> && \text{(for } x < c \text{)} \\
> g(x) - g(c) &\ge s \cdot(x - c)
> && \text{(for } x > c \text{)}
> \end{aligned}
> \tag{4}$$
>
> Both lines rearrange to the claimed [inequality](https://morrison-lab.github.io/mcs/chapters/divisibility.html#def-inequality). For $x = c$, both sides of the claim are $g(c)$.

> **NOTE:**
>
> **Example 1 (Lines under the absolute value function)**
>
> The [absolute value](https://morrison-lab.github.io/mds/algebra-basics.html#def-absolute-value) [function](https://morrison-lab.github.io/mcs/chapters/functions.html#def-function) $g(x) = \mathopen{}\left|x\right|\mathclose{}$ is [convex](https://morrison-lab.github.io/mds/algebra-convexity.html#def-convex-function). [Lemma 1](#lem-line-below-convex) says that some line through $(0, 0)$ is never above the [graph](https://morrison-lab.github.io/mcs/chapters/functions.html#def-graph). Its [proof](https://morrison-lab.github.io/mcs/chapters/direct-proof.html#def-proof) gives a line with [slope](https://morrison-lab.github.io/mds/algebra-polynomials.html#def-slope) $s = -1$, which is the slope of the left arm. Every slope $s$ from $-1$ to $1$ works, because $s x \le \mathopen{}\left|x\right|\mathclose{}$ for such a slope. [Figure 1](#fig-line-below-convex) draws three of these lines.
>
> Show code
>
> ``` downlit
> v_graph <- tibble::tribble(
>   ~x, ~`g(x)`,
>   -2, 2,
>   0, 0,
>   2, 2
> )
> v_lines <- tibble::tribble(
>   ~slope, ~intercept,
>   -1, 0,
>   0, 0,
>   0.5, 0
> ) |>
>   dplyr::mutate(`slope s` = factor(slope))
>
> v_graph |>
>   ggplot2::ggplot() +
>   ggplot2::aes(
>     x = x,
>     y = `g(x)`
>   ) +
>   ggplot2::geom_line(linewidth = 1) +
>   ggplot2::geom_abline(
>     ggplot2::aes(
>       slope = slope,
>       intercept = intercept,
>       color = `slope s`
>     ),
>     data = v_lines,
>     linetype = "dashed",
>     linewidth = 1
>   ) +
>   ggplot2::theme(legend.position = "bottom")
> ```
>
> > **NOTE:**
> >
> > [![A black V with its corner at (0, 0), and three dashed lines through the corner with slopes -1, 0 and 0.5. The line with slope -1 covers the left arm of the V. The other two touch the V only at the corner.](jensens-inequality_files/figure-html/fig-line-below-convex-1.png)](jensens-inequality_files/figure-html/fig-line-below-convex-1.png "Figure 1: Three lines through the corner of the absolute value function. None of them is above the V at any x.")
> >
> > Figure 1: Three lines through the corner of the absolute value function. None of them is above the V at any x.

# 2 The inequality

> **NOTE:**
>
> **Theorem 1 (Jensen’s inequality: a convex function of the mean is at most the mean of the function)**
>
> Let $J$ be an [interval](https://morrison-lab.github.io/mcs/chapters/subsets.html#def-interval), such as the positive numbers or all of $\mathbb{R}$. Let $g: J \to \mathbb{R}$ be a [function](https://morrison-lab.github.io/mcs/chapters/functions.html#def-function) that is [convex on](https://morrison-lab.github.io/vcods/optimization-convex-sets.html#def-convex-on) $J$, as in [Equation 1](#eq-convex-on-interval). Let $X$ be a [random variable](random-variables.llms.md#def-random-variable) whose values are all in $J$, and let $X$ and $g(X)$ have defined [expectations](expectation.llms.md#def-expectation). The value of $g$ at the [expectation of](expectation.llms.md#def-expectation) $X$ is at most the expectation of $g(X)$ [\[1\]](#ref-wikipedia_jensens_inequality):
>
> $$g({\mathbb{E}\mathopen{}\left[X\right]\mathclose{}}) \le {\mathbb{E}\mathopen{}\left[g(X)\right]\mathclose{}}
> \tag{5}$$

> **NOTE:**
>
> *Proof*. Let $c = {\mathbb{E}\mathopen{}\left[X\right]\mathclose{}}$.
>
> First let $c$ be an [endpoint](https://morrison-lab.github.io/mcs/chapters/subsets.html#def-interval) of $J$. If $c$ is the right endpoint, then $c - X$ is never negative and has mean $0$. Such a variable is $0$ with [probability](probability-basics.llms.md#def-probability) $1$ [\[2\]](#ref-billingsley1995probability), so $X = c$ with probability $1$. Then $c$ is in $J$, and both sides of the claim are $g(c)$. The left endpoint works the same way, with $X - c$.
>
> Now let $c$ not be an endpoint of $J$. No value of $X$ is past an endpoint of $J$, so neither is the mean $c$, and $c$ is in $J$. [Lemma 1](#lem-line-below-convex) gives a [slope](https://morrison-lab.github.io/mds/algebra-polynomials.html#def-slope) $s$ with $g(x) - g(c) - s \cdot(x - c) \ge 0$ [for every](https://morrison-lab.github.io/mcs/chapters/predicates-quantifiers.html#def-universal-quantifier) $x$ in $J$. So the [random variable](random-variables.llms.md#def-random-variable) $g(X) - g(c) - s \cdot(X - c)$ is never negative, and neither is its mean:
>
> $$\begin{aligned}
> 0
> &\le {\mathbb{E}\mathopen{}\left[g(X) - g(c) - s \cdot(X - c)\right]\mathclose{}}
> && \text{(never negative)} \\
> &= {\mathbb{E}\mathopen{}\left[g(X)\right]\mathclose{}} - g(c) - s \cdot({\mathbb{E}\mathopen{}\left[X\right]\mathclose{}} - c)
> && \text{(}\href{expectation.html#thm-linearity-expectation}{\text{Theorem: Linearity of expectation}}\text{)} \\
> &= {\mathbb{E}\mathopen{}\left[g(X)\right]\mathclose{}} - g(c)
> && \text{(} {\mathbb{E}\mathopen{}\left[X\right]\mathclose{}} = c \text{)}
> \end{aligned}
> \tag{6}$$
>
> Add $g(c)$ to both sides.

> **NOTE:**
>
> **Example 2 (Fuel used by a randomly chosen car)**
>
> Choose one of the 392 cars in the Auto data [at random](probability-basics.llms.md#def-random-choice), as in [Example: The expected fuel economy of a randomly chosen car is the average over all the cars](expectation.llms.md#exm-population-mean-auto), and let $X$ be its fuel economy in miles per gallon. To drive 100 miles, the car uses $g(X)$ gallons of fuel, where
>
> $$g(x) = \frac{100}{x}
> \tag{7}$$
>
> The [second derivative](https://morrison-lab.github.io/mds/calculus-derivatives.html#def-second-derivative) of $g$ is $\frac{200}{x^3}$, which is positive [for every](https://morrison-lab.github.io/mcs/chapters/predicates-quantifiers.html#def-universal-quantifier) $x > 0$, so the [second-derivative test](https://morrison-lab.github.io/vcods/optimization-convexity.html#thm-convex-hessian) on the positive numbers shows that $g$ is [convex on](https://morrison-lab.github.io/vcods/optimization-convex-sets.html#def-convex-on) them.
>
> The mean fuel economy is ${\mathbb{E}\mathopen{}\left[X\right]\mathclose{}} =$ 23.45 miles per gallon. A car with exactly that economy uses $g({\mathbb{E}\mathopen{}\left[X\right]\mathclose{}}) =$ 4.27 gallons. [Theorem 1](#thm-jensen-expectation) says that the mean fuel used cannot be less, and it is in fact larger: ${\mathbb{E}\mathopen{}\left[g(X)\right]\mathclose{}} =$ 4.78 gallons. So the mean fuel economy of these cars gives too low a value for their mean fuel use. [Figure 2](#fig-jensen-expectation-auto) shows both numbers.
>
> Show code
>
> ``` downlit
> jensen_slope <- -100 / jensen_mean_mpg^2
> jensen_intercept <- 2 * jensen_at_mean
> jensen_marks <- tibble::tribble(
>   ~economy, ~used, ~quantity,
>   jensen_mean_mpg, jensen_mean_gallons, "mean of the fuel used",
>   jensen_mean_mpg, jensen_at_mean, "fuel used at the mean economy"
> )
>
> jensen_cars |>
>   ggplot2::ggplot() +
>   ggplot2::aes(
>     x = `fuel economy (miles per gallon)`,
>     y = `fuel used (gallons per 100 miles)`
>   ) +
>   ggplot2::geom_line() +
>   ggplot2::geom_point(
>     color = "grey50",
>     alpha = 0.4
>   ) +
>   ggplot2::geom_abline(
>     slope = jensen_slope,
>     intercept = jensen_intercept,
>     linetype = "dashed"
>   ) +
>   ggplot2::geom_point(
>     ggplot2::aes(
>       x = economy,
>       y = used,
>       color = quantity,
>       shape = quantity
>     ),
>     data = jensen_marks,
>     size = 3
>   ) +
>   ggplot2::theme(legend.position = "bottom")
> ```
>
> > **NOTE:**
> >
> > [![Grey dots along a falling curve that bends upward, from about 11 gallons at 9 miles per gallon to about 2 gallons at 47 miles per gallon. A dashed line touches the curve at 23 miles per gallon. One marker is at the point where they touch, and the other is straight above it.](jensens-inequality_files/figure-html/fig-jensen-expectation-auto-1.png)](jensens-inequality_files/figure-html/fig-jensen-expectation-auto-1.png "Figure 2: Fuel used against fuel economy for the cars in the Auto data. The dashed line touches the curve at the mean fuel economy, and is never above it. At that economy, the mean fuel used is above the curve.")
> >
> > Figure 2: Fuel used against fuel economy for the cars in the Auto data. The dashed line touches the curve at the mean fuel economy, and is never above it. At that economy, the mean fuel used is above the curve.

> **NOTE:**
>
> *Remark 1* (A weighted average is the case of finitely many values).
>
> If $X$ has [finitely many](https://morrison-lab.github.io/mcs/chapters/cardinality.html#def-finite-set) values, then ${\mathbb{E}\mathopen{}\left[X\right]\mathclose{}}$ is their [weighted average](https://morrison-lab.github.io/lads/linear-algebra-vectors.html#def-weighted-average) with their [probabilities](probability-basics.llms.md#def-probability) as weights. The [weighted-average version of Jensen’s inequality](https://morrison-lab.github.io/mds/algebra-convexity.html#thm-jensen) covers this case when $g$ is [convex on](https://morrison-lab.github.io/vcods/optimization-convex-sets.html#def-convex-on) all of $\mathbb{R}$.

> **NOTE:**
>
> **Exercise 1 (The square of a mean and the mean of a square)**
>
> Roll a fair die, and let $X$ be the number that it shows.
>
> Which is larger, the [square](https://morrison-lab.github.io/mds/algebra-basics.html#def-square) of the [expectation of](expectation.llms.md#def-expectation) $X$ or the expectation of its square?

> **NOTE:**
>
> *Solution 1*.
>
> The [function](https://morrison-lab.github.io/mcs/chapters/functions.html#def-function) $g(x) = x^2$ is [convex on](https://morrison-lab.github.io/vcods/optimization-convex-sets.html#def-convex-on) $\mathbb{R}$. So [Theorem 1](#thm-jensen-expectation) says that the [square](https://morrison-lab.github.io/mds/algebra-basics.html#def-square) of the [expectation](expectation.llms.md#def-expectation) is at most the [expectation of](expectation.llms.md#def-expectation) the square.
>
> To see that they differ, compute both. [Example: Expectation of a fair die roll](expectation.llms.md#exm-expectation-die) shows that the mean of a fair die is $3.5$, so ${\mathopen{}\left({\mathbb{E}\mathopen{}\left[X\right]\mathclose{}}\right)\mathclose{}}^{2} = 12.25$. The expectation of the square is:
>
> $$\begin{aligned}
> {\mathbb{E}\mathopen{}\left[X^2\right]\mathclose{}}
> &= \tfrac{1}{6} \cdot(1 + 4 + 9 + 16 + 25 + 36)
> && \text{(}\href{expectation.html#thm-lotus}{\text{Theorem on another page}}\text{)} \\
> &= \tfrac{91}{6}
> && \text{(add)} \\
> &\approx 15.17
> && \text{(divide)}
> \end{aligned}
> \tag{8}$$
>
> So the expectation of the square is larger.

# 3 The equality case

> **NOTE:**
>
> **Exercise 2 (A coin for which the two sides are equal)**
>
> A coin lands heads with [probability](probability-basics.llms.md#def-probability) $p$. Let $X$ be $1$ for heads and $0$ for tails.
>
> For which values of $p$ is the [square](https://morrison-lab.github.io/mds/algebra-basics.html#def-square) of the [expectation of](expectation.llms.md#def-expectation) $X$ equal to the expectation of its square?

> **NOTE:**
>
> *Solution 2*.
>
> The value $1$ has [probability](probability-basics.llms.md#def-probability) $p$ and the value $0$ adds nothing, so the [expectation](expectation.llms.md#def-expectation) is ${\mathbb{E}\mathopen{}\left[X\right]\mathclose{}} = p$. Since $1^2 = 1$ and $0^2 = 0$, the variable $X^2$ is the same as $X$, so ${\mathbb{E}\mathopen{}\left[X^2\right]\mathclose{}} = p$ too. Subtract the smaller side from the larger one:
>
> $$\begin{aligned}
> {\mathbb{E}\mathopen{}\left[X^2\right]\mathclose{}} - {\mathopen{}\left({\mathbb{E}\mathopen{}\left[X\right]\mathclose{}}\right)\mathclose{}}^{2}
> &= p - p^2
> && \text{(both expectations are } p \text{)} \\
> &= p (1 - p)
> && \text{(factor)}
> \end{aligned}
> \tag{9}$$
>
> It is $0$ only for $p = 0$ and $p = 1$. Such a coin always lands on the same side, so $X$ is constant.

> **NOTE:**
>
> **Theorem 2 (Jensen’s inequality for a strictly convex function is an equality only for a constant variable)**
>
> Let $J$ be an [interval](https://morrison-lab.github.io/mcs/chapters/subsets.html#def-interval), and let $g: J \to \mathbb{R}$ be a [function](https://morrison-lab.github.io/mcs/chapters/functions.html#def-function) that is [strictly convex](https://morrison-lab.github.io/mds/algebra-convexity.html#def-strictly-convex) on $J$, where the two numbers $x$ and $y$ are both in $J$:
>
> $$g(t x + (1 - t) y) < t g(x) + (1 - t) g(y)
> \quad \text{for all } x \ne y \text{ in } J \text{ and } t \in (0, 1)
> \tag{10}$$
>
> Let $X$ be a [random variable](random-variables.llms.md#def-random-variable) whose values are all in $J$, and let $X$ and $g(X)$ have defined [expectations](expectation.llms.md#def-expectation). The two sides of [Equation 5](#eq-jensen-expectation) are equal [exactly when](https://morrison-lab.github.io/mcs/chapters/propositional-logic.html#def-biconditional) $X$ equals its expectation ${\mathbb{E}\mathopen{}\left[X\right]\mathclose{}}$ with [probability](probability-basics.llms.md#def-probability) $1$:
>
> $$g({\mathbb{E}\mathopen{}\left[X\right]\mathclose{}}) = {\mathbb{E}\mathopen{}\left[g(X)\right]\mathclose{}}
> \iff
> \Pr(X = {\mathbb{E}\mathopen{}\left[X\right]\mathclose{}}) = 1
> \tag{11}$$

> **NOTE:**
>
> *Proof*. Let $c = {\mathbb{E}\mathopen{}\left[X\right]\mathclose{}}$. If $X = c$ with [probability](probability-basics.llms.md#def-probability) $1$, then both sides are $g(c)$.
>
> For the other direction, suppose that $g(c) = {\mathbb{E}\mathopen{}\left[g(X)\right]\mathclose{}}$. First let $c$ be an [endpoint](https://morrison-lab.github.io/mcs/chapters/subsets.html#def-interval) of $J$. Then one of $X - c$ and $c - X$ is never negative, and its mean is $0$. Such a variable is $0$ with probability $1$ [\[2\]](#ref-billingsley1995probability), so $X = c$ with probability $1$.
>
> Now let $c$ not be an endpoint of $J$. No value of $X$ is past an endpoint of $J$, so neither is the mean $c$, and $c$ is in $J$. Let $s$ be the [slope](https://morrison-lab.github.io/mds/algebra-polynomials.html#def-slope) that [Lemma 1](#lem-line-below-convex) gives for $c$, and let
>
> $$d(x) = g(x) - g(c) - s \cdot(x - c)
> \tag{12}$$
>
> This gap is never negative. It is positive [for every](https://morrison-lab.github.io/mcs/chapters/predicates-quantifiers.html#def-universal-quantifier) $x$ in $J$ other than $c$. To see why, take such an $x$, and let $z = \frac{x + c}{2}$ be the midpoint of $x$ and $c$:
>
> $$\begin{aligned}
> \tfrac{1}{2} g(x) + \tfrac{1}{2} g(c)
> &> g(z)
> && \text{(strict convexity, } t = \tfrac{1}{2} \text{)} \\
> &\ge g(c) + s \cdot(z - c)
> && \text{(}\href{#lem-line-below-convex}{\text{Lemma~1}}\text{)} \\
> &= g(c) + \tfrac{1}{2} s \cdot(x - c)
> && \text{(} z - c = \tfrac{1}{2} (x - c) \text{)}
> \end{aligned}
> \tag{13}$$
>
> Subtract the last line from the first and double both sides:
>
> $$d(x) > 0 \quad \text{for every } x \ne c \text{ in } J
> \tag{14}$$
>
> [Theorem: Linearity of expectation](expectation.llms.md#thm-linearity-expectation) shows that the mean of the gap is $0$:
>
> $$\begin{aligned}
> {\mathbb{E}\mathopen{}\left[d(X)\right]\mathclose{}}
> &= {\mathbb{E}\mathopen{}\left[g(X)\right]\mathclose{}} - g(c) - s \cdot({\mathbb{E}\mathopen{}\left[X\right]\mathclose{}} - c)
> && \text{(linearity)} \\
> &= 0
> && \text{(} {\mathbb{E}\mathopen{}\left[g(X)\right]\mathclose{}} = g(c) \text{ and } {\mathbb{E}\mathopen{}\left[X\right]\mathclose{}} = c \text{)}
> \end{aligned}
> \tag{15}$$
>
> The gap $d(X)$ is never negative and has mean $0$, so it is $0$ with probability $1$, as in the endpoint case. The gap is $0$ only at $c$, so $X = c$ with probability $1$.

> **NOTE:**
>
> **Example 3 (The mean fuel use must be larger when the cars differ)**
>
> In [Example 2](#exm-jensen-expectation-auto), the mean fuel used is larger than the fuel used at the mean economy. We can show this order without computing either number.
>
> The [function](https://morrison-lab.github.io/mcs/chapters/functions.html#def-function) $g(x) = \frac{100}{x}$ satisfies [Equation 10](#eq-strictly-convex-on-interval) on the positive numbers. For $x \ne y$ and $t \in (0, 1)$, subtract the left side from the right side:
>
> $$\begin{aligned}
> &\frac{100 t}{x} + \frac{100 (1 - t)}{y} - \frac{100}{t x + (1 - t) y} \\
> &= \frac{100 \, t (1 - t) {\mathopen{}\left(x - y\right)\mathclose{}}^{2}}{x y \, (t x + (1 - t) y)}
> && \text{(common denominator)} \\
> &> 0
> && \text{(every factor is positive)}
> \end{aligned}
> \tag{16}$$
>
> The cars do not all have the same fuel economy, so $X$ is not constant. Then [Theorem 2](#thm-jensen-equality) says that the two sides differ, and [Theorem 1](#thm-jensen-expectation) says that the mean fuel used is the larger one.
>
> If every car had the same economy of $25$ miles per gallon, then both sides would be $\frac{100}{25} = 4$ gallons.

# 4 Concave functions

> **NOTE:**
>
> **Corollary 1 (The mean of a concave function is at most the function of the mean)**
>
> Let $J$ be an [interval](https://morrison-lab.github.io/mcs/chapters/subsets.html#def-interval), and let $g: J \to \mathbb{R}$ be a [function](https://morrison-lab.github.io/mcs/chapters/functions.html#def-function) that is [concave](https://morrison-lab.github.io/mds/algebra-convexity.html#def-concave) on $J$: its negative $-g$ is [convex on](https://morrison-lab.github.io/vcods/optimization-convex-sets.html#def-convex-on) $J$. Let $X$ be a [random variable](random-variables.llms.md#def-random-variable) whose values are all in $J$, and let $X$ and $g(X)$ have defined [expectations](expectation.llms.md#def-expectation). The [expectation of](expectation.llms.md#def-expectation) $g(X)$ is at most the value of $g$ at the expectation of $X$:
>
> $${\mathbb{E}\mathopen{}\left[g(X)\right]\mathclose{}} \le g({\mathbb{E}\mathopen{}\left[X\right]\mathclose{}})
> \tag{17}$$

> **NOTE:**
>
> *Proof*. $$\begin{aligned}
> -g({\mathbb{E}\mathopen{}\left[X\right]\mathclose{}})
> &\le {\mathbb{E}\mathopen{}\left[-g(X)\right]\mathclose{}}
> && \text{(}\href{#thm-jensen-expectation}{\text{Theorem~1}}\text{ for } -g \text{)} \\
> &= -{\mathbb{E}\mathopen{}\left[g(X)\right]\mathclose{}}
> && \text{(}\href{expectation.html#thm-linearity-expectation}{\text{Theorem: Linearity of expectation}}\text{)}
> \end{aligned}
> \tag{18}$$
>
> Multiply both sides by $-1$, which reverses the [inequality](https://morrison-lab.github.io/mcs/chapters/divisibility.html#def-inequality).

> **NOTE:**
>
> **Example 4 (A bet with a good mean and a bad mean logarithm)**
>
> A fair coin decides a bet on all of your money. Heads multiplies the money by $1.5$, and tails multiplies it by $0.6$. Let $X$ be the factor. Its [expectation](expectation.llms.md#def-expectation) is:
>
> $$\begin{aligned}
> {\mathbb{E}\mathopen{}\left[X\right]\mathclose{}}
> &= \tfrac{1}{2} \cdot 1.5 + \tfrac{1}{2} \cdot 0.6
> && \text{(weight each value by its probability)} \\
> &= 1.05
> && \text{(add)}
> \end{aligned}
> \tag{19}$$
>
> The [natural logarithm](https://morrison-lab.github.io/mds/algebra-exponentials.html#def-natural-log) has the [second derivative](https://morrison-lab.github.io/mds/calculus-derivatives.html#def-second-derivative) $-\frac{1}{x^2}$, so it is [concave](https://morrison-lab.github.io/mds/algebra-convexity.html#def-concave) on the positive numbers. The [expectation of](expectation.llms.md#def-expectation) the [logarithm](https://morrison-lab.github.io/mds/algebra-exponentials.html#def-natural-log) is:
>
> $$\begin{aligned}
> {\mathbb{E}\mathopen{}\left[{\operatorname{log}\mathopen{}\left\{X\right\}\mathclose{}}\right]\mathclose{}}
> &= \tfrac{1}{2} {\operatorname{log}\mathopen{}\left\{1.5\right\}\mathclose{}} + \tfrac{1}{2} {\operatorname{log}\mathopen{}\left\{0.6\right\}\mathclose{}}
> && \text{(}\href{expectation.html#thm-lotus}{\text{Theorem on another page}}\text{)} \\
> &= \tfrac{1}{2} {\operatorname{log}\mathopen{}\left\{0.9\right\}\mathclose{}}
> && \text{(add the logarithms)} \\
> &\approx -0.053
> && \text{(compute)}
> \end{aligned}
> \tag{20}$$
>
> [Corollary 1](#cor-jensen-expectation-concave) says that the mean logarithm is at most ${\operatorname{log}\mathopen{}\left\{{\mathbb{E}\mathopen{}\left[X\right]\mathclose{}}\right\}\mathclose{}}$, and ${\operatorname{log}\mathopen{}\left\{1.05\right\}\mathclose{}}$ is about $0.049$. Here the two even have different signs. The mean factor is more than $1$, but one win and one loss together multiply the money by $1.5 \cdot 0.6 = 0.9$.

# References

\[1\]

Wikipedia contributors, “Jensen’s inequality — Wikipedia, the free encyclopedia.” 2027. Available: <https://en.wikipedia.org/wiki/Jensen%27s_inequality>

\[2\]

P. Billingsley, *Probability and measure*, 3rd ed. in Wiley series in probability and mathematical statistics. New York: Wiley, 1995.

Back to top
