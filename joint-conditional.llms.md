# Joint and conditional distributions

Code

- [Show All Code](javascript:void(0))

- [Hide All Code](javascript:void(0))

- 

  ------------------------------------------------------------------------

- [View Source](javascript:void(0))

Published

Last modified: 2027-01-01 21:43:36 (PST)

# 1 Joint distributions and marginalization

> **NOTE:**
>
> **Definition 1 (Jointly distributed random variables)** [Random variables](random-variables.llms.md#def-random-variable) $X_1, \ldots, X_n$ are **jointly distributed** when they are defined on the same [sample space](probability-basics.llms.md#def-sample-space) $\Omega$:
>
> $$X_i : \Omega\to \mathbb{R}\quad \text{for every } i \in {\mathopen{}\left\{1, \ldots, n\right\}\mathclose{}}.
> \tag{1}$$
>
> Then an [event](probability-basics.llms.md#def-event) about several of them at once, such as $\{X_1 \le x_1\} \cap \{X_2 \le x_2\}$, has a [probability](probability-basics.llms.md#def-probability).

> **NOTE:**
>
> *Remark*. We write $\Pr(X \in A, Y \in B)$ for $\Pr(\{X \in A\} \cap \{Y \in B\})$, and similarly for more variables.

> **NOTE:**
>
> **Example 1 (The first flip and the total)**
>
> In [Example: Number of heads in two coin flips](random-variables.llms.md#exm-random-variable), let $X_1$ indicate heads on the first flip (as in [Example: The first of two coin flips](random-variables.llms.md#exm-bernoulli-pmf)), and let $X$ be the total number of heads. Both are [functions](https://morrison-lab.github.io/mcs/chapters/functions.html#def-function) on the same [sample space](probability-basics.llms.md#def-sample-space), ${\mathopen{}\left\{HH, HT, TH, TT\right\}\mathclose{}}$, so they are [jointly distributed](#def-jointly-distributed). For example:
>
> $$\begin{aligned}
> \Pr(X_1 = 1, X = 1)
> &= \Pr({\mathopen{}\left\{HH, HT\right\}\mathclose{}} \cap {\mathopen{}\left\{HT, TH\right\}\mathclose{}}) \\
> &= \Pr({\mathopen{}\left\{HT\right\}\mathclose{}}) \\
> &= \tfrac{1}{4}
> \end{aligned}$$

> **NOTE:**
>
> **Definition 2 (Joint distribution)** The **joint distribution** of [jointly distributed](#def-jointly-distributed) random variables $X_1, \ldots, X_n$ is the [function](https://morrison-lab.github.io/mcs/chapters/functions.html#def-function) that assigns to each [set](https://morrison-lab.github.io/mcs/chapters/sets.html#def-set) $A \subseteq \mathbb{R}^n$ for which $\{(X_1, \ldots, X_n) \in A\}$ is an [event](probability-basics.llms.md#def-event) the [probability](probability-basics.llms.md#def-probability) ${\Pr\mathopen{}\left((X_1, \ldots, X_n) \in A\right)\mathclose{}}$ of that event [\[1\]](#ref-wikipedia_joint_probability_distribution):
>
> $$\mathbb{P}_{X_1, \ldots, X_n}(A) \stackrel{\text{def}}{=}{\Pr\mathopen{}\left((X_1, \ldots, X_n) \in A\right)\mathclose{}}.
> \tag{2}$$

> **NOTE:**
>
> **Example 2 (Joint distribution of the first flip and the total)** In [Example 1](#exm-jointly-distributed), the [joint distribution](#def-joint-distribution) of $X_1$ and $X$ assigns to the [set](https://morrison-lab.github.io/mcs/chapters/sets.html#def-set) $A = {\mathopen{}\left\{(x_1, x) : x_1 = 1,\, x \ge 1\right\}\mathclose{}}$ the [probability](probability-basics.llms.md#def-probability)
>
> $$\begin{aligned}
> \Pr((X_1, X) \in A)
> &= \Pr({\mathopen{}\left\{HH, HT\right\}\mathclose{}}) \\
> &= \tfrac{1}{2}
> \end{aligned}$$
>
> since the first flip is heads exactly on $HH$ and $HT$, and each of those [outcomes](probability-basics.llms.md#def-experiment-outcome) has at least one head.

> **NOTE:**
>
> **Theorem 1 (A joint distribution is determined by its rectangle probabilities)** If [jointly distributed](#def-jointly-distributed) random variables $X_1, \ldots, X_n$, and jointly distributed random variables $Y_1, \ldots, Y_n$, satisfy
>
> $$\Pr(X_1 \in A_1, \ldots, X_n \in A_n) = \Pr(Y_1 \in A_1, \ldots, Y_n \in A_n)$$
>
> [for all](https://morrison-lab.github.io/mcs/chapters/predicates-quantifiers.html#def-universal-quantifier) [sets](https://morrison-lab.github.io/mcs/chapters/sets.html#def-set) $A_1, \ldots, A_n$ of [real numbers](https://morrison-lab.github.io/mcs/chapters/sets.html#def-real-numbers) for which these are [events](probability-basics.llms.md#def-event), then $(X_1, \ldots, X_n)$ and $(Y_1, \ldots, Y_n)$ have the same [joint distribution](#def-joint-distribution).

> **NOTE:**
>
> *Remark*. The [proof](https://morrison-lab.github.io/mcs/chapters/direct-proof.html#def-proof) needs [measure](https://morrison-lab.github.io/mds/measures-measure-spaces.html#def-measure) theory beyond these notes: the [sets](https://morrison-lab.github.io/mcs/chapters/sets.html#def-set) $A_1 \times \cdots \times A_n$ form a $\pi$-system, and two [probability measures](https://morrison-lab.github.io/mds/measures-measure-spaces.html#def-probability-measure) that agree on a $\pi$-system agree on the $\sigma$-algebra it generates [\[2\]](#ref-billingsley1995probability).

> **NOTE:**
>
> **Definition 3 (Joint probability mass function (joint PMF))**
>
> The **joint probability mass function** (**joint PMF**) of [jointly distributed](#def-jointly-distributed) [discrete random variables](random-variables.llms.md#def-discrete-rv) $X_1, \ldots, X_n$ is the [function](https://morrison-lab.github.io/mcs/chapters/functions.html#def-function) that gives, at each [tuple](https://morrison-lab.github.io/mcs/chapters/cartesian-products.html#def-tuple) $(x_1, \ldots, x_n)$ of [real numbers](https://morrison-lab.github.io/mcs/chapters/sets.html#def-real-numbers), the [probability](probability-basics.llms.md#def-probability) that every $X_i$ takes the value $x_i$ [\[1\]](#ref-wikipedia_joint_probability_distribution):
>
> $$\mathbb{P}(X_1=x_1, \ldots, X_n = x_n) \stackrel{\text{def}}{=}\Pr({\mathopen{}\left\{X_1 = x_1\right\}\mathclose{}} \cap \cdots \cap {\mathopen{}\left\{X_n = x_n\right\}\mathclose{}})
> \tag{3}$$
>
> For two variables $X$ and $Y$, the joint PMF $\mathbb{P}(X = x,\, Y = y)$ is the probability that $X$ takes the value $x$ and $Y$ takes the value $y$.

> **NOTE:**
>
> **Example 3 (Joint PMF of the first flip and the total)** Continuing [Example 1](#exm-jointly-distributed), each [outcome](probability-basics.llms.md#def-experiment-outcome) of the two flips fixes both $X_1$ and $X$, so the [joint PMF](#def-joint-pmf) puts [probability](probability-basics.llms.md#def-probability) $1/4$ on each outcome’s [pair](https://morrison-lab.github.io/mcs/chapters/cartesian-products.html#def-ordered-pair) of values:
>
> |           |   $X = 0$    |   $X = 1$    |   $X = 2$    |
> |:---------:|:------------:|:------------:|:------------:|
> | $X_1 = 0$ | $1/4$ ($TT$) | $1/4$ ($TH$) |     $0$      |
> | $X_1 = 1$ |     $0$      | $1/4$ ($HT$) | $1/4$ ($HH$) |

> **NOTE:**
>
> **Example 4 (Joint PMF of three shuffled cards)**
>
> Shuffle three cards that carry the numbers 1, 2, and 3, and let $X_i$ be the number on the $i$th card from the top. The six orders of the cards are equally likely. So the [joint PMF](#def-joint-pmf) of the three numbers is:
>
> $$\mathbb{P}(X_1 = x_1, X_2 = x_2, X_3 = x_3) =
> \begin{cases}
> \tfrac{1}{6}, & {\mathopen{}\left\{x_1, x_2, x_3\right\}\mathclose{}} = {\mathopen{}\left\{1, 2, 3\right\}\mathclose{}} \\
> 0, & \text{otherwise}
> \end{cases}
> \tag{4}$$
>
> The order $(2, 3, 1)$ has [probability](probability-basics.llms.md#def-probability) $\frac{1}{6}$. The [tuple](https://morrison-lab.github.io/mcs/chapters/cartesian-products.html#def-tuple) $(2, 2, 1)$ has probability $0$, because no number is on two cards.

> **NOTE:**
>
> **Definition 4 (Marginal distribution)** The **marginal distribution** of one of several [jointly distributed](#def-jointly-distributed) random variables $X_1, \ldots, X_n$ is the [distribution](random-variables.llms.md#def-distribution) of that variable by itself (its [CDF](cumulative-distributions.llms.md#def-cdf), and its [PMF](random-variables.llms.md#def-pmf) or [density](random-variables.llms.md#def-pdf)), whatever values the others take [\[3\]](#ref-wikipedia_marginal_distribution), [\[4\]](#ref-wiktionary_marginal_distribution). For $X_i$ and each [set](https://morrison-lab.github.io/mcs/chapters/sets.html#def-set) $A \subseteq \mathbb{R}$ for which $\{X_i \in A\}$ is an [event](probability-basics.llms.md#def-event):
>
> $$\mathbb{P}_{X_i}(A) = {\Pr\mathopen{}\left(X_i \in A \text{ and } X_j \in \mathbb{R}\text{ for every } j \ne i\right)\mathclose{}}.
> \tag{5}$$

> **NOTE:**
>
> *Remark*. The word “marginal” only says that the other variables are being set aside; the [marginal distribution](#def-marginal) of $X$ is the same object as the [distribution](random-variables.llms.md#def-distribution) of $X$.

> **NOTE:**
>
> **Example 5 (Marginal distribution of the total)** In [Example 3](#exm-joint-pmf), the [marginal distribution](#def-marginal) of the total $X$ is the [PMF](random-variables.llms.md#def-pmf) of [Example: PMF of the number of heads](random-variables.llms.md#exm-pmf): $\mathbb{P}(X = 0) = 1/4$, $\mathbb{P}(X = 1) = 1/2$, $\mathbb{P}(X = 2) = 1/4$.

> **NOTE:**
>
> **Theorem 2 (Marginal PMF from a joint PMF)**
>
> If $X$ and $Y$ are [jointly distributed](#def-jointly-distributed) [discrete random variables](random-variables.llms.md#def-discrete-rv), then for every $x$, the [marginal](#def-marginal) [probability](probability-basics.llms.md#def-probability) $\mathbb{P}(X = x)$ is the [sum](https://morrison-lab.github.io/mds/algebra-sums.html#def-summation) of the [joint PMF](#def-joint-pmf) $\mathbb{P}(X = x,\, Y = y)$ over the values $y$ of $Y$:
>
> $$\mathbb{P}(X = x) = \sum_{y \in \mathcal{R}(Y)} \mathbb{P}(X = x,\, Y = y) \tag{6}$$

> **NOTE:**
>
> *Proof*. The [event](probability-basics.llms.md#def-event) $\{X = x\}$ is the [disjoint](https://morrison-lab.github.io/mcs/chapters/set-operations.html#def-disjoint-sets) [union](https://morrison-lab.github.io/mcs/chapters/set-operations.html#def-union) of the events $\{X = x\} \cap \{Y = y\}$ over the [countably many](https://morrison-lab.github.io/mcs/chapters/cardinality.html#def-countable-set) values $y \in \mathcal{R}(Y)$, so:
>
> $$\begin{aligned}
> \mathbb{P}(X = x)
> &= {\Pr\mathopen{}\left(\bigcup_{y \in \mathcal{R}(Y)} \mathopen{}\left(\{X = x\} \cap \{Y = y\}\right)\mathclose{}\right)\mathclose{}}
> && \text{(the events partition } \{X = x\} \text{)} \\
> &= \sum_{y \in \mathcal{R}(Y)} \Pr(\{X = x\} \cap \{Y = y\})
> && \text{(countable additivity)} \\
> &= \sum_{y \in \mathcal{R}(Y)} \mathbb{P}(X = x,\, Y = y)
> && \text{(definition of the joint PMF)}
> \end{aligned}$$

> **NOTE:**
>
> **Example 6 (Summing a row of the joint PMF)**
>
> In [Example 3](#exm-joint-pmf), summing the $X_1 = 1$ row:
>
> $$\begin{aligned}
> \mathbb{P}(X_1 = 1)
> &= \sum_{x = 0}^{2} \mathbb{P}(X_1 = 1, X = x)
> && \text{(marginal PMF)} \\
> &= 0 + \tfrac{1}{4} + \tfrac{1}{4}
> && \text{(read the table)} \\
> &= \tfrac{1}{2}
> && \text{(add)}
> \end{aligned}
> \tag{7}$$
>
> which matches $X_1 \sim \operatorname{Ber}(1/2)$ from [Example: The first of two coin flips](random-variables.llms.md#exm-bernoulli-pmf).

> **NOTE:**
>
> **Example 7 (Origin and cylinder count of a random car model)** Pick one of the models of the Auto data from the [car model](probability-basics.llms.md#exm-random-experiment) example [at random](probability-basics.llms.md#def-random-choice). Let $X$ be the region it comes from, and let $Y$ be its number of cylinders. The data code the regions as 1 (America), 2 (Europe), and 3 (Japan).
>
> Each model has the same [probability](probability-basics.llms.md#def-probability). So the [joint PMF](#def-joint-pmf) at a [pair](https://morrison-lab.github.io/mcs/chapters/cartesian-products.html#def-ordered-pair) of values is the share of the models that have both. The code computes the joint PMF, and then adds up its values for each region and for each cylinder count:
>
> ## Python
>
> Show code
>
> ``` python
> import pandas as pd
>
> regions = {1: "America", 2: "Europe", 3: "Japan"}
> auto = pd.read_csv("data/auto.csv")
> auto["region"] = auto["origin"].map(regions)
> joint = pd.crosstab(auto["region"], auto["cylinders"], normalize=True)
> with_sums = joint.copy()
> with_sums["Sum"] = joint.sum(axis=1)
> with_sums.loc["Sum"] = with_sums.sum()
> print(with_sums.round(3).to_string())
> #> cylinders     3      4      5      6      8    Sum
> #> region                                            
> #> America    0.00  0.176  0.000  0.186  0.263  0.625
> #> Europe     0.00  0.156  0.008  0.010  0.000  0.173
> #> Japan      0.01  0.176  0.000  0.015  0.000  0.202
> #> Sum        0.01  0.508  0.008  0.212  0.263  1.000
> ```
>
> ## R
>
> Show code
>
> ``` downlit
> regions <- c("America", "Europe", "Japan")
> auto <- readr::read_csv("data/auto.csv", show_col_types = FALSE) |>
>   dplyr::mutate(region = regions[origin])
> joint <- auto |>
>   dplyr::select(region, cylinders) |>
>   table() |>
>   proportions()
> with_sums <- addmargins(joint)
> round(with_sums, 3)
> #>          cylinders
> #> region        3     4     5     6     8   Sum
> #>   America 0.000 0.176 0.000 0.186 0.263 0.625
> #>   Europe  0.000 0.156 0.008 0.010 0.000 0.173
> #>   Japan   0.010 0.176 0.000 0.015 0.000 0.202
> #>   Sum     0.010 0.508 0.008 0.212 0.263 1.000
> ```
>
> [Theorem 2](#thm-marginal-pmf) says what the [sums](https://morrison-lab.github.io/mds/algebra-sums.html#def-summation) are. The sums over the cylinder counts are the [marginal](#def-marginal) [PMF](random-variables.llms.md#def-pmf) of $X$, and the sums over the regions are the marginal PMF of $Y$. For example, the entries for America add up to
>
> $$\mathbb{P}(X = \text{America}) \approx 0.625.
> \tag{8}$$
>
> Only one of the entries for eight cylinders is positive, because every eight-cylinder model in the data is American. So the marginal PMF of $Y$ at 8 equals that entry, about 0.263. [Figure 1](#fig-joint-pmf-auto) shows the whole joint PMF.
>
> > **NOTE:**
> >
> > Show code
> >
> > ``` python
> > import matplotlib.pyplot as plt
> > import numpy as np
> >
> > column_places = np.arange(joint.shape[1])
> > row_places = np.arange(joint.shape[0])
> > fig, ax = plt.subplots(figsize=(6, 3.4), layout="constrained")
> > image = ax.imshow(joint, cmap="Blues", vmin=0, vmax=0.4, aspect="auto")
> > for (row, column), value in np.ndenumerate(joint):
> >     note = ax.text(column, row, f"{value:.3f}", ha="center", va="center")
> > ticks_x = ax.set_xticks(column_places, joint.columns)
> > ticks_y = ax.set_yticks(row_places, joint.index)
> > ax.set_xlabel("number of cylinders")
> > ax.set_ylabel("region")
> > plt.show()
> > ```
> >
> > Show code
> >
> > ``` downlit
> > cells <- joint |>
> >   tibble::as_tibble(n = "probability") |>
> >   dplyr::mutate(
> >     value = sprintf("%.3f", probability)
> >   )
> > cylinders_label <- "number of cylinders"
> > region_label <- "region"
> > no_grid <- ggplot2::element_blank()
> >
> > cells |>
> >   ggplot2::ggplot() +
> >   ggplot2::aes(
> >     x = cylinders,
> >     y = region,
> >     fill = probability
> >   ) +
> >   ggplot2::geom_tile() +
> >   ggplot2::geom_text(ggplot2::aes(label = value)) +
> >   ggplot2::scale_fill_gradient(
> >     low = "#F7FBFF",
> >     high = "#6BAED6",
> >     guide = "none"
> >   ) +
> >   ggplot2::scale_y_discrete(limits = rev) +
> >   ggplot2::xlab(cylinders_label) +
> >   ggplot2::ylab(region_label) +
> >   ggplot2::theme_minimal() +
> >   ggplot2::theme(panel.grid = no_grid)
> > ```
> >
> > ## Python
> >
> > [![Grid with three regions as rows and the cylinder counts 3, 4, 5, 6 and 8 as columns. Each cell shows its probability and is darker the larger it is. The darkest cell is America with 8 cylinders, 0.263. America with 4 or 6 cylinders, Europe with 4 and Japan with 4 are each between 0.15 and 0.19. Every other cell is below 0.02, and six of them are 0.](joint-conditional_files/figure-html/joint-pmf-auto-py-1.png)](joint-conditional_files/figure-html/joint-pmf-auto-py-1.png "Figure 1: The joint PMF of the region and the number of cylinders in this example. The fifteen cells add up to 1.")
> >
> > ## R
> >
> > [![Grid with three regions as rows and the cylinder counts 3, 4, 5, 6 and 8 as columns. Each cell shows its probability and is darker the larger it is. The darkest cell is America with 8 cylinders, 0.263. America with 4 or 6 cylinders, Europe with 4 and Japan with 4 are each between 0.15 and 0.19. Every other cell is below 0.02, and six of them are 0.](joint-conditional_files/figure-html/joint-pmf-auto-r-3.png)](joint-conditional_files/figure-html/joint-pmf-auto-r-3.png "Figure 1: The joint PMF of the region and the number of cylinders in this example. The fifteen cells add up to 1.")
> >
> > Figure 1: The [joint PMF](#def-joint-pmf) of the region and the number of cylinders in this example. The fifteen cells add up to 1.

> **NOTE:**
>
> **Definition 5 (Joint probability density function (joint density))**
>
> Let $X_1, \ldots, X_n$ be [jointly distributed](#def-jointly-distributed) [continuous random variables](random-variables.llms.md#def-continuous-rv). A **joint probability density function** (**joint density**) of $X_1, \ldots, X_n$ is a [function](https://morrison-lab.github.io/mcs/chapters/functions.html#def-function) $\mathbb{f}_{X_1, \ldots, X_n}$ on $\mathbb{R}^n$ that satisfies [\[1\]](#ref-wikipedia_joint_probability_distribution):
>
> - $\mathbb{f}_{X_1, \ldots, X_n}(x_1, \ldots, x_n) \ge 0$ [for every](https://morrison-lab.github.io/mcs/chapters/predicates-quantifiers.html#def-universal-quantifier) $(x_1, \ldots, x_n)$.
>
> - The [integral](https://morrison-lab.github.io/mds/measures-integrals.html#def-integral) of $\mathbb{f}_{X_1, \ldots, X_n}$ over any region $A \subseteq \mathbb{R}^n$ is the [probability](probability-basics.llms.md#def-probability) that the [tuple](https://morrison-lab.github.io/mcs/chapters/cartesian-products.html#def-tuple) $(X_1, \ldots, X_n)$ falls in $A$:
>
>   $${\Pr\mathopen{}\left((X_1, \ldots, X_n) \in A\right)\mathclose{}} = \int_A \mathbb{f}_{X_1, \ldots, X_n}(x_1, \ldots, x_n)\,dx_1 \cdots dx_n \tag{9}$$
>
> The value $\mathbb{f}_{X_1, \ldots, X_n}(x_1, \ldots, x_n)$ is also [denoted](https://morrison-lab.github.io/mcs/chapters/expressions-algorithms.html#def-denotes) $\mathbb{p}(X_1=x_1, \ldots, X_n = x_n)$.
>
> For two variables $X$ and $Y$, the tuple is the [pair](https://morrison-lab.github.io/mcs/chapters/cartesian-products.html#def-ordered-pair) $(X, Y)$, $A$ is a region of the plane $\mathbb{R}^2$, and the integral is $\iint_A \mathbb{f}_{X,Y}(x, y)\,dx\,dy$. Their joint density $\mathbb{f}_{X,Y}(x, y)$ is also denoted $\mathbb{p}(X = x,\, Y = y)$.

> **NOTE:**
>
> *Remark*. As with [events](probability-basics.llms.md#def-event), a fully rigorous version restricts $A$ to a designated [collection](https://morrison-lab.github.io/mcs/chapters/subsets.html#def-collection) of regions; every region that arises in these notes is in it.

> **NOTE:**
>
> **Example 8 (A joint density on a triangle)**
>
> Let $(X, Y)$ be a [pair](https://morrison-lab.github.io/mcs/chapters/cartesian-products.html#def-ordered-pair) of [random](notation.llms.md#def-random) numbers between 0 and 1, where $X$ is never larger than $Y$. Let their [joint density](#def-joint-pdf) be:
>
> $$\mathbb{f}_{X,Y}(x, y) = \begin{cases}
> 2, & y \in \mathopen{}\left[0, 1\right]\mathclose{} \text{ and } x \in \mathopen{}\left[0, y\right]\mathclose{} \\
> 0, & \text{otherwise}
> \end{cases}
> \tag{10}$$
>
> The joint density is 2 on a triangle with area $\frac{1}{2}$. So the whole plane has [probability](probability-basics.llms.md#def-probability) $2 \cdot\frac{1}{2} = 1$.
>
> The probability that both numbers are at most $\frac{1}{2}$ is 2 times the area of the darker triangle in [Figure 2](#fig-exm-joint-pdf):
>
> $$\begin{aligned}
> {\Pr\mathopen{}\left(X \le \tfrac{1}{2}, Y \le \tfrac{1}{2}\right)\mathclose{}}
> &= 2 \cdot\tfrac{1}{8} \\
> &= \tfrac{1}{4}
> \end{aligned}
> \tag{11}$$
>
> Show code
>
> ``` downlit
> triangles <- dplyr::tribble(
>   ~part, ~x, ~y,
>   "All", 0, 0,
>   "All", 0, 1,
>   "All", 1, 1,
>   "Half", 0, 0,
>   "Half", 0, 0.5,
>   "Half", 0.5, 0.5
> )
> part_colors <- c(
>   "All" = "#56B4E9",
>   "Half" = "#0072B2"
> )
>
> x_label <- "Value of X (x)"
> y_label <- "Value of Y (y)"
>
> triangle_plot <-
>   triangles |>
>   ggplot2::ggplot() +
>   ggplot2::aes(
>     x = x,
>     y = y,
>     fill = part
>   ) +
>   ggplot2::geom_polygon(show.legend = FALSE) +
>   ggplot2::scale_fill_manual(values = part_colors) +
>   ggplot2::coord_equal(
>     xlim = 0:1,
>     ylim = 0:1
>   ) +
>   ggplot2::labs(
>     x = x_label,
>     y = y_label
>   )
>
> print(triangle_plot)
> ```
>
> > **NOTE:**
> >
> > [![A unit square with x across and y up. The triangle above the diagonal from (0, 0) to (1, 1) is shaded. The smaller triangle in its lower left corner, with corners (0, 0), (0, 0.5) and (0.5, 0.5), is darker.](joint-conditional_files/figure-html/fig-exm-joint-pdf-1.png)](joint-conditional_files/figure-html/fig-exm-joint-pdf-1.png "Figure 2: The triangle where the joint density is 2. In the darker part, both numbers are at most one half")
> >
> > Figure 2: The triangle where the joint density is 2. In the darker part, both numbers are at most one half

> **NOTE:**
>
> **Example 9 (A joint density of three numbers from smallest to largest)**
>
> Let $X_1$, $X_2$, and $X_3$ be [random](notation.llms.md#def-random) numbers between 0 and 1, where $X_1$ is never larger than $X_2$, and $X_2$ is never larger than $X_3$. Let their [joint density](#def-joint-pdf) be:
>
> $$\mathbb{f}_{X_1,X_2,X_3}(x_1, x_2, x_3) = \begin{cases}
> 6, & 0 \le x_1 \le x_2 \le x_3 \le 1 \\
> 0, & \text{otherwise}
> \end{cases}
> \tag{12}$$
>
> For a number $b \in \mathopen{}\left[0, 1\right]\mathclose{}$, all three numbers are at most $b$ [exactly when](https://morrison-lab.github.io/mcs/chapters/propositional-logic.html#def-iff) the largest one, $X_3$, is at most $b$. The joint density is $6$ where the three values are in order, and $0$ elsewhere. So $x_1$ runs from $0$ to $x_2$, $x_2$ runs from $0$ to $x_3$, and $x_3$ runs from $0$ to $b$. The [probability](probability-basics.llms.md#def-probability) is then an [iterated integral](https://morrison-lab.github.io/mds/calculus-double-integrals.html#def-iterated-integral):
>
> $$\begin{aligned}
> {\Pr\mathopen{}\left(X_3 \le b\right)\mathclose{}}
> &= \int_0^b \int_0^{x_3} \int_0^{x_2} 6\,dx_1\,dx_2\,dx_3
> && \text{(definition of a joint density)} \\
> &= \int_0^b \int_0^{x_3} 6 x_2\,dx_2\,dx_3
> && \text{(integral over } x_1 \text{)} \\
> &= \int_0^b 3 x_3^2\,dx_3
> && \text{(integral over } x_2 \text{)} \\
> &= b^3
> && \text{(integral over } x_3 \text{)}
> \end{aligned}
> \tag{13}$$
>
> At $b = 1$ the probability is $1$, as the total probability must be. At $b = \frac{1}{2}$ the probability is $\frac{1}{8}$.
>
> [Figure 3](#fig-exm-joint-pdf-three) shows the probability at every $b$.
>
> Show code
>
> ``` downlit
> bound <- seq(0, 1, by = 0.01)
> bound_probs <-
>   tibble::tibble(bound) |>
>   dplyr::mutate(prob = bound^3)
> half_prob <-
>   bound_probs |>
>   dplyr::filter(dplyr::near(bound, 0.5))
>
> bound_label <- "Bound (b)"
> prob_label <- "Probability"
>
> bound_plot <-
>   bound_probs |>
>   ggplot2::ggplot() +
>   ggplot2::aes(
>     x = bound,
>     y = prob
>   ) +
>   ggplot2::geom_line() +
>   ggplot2::geom_point(
>     data = half_prob,
>     size = 3
>   ) +
>   ggplot2::labs(
>     x = bound_label,
>     y = prob_label
>   )
>
> print(bound_plot)
> ```
>
> > **NOTE:**
> >
> > [![A curve that starts at 0, stays close to 0 at first, and then rises ever faster to 1 at the bound 1. A dot on the curve marks the bound 0.5, at height 0.125.](joint-conditional_files/figure-html/fig-exm-joint-pdf-three-1.png)](joint-conditional_files/figure-html/fig-exm-joint-pdf-three-1.png "Figure 3: The probability that all three numbers are at most a bound. The dot marks the bound one half")
> >
> > Figure 3: The probability that all three numbers are at most a bound. The dot marks the bound one half

> **NOTE:**
>
> **Theorem 3 (Not every pair of continuous random variables has a joint density)**
>
> If $X$ is a [continuous random variable](random-variables.llms.md#def-continuous-rv), then the [pair](https://morrison-lab.github.io/mcs/chapters/cartesian-products.html#def-ordered-pair) $(X, X)$ has no [joint density](#def-joint-pdf). [For every](https://morrison-lab.github.io/mcs/chapters/predicates-quantifiers.html#def-universal-quantifier) non-negative [function](https://morrison-lab.github.io/mcs/chapters/functions.html#def-function) $h$ on $\mathbb{R}^2$, there is a region $A \subseteq \mathbb{R}^2$ with:
>
> $${\Pr\mathopen{}\left((X, X) \in A\right)\mathclose{}} \ne \iint_A h(x, y)\,dx\,dy \tag{14}$$

> **NOTE:**
>
> *Proof*. Suppose $\mathbb{f}_{X,X}$ were a [joint density](#def-joint-pdf) of $(X, X)$. Let $L = {\mathopen{}\left\{(x, y) : y = x\right\}\mathclose{}}$ be the diagonal line. Every [outcome](probability-basics.llms.md#def-experiment-outcome) $\omega$ has $X(\omega) = X(\omega)$, so ${\mathopen{}\left\{(X, X) \in L\right\}\mathclose{}} = \Omega$. For each $x$, the [function](https://morrison-lab.github.io/mcs/chapters/functions.html#def-function) $y \mapsto \text{1}_{y = x} \mathbb{f}_{X,X}(x, y)$ is $0$ except at $y = x$, so its [integral](https://morrison-lab.github.io/mds/measures-integrals.html#def-integral) over $y$ is $0$. Then:
>
> $$\begin{aligned}
> 1
> &= {\Pr\mathopen{}\left((X, X) \in L\right)\mathclose{}}
> && \text{(} \Pr(\Omega) = 1 \text{)} \\
> &= \iint_L \mathbb{f}_{X,X}(x, y)\,dx\,dy
> && \text{(definition of a joint density)} \\
> &= \int_{-\infty}^{\infty} \mathopen{}\left(\int_{-\infty}^{\infty} \text{1}_{y = x} \mathbb{f}_{X,X}(x, y)\,dy\right)\mathclose{}\,dx
> && \text{(Tonelli's theorem)} \\
> &= \int_{-\infty}^{\infty} 0\,dx
> && \text{(the inner integral is 0)} \\
> &= 0
> && \text{(integrate)}
> \end{aligned}
> \tag{15}$$
>
> The equality $1 = 0$ is a [contradiction](https://morrison-lab.github.io/mcs/chapters/equivalence-negation.html#def-contradiction). Tonelli’s [theorem](https://morrison-lab.github.io/mcs/chapters/direct-proof.html#def-theorem) allows the [iterated integral](https://morrison-lab.github.io/mds/calculus-double-integrals.html#def-iterated-integral) because $\mathbb{f}_{X,X} \ge 0$ ([Fubini–Tonelli theorem](https://morrison-lab.github.io/mds/calculus-double-integrals.html#thm-fubini-tonelli); Billingsley [\[2\]](#ref-billingsley1995probability), Theorem 18.3).

> **NOTE:**
>
> **Theorem 4 (Marginal density from a joint density)**
>
> If $X$ and $Y$ have [joint density](#def-joint-pdf) $\mathbb{f}_{X,Y}$, then the [integral](https://morrison-lab.github.io/mds/measures-integrals.html#def-integral) of $\mathbb{f}_{X,Y}$ over $y$ is a [density](random-variables.llms.md#def-pdf) $\mathbb{f}_X$ of $X$:
>
> $$\mathbb{f}_X(x) = \int_{-\infty}^{\infty} \mathbb{f}_{X,Y}(x, y)\,dy \tag{16}$$

> **NOTE:**
>
> *Proof*. For $a \le b$, the [event](probability-basics.llms.md#def-event) ${\mathopen{}\left\{X \in \mathopen{}\left[a, b\right]\mathclose{}\right\}\mathclose{}}$ is the event that $(X, Y)$ falls in the strip $\mathopen{}\left[a, b\right]\mathclose{} \times \mathbb{R}$. So:
>
> $$\begin{aligned}
> {\Pr\mathopen{}\left(X \in \mathopen{}\left[a, b\right]\mathclose{}\right)\mathclose{}}
> &= {\Pr\mathopen{}\left((X, Y) \in \mathopen{}\left[a, b\right]\mathclose{} \times \mathbb{R}\right)\mathclose{}}
> && \text{(same event)} \\
> &= \iint_{\mathopen{}\left[a, b\right]\mathclose{} \times \mathbb{R}} \mathbb{f}_{X,Y}(x, y)\,dx\,dy
> && \text{(joint density)} \\
> &= \int_a^b \mathopen{}\left(\int_{-\infty}^{\infty} \mathbb{f}_{X,Y}(x, y)\,dy\right)\mathclose{}\,dx
> && \text{(Tonelli's theorem)} \\
> &= \int_a^b \mathbb{f}_X(x)\,dx
> && \text{(definition of } \mathbb{f}_X \text{)}
> \end{aligned}
> \tag{17}$$
>
> Tonelli’s [theorem](https://morrison-lab.github.io/mcs/chapters/direct-proof.html#def-theorem) allows the [iterated integral](https://morrison-lab.github.io/mds/calculus-double-integrals.html#def-iterated-integral) because $\mathbb{f}_{X,Y} \ge 0$ ([Fubini–Tonelli theorem](https://morrison-lab.github.io/mds/calculus-double-integrals.html#thm-fubini-tonelli); Billingsley [\[2\]](#ref-billingsley1995probability), Theorem 18.3). So $\mathbb{f}_X$ meets [the definition of a density](random-variables.llms.md#def-pdf).

> **NOTE:**
>
> **Example 10 (Marginal densities on the triangle)**
>
> For the [joint density](#def-joint-pdf) of [Example 8](#exm-joint-pdf) and $x \in \mathopen{}\left[0, 1\right]\mathclose{}$, $\mathbb{f}_{X,Y}(x, y) = 2$ [exactly when](https://morrison-lab.github.io/mcs/chapters/propositional-logic.html#def-iff) $y \in \mathopen{}\left[x, 1\right]\mathclose{}$. So:
>
> $$\begin{aligned}
> \mathbb{f}_X(x)
> &= \int_{-\infty}^{\infty} \mathbb{f}_{X,Y}(x, y)\,dy
> && \text{(marginal density)} \\
> &= \int_x^1 2\,dy
> && \text{(density 2 for } y \in \mathopen{}\left[x, 1\right]\mathclose{} \text{, else 0)} \\
> &= 2(1 - x)
> && \text{(integrate)}
> \end{aligned}
> \tag{18}$$
>
> The same calculation with the roles swapped gives, for $y \in \mathopen{}\left[0, 1\right]\mathclose{}$:
>
> $$\begin{aligned}
> \mathbb{f}_Y(y) &= \int_0^y 2\,dx \\
> &= 2y
> \end{aligned}
> \tag{19}$$

> **NOTE:**
>
> **Definition 6 (Joint density-mass function)**
>
> Let $X$ be a [discrete random variable](random-variables.llms.md#def-discrete-rv) and $Y$ a [continuous random variable](random-variables.llms.md#def-continuous-rv), [jointly distributed](#def-jointly-distributed). A **joint density-mass function** of $X$ and $Y$, [denoted](https://morrison-lab.github.io/mcs/chapters/expressions-algorithms.html#def-denotes) $\mathbb{p}(X = x,\, Y = y)$, is a [function](https://morrison-lab.github.io/mcs/chapters/functions.html#def-function) $\mathbb{p}(X = x,\, Y = y) \ge 0$ that is a [probability mass](random-variables.llms.md#def-pmf) in $x$ and a [probability density](random-variables.llms.md#def-pdf) in $y$: for every $x$ and every [set](https://morrison-lab.github.io/mcs/chapters/sets.html#def-set) $B \subseteq \mathbb{R}$,
>
> $$\Pr(X = x,\, Y \in B) = \int_{B} \mathbb{p}(X = x,\, Y = y)\,dy
> \tag{20}$$

> **NOTE:**
>
> *Remark*.
>
> When $X$ is [continuous](random-variables.llms.md#def-continuous-rv) and $Y$ is [discrete](random-variables.llms.md#def-discrete-rv), the roles swap: $\Pr(X \in B,\, Y = y) = \int_B \mathbb{p}(X = x,\, Y = y)\,dx$.

> **NOTE:**
>
> **Corollary 1 (Marginal PMF from a joint density-mass function)**
>
> If $X$ and $Y$ have [joint density-mass function](#def-joint-density-mass) $\mathbb{p}(X = x,\, Y = y)$, then the [PMF](random-variables.llms.md#def-pmf) of $X$ at each $x$ is the [integral](https://morrison-lab.github.io/mds/measures-integrals.html#def-integral) of the joint density-mass function over $y$:
>
> $$\mathbb{P}(X = x) = \int_{-\infty}^{\infty} \mathbb{p}(X = x,\, Y = y)\,dy
> \tag{21}$$

> **NOTE:**
>
> *Proof*. Every [outcome](probability-basics.llms.md#def-experiment-outcome) has $Y(\omega) \in \mathbb{R}$, so the [event](probability-basics.llms.md#def-event) ${\mathopen{}\left\{Y \in \mathbb{R}\right\}\mathclose{}}$ is $\Omega$. Use the property that defines a [joint density-mass function](#def-joint-density-mass), with $B = \mathbb{R}$:
>
> $$\begin{aligned}
> \mathbb{P}(X = x)
> &= \Pr({\mathopen{}\left\{X = x\right\}\mathclose{}} \cap \Omega)
> && \text{(} {\mathopen{}\left\{X = x\right\}\mathclose{}} \subseteq \Omega\text{)} \\
> &= \Pr(X = x,\, Y \in \mathbb{R})
> && \text{(} {\mathopen{}\left\{Y \in \mathbb{R}\right\}\mathclose{}} = \Omega\text{)} \\
> &= \int_{-\infty}^{\infty} \mathbb{p}(X = x,\, Y = y)\,dy
> && \text{(joint density-mass function)}
> \end{aligned}
> \tag{22}$$

> **NOTE:**
>
> **Example 11 (A coin flip and a waiting time)**
>
> Let $\mathbb{p}(X = 0,\, Y = y) = 1/2$ for $y \in [0, 1]$, $\mathbb{p}(X = 1,\, Y = y) = 1/4$ for $y \in [0, 2]$, and $0$ otherwise. Integrating over $y$ gives $\mathbb{P}(X = 0) = 1/2$ and $\mathbb{P}(X = 1) = 1/2$, which add to 1. For example, the [probability](probability-basics.llms.md#def-probability) that $X = 1$ and $Y \le 1$ is:
>
> $$\begin{aligned}
> \Pr(X = 1,\, Y \le 1)
> &= \int_0^1 \tfrac{1}{4}\,dy \\
> &= \tfrac{1}{4}
> \end{aligned}
> \tag{23}$$

For a [discrete random variable](random-variables.llms.md#def-discrete-rv) $X$ taking values in $\mathbb{X}$, a **[probability mass function](random-variables.llms.md#def-pmf)** (PMF) $\mathbb{P}(x) : \mathbb{X} \to [0, 1]$ gives the [probability](probability-basics.llms.md#def-probability) that $X$ takes the value $x$:

$$\sum_{x \in \mathbb{X}} \mathbb{P}(x) = 1$$

The **[support](https://morrison-lab.github.io/mds/indicator-functions.html#def-support)** of the [distribution](random-variables.llms.md#def-distribution) is the [subset of](https://morrison-lab.github.io/mcs/chapters/subsets.html#def-subset) values where the probability is [strictly](https://morrison-lab.github.io/mds/algebra-basics.html#def-strict-inequality) positive: $\{x \in \mathbb{X} : \mathbb{P}(x) > 0\}$. When $\mathbb{X}$ is [finite](https://morrison-lab.github.io/mcs/chapters/cardinality.html#def-finite-set), $\mathbb{P}(x)$ can be written as a [vector](https://morrison-lab.github.io/lads/linear-algebra-vectors.html#def-real-coordinate-space) of probabilities.

For two [discrete variables](random-variables.llms.md#def-discrete-rv) $X \in \mathbb{X}$ and $Y \in \mathbb{Y}$, their **[joint probability distribution](#def-joint-distribution)** $\mathbb{P}(x, y) : \mathbb{X} \times \mathbb{Y} \to [0, 1]$ satisfies:

$$\sum_{x \in \mathbb{X}} \sum_{y \in \mathbb{Y}} \mathbb{P}(x, y) = 1$$

For two variables, the [joint probabilities](#def-joint-pmf) can be laid out in a [matrix](https://morrison-lab.github.io/lads/linear-algebra-matrices.html#def-matrix) or table. Summing across a [row](https://morrison-lab.github.io/lads/linear-algebra-matrices.html#def-matrix-row) or [column](https://morrison-lab.github.io/lads/linear-algebra-matrices.html#def-matrix-column) collapses that variable away, a process called **marginalization**:

$$\mathbb{P}(x) = \sum_{y \in \mathbb{Y}} \mathbb{P}(x, y), \qquad \mathbb{P}(y) = \sum_{x \in \mathbb{X}} \mathbb{P}(x, y)$$

The resulting distributions $\mathbb{P}(x)$ and $\mathbb{P}(y)$ are the **[marginal distributions](#def-marginal)** of $X$ and $Y$.

> **NOTE:**
>
> **Example 12 (Joint probabilities and marginalization)**
>
> Let $M$ be $1$ if a meteorite hits your house on a given day and $0$ if not. Let $D$ be $1$ if that day is a good day for you and $0$ if not. Suppose that 9 out of 10 days are good, so ${\mathbb{P}\mathopen{}\left(D = 1\right)\mathclose{}} = 0.9$. Suppose also that the [probability](probability-basics.llms.md#def-probability) of a meteorite hit is 1 in a million, so ${\mathbb{P}\mathopen{}\left(M = 1\right)\mathclose{}} = 10^{-6}$. [Table 1](#tbl-meteorite) gives the [joint probabilities](#def-joint-pmf), with the [marginal](#def-marginal) probabilities in its last [row](https://morrison-lab.github.io/lads/linear-algebra-matrices.html#def-matrix-row) and [column](https://morrison-lab.github.io/lads/linear-algebra-matrices.html#def-matrix-column):
>
> > **NOTE:**
> >
> > |  | $D = 0$ (bad day) | $D = 1$ (good day) | Marginal ${\mathbb{P}\mathopen{}\left(M = m\right)\mathclose{}}$ |
> > |:---|---:|---:|---:|
> > | $M = 0$ (no meteorite) | $0.09999902$ | $0.89999998$ | $0.999999$ |
> > | $M = 1$ (meteorite hit) | $0.00000098$ | $0.00000002$ | $0.000001$ |
> > | **Marginal** ${\mathbb{P}\mathopen{}\left(D = d\right)\mathclose{}}$ | $0.10000000$ | $0.90000000$ | $1.000000$ |
> >
> > Table 1: [Joint](#def-joint-pmf) and marginal probabilities of a meteorite hit ($M$) and a good day ($D$).
>
> The [sum](https://morrison-lab.github.io/mds/algebra-sums.html#def-summation) of each row is a marginal probability of $M$. The sum of each column is a marginal probability of $D$.
>
> If a meteorite hits your house, the [conditional probability](probability-basics.llms.md#def-conditional-prob) of a bad day is 98%:
>
> $$\begin{aligned}
> {{\mathbb{P}\mathopen{}\left(D = 0 \mid M = 1\right)\mathclose{}}}
> &= \frac{{\mathbb{P}\mathopen{}\left(M = 1,\, D = 0\right)\mathclose{}}}{{\mathbb{P}\mathopen{}\left(M = 1\right)\mathclose{}}}
> && \text{(conditional probability)}
> \\&= \frac{0.00000098}{0.000001}
> && \text{(entries of the table)}
> \\&= 0.98
> && \text{(divide)}
> \end{aligned}
> \tag{24}$$
>
> If you have a bad day, the conditional probability of a meteorite hit is about 1 in 100,000:
>
> $$\begin{aligned}
> {{\mathbb{P}\mathopen{}\left(M = 1 \mid D = 0\right)\mathclose{}}}
> &= \frac{{\mathbb{P}\mathopen{}\left(M = 1,\, D = 0\right)\mathclose{}}}{{\mathbb{P}\mathopen{}\left(D = 0\right)\mathclose{}}}
> && \text{(conditional probability)}
> \\&= \frac{0.00000098}{0.1}
> && \text{(entries of the table)}
> \\&= 0.0000098
> && \text{(divide)}
> \end{aligned}
> \tag{25}$$
>
> A bad day makes a meteorite hit about ten times as probable as on an average day. The hit is still very improbable, because hits are so rare: only about 1 in 100,000 bad days has one.
>
> > **NOTE:**
> >
> > [This example](#exm-meteorite) is adapted from the handout on [probability](probability-basics.llms.md#def-probability) in Hutchinson [\[5\]](#ref-hutchinson2024data471): the scenario, the numbers in [Table 1](#tbl-meteorite), and the two [conditional probabilities](probability-basics.llms.md#def-conditional-prob). The explanations are new.

Every rule developed for [discrete variables](random-variables.llms.md#def-discrete-rv) carries over to [continuous variables](random-variables.llms.md#def-continuous-rv) by replacing [sums](https://morrison-lab.github.io/mds/algebra-sums.html#def-summation) $\sum_{x \in \mathcal{R}(X)}$ with [integrals](https://morrison-lab.github.io/mds/measures-integrals.html#def-integral) $\int_{\mathcal{R}(X)} dx$. For example, marginalizing out $X$ from a [joint density](#def-joint-pdf) $\mathbb{p}(x, y)$ to find the [marginal density](#def-marginal) $\mathbb{p}(y)$ becomes:

$$\mathbb{p}(y) = \int_{\mathcal{R}(X)} \mathbb{p}(x, y)\,dx \tag{26}$$

# 2 Conditional distributions

> **NOTE:**
>
> **Definition 7 (Conditional probability mass function)**
>
> Let $X$ and $Y$ be [jointly distributed](#def-jointly-distributed) [discrete random variables](random-variables.llms.md#def-discrete-rv). For each value $x$ with ${\mathbb{P}\mathopen{}\left(X = x\right)\mathclose{}} > 0$, the **conditional probability mass function** of $Y$ given $X = x$ is:
>
> $${{\mathbb{P}\mathopen{}\left(Y = y \mid X = x\right)\mathclose{}}} \stackrel{\text{def}}{=}\frac{{\mathbb{P}\mathopen{}\left(X = x,\, Y = y\right)\mathclose{}}}{{\mathbb{P}\mathopen{}\left(X = x\right)\mathclose{}}}
> \tag{27}$$

> **NOTE:**
>
> **Example 13 (Conditional PMF from a vaccine trial)** The `vaccine` dataset in the `dobson` package (Dobson and Barnett [\[6\]](#ref-dobson4e), Table 9.6) records the responses in a flu vaccine trial: $X$ is treatment group (placebo or vaccine) and $Y$ is the level of response to treatment (small, moderate, or large).
>
> Show code
>
> ``` downlit
> response_levels <- c("small", "moderate", "large")
> vaccine_tab <-
>   dobson::vaccine |>
>   dplyr::mutate(response = factor(response, levels = response_levels)) |>
>   xtabs(frequency ~ treatment + response, data = _)
> vaccine_tab |>
>   as.data.frame.matrix() |>
>   pander::pander()
> ```
>
> |             | small | moderate | large |
> |:-----------:|:-----:|:--------:|:-----:|
> | **placebo** |  25   |    8     |   5   |
> | **vaccine** |   6   |    18    |  11   |
>
> Show code
>
> ``` downlit
> n_vaccine <- sum(vaccine_tab)
> n_placebo <- vaccine_tab["placebo", ] # nolint: base_subset_linter. A matrix.
> ```
>
> Choose one of the $n = 73$ trial participants [at random](probability-basics.llms.md#def-random-choice), and let $(X, Y)$ be that participant’s treatment and response. The [joint PMF](#def-joint-pmf) of $(X, Y)$ is then the table of frequencies divided by the total $n$ trial participants. By the [marginal PMF theorem](#thm-marginal-pmf), the [marginal](#def-marginal) [probability](probability-basics.llms.md#def-probability) ${\mathbb{P}\mathopen{}\left(X = \text{placebo}\right)\mathclose{}}$ is:
>
> $$\begin{aligned}
> &{\mathbb{P}\mathopen{}\left(X = \text{placebo}\right)\mathclose{}}
> \\&= {\mathbb{P}\mathopen{}\left(X = \text{placebo},\, Y = \text{small}\right)\mathclose{}}
> \\&\quad + {\mathbb{P}\mathopen{}\left(X = \text{placebo},\, Y = \text{moderate}\right)\mathclose{}}
> \\&\quad + {\mathbb{P}\mathopen{}\left(X = \text{placebo},\, Y = \text{large}\right)\mathclose{}}
> && \text{(marginal PMF)}
> \\&= \tfrac{25}{73}
> + \tfrac{8}{73}
> + \tfrac{5}{73}
> && \text{(read the table)}
> \\&= \tfrac{38}{73}
> && \text{(add)}
> \end{aligned}
> \tag{28}$$
>
> By [Definition 7](#def-cond-pmf), the [conditional PMF](#def-cond-pmf) of $Y$ given $X = \text{placebo}$ is:
>
> $$\begin{aligned}
> &{{\mathbb{P}\mathopen{}\left(Y = \text{small} \mid X = \text{placebo}\right)\mathclose{}}}
> \\&= \frac{{\mathbb{P}\mathopen{}\left(X = \text{placebo},\, Y = \text{small}\right)\mathclose{}}}{{\mathbb{P}\mathopen{}\left(X = \text{placebo}\right)\mathclose{}}}
> && \text{(conditional PMF)}
> \\&= \frac{25/73}{38/73}
> && \text{(substitute)}
> \\&= \frac{25}{38}
> && \text{(cancel } 73 \text{)}
> \end{aligned}
> \tag{29}$$
>
> [Figure 4](#fig-cond-pmf-vaccine) shows this conditional PMF next to the one for the vaccine group.
>
> > **NOTE:**
> >
> > Show code
> >
> > ``` downlit
> > cond_pmf_table <- prop.table(vaccine_tab, margin = 1)
> > cond_pmf <-
> >   cond_pmf_table |>
> >   as.data.frame() |>
> >   dplyr::rename(
> >     `response level y` = response,
> >     `Conditional probability, P(Y = y | treatment)` = Freq
> >   )
> >
> > cond_pmf |>
> >   ggplot2::ggplot() +
> >   ggplot2::aes(
> >     x = `response level y`,
> >     y = `Conditional probability, P(Y = y | treatment)`
> >   ) +
> >   ggplot2::geom_col() +
> >   ggplot2::facet_wrap(~treatment, labeller = ggplot2::label_both)
> > ```
> >
> > [![Two bar charts of response level. Small responses are most common under placebo, and moderate responses are most common under the vaccine.](joint-conditional_files/figure-html/cond-pmf-vaccine-plot-1.png)](joint-conditional_files/figure-html/cond-pmf-vaccine-plot-1.png "Figure 4: Conditional PMF of response level given treatment group")
> >
> > Figure 4: [Conditional PMF](#def-cond-pmf) of response level given treatment group

> **NOTE:**
>
> **Theorem 5 (Chain rule for a joint PMF: the joint PMF is a product of conditional probabilities)**
>
> Let $X_1, \ldots, X_n$ be $n \ge 2$ [jointly distributed](#def-jointly-distributed) [discrete random variables](random-variables.llms.md#def-discrete-rv), and let $(x_1, \ldots, x_n)$ be [real numbers](https://morrison-lab.github.io/mcs/chapters/sets.html#def-real-numbers) for which $\mathbb{P}(X_1 = x_1, \ldots, X_{n-1} = x_{n-1})$ is positive. The [joint PMF](#def-joint-pmf) $\mathbb{P}(X_1=x_1, \ldots, X_n = x_n)$ is the [probability](probability-basics.llms.md#def-probability) of the first value, times the [conditional probability](probability-basics.llms.md#def-conditional-prob) of each later value given all the values before it:
>
> $$\begin{aligned}
> &\mathbb{P}(X_1=x_1, \ldots, X_n = x_n) \\
> &= \mathbb{P}(X_1 = x_1) \prod_{i=2}^{n} {{\Pr\mathopen{}\left(X_i = x_i \mid X_1 = x_1, \ldots, X_{i-1} = x_{i-1}\right)\mathclose{}}}
> \end{aligned}
> \tag{30}$$

> **NOTE:**
>
> *Proof*. Let $A_i$ be the [event](probability-basics.llms.md#def-event) ${\mathopen{}\left\{X_i = x_i\right\}\mathclose{}}$. The [intersection](https://morrison-lab.github.io/mcs/chapters/set-operations.html#def-intersection) $A_1 \cap \cdots \cap A_{n-1}$ has a positive [probability](probability-basics.llms.md#def-probability), so [Theorem: Chain rule for several events: the probability of an intersection is a product of conditional probabilities](probability-basics.llms.md#thm-chain-rule-events) applies:
>
> $$\begin{aligned}
> &\mathbb{P}(X_1=x_1, \ldots, X_n = x_n) \\
> &= \Pr(A_1 \cap \cdots \cap A_n)
> && \text{(definition of the joint PMF)} \\
> &= \Pr(A_1) \prod_{i=2}^{n} {{\Pr\mathopen{}\left(A_i \mid A_1 \cap \cdots \cap A_{i-1}\right)\mathclose{}}}
> && \text{(chain rule for events)}
> \end{aligned}
> \tag{31}$$
>
> The event $A_1 \cap \cdots \cap A_{i-1}$ is ${\mathopen{}\left\{X_1 = x_1, \ldots, X_{i-1} = x_{i-1}\right\}\mathclose{}}$, so the last line is the right side of [Equation 30](#eq-chain-rule-joint-pmf).

> **NOTE:**
>
> **Example 14 (Three draws from an urn that gains a ball after each draw)**
>
> An urn holds one red ball and one blue ball. Draw a ball, where every ball is equally likely. Put the ball back, and add one more ball of the same color. Draw two more times in the same way, and let $X_i$ be $1$ when draw $i$ is red and $0$ when it is blue.
>
> Every draw depends on all the draws before it. After one red draw, the urn holds two red balls and one blue ball. After two red draws, it holds three red balls and one blue ball. So by [Theorem 5](#thm-chain-rule-joint-pmf), the order red, red, blue has this [probability](probability-basics.llms.md#def-probability):
>
> $$\begin{aligned}
> &\mathbb{P}(X_1 = 1, X_2 = 1, X_3 = 0) \\
> &= \mathbb{P}(X_1 = 1) \cdot{{\Pr\mathopen{}\left(X_2 = 1 \mid X_1 = 1\right)\mathclose{}}} \\
> &\quad \cdot{{\Pr\mathopen{}\left(X_3 = 0 \mid X_1 = 1, X_2 = 1\right)\mathclose{}}}
> && \text{(}\href{#thm-chain-rule-joint-pmf}{\text{Theorem~5}}\text{)} \\
> &= \frac{1}{2} \cdot\frac{2}{3} \cdot\frac{1}{4}
> && \text{(count the balls)} \\
> &= \frac{1}{12}
> && \text{(multiply)}
> \end{aligned}
> \tag{32}$$
>
> Now take the order blue, red, red. After the blue draw, the urn holds one red ball and two blue balls. After the red draw that follows, it holds two balls of each color. So the factors are $\frac{1}{2}$, $\frac{1}{3}$, and $\frac{2}{4}$. They also multiply to $\frac{1}{12}$.

> **NOTE:**
>
> **Exercise 1 (Three red draws in a row)**
>
> Draw three times from the urn of [Example 14](#exm-chain-rule-joint-pmf).
>
> What is the [probability](probability-basics.llms.md#def-probability) $\mathbb{P}(X_1 = 1, X_2 = 1, X_3 = 1)$ that every draw is red?

> **NOTE:**
>
> *Solution 1* (Three red draws in a row).
>
> Before the second draw, the urn holds two red balls and one blue ball. Before the third draw, it holds three red balls and one blue ball:
>
> $$\begin{aligned}
> &\mathbb{P}(X_1 = 1, X_2 = 1, X_3 = 1) \\
> &= \mathbb{P}(X_1 = 1) \cdot{{\Pr\mathopen{}\left(X_2 = 1 \mid X_1 = 1\right)\mathclose{}}} \\
> &\quad \cdot{{\Pr\mathopen{}\left(X_3 = 1 \mid X_1 = 1, X_2 = 1\right)\mathclose{}}}
> && \text{(}\href{#thm-chain-rule-joint-pmf}{\text{Theorem~5}}\text{)} \\
> &= \frac{1}{2} \cdot\frac{2}{3} \cdot\frac{3}{4}
> && \text{(count the balls)} \\
> &= \frac{1}{4}
> && \text{(multiply)}
> \end{aligned}
> \tag{33}$$
>
> Three flips of a fair coin all land heads with [probability](probability-basics.llms.md#def-probability) $\frac{1}{8}$, half as much.

> **NOTE:**
>
> **Definition 8 (Conditional probability density function)** Let $X$ and $Y$ be [jointly distributed](#def-jointly-distributed) [continuous random variables](random-variables.llms.md#def-continuous-rv) with [joint density](#def-joint-pdf) ${\mathbb{p}\mathopen{}\left(X = x,\, Y = y\right)\mathclose{}}$ and [marginal density](#thm-marginal-density) ${\mathbb{p}\mathopen{}\left(X = x\right)\mathclose{}}$. For each value $x$ with ${\mathbb{p}\mathopen{}\left(X = x\right)\mathclose{}} > 0$, the **conditional probability density function** of $Y$ given $X = x$ is [\[7\]](#ref-wikipedia_conditional_probability_density_function):
>
> $${{\mathbb{p}\mathopen{}\left(Y = y \mid X = x\right)\mathclose{}}} \stackrel{\text{def}}{=}\frac{{\mathbb{p}\mathopen{}\left(X = x,\, Y = y\right)\mathclose{}}}{{\mathbb{p}\mathopen{}\left(X = x\right)\mathclose{}}}
> \tag{34}$$

> **NOTE:**
>
> **Example 15 (Conditional PDF from a bivariate normal model of birthweight data)** The `birthweight` dataset in the `dobson` package (Dobson and Barnett [\[6\]](#ref-dobson4e), Table 2.3) records gestational age (weeks) and birthweight (grams) for 12 boys and 12 girls. Let $X$ be gestational age and $Y$ be birthweight, pooling both sexes into $n = 24$ observations.
>
> Show code
>
> ``` downlit
> birthweight <- dobson::birthweight
> ga <- c(
>   birthweight[["boys gestational age"]],
>   birthweight[["girls gestational age"]]
> )
> wt <- c(birthweight[["boys weight"]], birthweight[["girls weight"]])
> mu_x <- mean(ga)
> sigma_x <- sd(ga)
> mu_y <- mean(wt)
> sigma_y <- sd(wt)
> rho <- cor(ga, wt)
> beta <- cov(ga, wt) / var(ga)
> intercept <- mu_y - beta * mu_x
> x0 <- 40
> marg_dens_x0 <- dnorm(x0, mean = mu_x, sd = sigma_x)
> cond_mean <- intercept + beta * x0
> cond_mean_obs <- intercept + beta * ga
> cond_sd <- sigma_y * sqrt(1 - rho^2)
> parameter_names <- c("mu_x", "sigma_x", "mu_y", "sigma_y", "rho")
> parameter_values <- c(mu_x, sigma_x, mu_y, sigma_y, rho)
> parameter_values |>
>   round(4) |>
>   tibble::tibble(parameter = parameter_names, value = _) |>
>   pander::pander()
> ```
>
> | parameter | value  |
> |:---------:|:------:|
> |   mu_x    | 38.54  |
> |  sigma_x  | 1.817  |
> |   mu_y    |  2968  |
> |  sigma_y  | 282.1  |
> |    rho    | 0.7443 |
>
> Modeling $(X, Y)$ as bivariate normal with parameters set equal to these values computed from the data (they stand in for the parameters here): $\mu_X$ and $\mu_Y$ are the means of $X$ and $Y$, $\sigma^2_X$ and $\sigma^2_Y$ their [variances](variance-covariance.llms.md#def-variance), and $\rho$ their [correlation](covariance.llms.md#def-correlation) (the next page defines the last two). The [joint density](#def-joint-pdf) is (a standard [result](https://morrison-lab.github.io/mcs/chapters/direct-proof.html#def-result); e.g. Casella and Berger [\[8\]](#ref-CaseBerg01)):
>
> $${\mathbb{p}\mathopen{}\left(X=x,\,Y=y\right)\mathclose{}} = \frac{1}{2\pi\sigma_X\sigma_Y\sqrt{1-\rho^2}}
> \text{e}^{-\frac{1}{2(1-\rho^2)}
> \mathopen{}\left[\frac{(x-\mu_X)^2}{\sigma^2_X}
> - \frac{2\rho(x-\mu_X)(y-\mu_Y)}{\sigma_X\sigma_Y}
> + \frac{(y-\mu_Y)^2}{\sigma^2_Y}\right]\mathclose{}}
> \tag{35}$$
>
> A further standard fact about the bivariate normal (Casella and Berger [\[8\]](#ref-CaseBerg01)) is that the [marginal distribution](#def-marginal) of $X$ is [normal](random-variables.llms.md#def-normal), $X \sim {\operatorname{N}\mathopen{}\left(\mu_X, \sigma^2_X\right)\mathclose{}}$. At $x = 40$ weeks (a full-term pregnancy), $\mu_X = 38.5417$ and $\sigma_X = 1.8173$, so:
>
> $$\begin{aligned}
> {\mathbb{p}\mathopen{}\left(X=40\right)\mathclose{}} &= \frac{1}{\sigma_X\sqrt{2\pi}}
>   \text{e}^{-\frac{(40-\mu_X)^2}{2\sigma^2_X}}
> && \text{(normal density at } x = 40 \text{)}
> \\&= \frac{1}{1.8173\sqrt{2\pi}}
>   \text{e}^{-\frac{(40-38.5417)^2}{2(1.8173)^2}}
> && \text{(substitute } \mu_X \text{ and } \sigma_X \text{)}
> \\&\approx 0.1591
> && \text{(evaluate)}
> \end{aligned}
> \tag{36}$$
>
> The [conditional PDF](#def-cond-pdf) of $Y$ given $X = 40$ is the [ratio](https://morrison-lab.github.io/mds/algebra-sums.html#def-ratio) of the joint density to this [marginal density](#thm-marginal-density). Let $u$ and $v$ be the two standardized values:
>
> $$\begin{aligned}
> u &\stackrel{\text{def}}{=}\frac{40 - \mu_X}{\sigma_X} \\
> v &\stackrel{\text{def}}{=}\frac{y - \mu_Y}{\sigma_Y}
> \end{aligned}
> \tag{37}$$
>
> The constant factor of this ratio comes from the factors of [Equation 35](#eq-exm-cond-pdf-joint) and [Equation 36](#eq-exm-cond-pdf-marginal):
>
> $$\begin{aligned}
> \frac{1}{2\pi\sigma_X\sigma_Y\sqrt{1-\rho^2}} \bigg/ \frac{1}{\sigma_X\sqrt{2\pi}}
> &= \frac{\sigma_X\sqrt{2\pi}}{2\pi\sigma_X\sigma_Y\sqrt{1-\rho^2}}
> && \text{(invert and multiply)}
> \\&= \frac{1}{\sigma_Y\sqrt{2\pi(1-\rho^2)}}
> && \text{(cancel } \sigma_X\sqrt{2\pi} \text{)}
> \end{aligned}
> \tag{38}$$
>
> Its [exponent](https://morrison-lab.github.io/mds/algebra-basics.html#def-power-exponent) is the joint density’s exponent minus the marginal density’s:
>
> $$\begin{aligned}
> &-\frac{u^2 - 2\rho u v + v^2}{2(1-\rho^2)} + \frac{u^2}{2}
> \\&= \frac{-u^2 + 2\rho u v - v^2 + (1-\rho^2) u^2}{2(1-\rho^2)}
> && \text{(common denominator)}
> \\&= -\frac{v^2 - 2\rho u v + \rho^2 u^2}{2(1-\rho^2)}
> && \text{(collect the } u^2 \text{ terms)}
> \\&= -\frac{\mathopen{}\left(v - \rho u\right)\mathclose{}^2}{2(1-\rho^2)}
> && \text{(perfect square)}
> \end{aligned}
> \tag{39}$$
>
> The conditional PDF is therefore:
>
> $$\begin{aligned}
> &{{\mathbb{p}\mathopen{}\left(Y=y \mid X=40\right)\mathclose{}}}
> \\&= \frac{{\mathbb{p}\mathopen{}\left(X=40,\,Y=y\right)\mathclose{}}}{{\mathbb{p}\mathopen{}\left(X=40\right)\mathclose{}}}
> && \text{(conditional PDF)}
> \\&= \frac{1}{\sigma_Y\sqrt{2\pi(1-\rho^2)}}
>   \text{e}^{-\frac{\mathopen{}\left(v - \rho u\right)\mathclose{}^2}{2(1-\rho^2)}}
> && \text{(}\href{#eq-exm-cond-pdf-factor}{\text{Equation~38}}\text{, }\href{#eq-exm-cond-pdf-exponent}{\text{Equation~39}}\text{)}
> \\&= \frac{1}{\sigma_Y\sqrt{2\pi(1-\rho^2)}}
>   \text{e}^{-\frac{\mathopen{}\left(y - \mathopen{}\left[\mu_Y + \rho\frac{\sigma_Y}{\sigma_X}(40-\mu_X)\right]\mathclose{}\right)\mathclose{}^2}{2\sigma^2_Y(1-\rho^2)}}
> && \text{(substitute } u \text{ and } v \text{)}
> \end{aligned}
> \tag{40}$$
>
> This ratio is a [Gaussian density](random-variables.llms.md#def-normal). Its mean is shifted along the regression line, and its variance is $1 - \rho^2$ times the variance of $Y$.
>
> So $Y \mid X = 40 \sim {\operatorname{N}\mathopen{}\left(3136.15,\, 188.37^2\right)\mathclose{}}$: the conditional mean, 3136.15 g, is exactly the fitted regression line’s prediction at $x=40$ ($-1484.9846 + 115.5283 \times 40 = 3136.15$), matching `R`’s `lm(wt ~ ga)` fit directly:
>
> Show code
>
> ``` downlit
> pander::pander(coef(lm(wt ~ ga)))
> ```
>
> | (Intercept) |  ga   |
> |:-----------:|:-----:|
> |    -1485    | 115.5 |
>
> [Figure 5](#fig-cond-pdf-birthweight) draws this [conditional PDF](#def-cond-pdf) on its side at $x = 40$, over the data.
>
> > **NOTE:**
> >
> > Show code
> >
> > ``` downlit
> > # the curve's height is rescaled to span 1.5 weeks, so that it can be seen
> > wt_min <- cond_mean - 4 * cond_sd
> > wt_max <- cond_mean + 4 * cond_sd
> > wt_grid <- seq(wt_min, wt_max, length.out = 200)
> > cond_density <- dnorm(wt_grid, mean = cond_mean, sd = cond_sd)
> > peak_density <- max(cond_density)
> > cond_curve <- tibble::tibble(
> >   `gestational age (weeks)` = x0 + 1.5 * cond_density / peak_density,
> >   `birthweight (g)` = wt_grid
> > )
> > observed <- tibble::tibble(
> >   `gestational age (weeks)` = ga,
> >   `birthweight (g)` = wt
> > )
> >
> > observed |>
> >   ggplot2::ggplot() +
> >   ggplot2::aes(x = `gestational age (weeks)`, y = `birthweight (g)`) +
> >   ggplot2::geom_point() +
> >   ggplot2::geom_abline(
> >     intercept = intercept, slope = beta, linetype = "dashed"
> >   ) +
> >   ggplot2::geom_vline(xintercept = x0, color = "grey60") +
> >   ggplot2::geom_path(data = cond_curve, color = "#0072B2", linewidth = 1)
> > ```
> >
> > [![Scatter plot of birthweight against gestational age with a rising line. A bell curve drawn sideways from the 40-week line reaches farthest at the height where the rising line crosses 40 weeks.](joint-conditional_files/figure-html/cond-pdf-birthweight-plot-1.png)](joint-conditional_files/figure-html/cond-pdf-birthweight-plot-1.png "Figure 5: Conditional PDF of birthweight at 40 weeks, over the data")
> >
> > Figure 5: [Conditional PDF](#def-cond-pdf) of birthweight at 40 weeks, over the data

> **NOTE:**
>
> **Definition 9 (Conditional density with respect to a measure)**
>
> Let $X$ and $Y$ be [jointly distributed random variables](joint-conditional.llms.md#def-jointly-distributed), let $\mu$ and $\nu$ be $\sigma$-finite [measures](https://morrison-lab.github.io/mds/measures-measure-spaces.html#def-measure) on the [ranges](random-variables.llms.md#def-range) $\mathcal{R}(X)$ and $\mathcal{R}(Y)$, and let $\mathbb{p}(X = x,\, Y = y)$ be a [density](random-variables.llms.md#def-density-measure) of the [joint distribution](joint-conditional.llms.md#def-joint-distribution) of $X$ and $Y$ with respect to the [product measure](https://morrison-lab.github.io/mds/measures-product.html#def-product-measure) $\mu\otimes \nu$. Let $\mathbb{p}(X = x)$ [denote](https://morrison-lab.github.io/mcs/chapters/expressions-algorithms.html#def-denotes) the [integral](https://morrison-lab.github.io/mds/measures-integrals.html#def-integral) of $\mathbb{p}(X = x,\, Y = v)$ over $v$, $\int_{\mathcal{R}(Y)} \mathbb{p}(X = x,\, Y = v)\,d\nu(v)$. For each $x$ at which $\mathbb{p}(X = x)$ is positive and less than $\infty$, the **conditional density** of $Y$ given $X = x$ with respect to $\nu$ is the density of the joint distribution divided by $\mathbb{p}(X = x)$:
>
> $$\mathbb{p}(Y = y \mid X = x) \stackrel{\text{def}}{=}\frac{\mathbb{p}(X = x,\, Y = y)}{\mathbb{p}(X = x)} \tag{41}$$

> **NOTE:**
>
> **Example 16 (The waiting time, given the coin flip)**
>
> In the [coin flip and waiting time example](joint-conditional.llms.md#exm-joint-density-mass), $X$ is [discrete](random-variables.llms.md#def-discrete-rv) and $Y$ is [continuous](random-variables.llms.md#def-continuous-rv), so take [counting measure](https://morrison-lab.github.io/mds/measures-measure-spaces.html#def-counting-measure) for $\mu$ and [Lebesgue measure](https://morrison-lab.github.io/mds/measures-measure-spaces.html#def-lebesgue-measure) for $\nu$. The [joint density-mass function](joint-conditional.llms.md#def-joint-density-mass) is then a [density with respect to](random-variables.llms.md#def-density-measure) $\mu\otimes \nu$, and its [integral](https://morrison-lab.github.io/mds/measures-integrals.html#def-integral) over $y$ at $x = 1$ is as follows, because the [joint density](#def-joint-density-mass) there is $\tfrac{1}{4}$ on $[0, 2]$ and $0$ elsewhere:
>
> $$\begin{aligned}
> \mathbb{p}(X = 1)
> &= \int_{0}^{2} \tfrac{1}{4}\,dv
> && \text{(joint density)} \\
> &= \tfrac{1}{4} \cdot 2
> && \text{(integral of a constant over an interval)} \\
> &= \tfrac{1}{2}
> && \text{(multiply)}
> \end{aligned}
> \tag{42}$$
>
> So, by [Definition 9](#def-cond-density), the [conditional density](#def-cond-density) of $Y$ given $X = 1$ is:
>
> $$\begin{aligned}
> \mathbb{p}(Y = y \mid X = 1)
> &= \frac{1/4}{1/2}
> && \text{(divide the joint density by } \mathbb{p}(X = 1) \text{)} \\
> &= \tfrac{1}{2}
> && \text{(divide)}
> \end{aligned}
> \tag{43}$$
>
> for $y \in [0, 2]$, and $0$ elsewhere: given $X = 1$, $Y$ is uniform on $[0, 2]$. The same calculation at $x = 0$ gives the [density](random-variables.llms.md#def-pdf) $1$ on $[0, 1]$.

> **NOTE:**
>
> **Definition 10 (Conditional distribution)**
>
> Let $X$, $Y$, $\nu$ and $x$ be as in [Definition 9](#def-cond-density). The **conditional distribution** of $Y$ given $X = x$ is the [measure](https://morrison-lab.github.io/mds/measures-measure-spaces.html#def-measure) that gives each [measurable set](https://morrison-lab.github.io/mds/measures-measure-spaces.html#def-measurable-set) $A \subseteq \mathcal{R}(Y)$ the [integral](https://morrison-lab.github.io/mds/measures-integrals.html#def-integral) over $A$ of the [conditional density](#def-cond-density) $\mathbb{p}(Y = y \mid X = x)$ [\[9\]](#ref-wikipedia_conditional_distribution):
>
> $$\Pr(Y \in A \mid X = x) \stackrel{\text{def}}{=}\int_{A} \mathbb{p}(Y = y \mid X = x)\,d\nu(y) \tag{44}$$

> **NOTE:**
>
> **Example 17 (The chance of a short wait, given the coin flip)**
>
> In [Example 16](#exm-cond-density), given $X = 1$ the [conditional density](#def-cond-density) of $Y$ is $\tfrac{1}{2}$ on $[0, 2]$. So, by [Definition 10](#def-cond-distribution), the [probability](probability-basics.llms.md#def-probability) that $Y$ is at most $1$, given $X = 1$, is:
>
> $$\begin{aligned}
> \Pr(Y \in [0, 1] \mid X = 1)
> &= \int_{0}^{1} \tfrac{1}{2}\,dy
> && \text{(conditional distribution)} \\
> &= \tfrac{1}{2}
> && \text{(integral of a constant)}
> \end{aligned}
> \tag{45}$$

> **NOTE:**
>
> **Definition 11 (Integral against a conditional distribution)**
>
> Let $X$, $Y$, $\nu$ and $x$ be as in [Definition 9](#def-cond-density), and let $g$ be a [measurable function](https://morrison-lab.github.io/mds/measures-integrals.html#def-measurable-function) on $\mathcal{R}(Y)$. The **integral of** $g$ against the [conditional distribution](#def-cond-distribution) of $Y$ given $X = x$ is the [integral](https://morrison-lab.github.io/mds/measures-integrals.html#def-integral) of $g$ with respect to the [conditional distribution](#def-cond-distribution) of $Y$ given $X = x$, and is [denoted](https://morrison-lab.github.io/mcs/chapters/expressions-algorithms.html#def-denotes) by:
>
> $$\int_{\mathcal{R}(Y)} g(y) \, \Pr(Y \in dy \mid X = x) \tag{46}$$
>
> As in the [integral against a distribution](random-variables.llms.md#def-distribution-integral), $dy$ stands for a small [set](https://morrison-lab.github.io/mcs/chapters/sets.html#def-set) around $y$, and $\Pr(Y \in dy \mid X = x)$ [denotes](https://morrison-lab.github.io/mcs/chapters/expressions-algorithms.html#def-denotes) the [probability](probability-basics.llms.md#def-probability) that $Y$ lands in that set, given $X = x$.

> **NOTE:**
>
> **Example 18 (Integrating an indicator against the conditional distribution of the waiting time)**
>
> In [Example 17](#exm-cond-distribution), given $X = 1$, the [probability](probability-basics.llms.md#def-probability) that $Y$ is in $[0, 1]$ is $\tfrac{1}{2}$. Let $g(y) = {\mathbb{1}\mathopen{}\left(y \in [0, 1]\right)\mathclose{}}$, the [indicator function](https://morrison-lab.github.io/mds/indicator-functions.html#def-indicator-function) of $[0, 1]$. As in [Example: Integrating an indicator against the distribution of the number of heads](random-variables.llms.md#exm-distribution-integral), the [integral](#def-cond-distribution-integral) of an [indicator](https://morrison-lab.github.io/mds/indicator-functions.html#def-indicator-function) against the [conditional distribution](#def-cond-distribution) is the probability of its [set](https://morrison-lab.github.io/mcs/chapters/sets.html#def-set), here under the conditional distribution:
>
> $$\begin{aligned}
> &\int_{\mathcal{R}(Y)} {\mathbb{1}\mathopen{}\left(y \in [0, 1]\right)\mathclose{}} \, \Pr(Y \in dy \mid X = 1) \\
> &= \Pr(Y \in [0, 1] \mid X = 1)
> && \text{(integral of an indicator)} \\
> &= \tfrac{1}{2}
> && \text{(}\href{#eq-cond-distribution-coin}{\text{Equation~45}}\text{)}
> \end{aligned}
> \tag{47}$$

> **NOTE:**
>
> **Theorem 6 (An integral against the conditional distribution is an integral against the conditional density)**
>
> Let $X$, $Y$, $\nu$ and $x$ be as in [Definition 9](#def-cond-density), and let $g$ be a [measurable function](https://morrison-lab.github.io/mds/measures-integrals.html#def-measurable-function) on $\mathcal{R}(Y)$. Then the [integral](https://morrison-lab.github.io/mds/measures-integrals.html#def-integral) of $g$ against the [conditional distribution](#def-cond-distribution) of $Y$ given $X = x$ is the integral of $g$ times the [conditional density](#def-cond-density), against $\nu$, and one integral [converges absolutely](https://morrison-lab.github.io/mds/measures-integrals.html#def-absolutely-integrable) [exactly when](https://morrison-lab.github.io/mcs/chapters/propositional-logic.html#def-iff) the other does:
>
> $$\int_{\mathcal{R}(Y)} g(y) \, \Pr(Y \in dy \mid X = x)
> = \int_{\mathcal{R}(Y)} g(y) \, \mathbb{p}(Y = y \mid X = x) \, d\nu(y)
> \tag{48}$$

> **NOTE:**
>
> *Proof*. Let $A \subseteq \mathcal{R}(Y)$ be a [measurable set](https://morrison-lab.github.io/mds/measures-measure-spaces.html#def-measurable-set). The [integral](https://morrison-lab.github.io/mds/measures-integrals.html#def-integral) of its [indicator function](https://morrison-lab.github.io/mds/indicator-functions.html#def-indicator-function) against the [conditional distribution](#def-cond-distribution) is $\Pr(Y \in A \mid X = x)$, and so is its integral against $\mathbb{p}(Y = y \mid X = x) \, d\nu(y)$, by [Definition 10](#def-cond-distribution):
>
> $$\begin{aligned}
> &\int_{\mathcal{R}(Y)} {\mathbb{1}\mathopen{}\left(y \in A\right)\mathclose{}} \, \Pr(Y \in dy \mid X = x) \\
> &= \Pr(Y \in A \mid X = x)
> && \text{(integral of an indicator)} \\
> &= \int_{\mathcal{R}(Y)} {\mathbb{1}\mathopen{}\left(y \in A\right)\mathclose{}} \, \mathbb{p}(Y = y \mid X = x) \, d\nu(y)
> && \text{(conditional distribution)}
> \end{aligned}
> \tag{49}$$
>
> Integrals are linear and pass to increasing [limits](https://morrison-lab.github.io/mds/algebra-polynomials.html#def-sequence-limit), so they agree for every non-negative [measurable function](https://morrison-lab.github.io/mds/measures-integrals.html#def-measurable-function), and in particular for $g^{+}$ and $g^{-}$, the [positive part](https://morrison-lab.github.io/mds/algebra-basics.html#def-positive-negative-parts) and [negative part](https://morrison-lab.github.io/mds/algebra-basics.html#def-negative-part) of $g$. Taking $\mathopen{}\left|g\right|\mathclose{} = g^{+} + g^{-}$ shows that one integral [converges absolutely](https://morrison-lab.github.io/mds/measures-integrals.html#def-absolutely-integrable) [exactly when](https://morrison-lab.github.io/mcs/chapters/propositional-logic.html#def-iff) the other does, and taking $g = g^{+} - g^{-}$ gives [Equation 48](#eq-cond-distribution-integral). This proof follows the proof of [the density form of the expectation](expectation.llms.md#thm-expectation-density).

> **NOTE:**
>
> **Example 19 (Integrating the waiting time against its conditional distribution)**
>
> In [Example 16](#exm-cond-density), given $X = 1$ the [conditional density](#def-cond-density) of $Y$ is $\tfrac{1}{2}$ on $[0, 2]$ and $0$ elsewhere, with respect to [Lebesgue measure](https://morrison-lab.github.io/mds/measures-measure-spaces.html#def-lebesgue-measure). With $g(y) = y$, [Theorem 6](#thm-cond-distribution-integral) gives:
>
> $$\begin{aligned}
> \int_{\mathcal{R}(Y)} y \, \Pr(Y \in dy \mid X = 1)
> &= \int_{0}^{2} y \cdot\tfrac{1}{2} \, dy
> && \text{(conditional density)} \\
> &= \tfrac{1}{2} \cdot\frac{2^2 - 0^2}{2}
> && \text{(antiderivative } y^2/2 \text{)} \\
> &= \tfrac{1}{2} \cdot 2
> && \text{(arithmetic)} \\
> &= 1
> && \text{(multiply)}
> \end{aligned}
> \tag{50}$$

# Definitions on this page

- [Definition 1 (Jointly distributed random variables)](#def-jointly-distributed)
- [Definition 2 (Joint distribution)](#def-joint-distribution)
- [Definition 3 (Joint probability mass function (joint PMF))](#def-joint-pmf)
- [Definition 4 (Marginal distribution)](#def-marginal)
- [Definition 5 (Joint probability density function (joint density))](#def-joint-pdf)
- [Definition 6 (Joint density-mass function)](#def-joint-density-mass)
- [Definition 7 (Conditional probability mass function)](#def-cond-pmf)
- [Definition 8 (Conditional probability density function)](#def-cond-pdf)
- [Definition 9 (Conditional density with respect to a measure)](#def-cond-density)
- [Definition 10 (Conditional distribution)](#def-cond-distribution)
- [Definition 11 (Integral against a conditional distribution)](#def-cond-distribution-integral)

# References

\[1\]

Wikipedia contributors, “Joint probability distribution — Wikipedia, the free encyclopedia.” 2026. Available: <https://en.wikipedia.org/wiki/Joint_probability_distribution>

\[2\]

P. Billingsley, *Probability and measure*, 3rd ed. in Wiley series in probability and mathematical statistics. New York: Wiley, 1995.

\[3\]

Wikipedia contributors, “Marginal distribution — Wikipedia, the free encyclopedia.” 2026. Available: <https://en.wikipedia.org/wiki/Marginal_distribution>

\[4\]

Wiktionary contributors, “Marginal distribution — Wiktionary, the free dictionary.” 2026. Available: <https://en.wiktionary.org/wiki/marginal_distribution>

\[5\]

B. Hutchinson, “DATA 471/571: Machine learning.” Western Washington University, 2024.

\[6\]

A. J. Dobson and A. G. Barnett, *An introduction to generalized linear models*, 4th ed. CRC press, 2018. doi: [10.1201/9781315182780](https://doi.org/10.1201/9781315182780).

\[7\]

Wikipedia contributors, “Conditional probability density function — Wikipedia, the free encyclopedia.” 2026. Available: <https://en.wikipedia.org/wiki/Conditional_probability_density_function>

\[8\]

G. Casella and R. Berger, *Statistical inference*, 2nd ed. Cengage Learning, 2002. Available: <https://www.cengage.com/c/statistical-inference-2e-casella-berger/9780534243128/>

\[9\]

Wikipedia contributors, “Conditional probability distribution — Wikipedia, the free encyclopedia.” 2027. Available: <https://en.wikipedia.org/wiki/Conditional_distribution>

Back to top
