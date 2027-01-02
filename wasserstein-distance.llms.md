# Couplings and the Wasserstein Distance

Code

- [Show All Code](javascript:void(0))

- [Hide All Code](javascript:void(0))

- 

  ------------------------------------------------------------------------

- [View Source](javascript:void(0))

Published

Last modified: 2027-01-01 18:39:14 (PST)

# 1 Couplings

The [total variation distance](divergences.llms.md#def-tv-distance) and the [KL divergence](cross-entropy.llms.md#def-kl-divergence) compare the [probabilities](probability-basics.llms.md#def-probability) that two [distributions](random-variables.llms.md#def-distribution) give to the same values. Neither uses how far apart the values are. A [coupling](#def-coupling) matches the values of one distribution with the values of the other, so that the [distance](https://morrison-lab.github.io/lads/linear-algebra-orthogonality.html#def-euclidean-distance) between matched values can be measured.

> **NOTE:**
>
> **Definition 1 (Coupling)**
>
> Let $p$ and $q$ be two [distributions](random-variables.llms.md#def-distribution) on $\mathbb{R}$. A **coupling** of $p$ and $q$ is a [joint distribution](joint-conditional.llms.md#def-joint-distribution) of two [random variables](random-variables.llms.md#def-random-variable) $X$ and $Y$ whose [marginal distributions](joint-conditional.llms.md#def-marginal) are $p$ and $q$ [\[1\]](#ref-wikipedia_coupling). The [set](https://morrison-lab.github.io/mcs/chapters/sets.html#def-set) of all of them is:
>
> $${\Pi\mathopen{}\left(p, q\right)\mathclose{}} \stackrel{\text{def}}{=}{{\mathopen{}\left\{\mathbb{P}_{X, Y} : \mathbb{P}_X = p \text{ and } \mathbb{P}_Y = q\right\}\mathclose{}}}
> \tag{1}$$

> **NOTE:**
>
> **Example 1 (Two couplings of a fair coin and a biased coin)**
>
> Count heads as 1 and tails as 0. Let $p$ be the [distribution](random-variables.llms.md#def-distribution) of one flip of a fair coin, and let $q$ be the distribution of one flip of a coin that lands heads with [probability](probability-basics.llms.md#def-probability) $\tfrac{9}{10}$. [Figure 1](#fig-coupling-coins) shows two [couplings](#def-coupling) of $p$ and $q$:
>
> - **[Independent](independence.llms.md#def-indpt):** each [joint probability](joint-conditional.llms.md#def-joint-pmf) is the first coin’s probability times the second coin’s.
> - **Most overlap:** $X$ and $Y$ agree as often as the two coins allow.
>
> In both, each [row](https://morrison-lab.github.io/lads/linear-algebra-matrices.html#def-matrix-row) [sums](https://morrison-lab.github.io/mds/algebra-sums.html#def-summation) to $\tfrac{1}{2}$, as $p$ requires, and the [columns](https://morrison-lab.github.io/lads/linear-algebra-matrices.html#def-matrix-column) sum to $\tfrac{1}{10}$ and $\tfrac{9}{10}$, as $q$ requires.
>
> Show code
>
> ``` downlit
> wc_flips <- c("tails (0)", "heads (1)")
> wc_couplings <- tibble::tribble(
>   ~coupling, ~`fair coin X`, ~`biased coin Y`, ~probability,
>   "independent", "tails (0)", "tails (0)", 0.05,
>   "independent", "tails (0)", "heads (1)", 0.45,
>   "independent", "heads (1)", "tails (0)", 0.05,
>   "independent", "heads (1)", "heads (1)", 0.45,
>   "most overlap", "tails (0)", "tails (0)", 0.1,
>   "most overlap", "tails (0)", "heads (1)", 0.4,
>   "most overlap", "heads (1)", "tails (0)", 0,
>   "most overlap", "heads (1)", "heads (1)", 0.5
> ) |>
>   dplyr::mutate(
>     `biased coin Y` = factor(`biased coin Y`, levels = wc_flips),
>     `fair coin X` = factor(`fair coin X`, levels = wc_flips)
>   )
>
> wc_couplings |>
>   ggplot2::ggplot() +
>   ggplot2::aes(x = `biased coin Y`, y = `fair coin X`, fill = probability) +
>   ggplot2::geom_tile(color = "white", linewidth = 1) +
>   ggplot2::geom_text(ggplot2::aes(label = probability), size = 5) +
>   ggplot2::facet_wrap(~coupling) +
>   ggplot2::scale_y_discrete(limits = rev) +
>   ggplot2::scale_fill_gradient(low = "white", high = "skyblue3") +
>   ggplot2::theme(legend.position = "none")
> ```
>
> > **NOTE:**
> >
> > [![Two tables of four shaded cells. Independent: 0.05 and 0.45 in the top row, 0.05 and 0.45 in the bottom row. Most overlap: 0.1 and 0.4 in the top row, 0 and 0.5 in the bottom row.](wasserstein-distance_files/figure-html/fig-coupling-coins-1.png)](wasserstein-distance_files/figure-html/fig-coupling-coins-1.png "Figure 1: Two couplings of the fair coin and the biased coin. Each cell shows the joint probability of a pair of flips. The two flips agree in the cells where both are tails or both are heads.")
> >
> > Figure 1: Two couplings of the fair coin and the biased coin. Each cell shows the joint probability of a pair of flips. The two flips agree in the cells where both are tails or both are heads.

# 2 Couplings and the total variation distance

The [total variation distance](divergences.llms.md#def-tv-distance) compares two [distributions](random-variables.llms.md#def-distribution) one [event](probability-basics.llms.md#def-event) at a time. [Couplings](#def-coupling) give it a second meaning: how often two linked variables must differ.

> **NOTE:**
>
> **Exercise 1 (Link two different coins so that they agree as often as possible)** Take the fair coin and the biased coin of [Example 1](#exm-coupling-coins). You may link the two flips in any way, as long as each coin keeps its own [distribution](random-variables.llms.md#def-distribution).
>
> What is the largest [probability](probability-basics.llms.md#def-probability) that the two flips agree?

> **NOTE:**
>
> *Solution 1*.
>
> Let $X$ be the flip of the fair coin, and let $Y$ be the flip of the biased coin, with heads as $1$ and tails as $0$. The flips agree if both are heads or both are tails. Both are heads only if the fair coin is, and both are tails only if the biased coin is. An [event](probability-basics.llms.md#def-event) that contains another is at least as probable, by [Corollary: Probability measures are finitely additive](probability-basics.llms.md#cor-probability-finitely-additive):
>
> $$\begin{aligned}
> {\Pr\mathopen{}\left(X = Y\right)\mathclose{}}
> &= {\Pr\mathopen{}\left(X = 1, \ Y = 1\right)\mathclose{}} + {\Pr\mathopen{}\left(X = 0, \ Y = 0\right)\mathclose{}}
> && \text{(two ways to agree)} \\
> &\le {\Pr\mathopen{}\left(X = 1\right)\mathclose{}} + {\Pr\mathopen{}\left(Y = 0\right)\mathclose{}}
> && \text{(larger events)} \\
> &= \tfrac{1}{2} + \tfrac{1}{10}
> && \text{(the two coins)} \\
> &= \tfrac{3}{5}
> && \text{(add)}
> \end{aligned}
> \tag{2}$$
>
> In the [coupling](#def-coupling) with the most overlap in [Figure 1](#fig-coupling-coins), the flips agree with [probability](probability-basics.llms.md#def-probability) $0.1 + 0.5 = 0.6$. So the largest probability is $\tfrac{3}{5}$.

> **NOTE:**
>
> **Theorem 1 (The coupling inequality: two linked variables differ at least as often as the total variation distance)**
>
> Let $p$ and $q$ be [probability mass functions](random-variables.llms.md#def-pmf) on ${\mathopen{}\left\{1, \ldots, K\right\}\mathclose{}}$. Let $X$ and $Y$ be the two variables of any [coupling](#def-coupling) of $p$ and $q$. The [probability](probability-basics.llms.md#def-probability) ${\Pr\mathopen{}\left(X \ne Y\right)\mathclose{}}$ that they differ is at least the [total variation distance](divergences.llms.md#def-tv-distance) between $p$ and $q$ [\[2\]](#ref-wikipedia_total_variation):
>
> $${\Pr\mathopen{}\left(X \ne Y\right)\mathclose{}} \ge {{d_{\mathrm{TV}}}\mathopen{}\left(p, q\right)\mathclose{}}
> \tag{3}$$

> **NOTE:**
>
> *Proof*. Let $A$ be any [subset of](https://morrison-lab.github.io/mcs/chapters/subsets.html#def-subset) ${\mathopen{}\left\{1, \ldots, K\right\}\mathclose{}}$. If $X$ is in $A$ and $Y$ is not, then $X$ and $Y$ differ. If one [event](probability-basics.llms.md#def-event) is inside another, the larger event is the smaller one plus a part that does not overlap it. [Corollary: Probability measures are finitely additive](probability-basics.llms.md#cor-probability-finitely-additive) then makes the larger event at least as probable:
>
> $$\begin{aligned}
> {\Pr\mathopen{}\left(X \in A\right)\mathclose{}}
> &= {\Pr\mathopen{}\left(X \in A, \ Y \in A\right)\mathclose{}} + {\Pr\mathopen{}\left(X \in A, \ Y \notin A\right)\mathclose{}}
> && \text{(split by } Y \text{)} \\
> &\le {\Pr\mathopen{}\left(Y \in A\right)\mathclose{}} + {\Pr\mathopen{}\left(X \ne Y\right)\mathclose{}}
> && \text{(larger events)}
> \end{aligned}
> \tag{4}$$
>
> So ${\Pr\mathopen{}\left(X \in A\right)\mathclose{}} - {\Pr\mathopen{}\left(Y \in A\right)\mathclose{}}$ is at most ${\Pr\mathopen{}\left(X \ne Y\right)\mathclose{}}$. The same reasoning with $X$ and $Y$ swapped shows that ${\Pr\mathopen{}\left(Y \in A\right)\mathclose{}} - {\Pr\mathopen{}\left(X \in A\right)\mathclose{}}$ is at most ${\Pr\mathopen{}\left(X \ne Y\right)\mathclose{}}$. The larger of these two numbers is $\mathopen{}\left|{\Pr\mathopen{}\left(X \in A\right)\mathclose{}} - {\Pr\mathopen{}\left(Y \in A\right)\mathclose{}}\right|\mathclose{}$, so it is also at most ${\Pr\mathopen{}\left(X \ne Y\right)\mathclose{}}$.
>
> The [total variation distance](divergences.llms.md#def-tv-distance) is the [largest](https://morrison-lab.github.io/mds/algebra-basics.html#def-maximum) of these [absolute values](https://morrison-lab.github.io/mds/algebra-basics.html#def-absolute-value) over all $A$, so it is at most ${\Pr\mathopen{}\left(X \ne Y\right)\mathclose{}}$.

> **NOTE:**
>
> **Example 2 (Independent flips of the two coins differ more often than they must)**
>
> The [total variation distance](divergences.llms.md#def-tv-distance) between the two coins of [Example 1](#exm-coupling-coins) is $\tfrac{2}{5}$, as [Example: Total variation distance between two coins](divergences.llms.md#exm-tv-distance-coins) shows. Flip the two coins [independently](independence.llms.md#def-indpt):
>
> $$\begin{aligned}
> {\Pr\mathopen{}\left(X \ne Y\right)\mathclose{}}
> &= {\Pr\mathopen{}\left(X = 1\right)\mathclose{}} \cdot{\Pr\mathopen{}\left(Y = 0\right)\mathclose{}} + {\Pr\mathopen{}\left(X = 0\right)\mathclose{}} \cdot{\Pr\mathopen{}\left(Y = 1\right)\mathclose{}}
> && \text{(independence)} \\
> &= \tfrac{1}{2} \cdot\tfrac{1}{10} + \tfrac{1}{2} \cdot\tfrac{9}{10}
> && \text{(the two coins)} \\
> &= \tfrac{1}{2}
> && \text{(add)}
> \end{aligned}
> \tag{5}$$
>
> [Theorem 1](#thm-coupling-inequality) names the values $1$ and $2$ instead of $0$ and $1$. New names do not change how often the flips differ, so [Theorem 1](#thm-coupling-inequality) also covers the two coins. The [probability](probability-basics.llms.md#def-probability) $\tfrac{1}{2}$ is indeed at least $\tfrac{2}{5}$.

> **NOTE:**
>
> **Exercise 2 (A coupling that changes a value as rarely as possible)**
>
> Let $p = (\tfrac{1}{2}, \tfrac{1}{4}, \tfrac{1}{4})$ and $q = (\tfrac{1}{4}, \tfrac{1}{2}, \tfrac{1}{4})$ be the [probability mass functions](random-variables.llms.md#def-pmf) of [Example: Total variation distance between two mass functions on three outcomes](divergences.llms.md#exm-tv-distance-three-outcomes), whose [total variation distance](divergences.llms.md#def-tv-distance) is $\tfrac{1}{4}$.
>
> Find a [coupling](#def-coupling) of $p$ and $q$ in which $X$ and $Y$ differ with [probability](probability-basics.llms.md#def-probability) $\tfrac{1}{4}$.

> **NOTE:**
>
> *Solution 2*.
>
> The value $1$ has too much [probability](probability-basics.llms.md#def-probability) under $p$, and the value $2$ has too little, by $\tfrac{1}{4}$ each. Draw $X$ from $p$. If $X = 1$, flip a fair coin: let $Y = 2$ for heads, and let $Y = 1$ for tails. If $X$ is $2$ or $3$, let $Y = X$.
>
> Then $Y$ has the [probability mass function](random-variables.llms.md#def-pmf) $q$:
>
> $$\begin{aligned}
> {\Pr\mathopen{}\left(Y = 1\right)\mathclose{}} &= \tfrac{1}{2} \cdot\tfrac{1}{2}
> && \text{(} X = 1 \text{ and tails)} \\
> &= \tfrac{1}{4}
> && \text{(multiply)} \\
> {\Pr\mathopen{}\left(Y = 2\right)\mathclose{}} &= \tfrac{1}{4} + \tfrac{1}{2} \cdot\tfrac{1}{2}
> && \text{(} X = 2 \text{, or } X = 1 \text{ and heads)} \\
> &= \tfrac{1}{2}
> && \text{(add)} \\
> {\Pr\mathopen{}\left(Y = 3\right)\mathclose{}} &= \tfrac{1}{4}
> && \text{(} X = 3 \text{)}
> \end{aligned}
> \tag{6}$$
>
> The two variables differ only for $X = 1$ and heads, which has probability $\tfrac{1}{2} \cdot\tfrac{1}{2} = \tfrac{1}{4}$.

> **NOTE:**
>
> **Theorem 2 (The total variation distance is the smallest probability that two linked variables differ)**
>
> Let $p$ and $q$ be [probability mass functions](random-variables.llms.md#def-pmf) on ${\mathopen{}\left\{1, \ldots, K\right\}\mathclose{}}$. The [total variation distance](divergences.llms.md#def-tv-distance) between $p$ and $q$ is the [smallest](https://morrison-lab.github.io/mds/algebra-basics.html#def-minimum) [probability](probability-basics.llms.md#def-probability) that $X$ and $Y$ differ, over all [couplings](#def-coupling) of $p$ and $q$ [\[2\]](#ref-wikipedia_total_variation):
>
> $${{d_{\mathrm{TV}}}\mathopen{}\left(p, q\right)\mathclose{}} = \min_{\mathbb{P}_{X, Y} \in {\Pi\mathopen{}\left(p, q\right)\mathclose{}}} {\Pr\mathopen{}\left(X \ne Y\right)\mathclose{}}
> \tag{7}$$

> **NOTE:**
>
> *Proof*. [Theorem 1](#thm-coupling-inequality) shows that no [coupling](#def-coupling) has a smaller [probability](probability-basics.llms.md#def-probability) that $X$ and $Y$ differ than the [total variation distance](divergences.llms.md#def-tv-distance). So it is enough to find one coupling in which $X$ and $Y$ differ with probability $d \stackrel{\text{def}}{=}{{d_{\mathrm{TV}}}\mathopen{}\left(p, q\right)\mathclose{}}$.
>
> If $d = 0$, then $p = q$ by [Theorem: Total variation distance is half the sum of absolute differences](divergences.llms.md#thm-tv-distance-half-sum). Draw $X$ from $p$, and let $Y = X$. These two variables are a coupling of $p$ and $q$, and they differ with probability $0$.
>
> Now let $d > 0$. Let $m_i \stackrel{\text{def}}{=}\min(p_i, q_i)$ be the probability that $p$ and $q$ share at the value $i$.
>
> **The shared probability.** The smaller of two numbers is half of their [sum](https://morrison-lab.github.io/mds/algebra-sums.html#def-summation) minus half of the [distance](https://morrison-lab.github.io/lads/linear-algebra-orthogonality.html#def-euclidean-distance) between them. Half of the sum of those distances is $d$, by [Theorem: Total variation distance is half the sum of absolute differences](divergences.llms.md#thm-tv-distance-half-sum):
>
> $$\begin{aligned}
> \sum_{i=1}^{K} m_i
> &= \sum_{i=1}^{K} \tfrac{1}{2} \mathopen{}\left(p_i + q_i - \mathopen{}\left|p_i - q_i\right|\mathclose{}\right)\mathclose{}
> && \text{(smaller of two numbers)} \\
> &= \tfrac{1}{2} + \tfrac{1}{2} - \tfrac{1}{2} \sum_{i=1}^{K} \mathopen{}\left|p_i - q_i\right|\mathclose{}
> && \text{(} p \text{ and } q \text{ add up to 1)} \\
> &= 1 - d
> && \text{(half the sum is } d \text{)}
> \end{aligned}
> \tag{8}$$
>
> **The coupling.** Keep the shared probability where $X$ and $Y$ agree, and spread the rest over the values that still lack probability:
>
> $${\Pr\mathopen{}\left(X = i, \ Y = j\right)\mathclose{}} \stackrel{\text{def}}{=}
> \begin{cases}
> m_i & \text{if } i = j \\
> \dfrac{(p_i - m_i)(q_j - m_j)}{d} & \text{if } i \ne j
> \end{cases}
> \tag{9}$$
>
> None of these numbers is negative.
>
> **The [distributions](random-variables.llms.md#def-distribution) of** $X$ and $Y$. For each $i$, one of $p_i - m_i$ and $q_i - m_i$ is $0$, so the [fraction](https://morrison-lab.github.io/mds/algebra-sums.html#def-fraction) in [Equation 9](#eq-maximal-coupling-joint) is $0$ at $j = i$. The sum below can therefore run over every $j$:
>
> $$\begin{aligned}
> {\Pr\mathopen{}\left(X = i\right)\mathclose{}}
> &= m_i + \frac{p_i - m_i}{d} \sum_{j=1}^{K} (q_j - m_j)
> && \text{(add over } j \text{)} \\
> &= m_i + \frac{p_i - m_i}{d} \cdot\mathopen{}\left(1 - (1 - d)\right)\mathclose{}
> && \text{(}\href{#eq-maximal-coupling-shared}{\text{Equation~8}}\text{)} \\
> &= p_i
> && \text{(cancel } d \text{)}
> \end{aligned}
> \tag{10}$$
>
> The same reasoning with $p$ and $q$ swapped shows that $Y$ has the [probability mass function](random-variables.llms.md#def-pmf) $q$. So the numbers in [Equation 9](#eq-maximal-coupling-joint) add up to $1$, and they are a coupling of $p$ and $q$.
>
> **How often** $X$ and $Y$ differ. They agree with probability $\sum_{i=1}^{K} m_i = 1 - d$, so they differ with probability $d$.

> **NOTE:**
>
> **Example 3 (A fair die passes for a loaded die on five rolls out of six)**
>
> Let $p$ be the [distribution](random-variables.llms.md#def-distribution) of a roll of a fair die. Let $q$ be the distribution of a roll of a loaded die, which shows $6$ with [probability](probability-basics.llms.md#def-probability) $\tfrac{1}{3}$ and each other face with probability $\tfrac{2}{15}$. [Theorem: Total variation distance is half the sum of absolute differences](divergences.llms.md#thm-tv-distance-half-sum) gives the [total variation distance](divergences.llms.md#def-tv-distance):
>
> $$\begin{aligned}
> {{d_{\mathrm{TV}}}\mathopen{}\left(p, q\right)\mathclose{}}
> &= \tfrac{1}{2} \mathopen{}\left(5 \cdot\mathopen{}\left|\tfrac{1}{6} - \tfrac{2}{15}\right|\mathclose{} + \mathopen{}\left|\tfrac{1}{6} - \tfrac{1}{3}\right|\mathclose{}\right)\mathclose{}
> && \text{(half the sum)} \\
> &= \tfrac{1}{2} \mathopen{}\left(5 \cdot\tfrac{1}{30} + \tfrac{1}{6}\right)\mathclose{}
> && \text{(subtract)} \\
> &= \tfrac{1}{6}
> && \text{(add)}
> \end{aligned}
> \tag{11}$$
>
> [Theorem 2](#thm-maximal-coupling) says that the two rolls can be linked so that they differ on only one roll in six. [Figure 2](#fig-maximal-coupling) shows that [coupling](#def-coupling). It has a short recipe: roll the fair die, keep a $6$, and turn any other face into a $6$ with probability $\tfrac{1}{5}$.
>
> > **NOTE:**
> >
> > Show code
> >
> > ``` downlit
> > face_names <- as.character(1:6)
> >
> > dice <-
> >   tidyr::expand_grid(
> >     fair = 1:6,
> >     loaded = 1:6
> >   ) |>
> >   dplyr::mutate(
> >     thirtieths = dplyr::case_when(
> >       fair == 6 & loaded == 6 ~ 5,
> >       fair == loaded ~ 4,
> >       loaded == 6 ~ 1,
> >       .default = 0
> >     ),
> >     cell = dplyr::if_else(
> >       thirtieths == 0,
> >       "0",
> >       paste0(thirtieths, "/30")
> >     ),
> >     fair = factor(
> >       fair,
> >       levels = rev(face_names)
> >     ),
> >     loaded = factor(
> >       loaded,
> >       levels = face_names
> >     )
> >   )
> >
> > loaded_label <- "Loaded die (Y)"
> > fair_label <- "Fair die (X)"
> >
> > dice_plot <-
> >   dice |>
> >   ggplot2::ggplot() +
> >   ggplot2::aes(
> >     x = loaded,
> >     y = fair
> >   ) +
> >   ggplot2::geom_tile(
> >     mapping = ggplot2::aes(fill = thirtieths),
> >     color = "white",
> >     linewidth = 1
> >   ) +
> >   ggplot2::geom_text(mapping = ggplot2::aes(label = cell)) +
> >   ggplot2::scale_fill_gradient(
> >     low = "grey95",
> >     high = "skyblue3"
> >   ) +
> >   ggplot2::labs(
> >     x = loaded_label,
> >     y = fair_label
> >   ) +
> >   ggplot2::theme(legend.position = "none")
> >
> > print(dice_plot)
> > ```
> >
> > [![A table of six rows for the fair die and six columns for the loaded die. The cells on the diagonal are dark, with 4/30 for the faces 1 to 5 and 5/30 for 6. In the last column, the rows 1 to 5 have 1/30 each. All other cells are 0.](wasserstein-distance_files/figure-html/unnamed-chunk-2-1.png)](wasserstein-distance_files/figure-html/unnamed-chunk-2-1.png "Figure 2: Joint probabilities of the two rolls in the coupling that makes them differ least often.")
> >
> > Figure 2: [Joint probabilities](joint-conditional.llms.md#def-joint-pmf) of the two rolls in the [coupling](#def-coupling) that makes them differ least often.

# 3 The Wasserstein distance of order 1

> **NOTE:**
>
> **Definition 2 (Wasserstein distance of order 1, earth mover’s distance)**
>
> Let $p$ and $q$ be the [distributions](random-variables.llms.md#def-distribution) of two [random variables](random-variables.llms.md#def-random-variable) $X$ and $Y$ with ${\mathbb{E}\mathopen{}\left[\mathopen{}\left|X\right|\mathclose{}\right]\mathclose{}} < \infty$ and ${\mathbb{E}\mathopen{}\left[\mathopen{}\left|Y\right|\mathclose{}\right]\mathclose{}} < \infty$. The **Wasserstein distance of order 1**, or **earth mover’s distance**, between $p$ and $q$ is the [infimum](https://morrison-lab.github.io/mds/algebra-convexity.html#def-infimum), over their [couplings](#def-coupling), of the [expected](expectation.llms.md#def-expectation) [distance](https://morrison-lab.github.io/lads/linear-algebra-orthogonality.html#def-euclidean-distance) between $X$ and $Y$ [\[3\]](#ref-wikipedia_wasserstein_metric), [\[4\]](#ref-wikipedia_earth_movers_distance), [\[5, Sec. 2\]](#ref-arjovsky2017wasserstein):
>
> $${W_{1}\mathopen{}\left(p, q\right)\mathclose{}} \stackrel{\text{def}}{=}\inf_{\mathbb{P}_{X, Y} \in {\Pi\mathopen{}\left(p, q\right)\mathclose{}}} {\mathbb{E}\mathopen{}\left[\mathopen{}\left|X - Y\right|\mathclose{}\right]\mathclose{}}
> \tag{12}$$

> **NOTE:**
>
> **Example 4 (Wasserstein distance between a fair coin and a biased coin)**
>
> Continue [Example 1](#exm-coupling-coins). Both flips are 0 or 1, so $\mathopen{}\left|X - Y\right|\mathclose{}$ is 1 when the flips differ and 0 when they agree, and its [expectation](expectation.llms.md#def-expectation) is the [probability](probability-basics.llms.md#def-probability) that they differ. From [Figure 1](#fig-coupling-coins), that probability is:
>
> - **[Independent](independence.llms.md#def-indpt):** $0.45 + 0.05 = 0.5$
> - **Most overlap:** $0.4 + 0 = 0.4$
>
> No [coupling](#def-coupling) does better, by [Theorem 1](#thm-coupling-inequality). The [total variation distance](divergences.llms.md#def-tv-distance) between the two coins is $0.4$, as [Example: Total variation distance between two coins](divergences.llms.md#exm-tv-distance-coins) shows:
>
> $$\begin{aligned}
> {\mathbb{E}\mathopen{}\left[\mathopen{}\left|X - Y\right|\mathclose{}\right]\mathclose{}}
> &= \mathbb{P}(X \ne Y)
> && \text{(both are 0 or 1)} \\
> &\ge {{d_{\mathrm{TV}}}\mathopen{}\left(p, q\right)\mathclose{}}
> && \text{(coupling inequality)} \\
> &= 0.4
> && \text{(the two coins)}
> \end{aligned}
> \tag{13}$$
>
> The coupling with the most overlap has exactly this probability, so the [Wasserstein distance](#def-wasserstein-distance) is ${W_{1}\mathopen{}\left(p, q\right)\mathclose{}} = 0.4$.

> **NOTE:**
>
> **Exercise 3 (Wasserstein distance between a coin and the same coin moved by 3)**
>
> Let $p$ be the [distribution](random-variables.llms.md#def-distribution) that gives [probability](probability-basics.llms.md#def-probability) $\tfrac{1}{2}$ to each of 0 and 1, and let $q$ be the distribution that gives probability $\tfrac{1}{2}$ to each of 3 and 4.
>
> > **TIP:**
> >
> > Let $X$ have the [distribution](random-variables.llms.md#def-distribution) $p$ and $Y$ the distribution $q$, and use [Theorem: The absolute value of an expectation is at most the expectation of the absolute value](expectation.llms.md#thm-abs-expectation) with $Z = X - Y$.
>
> Find the [Wasserstein distance](#def-wasserstein-distance) ${W_{1}\mathopen{}\left(p, q\right)\mathclose{}}$.

> **NOTE:**
>
> *Solution 3*.
>
> One [coupling](#def-coupling) moves each value of $X$ up by 3: $Y = X + 3$. Its [expected](expectation.llms.md#def-expectation) [distance](https://morrison-lab.github.io/lads/linear-algebra-orthogonality.html#def-euclidean-distance) is ${\mathbb{E}\mathopen{}\left[\mathopen{}\left|X - Y\right|\mathclose{}\right]\mathclose{}} = 3$, so the [Wasserstein distance](#def-wasserstein-distance) is at most 3.
>
> The distance is also at least 3, because every coupling satisfies:
>
> $$\begin{aligned}
> {\mathbb{E}\mathopen{}\left[\mathopen{}\left|X - Y\right|\mathclose{}\right]\mathclose{}}
> &\ge \mathopen{}\left|{\mathbb{E}\mathopen{}\left[X - Y\right]\mathclose{}}\right|\mathclose{}
> && \text{(}\href{expectation.html#thm-abs-expectation}{\text{Theorem on another page}}\text{ with } Z = X - Y \text{)} \\
> &= \mathopen{}\left|{\mathbb{E}\mathopen{}\left[X\right]\mathclose{}} - {\mathbb{E}\mathopen{}\left[Y\right]\mathclose{}}\right|\mathclose{}
> && \text{(linearity)} \\
> &= \mathopen{}\left|\tfrac{1}{2} - \tfrac{7}{2}\right|\mathclose{}
> && \text{(means of } p \text{ and } q \text{)} \\
> &= 3
> && \text{(subtract)}
> \end{aligned}
> \tag{14}$$
>
> So ${W_{1}\mathopen{}\left(p, q\right)\mathclose{}} = 3$.

> **NOTE:**
>
> **Theorem 3 (Adding a constant to a random variable moves its distribution by the size of the constant)**
>
> Let $X$ be a [random variable](random-variables.llms.md#def-random-variable) whose [absolute value](https://morrison-lab.github.io/mds/algebra-basics.html#def-absolute-value) has a finite mean, ${\mathbb{E}\mathopen{}\left[\mathopen{}\left|X\right|\mathclose{}\right]\mathclose{}} < \infty$. Let $c$ be a [real number](https://morrison-lab.github.io/mcs/chapters/sets.html#def-real-numbers). The [Wasserstein distance](#def-wasserstein-distance) between the [distribution](random-variables.llms.md#def-distribution) of $X$ and the distribution of $X + c$ is the absolute value of $c$:
>
> $${W_{1}\mathopen{}\left(\mathbb{P}_X, \mathbb{P}_{X + c}\right)\mathclose{}} = \mathopen{}\left|c\right|\mathclose{}
> \tag{15}$$

> **NOTE:**
>
> *Proof*. *At most* $\mathopen{}\left|c\right|\mathclose{}$. The [joint distribution](joint-conditional.llms.md#def-joint-distribution) of $X$ and $X + c$ is a [coupling](#def-coupling) of the two [distributions](random-variables.llms.md#def-distribution), and its [expected](expectation.llms.md#def-expectation) [distance](https://morrison-lab.github.io/lads/linear-algebra-orthogonality.html#def-euclidean-distance) is ${\mathbb{E}\mathopen{}\left[\mathopen{}\left|X - (X + c)\right|\mathclose{}\right]\mathclose{}} = \mathopen{}\left|c\right|\mathclose{}$.
>
> *At least* $\mathopen{}\left|c\right|\mathclose{}$. Let $(X', Y')$ have any coupling of the two distributions as its joint distribution. The first line uses [Theorem: The absolute value of an expectation is at most the expectation of the absolute value](expectation.llms.md#thm-abs-expectation) with $Z = X' - Y'$:
>
> $$\begin{aligned}
> {\mathbb{E}\mathopen{}\left[\mathopen{}\left|X' - Y'\right|\mathclose{}\right]\mathclose{}}
> &\ge \mathopen{}\left|{\mathbb{E}\mathopen{}\left[X' - Y'\right]\mathclose{}}\right|\mathclose{}
> && \text{(absolute value of a mean)} \\
> &= \mathopen{}\left|{\mathbb{E}\mathopen{}\left[X'\right]\mathclose{}} - {\mathbb{E}\mathopen{}\left[Y'\right]\mathclose{}}\right|\mathclose{}
> && \text{(}\href{expectation.html#thm-linearity-expectation}{\text{Theorem: Linearity of expectation}}\text{)} \\
> &= \mathopen{}\left|{\mathbb{E}\mathopen{}\left[X\right]\mathclose{}} - {\mathbb{E}\mathopen{}\left[X + c\right]\mathclose{}}\right|\mathclose{}
> && \text{(same distributions)} \\
> &= \mathopen{}\left|{\mathbb{E}\mathopen{}\left[X\right]\mathclose{}} - \mathopen{}\left({\mathbb{E}\mathopen{}\left[X\right]\mathclose{}} + c\right)\mathclose{}\right|\mathclose{}
> && \text{(}\href{expectation.html#thm-linearity-expectation}{\text{Theorem: Linearity of expectation}}\text{)} \\
> &= \mathopen{}\left|c\right|\mathclose{}
> && \text{(subtract)}
> \end{aligned}
> \tag{16}$$

> **NOTE:**
>
> **Example 5 (Two point masses that move apart)**
>
> Let $p$ be the [point mass](point-masses.llms.md#def-point-mass) at 1, and let $q$ be the point mass at $k$, for $k$ from 1 to 10. Since $k = 1 + (k - 1)$, [Theorem 3](#thm-wasserstein-distance-shift) gives ${W_{1}\mathopen{}\left(p, q\right)\mathclose{}} = k - 1$, which grows as the point masses move apart.
>
> For every $k \ne 1$, the [event](probability-basics.llms.md#def-event) ${\mathopen{}\left\{1\right\}\mathclose{}}$ has [probability](probability-basics.llms.md#def-probability) 1 under $p$ and 0 under $q$, so the [total variation distance](divergences.llms.md#def-tv-distance) is ${{d_{\mathrm{TV}}}\mathopen{}\left(p, q\right)\mathclose{}} = 1$, however far apart the point masses are. [Figure 3](#fig-wasserstein-distance-shift) draws both.
>
> Show code
>
> ``` downlit
> wd_places <- tibble::tibble(`place of the second point mass, k` = 1:10) |>
>   dplyr::mutate(
>     Wasserstein = `place of the second point mass, k` - 1,
>     `total variation` = pmin(Wasserstein, 1)
>   ) |>
>   tidyr::pivot_longer(
>     -`place of the second point mass, k`,
>     names_to = "Distance",
>     values_to = "distance"
>   )
>
> wd_places |>
>   ggplot2::ggplot() +
>   ggplot2::aes(
>     x = `place of the second point mass, k`,
>     y = distance,
>     color = Distance,
>     shape = Distance
>   ) +
>   ggplot2::geom_point(size = 3) +
>   # every k and every distance is a whole number, so are the ticks
>   ggplot2::scale_x_continuous(
>     breaks = 1:10 # check-unexplained-choices: allow
>   ) +
>   ggplot2::scale_y_continuous(
>     breaks = 0:9 # check-unexplained-choices: allow
>   ) +
>   ggplot2::labs(color = NULL, shape = NULL) +
>   ggplot2::theme(legend.position = "bottom")
> ```
>
> > **NOTE:**
> >
> > [![Two sets of points against k from 1 to 10, both 0 at k = 1. The Wasserstein distance rises along a straight line to 9. The total variation distance is 1 from k = 2 on.](wasserstein-distance_files/figure-html/fig-wasserstein-distance-shift-1.png)](wasserstein-distance_files/figure-html/fig-wasserstein-distance-shift-1.png "Figure 3: Two distances between a point mass at 1 and a point mass at k. The Wasserstein distance grows with the gap between the point masses. The total variation distance jumps to 1 and stays there.")
> >
> > Figure 3: Two distances between a point mass at 1 and a point mass at k. The Wasserstein distance grows with the gap between the point masses. The total variation distance jumps to 1 and stays there.

# 4 Computing the distance from the CDFs

The [infimum](https://morrison-lab.github.io/mds/algebra-convexity.html#def-infimum) over all [couplings](#def-coupling) is hard to compute from its [definition](https://morrison-lab.github.io/mcs/chapters/direct-proof.html#def-definition). For [distributions](random-variables.llms.md#def-distribution) on $\mathbb{R}$, the two [CDFs](cumulative-distributions.llms.md#def-cdf) give it directly.

> **NOTE:**
>
> **Exercise 4 (Area between the CDFs of two coins)**
>
> Take the two coins of [Example 1](#exm-coupling-coins), and let $\mathbb{F}_p$ and $\mathbb{F}_q$ be the [CDFs](cumulative-distributions.llms.md#def-cdf) of $p$ and $q$.
>
> Calculate the area between them, $\int_{\mathbb{R}} \mathopen{}\left|\mathbb{F}_p(t) - \mathbb{F}_q(t)\right|\mathclose{} \, dt$.

> **NOTE:**
>
> *Solution 4*.
>
> For $t < 0$, both [CDFs](cumulative-distributions.llms.md#def-cdf) are 0, and for $t \ge 1$, both are 1. In between, each CDF is the [probability](probability-basics.llms.md#def-probability) of tails: $\mathbb{F}_p(t) = \tfrac{1}{2}$ and $\mathbb{F}_q(t) = \tfrac{1}{10}$. So:
>
> $$\begin{aligned}
> \int_{\mathbb{R}} \mathopen{}\left|\mathbb{F}_p(t) - \mathbb{F}_q(t)\right|\mathclose{} \, dt
> &= \int_0^1 \mathopen{}\left|\tfrac{1}{2} - \tfrac{1}{10}\right|\mathclose{} \, dt
> && \text{(the CDFs differ only on } [0, 1) \text{)} \\
> &= 0.4
> && \text{(integral of a constant)}
> \end{aligned}
> \tag{17}$$
>
> This area equals the [Wasserstein distance](#def-wasserstein-distance) that [Example 4](#exm-wasserstein-distance-coins) found.

> **NOTE:**
>
> **Theorem 4 (The Wasserstein distance is the area between the two CDFs)**
>
> Let $X$ and $Y$ be two [random variables](random-variables.llms.md#def-random-variable) whose [absolute values](https://morrison-lab.github.io/mds/algebra-basics.html#def-absolute-value) have finite means (${\mathbb{E}\mathopen{}\left[\mathopen{}\left|X\right|\mathclose{}\right]\mathclose{}} < \infty$ and ${\mathbb{E}\mathopen{}\left[\mathopen{}\left|Y\right|\mathclose{}\right]\mathclose{}} < \infty$). Let $p$ and $q$ be their [distributions](random-variables.llms.md#def-distribution), and let $\mathbb{F}_p$ and $\mathbb{F}_q$ be their [CDFs](cumulative-distributions.llms.md#def-cdf). The [Wasserstein distance](#def-wasserstein-distance) between $p$ and $q$ is the area between $\mathbb{F}_p$ and $\mathbb{F}_q$ [\[6\]](#ref-peyre2019computational), Remark 2.30:
>
> $${W_{1}\mathopen{}\left(p, q\right)\mathclose{}} = \int_{\mathbb{R}} \mathopen{}\left|\mathbb{F}_p(t) - \mathbb{F}_q(t)\right|\mathclose{} \, dt
> \tag{18}$$

> **NOTE:**
>
> *Proof*.
>
> Let ${\mathbb{1}\mathopen{}\left(X \le t\right)\mathclose{}}$ [denote](https://morrison-lab.github.io/mcs/chapters/expressions-algorithms.html#def-denotes) the [indicator](https://morrison-lab.github.io/mds/indicator-functions.html#def-indicator-function) that $X \le t$.
>
> *The [distance](https://morrison-lab.github.io/lads/linear-algebra-orthogonality.html#def-euclidean-distance) as an [integral](https://morrison-lab.github.io/mds/measures-integrals.html#def-integral).* The indicators of $x \le t$ and $y \le t$ differ [exactly when](https://morrison-lab.github.io/mcs/chapters/propositional-logic.html#def-iff) $t$ is at least the smaller of $x$ and $y$ and less than the larger, an [interval](https://morrison-lab.github.io/mcs/chapters/subsets.html#def-interval) of length $\mathopen{}\left|x - y\right|\mathclose{}$, so:
>
> $$\mathopen{}\left|x - y\right|\mathclose{} = \int_{\mathbb{R}} \mathopen{}\left|{\mathbb{1}\mathopen{}\left(x \le t\right)\mathclose{}} - {\mathbb{1}\mathopen{}\left(y \le t\right)\mathclose{}}\right|\mathclose{} \, dt
> \tag{19}$$
>
> *At least the area.* Take any [coupling](#def-coupling) of $p$ and $q$. The second line uses [Theorem: Fubini–Tonelli theorem, measure-theoretic form](fubini-tonelli.llms.md#thm-fubini-tonelli-measure), and the third uses [Theorem: The absolute value of an expectation is at most the expectation of the absolute value](expectation.llms.md#thm-abs-expectation):
>
> $$\begin{aligned}
> &{\mathbb{E}\mathopen{}\left[\mathopen{}\left|X - Y\right|\mathclose{}\right]\mathclose{}} \\
> &= {\mathbb{E}\mathopen{}\left[\int_{\mathbb{R}} \mathopen{}\left|{\mathbb{1}\mathopen{}\left(X \le t\right)\mathclose{}} - {\mathbb{1}\mathopen{}\left(Y \le t\right)\mathclose{}}\right|\mathclose{} \, dt\right]\mathclose{}}
> && \text{(}\href{#eq-wasserstein-distance-cdf-indicators}{\text{Equation~19}}\text{)} \\
> &= \int_{\mathbb{R}} {\mathbb{E}\mathopen{}\left[\mathopen{}\left|{\mathbb{1}\mathopen{}\left(X \le t\right)\mathclose{}} - {\mathbb{1}\mathopen{}\left(Y \le t\right)\mathclose{}}\right|\mathclose{}\right]\mathclose{}} \, dt
> && \text{(Tonelli)} \\
> &\ge \int_{\mathbb{R}} \mathopen{}\left|{\mathbb{E}\mathopen{}\left[{\mathbb{1}\mathopen{}\left(X \le t\right)\mathclose{}} - {\mathbb{1}\mathopen{}\left(Y \le t\right)\mathclose{}}\right]\mathclose{}}\right|\mathclose{} \, dt
> && \text{(inequality)} \\
> &= \int_{\mathbb{R}} \mathopen{}\left|\mathbb{P}(X \le t) - \mathbb{P}(Y \le t)\right|\mathclose{} \, dt
> && \text{(indicators)} \\
> &= \int_{\mathbb{R}} \mathopen{}\left|\mathbb{F}_p(t) - \mathbb{F}_q(t)\right|\mathclose{} \, dt
> && \text{(CDFs)}
> \end{aligned}
> \tag{20}$$
>
> *A coupling that attains the area.* Let $U$ be [uniform](random-variables.llms.md#def-uniform) on $(0, 1)$, and let $X = \inf {{\mathopen{}\left\{s : \mathbb{F}_p(s) \ge U\right\}\mathclose{}}}$ and $Y = \inf {{\mathopen{}\left\{s : \mathbb{F}_q(s) \ge U\right\}\mathclose{}}}$, the [quantile functions](cumulative-distributions.llms.md#def-quantile-function) of $p$ and $q$ at the same $U$.
>
> First, the [event](probability-basics.llms.md#def-event) $X \le t$ is the event $U \le \mathbb{F}_p(t)$. The [CDF](cumulative-distributions.llms.md#def-cdf) $\mathbb{F}_p$ is [non-decreasing](cumulative-distributions.llms.md#thm-cdf-properties), so ${{\mathopen{}\left\{s : \mathbb{F}_p(s) \ge U\right\}\mathclose{}}}$ is an interval that extends to $\infty$. It contains its left end $X$, because $\mathbb{F}_p(s + 1/n)$ decreases to $\mathbb{F}_p(s)$ at every $s$ as $n$ grows: their [difference](https://morrison-lab.github.io/mds/algebra-basics.html#def-signed-difference) is the [probability](probability-basics.llms.md#def-probability) of $(s, s + 1/n]$, and these intervals decrease to the [empty set](https://morrison-lab.github.io/mcs/chapters/sets.html#def-empty-set), so [Theorem: Continuity of probability](probability-basics.llms.md#thm-continuity-probability) applies. Hence $t$ is in the interval exactly when $X \le t$.
>
> It follows that:
>
> $$\begin{aligned}
> \mathbb{P}(X \le t)
> &= \mathbb{P}(U \le \mathbb{F}_p(t))
> && \text{(same event)} \\
> &= \mathbb{F}_p(t)
> && \text{(} U \text{ is uniform)}
> \end{aligned}
> \tag{21}$$
>
> So $X$ has the [distribution](random-variables.llms.md#def-distribution) $p$ by [Theorem: The CDF determines the distribution](cumulative-distributions.llms.md#thm-cdf-characterizes). The same reasoning with $\mathbb{F}_q$ in place of $\mathbb{F}_p$ shows that $Y$ has the distribution $q$. The [pair](https://morrison-lab.github.io/mcs/chapters/cartesian-products.html#def-ordered-pair) is therefore a [coupling](#def-coupling).
>
> For a fixed $t$, suppose $\mathbb{F}_p(t) \ge \mathbb{F}_q(t)$. Then $U \le \mathbb{F}_q(t)$ [implies](https://morrison-lab.github.io/mcs/chapters/propositional-logic.html#def-implies) $U \le \mathbb{F}_p(t)$, so ${\mathbb{1}\mathopen{}\left(X \le t\right)\mathclose{}} - {\mathbb{1}\mathopen{}\left(Y \le t\right)\mathclose{}} \ge 0$ for every value of $U$. If $\mathbb{F}_p(t) < \mathbb{F}_q(t)$, the difference is $\le 0$ for every value of $U$. Either way the difference never changes sign, so its mean [absolute value](https://morrison-lab.github.io/mds/algebra-basics.html#def-absolute-value) equals the absolute value of its mean, and the [inequality](https://morrison-lab.github.io/mcs/chapters/divisibility.html#def-inequality) in [Equation 20](#eq-wasserstein-distance-cdf-lower) is an equality.

> **NOTE:**
>
> **Example 6 (Wasserstein distance between two distributions on three values)**
>
> Let $p$ give the values 0, 1, and 2 the [probabilities](probability-basics.llms.md#def-probability) $\tfrac{1}{2}$, $\tfrac{1}{4}$, and $\tfrac{1}{4}$, and let $q$ give them the probabilities $\tfrac{1}{4}$, $\tfrac{1}{4}$, and $\tfrac{1}{2}$. [Figure 4](#fig-wasserstein-distance-cdf) shades the area between their [CDFs](cumulative-distributions.llms.md#def-cdf). On $[0, 1)$ the CDFs are $\tfrac{1}{2}$ and $\tfrac{1}{4}$, and on $[1, 2)$ they are $\tfrac{3}{4}$ and $\tfrac{1}{2}$. By [Theorem 4](#thm-wasserstein-distance-cdf):
>
> $$\begin{aligned}
> {W_{1}\mathopen{}\left(p, q\right)\mathclose{}}
> &= \mathopen{}\left|\tfrac{1}{2} - \tfrac{1}{4}\right|\mathclose{} + \mathopen{}\left|\tfrac{3}{4} - \tfrac{1}{2}\right|\mathclose{}
> && \text{(two rectangles of width 1)} \\
> &= \tfrac{1}{2}
> && \text{(add)}
> \end{aligned}
> \tag{22}$$
>
> Moving probability $\tfrac{1}{4}$ from 0 to 2, a [distance](https://morrison-lab.github.io/lads/linear-algebra-orthogonality.html#def-euclidean-distance) of 2, turns $p$ into $q$, and $\tfrac{1}{4} \times 2 = \tfrac{1}{2}$ too.
>
> Show code
>
> ``` downlit
> wa_steps <- tibble::tribble(
>   ~distribution, ~`value, t`, ~`probability of at most t`,
>   "p", -1, 0,
>   "p", 0, 0.5,
>   "p", 1, 0.75,
>   "p", 2, 1,
>   "p", 3, 1,
>   "q", -1, 0,
>   "q", 0, 0.25,
>   "q", 1, 0.5,
>   "q", 2, 1,
>   "q", 3, 1
> )
> wa_gaps <- tibble::tribble(
>   ~left, ~right, ~low, ~high,
>   0, 1, 0.25, 0.5,
>   1, 2, 0.5, 0.75
> )
> wa_gap_aes <- ggplot2::aes(
>   xmin = left,
>   xmax = right,
>   ymin = low,
>   ymax = high
> )
> wa_line_aes <- ggplot2::aes(
>   x = `value, t`,
>   y = `probability of at most t`,
>   color = distribution,
>   linetype = distribution
> )
>
> wa_steps |>
>   ggplot2::ggplot() +
>   wa_line_aes +
>   ggplot2::geom_rect(
>     wa_gap_aes,
>     data = wa_gaps,
>     fill = "gray80",
>     inherit.aes = FALSE
>   ) +
>   ggplot2::geom_step(linewidth = 1) +
>   ggplot2::labs(color = NULL, linetype = NULL) +
>   ggplot2::theme(legend.position = "bottom")
> ```
>
> > **NOTE:**
> >
> > [![Two rising step functions against t. The CDF of p steps to 0.5 at 0, 0.75 at 1, and 1 at 2. The CDF of q steps to 0.25 at 0, 0.5 at 1, and 1 at 2. The gaps between them on 0 to 1 and on 1 to 2 are shaded.](wasserstein-distance_files/figure-html/fig-wasserstein-distance-cdf-1.png)](wasserstein-distance_files/figure-html/fig-wasserstein-distance-cdf-1.png "Figure 4: The CDFs of two distributions on 0, 1, and 2. The two shaded rectangles have area 1/4 each, and their total area, 1/2, is the Wasserstein distance.")
> >
> > Figure 4: The CDFs of two distributions on 0, 1, and 2. The two shaded rectangles have area 1/4 each, and their total area, 1/2, is the Wasserstein distance.

> **NOTE:**
>
> **Exercise 5 (Wasserstein distance when one CDF is never below the other)**
>
> Let $X$, $Y$, $p$, $q$, $\mathbb{F}_p$, and $\mathbb{F}_q$ be as in [Theorem 4](#thm-wasserstein-distance-cdf). Let $\mathbb{F}_p(t) \ge \mathbb{F}_q(t)$ [for every](https://morrison-lab.github.io/mcs/chapters/predicates-quantifiers.html#def-universal-quantifier) $t$.
>
> Show that the [Wasserstein distance](#def-wasserstein-distance) is the [difference](https://morrison-lab.github.io/mds/algebra-basics.html#def-signed-difference) of the [expectations](expectation.llms.md#def-expectation), ${W_{1}\mathopen{}\left(p, q\right)\mathclose{}} = {\mathbb{E}\mathopen{}\left[Y\right]\mathclose{}} - {\mathbb{E}\mathopen{}\left[X\right]\mathclose{}}$.

> **NOTE:**
>
> *Solution 5*.
>
> Let ${\mathbb{1}\mathopen{}\left(X \le t\right)\mathclose{}}$ [denote](https://morrison-lab.github.io/mcs/chapters/expressions-algorithms.html#def-denotes) the [indicator](https://morrison-lab.github.io/mds/indicator-functions.html#def-indicator-function) that $X \le t$. For two numbers $x \le y$, the [difference](https://morrison-lab.github.io/mds/algebra-basics.html#def-signed-difference) ${\mathbb{1}\mathopen{}\left(x \le t\right)\mathclose{}} - {\mathbb{1}\mathopen{}\left(y \le t\right)\mathclose{}}$ is 1 for $t$ in $[x, y)$ and 0 elsewhere. For $y < x$, it is $-1$ for $t$ in $[y, x)$ and 0 elsewhere. In both cases:
>
> $$\int_{\mathbb{R}} \mathopen{}\left({\mathbb{1}\mathopen{}\left(x \le t\right)\mathclose{}} - {\mathbb{1}\mathopen{}\left(y \le t\right)\mathclose{}}\right)\mathclose{} \, dt = y - x
> \tag{23}$$
>
> Take any [coupling](#def-coupling) of $p$ and $q$, and let $D_t = {\mathbb{1}\mathopen{}\left(X \le t\right)\mathclose{}} - {\mathbb{1}\mathopen{}\left(Y \le t\right)\mathclose{}}$. An indicator’s [expectation](expectation.llms.md#def-expectation) is a [probability](probability-basics.llms.md#def-probability), so the [CDFs](cumulative-distributions.llms.md#def-cdf) satisfy:
>
> $$\mathbb{F}_p(t) - \mathbb{F}_q(t) = {\mathbb{E}\mathopen{}\left[D_t\right]\mathclose{}}
> \tag{24}$$
>
> Since $\mathopen{}\left|X - Y\right|\mathclose{} \le \mathopen{}\left|X\right|\mathclose{} + \mathopen{}\left|Y\right|\mathclose{}$, and $\mathopen{}\left|X\right|\mathclose{}$ and $\mathopen{}\left|Y\right|\mathclose{}$ have finite means, ${\mathbb{E}\mathopen{}\left[\mathopen{}\left|X - Y\right|\mathclose{}\right]\mathclose{}} < \infty$. So [Theorem: Fubini–Tonelli theorem, measure-theoretic form](fubini-tonelli.llms.md#thm-fubini-tonelli-measure) lets the expectation and the [integral](https://morrison-lab.github.io/mds/measures-integrals.html#def-integral) trade places. Start from [Theorem 4](#thm-wasserstein-distance-cdf):
>
> $$\begin{aligned}
> &{W_{1}\mathopen{}\left(p, q\right)\mathclose{}} \\
> &\;= \int_{\mathbb{R}} \mathopen{}\left|\mathbb{F}_p(t) - \mathbb{F}_q(t)\right|\mathclose{} \, dt
> && \text{(area)} \\
> &\;= \int_{\mathbb{R}} \mathopen{}\left(\mathbb{F}_p(t) - \mathbb{F}_q(t)\right)\mathclose{} \, dt
> && \text{(} \mathbb{F}_p \ge \mathbb{F}_q \text{)} \\
> &\;= \int_{\mathbb{R}} {\mathbb{E}\mathopen{}\left[D_t\right]\mathclose{}} \, dt
> && \text{(}\href{#eq-wasserstein-distance-ordered-difference}{\text{Equation~24}}\text{)} \\
> &\;= {\mathbb{E}\mathopen{}\left[\int_{\mathbb{R}} D_t \, dt\right]\mathclose{}}
> && \text{(swap)} \\
> &\;= {\mathbb{E}\mathopen{}\left[Y - X\right]\mathclose{}}
> && \text{(}\href{#eq-wasserstein-distance-ordered-indicators}{\text{Equation~23}}\text{)} \\
> &\;= {\mathbb{E}\mathopen{}\left[Y\right]\mathclose{}} - {\mathbb{E}\mathopen{}\left[X\right]\mathclose{}}
> && \text{(linearity)}
> \end{aligned}
> \tag{25}$$

> **NOTE:**
>
> **Corollary 1 (The Wasserstein distance is the difference of the means if one CDF is never below the other)**
>
> Let $X$ and $Y$ be two [random variables](random-variables.llms.md#def-random-variable) whose [absolute values](https://morrison-lab.github.io/mds/algebra-basics.html#def-absolute-value) have finite means (${\mathbb{E}\mathopen{}\left[\mathopen{}\left|X\right|\mathclose{}\right]\mathclose{}} < \infty$ and ${\mathbb{E}\mathopen{}\left[\mathopen{}\left|Y\right|\mathclose{}\right]\mathclose{}} < \infty$). Let $p$ and $q$ be their [distributions](random-variables.llms.md#def-distribution), and let $\mathbb{F}_p$ and $\mathbb{F}_q$ be their [CDFs](cumulative-distributions.llms.md#def-cdf). Suppose the CDF $\mathbb{F}_p$ is never below the CDF $\mathbb{F}_q$, so that $\mathbb{F}_p(t) \ge \mathbb{F}_q(t)$ [for every](https://morrison-lab.github.io/mcs/chapters/predicates-quantifiers.html#def-universal-quantifier) $t$. Then [Theorem 4](#thm-wasserstein-distance-cdf) gives:
>
> $${W_{1}\mathopen{}\left(p, q\right)\mathclose{}} = {\mathbb{E}\mathopen{}\left[Y\right]\mathclose{}} - {\mathbb{E}\mathopen{}\left[X\right]\mathclose{}}
> \tag{26}$$

> **NOTE:**
>
> *Proof*. The solution to [Exercise 5](#exr-wasserstein-distance-ordered-cdfs) calculates the area. A second way uses the [coupling](#def-coupling) in the [proof](https://morrison-lab.github.io/mcs/chapters/direct-proof.html#def-proof) of [Theorem 4](#thm-wasserstein-distance-cdf). There, $X = \inf {{\mathopen{}\left\{s : \mathbb{F}_p(s) \ge U\right\}\mathclose{}}}$ and $Y = \inf {{\mathopen{}\left\{s : \mathbb{F}_q(s) \ge U\right\}\mathclose{}}}$ for the same $U$. Since $\mathbb{F}_p(s) \ge \mathbb{F}_q(s)$, every $s$ with $\mathbb{F}_q(s) \ge U$ also has $\mathbb{F}_p(s) \ge U$. The [set](https://morrison-lab.github.io/mcs/chapters/sets.html#def-set) for $X$ therefore contains the set for $Y$, so its [infimum](https://morrison-lab.github.io/mds/algebra-convexity.html#def-infimum) is no larger: $X \le Y$. This coupling attains the [Wasserstein distance](#def-wasserstein-distance):
>
> $$\begin{aligned}
> {W_{1}\mathopen{}\left(p, q\right)\mathclose{}}
> &= {\mathbb{E}\mathopen{}\left[\mathopen{}\left|X - Y\right|\mathclose{}\right]\mathclose{}}
> && \text{(attained)} \\
> &= {\mathbb{E}\mathopen{}\left[Y - X\right]\mathclose{}}
> && \text{(} X \le Y \text{)} \\
> &= {\mathbb{E}\mathopen{}\left[Y\right]\mathclose{}} - {\mathbb{E}\mathopen{}\left[X\right]\mathclose{}}
> && \text{(linearity)}
> \end{aligned}
> \tag{27}$$

> **NOTE:**
>
> **Example 7 (Wasserstein distance between the fuel economies of American and Japanese car models)**
>
> Take the models in `data/auto.csv`, the data of the [car model](probability-basics.llms.md#exm-random-experiment) example. Let $p$ be the [distribution](random-variables.llms.md#def-distribution) of the fuel economy $X$ of an American model picked [at random](probability-basics.llms.md#def-random-choice), in miles per gallon, and let $q$ be the distribution of the fuel economy $Y$ of a Japanese model. The [Wasserstein distance](#def-wasserstein-distance) ${W_{1}\mathopen{}\left(p, q\right)\mathclose{}}$ is the [area between the two CDFs](#thm-wasserstein-distance-cdf). Both CDFs are constant between two neighboring values in the data, so the area is a [sum](https://morrison-lab.github.io/mds/algebra-sums.html#def-summation) of rectangles:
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
> american = auto.loc[auto["origin"] == 1, "mpg"]
> japanese = auto.loc[auto["origin"] == 3, "mpg"]
>
> values = np.unique(auto["mpg"])
> american_cdf = np.array([(american <= t).mean() for t in values])
> japanese_cdf = np.array([(japanese <= t).mean() for t in values])
>
> widths = np.diff(values)
> heights = american_cdf - japanese_cdf
> rectangles = widths * np.abs(heights[:-1])
> area = rectangles.sum()
> mean_difference = japanese.mean() - american.mean()
> print(f"area: {area:.2f}")
> #> area: 10.42
> print(f"difference of the means: {mean_difference:.2f}")
> #> difference of the means: 10.42
> ```
>
> ## R
>
> Show code
>
> ``` downlit
> auto <- readr::read_csv("data/auto.csv", show_col_types = FALSE)
> american <- auto$mpg[auto$origin == 1]
> japanese <- auto$mpg[auto$origin == 3]
>
> american_cdf <- stats::ecdf(american)
> japanese_cdf <- stats::ecdf(japanese)
> rectangles <- auto |>
>   dplyr::distinct(mpg) |>
>   dplyr::arrange(mpg) |>
>   dplyr::mutate(
>     next_mpg = dplyr::lead(mpg),
>     american = american_cdf(mpg),
>     japanese = japanese_cdf(mpg),
>     height = american - japanese
>   ) |>
>   tidyr::drop_na()
> area <- with(rectangles, sum((next_mpg - mpg) * abs(height)))
> mean_difference <- mean(japanese) - mean(american)
> c(area = area, `difference of the means` = mean_difference) |>
>   round(2)
> #>                    area difference of the means 
> #>                   10.42                   10.42
> ```
>
> > **NOTE:**
> >
> > Show code
> >
> > ``` python
> > import matplotlib.pyplot as plt
> >
> > starts = values[:-1]
> > ends = values[1:]
> > american_steps = american_cdf[:-1]
> > japanese_steps = japanese_cdf[:-1]
> >
> > fig, ax = plt.subplots(figsize=(6, 3.5), layout="constrained")
> > shading = ax.fill_between(
> >     values, japanese_cdf, american_cdf, step="post", color="0.85"
> > )
> > american_lines = ax.hlines(
> >     american_steps, starts, ends, colors="#0072B2", label="American"
> > )
> > japanese_lines = ax.hlines(
> >     japanese_steps, starts, ends, colors="#D55E00", label="Japanese"
> > )
> > ax.set_xlabel("fuel economy t (miles per gallon)")
> > ax.set_ylabel("fraction of models at or below t")
> > legend = ax.legend(title="origin")
> > plt.show()
> > ```
> >
> > Show code
> >
> > ``` downlit
> > origin_colors <- c(American = "#0072B2", Japanese = "#D55E00")
> > cdf_pieces <- rectangles |>
> >   dplyr::rename(
> >     `fuel economy t (miles per gallon)` = mpg,
> >     American = american,
> >     Japanese = japanese
> >   ) |>
> >   tidyr::pivot_longer(
> >     American:Japanese,
> >     names_to = "origin",
> >     values_to = "fraction of models at or below t"
> >   )
> > piece_aes <- ggplot2::aes(
> >   x = `fuel economy t (miles per gallon)`,
> >   xend = next_mpg,
> >   y = `fraction of models at or below t`,
> >   yend = `fraction of models at or below t`,
> >   colour = origin
> > )
> > gap_aes <- ggplot2::aes(
> >   xmin = mpg,
> >   xmax = next_mpg,
> >   ymin = japanese,
> >   ymax = american
> > )
> >
> > cdf_pieces |>
> >   ggplot2::ggplot() +
> >   piece_aes +
> >   ggplot2::geom_rect(
> >     gap_aes,
> >     data = rectangles,
> >     fill = "gray85",
> >     colour = "gray85",
> >     inherit.aes = FALSE
> >   ) +
> >   ggplot2::geom_segment(linewidth = 0.8) +
> >   ggplot2::scale_colour_manual(values = origin_colors) +
> >   ggplot2::theme_minimal()
> > ```
> >
> > ## Python
> >
> > [![Two rising step functions against fuel economy, from 9 to about 47 miles per gallon. The American one is to the left of the Japanese one and never below it. The region between them is shaded.](wasserstein-distance_files/figure-html/wasserstein-distance-auto-py-1.png)](wasserstein-distance_files/figure-html/wasserstein-distance-auto-py-1.png "Figure 5: CDFs of the fuel economy of an American and of a Japanese model. The shaded area is the Wasserstein distance.")
> >
> > ## R
> >
> > [![Two rising step functions against fuel economy, from 9 to about 47 miles per gallon. The American one is to the left of the Japanese one and never below it. The region between them is shaded.](wasserstein-distance_files/figure-html/wasserstein-distance-auto-r-3.png)](wasserstein-distance_files/figure-html/wasserstein-distance-auto-r-3.png "Figure 5: CDFs of the fuel economy of an American and of a Japanese model. The shaded area is the Wasserstein distance.")
> >
> > Figure 5: [CDFs](cumulative-distributions.llms.md#def-cdf) of the fuel economy of an American and of a Japanese model. The shaded area is the [Wasserstein distance](#def-wasserstein-distance).
>
> [Figure 5](#fig-wasserstein-distance-auto) shows that the American [CDF](cumulative-distributions.llms.md#def-cdf) is never below the Japanese one. [The Wasserstein distance is therefore the difference of the means](#cor-wasserstein-distance-ordered-cdfs). Every [coupling](#def-coupling) of an American and a Japanese model has the same [expected](expectation.llms.md#def-expectation) difference ${\mathbb{E}\mathopen{}\left[Y - X\right]\mathclose{}}$. The expected [absolute difference](https://morrison-lab.github.io/mds/algebra-basics.html#def-unsigned-difference) ${\mathbb{E}\mathopen{}\left[\mathopen{}\left|X - Y\right|\mathclose{}\right]\mathclose{}}$ depends on the coupling, and its smallest value is the Wasserstein distance, about 10.4 miles per gallon.

> **NOTE:**
>
> *Remark 1* (Uses of the Wasserstein distance). The [Wasserstein distance](#def-wasserstein-distance) is a [metric](https://morrison-lab.github.io/lads/linear-algebra-orthogonality.html#def-distance-metric) on the [distributions](random-variables.llms.md#def-distribution) with a finite mean [absolute value](https://morrison-lab.github.io/mds/algebra-basics.html#def-absolute-value) [\[6\]](#ref-peyre2019computational), Proposition 2.3. Some generative models are trained to make the Wasserstein distance between their output and the training data small, because it still changes when the two distributions share no values [\[5\]](#ref-arjovsky2017wasserstein). Peyré and Cuturi [\[6\]](#ref-peyre2019computational) cover higher dimensions, other orders, and [algorithms](https://morrison-lab.github.io/mcs/chapters/expressions-algorithms.html#def-algorithm).

# 5 Comparing the total variation and Wasserstein distances

The [total variation distance](divergences.llms.md#def-tv-distance) ignores how far apart the values are, and the [Wasserstein distance](#def-wasserstein-distance) uses it. If the total variation distance between two dice is small, must the Wasserstein distance between them be small too?

> **NOTE:**
>
> **Exercise 6 (Find the Wasserstein distance between a fair die and a loaded die)** Take the fair die and the loaded die of [Example 3](#exm-maximal-coupling).
>
> What is the [Wasserstein distance](#def-wasserstein-distance) between the [distributions](random-variables.llms.md#def-distribution) of the two rolls?

> **NOTE:**
>
> *Solution 6*.
>
> Let $X$ be the fair roll and $Y$ the loaded roll, with [distributions](random-variables.llms.md#def-distribution) $p$ and $q$. Every face below $6$ has less [probability](probability-basics.llms.md#def-probability) on the loaded die, so the [CDF](cumulative-distributions.llms.md#def-cdf) of the loaded die is never above the CDF of the fair die. [Corollary 1](#cor-wasserstein-distance-ordered-cdfs) then gives the [difference](https://morrison-lab.github.io/mds/algebra-basics.html#def-signed-difference) of the [means](expectation.llms.md#def-expectation):
>
> $$\begin{aligned}
> {W_{1}\mathopen{}\left(p, q\right)\mathclose{}}
> &= {\mathbb{E}\mathopen{}\left[Y\right]\mathclose{}} - {\mathbb{E}\mathopen{}\left[X\right]\mathclose{}}
> && \text{(ordered CDFs)} \\
> &= \mathopen{}\left((1 + 2 + 3 + 4 + 5) \cdot\tfrac{2}{15} + 6 \cdot\tfrac{1}{3}\right)\mathclose{} - \tfrac{7}{2}
> && \text{(two means)} \\
> &= 4 - \tfrac{7}{2}
> && \text{(add)} \\
> &= \tfrac{1}{2}
> && \text{(subtract)}
> \end{aligned}
> \tag{28}$$
>
> The [Wasserstein distance](#def-wasserstein-distance) is $\tfrac{1}{2}$.

> **NOTE:**
>
> **Corollary 2 (On the numbers 1 to K, the Wasserstein distance is between the total variation distance and K - 1 times it)**
>
> Let $p$ and $q$ be [probability mass functions](random-variables.llms.md#def-pmf) on ${\mathopen{}\left\{1, \ldots, K\right\}\mathclose{}}$. The [Wasserstein distance](#def-wasserstein-distance) between $p$ and $q$ is at least their [total variation distance](divergences.llms.md#def-tv-distance) and at most $K - 1$ times it:
>
> $${W_{1}\mathopen{}\left(p, q\right)\mathclose{}} \in \mathopen{}\left[{{d_{\mathrm{TV}}}\mathopen{}\left(p, q\right)\mathclose{}}, \ (K - 1) \cdot{{d_{\mathrm{TV}}}\mathopen{}\left(p, q\right)\mathclose{}}\right]\mathclose{}
> \tag{29}$$

> **NOTE:**
>
> *Proof*. Take any [coupling](#def-coupling) of $p$ and $q$. If $X$ and $Y$ are equal, then $\mathopen{}\left|X - Y\right|\mathclose{}$ is $0$. If they differ, then $\mathopen{}\left|X - Y\right|\mathclose{}$ is at least $1$ and at most $K - 1$. The [indicator](https://morrison-lab.github.io/mds/indicator-functions.html#def-indicator-function) ${\mathbb{1}\mathopen{}\left(X \ne Y\right)\mathclose{}}$ states both cases at once:
>
> $$\mathopen{}\left|X - Y\right|\mathclose{} \in \mathopen{}\left[{\mathbb{1}\mathopen{}\left(X \ne Y\right)\mathclose{}}, \ (K - 1) \cdot{\mathbb{1}\mathopen{}\left(X \ne Y\right)\mathclose{}}\right]\mathclose{}
> \tag{30}$$
>
> The [mean](expectation.llms.md#def-expectation) of the indicator is the [probability](probability-basics.llms.md#def-probability) that $X$ and $Y$ differ, by [Theorem: Expectation of the Bernoulli distribution](expectation.llms.md#thm-bernoulli-mean). An [expectation](expectation.llms.md#def-expectation) keeps the order of two variables, so the mean of $\mathopen{}\left|X - Y\right|\mathclose{}$ is between two multiples of that probability:
>
> $${\mathbb{E}\mathopen{}\left[\mathopen{}\left|X - Y\right|\mathclose{}\right]\mathclose{}} \in \mathopen{}\left[{\Pr\mathopen{}\left(X \ne Y\right)\mathclose{}}, \ (K - 1) \cdot{\Pr\mathopen{}\left(X \ne Y\right)\mathclose{}}\right]\mathclose{}
> \tag{31}$$
>
> **The [lower bound](https://morrison-lab.github.io/mds/algebra-convexity.html#def-lower-bound).** The left end of the [interval](https://morrison-lab.github.io/mcs/chapters/subsets.html#def-closed-interval) in [Equation 31](#eq-prf-tv-wasserstein) is at least ${{d_{\mathrm{TV}}}\mathopen{}\left(p, q\right)\mathclose{}}$ by [Theorem 1](#thm-coupling-inequality). So ${\mathbb{E}\mathopen{}\left[\mathopen{}\left|X - Y\right|\mathclose{}\right]\mathclose{}}$ is at least ${{d_{\mathrm{TV}}}\mathopen{}\left(p, q\right)\mathclose{}}$ in every coupling, and so is its [infimum](https://morrison-lab.github.io/mds/algebra-convexity.html#def-infimum), the [Wasserstein distance](#def-wasserstein-distance).
>
> **The [upper bound](https://morrison-lab.github.io/mds/algebra-convexity.html#def-upper-bound).** Take the coupling of [Theorem 2](#thm-maximal-coupling), in which ${\Pr\mathopen{}\left(X \ne Y\right)\mathclose{}} = {{d_{\mathrm{TV}}}\mathopen{}\left(p, q\right)\mathclose{}}$. The right end of the interval in [Equation 31](#eq-prf-tv-wasserstein) is then $(K - 1) \cdot{{d_{\mathrm{TV}}}\mathopen{}\left(p, q\right)\mathclose{}}$. The Wasserstein distance is at most ${\mathbb{E}\mathopen{}\left[\mathopen{}\left|X - Y\right|\mathclose{}\right]\mathclose{}}$ in this coupling.

> **NOTE:**
>
> **Example 8 (Two sure numbers reach either end of the range)**
>
> Let $K = 6$. Let $p$, $q$, and $r$ be the [point masses](point-masses.llms.md#def-point-mass) at $1$, $2$, and $6$. Any two of them share no value, so each [total variation distance](divergences.llms.md#def-tv-distance) is $1$. Two [point masses](point-masses.llms.md#def-point-mass) have only one [coupling](#def-coupling), so the [Wasserstein distance](#def-wasserstein-distance) is the [distance](https://morrison-lab.github.io/lads/linear-algebra-orthogonality.html#def-euclidean-distance) between the two numbers:
>
> - From $p$ to $q$ it is ${W_{1}\mathopen{}\left(p, q\right)\mathclose{}} = 1$, which is the smallest value that [Corollary 2](#cor-tv-wasserstein) allows.
> - From $p$ to $r$ it is ${W_{1}\mathopen{}\left(p, r\right)\mathclose{}} = 5$, which is the largest.
>
> The dice of [Exercise 6](#exr-wasserstein-dice) are in between: $\tfrac{1}{2}$ is at least $\tfrac{1}{6}$ and at most $5 \cdot\tfrac{1}{6}$. The [total variation distance](divergences.llms.md#def-tv-distance) depends only on how often a value must change, and the Wasserstein distance depends also on how far it moves.

# Definitions on this page

- [Definition 1 (Coupling)](#def-coupling)
- [Definition 2 (Wasserstein distance of order 1, earth mover’s distance)](#def-wasserstein-distance)

# References

\[1\]

Wikipedia contributors, “Coupling (probability) — Wikipedia, the free encyclopedia.” 2026. Available: <https://en.wikipedia.org/wiki/Coupling_(probability)>

\[2\]

Wikipedia contributors, “Total variation distance of probability measures — Wikipedia, the free encyclopedia.” 2026. Available: <https://en.wikipedia.org/wiki/Total_variation_distance_of_probability_measures>

\[3\]

Wikipedia contributors, “Wasserstein metric — Wikipedia, the free encyclopedia.” 2026. Available: <https://en.wikipedia.org/wiki/Wasserstein_metric>

\[4\]

Wikipedia contributors, “Earth mover’s distance — Wikipedia, the free encyclopedia.” 2026. Available: <https://en.wikipedia.org/wiki/Earth_mover%27s_distance>

\[5\]

M. Arjovsky, S. Chintala, and L. Bottou, “Wasserstein GAN,” *arXiv preprint arXiv:1701.07875*, 2017, doi: [10.48550/arXiv.1701.07875](https://doi.org/10.48550/arXiv.1701.07875).

\[6\]

G. Peyré and M. Cuturi, “Computational optimal transport: With applications to data science,” *Foundations and Trends in Machine Learning*, vol. 11, no. 5–6, pp. 355–607, 2019, doi: [10.1561/2200000073](https://doi.org/10.1561/2200000073).

Back to top
