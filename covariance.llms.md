# Covariance and correlation

Code

- [Show All Code](javascript:void(0))

- [Hide All Code](javascript:void(0))

- 

  ------------------------------------------------------------------------

- [View Source](javascript:void(0))

Published

Last modified: 2027-01-01 19:53:40 (PST)

# 1 Covariance

> **NOTE:**
>
> **Definition 1 (Covariance)**
>
> The **covariance** of two [random variables](random-variables.llms.md#def-random-variable) $X$ and $Y$ with ${\mathbb{E}\mathopen{}\left[X^2\right]\mathclose{}} < \infty$ and ${\mathbb{E}\mathopen{}\left[Y^2\right]\mathclose{}} < \infty$ [\[1\]](#ref-wikipedia_covariance), [\[2\]](#ref-wiktionary_covariance) is:
>
> $${\operatorname{Cov}\mathopen{}\left(X,Y\right)\mathclose{}} \stackrel{\text{def}}{=}{\mathbb{E}\mathopen{}\left[{\mathopen{}\left(X - {\mathbb{E}\mathopen{}\left[X\right]\mathclose{}}\right)\mathclose{}}{\mathopen{}\left(Y - {\mathbb{E}\mathopen{}\left[Y\right]\mathclose{}}\right)\mathclose{}}\right]\mathclose{}}
> \tag{1}$$

> **NOTE:**
>
> **Example 1 (Positive, zero, and negative covariance)** Let $X$ take the values $-1$, $0$, and $1$ with [probability](probability-basics.llms.md#def-probability) $1/3$ each, so ${\mathbb{E}\mathopen{}\left[X\right]\mathclose{}} = 0$. [Table 1](#tbl-cov-signs) shows three choices of a second [random variable](random-variables.llms.md#def-random-variable) $Y$. For each choice it gives the product of the [deviations](variance-covariance.llms.md#def-deviation) of $X$ and $Y$ at each value of $X$. The [covariance](#def-cov) is the average of the three products, since the three values of $X$ are equally likely.
>
> > **NOTE:**
> >
> > | $Y$ | ${\mathbb{E}\mathopen{}\left[Y\right]\mathclose{}}$ | product at $X = -1$ | at $X = 0$ | at $X = 1$ | ${\operatorname{Cov}\mathopen{}\left(X,Y\right)\mathclose{}}$ |
> > |:---|:--:|:--:|:--:|:--:|:--:|
> > | $X$ | $0$ | $1$ | $0$ | $1$ | $2/3$ |
> > | $X^2$ | $2/3$ | $-1/3$ | $0$ | $1/3$ | $0$ |
> > | $-X$ | $0$ | $-1$ | $0$ | $-1$ | $-2/3$ |
> >
> > Table 1: Covariance of $X$ with $X$, $X^2$, and $-X$
>
> [Figure 1](#fig-cov-signs) draws each product as a rectangle. Opposite corners of the rectangle are at the [means](expectation.llms.md#def-expectation) $({\mathbb{E}\mathopen{}\left[X\right]\mathclose{}}, {\mathbb{E}\mathopen{}\left[Y\right]\mathclose{}})$ and at the values $(X, Y)$. The area of the rectangle is the size of the product, and its color shows the sign. The covariance is positive when the positive area is larger, negative when the negative area is larger, and 0 when the two areas are equal.
>
> Show code
>
> ``` downlit
> sign_colors <- c(negative = "#d55e00", positive = "#0072b2")
> panel_names <- c("Y == X", "Y == X^2", "Y == -X")
> cov_points <- dplyr::tribble(
>   ~panel, ~X, ~Y,
>   "Y == X", -1, -1,
>   "Y == X", 0, 0,
>   "Y == X", 1, 1,
>   "Y == X^2", -1, 1,
>   "Y == X^2", 0, 0,
>   "Y == X^2", 1, 1,
>   "Y == -X", -1, 1,
>   "Y == -X", 0, 0,
>   "Y == -X", 1, -1
> ) |>
>   dplyr::mutate(
>     .by = panel,
>     mean_x = mean(X),
>     mean_y = mean(Y)
>   ) |>
>   dplyr::mutate(
>     panel = factor(panel, levels = panel_names),
>     product = (X - mean_x) * (Y - mean_y)
>   )
>
> cov_rectangles <- cov_points |>
>   dplyr::filter(product != 0) |>
>   dplyr::mutate(
>     product = dplyr::if_else(product > 0, "positive", "negative")
>   )
>
> cov_points |>
>   ggplot2::ggplot() +
>   ggplot2::aes(x = X, y = Y) +
>   ggplot2::geom_rect(
>     data = cov_rectangles,
>     ggplot2::aes(
>       xmin = mean_x,
>       xmax = X,
>       ymin = mean_y,
>       ymax = Y,
>       fill = product
>     ),
>     alpha = 0.5
>   ) +
>   ggplot2::geom_vline(ggplot2::aes(xintercept = mean_x), linetype = "dashed") +
>   ggplot2::geom_hline(ggplot2::aes(yintercept = mean_y), linetype = "dashed") +
>   ggplot2::geom_point(size = 2.5) +
>   ggplot2::facet_wrap(~panel, labeller = ggplot2::label_parsed) +
>   ggplot2::scale_fill_manual(values = sign_colors) +
>   ggplot2::theme_minimal() +
>   ggplot2::theme(legend.position = "bottom")
> ```
>
> > **NOTE:**
> >
> > [![Three panels, each with three points and dashed lines at the two means. For Y = X the points rise, and both rectangles are positive. For Y = X squared the points form a V shape, with one negative and one positive rectangle of the same area. For Y = -X the points fall, and both rectangles are negative.](covariance_files/figure-html/fig-cov-signs-1.png)](covariance_files/figure-html/fig-cov-signs-1.png "Figure 1: The three equally likely points (X, Y) for each choice of Y. The dashed lines are the means of X and Y. Each rectangle has the area of one product of deviations.")
> >
> > Figure 1: The three equally likely points $(X, Y)$ for each choice of $Y$. The dashed lines are the means of $X$ and $Y$. Each rectangle has the area of one product of deviations.

> **NOTE:**
>
> **Theorem 1 (Alternative formula for covariance)**
>
> Let $X$ and $Y$ be [random variables](random-variables.llms.md#def-random-variable), where the [expectations](expectation.llms.md#def-expectation) ${\mathbb{E}\mathopen{}\left[X^2\right]\mathclose{}}$ and ${\mathbb{E}\mathopen{}\left[Y^2\right]\mathclose{}}$ are less than infinity. The [covariance](#def-cov) of $X$ and $Y$ is the [expectation of](expectation.llms.md#def-expectation) their product minus the product of their expectations:
>
> $${\operatorname{Cov}\mathopen{}\left(X,Y\right)\mathclose{}} = {\mathbb{E}\mathopen{}\left[XY\right]\mathclose{}} - {\mathbb{E}\mathopen{}\left[X\right]\mathclose{}} {\mathbb{E}\mathopen{}\left[Y\right]\mathclose{}} \tag{2}$$

> **NOTE:**
>
> *Proof*. Let $\mu_X = {\mathbb{E}\mathopen{}\left[X\right]\mathclose{}}$ and $\mu_Y = {\mathbb{E}\mathopen{}\left[Y\right]\mathclose{}}$ be the [population means](expectation.llms.md#def-expectation) of $X$ and $Y$. They are [constants](https://morrison-lab.github.io/mcs/chapters/functions.html#def-constant), so [linearity of expectation](expectation.llms.md#thm-linearity-expectation) applies with them as [coefficients](https://morrison-lab.github.io/mds/algebra-polynomials.html#def-polynomial-coefficient), analogous to the [proof](https://morrison-lab.github.io/mcs/chapters/direct-proof.html#def-proof) of the [simplified expression for variance](variance-covariance.llms.md#thm-variance):
>
> $$\begin{aligned}
> {\operatorname{Cov}\mathopen{}\left(X,Y\right)\mathclose{}}
> &\stackrel{\text{def}}{=}{\mathbb{E}\mathopen{}\left[(X-\mu_X)(Y-\mu_Y)\right]\mathclose{}} && \text{(definition of covariance)} \\
> &= {\mathbb{E}\mathopen{}\left[XY - X\mu_Y - Y\mu_X + \mu_X\mu_Y\right]\mathclose{}} && \text{(expand the product)} \\
> &= {\mathbb{E}\mathopen{}\left[XY\right]\mathclose{}} - \mu_Y{\mathbb{E}\mathopen{}\left[X\right]\mathclose{}} - \mu_X{\mathbb{E}\mathopen{}\left[Y\right]\mathclose{}} + \mu_X\mu_Y && \text{(linearity of expectation)} \\
> &= {\mathbb{E}\mathopen{}\left[XY\right]\mathclose{}} - \mu_Y\mu_X - \mu_X\mu_Y + \mu_X\mu_Y && \text{(definitions of } \mu_X, \mu_Y \text{)} \\
> &= {\mathbb{E}\mathopen{}\left[XY\right]\mathclose{}} - \mu_X\mu_Y && \text{(combine like terms)} \\
> &= {\mathbb{E}\mathopen{}\left[XY\right]\mathclose{}} - {\mathbb{E}\mathopen{}\left[X\right]\mathclose{}}{\mathbb{E}\mathopen{}\left[Y\right]\mathclose{}} && \text{(definitions of } \mu_X, \mu_Y \text{)}
> \end{aligned}
> \tag{3}$$

> **NOTE:**
>
> **Example 2 (Covariance of a binary exposure and outcome)** For the [joint PMF](joint-conditional.llms.md#def-joint-pmf) in [Example: Conditional variance of a binary outcome](variance-covariance.llms.md#exm-cond-variance),
>
> $$\begin{aligned}
> {\mathbb{E}\mathopen{}\left[XY\right]\mathclose{}} &= \mathbb{P}(X = 1, Y = 1) \\
> &= 0.4,
> \end{aligned}$$
>
> ${\mathbb{E}\mathopen{}\left[X\right]\mathclose{}} = 0.5$, and ${\mathbb{E}\mathopen{}\left[Y\right]\mathclose{}} = 0.7$, so:
>
> $$\begin{aligned}
> {\operatorname{Cov}\mathopen{}\left(X,Y\right)\mathclose{}}
> &= {\mathbb{E}\mathopen{}\left[XY\right]\mathclose{}} - {\mathbb{E}\mathopen{}\left[X\right]\mathclose{}}{\mathbb{E}\mathopen{}\left[Y\right]\mathclose{}}
> && \text{(alternative formula for covariance)} \\
> &= 0.4 - 0.5 \cdot 0.7
> && \text{(substitute)} \\
> &= 0.05
> && \text{(evaluate)}
> \end{aligned}$$

> **NOTE:**
>
> **Theorem 2 (Independent random variables have zero covariance)**
>
> If $X$ and $Y$ are [independent](independence.llms.md#def-indpt), each [discrete](random-variables.llms.md#def-discrete-rv) or [continuous](random-variables.llms.md#def-continuous-rv), with defined [expectations](expectation.llms.md#def-expectation), then the [mean](expectation.llms.md#def-expectation) ${\mathbb{E}\mathopen{}\left[XY\right]\mathclose{}}$ of their product is ${\mathbb{E}\mathopen{}\left[X\right]\mathclose{}}$ times ${\mathbb{E}\mathopen{}\left[Y\right]\mathclose{}}$:
>
> $${\mathbb{E}\mathopen{}\left[XY\right]\mathclose{}} = {\mathbb{E}\mathopen{}\left[X\right]\mathclose{}}{\mathbb{E}\mathopen{}\left[Y\right]\mathclose{}} \tag{4}$$
>
> If also ${\mathbb{E}\mathopen{}\left[X^2\right]\mathclose{}} < \infty$ and ${\mathbb{E}\mathopen{}\left[Y^2\right]\mathclose{}} < \infty$, then their [covariance](#def-cov) ${\operatorname{Cov}\mathopen{}\left(X,Y\right)\mathclose{}}$ is zero:
>
> $${\operatorname{Cov}\mathopen{}\left(X,Y\right)\mathclose{}} = 0 \tag{5}$$

> **NOTE:**
>
> *Proof*. Let $\mathbb{f}_X$ and $\mathbb{f}_Y$ [denote](https://morrison-lab.github.io/mcs/chapters/expressions-algorithms.html#def-denotes) the [PMFs](random-variables.llms.md#def-pmf) or [densities](random-variables.llms.md#def-pdf) of $X$ and $Y$, with reference measures $\mu_X$ and $\mu_Y$ as in the [joint-distribution form of Fubini–Tonelli](fubini-tonelli.llms.md#cor-fubini-joint) ([counting measure](https://morrison-lab.github.io/mds/measures-measure-spaces.html#def-counting-measure) for a [discrete variable](random-variables.llms.md#def-discrete-rv), [Lebesgue measure](https://morrison-lab.github.io/mds/measures-measure-spaces.html#def-lebesgue-measure) for a [continuous](random-variables.llms.md#def-continuous-rv) one). Because $X$ and $Y$ are [independent](independence.llms.md#def-indpt), $\mathbb{f}_{X,Y}(x, y) = \mathbb{f}_X(x)\,\mathbb{f}_Y(y)$ is their [joint PMF](joint-conditional.llms.md#def-joint-pmf), [density](random-variables.llms.md#def-pdf), or density-mass [function](https://morrison-lab.github.io/mcs/chapters/functions.html#def-function) (the factorization in the notes to the [definition of independence](independence.llms.md#def-indpt)). First, take $h(x, y) = \mathopen{}\left|x\right|\mathclose{}\mathopen{}\left|y\right|\mathclose{}$, which is never negative. So [condition](https://morrison-lab.github.io/mcs/chapters/propositional-logic.html#def-predicate) (a) of [Corollary: Joint-distribution form (without independence; corollary of Fubini–Tonelli)](fubini-tonelli.llms.md#cor-fubini-joint) holds:
>
> $$\begin{aligned}
> &{\mathbb{E}\mathopen{}\left[\mathopen{}\left|XY\right|\mathclose{}\right]\mathclose{}} \\
> &= \int_{\mathcal{R}(X)}\mathopen{}\left(\int_{\mathcal{R}(Y)} \mathopen{}\left|x\right|\mathclose{}\mathopen{}\left|y\right|\mathclose{}\,\mathbb{f}_X(x)\,\mathbb{f}_Y(y)\,d\mu_Y(y)\right)\mathclose{}\,d\mu_X(x)
> && \text{(Tonelli)} \\
> &= \int_{\mathcal{R}(X)} \mathopen{}\left|x\right|\mathclose{}\,\mathbb{f}_X(x)\mathopen{}\left(\int_{\mathcal{R}(Y)} \mathopen{}\left|y\right|\mathclose{}\,\mathbb{f}_Y(y)\,d\mu_Y(y)\right)\mathclose{}\,d\mu_X(x)
> && \text{(factor out)} \\
> &= \int_{\mathcal{R}(X)} \mathopen{}\left|x\right|\mathclose{}\,\mathbb{f}_X(x) \cdot{\mathbb{E}\mathopen{}\left[\mathopen{}\left|Y\right|\mathclose{}\right]\mathclose{}}\,d\mu_X(x)
> && \text{(LOTUS)} \\
> &= {\mathbb{E}\mathopen{}\left[\mathopen{}\left|X\right|\mathclose{}\right]\mathclose{}} \cdot{\mathbb{E}\mathopen{}\left[\mathopen{}\left|Y\right|\mathclose{}\right]\mathclose{}}
> && \text{(LOTUS)}
> \end{aligned}
> \tag{6}$$
>
> This product is less than $\infty$, because $X$ and $Y$ have defined [expectations](expectation.llms.md#def-expectation). So condition (b) holds when $h$ is the product of its two [inputs](https://morrison-lab.github.io/mcs/chapters/functions.html#def-argument). Repeat the calculation without the [absolute values](https://morrison-lab.github.io/mds/algebra-basics.html#def-absolute-value). [Theorem: The expectation is the integral of](expectation.llms.md#thm-expectation-density) $x$ times a density gives the two expectations:
>
> $$\begin{aligned}
> &{\mathbb{E}\mathopen{}\left[XY\right]\mathclose{}} \\
> &= \int_{\mathcal{R}(X)}\mathopen{}\left(\int_{\mathcal{R}(Y)} xy\,\mathbb{f}_X(x)\,\mathbb{f}_Y(y)\,d\mu_Y(y)\right)\mathclose{}\,d\mu_X(x)
> && \text{(Fubini)} \\
> &= \int_{\mathcal{R}(X)} x\,\mathbb{f}_X(x)\mathopen{}\left(\int_{\mathcal{R}(Y)} y\,\mathbb{f}_Y(y)\,d\mu_Y(y)\right)\mathclose{}\,d\mu_X(x)
> && \text{(factor out)} \\
> &= \int_{\mathcal{R}(X)} x\,\mathbb{f}_X(x) \cdot{\mathbb{E}\mathopen{}\left[Y\right]\mathclose{}}\,d\mu_X(x)
> && \text{(mean of } Y \text{)} \\
> &= {\mathbb{E}\mathopen{}\left[X\right]\mathclose{}} \cdot{\mathbb{E}\mathopen{}\left[Y\right]\mathclose{}}
> && \text{(mean of } X \text{)}
> \end{aligned}
> \tag{7}$$
>
> Finally, by the [alternative formula for covariance](#thm-alt-cov):
>
> $$\begin{aligned}
> {\operatorname{Cov}\mathopen{}\left(X,Y\right)\mathclose{}}
> &= {\mathbb{E}\mathopen{}\left[XY\right]\mathclose{}} - {\mathbb{E}\mathopen{}\left[X\right]\mathclose{}}{\mathbb{E}\mathopen{}\left[Y\right]\mathclose{}}
> && \text{(alternative formula)} \\
> &= {\mathbb{E}\mathopen{}\left[X\right]\mathclose{}}{\mathbb{E}\mathopen{}\left[Y\right]\mathclose{}} - {\mathbb{E}\mathopen{}\left[X\right]\mathclose{}}{\mathbb{E}\mathopen{}\left[Y\right]\mathclose{}}
> && \text{(} {\mathbb{E}\mathopen{}\left[XY\right]\mathclose{}} = {\mathbb{E}\mathopen{}\left[X\right]\mathclose{}}{\mathbb{E}\mathopen{}\left[Y\right]\mathclose{}} \text{)} \\
> &= 0
> && \text{(subtract)}
> \end{aligned}
> \tag{8}$$

> **NOTE:**
>
> **Example 3 (Two independent coin flips)** For the [independent](independence.llms.md#def-indpt) coin flips $X_1$ and $X_2$ of [the independence page’s example](independence.llms.md#exm-indpt), $X_1 X_2 = 1$ only when both flips are heads, so:
>
> $$\begin{aligned}
> {\mathbb{E}\mathopen{}\left[X_1 X_2\right]\mathclose{}}
> &= \mathbb{P}(X_1 = 1, X_2 = 1)
> && \text{(} X_1 X_2 \text{ is the indicator of two heads)} \\
> &= \tfrac{1}{4}
> && \text{(each outcome has probability } \tfrac{1}{4} \text{)} \\
> &= \tfrac{1}{2} \cdot\tfrac{1}{2}
> && \text{(factor)} \\
> &= {\mathbb{E}\mathopen{}\left[X_1\right]\mathclose{}}{\mathbb{E}\mathopen{}\left[X_2\right]\mathclose{}}
> && \text{(each flip is } \operatorname{Ber}(1/2) \text{)}
> \end{aligned}$$
>
> so ${\operatorname{Cov}\mathopen{}\left(X_1, X_2\right)\mathclose{}} = 0$, as [Theorem 2](#thm-indpt-uncorrelated) requires.

> **NOTE:**
>
> **Example 4 (Zero covariance without independence)** The [converse](https://morrison-lab.github.io/mcs/chapters/propositional-logic.html#def-converse) of [Theorem 2](#thm-indpt-uncorrelated) is false. Let $X$ take the values $-1$, $0$, and $1$ with [probability](probability-basics.llms.md#def-probability) $1/3$ each, and let $Y = X^2$. Then
>
> $$\begin{aligned}
> {\mathbb{E}\mathopen{}\left[X\right]\mathclose{}} &= (-1 + 0 + 1)/3 \\
> &= 0,
> \end{aligned}$$
>
> and
>
> $$\begin{aligned}
> XY &= X^3 \\
> &= X,
> \end{aligned}$$
>
> so:
>
> $$\begin{aligned}
> {\operatorname{Cov}\mathopen{}\left(X,Y\right)\mathclose{}}
> &= {\mathbb{E}\mathopen{}\left[XY\right]\mathclose{}} - {\mathbb{E}\mathopen{}\left[X\right]\mathclose{}}{\mathbb{E}\mathopen{}\left[Y\right]\mathclose{}}
> && \text{(alternative formula for covariance)} \\
> &= {\mathbb{E}\mathopen{}\left[X\right]\mathclose{}} - {\mathbb{E}\mathopen{}\left[X\right]\mathclose{}}{\mathbb{E}\mathopen{}\left[Y\right]\mathclose{}}
> && \text{(} XY = X^3 \text{ and } X^3 = X \text{ on } {\mathopen{}\left\{-1, 0, 1\right\}\mathclose{}} \text{)} \\
> &= 0 - 0 \cdot{\mathbb{E}\mathopen{}\left[Y\right]\mathclose{}}
> && \text{(} {\mathbb{E}\mathopen{}\left[X\right]\mathclose{}} = 0 \text{)} \\
> &= 0
> && \text{(multiply)}
> \end{aligned}$$
>
> But $X$ and $Y$ are not [independent](independence.llms.md#def-indpt): $Y$ is a [function](https://morrison-lab.github.io/mcs/chapters/functions.html#def-function) of $X$, and
>
> $$\begin{aligned}
> \mathbb{P}(X = 0, Y = 0) &= \mathbb{P}(X = 0) \\
> &= \tfrac{1}{3},
> \end{aligned}$$
>
> while
>
> $$\begin{aligned}
> \mathbb{P}(X = 0)\,\mathbb{P}(Y = 0) &= \tfrac{1}{3} \cdot\tfrac{1}{3} \\
> &= \tfrac{1}{9}.
> \end{aligned}$$

# 2 Correlation

> **NOTE:**
>
> **Definition 2 (Correlation)** The **correlation** of two [random variables](random-variables.llms.md#def-random-variable) $X$ and $Y$ whose [variances](variance-covariance.llms.md#def-variance) are positive [real numbers](https://morrison-lab.github.io/mcs/chapters/sets.html#def-real-numbers) is their [covariance](#def-cov) divided by the product of their [standard deviations](variance-covariance.llms.md#def-sd) [\[3\]](#ref-wiktionary_correlation):
>
> $${\operatorname{Cor}\mathopen{}\left(X,Y\right)\mathclose{}} \stackrel{\text{def}}{=}\frac{{\operatorname{Cov}\mathopen{}\left(X,Y\right)\mathclose{}}}{{\operatorname{SD}\mathopen{}\left(X\right)\mathclose{}}\,{\operatorname{SD}\mathopen{}\left(Y\right)\mathclose{}}}$$

> **NOTE:**
>
> *Remark*. Dividing by the [standard deviations](variance-covariance.llms.md#def-sd) removes the units of $X$ and $Y$. This [population correlation](#def-correlation) is a property of a [joint distribution](joint-conditional.llms.md#def-joint-distribution); the sample (Pearson) correlation coefficient computed from data estimates it.

> **NOTE:**
>
> **Example 5 (Correlation of a binary exposure and outcome)** In [Example 2](#exm-alt-cov), ${\operatorname{Cov}\mathopen{}\left(X,Y\right)\mathclose{}} = 0.05$, where $X \sim \operatorname{Ber}(0.5)$ has ${\operatorname{Var}\mathopen{}\left(X\right)\mathclose{}} = 0.25$ ([Example: Variance of a Bernoulli random variable](variance-covariance.llms.md#exm-variance-bernoulli)) and $Y$ has ${\operatorname{Var}\mathopen{}\left(Y\right)\mathclose{}} = 0.21$ ([Example: Decomposing the variance of a binary outcome](variance-covariance.llms.md#exm-total-variance)), so:
>
> $$\begin{aligned}
> {\operatorname{Cor}\mathopen{}\left(X,Y\right)\mathclose{}}
> &= \frac{{\operatorname{Cov}\mathopen{}\left(X,Y\right)\mathclose{}}}{{\operatorname{SD}\mathopen{}\left(X\right)\mathclose{}}\,{\operatorname{SD}\mathopen{}\left(Y\right)\mathclose{}}}
> && \text{(definition of correlation)} \\
> &= \frac{0.05}{\sqrt{0.25} \cdot\sqrt{0.21}}
> && \text{(substitute; } {\operatorname{SD}\mathopen{}\left(\cdot\right)\mathclose{}} = \sqrt{{\operatorname{Var}\mathopen{}\left(\cdot\right)\mathclose{}}} \text{)} \\
> &\approx \frac{0.05}{0.5 \cdot 0.458}
> && \text{(evaluate the square roots)} \\
> &\approx 0.218
> && \text{(divide)}
> \end{aligned}$$

> **NOTE:**
>
> **Definition 3 (Uncorrelated random variables)** [Random variables](random-variables.llms.md#def-random-variable) $X$ and $Y$ with ${\mathbb{E}\mathopen{}\left[X^2\right]\mathclose{}} < \infty$ and ${\mathbb{E}\mathopen{}\left[Y^2\right]\mathclose{}} < \infty$ are **uncorrelated** when their [covariance](#def-cov) is 0:
>
> $${\operatorname{Cov}\mathopen{}\left(X,Y\right)\mathclose{}} = 0$$

> **NOTE:**
>
> *Remark*. [Theorem 2](#thm-indpt-uncorrelated) says [independent](independence.llms.md#def-indpt) [random variables](random-variables.llms.md#def-random-variable) are [uncorrelated](#def-uncorrelated), and [Example 4](#exm-uncorrelated-not-indpt) shows the [converse](https://morrison-lab.github.io/mcs/chapters/propositional-logic.html#def-converse) fails.

> **NOTE:**
>
> **Example 6 (Correlated and uncorrelated pairs)** In [Example 4](#exm-uncorrelated-not-indpt), ${\operatorname{Cov}\mathopen{}\left(X,Y\right)\mathclose{}} = 0$, so $X$ and $Y = X^2$ are [uncorrelated](#def-uncorrelated). In [Example 2](#exm-alt-cov), ${\operatorname{Cov}\mathopen{}\left(X,Y\right)\mathclose{}} = 0.05 \neq 0$, so the binary exposure and outcome are not uncorrelated.

> **NOTE:**
>
> **Corollary 1 (Uncorrelated means zero correlation)**
>
> Let $X$ and $Y$ be two [random variables](random-variables.llms.md#def-random-variable) whose [variances](variance-covariance.llms.md#def-variance) are positive [real numbers](https://morrison-lab.github.io/mcs/chapters/sets.html#def-real-numbers). Then $X$ and $Y$ are [uncorrelated](#def-uncorrelated) [if and only if](https://morrison-lab.github.io/mcs/chapters/propositional-logic.html#def-iff) their [correlation](#def-correlation) ${\operatorname{Cor}\mathopen{}\left(X,Y\right)\mathclose{}}$ is zero:
>
> $$({\operatorname{Cov}\mathopen{}\left(X,Y\right)\mathclose{}} = 0) \iff ({\operatorname{Cor}\mathopen{}\left(X,Y\right)\mathclose{}} = 0)
> \tag{9}$$

> **NOTE:**
>
> *Proof*. By [Definition 2](#def-correlation), ${\operatorname{Cor}\mathopen{}\left(X,Y\right)\mathclose{}} = {\operatorname{Cov}\mathopen{}\left(X,Y\right)\mathclose{}} / \mathopen{}\left({\operatorname{SD}\mathopen{}\left(X\right)\mathclose{}}\,{\operatorname{SD}\mathopen{}\left(Y\right)\mathclose{}}\right)\mathclose{}$, and ${\operatorname{SD}\mathopen{}\left(X\right)\mathclose{}}\,{\operatorname{SD}\mathopen{}\left(Y\right)\mathclose{}} > 0$ because both [variances](variance-covariance.llms.md#def-variance) are positive, so ${\operatorname{Cor}\mathopen{}\left(X,Y\right)\mathclose{}} = 0$ [if and only if](https://morrison-lab.github.io/mcs/chapters/propositional-logic.html#def-iff) ${\operatorname{Cov}\mathopen{}\left(X,Y\right)\mathclose{}} = 0$, which is [Definition 3](#def-uncorrelated).

# 3 Conditional covariance

> **NOTE:**
>
> **Definition 4 (Conditional covariance)**
>
> The **conditional covariance** of $Y$ and $Z$ given $X = x$ is their [covariance](#def-cov) under their [conditional distribution](joint-conditional.llms.md#def-cond-distribution) given $X = x$ [\[4\]](#ref-wikipedia_conditional_covariance):
>
> $${{\operatorname{Cov}\mathopen{}\left(Y, Z \mid X = x\right)\mathclose{}}}
> \stackrel{\text{def}}{=}{{\mathbb{E}\mathopen{}\left[{\mathopen{}\left(Y - {{\mathbb{E}\mathopen{}\left[Y \mid X = x\right]\mathclose{}}}\right)\mathclose{}}{\mathopen{}\left(Z - {{\mathbb{E}\mathopen{}\left[Z \mid X = x\right]\mathclose{}}}\right)\mathclose{}} \mid X = x\right]\mathclose{}}}
> \tag{10}$$
>
> Evaluating this [function](https://morrison-lab.github.io/mcs/chapters/functions.html#def-function) of $x$ at $X$ gives the [random variable](random-variables.llms.md#def-random-variable) ${{\operatorname{Cov}\mathopen{}\left(Y, Z \mid X\right)\mathclose{}}}$.

> **NOTE:**
>
> **Example 7 (Conditional covariance of a variable with itself)**
>
> With $Z = Y$, the [conditional covariance](#def-cond-cov) of $Y$ and $Z$ is the [conditional variance](variance-covariance.llms.md#def-cond-variance) of $Y$:
>
> $${{\operatorname{Cov}\mathopen{}\left(Y, Y \mid X=x\right)\mathclose{}}} = {{\operatorname{Var}\mathopen{}\left(Y \mid X=x\right)\mathclose{}}}
> \tag{11}$$
>
> In [Example: Conditional variance of a binary outcome](variance-covariance.llms.md#exm-cond-variance), for example, ${{\operatorname{Cov}\mathopen{}\left(Y, Y \mid X=0\right)\mathclose{}}} = 0.24$.

> **NOTE:**
>
> **Theorem 3 (Law of total covariance (covariance decomposition formula, conditional covariance formula))**
>
> Let $X$, $Y$, and $Z$ be [jointly distributed random variables](joint-conditional.llms.md#def-jointly-distributed). Each is [discrete](random-variables.llms.md#def-discrete-rv) or [continuous](random-variables.llms.md#def-continuous-rv). Let ${\mathbb{p}\mathopen{}\left(X=x,\, Y=y,\, Z=z\right)\mathclose{}}$ be a [density](random-variables.llms.md#def-density-measure) of their [joint distribution](joint-conditional.llms.md#def-joint-distribution) with respect to a [product measure](https://morrison-lab.github.io/mds/measures-product.html#def-product-measure), with one factor for each variable: [counting measure](https://morrison-lab.github.io/mds/measures-measure-spaces.html#def-counting-measure) if the variable is discrete, and [Lebesgue measure](https://morrison-lab.github.io/mds/measures-measure-spaces.html#def-lebesgue-measure) if it is continuous. Let the [means](expectation.llms.md#def-expectation) of $Y^2$ and $Z^2$ be less than infinity. Then the [covariance](#def-cov) of $Y$ and $Z$ is the mean of their [conditional covariance](#def-cond-cov) given $X$, plus the covariance of their [conditional expectations](conditional-expectation.llms.md#def-cond-expectation-rv) given $X$:
>
> $${\operatorname{Cov}\mathopen{}\left(Y,Z\right)\mathclose{}} = {\mathbb{E}\mathopen{}\left[{{\operatorname{Cov}\mathopen{}\left(Y, Z \mid X\right)\mathclose{}}}\right]\mathclose{}} + {\operatorname{Cov}\mathopen{}\left({{\mathbb{E}\mathopen{}\left[Y \mid X\right]\mathclose{}}}, {{\mathbb{E}\mathopen{}\left[Z \mid X\right]\mathclose{}}}\right)\mathclose{}}
> \tag{12}$$

> **NOTE:**
>
> *Proof*. The [proof](https://morrison-lab.github.io/mcs/chapters/direct-proof.html#def-proof) repeats that of the [law of total variance](variance-covariance.llms.md#thm-total-variance), with $Y \cdot Z$ in place of $Y^2$. Since $\mathopen{}\left|Y \cdot Z\right|\mathclose{} \le Y^2 + Z^2$, the [mean](expectation.llms.md#def-expectation) of $\mathopen{}\left|Y \cdot Z\right|\mathclose{}$ is less than infinity. [Corollary: The law of iterated expectations holds for a function of](fubini-tonelli.llms.md#cor-lie-function) $X$ and $Y$ for $X$ and the [random vector](random-vectors.llms.md#def-random-vector) $(Y, Z)$, with the [function](https://morrison-lab.github.io/mcs/chapters/functions.html#def-function) $h(x, (y, z)) = y \cdot z$, gives:
>
> $${\mathbb{E}\mathopen{}\left[{{\mathbb{E}\mathopen{}\left[Y \cdot Z \mid X\right]\mathclose{}}}\right]\mathclose{}} = {\mathbb{E}\mathopen{}\left[Y \cdot Z\right]\mathclose{}}
> \tag{13}$$
>
> **The [conditional covariance](#def-cond-cov).** The [conditional distribution](joint-conditional.llms.md#def-cond-distribution) of $(Y, Z)$ given $X=x$ is the [joint distribution](joint-conditional.llms.md#def-joint-distribution) of some two variables, and the [conditional covariance](#def-cond-cov) of $Y$ and $Z$ given $X=x$ is the [covariance](#def-cov) of those two. So [Theorem 1](#thm-alt-cov) holds for the conditional covariance too:
>
> $${{\operatorname{Cov}\mathopen{}\left(Y, Z \mid X\right)\mathclose{}}} = {{\mathbb{E}\mathopen{}\left[Y \cdot Z \mid X\right]\mathclose{}}} - {{\mathbb{E}\mathopen{}\left[Y \mid X\right]\mathclose{}}} \cdot{{\mathbb{E}\mathopen{}\left[Z \mid X\right]\mathclose{}}}
> \tag{14}$$
>
> The [means](expectation.llms.md#def-expectation) of ${\mathopen{}\left({{\mathbb{E}\mathopen{}\left[Y \mid X\right]\mathclose{}}}\right)\mathclose{}}^{2}$ and ${\mathopen{}\left({{\mathbb{E}\mathopen{}\left[Z \mid X\right]\mathclose{}}}\right)\mathclose{}}^{2}$ are less than infinity, as in the proof of [Theorem: Law of total variance (conditional variance formula, Eve’s law, variance decomposition formula)](variance-covariance.llms.md#thm-total-variance), so the mean of $\mathopen{}\left|{{\mathbb{E}\mathopen{}\left[Y \mid X\right]\mathclose{}}} \cdot{{\mathbb{E}\mathopen{}\left[Z \mid X\right]\mathclose{}}}\right|\mathclose{}$ is less than infinity too.
>
> **The first [term](https://morrison-lab.github.io/mds/algebra-sums.html#def-term) of the law:**
>
> $$\begin{aligned}
> &{\mathbb{E}\mathopen{}\left[{{\operatorname{Cov}\mathopen{}\left(Y, Z \mid X\right)\mathclose{}}}\right]\mathclose{}}
> \\&= {\mathbb{E}\mathopen{}\left[{{\mathbb{E}\mathopen{}\left[Y \cdot Z \mid X\right]\mathclose{}}}\right]\mathclose{}} - {\mathbb{E}\mathopen{}\left[{{\mathbb{E}\mathopen{}\left[Y \mid X\right]\mathclose{}}} \cdot{{\mathbb{E}\mathopen{}\left[Z \mid X\right]\mathclose{}}}\right]\mathclose{}}
> && \text{(}\href{#eq-cond-cov-simplified}{\text{Equation~14}}\text{, linearity)}
> \\&= {\mathbb{E}\mathopen{}\left[Y \cdot Z\right]\mathclose{}} - {\mathbb{E}\mathopen{}\left[{{\mathbb{E}\mathopen{}\left[Y \mid X\right]\mathclose{}}} \cdot{{\mathbb{E}\mathopen{}\left[Z \mid X\right]\mathclose{}}}\right]\mathclose{}}
> && \text{(}\href{#eq-total-cov-product}{\text{Equation~13}}\text{)}
> \end{aligned}
> \tag{15}$$
>
> **The second term of the law:**
>
> $$\begin{aligned}
> &{\operatorname{Cov}\mathopen{}\left({{\mathbb{E}\mathopen{}\left[Y \mid X\right]\mathclose{}}}, {{\mathbb{E}\mathopen{}\left[Z \mid X\right]\mathclose{}}}\right)\mathclose{}}
> \\&= {\mathbb{E}\mathopen{}\left[{{\mathbb{E}\mathopen{}\left[Y \mid X\right]\mathclose{}}} \cdot{{\mathbb{E}\mathopen{}\left[Z \mid X\right]\mathclose{}}}\right]\mathclose{}}
> && \text{(}\href{#thm-alt-cov}{\text{Theorem~1}}\text{)}
> \\&\quad - {\mathbb{E}\mathopen{}\left[{{\mathbb{E}\mathopen{}\left[Y \mid X\right]\mathclose{}}}\right]\mathclose{}} \cdot{\mathbb{E}\mathopen{}\left[{{\mathbb{E}\mathopen{}\left[Z \mid X\right]\mathclose{}}}\right]\mathclose{}}
> \\&= {\mathbb{E}\mathopen{}\left[{{\mathbb{E}\mathopen{}\left[Y \mid X\right]\mathclose{}}} \cdot{{\mathbb{E}\mathopen{}\left[Z \mid X\right]\mathclose{}}}\right]\mathclose{}} - {\mathbb{E}\mathopen{}\left[Y\right]\mathclose{}} \cdot{\mathbb{E}\mathopen{}\left[Z\right]\mathclose{}}
> && \text{(iterated expectations)}
> \end{aligned}
> \tag{16}$$
>
> **Both terms together:**
>
> $$\begin{aligned}
> &{\mathbb{E}\mathopen{}\left[{{\operatorname{Cov}\mathopen{}\left(Y, Z \mid X\right)\mathclose{}}}\right]\mathclose{}}
> \\&\quad + {\operatorname{Cov}\mathopen{}\left({{\mathbb{E}\mathopen{}\left[Y \mid X\right]\mathclose{}}}, {{\mathbb{E}\mathopen{}\left[Z \mid X\right]\mathclose{}}}\right)\mathclose{}}
> \\&= {\mathbb{E}\mathopen{}\left[Y \cdot Z\right]\mathclose{}} - {\mathbb{E}\mathopen{}\left[Y\right]\mathclose{}} \cdot{\mathbb{E}\mathopen{}\left[Z\right]\mathclose{}}
> && \text{(add }\href{#eq-total-cov-within}{\text{Equation~15}}\text{, }\href{#eq-total-cov-between}{\text{Equation~16}}\text{)}
> \\&= {\operatorname{Cov}\mathopen{}\left(Y, Z\right)\mathclose{}}
> && \text{(}\href{#thm-alt-cov}{\text{Theorem~1}}\text{)}
> \end{aligned}
> \tag{17}$$

> **NOTE:**
>
> **Example 8 (Heavier cars are faster overall and slower at a given cylinder count)** Pick one of the models of the Auto data from the [car model](probability-basics.llms.md#exm-random-experiment) example [at random](probability-basics.llms.md#def-random-choice). Let $X$ be its number of cylinders, let $Y$ be its weight in pounds, and let $Z$ be the time in seconds that it needs to go from 0 to 60 miles per hour. Each model has the same [probability](probability-basics.llms.md#def-probability), so each [conditional covariance](#def-cond-cov) of $Y$ and $Z$ given $X = x$ is the [covariance](#def-cov) among the models with $x$ cylinders. The code computes these covariances and the [conditional means](conditional-expectation.llms.md#def-cond-expectation), and then the two terms of [Theorem 3](#thm-total-cov):
>
> ## Python
>
> Show code
>
> ``` python
> import pandas as pd
>
> auto = pd.read_csv("data/auto.csv")
> counts = auto["cylinders"]
> columns = ["weight", "acceleration"]
> means = auto.groupby("cylinders")[columns].mean()
> own_mean = auto.groupby("cylinders")[columns].transform("mean")
> deviation = auto[columns] - own_mean
> product = deviation["weight"] * deviation["acceleration"]
> covariances = product.groupby(counts).mean()
> probabilities = counts.value_counts(normalize=True)
> by_count = means.assign(
>     probability=probabilities,
>     covariance=covariances,
> )
> print(by_count.round(2).to_string())
> #>             weight  acceleration  probability  covariance
> #> cylinders                                                
> #> 3          2398.50         13.25         0.01       -5.38
> #> 4          2305.11         16.58         0.51       19.50
> #> 5          3103.33         18.63         0.01      392.89
> #> 6          3202.12         16.25         0.21      405.15
> #> 8          4114.72         12.96         0.26       17.25
>
> mean_gap = own_mean - auto[columns].mean()
> within = product.mean()
> between = (mean_gap["weight"] * mean_gap["acceleration"]).mean()
> total = auto[columns].cov(ddof=0).loc["weight", "acceleration"]
> print(f"mean of the covariances: {within:.0f}")
> #> mean of the covariances: 103
> print(f"covariance of the means: {between:.0f}")
> #> covariance of the means: -1077
> print(f"covariance:              {total:.0f}")
> #> covariance:              -974
> ```
>
> ## R
>
> Show code
>
> ``` downlit
> auto <- readr::read_csv("data/auto.csv", show_col_types = FALSE)
> by_count <- auto |>
>   dplyr::summarize(
>     models = dplyr::n(),
>     covariance = mean(
>       (weight - mean(weight)) * (acceleration - mean(acceleration))
>     ),
>     weight = mean(weight),
>     acceleration = mean(acceleration),
>     .by = cylinders
>   ) |>
>   dplyr::mutate(probability = models / sum(models)) |>
>   dplyr::arrange(cylinders)
> by_count
> ```
>
> Show code
>
> ``` downlit
>
> weight_gap <- by_count$weight - mean(auto$weight)
> time_gap <- by_count$acceleration - mean(auto$acceleration)
> within <- sum(by_count$probability * by_count$covariance)
> between <- sum(by_count$probability * weight_gap * time_gap)
> total <- mean(
>   (auto$weight - mean(auto$weight)) *
>     (auto$acceleration - mean(auto$acceleration))
> )
> terms <- c(
>   within = within,
>   between = between,
>   total = total
> )
> round(terms)
> #>  within between   total 
> #>     103   -1077    -974
> ```
>
> In pound-seconds,
>
> $$\begin{aligned}
> &{\operatorname{Cov}\mathopen{}\left(Y, Z\right)\mathclose{}}
> \\ &\quad= {\mathbb{E}\mathopen{}\left[{{\operatorname{Cov}\mathopen{}\left(Y, Z \mid X\right)\mathclose{}}}\right]\mathclose{}}
> \\ &\qquad + {\operatorname{Cov}\mathopen{}\left({{\mathbb{E}\mathopen{}\left[Y \mid X\right]\mathclose{}}}, {{\mathbb{E}\mathopen{}\left[Z \mid X\right]\mathclose{}}}\right)\mathclose{}}
> \\ &\quad\approx 103 - 1{,}077.
> \end{aligned}
> \tag{18}$$
>
> The two terms add to $-974$, the covariance that the code computes from all the models at once. They have opposite signs, and [Figure 2](#fig-total-cov-auto) shows why. Averaged over the cylinder counts, the heavier models need more time than the lighter ones with the same number of cylinders. But the models with 8 cylinders are the heaviest and need the least time on average, and those with 4 cylinders are the lightest and need more.
>
> > **NOTE:**
> >
> > Show code
> >
> > ``` python
> > import matplotlib.pyplot as plt
> >
> > palette = {
> >     3: "#CC79A7", 4: "#56B4E9", 5: "#F0E442", 6: "#E69F00", 8: "#0072B2",
> > }
> > fig, ax = plt.subplots(figsize=(6, 4), layout="constrained")
> > for number, models in auto.groupby("cylinders"):
> >     dots = ax.scatter(
> >         models["weight"], models["acceleration"],
> >         s=12, color=palette[number], alpha=0.6,
> >     )
> >     diamond = ax.scatter(
> >         means.loc[number, "weight"], means.loc[number, "acceleration"],
> >         s=80, marker="D", color=palette[number],
> >         edgecolor="black", label=number,
> >     )
> > ax.set_xlabel("weight (pounds)")
> > ax.set_ylabel("time from 0 to 60 mph (seconds)")
> > legend = fig.legend(
> >     title="number of cylinders", loc="outside lower center", ncols=5,
> > )
> > plt.show()
> > ```
> >
> > Show code
> >
> > ``` downlit
> > palette <- c(
> >   "3" = "#CC79A7",
> >   "4" = "#56B4E9",
> >   "5" = "#F0E442",
> >   "6" = "#E69F00",
> >   "8" = "#0072B2"
> > )
> > count_label <- "number of cylinders"
> > weight_label <- "weight (pounds)"
> > time_label <- "time from 0 to 60 mph (seconds)"
> >
> > auto |>
> >   ggplot2::ggplot() +
> >   ggplot2::aes(
> >     x = weight,
> >     y = acceleration,
> >     fill = factor(cylinders)
> >   ) +
> >   ggplot2::geom_point(
> >     shape = 21,
> >     color = "transparent",
> >     size = 1.5,
> >     alpha = 0.6,
> >     show.legend = FALSE
> >   ) +
> >   ggplot2::geom_point(
> >     data = by_count,
> >     shape = 23,
> >     size = 4
> >   ) +
> >   ggplot2::scale_fill_manual(
> >     name = count_label,
> >     values = palette
> >   ) +
> >   ggplot2::xlab(weight_label) +
> >   ggplot2::ylab(time_label) +
> >   ggplot2::theme_minimal() +
> >   ggplot2::theme(legend.position = "bottom")
> > ```
> >
> > ## Python
> >
> > [![Acceleration time against weight, one dot per car model, colored by number of cylinders. Models with 4 cylinders are at the upper left, those with 6 in the middle, and those with 8 at the lower right. Within the 4-cylinder and the 6-cylinder dots the time rises with weight. Diamonds at the group means fall from left to right for 4, 6, and 8 cylinders.](covariance_files/figure-html/total-cov-auto-py-1.png)](covariance_files/figure-html/total-cov-auto-py-1.png "Figure 2: The weight and the acceleration time of the car models of the Auto data. Each diamond is at the two means of the models with that number of cylinders.")
> >
> > ## R
> >
> > [![Acceleration time against weight, one dot per car model, colored by number of cylinders. Models with 4 cylinders are at the upper left, those with 6 in the middle, and those with 8 at the lower right. Within the 4-cylinder and the 6-cylinder dots the time rises with weight. Diamonds at the group means fall from left to right for 4, 6, and 8 cylinders.](covariance_files/figure-html/total-cov-auto-r-3.png)](covariance_files/figure-html/total-cov-auto-r-3.png "Figure 2: The weight and the acceleration time of the car models of the Auto data. Each diamond is at the two means of the models with that number of cylinders.")
> >
> > Figure 2: The weight and the acceleration time of the car models of the Auto data. Each diamond is at the two [means](https://morrison-lab.github.io/lads/linear-algebra-vectors.html#def-mean) of the models with that number of cylinders.

> **NOTE:**
>
> **Lemma 1 (The covariance of a variable with itself is its variance)**
>
> For any [random variable](random-variables.llms.md#def-random-variable) $X$ whose [square](https://morrison-lab.github.io/mds/algebra-basics.html#def-square) has an [expectation](expectation.llms.md#def-expectation) ${\mathbb{E}\mathopen{}\left[X^2\right]\mathclose{}}$ less than $\infty$, the [covariance](#def-cov) of $X$ with itself is the [variance](variance-covariance.llms.md#def-variance) of $X$:
>
> $${\operatorname{Cov}\mathopen{}\left(X, X\right)\mathclose{}} = {\operatorname{Var}\mathopen{}\left(X\right)\mathclose{}}
> \tag{19}$$

> **NOTE:**
>
> *Proof*. By the [alternative formula for covariance](#thm-alt-cov):
>
> $$\begin{aligned}
> {\operatorname{Cov}\mathopen{}\left(X,X\right)\mathclose{}}
> &= {\mathbb{E}\mathopen{}\left[XX\right]\mathclose{}} - {\mathbb{E}\mathopen{}\left[X\right]\mathclose{}}{\mathbb{E}\mathopen{}\left[X\right]\mathclose{}}
> && \text{(alternative formula for covariance, with } Y = X \text{)}
> \\&= {\mathbb{E}\mathopen{}\left[X^2\right]\mathclose{}} - {\mathopen{}\left({\mathbb{E}\mathopen{}\left[X\right]\mathclose{}}\right)\mathclose{}}^{2}
> && \text{(} XX = X^2 \text{)}
> \\&= {\operatorname{Var}\mathopen{}\left(X\right)\mathclose{}}
> && \text{(simplified expression for variance)}
> \end{aligned}$$

> **NOTE:**
>
> 5MinuteAI explains [covariance and correlation](https://www.youtube.com/watch?v=hiim8HlI81Y) in five minutes, following the University of Washington’s CSE 312 [\[5\]](#ref-fiveminuteai_probstat).

# Definitions on this page

- [Definition 1 (Covariance)](#def-cov)
- [Definition 2 (Correlation)](#def-correlation)
- [Definition 3 (Uncorrelated random variables)](#def-uncorrelated)
- [Definition 4 (Conditional covariance)](#def-cond-cov)

# References

\[1\]

Wikipedia contributors, “Covariance — Wikipedia, the free encyclopedia.” 2026. Available: <https://en.wikipedia.org/wiki/Covariance>

\[2\]

Wiktionary contributors, “Covariance — Wiktionary, the free dictionary.” 2026. Available: <https://en.wiktionary.org/wiki/covariance>

\[3\]

Wiktionary contributors, “Correlation — Wiktionary, the free dictionary.” 2026. Available: <https://en.wiktionary.org/wiki/correlation>

\[4\]

Wikipedia contributors, “Conditional covariance — Wikipedia, the free encyclopedia.” 2026. Available: <https://en.wikipedia.org/wiki/Conditional_covariance>

\[5\]

5MinuteAI, “Probability & statistics.” Video playlist on YouTube. Accessed: Oct. 12, 2026. \[Online\]. Available: <https://www.youtube.com/playlist?list=PLeB45KifGiuHesi4PALNZSYZFhViVGQJK>

Back to top
