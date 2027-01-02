# Random vectors and matrices

Code

- [Show All Code](javascript:void(0))

- [Hide All Code](javascript:void(0))

- 

  ------------------------------------------------------------------------

- [View Source](javascript:void(0))

Published

Last modified: 2027-01-01 20:36:55 (PST)

# 1 Vectors of random variables

> **NOTE:**
>
> **Definition 1 (Random vector)** A **random vector** of length $p$ is a [column vector](https://morrison-lab.github.io/lads/linear-algebra-vectors.html#def-column-vector) whose $p$ entries are [random variables](random-variables.llms.md#def-random-variable) on one [sample space](probability-basics.llms.md#def-sample-space) $\Omega$ [\[1\]](#ref-wikipedia_random_vector):
>
> $$\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{X}}\vphantom{X}}\stackrel{\text{def}}{=}\begin{pmatrix}X_1 \\ \vdots \\ X_{p}\end{pmatrix}
> \tag{1}$$

> **NOTE:**
>
> **Example 1 (Both coin flips as one random vector)** In [the coin-flip example](random-variables.llms.md#exm-random-variable), $X_1$ and $X_2$ record whether the first and second flips land heads. Stacking them gives a [random vector](#def-random-vector) of length $2$:
>
> $$\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{X}}\vphantom{X}}= \begin{pmatrix}X_1 \\ X_2\end{pmatrix}
> \tag{2}$$
>
> Each [outcome](probability-basics.llms.md#def-experiment-outcome) in $\Omega= {\mathopen{}\left\{HH, HT, TH, TT\right\}\mathclose{}}$ gives one value of $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{X}}\vphantom{X}}$, which is a [point](https://morrison-lab.github.io/lads/linear-algebra-vectors.html#def-real-coordinate-space) of the plane. [Figure 1](#fig-random-vector-coins) plots those four points.
>
> Show code
>
> ``` downlit
> coin_points <-
>   dplyr::tribble(
>     ~outcome, ~`heads on first flip`, ~`heads on second flip`,
>     "HH", 1, 1,
>     "HT", 1, 0,
>     "TH", 0, 1,
>     "TT", 0, 0
>   )
>
> coin_plot <-
>   coin_points |>
>   ggplot2::ggplot() +
>   ggplot2::aes(
>     x = `heads on first flip`,
>     y = `heads on second flip`,
>     label = outcome
>   ) +
>   ggplot2::geom_point(size = 3) +
>   ggplot2::geom_text(nudge_y = 0.08) +
>   ggplot2::coord_equal()
>
> print(coin_plot)
> ```
>
> > **NOTE:**
> >
> > [![Four points at the corners of the unit square, labeled TT at (0, 0), TH at (0, 1), HT at (1, 0), and HH at (1, 1).](random-vectors_files/figure-html/fig-random-vector-coins-1.png)](random-vectors_files/figure-html/fig-random-vector-coins-1.png "Figure 1: The value of the random vector for each outcome of two coin flips")
> >
> > Figure 1: The value of the random vector for each outcome of two coin flips

> **NOTE:**
>
> **Example 2 (The weight and fuel economy of one car model)** Pick one of the models of the Auto data from the [car model](probability-basics.llms.md#exm-random-experiment) example [at random](probability-basics.llms.md#def-random-choice). Let $X_1$ be how many pounds it weighs, and let $X_2$ be how many miles it goes on a gallon. Both are [random variables](random-variables.llms.md#def-random-variable) on one [sample space](probability-basics.llms.md#def-sample-space), the [set](https://morrison-lab.github.io/mcs/chapters/sets.html#def-set) of car models. Stacking them gives a [random vector](#def-random-vector) of length $2$:
>
> $$\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{X}}\vphantom{X}}= \begin{pmatrix}X_1 \\ X_2\end{pmatrix}
> \tag{3}$$
>
> Each model gives one value of $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{X}}\vphantom{X}}$. The code looks up that value for three of the models:
>
> ## Python
>
> Show code
>
> ``` python
> import pandas as pd
>
> auto = pd.read_csv("data/auto.csv")
> model_names = ["pontiac grand prix", "ford mustang gl", "vw pickup"]
> picked = auto.loc[auto["name"].isin(model_names), ["name", "weight", "mpg"]]
> picked
> #>                    name  weight   mpg
> #> 115  pontiac grand prix    4278  16.0
> #> 387     ford mustang gl    2790  27.0
> #> 388           vw pickup    2130  44.0
> ```
>
> ## R
>
> Show code
>
> ``` downlit
> auto <- readr::read_csv("data/auto.csv", show_col_types = FALSE)
> model_names <- c("pontiac grand prix", "ford mustang gl", "vw pickup")
> picked <- auto |>
>   dplyr::filter(name %in% model_names) |>
>   dplyr::select(name, weight, mpg)
> picked
> ```
>
> If the pick is the VW pickup, the value of $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{X}}\vphantom{X}}$ is the [column vector](https://morrison-lab.github.io/lads/linear-algebra-vectors.html#def-column-vector) with entries 2130 and 44. [Figure 2](#fig-random-vector-auto) plots the value of $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{X}}\vphantom{X}}$ for each of the 392 models. The picked model sets both entries at once. The values fall along a band that curves downward: heavier models usually go fewer miles on a gallon.
>
> > **NOTE:**
> >
> > Show code
> >
> > ``` python
> > import matplotlib.pyplot as plt
> >
> > fig, ax = plt.subplots(figsize=(6, 4), layout="constrained")
> > all_models = ax.scatter(
> >     auto["weight"], auto["mpg"], color="#56B4E9", alpha=0.5, s=16
> > )
> > marked = ax.scatter(
> >     picked["weight"], picked["mpg"], color="#D55E00", s=40
> > )
> > for name, weight, mpg in picked.itertuples(index=False):
> >     label = ax.annotate(
> >         name, (weight, mpg), xytext=(0, 8),
> >         textcoords="offset points", ha="center",
> >     )
> > x_label = ax.set_xlabel("weight (pounds)")
> > y_label = ax.set_ylabel("fuel economy (miles per gallon)")
> > plt.show()
> > ```
> >
> > Show code
> >
> > ``` downlit
> > weight_label <- "weight (pounds)"
> > economy_label <- "fuel economy (miles per gallon)"
> > auto |>
> >   ggplot2::ggplot() +
> >   ggplot2::aes(x = weight, y = mpg) +
> >   ggplot2::geom_point(color = "#56B4E9", alpha = 0.5) +
> >   ggplot2::geom_point(data = picked, color = "#D55E00", size = 2.5) +
> >   ggplot2::geom_text(
> >     data = picked,
> >     ggplot2::aes(label = name),
> >     vjust = -0.9
> >   ) +
> >   ggplot2::xlab(weight_label) +
> >   ggplot2::ylab(economy_label) +
> >   ggplot2::theme_minimal()
> > ```
> >
> > ## Python
> >
> > [![Scatter plot of miles per gallon against weight in pounds. The points fall along a band that curves downward, from about 32 miles per gallon near 2,000 pounds to about 14 miles per gallon near 4,500 pounds. Three points are marked: the VW pickup at the top left, the Ford Mustang GL in the middle, and the Pontiac Grand Prix at the lower right.](random-vectors_files/figure-html/random-vector-auto-py-1.png)](random-vectors_files/figure-html/random-vector-auto-py-1.png "Figure 2: The value of the random vector for each car model of the Auto data. The three models that the code looks up are orange.")
> >
> > ## R
> >
> > [![Scatter plot of miles per gallon against weight in pounds. The points fall along a band that curves downward, from about 32 miles per gallon near 2,000 pounds to about 14 miles per gallon near 4,500 pounds. Three points are marked: the VW pickup at the top left, the Ford Mustang GL in the middle, and the Pontiac Grand Prix at the lower right.](random-vectors_files/figure-html/random-vector-auto-r-3.png)](random-vectors_files/figure-html/random-vector-auto-r-3.png "Figure 2: The value of the random vector for each car model of the Auto data. The three models that the code looks up are orange.")
> >
> > Figure 2: The value of the [random vector](#def-random-vector) for each car model of the Auto data. The three models that the code looks up are orange.

# 2 Total probability for densities

> **NOTE:**
>
> **Exercise 1 (Combining two conditional densities)**
>
> Let $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{X}}\vphantom{X}}$ be a [random vector](#def-random-vector) with $p$ entries, and let $Y$ be a [random variable](random-variables.llms.md#def-random-variable) that equals $0$ or $1$, each with positive [probability](probability-basics.llms.md#def-probability). Suppose that $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{X}}\vphantom{X}}$ has a [conditional density](joint-conditional.llms.md#def-cond-density) $\mathbb{p}(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{X}}\vphantom{X}}= \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}\mid Y= y)$ for each $y\in {\mathopen{}\left\{0, 1\right\}\mathclose{}}$.
>
> Write $\Pr(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{X}}\vphantom{X}}\in B)$, for a [measurable set](https://morrison-lab.github.io/mds/measures-measure-spaces.html#def-measurable-set) $B \subseteq \mathbb{R}^{p}$, as one [integral](https://morrison-lab.github.io/mds/measures-integrals.html#def-integral) over $B$. What is the [density](random-variables.llms.md#def-density-measure) of $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{X}}\vphantom{X}}$?

> **NOTE:**
>
> *Solution 1*.
>
> Split the [event](probability-basics.llms.md#def-event) ${\mathopen{}\left\{\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{X}}\vphantom{X}}\in B\right\}\mathclose{}}$ by the value of $Y$, and then write each [conditional probability](probability-basics.llms.md#def-conditional-prob) as an [integral](https://morrison-lab.github.io/mds/measures-integrals.html#def-integral):
>
> $$\begin{aligned}
> &\Pr(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{X}}\vphantom{X}}\in B) \\
> &= \sum_{y= 0}^{1} \Pr(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{X}}\vphantom{X}}\in B,\, Y= y)
> && \text{(law of total probability)} \\
> &= \sum_{y= 0}^{1} {{\Pr\mathopen{}\left(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{X}}\vphantom{X}}\in B \mid Y= y\right)\mathclose{}}}\,\mathbb{P}(Y= y)
> && \text{(conditional probability)} \\
> &= \sum_{y= 0}^{1} \mathopen{}\left(\int_B \mathbb{p}(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{X}}\vphantom{X}}= \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}\mid Y= y)\,d\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}\right)\mathclose{}\,\mathbb{P}(Y= y)
> && \text{(conditional density)} \\
> &= \sum_{y= 0}^{1} \int_B \mathbb{p}(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{X}}\vphantom{X}}= \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}\mid Y= y)\,\mathbb{P}(Y= y)\,d\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}
> && \text{(constant factor)} \\
> &= \int_B \sum_{y= 0}^{1} \mathbb{p}(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{X}}\vphantom{X}}= \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}\mid Y= y)\,\mathbb{P}(Y= y)\,d\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}
> && \text{(add the two integrals)}
> \end{aligned}
> \tag{4}$$
>
> The last [integrand](https://morrison-lab.github.io/mds/calculus-integration.html#def-integrand) is nonnegative and [measurable](https://morrison-lab.github.io/mds/measures-integrals.html#def-measurable-function), and its integral over each $B$ is $\Pr(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{X}}\vphantom{X}}\in B)$, so it is a [density](random-variables.llms.md#def-density-measure) of $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{X}}\vphantom{X}}$: the [weighted average](https://morrison-lab.github.io/lads/linear-algebra-vectors.html#def-weighted-average) of the two [conditional densities](joint-conditional.llms.md#def-cond-density), with the [probabilities](probability-basics.llms.md#def-probability) of the two values of $Y$ as the [weights](https://morrison-lab.github.io/lads/linear-algebra-vectors.html#def-weighted-average).

> **NOTE:**
>
> **Corollary 1 (A marginal density is a weighted sum of conditional densities)**
>
> Let $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{X}}\vphantom{X}}$ be a [random vector](#def-random-vector) with $p$ entries, and let $Y$ be a [discrete random variable](random-variables.llms.md#def-discrete-rv) on the same [sample space](probability-basics.llms.md#def-sample-space). Suppose that for each value $y$ with positive [probability](probability-basics.llms.md#def-probability) $\mathbb{P}(Y= y)$, $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{X}}\vphantom{X}}$ has a [conditional density](joint-conditional.llms.md#def-cond-density) $\mathbb{p}(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{X}}\vphantom{X}}= \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}\mid Y= y)$, meaning a nonnegative [measurable function](https://morrison-lab.github.io/mds/measures-integrals.html#def-measurable-function) of $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}$ that satisfies, for every [measurable set](https://morrison-lab.github.io/mds/measures-measure-spaces.html#def-measurable-set) $B \subseteq \mathbb{R}^{p}$:
>
> $${{\Pr\mathopen{}\left(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{X}}\vphantom{X}}\in B \mid Y= y\right)\mathclose{}}} = \int_B \mathbb{p}(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{X}}\vphantom{X}}= \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}\mid Y= y)\,d\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}
> \tag{5}$$
>
> Then $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{X}}\vphantom{X}}$ has a [marginal density](joint-conditional.llms.md#def-marginal) $\mathbb{p}(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{X}}\vphantom{X}}= \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}})$ with respect to [Lebesgue measure](https://morrison-lab.github.io/mds/measures-measure-spaces.html#def-lebesgue-measure) on $\mathbb{R}^{p}$, which is the [product](https://morrison-lab.github.io/mds/measures-product.html#def-product-measure) of $p$ copies of Lebesgue measure on $\mathbb{R}$. At every $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}$ where the [sum](https://morrison-lab.github.io/mds/algebra-polynomials.html#def-infinite-sum) below is less than $\infty$, that [density](random-variables.llms.md#def-density-measure) is:
>
> $$\mathbb{p}(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{X}}\vphantom{X}}= \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}) = \sum_{y:\, \mathbb{P}(Y= y) > 0} \mathbb{p}(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{X}}\vphantom{X}}= \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}\mid Y= y)\,\mathbb{P}(Y= y)
> \tag{6}$$
>
> If $Y$ has [finitely many](https://morrison-lab.github.io/mcs/chapters/cardinality.html#def-finite-set) values, the sum is less than $\infty$ at every $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}$. Otherwise, it is less than $\infty$ at every $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}$ outside a [set](https://morrison-lab.github.io/mcs/chapters/sets.html#def-set) of Lebesgue measure $0$.

> **NOTE:**
>
> *Proof*. Let $B \subseteq \mathbb{R}^{p}$ be a [measurable set](https://morrison-lab.github.io/mds/measures-measure-spaces.html#def-measurable-set). The [events](probability-basics.llms.md#def-event) ${\mathopen{}\left\{Y= y\right\}\mathclose{}}$, for $y\in \mathcal{R}(Y)$, are a [partition of](probability-basics.llms.md#def-partition) the [sample space](probability-basics.llms.md#def-sample-space): $Y$ takes exactly one value for each [outcome](probability-basics.llms.md#def-experiment-outcome), and it has [countably many](https://morrison-lab.github.io/mcs/chapters/cardinality.html#def-countable-set) values because it is [discrete](random-variables.llms.md#def-discrete-rv). So the [law of total probability](probability-basics.llms.md#thm-total-prob) applies to the event ${\mathopen{}\left\{\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{X}}\vphantom{X}}\in B\right\}\mathclose{}}$. In the [sum](https://morrison-lab.github.io/mds/algebra-polynomials.html#def-infinite-sum) that it gives, a term with $\mathbb{P}(Y= y) = 0$ is $0$, because $\Pr(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{X}}\vphantom{X}}\in B,\, Y= y) \le \mathbb{P}(Y= y)$ by [Theorem: An event has at least the probability of every event inside it](probability-basics.llms.md#thm-prob-monotone). The [law of conditional probability](probability-basics.llms.md#thm-law-conditional-prob) applies to each remaining term. The sum is an [integral](https://morrison-lab.github.io/mds/measures-integrals.html#def-integral) with respect to [counting measure](https://morrison-lab.github.io/mds/measures-measure-spaces.html#def-counting-measure) on the values of $Y$. Counting measure is $\sigma$-finite here, because there are countably many values, and every term is nonnegative, so [Tonelli’s theorem](https://morrison-lab.github.io/mds/calculus-double-integrals.html#thm-tonelli-measure) lets the sum and the integral over $B$ trade places:
>
> $$\begin{aligned}
> &\Pr(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{X}}\vphantom{X}}\in B) \\
> &= \sum_{y\in \mathcal{R}(Y)} \Pr(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{X}}\vphantom{X}}\in B,\, Y= y)
> && \text{(law of total probability)} \\
> &= \sum_{y:\, \mathbb{P}(Y= y) > 0} \Pr(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{X}}\vphantom{X}}\in B,\, Y= y)
> && \text{(drop the zero terms)} \\
> &= \sum_{y:\, \mathbb{P}(Y= y) > 0} {{\Pr\mathopen{}\left(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{X}}\vphantom{X}}\in B \mid Y= y\right)\mathclose{}}}\,\mathbb{P}(Y= y)
> && \text{(conditional probability)} \\
> &= \sum_{y:\, \mathbb{P}(Y= y) > 0} \mathopen{}\left(\int_B \mathbb{p}(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{X}}\vphantom{X}}= \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}\mid Y= y)\,d\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}\right)\mathclose{}\,\mathbb{P}(Y= y)
> && \text{(conditional density)} \\
> &= \sum_{y:\, \mathbb{P}(Y= y) > 0} \int_B \mathbb{p}(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{X}}\vphantom{X}}= \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}\mid Y= y)\,\mathbb{P}(Y= y)\,d\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}
> && \text{(constant factor)} \\
> &= \int_B \sum_{y:\, \mathbb{P}(Y= y) > 0} \mathbb{p}(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{X}}\vphantom{X}}= \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}\mid Y= y)\,\mathbb{P}(Y= y)\,d\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}
> && \text{(Tonelli's theorem)}
> \end{aligned}
> \tag{7}$$
>
> Taking $B = \mathbb{R}^{p}$ shows that the [integrand](https://morrison-lab.github.io/mds/calculus-integration.html#def-integrand) in the last line, which is the sum in [Equation 6](#eq-total-prob-density), integrates to $1$, the probability that $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{X}}\vphantom{X}}$ is in $\mathbb{R}^{p}$. So the [set](https://morrison-lab.github.io/mcs/chapters/sets.html#def-set) of $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}$ where that sum is $\infty$ has [Lebesgue measure](https://morrison-lab.github.io/mds/measures-measure-spaces.html#def-lebesgue-measure) $0$, and it is empty if $Y$ has [finitely many](https://morrison-lab.github.io/mcs/chapters/cardinality.html#def-finite-set) values.
>
> Define a [function](https://morrison-lab.github.io/mcs/chapters/functions.html#def-function) of $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}$ that equals the sum where the sum is less than $\infty$, and equals $0$ elsewhere. The function is nonnegative, and it is [measurable](https://morrison-lab.github.io/mds/measures-integrals.html#def-measurable-function) because a sum of countably many nonnegative [measurable functions](https://morrison-lab.github.io/mds/measures-integrals.html#def-measurable-function) is measurable. It differs from the sum only on a set of Lebesgue measure $0$, so its integral over each $B$ is also $\Pr(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{X}}\vphantom{X}}\in B)$. Therefore, the function is a [density](random-variables.llms.md#def-density-measure) of $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{X}}\vphantom{X}}$.

> **NOTE:**
>
> **Example 3 (A coin flip chooses one of two squares)** Flip a fair coin, and let $Y= 1$ if it lands heads and $Y= 0$ if it lands tails. Then choose a [point](https://morrison-lab.github.io/lads/linear-algebra-vectors.html#def-real-coordinate-space) $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{X}}\vphantom{X}}$ of the plane from the [uniform distribution](random-variables.llms.md#def-uniform-set) on a [square](https://en.wikipedia.org/wiki/Square) with one corner at the origin:
>
> - if $Y= 0$, the square $[0, 1] \times [0, 1]$, which has area $1$, and
> - if $Y= 1$, the square $[0, 2] \times [0, 2]$, which has area $4$.
>
> Inside its square, each [conditional density](joint-conditional.llms.md#def-cond-density) is $1$ divided by the square’s area. Outside its square, it is $0$:
>
> $$\begin{aligned}
> \mathbb{p}(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{X}}\vphantom{X}}= \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}\mid Y= 0) &= 1, && \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}\in [0, 1] \times [0, 1] \\
> \mathbb{p}(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{X}}\vphantom{X}}= \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}\mid Y= 1) &= \tfrac{1}{4}, && \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}\in [0, 2] \times [0, 2]
> \end{aligned}
> \tag{8}$$
>
> Every $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}$ in the small square is in both squares. So, by [Corollary 1](#cor-total-prob-density), the [density](random-variables.llms.md#def-density-measure) of $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{X}}\vphantom{X}}$ there is:
>
> $$\begin{aligned}
> \mathbb{p}(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{X}}\vphantom{X}}= \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}})
> &= \mathbb{p}(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{X}}\vphantom{X}}= \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}\mid Y= 0)\,\mathbb{P}(Y= 0)
> && \text{(weighted sum)} \\
> &\quad + \mathbb{p}(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{X}}\vphantom{X}}= \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}\mid Y= 1)\,\mathbb{P}(Y= 1)
> && \\
> &= 1 \cdot\tfrac{1}{2} + \tfrac{1}{4} \cdot\tfrac{1}{2}
> && \text{(substitute)} \\
> &= \tfrac{1}{2} + \tfrac{1}{8}
> && \text{(multiply)} \\
> &= \tfrac{5}{8}
> && \text{(add)}
> \end{aligned}
> \tag{9}$$
>
> In the rest of the large square, the conditional density given $Y= 0$ is $0$, so there:
>
> $$\begin{aligned}
> \mathbb{p}(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{X}}\vphantom{X}}= \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}})
> &= 0 \cdot\tfrac{1}{2} + \tfrac{1}{4} \cdot\tfrac{1}{2}
> && \text{(weighted sum)} \\
> &= \tfrac{1}{8}
> && \text{(multiply and add)}
> \end{aligned}
> \tag{10}$$
>
> Outside the large square, both conditional densities are $0$, so the density of $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{X}}\vphantom{X}}$ is $0$.
>
> [Figure 3](#fig-total-prob-density) shows the two conditional densities and the density of $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{X}}\vphantom{X}}$, with darker shading for a higher density. The small square has area $1$ and the rest of the large square has area $3$, so the density of $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{X}}\vphantom{X}}$ integrates to $\tfrac{5}{8} \cdot 1 + \tfrac{1}{8} \cdot 3 = 1$.
>
> Show code
>
> ``` downlit
> panel_names <-
>   c("given tails (Y = 0)", "given heads (Y = 1)", "flip not given")
>
> squares <-
>   dplyr::tribble(
>     ~panel, ~side, ~density, ~density_label, ~label_at,
>     "given tails (Y = 0)", 1, 1, "1", 0.5,
>     "given heads (Y = 1)", 2, 1 / 4, "1/4", 1,
>     "flip not given", 2, 1 / 8, "1/8", 1.5,
>     "flip not given", 1, 5 / 8, "5/8", 0.5
>   ) |>
>   dplyr::mutate(
>     panel = factor(panel, levels = panel_names),
>     `first coordinate of the point` = label_at,
>     `second coordinate of the point` = label_at
>   )
>
> density_limits <- c(0, 1)
>
> squares_plot <-
>   squares |>
>   ggplot2::ggplot() +
>   ggplot2::aes(
>     x = `first coordinate of the point`,
>     y = `second coordinate of the point`,
>     xmin = 0, xmax = side,
>     ymin = 0, ymax = side,
>     fill = density,
>     label = density_label
>   ) +
>   ggplot2::geom_rect(color = "black") +
>   ggplot2::geom_label(fill = "white") +
>   ggplot2::facet_wrap(ggplot2::vars(panel)) +
>   ggplot2::scale_fill_gradient(
>     low = "white", high = "steelblue",
>     limits = density_limits, guide = "none"
>   ) +
>   ggplot2::coord_equal()
>
> print(squares_plot)
> ```
>
> > **NOTE:**
> >
> > [![Three panels, each showing the plane from 0 to 2 on both axes. Given tails, the density is 1 on the unit square. Given heads, the density is 1/4 on the whole 2-by-2 square. With the flip not given, the density is 5/8 on the unit square and 1/8 on the rest of the 2-by-2 square.](random-vectors_files/figure-html/fig-total-prob-density-1.png)](random-vectors_files/figure-html/fig-total-prob-density-1.png "Figure 3: The density of the chosen point given each result of the coin flip, and its density when the result is not given")
> >
> > Figure 3: The density of the chosen point given each result of the coin flip, and its density when the result is not given

# 3 Matrices of random variables

> **NOTE:**
>
> **Definition 2 (Random matrix)** A **random matrix** of size $n\times p$ is a [matrix](https://morrison-lab.github.io/lads/linear-algebra-matrices.html#def-matrix) whose entries are [random variables](random-variables.llms.md#def-random-variable) on one [sample space](probability-basics.llms.md#def-sample-space) $\Omega$ [\[2\]](#ref-wikipedia_random_matrix):
>
> $$\mathbf{X}\stackrel{\text{def}}{=}\begin{pmatrix}
>   X_{11}       & \cdots & X_{1p} \\
>   \vdots           & \ddots & \vdots \\
>   X_{n1} & \cdots & X_{np}
> \end{pmatrix}
> \tag{11}$$

> **NOTE:**
>
> **Example 4 (The self outer product of the coin-flip vector)** Take the [random vector](#def-random-vector) $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{X}}\vphantom{X}}$ of [Example 1](#exm-random-vector). Its [self outer product](https://morrison-lab.github.io/lads/linear-algebra-orthonormal-bases.html#def-self-outer-product) is a [random matrix](#def-random-matrix) of size $2 \times 2$:
>
> $$\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{X}}\vphantom{X}} {\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{X}}\vphantom{X}}}^{\top} = \begin{pmatrix}
>   X_1 X_1 & X_1 X_2 \\
>   X_2 X_1 & X_2 X_2
> \end{pmatrix}
> \tag{12}$$
>
> Each entry multiplies two [random variables](random-variables.llms.md#def-random-variable) on $\Omega$, so each entry is itself a random variable on $\Omega$. For the [outcome](probability-basics.llms.md#def-experiment-outcome) $HT$, $X_1 = 1$ and $X_2 = 0$, so the [matrix](https://morrison-lab.github.io/lads/linear-algebra-matrices.html#def-matrix) has a $1$ in its top-left entry and $0$ in the other three. [Figure 4](#fig-random-matrix-coins) shows the value of $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{X}}\vphantom{X}} {\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{X}}\vphantom{X}}}^{\top}$ at each of the four outcomes.
>
> Show code
>
> ``` downlit
> coin_outcomes <-
>   dplyr::tribble(
>     ~outcome, ~first, ~second,
>     "HH", 1, 1,
>     "HT", 1, 0,
>     "TH", 0, 1,
>     "TT", 0, 0
>   )
>
> matrix_cells <-
>   coin_outcomes |>
>   tidyr::expand_grid(row = 1:2, column = 1:2) |>
>   dplyr::mutate(
>     row_factor = dplyr::if_else(row == 1, first, second),
>     column_factor = dplyr::if_else(column == 1, first, second),
>     entry = row_factor * column_factor,
>     entry = factor(entry)
>   )
>
> matrix_plot <-
>   matrix_cells |>
>   ggplot2::ggplot() +
>   ggplot2::aes(x = column, y = row, fill = entry, label = entry) +
>   ggplot2::geom_tile(color = "white") +
>   ggplot2::geom_text() +
>   ggplot2::scale_y_reverse() +
>   ggplot2::coord_equal() +
>   ggplot2::facet_wrap(ggplot2::vars(outcome), nrow = 1)
>
> print(matrix_plot)
> ```
>
> > **NOTE:**
> >
> > [![Four 2-by-2 grids of cells, one per outcome. HH has all four cells equal to 1. HT has only the top-left cell equal to 1. TH has only the bottom-right cell equal to 1. TT has all four cells equal to 0.](random-vectors_files/figure-html/fig-random-matrix-coins-1.png)](random-vectors_files/figure-html/fig-random-matrix-coins-1.png "Figure 4: The value of the self outer product of the coin-flip vector for each outcome of two coin flips")
> >
> > Figure 4: The value of the self outer product of the coin-flip vector for each outcome of two coin flips

# Definitions on this page

- [Definition 1 (Random vector)](#def-random-vector)
- [Definition 2 (Random matrix)](#def-random-matrix)

# References

\[1\]

Wikipedia contributors, “Multivariate random variable — Wikipedia, the free encyclopedia.” 2026. Available: <https://en.wikipedia.org/wiki/Random_vector>

\[2\]

Wikipedia contributors, “Random matrix — Wikipedia, the free encyclopedia.” 2026. Available: <https://en.wikipedia.org/wiki/Random_matrix>

Back to top
