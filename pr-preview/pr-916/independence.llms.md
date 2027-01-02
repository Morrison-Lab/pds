# Independence

Code

- [Show All Code](javascript:void(0))

- [Hide All Code](javascript:void(0))

- 

  ------------------------------------------------------------------------

- [View Source](javascript:void(0))

Published

Last modified: 2027-01-02 06:52:12 (PST)

# 1 Independent random variables

> **NOTE:**
>
> **Definition 1 (Statistical independence)** [Random variables](random-variables.llms.md#def-random-variable) $X_1, \ldots, X_n$ are **statistically independent** [\[1\]](#ref-wikipedia_independence_probability_theory) if, [for all](https://morrison-lab.github.io/mcs/chapters/predicates-quantifiers.html#def-universal-quantifier) [sets](https://morrison-lab.github.io/mcs/chapters/sets.html#def-set) of [real numbers](https://morrison-lab.github.io/mcs/chapters/sets.html#def-real-numbers) $A_1, \ldots, A_n$, the [probability](probability-basics.llms.md#def-probability) that every $X_i$ falls in its set is the product of the individual probabilities:
>
> $$\Pr(X_1 \in A_1, \ldots, X_n \in A_n) = \prod_{i=1}^n{\Pr(X_i \in A_i)}$$

> **NOTE:**
>
> *Remark*. We write $X \perp\!\!\!\perp Y$ for “$X$ and $Y$ are [independent](#def-indpt)”. The symbol $\perp\!\!\!\perp$ is essentially $\prod$ upside-down, which can remind you of the [definition](https://morrison-lab.github.io/mcs/chapters/direct-proof.html#def-definition).

> **NOTE:**
>
> **Theorem 1 (Independence of discrete random variables: the joint PMF factors)**
>
> [Discrete random variables](random-variables.llms.md#def-discrete-rv) $X_1, \ldots, X_n$ are [statistically independent](#def-indpt) [if and only if](https://morrison-lab.github.io/mcs/chapters/propositional-logic.html#def-iff) their [joint PMF](joint-conditional.llms.md#def-joint-pmf) factors into the product of their [PMFs](random-variables.llms.md#def-pmf): [for all](https://morrison-lab.github.io/mcs/chapters/predicates-quantifiers.html#def-universal-quantifier) [real numbers](https://morrison-lab.github.io/mcs/chapters/sets.html#def-real-numbers) $x_1, \ldots, x_n$,
>
> $$\mathbb{P}(X_1=x_1, \ldots, X_n = x_n) = \prod_{i=1}^n{\mathbb{P}(X_i=x_i)}$$

> **NOTE:**
>
> *Proof*. **Only if.** Take $A_i = {\mathopen{}\left\{x_i\right\}\mathclose{}}$ for each $i$ in [Definition 1](#def-indpt).
>
> **If.** Let $A_1, \ldots, A_n$ be [sets](https://morrison-lab.github.io/mcs/chapters/sets.html#def-set) of [real numbers](https://morrison-lab.github.io/mcs/chapters/sets.html#def-real-numbers), and let $C$ be the set of [tuples](https://morrison-lab.github.io/mcs/chapters/cartesian-products.html#def-tuple) $(x_1, \ldots, x_n)$ with each $x_i \in A_i \cap \mathcal{R}(X_i)$. Each [range](random-variables.llms.md#def-range) $\mathcal{R}(X_i)$ is [countable](https://morrison-lab.github.io/mcs/chapters/cardinality.html#def-countable-set), so $C$ is countable. Each $X_i$ takes its values in $\mathcal{R}(X_i)$, so the [event](probability-basics.llms.md#def-event) ${\mathopen{}\left\{X_1 \in A_1, \ldots, X_n \in A_n\right\}\mathclose{}}$ is the [disjoint](https://morrison-lab.github.io/mcs/chapters/set-operations.html#def-disjoint-sets) [union](https://morrison-lab.github.io/mcs/chapters/set-operations.html#def-union) of the events ${\mathopen{}\left\{X_1=x_1, \ldots, X_n = x_n\right\}\mathclose{}}$ over $(x_1, \ldots, x_n) \in C$. The first and last equalities use [countable additivity](https://morrison-lab.github.io/mds/measures-additivity.html#def-countable-additivity) over disjoint events. The third holds because a [sum](https://morrison-lab.github.io/mds/algebra-polynomials.html#def-infinite-sum) of non-negative products over the product set $C$ factors:
>
> $$\begin{aligned}
> &\Pr(X_1 \in A_1, \ldots, X_n \in A_n) \\
> &= \sum_{(x_1, \ldots, x_n) \in C} \mathbb{P}(X_1=x_1, \ldots, X_n = x_n)
> && \text{(countable additivity)} \\
> &= \sum_{(x_1, \ldots, x_n) \in C} \prod_{i=1}^n{\mathbb{P}(X_i = x_i)}
> && \text{(the joint PMF factors)} \\
> &= \prod_{i=1}^n{\sum_{x_i \in A_i \cap \mathcal{R}(X_i)} \mathbb{P}(X_i = x_i)}
> && \text{(factor the sum)} \\
> &= \prod_{i=1}^n{\Pr(X_i \in A_i)}
> && \text{(countable additivity)}
> \end{aligned}
> \tag{1}$$

> **NOTE:**
>
> **Example 1 (Two fair coin flips)**
>
> Flip two fair coins, and let $X_1$ and $X_2$ indicate heads on the first and second flip. Each of the four [outcomes](probability-basics.llms.md#def-experiment-outcome) has [probability](probability-basics.llms.md#def-probability) $1/4$, so for example:
>
> $$\begin{aligned}
> \mathbb{P}(X_1 = 1, X_2 = 1)
> &= \tfrac{1}{4} \\
> &= \tfrac{1}{2} \cdot\tfrac{1}{2} \\
> &= \mathbb{P}(X_1 = 1)\,\mathbb{P}(X_2 = 1)
> \end{aligned}$$
>
> and the same factorization holds for the other three [pairs](https://morrison-lab.github.io/mcs/chapters/cartesian-products.html#def-ordered-pair) of values, so $X_1 \perp\!\!\!\perp X_2$ by [Theorem 1](#thm-indpt-pmf). In contrast, $X_1$ and the total number of heads, $X_1 + X_2$, are not [independent](#def-indpt): $\mathbb{P}(X_1 = 0, X_1 + X_2 = 2) = 0$, but
>
> $$\begin{aligned}
> \mathbb{P}(X_1 = 0)\,\mathbb{P}(X_1 + X_2 = 2) &= \tfrac{1}{2} \cdot\tfrac{1}{4} \\
> &= \tfrac{1}{8}.
> \end{aligned}$$

> **NOTE:**
>
> **Example 2 (Origin and cylinder count in the Auto data)** In the Auto data of [the random experiment](probability-basics.llms.md#exm-random-experiment), pick a car model [at random](probability-basics.llms.md#def-random-choice), and let $X_1$ indicate that it is American (`origin == 1` in the data) and $X_2$ indicate that it has four cylinders. By [Theorem 1](#thm-indpt-pmf), $X_1 \perp\!\!\!\perp X_2$ [if and only if](https://morrison-lab.github.io/mcs/chapters/propositional-logic.html#def-iff) the [joint PMF](joint-conditional.llms.md#def-joint-pmf) factors: $\mathbb{P}(X_1 = x_1, X_2 = x_2) = \mathbb{P}(X_1 = x_1)\,\mathbb{P}(X_2 = x_2)$ for every [pair](https://morrison-lab.github.io/mcs/chapters/cartesian-products.html#def-ordered-pair) of values $(x_1, x_2)$. Here are the two sides of that equation for the pair of values $(1, 1)$, with the factors on the right being [marginal](joint-conditional.llms.md#def-marginal) [PMFs](random-variables.llms.md#def-pmf):
>
> Show code
>
> ``` downlit
> auto <- readr::read_csv("data/auto.csv", show_col_types = FALSE)
> is_american <- auto$origin == 1
> has_four <- auto$cylinders == 4
> p_joint <- mean(is_american & has_four)
> p_american <- mean(is_american)
> p_four <- mean(has_four)
> c(left_side = p_joint, right_side = p_american * p_four)
> #>  left_side right_side 
> #>  0.1760204  0.3172832
> ```
>
> The left side, the [probability](probability-basics.llms.md#def-probability) of an American car with four cylinders, is 0.176, but the right side is 0.317. The factorization fails at $(1, 1)$, so $X_1$ and $X_2$ are not [independent](#def-indpt): learning that a car is American changes the probability that it has four cylinders ([Figure 1](#fig-indpt-auto)).
>
> Show code
>
> ``` downlit
> by_origin <- auto |>
>   dplyr::mutate(american = origin == 1, four = cylinders == 4) |>
>   dplyr::summarise(fraction_four = mean(four), .by = american)
> indpt_plot <- by_origin |>
>   ggplot2::ggplot() +
>   ggplot2::aes(x = american, y = fraction_four) +
>   ggplot2::geom_col(fill = "#1f77b4") +
>   ggplot2::geom_hline(yintercept = p_four, linetype = "dashed") +
>   ggplot2::labs(x = "American", y = "Fraction with four cylinders")
> qnp::interactive_plot(plot = indpt_plot, alt = fig_alt_indpt)
> ```
>
> > **NOTE:**
> >
> > Figure 1: The fraction of car models with four cylinders, among American and non-American cars. The dashed line is the fraction among all cars, which both bars would match if $X_1$ and $X_2$ were independent.

> **NOTE:**
>
> **Theorem 2 (Independence with densities: the joint density factors)**
>
> **[Continuous](random-variables.llms.md#def-continuous-rv) case.** [Continuous random variables](random-variables.llms.md#def-continuous-rv) $X$ and $Y$ with [densities](random-variables.llms.md#def-pdf) $\mathbb{p}(X = x)$ and $\mathbb{p}(Y = y)$ are [statistically independent](#def-indpt) [if and only if](https://morrison-lab.github.io/mcs/chapters/propositional-logic.html#def-iff) the product of their densities is a [joint density](joint-conditional.llms.md#def-joint-pdf) of $X$ and $Y$:
>
> $$\begin{aligned}
> &\mathopen{}\left(X \perp\!\!\!\perp Y\right)\mathclose{} \\
> &\iff \mathopen{}\left(\mathbb{p}(X = x)\,\mathbb{p}(Y = y) \text{ is a joint density of } X \text{ and } Y\right)\mathclose{}
> \end{aligned}
> \tag{2}$$
>
> **Mixed case.** A [discrete random variable](random-variables.llms.md#def-discrete-rv) $X$ and a continuous random variable $Y$ with density $\mathbb{p}(Y = y)$ are statistically independent if and only if the product of the [PMF](random-variables.llms.md#def-pmf) of $X$ and the density of $Y$ is a [joint density-mass function](joint-conditional.llms.md#def-joint-density-mass) of $X$ and $Y$:
>
> $$\begin{aligned}
> &\mathopen{}\left(X \perp\!\!\!\perp Y\right)\mathclose{} \\
> &\iff \mathopen{}\left(\mathbb{P}(X = x)\,\mathbb{p}(Y = y) \text{ is a joint density-mass function of } X \text{ and } Y\right)\mathclose{}
> \end{aligned}
> \tag{3}$$

> **NOTE:**
>
> *Remark*. The [proof](https://morrison-lab.github.io/mcs/chapters/direct-proof.html#def-proof) is beyond these notes’ scope: it needs [measure](https://morrison-lab.github.io/mds/measures-measure-spaces.html#def-measure) theory that the notes do not develop, to extend a [density](random-variables.llms.md#def-pdf)’s [integrals](https://morrison-lab.github.io/mds/measures-integrals.html#def-integral) from [intervals](https://morrison-lab.github.io/mcs/chapters/subsets.html#def-interval) to general [sets](https://morrison-lab.github.io/mcs/chapters/sets.html#def-set) and to exchange the order of [integration](https://morrison-lab.github.io/mds/measures-integrals.html#def-integral) [\[2\]](#ref-CaseBerg01), [\[3\]](#ref-billingsley1995probability). The [continuous](random-variables.llms.md#def-continuous-rv) case extends to $n$ [random variables](random-variables.llms.md#def-random-variable) with a [joint density](joint-conditional.llms.md#def-joint-pdf) of all $n$. [Theorem 2](#thm-indpt-density) says “a joint density” rather than “the joint density” because a density is not unique: changing it on a set of zero area (zero length, in the mixed case) changes none of its integrals.

> **NOTE:**
>
> **Example 3 (The PMF form fails for continuous random variables)**
>
> The factorization in [Theorem 1](#thm-indpt-pmf) does not work as a [definition of independence](#def-indpt) for [continuous random variables](random-variables.llms.md#def-continuous-rv): there, both sides are $0$ at every point, so it would call every [pair](https://morrison-lab.github.io/mcs/chapters/cartesian-products.html#def-ordered-pair) of continuous random variables [independent](#def-indpt). For instance, let $X \sim \text{Uniform}(0, 1)$ ([uniform distribution](random-variables.llms.md#def-uniform)), whose [density](random-variables.llms.md#def-pdf) is $1$ on $[0, 1]$, and let $Y = X$. [For all](https://morrison-lab.github.io/mcs/chapters/predicates-quantifiers.html#def-universal-quantifier) [real numbers](https://morrison-lab.github.io/mcs/chapters/sets.html#def-real-numbers) $x$ and $y$, the [event](probability-basics.llms.md#def-event) ${\mathopen{}\left\{X = x,\, Y = y\right\}\mathclose{}}$ is ${\mathopen{}\left\{X = x\right\}\mathclose{}}$ if $y = x$ and empty otherwise, so it has [probability](probability-basics.llms.md#def-probability) $0$, because $\Pr(X = x) = 0$ for the [continuous](random-variables.llms.md#def-continuous-rv) $X$. Likewise
>
> $$\begin{aligned}
> \Pr(X = x)\,\Pr(Y = y) &= 0 \cdot 0 \\
> &= 0,
> \end{aligned}
> \tag{4}$$
>
> so the [PMF](random-variables.llms.md#def-pmf) form holds. But $X$ and $Y$ are not independent:
>
> $$\begin{aligned}
> \Pr(X \in [0, \tfrac{1}{2}],\, Y \in [0, \tfrac{1}{2}])
> &= \Pr(X \in [0, \tfrac{1}{2}])
> && \text{(} Y = X \text{)} \\
> &= \int_0^{1/2} 1\,dx
> && \text{(the density of } X \text{ is } 1 \text{ on } [0, 1] \text{)} \\
> &= \tfrac{1}{2}
> && \text{(integrate)}
> \end{aligned}
> \tag{5}$$
>
> while
>
> $$\begin{aligned}
> \Pr(X \in [0, \tfrac{1}{2}])\,\Pr(Y \in [0, \tfrac{1}{2}]) &= \tfrac{1}{2} \cdot\tfrac{1}{2} \\
> &= \tfrac{1}{4}.
> \end{aligned}
> \tag{6}$$

# 2 Associated random variables

> **NOTE:**
>
> **Definition 2 (Statistical association, association)**
>
> Two [random variables](random-variables.llms.md#def-random-variable) $X$ and $Y$ have a **statistical association**, or **association** for short, if they are not [independent](#def-indpt) [\[4, Sec. 1.5\]](#ref-hernan2020causal) [\[5\]](#ref-wikipedia_correlation), [\[6\]](#ref-wiktionary_association). That is, [there are](https://morrison-lab.github.io/mcs/chapters/predicates-quantifiers.html#def-existential-quantifier) [sets](https://morrison-lab.github.io/mcs/chapters/sets.html#def-set) $A$ and $B$ of [real numbers](https://morrison-lab.github.io/mcs/chapters/sets.html#def-real-numbers) with
>
> $${\Pr\mathopen{}\left(X \in A, Y \in B\right)\mathclose{}} \ne {\Pr\mathopen{}\left(X \in A\right)\mathclose{}} \cdot{\Pr\mathopen{}\left(Y \in B\right)\mathclose{}}. \tag{7}$$

> **NOTE:**
>
> **Example 4 (Weight and mileage in the Auto data)**
>
> Pick a car model [at random](probability-basics.llms.md#def-random-choice) from the Auto data of the [random experiment](probability-basics.llms.md#exm-random-experiment), and let $X$ be its weight in pounds and $Y$ its miles per gallon. Take the [set](https://morrison-lab.github.io/mcs/chapters/sets.html#def-set) of weights above $3000$ and the set of mileages above $25$. The two sides of [Equation 7](#eq-def-association) are
>
> Show code
>
> ``` downlit
> auto <- readr::read_csv(
>   "data/auto.csv",
>   show_col_types = FALSE
> )
> is_heavy <- auto$weight > 3000
> is_thrifty <- auto$mpg > 25
> p_both <- mean(is_heavy & is_thrifty)
> p_product <- mean(is_heavy) * mean(is_thrifty)
> c(
>   left_side = p_both,
>   right_side = p_product
> )
> #>  left_side right_side 
> #> 0.01785714 0.16953873
> ```
>
> The left side is smaller than the right side, so weight and mileage have an [association](#def-association). [Figure 2](#fig-association-weight-mpg) shows it: few car models are both heavy and thrifty.
>
> > **NOTE:**
> >
> > Show code
> >
> > ``` downlit
> > attr(auto$weight, "label") <- "Weight (pounds)"
> > attr(auto$mpg, "label") <- "Miles per gallon"
> > auto |>
> >   ggplot2::ggplot() +
> >   ggplot2::aes(
> >     x = weight,
> >     y = mpg
> >   ) +
> >   ggplot2::geom_point(alpha = 0.5) +
> >   ggplot2::geom_vline(
> >     xintercept = 3000,
> >     linetype = "dashed"
> >   ) +
> >   ggplot2::geom_hline(
> >     yintercept = 25,
> >     linetype = "dashed"
> >   ) +
> >   ggplot2::theme_bw()
> > ```
> >
> > [![Scatterplot of miles per gallon against weight for the car models in the Auto data. Mileage falls as weight rises. Dashed lines at 3000 pounds and 25 miles per gallon cut the plot into four parts, and the upper right part is almost empty.](independence_files/figure-html/association-weight-mpg-1.png)](independence_files/figure-html/association-weight-mpg-1.png "Figure 2: Weight and mileage of the car models in the Auto data. The dashed lines mark 3000 pounds and 25 miles per gallon.")
> >
> > Figure 2: Weight and mileage of the car models in the Auto data. The dashed [lines](https://morrison-lab.github.io/lads/linear-algebra-affine-maps.html#def-hyperplane) mark $3000$ pounds and $25$ miles per gallon.

> **NOTE:**
>
> *Remark 1* (An association is not a causal effect). An [association](#def-association) compares different car models, or different people, as they are. It does not say what would happen to one of them if we changed it [\[4, Sec. 1.5\]](#ref-hernan2020causal). In [Example 4](#exm-association-weight-mpg), the heavy car models also have larger engines: their [mean](https://morrison-lab.github.io/lads/linear-algebra-vectors.html#def-mean) engine size is 297 cubic inches, against 118 for the others. So the figure alone does not say what the mileage of one car would be if we made it heavier. Asked about one person, that is the question of the [individual causal effect](https://morrison-lab.github.io/win/chapters/01-introduction.html#def-individual-causal-effect).

# 3 Functions and groups of independent random variables

> **NOTE:**
>
> **Exercise 1 (An even first roll and a high second roll)** Roll two fair dice, and let $X_1$ and $X_2$ be the two rolls, which are [independent](#def-indpt). Let $Y_1$ indicate that $X_1$ is even, and let $Y_2$ indicate that $X_2$ is at least $5$.
>
> Are $Y_1$ and $Y_2$ independent?

> **NOTE:**
>
> *Solution 1*. Yes, $Y_1$ and $Y_2$ are [independent](#def-indpt). Each value of $Y_1$ corresponds to a [set](https://morrison-lab.github.io/mcs/chapters/sets.html#def-set) of values of $X_1$, and each value of $Y_2$ corresponds to a set of values of $X_2$. Take the first roll even and the second at least $5$:
>
> $$\begin{aligned}
> &\mathbb{P}(Y_1 = 1, Y_2 = 1) \\
> &= \Pr(X_1 \in {\mathopen{}\left\{2, 4, 6\right\}\mathclose{}}, X_2 \in {\mathopen{}\left\{5, 6\right\}\mathclose{}})
> && \text{(definitions)} \\
> &= \Pr(X_1 \in {\mathopen{}\left\{2, 4, 6\right\}\mathclose{}})\,\Pr(X_2 \in {\mathopen{}\left\{5, 6\right\}\mathclose{}})
> && \text{(} X_1 \perp\!\!\!\perp X_2 \text{)} \\
> &= \mathbb{P}(Y_1 = 1)\,\mathbb{P}(Y_2 = 1)
> && \text{(definitions)} \\
> &= \tfrac{1}{2} \cdot\tfrac{1}{3}
> && \text{(3 of 6 rolls, 2 of 6 rolls)} \\
> &= \tfrac{1}{6}
> && \text{(multiply)}
> \end{aligned}
> \tag{8}$$
>
> This [event](probability-basics.llms.md#def-event) holds $6$ of the $36$ [pairs](https://morrison-lab.github.io/mcs/chapters/cartesian-products.html#def-ordered-pair) of rolls ([Figure 3](#fig-indpt-functions)). The first three equalities hold for the other three pairs of values too, with the set ${\mathopen{}\left\{1, 3, 5\right\}\mathclose{}}$ for $Y_1 = 0$ and the set ${\mathopen{}\left\{1, 2, 3, 4\right\}\mathclose{}}$ for $Y_2 = 0$. So the [joint PMF](joint-conditional.llms.md#def-joint-pmf) factors at every pair of values, and $Y_1 \perp\!\!\!\perp Y_2$ by [Theorem 1](#thm-indpt-pmf).
>
> > **NOTE:**
> >
> > Show code
> >
> > ``` python
> > import matplotlib.pyplot as plt
> > import numpy as np
> >
> > faces_if = np.arange(1, 7)
> > first_if, second_if = np.meshgrid(faces_if, faces_if)
> > both_if = (first_if % 2 == 0) & (second_if >= 5)
> > fig, ax = plt.subplots(figsize=(4.5, 4), layout="constrained")
> > ax.plot(first_if[both_if], second_if[both_if], "s", color="#D55E00",
> >         markersize=10, label="both indicators are 1")
> > ax.plot(first_if[~both_if], second_if[~both_if], "o", color="grey",
> >         fillstyle="none", markersize=8, label="other pairs")
> > ax.set_xlabel("first roll")
> > ax.set_ylabel("second roll")
> > fig.legend(loc="outside lower center", ncol=2)
> > plt.show()
> > ```
> >
> > Show code
> >
> > ``` downlit
> > dice_pairs_if <- tidyr::expand_grid(first = 1:6, second = 1:6)
> > dice_pairs_if <- dplyr::mutate(
> >   dice_pairs_if,
> >   both = first %% 2 == 0 & second >= 5,
> >   event = dplyr::if_else(both, "both indicators are 1", "other pairs"),
> >   first = factor(first),
> >   second = factor(second)
> > )
> > dice_pairs_if <- dplyr::rename(
> >   dice_pairs_if,
> >   `first roll` = first, `second roll` = second
> > )
> > dice_colours_if <- c(
> >   "both indicators are 1" = "#D55E00",
> >   "other pairs" = "grey40"
> > )
> > dice_shapes_if <- c("both indicators are 1" = 15, "other pairs" = 1)
> > dice_pairs_if |>
> >   ggplot2::ggplot() +
> >   ggplot2::aes(
> >     x = `first roll`, y = `second roll`,
> >     colour = event, shape = event
> >   ) +
> >   ggplot2::geom_point(size = 4) +
> >   ggplot2::scale_colour_manual(values = dice_colours_if) +
> >   ggplot2::scale_shape_manual(values = dice_shapes_if) +
> >   ggplot2::labs(colour = NULL, shape = NULL) +
> >   ggplot2::theme(legend.position = "bottom")
> > ```
> >
> > ## Python
> >
> > [![A six by six grid of the pairs of rolls, with the first roll on the horizontal axis and the second roll on the vertical axis. The six pairs with a first roll of 2, 4 or 6 and a second roll of 5 or 6 are filled vermilion squares. The other thirty pairs are open gray circles.](independence_files/figure-html/indpt-functions-py-1.png)](independence_files/figure-html/indpt-functions-py-1.png "Figure 3: The pairs of rolls of two fair dice. The vermilion marks are the pairs with an even first roll and a second roll of at least 5: every one of the 3 even first rolls goes with every one of the 2 high second rolls.")
> >
> > ## R
> >
> > [![A six by six grid of the pairs of rolls, with the first roll on the horizontal axis and the second roll on the vertical axis. The six pairs with a first roll of 2, 4 or 6 and a second roll of 5 or 6 are filled vermilion squares. The other thirty pairs are open gray circles.](independence_files/figure-html/indpt-functions-r-3.png)](independence_files/figure-html/indpt-functions-r-3.png "Figure 3: The pairs of rolls of two fair dice. The vermilion marks are the pairs with an even first roll and a second roll of at least 5: every one of the 3 even first rolls goes with every one of the 2 high second rolls.")
> >
> > Figure 3: The [pairs](https://morrison-lab.github.io/mcs/chapters/cartesian-products.html#def-ordered-pair) of rolls of two fair dice. The vermilion marks are the pairs with an even first roll and a second roll of at least $5$: every one of the $3$ even first rolls goes with every one of the $2$ high second rolls.

> **NOTE:**
>
> **Theorem 3 (Functions of separate independent random variables are independent)** Let $X_1, \ldots, X_n$ be [independent](#def-indpt) [random variables](random-variables.llms.md#def-random-variable), and let $g_1, \ldots, g_n$ be [functions](https://morrison-lab.github.io/mcs/chapters/functions.html#def-function) from $\mathbb{R}$ to $\mathbb{R}$. Then the random variables $g_1(X_1), \ldots, g_{n}(X_{n})$ are independent: [for all](https://morrison-lab.github.io/mcs/chapters/predicates-quantifiers.html#def-universal-quantifier) [sets](https://morrison-lab.github.io/mcs/chapters/sets.html#def-set) of [real numbers](https://morrison-lab.github.io/mcs/chapters/sets.html#def-real-numbers) $A_1, \ldots, A_n$,
>
> $$\Pr(g_1(X_1) \in A_1, \ldots, g_{n}(X_{n}) \in A_{n}) = \prod_{i=1}^n{\Pr(g_{i}(X_{i}) \in A_{i})}
> \tag{9}$$

> **NOTE:**
>
> *Proof*. For each $i$, $g_{i}(X_{i})$ is in $A_{i}$ [exactly when](https://morrison-lab.github.io/mcs/chapters/propositional-logic.html#def-iff) $X_{i}$ is in the [preimage](https://morrison-lab.github.io/mcs/chapters/functions.html#def-preimage) ${{g_{i}}^{-1}\mathopen{}\left(A_{i}\right)\mathclose{}}$, the [set](https://morrison-lab.github.io/mcs/chapters/sets.html#def-set) of numbers that $g_{i}$ sends into $A_{i}$. Apply [Definition 1](#def-indpt) to the sets ${{g_1}^{-1}\mathopen{}\left(A_1\right)\mathclose{}}, \ldots, {{g_{n}}^{-1}\mathopen{}\left(A_{n}\right)\mathclose{}}$:
>
> $$\begin{aligned}
> &\Pr(g_1(X_1) \in A_1, \ldots, g_{n}(X_{n}) \in A_{n}) \\
> &= \Pr(X_1 \in {{g_1}^{-1}\mathopen{}\left(A_1\right)\mathclose{}}, \ldots, X_{n} \in {{g_{n}}^{-1}\mathopen{}\left(A_{n}\right)\mathclose{}})
> && \text{(definition of a preimage)} \\
> &= \prod_{i=1}^n{\Pr(X_{i} \in {{g_{i}}^{-1}\mathopen{}\left(A_{i}\right)\mathclose{}})}
> && \text{(independence)} \\
> &= \prod_{i=1}^n{\Pr(g_{i}(X_{i}) \in A_{i})}
> && \text{(definition of a preimage)}
> \end{aligned}
> \tag{10}$$

> **NOTE:**
>
> **Example 5 (Fuel use of two randomly chosen cars)** Pick two car models from the Auto data of [the random experiment](probability-basics.llms.md#exm-random-experiment), each [at random](probability-basics.llms.md#def-random-choice) from all the models, so that the two picks are [independent](#def-indpt). Let $X_1$ and $X_2$ be their fuel economies in miles per gallon. Their fuel use, in gallons per 100 miles, is $100 / X_1$ and $100 / X_2$.
>
> Each is a [function](https://morrison-lab.github.io/mcs/chapters/functions.html#def-function) of one pick only, so $100 / X_1 \perp\!\!\!\perp 100 / X_2$ by [Theorem 3](#thm-indpt-functions). That [theorem](https://morrison-lab.github.io/mcs/chapters/direct-proof.html#def-theorem) says nothing about two quantities computed from the same pick: $X_1$ and $100 / X_1$ are not independent, because the first determines the second.

> **NOTE:**
>
> **Exercise 2 (Heads in the first two flips and heads in the last two)** Flip four fair coins [independently](#def-indpt), and let $X_1$, $X_2$, $X_3$, and $X_4$ indicate heads. Let $Y_1 = X_1 + X_2$ and $Y_2 = X_3 + X_4$.
>
> Does $\mathbb{P}(Y_1 = 1, Y_2 = 2)$ equal $\mathbb{P}(Y_1 = 1)\,\mathbb{P}(Y_2 = 2)$?

> **NOTE:**
>
> *Solution 2*. Yes, both are $1/8$.
>
> The [event](probability-basics.llms.md#def-event) ${\mathopen{}\left\{Y_1 = 1, Y_2 = 2\right\}\mathclose{}}$ contains two of the $16$ equally likely [sequences](https://morrison-lab.github.io/mcs/chapters/functions.html#def-sequence) of flips: heads, tails, heads, heads, and tails, heads, heads, heads. So $\mathbb{P}(Y_1 = 1, Y_2 = 2) = 2/16 = 1/8$.
>
> For the first two flips, $2$ of $4$ equally likely [pairs](https://morrison-lab.github.io/mcs/chapters/cartesian-products.html#def-ordered-pair) have one head, so $\mathbb{P}(Y_1 = 1) = 1/2$. For the last two flips, $1$ of $4$ equally likely pairs has two heads, so $\mathbb{P}(Y_2 = 2) = 1/4$. Together, $\mathbb{P}(Y_1 = 1)\,\mathbb{P}(Y_2 = 2) = \tfrac{1}{2} \cdot\tfrac{1}{4} = \tfrac{1}{8}$, the same as the [joint PMF](joint-conditional.llms.md#def-joint-pmf) at $(1, 2)$.
>
> Each of the $2$ [pairs](https://morrison-lab.github.io/mcs/chapters/cartesian-products.html#def-ordered-pair) with $Y_1 = 1$ goes with the $1$ pair with $Y_2 = 2$, so the count for the event is $2 \cdot 1$.

> **NOTE:**
>
> **Theorem 4 (Functions of separate groups of independent random variables are independent)** Let $X_1, \ldots, X_n$ be [independent](#def-indpt) [discrete random variables](random-variables.llms.md#def-discrete-rv), and split them into a first group $X_1, \ldots, X_{m}$ and a second group $X_{m+1}, \ldots, X_{n}$, each with at least one variable. Let $g_1$ be a [function](https://morrison-lab.github.io/mcs/chapters/functions.html#def-function) from $\mathbb{R}^{m}$ to $\mathbb{R}$, let $g_2$ be a function from $\mathbb{R}^{n-m}$ to $\mathbb{R}$, and let
>
> $$\begin{aligned}
> Y_1 &\stackrel{\text{def}}{=}g_1(X_1, \ldots, X_{m}) \\
> Y_2 &\stackrel{\text{def}}{=}g_2(X_{m+1}, \ldots, X_{n})
> \end{aligned}
> \tag{11}$$
>
> Then $Y_1$ and $Y_2$ are independent: [for all](https://morrison-lab.github.io/mcs/chapters/predicates-quantifiers.html#def-universal-quantifier) [real numbers](https://morrison-lab.github.io/mcs/chapters/sets.html#def-real-numbers) $y_1$ and $y_2$,
>
> $$\mathbb{P}(Y_1 = y_1, Y_2 = y_2) = \mathbb{P}(Y_1 = y_1)\,\mathbb{P}(Y_2 = y_2)
> \tag{12}$$

> **NOTE:**
>
> *Proof*. **Each group is [independent](#def-indpt) on its own.** Let $A_1, \ldots, A_n$ be [sets](https://morrison-lab.github.io/mcs/chapters/sets.html#def-set) of [real numbers](https://morrison-lab.github.io/mcs/chapters/sets.html#def-real-numbers), with $A_{i} = \mathbb{R}$ for every $i> m$. Then $\Pr(X_{i} \in A_{i}) = 1$ for every $i> m$, so [Definition 1](#def-indpt) gives
>
> $$\Pr(X_1 \in A_1, \ldots, X_{m} \in A_{m}) = \prod_{i=1}^{m} \Pr(X_{i} \in A_{i})
> \tag{13}$$
>
> So $X_1, \ldots, X_{m}$ are independent, and the same reasoning with $A_{i} = \mathbb{R}$ for every $i\le m$ shows that $X_{m+1}, \ldots, X_{n}$ are independent.
>
> **The [joint PMF](joint-conditional.llms.md#def-joint-pmf) factors.** Let $C_1$ hold the possible values of the first group that give $Y_1 = y_1$, and let $C_2$ hold the possible values of the second group that give $Y_2 = y_2$:
>
> $$\begin{aligned}
> C_1 &\stackrel{\text{def}}{=}{\mathopen{}\left\{(x_1, \ldots, x_{m}) : x_{i} \in \mathcal{R}(X_{i}) \text{ for each } i, \; g_1(x_1, \ldots, x_{m}) = y_1\right\}\mathclose{}} \\
> C_2 &\stackrel{\text{def}}{=}{\mathopen{}\left\{(x_{m+1}, \ldots, x_{n}) : x_{i} \in \mathcal{R}(X_{i}) \text{ for each } i, \; g_2(x_{m+1}, \ldots, x_{n}) = y_2\right\}\mathclose{}}
> \end{aligned}
> \tag{14}$$
>
> Each [range](random-variables.llms.md#def-range) $\mathcal{R}(X_{i})$ is [countable](https://morrison-lab.github.io/mcs/chapters/cardinality.html#def-countable-set), so $C_1$ and $C_2$ are countable. The [event](probability-basics.llms.md#def-event) ${\mathopen{}\left\{Y_1 = y_1, Y_2 = y_2\right\}\mathclose{}}$ is the [union](https://morrison-lab.github.io/mcs/chapters/set-operations.html#def-union) of the [disjoint](https://morrison-lab.github.io/mcs/chapters/set-operations.html#def-disjoint-sets) events ${\mathopen{}\left\{X_1=x_1, \ldots, X_n = x_n\right\}\mathclose{}}$ with $(x_1, \ldots, x_{m}) \in C_1$ and $(x_{m+1}, \ldots, x_{n}) \in C_2$, so [countable additivity](https://morrison-lab.github.io/mds/measures-additivity.html#def-countable-additivity) turns its [probability](probability-basics.llms.md#def-probability) into a [sum](https://morrison-lab.github.io/mds/algebra-polynomials.html#def-infinite-sum):
>
> $$\begin{aligned}
> &\mathbb{P}(Y_1 = y_1, Y_2 = y_2) \\
> &= \sum_{C_1} \sum_{C_2} \mathbb{P}(X_1=x_1, \ldots, X_n = x_n)
> && \text{(add over the events)} \\
> &= \sum_{C_1} \sum_{C_2} \prod_{i=1}^{m} \mathbb{P}(X_{i} = x_{i}) \cdot\prod_{i=m+1}^{n} \mathbb{P}(X_{i} = x_{i})
> && \text{(independence)} \\
> &= \mathopen{}\left(\sum_{C_1} \prod_{i=1}^{m} \mathbb{P}(X_{i} = x_{i})\right)\mathclose{} \mathopen{}\left(\sum_{C_2} \prod_{i=m+1}^{n} \mathbb{P}(X_{i} = x_{i})\right)\mathclose{}
> && \text{(factor)}
> \end{aligned}
> \tag{15}$$
>
> The second equality is [Theorem 1](#thm-indpt-pmf) applied to $X_1, \ldots, X_n$. In the last step, the first $m$ probabilities do not depend on $(x_{m+1}, \ldots, x_{n})$, so they come out of the sum over $C_2$.
>
> The first factor of the last line is $\mathbb{P}(Y_1 = y_1)$:
>
> $$\begin{aligned}
> \sum_{C_1} \prod_{i=1}^{m} \mathbb{P}(X_{i} = x_{i})
> &= \sum_{C_1} \mathbb{P}(X_1 = x_1, \ldots, X_{m} = x_{m})
> && \text{(independence)} \\
> &= \mathbb{P}(Y_1 = y_1)
> && \text{(add over the events)}
> \end{aligned}
> \tag{16}$$
>
> The first step is [Theorem 1](#thm-indpt-pmf) for the first group. The same two steps for the second group show that the second factor is $\mathbb{P}(Y_2 = y_2)$, which proves [Equation 12](#eq-indpt-groups).
>
> $Y_1$ and $Y_2$ are [discrete](random-variables.llms.md#def-discrete-rv), because each takes at most one value for each [tuple](https://morrison-lab.github.io/mcs/chapters/cartesian-products.html#def-tuple) of a [countable set](https://morrison-lab.github.io/mcs/chapters/cardinality.html#def-countable-set). So [Theorem 1](#thm-indpt-pmf) applies to the [pair](https://morrison-lab.github.io/mcs/chapters/cartesian-products.html#def-ordered-pair) $Y_1$, $Y_2$, and $Y_1 \perp\!\!\!\perp Y_2$ by [Equation 12](#eq-indpt-groups).

> **NOTE:**
>
> *Remark 2* (The result also holds for continuous variables and more groups). [Theorem 4](#thm-indpt-groups) holds for every kind of [random variable](random-variables.llms.md#def-random-variable), not only [discrete](random-variables.llms.md#def-discrete-rv) ones [\[2\]](#ref-CaseBerg01), theorem 4.6.12. Its [proof](https://morrison-lab.github.io/mcs/chapters/direct-proof.html#def-proof) covers the discrete case, because the general case needs [measure](https://morrison-lab.github.io/mds/measures-measure-spaces.html#def-measure) theory that these notes do not develop. With more than two groups, split off one group at a time.

> **NOTE:**
>
> **Example 6 (Means of the first five rolls and the next five)** Roll a fair die ten times, with [independent](#def-indpt) rolls $X_1, \ldots, X_{10}$. Let $Y_1$ be the [mean](https://morrison-lab.github.io/lads/linear-algebra-vectors.html#def-mean) of the first five rolls and $Y_2$ the mean of the last five. $Y_1$ is a [function](https://morrison-lab.github.io/mcs/chapters/functions.html#def-function) of $X_1, \ldots, X_5$, and $Y_2$ is a function of $X_6, \ldots, X_{10}$. The two groups share no roll, so $Y_1 \perp\!\!\!\perp Y_2$ by [Theorem 4](#thm-indpt-groups): learning that the first five rolls were low says nothing about the next five.
>
> The groups must be separate. Let $Y_3$ be the mean of rolls $4$ to $8$, which shares rolls $4$ and $5$ with $Y_1$. Low values of $Y_1$ make low values of rolls $4$ and $5$ more likely, so $Y_1$ and $Y_3$ are not independent. [Figure 4](#fig-indpt-groups) compares the two cases.
>
> > **NOTE:**
> >
> > Show code
> >
> > ``` python
> > import matplotlib.pyplot as plt
> > import numpy as np
> >
> > # Entry s of each list is the probability that the rolls add to s.
> > one_ig = np.array([0] + [1 / 6] * 6)
> > two_ig = np.convolve(one_ig, one_ig)
> > three_ig = np.convolve(two_ig, one_ig)
> > five_ig = np.convolve(three_ig, two_ig)
> >
> >
> > def three_sum_ig(s):
> >     return three_ig[s] if 0 <= s <= 18 else 0
> >
> >
> > def shared_ig(first, second):
> >     total = sum(two_ig[v] * three_sum_ig(first - v) * three_sum_ig(second - v)
> >                 for v in range(2, 13))
> >     return total / five_ig[first]
> >
> >
> > sums_ig = np.arange(5, 31)
> > fig, axes = plt.subplots(3, 2, figsize=(6, 5), sharex=True, sharey=True,
> >                          layout="constrained")
> > for row, first in zip(axes, [10, 18, 25]):
> >     row[0].bar(sums_ig / 5, five_ig[sums_ig], width=0.15, color="#0072B2")
> >     row[1].bar(sums_ig / 5, [shared_ig(first, s) for s in sums_ig], width=0.15,
> >                color="#0072B2")
> >     row[1].yaxis.set_label_position("right")
> >     row[1].set_ylabel(f"first mean {first / 5:g}", rotation=270, labelpad=12)
> > axes[0, 0].set_title("rolls 6 to 10")
> > axes[0, 1].set_title("rolls 4 to 8")
> > fig.supxlabel("mean of the second group")
> > fig.supylabel("probability")
> > plt.show()
> > ```
> >
> > Show code
> >
> > ``` downlit
> > # Probabilities of the sum of 2, 3 and 5 rolls, by adding one group at a time.
> > # The probabilities are symmetric, so convolve() needs no reversed argument.
> > one_ig <- rep(1 / 6, 6)
> > two_ig <- convolve(one_ig, one_ig, type = "open")
> > three_ig <- convolve(two_ig, one_ig, type = "open")
> > five_ig <- convolve(three_ig, two_ig, type = "open")
> > # Entry s + 8 is the probability that three rolls add to s, from s = -7 to 28.
> > zeros_ig <- rep(0, 10)
> > three_sum_ig <- c(zeros_ig, three_ig, zeros_ig)
> > first_sums_ig <- c(10, 18, 25)
> > cases_ig <- tidyr::expand_grid(first = first_sums_ig, second = 5:30)
> > separate_ig <- dplyr::mutate(
> >   cases_ig,
> >   probability = five_ig[second - 4],
> >   groups = "rolls 6 to 10"
> > )
> > shared_ig <- tidyr::expand_grid(cases_ig, shared = 2:12)
> > shared_ig <- dplyr::mutate(
> >   shared_ig,
> >   p_shared = two_ig[shared - 1],
> >   p_first = three_sum_ig[first - shared + 8],
> >   p_second = three_sum_ig[second - shared + 8],
> >   part = p_shared * p_first * p_second / five_ig[first - 4]
> > )
> > shared_ig <- dplyr::summarise(
> >   shared_ig,
> >   probability = sum(part),
> >   .by = c(first, second)
> > )
> > shared_ig <- dplyr::mutate(shared_ig, groups = "rolls 4 to 8")
> > both_ig <- dplyr::bind_rows(separate_ig, shared_ig)
> > both_ig <- dplyr::mutate(
> >   both_ig,
> >   mean = second / 5,
> >   given = paste("first mean", first / 5),
> >   groups = factor(groups, levels = c("rolls 6 to 10", "rolls 4 to 8"))
> > )
> > both_ig <- dplyr::rename(both_ig, `mean of the second group` = mean)
> > rows_ig <- ggplot2::vars(given)
> > columns_ig <- ggplot2::vars(groups)
> > both_ig |>
> >   ggplot2::ggplot() +
> >   ggplot2::aes(x = `mean of the second group`, y = probability) +
> >   ggplot2::geom_col(fill = "#0072B2", width = 0.15) +
> >   ggplot2::facet_grid(rows = rows_ig, cols = columns_ig)
> > ```
> >
> > ## Python
> >
> > [![Six bar charts in three rows and two columns. The rows are for a mean of 2, 3.6 and 5 for the first five rolls. The left column shows the probabilities of each mean of the last five rolls, and its three charts are the same, centered at 3.5. The right column shows the probabilities of each mean of rolls 4 to 8, and its three charts shift to the right from the first row to the third, from a center of 2.9 to a center of 4.1.](independence_files/figure-html/indpt-groups-py-1.png)](independence_files/figure-html/indpt-groups-py-1.png "Figure 4: The probabilities of the mean of a second group of five rolls, given that the mean of rolls 1 to 5 is 2, 3.6, or 5. Rolls 6 to 10 share no roll with the first group, and their probabilities are the same whatever the first mean is. Rolls 4 to 8 share two rolls with it, and their probabilities change with the first mean.")
> >
> > ## R
> >
> > [![Six bar charts in three rows and two columns. The rows are for a mean of 2, 3.6 and 5 for the first five rolls. The left column shows the probabilities of each mean of the last five rolls, and its three charts are the same, centered at 3.5. The right column shows the probabilities of each mean of rolls 4 to 8, and its three charts shift to the right from the first row to the third, from a center of 2.9 to a center of 4.1.](independence_files/figure-html/indpt-groups-r-3.png)](independence_files/figure-html/indpt-groups-r-3.png "Figure 4: The probabilities of the mean of a second group of five rolls, given that the mean of rolls 1 to 5 is 2, 3.6, or 5. Rolls 6 to 10 share no roll with the first group, and their probabilities are the same whatever the first mean is. Rolls 4 to 8 share two rolls with it, and their probabilities change with the first mean.")
> >
> > Figure 4: The [probabilities](probability-basics.llms.md#def-probability) of the mean of a second group of five rolls, given that the mean of rolls $1$ to $5$ is $2$, $3.6$, or $5$. Rolls $6$ to $10$ share no roll with the first group, and their probabilities are the same whatever the first mean is. Rolls $4$ to $8$ share two rolls with it, and their probabilities change with the first mean.

# 4 Conditional independence

> **NOTE:**
>
> **Definition 3 (Conditional independence)**
>
> [Random variables](random-variables.llms.md#def-random-variable) $Y_1, \ldots, Y_n$ are **conditionally independent** given a [discrete random variable](random-variables.llms.md#def-discrete-rv) or a [random vector](random-vectors.llms.md#def-random-vector) $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{X}}\vphantom{X}}$ of discrete random variables if the [conditional probability](probability-basics.llms.md#def-conditional-prob) that every $Y_i$ falls in its [set](https://morrison-lab.github.io/mcs/chapters/sets.html#def-set) $A_i$ is the product of their separate conditional probabilities [\[7\]](#ref-wikipedia_conditional_independence):
>
> $${{\Pr\mathopen{}\left(Y_1 \in A_1, \ldots, Y_n \in A_n \mid\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{X}}\vphantom{X}}= \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}\right)\mathclose{}}} = \prod_{i=1}^n{{{\Pr\mathopen{}\left(Y_i \in A_i \mid\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{X}}\vphantom{X}}= \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}\right)\mathclose{}}}}
> \tag{17}$$
>
> [Equation 17](#eq-def-cind) must hold [for all](https://morrison-lab.github.io/mcs/chapters/predicates-quantifiers.html#def-universal-quantifier) sets $A_1, \ldots, A_n$ of [real numbers](https://morrison-lab.github.io/mcs/chapters/sets.html#def-real-numbers), and for every value $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}$ of $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{X}}\vphantom{X}}$ that has positive [probability](probability-basics.llms.md#def-probability).

> **NOTE:**
>
> **Definition 4 (Conditional independence given a continuous random vector)** [Random variables](random-variables.llms.md#def-random-variable) $Y_1, \ldots, Y_n$ are **conditionally independent given a continuous random vector** $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{X}}\vphantom{X}}$ (compare [conditional independence given a discrete random vector](#def-cind)) if, for every $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}$ with $\mathbb{p}(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{X}}\vphantom{X}}= \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}) > 0$ and all $y_1, \ldots, y_n$:
>
> $$\frac{\mathbb{p}(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{X}}\vphantom{X}}= \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}, Y_1 = y_1, \ldots, Y_n = y_n)}{\mathbb{p}(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{X}}\vphantom{X}}= \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}})} = \prod_{i=1}^n{\frac{\mathbb{p}(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{X}}\vphantom{X}}= \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}, Y_i = y_i)}{\mathbb{p}(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{X}}\vphantom{X}}= \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}})}}$$
>
> where each $\mathbb{p}(\cdot)$ is a [joint density](joint-conditional.llms.md#def-joint-pdf) (with [probability masses](random-variables.llms.md#def-pmf) in place of [densities](random-variables.llms.md#def-pdf) for any discrete $Y_i$, as in a [joint density-mass function](joint-conditional.llms.md#def-joint-density-mass)).

> **NOTE:**
>
> **Example 7 (Two measurements of the same continuous quantity)**
>
> Let $X$ be a [continuous random variable](random-variables.llms.md#def-continuous-rv) with [density](random-variables.llms.md#def-pdf) ${\mathbb{p}\mathopen{}\left(X = x\right)\mathclose{}}$. Let $Y_1$ and $Y_2$ be two measurements of $X$ that are [independent](#def-indpt) once $X = x$ is given, each with [conditional density](joint-conditional.llms.md#def-cond-pdf) ${{\mathbb{p}\mathopen{}\left(Y_i = y_i \mid X = x\right)\mathclose{}}}$. Then $Y_1$ and $Y_2$ are [conditionally independent given a continuous random vector](#def-cind-continuous) $X$:
>
> $$\begin{aligned}
> &\frac{{\mathbb{p}\mathopen{}\left(X = x,\, Y_1 = y_1,\, Y_2 = y_2\right)\mathclose{}}}{{\mathbb{p}\mathopen{}\left(X = x\right)\mathclose{}}}
> \\&= {{\mathbb{p}\mathopen{}\left(Y_1 = y_1,\, Y_2 = y_2 \mid X = x\right)\mathclose{}}}
> && \text{(conditional density)}
> \\&= {{\mathbb{p}\mathopen{}\left(Y_1 = y_1 \mid X = x\right)\mathclose{}}} \cdot{{\mathbb{p}\mathopen{}\left(Y_2 = y_2 \mid X = x\right)\mathclose{}}}
> && \text{(independence given } X = x \text{)}
> \\&= \frac{{\mathbb{p}\mathopen{}\left(X = x,\, Y_1 = y_1\right)\mathclose{}}}{{\mathbb{p}\mathopen{}\left(X = x\right)\mathclose{}}} \cdot\frac{{\mathbb{p}\mathopen{}\left(X = x,\, Y_2 = y_2\right)\mathclose{}}}{{\mathbb{p}\mathopen{}\left(X = x\right)\mathclose{}}}
> && \text{(conditional density)}
> \end{aligned}
> \tag{18}$$

> **NOTE:**
>
> *Remark*.
>
> For [continuous](random-variables.llms.md#def-continuous-rv) $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{X}}\vphantom{X}}$, each [quotient](https://morrison-lab.github.io/mds/algebra-sums.html#def-quotient) in the [density](random-variables.llms.md#def-pdf) form is the density of the $Y$’s under their [conditional distribution](joint-conditional.llms.md#def-cond-distribution) given $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{X}}\vphantom{X}}= \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}$, so both forms say the same thing: given $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{X}}\vphantom{X}}= \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}$, the $Y_i$’s [joint distribution](joint-conditional.llms.md#def-joint-distribution) factors.

> **NOTE:**
>
> **Example 8 (Two tests of the same patient)**
>
> Let $X$ indicate whether a patient has a disease, and let $Y_1$ and $Y_2$ indicate whether each of two tests is positive. The errors of the two tests are unrelated, so $Y_1$ and $Y_2$ are [conditionally independent given](#def-cind) $X$. Suppose $\Pr(X = 1) = 0.1$, and each test is positive with [probability](probability-basics.llms.md#def-probability) $0.9$ if $X = 1$ and with probability $0.1$ if $X = 0$. Then, by the [law of total probability](probability-basics.llms.md#thm-total-prob-conditional):
>
> $$\begin{aligned}
> \Pr(Y_1 = 1, Y_2 = 1)
> &= (0.9)(0.9)(0.1) + (0.1)(0.1)(0.9)
> && \text{(condition on } X \text{; factor given } X \text{)} \\
> &= 0.081 + 0.009
> && \text{(multiply)} \\
> &= 0.09
> && \text{(add)}
> \end{aligned}$$
>
> but
>
> $$\begin{aligned}
> \Pr(Y_1 = 1) &= (0.9)(0.1) + (0.1)(0.9) \\
> &= 0.18,
> \end{aligned}$$
>
> so $\Pr(Y_1 = 1)\,\Pr(Y_2 = 1) = 0.0324 \ne 0.09$: the tests are conditionally independent given $X$, but not [independent](#def-indpt).

> **NOTE:**
>
> **Example 9 (Two coins, given their total)**
>
> Flip two fair coins. Let $Y_1$ be $1$ if the first coin lands heads and $0$ otherwise, and let $Y_2$ be the same for the second coin. They are [independent](#def-indpt), as [Example 1](#exm-indpt) shows. Let $X = Y_1 + Y_2$ be the number of heads. If $X = 1$, then exactly one coin lands heads, and the [probability](probability-basics.llms.md#def-probability) of $X = 1$ is $1/2$.
>
> Two heads are impossible given $X = 1$:
>
> $$\begin{aligned}
> &{{\Pr\mathopen{}\left(Y_1 = 1, Y_2 = 1 \mid X = 1\right)\mathclose{}}}
> \\&= \frac{\Pr(Y_1 = 1, Y_2 = 1, X = 1)}{\Pr(X = 1)}
> && \text{(conditional probability)}
> \\&= \frac{0}{1/2}
> && \text{(two heads make } X = 2 \text{)}
> \\&= 0
> && \text{(divide)}
> \end{aligned}
> \tag{19}$$
>
> The first coin alone lands heads half of the time given $X = 1$:
>
> $$\begin{aligned}
> &{{\Pr\mathopen{}\left(Y_1 = 1 \mid X = 1\right)\mathclose{}}}
> \\&= \frac{\Pr(Y_1 = 1, X = 1)}{\Pr(X = 1)}
> && \text{(conditional probability)}
> \\&= \frac{\Pr(Y_1 = 1, Y_2 = 0)}{\Pr(X = 1)}
> && \text{(one head, so } Y_2 = 0 \text{)}
> \\&= \frac{1/4}{1/2}
> && \text{(substitute)}
> \\&= \tfrac{1}{2}
> && \text{(divide)}
> \end{aligned}
> \tag{20}$$
>
> The second coin is the same, so ${{\Pr\mathopen{}\left(Y_2 = 1 \mid X = 1\right)\mathclose{}}} = 1/2$. The product of the two [conditional probabilities](probability-basics.llms.md#def-conditional-prob) is $1/4$, not $0$. Therefore $Y_1$ and $Y_2$ are independent, but not [conditionally independent given](#def-cind) $X$.

> **NOTE:**
>
> **Proposition 1 (Neither independence nor conditional independence implies the other)**
>
> Two [random variables](random-variables.llms.md#def-random-variable) can be [conditionally independent given](#def-cind) a third one without being [independent](#def-indpt), and they can be independent without being conditionally independent given the third one. There are $Y_1$, $Y_2$, and $X$ such that:
>
> $$Y_1 \perp\!\!\!\perp Y_2 \mid X \text{ holds, and } Y_1 \perp\!\!\!\perp Y_2 \text{ does not}
> \tag{21}$$
>
> There are other $Y_1$, $Y_2$, and $X$ such that:
>
> $$Y_1 \perp\!\!\!\perp Y_2 \text{ holds, and } Y_1 \perp\!\!\!\perp Y_2 \mid X \text{ does not}
> \tag{22}$$

> **NOTE:**
>
> *Proof*. [Example 8](#exm-cind) gives the first case, and [Example 9](#exm-indpt-not-cind) gives the second.

> **NOTE:**
>
> **Example 10 (Wet roads, umbrellas, and rain)**
>
> Rain explains why wet roads and open umbrellas appear together [\[8\]](#ref-hutchinson2024data471). Look out of a window at one moment, and let three [random variables](random-variables.llms.md#def-random-variable) describe the view:
>
> - $W$ is $1$ if the roads are wet and $0$ otherwise.
> - $U$ is $1$ if people carry open umbrellas and $0$ otherwise.
> - $R$ is $1$ if it is raining and $0$ otherwise.
>
> Suppose that rain makes both wet roads and open umbrellas more probable. Suppose also that wet roads and umbrellas are [conditionally independent given](#def-cind) rain, or $W \perp\!\!\!\perp U \mid R$ in symbols:
>
> $${{\Pr\mathopen{}\left(W = w, U = u \mid R = r\right)\mathclose{}}} = {{\Pr\mathopen{}\left(W = w \mid R = r\right)\mathclose{}}} \cdot{{\Pr\mathopen{}\left(U = u \mid R = r\right)\mathclose{}}}
> \tag{23}$$
>
> Dividing both sides by ${{\Pr\mathopen{}\left(U = u \mid R = r\right)\mathclose{}}}$, where it is positive, says the same in another way:
>
> $${{\Pr\mathopen{}\left(W = w \mid U = u, R = r\right)\mathclose{}}} = {{\Pr\mathopen{}\left(W = w \mid R = r\right)\mathclose{}}}
> \tag{24}$$
>
> Once you know whether it is raining, the umbrellas tell you nothing more about the roads.
>
> If you do not know whether it is raining, the umbrellas do tell you something about the roads. Open umbrellas make rain more probable, and so they make wet roads more probable. In this example, $W$ and $U$ are conditionally independent given $R$, but they are not [independent](#def-indpt).

> **NOTE:**
>
> **Proposition 2 (Conditional independence when each** $Y_i$ depends only on its own $X_i$)
>
> Let $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{X}}\vphantom{X}}= (X_1, \ldots, X_n)$ be a [discrete](random-variables.llms.md#def-discrete-rv) [random vector](random-vectors.llms.md#def-random-vector), and let $Y_1, \ldots, Y_n$ be [conditionally independent](#def-cind) given $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{X}}\vphantom{X}}$. Suppose also that each $Y_i$ depends on $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{X}}\vphantom{X}}$ only through $X_i$:
>
> $${{\Pr\mathopen{}\left(Y_i \in A_i \mid\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{X}}\vphantom{X}}= \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}\right)\mathclose{}}} = {{\Pr\mathopen{}\left(Y_i \in A_i \mid X_i = x_i\right)\mathclose{}}}
> \tag{25}$$
>
> for every value $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}= (x_1, \ldots, x_n)$ of $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{X}}\vphantom{X}}$ that has positive [probability](probability-basics.llms.md#def-probability) and every [set](https://morrison-lab.github.io/mcs/chapters/sets.html#def-set) of [real numbers](https://morrison-lab.github.io/mcs/chapters/sets.html#def-real-numbers) $A_i$. Then, for every such $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}$ and all sets of real numbers $A_1, \ldots, A_n$, the [conditional probability](probability-basics.llms.md#def-conditional-prob) that every $Y_i$ falls in its set $A_i$ is a product whose factor $i$ is conditioned on $X_i$ alone:
>
> $${{\Pr\mathopen{}\left(Y_1 \in A_1, \ldots, Y_n \in A_n \mid\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{X}}\vphantom{X}}= \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}\right)\mathclose{}}} = \prod_{i=1}^n{{{\Pr\mathopen{}\left(Y_i \in A_i \mid X_i = x_i\right)\mathclose{}}}}
> \tag{26}$$

> **NOTE:**
>
> *Proof*. Each [conditional probability](probability-basics.llms.md#def-conditional-prob) given $X_i = x_i$ is defined, because $\Pr(X_i = x_i)$ is at least $\Pr(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{X}}\vphantom{X}}= \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}})$, which is positive. Then:
>
> $$\begin{aligned}
> &{{\Pr\mathopen{}\left(Y_1 \in A_1, \ldots, Y_n \in A_n \mid\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{X}}\vphantom{X}}= \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}\right)\mathclose{}}}
> \\&= \prod_{i=1}^n{{{\Pr\mathopen{}\left(Y_i \in A_i \mid\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{X}}\vphantom{X}}= \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}\right)\mathclose{}}}}
> && \text{(}\href{#eq-def-cind}{\text{Equation~17}}\text{)}
> \\&= \prod_{i=1}^n{{{\Pr\mathopen{}\left(Y_i \in A_i \mid X_i = x_i\right)\mathclose{}}}}
> && \text{(}\href{#eq-cind-own-covariate-given}{\text{Equation~25}}\text{)}
> \end{aligned}
> \tag{27}$$

> **NOTE:**
>
> *Remark*. In regression, $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{X}}\vphantom{X}}$ is usually the full [set](https://morrison-lab.github.io/mcs/chapters/sets.html#def-set) of covariates $(X_1, \ldots, X_n)$, and a model usually also assumes, as [Proposition 2](#prp-cind-own-covariate) does, that each $Y_i$ depends on the covariates only through its own $X_i$. That second assumption is a separate one, not part of [conditional independence](#def-cind).

# 5 Identically distributed random variables

> **NOTE:**
>
> **Definition 5 (Identically distributed)** [Random variables](random-variables.llms.md#def-random-variable) $X_1, \ldots, X_n$ are **identically distributed** if they all have the same [CDF](cumulative-distributions.llms.md#def-cdf):
>
> $$\forall i\in {\mathopen{}\left\{1, \ldots, n\right\}\mathclose{}}, \forall x \in \mathbb{R}: \Pr(X_i \le x) = \Pr(X_1 \le x)$$

> **NOTE:**
>
> **Theorem 5 (Identically distributed discrete random variables have the same PMF)**
>
> [Discrete random variables](random-variables.llms.md#def-discrete-rv) $X_1, \ldots, X_n$ are [identically distributed](#def-ident) [if and only if](https://morrison-lab.github.io/mcs/chapters/propositional-logic.html#def-iff) they all have the same [PMF](random-variables.llms.md#def-pmf): for every $i \in {\mathopen{}\left\{1, \ldots, n\right\}\mathclose{}}$ and every [real number](https://morrison-lab.github.io/mcs/chapters/sets.html#def-real-numbers) $x$,
>
> $$\mathbb{P}(X_i = x) = \mathbb{P}(X_1 = x)$$

> **NOTE:**
>
> *Proof*. Let $\mathbb{F}_i$ [denote](https://morrison-lab.github.io/mcs/chapters/expressions-algorithms.html#def-denotes) the [CDF](cumulative-distributions.llms.md#def-cdf) of $X_i$, so $\mathbb{F}_i\mathopen{}\left(t\right)\mathclose{} = \Pr(X_i \le t)$ for every [real number](https://morrison-lab.github.io/mcs/chapters/sets.html#def-real-numbers) $t$.
>
> **Only if: the CDF determines the [PMF](random-variables.llms.md#def-pmf) through its jumps.** Choose an [index](https://morrison-lab.github.io/mcs/chapters/subsets.html#def-index-set) $i$ and a value $x$ of $X_i$. Every number below $x$ lies in exactly one of the [intervals](https://morrison-lab.github.io/mcs/chapters/subsets.html#def-interval) $(-\infty, x - 1]$, $(x - 1, x - \tfrac{1}{2}]$, $(x - \tfrac{1}{2}, x - \tfrac{1}{3}]$, $\ldots$, so the [event](probability-basics.llms.md#def-event) ${\mathopen{}\left\{X_i < x\right\}\mathclose{}}$ is the [disjoint](https://morrison-lab.github.io/mcs/chapters/set-operations.html#def-disjoint-sets) [union](https://morrison-lab.github.io/mcs/chapters/set-operations.html#def-union) of the events $B_1 \stackrel{\text{def}}{=}{\mathopen{}\left\{X_i \le x - 1\right\}\mathclose{}}$ and $B_k \stackrel{\text{def}}{=}{\mathopen{}\left\{x - \tfrac{1}{k - 1} < X_i \le x - \tfrac{1}{k}\right\}\mathclose{}}$ for $k \ge 2$, and for each $K$, the events $B_1, \ldots, B_K$ have union ${\mathopen{}\left\{X_i \le x - \tfrac{1}{K}\right\}\mathclose{}}$:
>
> $$\begin{aligned}
> \Pr(X_i < x)
> &= \sum_{k=1}^{\infty} \Pr(B_k)
> && \text{(countable additivity)} \\
> &= \lim_{K \to \infty} \sum_{k=1}^{K} \Pr(B_k)
> && \text{(definition of an infinite series)} \\
> &= \lim_{K \to \infty} \Pr(X_i \le x - \tfrac{1}{K})
> && \text{(finite additivity)} \\
> &= \lim_{K \to \infty} \mathbb{F}_i\mathopen{}\left(x - \tfrac{1}{K}\right)\mathclose{}
> && \text{(definition of the CDF)}
> \end{aligned}
> \tag{28}$$
>
> The event ${\mathopen{}\left\{X_i \le x\right\}\mathclose{}}$ is the disjoint union of ${\mathopen{}\left\{X_i < x\right\}\mathclose{}}$ and ${\mathopen{}\left\{X_i = x\right\}\mathclose{}}$, so:
>
> $$\begin{aligned}
> \mathbb{P}(X_i = x)
> &= \Pr(X_i \le x) - \Pr(X_i < x)
> && \text{(finite additivity)} \\
> &= \mathbb{F}_i\mathopen{}\left(x\right)\mathclose{} - \Pr(X_i < x)
> && \text{(definition of the CDF)} \\
> &= \mathbb{F}_i\mathopen{}\left(x\right)\mathclose{} - \lim_{K \to \infty} \mathbb{F}_i\mathopen{}\left(x - \tfrac{1}{K}\right)\mathclose{}
> && \text{(}\href{#eq-prf-ident-pmf-below}{\text{Equation~28}}\text{)} \\
> &= \mathbb{F}_1\mathopen{}\left(x\right)\mathclose{} - \lim_{K \to \infty} \mathbb{F}_1\mathopen{}\left(x - \tfrac{1}{K}\right)\mathclose{}
> && \text{(} \mathbb{F}_i = \mathbb{F}_1 \text{)} \\
> &= \mathbb{P}(X_1 = x)
> && \text{(the same two steps, for } X_1 \text{)}
> \end{aligned}
> \tag{29}$$
>
> **If: the PMF determines the CDF through [sums](https://morrison-lab.github.io/mds/algebra-sums.html#def-summation).** Let $S$ be the [set](https://morrison-lab.github.io/mcs/chapters/sets.html#def-set) of values $u$ with $\mathbb{P}(X_1 = u) > 0$. Since the PMFs are equal, $S$ is also the set of $u$ with $\mathbb{P}(X_i = u) > 0$, so $S \subseteq \mathcal{R}(X_i)$ and $S \subseteq \mathcal{R}(X_1)$. For every [real](https://morrison-lab.github.io/mcs/chapters/sets.html#def-real-numbers) $t$, the event ${\mathopen{}\left\{X_i \le t\right\}\mathclose{}}$ is the disjoint union of the events ${\mathopen{}\left\{X_i = u\right\}\mathclose{}}$ over the [countably many](https://morrison-lab.github.io/mcs/chapters/cardinality.html#def-countable-set) $u \in \mathcal{R}(X_i)$ with $u \le t$, so:
>
> $$\begin{aligned}
> \mathbb{F}_i\mathopen{}\left(t\right)\mathclose{}
> &= \sum_{u \in \mathcal{R}(X_i),\, u \le t} \mathbb{P}(X_i = u)
> && \text{(countable additivity)} \\
> &= \sum_{u \in S,\, u \le t} \mathbb{P}(X_i = u)
> && \text{(drop the terms that are } 0 \text{)} \\
> &= \sum_{u \in S,\, u \le t} \mathbb{P}(X_1 = u)
> && \text{(the PMFs are equal)} \\
> &= \sum_{u \in \mathcal{R}(X_1),\, u \le t} \mathbb{P}(X_1 = u)
> && \text{(restore the terms that are } 0 \text{)} \\
> &= \mathbb{F}_1\mathopen{}\left(t\right)\mathclose{}
> && \text{(countable additivity)}
> \end{aligned}
> \tag{30}$$

> **NOTE:**
>
> *Remark*. As with [independence](#def-indpt) ([Example 3](#exm-indpt-pmf-fails)), the [PMF](random-variables.llms.md#def-pmf) form would not work as a [definition](https://morrison-lab.github.io/mcs/chapters/direct-proof.html#def-definition) in general: every [continuous random variable](random-variables.llms.md#def-continuous-rv) has $\Pr(X_i = x) = 0$ at every $x$.

> **NOTE:**
>
> **Example 11 (Identically distributed but not independent)**
>
> In [Example 1](#exm-indpt), $X_1$ and $1 - X_1$ (the [indicator](https://morrison-lab.github.io/mds/indicator-functions.html#def-indicator-function) of tails on the first flip) both take the values $0$ and $1$ with [probability](probability-basics.llms.md#def-probability) $1/2$ each, so they are [identically distributed](#def-ident) ([Theorem 5](#thm-ident-pmf)). They are not [independent](#def-indpt): knowing one determines the other.

> **NOTE:**
>
> **Definition 6 (Conditionally identically distributed)**
>
> [Random variables](random-variables.llms.md#def-random-variable) $Y_1, \ldots, Y_n$ are **conditionally identically distributed** given random variables $X_1, \ldots, X_n$ if one shared [function](https://morrison-lab.github.io/mcs/chapters/functions.html#def-function) $G(y \mid x)$ is the [conditional](joint-conditional.llms.md#def-cond-distribution) [CDF](cumulative-distributions.llms.md#def-cdf) of every $Y_i$ given $X_i = x$:
>
> $${{\Pr\mathopen{}\left(Y_i \le y \mid X_i = x\right)\mathclose{}}} = G(y \mid x)
> \tag{31}$$
>
> [Equation 31](#eq-def-cident) must hold for every $i \in {\mathopen{}\left\{1, \ldots, n\right\}\mathclose{}}$, every $y$, and every $x$ with $\Pr(X_i = x) > 0$. When $X_i$ is [continuous](random-variables.llms.md#def-continuous-rv), it must hold at every $x$ with ${\mathbb{p}\mathopen{}\left(X_i = x\right)\mathclose{}} > 0$, and the left side is computed from the [conditional distribution](joint-conditional.llms.md#def-cond-distribution) of $Y_i$ given $X_i = x$.

> **NOTE:**
>
> **Example 12 (A shared regression model)**
>
> Participant $i$ of a study receives a dose $X_i \in {\mathopen{}\left\{0, 1, 2\right\}\mathclose{}}$ of a drug. Let $Y_i$ be $1$ if the participant responds and $0$ otherwise, where one [function](https://morrison-lab.github.io/mcs/chapters/functions.html#def-function) $\pi$ gives the [conditional probability](probability-basics.llms.md#def-conditional-prob) of a response for every participant and every dose $x$ that the participant can receive:
>
> $$\begin{aligned}
> {{\Pr\mathopen{}\left(Y_i = 1 \mid X_i = x\right)\mathclose{}}} &= \pi(x) \\
> \pi(x) &\stackrel{\text{def}}{=}\frac{x}{1 + x}
> \end{aligned}
> \tag{32}$$
>
> Then $Y_1, \ldots, Y_n$ are [conditionally identically distributed](#def-cident) given $X_1, \ldots, X_n$. Their shared function is:
>
> $$G(y \mid x) =
> \begin{cases}
> 0 & \text{if } y < 0 \\
> 1 - \pi(x) & \text{if } y \in [0, 1) \\
> 1 & \text{if } y \ge 1
> \end{cases}
> \tag{33}$$
>
> Their [marginal distributions](joint-conditional.llms.md#def-marginal) can still differ. If participant 1 always receives dose $0$ and participant 2 always receives dose $1$, then $\Pr(Y_1 = 1) = 0$ but $\Pr(Y_2 = 1) = 1/2$.

# 6 Independent and identically distributed random variables

> **NOTE:**
>
> **Definition 7 (Independent and identically distributed)** [Random variables](random-variables.llms.md#def-random-variable) $X_1, \ldots, X_n$ are **independent and identically distributed** (shorthand: “$X_i\ \operatorname{iid}$”) [\[9\]](#ref-wikipedia_iid) if they are:
>
> - [statistically independent](#def-indpt), and
> - [identically distributed](#def-ident).
>
> Together, the two [conditions](https://morrison-lab.github.io/mcs/chapters/propositional-logic.html#def-predicate) say that, [for all](https://morrison-lab.github.io/mcs/chapters/predicates-quantifiers.html#def-universal-quantifier) [sets](https://morrison-lab.github.io/mcs/chapters/sets.html#def-set) of [real numbers](https://morrison-lab.github.io/mcs/chapters/sets.html#def-real-numbers) $A_1, \ldots, A_n$:
>
> $${\Pr\mathopen{}\left(X_1 \in A_1, \ldots, X_n \in A_n\right)\mathclose{}} = \prod_{i=1}^n{{\Pr\mathopen{}\left(X_1 \in A_i\right)\mathclose{}}}.
> \tag{34}$$

> **NOTE:**
>
> *Remark*. The [IID](#def-iid) assumption is one of the most common assumptions in introductory statistics: it says a sample $X_1, \ldots, X_n$ can be treated as $n$ [independent](#def-indpt) draws from a single shared [distribution](random-variables.llms.md#def-distribution).

> **NOTE:**
>
> **Example 13 (Repeated die rolls)**
>
> The numbers that $n$ rolls of the same fair die show are [IID](#def-iid): the rolls are [independent](#def-indpt), and each is uniform on ${\mathopen{}\left\{1, \ldots, 6\right\}\mathclose{}}$.

> **NOTE:**
>
> **Definition 8 (Conditionally independent and identically distributed)** [Random variables](random-variables.llms.md#def-random-variable) $Y_1, \ldots, Y_n$ are **conditionally independent and identically distributed** given $X_1, \ldots, X_n$ (shorthand: “$Y_i \mid X_i\ \operatorname{ciid}$” or “$Y_i \mid X_i\ \operatorname{iid}$”) if:
>
> - $Y_1, \ldots, Y_n$ are [conditionally independent](#def-cind) given $(X_1, \ldots, X_n)$,
> - each $Y_i$ depends on $(X_1, \ldots, X_n)$ only through $X_i$, and
> - $Y_1, \ldots, Y_n$ are [conditionally identically distributed](#def-cident) given $X_1, \ldots, X_n$.
>
> Let $G$ be the shared [function](https://morrison-lab.github.io/mcs/chapters/functions.html#def-function) in [Definition 6](#def-cident). Together, the three [conditions](https://morrison-lab.github.io/mcs/chapters/propositional-logic.html#def-predicate) say that, [for all](https://morrison-lab.github.io/mcs/chapters/predicates-quantifiers.html#def-universal-quantifier) [real numbers](https://morrison-lab.github.io/mcs/chapters/sets.html#def-real-numbers) $y_1, \ldots, y_n$ and all values $x_1, \ldots, x_n$ with ${\Pr\mathopen{}\left(X_1=x_1, \ldots, X_n = x_n\right)\mathclose{}} > 0$:
>
> $${{\Pr\mathopen{}\left(Y_1 \le y_1, \ldots, Y_n \le y_n \mid X_1=x_1, \ldots, X_n = x_n\right)\mathclose{}}} = \prod_{i=1}^n{G(y_i \mid x_i)}.
> \tag{35}$$
>
> When $X_1, \ldots, X_n$ are [continuous](random-variables.llms.md#def-continuous-rv), the equation applies at all values with $\mathbb{p}(X_1=x_1, \ldots, X_n = x_n) > 0$, with its left side computed from the [conditional distribution](joint-conditional.llms.md#def-cond-distribution) of $(Y_1, \ldots, Y_n)$ given $X_1=x_1, \ldots, X_n = x_n$.

> **NOTE:**
>
> **Example 14 (The usual regression assumption)**
>
> In [Example 12](#exm-cident), suppose also that the responses $Y_1, \ldots, Y_n$ are [conditionally independent given](#def-cind) all the doses, and that each $Y_i$ depends on the doses only through its own dose $X_i$. Then the responses are [conditionally independent and identically distributed](#def-ciid) given the doses. Their [joint](joint-conditional.llms.md#def-joint-pmf) [conditional probability](probability-basics.llms.md#def-conditional-prob) uses one shared [function](https://morrison-lab.github.io/mcs/chapters/functions.html#def-function) $\pi$ for every participant. For responses $y_i \in {\mathopen{}\left\{0, 1\right\}\mathclose{}}$ and doses that have positive [probability](probability-basics.llms.md#def-probability):
>
> $$\begin{aligned}
> &{{\Pr\mathopen{}\left(Y_1=y_1, \ldots, Y_n = y_n \mid X_1=x_1, \ldots, X_n = x_n\right)\mathclose{}}}
> \\&= \prod_{i=1}^n{{{\Pr\mathopen{}\left(Y_i = y_i \mid X_i = x_i\right)\mathclose{}}}}
> && \text{(}\href{#prp-cind-own-covariate}{\text{Proposition~2}}\text{)}
> \\&= \prod_{i=1}^n{\pi(x_i)^{y_i} \cdot\mathopen{}\left(1 - \pi(x_i)\right)\mathclose{}^{1 - y_i}}
> && \text{(} y_i \text{ is } 0 \text{ or } 1 \text{)}
> \end{aligned}
> \tag{36}$$
>
> Here $0^0 = 1$, which matters only for a dose $x_i = 0$, where $\pi(x_i) = 0$.

> **TIP:**
>
> Hutchinson’s [Probability Refresher](https://facultyweb.cs.wwu.edu/~hutchib2/video_lectures/data371/#probability_refresher) (27 min) covers [independence](#def-indpt) [\[10\]](#ref-hutchinson_wwu_ml_videos). The login for the video site is posted [on Canvas](https://wwu.instructure.com/courses/1906010/modules#module_3922392).

> **NOTE:**
>
> 5MinuteAI explains [independence](https://www.youtube.com/watch?v=9t7u6pfgw0k) in five minutes, following the University of Washington’s CSE 312 [\[11\]](#ref-fiveminuteai_probstat).

# Definitions on this page

- [Definition 1 (Statistical independence)](#def-indpt)
- [Definition 2 (Statistical association, association)](#def-association)
- [Definition 3 (Conditional independence)](#def-cind)
- [Definition 4 (Conditional independence given a continuous random vector)](#def-cind-continuous)
- [Definition 5 (Identically distributed)](#def-ident)
- [Definition 6 (Conditionally identically distributed)](#def-cident)
- [Definition 7 (Independent and identically distributed)](#def-iid)
- [Definition 8 (Conditionally independent and identically distributed)](#def-ciid)

# References

\[1\]

Wikipedia contributors, “Independence (probability theory) — Wikipedia, the free encyclopedia.” 2026. Available: <https://en.wikipedia.org/wiki/Independence_(probability_theory)>

\[2\]

G. Casella and R. Berger, *Statistical inference*, 2nd ed. Cengage Learning, 2002. Available: <https://www.cengage.com/c/statistical-inference-2e-casella-berger/9780534243128/>

\[3\]

P. Billingsley, *Probability and measure*, 3rd ed. in Wiley series in probability and mathematical statistics. New York: Wiley, 1995.

\[4\]

M. A. Hernán and J. M. Robins, “Causal inference: What if.” Chapman & Hall/CRC, 2020. Available: <https://www.hsph.harvard.edu/miguel-hernan/causal-inference-book/>

\[5\]

Wikipedia contributors, “Correlation — Wikipedia, the free encyclopedia.” 2027. Available: <https://en.wikipedia.org/wiki/Correlation>

\[6\]

Wiktionary contributors, “Association — Wiktionary, the free dictionary.” 2027. Available: <https://en.wiktionary.org/wiki/association>

\[7\]

Wikipedia contributors, “Conditional independence — Wikipedia, the free encyclopedia.” 2026. Available: <https://en.wikipedia.org/wiki/Conditional_independence>

\[8\]

B. Hutchinson, “DATA 471/571: Machine learning.” Western Washington University, 2024.

\[9\]

Wikipedia contributors, “Independent and identically distributed random variables — Wikipedia, the free encyclopedia.” 2026. Available: <https://en.wikipedia.org/wiki/Independent_and_identically_distributed_random_variables>

\[10\]

B. Hutchinson, “DATA 471/571 (machine learning) and CSCI 481/581 (deep learning) video lectures.” Western Washington University. Accessed: Sep. 28, 2026. \[Online\]. Available: <https://facultyweb.cs.wwu.edu/~hutchib2/video_lectures/data371/>

\[11\]

5MinuteAI, “Probability & statistics.” Video playlist on YouTube. Accessed: Oct. 12, 2026. \[Online\]. Available: <https://www.youtube.com/playlist?list=PLeB45KifGiuHesi4PALNZSYZFhViVGQJK>

Back to top
