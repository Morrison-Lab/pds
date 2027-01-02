# Absolute continuity

Code

- [Show All Code](javascript:void(0))

- [Hide All Code](javascript:void(0))

- 

  ------------------------------------------------------------------------

- [View Source](javascript:void(0))

Published

Last modified: 2027-01-01 20:59:36 (PST)

# 1 Absolutely continuous functions

> **NOTE:**
>
> **Definition 1 (Absolutely continuous function)**
>
> A [function](https://morrison-lab.github.io/mcs/chapters/functions.html#def-function) $G : \mathopen{}\left[a, b\right]\mathclose{} \to \mathbb{R}$ on a [closed interval](https://morrison-lab.github.io/mcs/chapters/subsets.html#def-closed-interval) $\mathopen{}\left[a, b\right]\mathclose{}$ is **absolutely continuous** on $\mathopen{}\left[a, b\right]\mathclose{}$ if for every $\varepsilon> 0$ there is a $\delta > 0$ such that all [pairwise disjoint](https://morrison-lab.github.io/mcs/chapters/set-operations.html#def-pairwise-disjoint) [open intervals](https://morrison-lab.github.io/mcs/chapters/subsets.html#def-open-interval) $(s_1, t_1), \ldots, (s_n, t_n)$ in $\mathopen{}\left[a, b\right]\mathclose{}$, for every $n$, satisfy [\[1, p. 413\]](#ref-billingsley1995probability), [\[2\]](#ref-wikipedia_absolute_continuity):
>
> $$\mathopen{}\left(\sum_{k=1}^{n} {\mathopen{}\left(t_k - s_k\right)\mathclose{}} < \delta\right)\mathclose{} \implies \mathopen{}\left(\sum_{k=1}^{n} \mathopen{}\left|G(t_k) - G(s_k)\right|\mathclose{} < \varepsilon\right)\mathclose{} \tag{1}$$

> **NOTE:**
>
> **Example 1 (Squaring is absolutely continuous on the unit interval, and a function that jumps is not)**
>
> *Squaring.* Let $G(t) = t^2$ on $\mathopen{}\left[0, 1\right]\mathclose{}$. Given $\varepsilon> 0$, choose $\delta = \varepsilon/ 2$. For [pairwise disjoint](https://morrison-lab.github.io/mcs/chapters/set-operations.html#def-pairwise-disjoint) [open intervals](https://morrison-lab.github.io/mcs/chapters/subsets.html#def-open-interval) $(s_k, t_k)$ in $\mathopen{}\left[0, 1\right]\mathclose{}$ with $\sum_{k=1}^{n} {\mathopen{}\left(t_k - s_k\right)\mathclose{}} < \delta$, both factors in each product are non-negative:
>
> $$\begin{aligned}
> \sum_{k=1}^{n} \mathopen{}\left|G(t_k) - G(s_k)\right|\mathclose{}
> &= \sum_{k=1}^{n} \mathopen{}\left|t_k^2 - s_k^2\right|\mathclose{}
> && \text{(definition of } G \text{)} \\
> &= \sum_{k=1}^{n} (t_k + s_k) {\mathopen{}\left(t_k - s_k\right)\mathclose{}}
> && \text{(factor)} \\
> &\le \sum_{k=1}^{n} 2 {\mathopen{}\left(t_k - s_k\right)\mathclose{}}
> && \text{(} t_k, s_k \le 1 \text{)} \\
> &= 2 \sum_{k=1}^{n} {\mathopen{}\left(t_k - s_k\right)\mathclose{}}
> && \text{(factor out 2)} \\
> &< 2 \delta
> && \text{(assumption)} \\
> &= \varepsilon
> && \text{(choice of } \delta \text{)}
> \end{aligned}
> \tag{2}$$
>
> So $G$ is [absolutely continuous](#def-absolutely-continuous-function) on $\mathopen{}\left[0, 1\right]\mathclose{}$.
>
> *A jump.* Let $H$ be the [function](https://morrison-lab.github.io/mcs/chapters/functions.html#def-function) on $\mathopen{}\left[0, 1\right]\mathclose{}$ that jumps from 0 to 1 at $\tfrac{1}{2}$:
>
> $$H(t) = \begin{cases}
> 0, & t < \tfrac{1}{2} \\
> 1, & t \ge \tfrac{1}{2}
> \end{cases}
> \tag{3}$$
>
> Take $\varepsilon= 1$. For any $\delta > 0$, choose a number $s \in [0, \tfrac{1}{2})$ with $\tfrac{1}{2} - s < \delta$. Over the single [interval](https://morrison-lab.github.io/mcs/chapters/subsets.html#def-interval) $(s, \tfrac{1}{2})$, the change in $H$ is not less than $\varepsilon$:
>
> $$\begin{aligned}
> \mathopen{}\left|H\mathopen{}\left(\tfrac{1}{2}\right)\mathclose{} - H(s)\right|\mathclose{}
> &= \mathopen{}\left|1 - 0\right|\mathclose{}
> && \text{(definition of } H \text{)} \\
> &= \varepsilon
> && \text{(} \varepsilon= 1 \text{)}
> \end{aligned}
> \tag{4}$$
>
> No $\delta$ works for this $\varepsilon$, so $H$ is not absolutely continuous.

# 2 The fundamental theorem of Lebesgue integral calculus

> **NOTE:**
>
> **Theorem 1 (Fundamental theorem of Lebesgue integral calculus: a function is absolutely continuous exactly when it is the integral of its derivative)**
>
> A [function](https://morrison-lab.github.io/mcs/chapters/functions.html#def-function) $G : \mathopen{}\left[a, b\right]\mathclose{} \to \mathbb{R}$ on a [closed interval](https://morrison-lab.github.io/mcs/chapters/subsets.html#def-closed-interval) $\mathopen{}\left[a, b\right]\mathclose{}$ is [absolutely continuous](#def-absolutely-continuous-function) on $\mathopen{}\left[a, b\right]\mathclose{}$ [if and only if](https://morrison-lab.github.io/mcs/chapters/propositional-logic.html#def-iff) all three of these [conditions](https://morrison-lab.github.io/mcs/chapters/propositional-logic.html#def-predicate) hold [\[2\]](#ref-wikipedia_absolute_continuity), [\[3, p. 129\]](#ref-athreya2006measure):
>
> - $G$ has a [derivative](https://morrison-lab.github.io/mds/calculus-derivatives.html#def-derivative) $G'$ [almost everywhere](https://morrison-lab.github.io/mds/measures-measure-spaces.html#def-almost-everywhere) on $\mathopen{}\left[a, b\right]\mathclose{}$, with respect to [Lebesgue measure](https://morrison-lab.github.io/mds/measures-measure-spaces.html#def-lebesgue-measure).
> - $G'$ is [integrable](https://morrison-lab.github.io/mds/measures-integrals.html#def-absolutely-integrable) on $\mathopen{}\left[a, b\right]\mathclose{}$ with respect to Lebesgue measure.
> - Adding the [Lebesgue integral](https://morrison-lab.github.io/mds/measures-integrals.html#def-integral) of $G'$ to the starting value of $G$ gives $G$ back:
>
> $$G(x) = G(a) + \int_a^x G'(t)\,dt \quad \text{for every } x \in \mathopen{}\left[a, b\right]\mathclose{} \tag{5}$$

> **NOTE:**
>
> *Remark 1* (This theorem extends the Fundamental Theorem of Calculus).
>
> The [proof](https://morrison-lab.github.io/mcs/chapters/direct-proof.html#def-proof) of [Theorem 1](#thm-lebesgue-ftc) needs [measure](https://morrison-lab.github.io/mds/measures-measure-spaces.html#def-measure) theory beyond these notes [\[1, pp. 413–416\]](#ref-billingsley1995probability).
>
> The [Fundamental Theorem of Calculus](https://morrison-lab.github.io/mds/calculus-ftc.html#thm-ftc-part2) integrates a [derivative](https://morrison-lab.github.io/mds/calculus-derivatives.html#def-derivative) that is defined and [continuous on](https://morrison-lab.github.io/mds/calculus-integration.html#def-continuous-on-interval) the whole [interval](https://morrison-lab.github.io/mcs/chapters/subsets.html#def-interval). [Theorem 1](#thm-lebesgue-ftc) also covers a derivative that is undefined or discontinuous in places, and it names the [condition](https://morrison-lab.github.io/mcs/chapters/propositional-logic.html#def-predicate) on $G$ that makes [Equation 5](#eq-lebesgue-ftc) hold.

> **NOTE:**
>
> **Example 2 (The absolute value is the integral of its derivative)**
>
> Let $G(t) = \mathopen{}\left|t\right|\mathclose{}$ on $\mathopen{}\left[-1, 1\right]\mathclose{}$, the [absolute value](https://morrison-lab.github.io/mds/algebra-basics.html#def-absolute-value). Its [derivative](https://morrison-lab.github.io/mds/calculus-derivatives.html#def-derivative) is $-1$ for $t < 0$ and $1$ for $t > 0$. Zero is the only number in $\mathopen{}\left[-1, 1\right]\mathclose{}$ where the derivative does not exist, and a [set](https://morrison-lab.github.io/mcs/chapters/sets.html#def-set) that holds one number has [measure zero](https://morrison-lab.github.io/mds/measures-measure-spaces.html#def-measure-zero), so $G$ has a derivative [almost everywhere](https://morrison-lab.github.io/mds/measures-measure-spaces.html#def-almost-everywhere). The derivative is [integrable](https://morrison-lab.github.io/mds/measures-integrals.html#def-absolutely-integrable):
>
> $$\begin{aligned}
> \int_{-1}^{1} \mathopen{}\left|G'(t)\right|\mathclose{}\,dt
> &= \int_{-1}^{1} 1\,dt
> && \text{(} \mathopen{}\left|G'(t)\right|\mathclose{} = 1 \text{ except at } t = 0 \text{)} \\
> &= 2
> && \text{(integrate)}
> \end{aligned}
> \tag{6}$$
>
> Integrating $G'$ gives $G$ back. For $x \le 0$:
>
> $$\begin{aligned}
> G(-1) + \int_{-1}^{x} G'(t)\,dt
> &= 1 + \int_{-1}^{x} (-1)\,dt
> && \text{(substitute)} \\
> &= 1 - (x + 1)
> && \text{(integrate)} \\
> &= -x
> && \text{(simplify)} \\
> &= G(x)
> && \text{(} x \le 0 \text{)}
> \end{aligned}
> \tag{7}$$
>
> For $x > 0$:
>
> $$\begin{aligned}
> G(-1) + \int_{-1}^{x} G'(t)\,dt
> &= 1 + \int_{-1}^{0} (-1)\,dt + \int_{0}^{x} 1\,dt
> && \text{(split at 0)} \\
> &= 1 - 1 + x
> && \text{(integrate)} \\
> &= x
> && \text{(simplify)} \\
> &= G(x)
> && \text{(} x > 0 \text{)}
> \end{aligned}
> \tag{8}$$
>
> All three [conditions](https://morrison-lab.github.io/mcs/chapters/propositional-logic.html#def-predicate) of [Theorem 1](#thm-lebesgue-ftc) hold, so $G$ is [absolutely continuous](#def-absolutely-continuous-function) on $\mathopen{}\left[-1, 1\right]\mathclose{}$.

> **NOTE:**
>
> **Example 3 (The Cantor function is not the integral of its derivative)**
>
> The Cantor [function](https://morrison-lab.github.io/mcs/chapters/functions.html#def-function) $C$ on $\mathopen{}\left[0, 1\right]\mathclose{}$, shown in [Figure 1](#fig-cantor-function), has these properties [\[1, p. 416\]](#ref-billingsley1995probability), [\[4\]](#ref-wikipedia_cantor_function):
>
> - It is [continuous](https://morrison-lab.github.io/mds/calculus-integration.html#def-continuous) and [non-decreasing](https://morrison-lab.github.io/mds/algebra-polynomials.html#def-non-decreasing).
> - It starts at $C(0) = 0$ and ends at $C(1) = 1$.
> - Its [derivative](https://morrison-lab.github.io/mds/calculus-derivatives.html#def-derivative) is 0 [almost everywhere](https://morrison-lab.github.io/mds/measures-measure-spaces.html#def-almost-everywhere).
>
> > **NOTE:**
> >
> > Show code
> >
> > ``` python
> > import matplotlib.pyplot as plt
> > import numpy as np
> >
> > # Each pass puts two half-height copies of the graph,
> > # one third as wide, over the first and last thirds.
> > t_cf = np.array([0, 1])
> > height_cf = np.array([0, 1])
> > for _ in range(8):
> >     t_cf = np.concatenate([t_cf / 3, 2 / 3 + t_cf / 3])
> >     height_cf = np.concatenate([height_cf / 2, 1 / 2 + height_cf / 2])
> >
> > fig, ax = plt.subplots(figsize=(5, 3.5), layout="constrained")
> > ax.plot(t_cf, height_cf, color="#0072B2")
> > #> [<matplotlib.lines.Line2D object at 0x7f2be80182d0>]
> > ax.set_xlabel("input, t")
> > #> Text(0.5, 0, 'input, t')
> > ax.set_ylabel("Cantor function, C(t)")
> > #> Text(0, 0.5, 'Cantor function, C(t)')
> > plt.show()
> > ```
> >
> > Show code
> >
> > ``` downlit
> > # Each pass puts two half-height copies of the graph,
> > # one third as wide, over the first and last thirds.
> > t_cf <- c(0, 1)
> > height_cf <- c(0, 1)
> > for (pass in 1:8) {
> >   t_cf <- c(t_cf / 3, 2 / 3 + t_cf / 3)
> >   height_cf <- c(height_cf / 2, 1 / 2 + height_cf / 2)
> > }
> >
> > tibble::tibble(`input, t` = t_cf, `Cantor function, C(t)` = height_cf) |>
> >   ggplot2::ggplot() +
> >   ggplot2::aes(x = `input, t`, y = `Cantor function, C(t)`) +
> >   ggplot2::geom_line(colour = "#0072B2") +
> >   ggplot2::theme_minimal()
> > ```
> >
> > ## Python
> >
> > [![Graph of the Cantor function on the interval from 0 to 1. It climbs from 0 to 1 like an uneven staircase with no jumps. Its longest flat piece is at height one half, over the middle third of the interval. Shorter flat pieces are at heights one quarter and three quarters, and still shorter ones lie between those.](absolute-continuity_files/figure-html/cantor-function-py-1.png)](absolute-continuity_files/figure-html/cantor-function-py-1.png "Figure 1: The Cantor function, drawn from the eighth stage of its construction. Its graph is level almost everywhere, and it still climbs from 0 to 1 without a jump.")
> >
> > ## R
> >
> > [![Graph of the Cantor function on the interval from 0 to 1. It climbs from 0 to 1 like an uneven staircase with no jumps. Its longest flat piece is at height one half, over the middle third of the interval. Shorter flat pieces are at heights one quarter and three quarters, and still shorter ones lie between those.](absolute-continuity_files/figure-html/cantor-function-r-3.png)](absolute-continuity_files/figure-html/cantor-function-r-3.png "Figure 1: The Cantor function, drawn from the eighth stage of its construction. Its graph is level almost everywhere, and it still climbs from 0 to 1 without a jump.")
> >
> > Figure 1: The Cantor [function](https://morrison-lab.github.io/mcs/chapters/functions.html#def-function), drawn from the eighth stage of its construction. Its [graph](https://morrison-lab.github.io/mcs/chapters/functions.html#def-graph) is level [almost everywhere](https://morrison-lab.github.io/mds/measures-measure-spaces.html#def-almost-everywhere), and it still climbs from 0 to 1 without a jump.
>
> Integrating the [derivative](https://morrison-lab.github.io/mds/calculus-derivatives.html#def-derivative) does not give $C$ back:
>
> $$\begin{aligned}
> C(0) + \int_0^1 C'(t)\,dt
> &= 0 + 0
> && \text{(} C' = 0 \text{ a.e.)} \\
> &\ne C(1)
> && \text{(} C(1) = 1 \text{)}
> \end{aligned}
> \tag{9}$$
>
> So, by [Theorem 1](#thm-lebesgue-ftc), $C$ is not [absolutely continuous](#def-absolutely-continuous-function) on $\mathopen{}\left[0, 1\right]\mathclose{}$, even though it is [continuous](https://morrison-lab.github.io/mds/calculus-integration.html#def-continuous). Extended by 0 below 0 and by 1 above 1, $C$ is the [CDF](cumulative-distributions.llms.md#def-cdf) of the Cantor [distribution](random-variables.llms.md#def-distribution). This distribution is an example of a [continuous distribution that has no density](random-variables.llms.md#thm-continuous-no-density): if it had a [density](random-variables.llms.md#def-pdf), then $C$ would be the [integral](https://morrison-lab.github.io/mds/measures-integrals.html#def-integral) of that density, and so [absolutely continuous](#def-absolutely-continuous-function).

# 3 Densities from absolutely continuous CDFs

> **NOTE:**
>
> **Corollary 1 (An absolutely continuous CDF has its derivative as a density)**
>
> If the [CDF](cumulative-distributions.llms.md#def-cdf) $\mathbb{F}$ of a [random variable](random-variables.llms.md#def-random-variable) $X$ is [absolutely continuous](#def-absolutely-continuous-function) on every [closed interval](https://morrison-lab.github.io/mcs/chapters/subsets.html#def-closed-interval), then $X$ is a [continuous random variable](random-variables.llms.md#def-continuous-rv), $\mathbb{F}$ has a [derivative](https://morrison-lab.github.io/mds/calculus-derivatives.html#def-derivative) $\mathbb{F}'$ [almost everywhere](https://morrison-lab.github.io/mds/measures-measure-spaces.html#def-almost-everywhere) with respect to [Lebesgue measure](https://morrison-lab.github.io/mds/measures-measure-spaces.html#def-lebesgue-measure), and $X$ has a [density](random-variables.llms.md#def-pdf) $\mathbb{f}$ given by:
>
> $$\mathbb{f}(t) = \begin{cases}
> \mathbb{F}'(t), & \text{if } \mathbb{F}\text{ is differentiable at } t \\
> 0, & \text{otherwise}
> \end{cases}
> \tag{10}$$
>
> Here, $\mathbb{f}$ is a density in the sense of the [Lebesgue integral](https://morrison-lab.github.io/mds/measures-integrals.html#def-integral) [\[1, p. 414\]](#ref-billingsley1995probability).

> **NOTE:**
>
> *Proof*. $X$ is a [continuous random variable](random-variables.llms.md#def-continuous-rv). Fix a [real number](https://morrison-lab.github.io/mcs/chapters/sets.html#def-real-numbers) $x$ and a number $\varepsilon> 0$. Let $\delta$ be the number that [Definition 1](#def-absolutely-continuous-function) gives for $\varepsilon$ and $\mathbb{F}$ on $\mathopen{}\left[x- 1, x\right]\mathclose{}$. Choose $\Delta> 0$ less than both $\delta$ and 1. The [interval](https://morrison-lab.github.io/mcs/chapters/subsets.html#def-interval) $(x- \Delta, x]$ contains $x$, so [Theorem: An event has at least the probability of every event inside it](probability-basics.llms.md#thm-prob-monotone) gives:
>
> $$\begin{aligned}
> {\Pr\mathopen{}\left(X= x\right)\mathclose{}}
> &\le {\Pr\mathopen{}\left(X\in (x- \Delta, x]\right)\mathclose{}}
> && \text{(the interval contains } x\text{)} \\
> &= {\mathbb{F}\mathopen{}\left(x\right)\mathclose{}} - {\mathbb{F}\mathopen{}\left(x- \Delta\right)\mathclose{}}
> && \text{(additivity; definition of } \mathbb{F}\text{)} \\
> &< \varepsilon
> && \text{(shorter than } \delta \text{)}
> \end{aligned}
> \tag{11}$$
>
> This bound holds for every $\varepsilon> 0$, so:
>
> $${\Pr\mathopen{}\left(X= x\right)\mathclose{}} = 0 \tag{12}$$
>
> *The [CDF](cumulative-distributions.llms.md#def-cdf) has a [derivative](https://morrison-lab.github.io/mds/calculus-derivatives.html#def-derivative) [almost everywhere](https://morrison-lab.github.io/mds/measures-measure-spaces.html#def-almost-everywhere).* For each $n = 1, 2, \ldots$, [Theorem 1](#thm-lebesgue-ftc) says that $\mathbb{F}$ has a derivative almost everywhere on $\mathopen{}\left[-n, n\right]\mathclose{}$. Every real number is inside one of these [intervals](https://morrison-lab.github.io/mcs/chapters/subsets.html#def-interval), and a [union](https://morrison-lab.github.io/mcs/chapters/set-operations.html#def-union) of [countably many](https://morrison-lab.github.io/mcs/chapters/cardinality.html#def-countable-set) [sets](https://morrison-lab.github.io/mcs/chapters/sets.html#def-set) of [measure zero](https://morrison-lab.github.io/mds/measures-measure-spaces.html#def-measure-zero) has measure zero, so $\mathbb{F}$ has a derivative almost everywhere on $\mathbb{R}$.
>
> $\mathbb{f}$ is a [density](random-variables.llms.md#def-pdf) of $X$. A CDF is [non-decreasing](cumulative-distributions.llms.md#thm-cdf-properties), so its derivative is never negative:
>
> $$\mathbb{f}(t) \ge 0 \quad \text{for every } t \in \mathbb{R} \tag{13}$$
>
> For $a \le b$, use [Equation 5](#eq-lebesgue-ftc) on $\mathopen{}\left[a, b\right]\mathclose{}$ at its right end, $x = b$:
>
> $$\begin{aligned}
> {\Pr\mathopen{}\left(X\in \mathopen{}\left[a, b\right]\mathclose{}\right)\mathclose{}}
> &= {\Pr\mathopen{}\left(X\in (a, b]\right)\mathclose{}}
> && \text{(} {\Pr\mathopen{}\left(X= a\right)\mathclose{}} = 0 \text{)} \\
> &= {\mathbb{F}\mathopen{}\left(b\right)\mathclose{}} - {\mathbb{F}\mathopen{}\left(a\right)\mathclose{}}
> && \text{(additivity; definition of } \mathbb{F}\text{)} \\
> &= \int_a^b \mathbb{F}'(t)\,dt
> && \text{(fundamental theorem)} \\
> &= \int_a^b \mathbb{f}(t)\,dt
> && \text{(} \mathbb{f}= \mathbb{F}' \text{ almost everywhere)}
> \end{aligned}
> \tag{14}$$
>
> So $\mathbb{f}$ meets both [conditions](https://morrison-lab.github.io/mcs/chapters/propositional-logic.html#def-predicate) for a density.

> **NOTE:**
>
> *Remark 2* (Piecewise-smooth CDFs do not need the Lebesgue integral). An [earlier theorem](cumulative-distributions.llms.md#thm-cdf-derivative-density) gets a [density](random-variables.llms.md#def-pdf) from the ordinary [Fundamental Theorem of Calculus](https://morrison-lab.github.io/mds/calculus-ftc.html#thm-ftc-part2), for a [CDF](cumulative-distributions.llms.md#def-cdf) that is [continuous](https://morrison-lab.github.io/mds/calculus-integration.html#def-continuous) everywhere and has a continuous [derivative](https://morrison-lab.github.io/mds/calculus-derivatives.html#def-derivative) at all but [finitely many](https://morrison-lab.github.io/mcs/chapters/cardinality.html#def-finite-set) numbers. [Corollary 1](#cor-cdf-absolutely-continuous) needs only [absolute continuity](#def-absolutely-continuous-function) on every [closed interval](https://morrison-lab.github.io/mcs/chapters/subsets.html#def-closed-interval).

> **NOTE:**
>
> **Example 4 (The exponential density from its CDF)**
>
> Let $T$ be a [random variable](random-variables.llms.md#def-random-variable) with this [CDF](cumulative-distributions.llms.md#def-cdf), for a number ${\lambda}> 0$:
>
> $${\mathbb{F}\mathopen{}\left(t\right)\mathclose{}} = \begin{cases}
> 1 - \text{e}^{-{\lambda}t}, & t \ge 0 \\
> 0, & t < 0
> \end{cases}
> \tag{15}$$
>
> *The CDF is [absolutely continuous](#def-absolutely-continuous-function).* Over the [interval](https://morrison-lab.github.io/mcs/chapters/subsets.html#def-interval) from $s$ to a later time $t$, with $s \ge 0$:
>
> $$\begin{aligned}
> {\mathbb{F}\mathopen{}\left(t\right)\mathclose{}} - {\mathbb{F}\mathopen{}\left(s\right)\mathclose{}}
> &= \text{e}^{-{\lambda}s} - \text{e}^{-{\lambda}t}
> && \text{(substitute } \mathbb{F}\text{)} \\
> &= \text{e}^{-{\lambda}s} {\mathopen{}\left(1 - \text{e}^{-{\lambda}(t - s)}\right)\mathclose{}}
> && \text{(factor out } \text{e}^{-{\lambda}s} \text{)} \\
> &\le 1 - \text{e}^{-{\lambda}(t - s)}
> && \text{(} \text{e}^{-{\lambda}s} \le 1 \text{)} \\
> &\le {\lambda}(t - s)
> && \text{(} 1 - \text{e}^{-z} \le z \text{)}
> \end{aligned}
> \tag{16}$$
>
> When $s < 0$, the change is still at most ${\lambda}(t - s)$, because $\mathbb{F}$ does not change before time 0. Given $\varepsilon> 0$, choose $\delta = \varepsilon/ {\lambda}$. For [pairwise disjoint](https://morrison-lab.github.io/mcs/chapters/set-operations.html#def-pairwise-disjoint) intervals $(s_k, t_k)$ with $\sum_{k=1}^{n} {\mathopen{}\left(t_k - s_k\right)\mathclose{}} < \delta$:
>
> $$\begin{aligned}
> \sum_{k=1}^{n} \mathopen{}\left|{\mathbb{F}\mathopen{}\left(t_k\right)\mathclose{}} - {\mathbb{F}\mathopen{}\left(s_k\right)\mathclose{}}\right|\mathclose{}
> &\le \sum_{k=1}^{n} {\lambda}{\mathopen{}\left(t_k - s_k\right)\mathclose{}}
> && \text{(apply to each interval)} \\
> &= {\lambda}\sum_{k=1}^{n} {\mathopen{}\left(t_k - s_k\right)\mathclose{}}
> && \text{(factor out } {\lambda}\text{)} \\
> &< {\lambda}\delta
> && \text{(assumption)} \\
> &= \varepsilon
> && \text{(choice of } \delta \text{)}
> \end{aligned}
> \tag{17}$$
>
> So $\mathbb{F}$ is [absolutely continuous](#def-absolutely-continuous-function) on every [closed interval](https://morrison-lab.github.io/mcs/chapters/subsets.html#def-closed-interval).
>
> *The [density](random-variables.llms.md#def-pdf).* At time 0, the CDF has [slope](https://morrison-lab.github.io/mds/algebra-polynomials.html#def-slope) 0 on the left and slope ${\lambda}$ on the right, so it has no [derivative](https://morrison-lab.github.io/mds/calculus-derivatives.html#def-derivative) at 0 (see [Figure 2](#fig-cdf-absolutely-continuous)). At every other time, differentiating each piece gives:
>
> $$\mathbb{F}'(t) = \begin{cases}
> {\lambda}\text{e}^{-{\lambda}t}, & t > 0 \\
> 0, & t < 0
> \end{cases}
> \tag{18}$$
>
> By [Corollary 1](#cor-cdf-absolutely-continuous), $T$ has this [density](random-variables.llms.md#def-pdf):
>
> $$\mathbb{f}(t) = \begin{cases}
> {\lambda}\text{e}^{-{\lambda}t}, & t > 0 \\
> 0, & t \le 0
> \end{cases}
> \tag{19}$$
>
> The [exponential distribution](random-variables.llms.md#def-exponential) with [rate](distributions.llms.md#def-event-rate) ${\lambda}$ is defined by a density that differs from this one only at $t = 0$, where it is ${\lambda}$ instead of 0. [Changing a density at one number gives another density of the same random variable](random-variables.llms.md#thm-density-not-unique), so $T$ has that [exponential distribution](random-variables.llms.md#def-exponential).
>
> > **NOTE:**
> >
> > Show code
> >
> > ``` python
> > import matplotlib.pyplot as plt
> > import numpy as np
> >
> > before_ac = np.array([-1, 0])
> > after_ac = np.linspace(0, 4, 201)
> > slope_ac = np.exp(-after_ac)
> >
> > fig, (top, bottom) = plt.subplots(2, 1, figsize=(5, 4.5), sharex=True,
> >                                   layout="constrained")
> > top.plot(before_ac, [0, 0], color="#0072B2")
> > #> [<matplotlib.lines.Line2D object at 0x7f2be816b750>]
> > top.plot(after_ac, 1 - slope_ac, color="#0072B2")
> > #> [<matplotlib.lines.Line2D object at 0x7f2be816b890>]
> > top.set_ylabel("CDF, F(t)")
> > #> Text(0, 0.5, 'CDF, F(t)')
> > bottom.plot(before_ac, [0, 0], color="#0072B2")
> > #> [<matplotlib.lines.Line2D object at 0x7f2be816b9d0>]
> > bottom.plot(after_ac, slope_ac, color="#0072B2")
> > #> [<matplotlib.lines.Line2D object at 0x7f2be816bb10>]
> > bottom.plot([0, 0], [0, 1], "o", color="#0072B2", markerfacecolor="white")
> > #> [<matplotlib.lines.Line2D object at 0x7f2be816bc50>]
> > bottom.set_ylabel("derivative, F'(t)")
> > #> Text(0, 0.5, "derivative, F'(t)")
> > bottom.set_xlabel("time, t")
> > #> Text(0.5, 0, 'time, t')
> > plt.show()
> > ```
> >
> > Show code
> >
> > ``` downlit
> > panels_ac <- c("CDF, F(t)", "derivative, F'(t)")
> > before_ac <- dplyr::tribble(
> >   ~panel, ~`time, t`, ~value, ~side,
> >   panels_ac[1], -1, 0, "before",
> >   panels_ac[1], 0, 0, "before",
> >   panels_ac[2], -1, 0, "before",
> >   panels_ac[2], 0, 0, "before"
> > )
> > after_t_ac <- seq(0, 4, length.out = 201)
> > slope_ac <- exp(-after_t_ac)
> > after_cdf_ac <- tibble::tibble(
> >   panel = panels_ac[1],
> >   `time, t` = after_t_ac,
> >   value = 1 - slope_ac,
> >   side = "after"
> > )
> > after_slope_ac <- tibble::tibble(
> >   panel = panels_ac[2],
> >   `time, t` = after_t_ac,
> >   value = slope_ac,
> >   side = "after"
> > )
> > open_ac <- dplyr::tribble(
> >   ~panel, ~`time, t`, ~value,
> >   panels_ac[2], 0, 0,
> >   panels_ac[2], 0, 1
> > )
> >
> > dplyr::bind_rows(before_ac, after_cdf_ac, after_slope_ac) |>
> >   ggplot2::ggplot() +
> >   ggplot2::aes(x = `time, t`, y = value) +
> >   ggplot2::geom_line(ggplot2::aes(group = side), colour = "#0072B2") +
> >   ggplot2::geom_point(
> >     data = open_ac,
> >     shape = 21,
> >     size = 2.5,
> >     colour = "#0072B2",
> >     fill = "white"
> >   ) +
> >   ggplot2::facet_wrap(
> >     ggplot2::vars(panel),
> >     ncol = 1,
> >     strip.position = "left"
> >   ) +
> >   ggplot2::ylab(NULL) +
> >   ggplot2::theme_minimal() +
> >   ggplot2::theme(strip.placement = "outside")
> > ```
> >
> > ## Python
> >
> > [![Two graphs against time from minus 1 to 4, one above the other. The upper one is the cumulative distribution function: 0 up to time 0, where it has a corner, and then rising ever more slowly toward 1. The lower one is its derivative: 0 for negative times, and for positive times a curve falling from 1 toward 0. Open circles at heights 0 and 1 mark that the derivative does not exist at time 0.](absolute-continuity_files/figure-html/cdf-absolutely-continuous-py-1.png)](absolute-continuity_files/figure-html/cdf-absolutely-continuous-py-1.png "Figure 2: The CDF of the exponential distribution with {\lambda}= 1 (top) and its derivative (bottom). The CDF has a corner at time 0, the only time at which the derivative does not exist.")
> >
> > ## R
> >
> > [![Two graphs against time from minus 1 to 4, one above the other. The upper one is the cumulative distribution function: 0 up to time 0, where it has a corner, and then rising ever more slowly toward 1. The lower one is its derivative: 0 for negative times, and for positive times a curve falling from 1 toward 0. Open circles at heights 0 and 1 mark that the derivative does not exist at time 0.](absolute-continuity_files/figure-html/cdf-absolutely-continuous-r-3.png)](absolute-continuity_files/figure-html/cdf-absolutely-continuous-r-3.png "Figure 2: The CDF of the exponential distribution with {\lambda}= 1 (top) and its derivative (bottom). The CDF has a corner at time 0, the only time at which the derivative does not exist.")
> >
> > Figure 2: The [CDF](cumulative-distributions.llms.md#def-cdf) of the [exponential distribution](random-variables.llms.md#def-exponential) with ${\lambda}= 1$ (top) and its [derivative](https://morrison-lab.github.io/mds/calculus-derivatives.html#def-derivative) (bottom). The CDF has a corner at time 0, the only time at which the derivative does not exist.

> **NOTE:**
>
> **Example 5 (A histogram is the derivative of an absolutely continuous CDF)**
>
> In the Auto data of the [car model](probability-basics.llms.md#exm-random-experiment) example, each model has an acceleration time: the number of seconds that it takes to go from 0 to 60 miles per hour. Cut the times from 7 to 25 seconds into nine bins of 2 seconds. The code computes the share of models at or below each edge:
>
> ## Python
>
> Show code
>
> ``` python
> import numpy as np
> import pandas as pd
>
> auto = pd.read_csv("data/auto.csv")
> times = np.sort(auto["acceleration"])
> edges = np.arange(7, 26, 2)
> at_or_below = np.searchsorted(times, edges, side="right")
> edge_shares = at_or_below / times.size
> edge_shares.round(3).tolist()
> #> [0.0, 0.01, 0.046, 0.181, 0.459, 0.75, 0.906, 0.972, 0.99, 1.0]
> ```
>
> ## R
>
> Show code
>
> ``` downlit
> auto <- readr::read_csv("data/auto.csv", show_col_types = FALSE)
> edges <- seq(7, 25, by = 2)
> bin_share <- stats::ecdf(auto$acceleration)
> edge_shares <- bin_share(edges)
> round(edge_shares, 3)
> #>  [1] 0.000 0.010 0.046 0.181 0.459 0.750 0.906 0.972 0.990 1.000
> ```
>
> Join these shares by [line segments](https://morrison-lab.github.io/mds/algebra-convexity.html#def-line-segment), with 0 before the first edge and 1 after the last. The [result](https://morrison-lab.github.io/mcs/chapters/direct-proof.html#def-result) is the [CDF](cumulative-distributions.llms.md#def-cdf) $\mathbb{F}$ of a [random variable](random-variables.llms.md#def-random-variable) $T$.
>
> *The CDF is [absolutely continuous](#def-absolutely-continuous-function).* Its steepest segment covers the bin with the most models, 114 of the 392. The [slope](https://morrison-lab.github.io/mds/algebra-polynomials.html#def-slope) of that segment is the share of these models divided by the width of the bin:
>
> $${\lambda}= \frac{114}{2 \cdot 392} \tag{20}$$
>
> This slope is about 0.145. Over the [interval](https://morrison-lab.github.io/mcs/chapters/subsets.html#def-interval) from $s$ to a later time $t$, the change is at most ${\lambda}(t - s)$:
>
> $${\mathbb{F}\mathopen{}\left(t\right)\mathclose{}} - {\mathbb{F}\mathopen{}\left(s\right)\mathclose{}} \le {\lambda}(t - s) \tag{21}$$
>
> So the choice $\delta = \varepsilon/ {\lambda}$ of [Example 4](#exm-cdf-absolutely-continuous) works here too.
>
> *The [density](random-variables.llms.md#def-pdf) is a histogram.* Between two edges, the [derivative](https://morrison-lab.github.io/mds/calculus-derivatives.html#def-derivative) $\mathbb{F}'(t)$ is the slope of the segment: the share of models in the bin divided by its width of 2 seconds. At an edge where the slope changes, $\mathbb{F}$ has no derivative, and the density is 0 there by [Equation 10](#eq-cor-cdf-absolutely-continuous). [Figure 3](#fig-histogram-absolutely-continuous) shows $\mathbb{F}$ and its derivative.
>
> *A [probability](probability-basics.llms.md#def-probability).* [The CDF is the integral of its derivative](#thm-lebesgue-ftc). Up to 14 seconds, that integral covers three whole bins and half of the fourth:
>
> $$\begin{aligned}
> {\Pr\mathopen{}\left(T \le 14\right)\mathclose{}}
> &= \int_7^{14} \mathbb{F}'(t)\,dt
> && \text{(area)} \\
> &= \tfrac{71}{392}
> + \tfrac{1}{2} \cdot\tfrac{109}{392}
> && \text{(insert)} \\
> &\approx 0.32
> && \text{(add)}
> \end{aligned}
> \tag{22}$$
>
> In the data, the share of models at or below 14 seconds is 0.30. The two numbers differ because the segments spread the models of a bin evenly over it.
>
> *The data themselves.* Pick one of the models [at random](probability-basics.llms.md#def-random-choice). The CDF of its acceleration time jumps at each time in the data, like the jump in [Example 1](#exm-absolutely-continuous-function). So that CDF is not absolutely continuous.
>
> > **NOTE:**
> >
> > Code: plot the CDF and its derivative
> >
> > ``` python
> > import matplotlib.pyplot as plt
> >
> > bin_heights = np.diff(edge_shares) / 2
> > fig, (top, bottom) = plt.subplots(
> >     2,
> >     1,
> >     figsize=(5, 4.5),
> >     sharex=True,
> >     layout="constrained",
> > )
> > line = top.plot(edges, edge_shares, "o-", color="#0072B2", markersize=4)
> > label = top.set_ylabel("CDF, F(t)")
> > bars = bottom.bar(
> >     edges[:-1],
> >     bin_heights,
> >     width=2,
> >     align="edge",
> >     color="#9ECAE1",
> >     edgecolor="#0072B2",
> > )
> > label = bottom.set_ylabel("derivative, F'(t)")
> > label = bottom.set_xlabel("acceleration time, t (seconds)")
> > plt.show()
> > ```
> >
> > Code: plot the CDF and its derivative
> >
> > ``` downlit
> > time_label <- "acceleration time, t (seconds)"
> > panel_names <- c("CDF, F(t)", "derivative, F'(t)")
> > cdf_points <- tibble::tibble(
> >   time = edges,
> >   value = edge_shares,
> >   panel = panel_names[1]
> > )
> > bin_shares <- diff(edge_shares)
> > left_edges <- head(edges, -1)
> > bars <- tibble::tibble(
> >   left = left_edges,
> >   height = bin_shares / 2,
> >   panel = panel_names[2]
> > )
> >
> > ggplot2::ggplot() +
> >   ggplot2::geom_rect(
> >     data = bars,
> >     ggplot2::aes(
> >       xmin = left,
> >       xmax = left + 2,
> >       ymin = 0,
> >       ymax = height
> >     ),
> >     fill = "#9ECAE1",
> >     colour = "#0072B2"
> >   ) +
> >   ggplot2::geom_line(
> >     data = cdf_points,
> >     ggplot2::aes(
> >       x = time,
> >       y = value
> >     ),
> >     colour = "#0072B2"
> >   ) +
> >   ggplot2::geom_point(
> >     data = cdf_points,
> >     ggplot2::aes(
> >       x = time,
> >       y = value
> >     ),
> >     colour = "#0072B2"
> >   ) +
> >   ggplot2::facet_wrap(
> >     ggplot2::vars(panel),
> >     ncol = 1,
> >     scales = "free_y",
> >     strip.position = "left"
> >   ) +
> >   ggplot2::xlab(time_label) +
> >   ggplot2::ylab(NULL) +
> >   ggplot2::theme_minimal() +
> >   ggplot2::theme(strip.placement = "outside")
> > ```
> >
> > ## Python
> >
> > [![Two graphs against time from 7 to 25 seconds, one above the other. The upper one is a CDF made of nine line segments that rise from 0 to 1, with a dot at each edge. The lower one is a histogram with nine bars. Its bars rise to a peak of about 0.15 between 15 and 17 seconds, where the CDF is steepest, and then fall.](absolute-continuity_files/figure-html/histogram-absolutely-continuous-py-1.png)](absolute-continuity_files/figure-html/histogram-absolutely-continuous-py-1.png "Figure 3: The CDF that joins the shares of models at the edges (top), and its derivative, a histogram of the acceleration times (bottom).")
> >
> > ## R
> >
> > [![Two graphs against time from 7 to 25 seconds, one above the other. The upper one is a CDF made of nine line segments that rise from 0 to 1, with a dot at each edge. The lower one is a histogram with nine bars. Its bars rise to a peak of about 0.15 between 15 and 17 seconds, where the CDF is steepest, and then fall.](absolute-continuity_files/figure-html/histogram-absolutely-continuous-r-3.png)](absolute-continuity_files/figure-html/histogram-absolutely-continuous-r-3.png "Figure 3: The CDF that joins the shares of models at the edges (top), and its derivative, a histogram of the acceleration times (bottom).")
> >
> > Figure 3: The [CDF](cumulative-distributions.llms.md#def-cdf) that joins the shares of models at the edges (top), and its [derivative](https://morrison-lab.github.io/mds/calculus-derivatives.html#def-derivative), a histogram of the acceleration times (bottom).

# Definitions on this page

- [Definition 1 (Absolutely continuous function)](#def-absolutely-continuous-function)

# References

\[1\]

P. Billingsley, *Probability and measure*, 3rd ed. in Wiley series in probability and mathematical statistics. New York: Wiley, 1995.

\[2\]

Wikipedia contributors, “Absolute continuity — Wikipedia, the free encyclopedia.” 2026. Available: <https://en.wikipedia.org/wiki/Absolute_continuity>

\[3\]

K. B. Athreya and S. N. Lahiri, *Measure theory and probability theory*. in Springer texts in statistics. New York: Springer, 2006. doi: [10.1007/978-0-387-35434-7](https://doi.org/10.1007/978-0-387-35434-7).

\[4\]

Wikipedia contributors, “Cantor function — Wikipedia, the free encyclopedia.” 2026. Available: <https://en.wikipedia.org/wiki/Cantor_function>

Back to top
