# Almost sure convergence

Code

Published

Last modified: 2027-01-01 22:25:59 (PST)

The [weak law](limit-theorems.llms.md#thm-wlln) is about one large number of draws at a time: the [sample mean](https://morrison-lab.github.io/lads/linear-algebra-vectors.html#def-mean) is close to the [population mean](expectation.llms.md#def-expectation) with high [probability](probability-basics.llms.md#def-probability). This page asks about one whole [sequence](https://morrison-lab.github.io/mcs/chapters/functions.html#def-sequence) of draws: does the sample mean settle at the population mean and stay there?

# 1 Converging with probability one

> **NOTE:**
>
> **Definition 1 (Almost surely)**
>
> An [event](probability-basics.llms.md#def-event) $A$ happens **almost surely** (also called **with probability one** or **almost certainly**) if its [probability](probability-basics.llms.md#def-probability) is $1$ [\[1\]](#ref-wikipedia_almost_surely), [\[2\]](#ref-wiktionary_almost_surely):
>
> $${\Pr\mathopen{}\left(A\right)\mathclose{}} = 1
> \tag{1}$$

> **NOTE:**
>
> **Example 1 (A uniform variable almost surely misses one half)**
>
> Let $X$ have the [uniform distribution](random-variables.llms.md#def-uniform) on $\mathopen{}\left[0, 1\right]\mathclose{}$. So $X$ is a [continuous random variable](random-variables.llms.md#def-continuous-rv), and any single value [has probability zero](random-variables.llms.md#thm-zero-point-prob):
>
> $$\begin{aligned}
> {\Pr\mathopen{}\left(X \ne \tfrac{1}{2}\right)\mathclose{}}
> &= 1 - {\Pr\mathopen{}\left(X = \tfrac{1}{2}\right)\mathclose{}}
> && \text{(complement)} \\
> &= 1 - 0
> && \text{(one value)} \\
> &= 1
> && \text{(subtract)}
> \end{aligned}
> \tag{2}$$
>
> So $X \ne \frac{1}{2}$ [almost surely](#def-almost-surely). But $\frac{1}{2}$ is in the [interval](https://morrison-lab.github.io/mcs/chapters/subsets.html#def-interval), so the [event](probability-basics.llms.md#def-event) ${\mathopen{}\left\{X \ne \frac{1}{2}\right\}\mathclose{}}$ is not the whole [sample space](probability-basics.llms.md#def-sample-space). [Figure 1](#fig-almost-surely) shows the one value that it leaves out.
>
> > **NOTE:**
> >
> > Show code
> >
> > ``` downlit
> > left_out <- 0.5
> > interval_ends <- c(0, 1)
> >
> > uniform_density <-
> >   tibble::tibble(
> >     value = interval_ends,
> >     density = 1
> >   )
> >
> > value_label <- "Value (x)"
> > density_label <- "Density"
> >
> > density_plot <-
> >   uniform_density |>
> >   ggplot2::ggplot() +
> >   ggplot2::aes(
> >     x = value,
> >     y = density
> >   ) +
> >   ggplot2::geom_area(alpha = 0.3) +
> >   ggplot2::geom_line() +
> >   ggplot2::geom_vline(
> >     xintercept = left_out,
> >     linetype = "dashed"
> >   ) +
> >   ggplot2::annotate(
> >     "point",
> >     x = left_out,
> >     y = 0,
> >     shape = 21,
> >     size = 3,
> >     fill = "white"
> >   ) +
> >   ggplot2::labs(
> >     x = value_label,
> >     y = density_label
> >   )
> >
> > print(density_plot)
> > ```
> >
> > [![A horizontal line at density 1 over the values from 0 to 1, with a shaded rectangle under it. A dashed vertical line at one half splits the rectangle, and an open circle marks one half on its lower edge.](almost-sure-convergence_files/figure-html/unnamed-chunk-1-1.png)](almost-sure-convergence_files/figure-html/unnamed-chunk-1-1.png "Figure 1: The density of X: the dashed line at \frac{1}{2} has no area, so leaving out this value does not change the probability")
> >
> > Figure 1: The [density](random-variables.llms.md#def-pdf) of $X$: the dashed line at $\frac{1}{2}$ has no area, so leaving out this value does not change the [probability](probability-basics.llms.md#def-probability)

> **NOTE:**
>
> **Definition 2 (Almost sure convergence)**
>
> Let $X$ and the [sequence](https://morrison-lab.github.io/mcs/chapters/functions.html#def-sequence) $X_1, X_2, \ldots$ be [random variables](random-variables.llms.md#def-random-variable) on one [sample space](probability-basics.llms.md#def-sample-space) $\Omega$. The sequence **converges almost surely** to $X$ if this [event](probability-basics.llms.md#def-event) happens [almost surely](#def-almost-surely): the numbers $X_1(\omega), X_2(\omega), \ldots$ [converge to](https://morrison-lab.github.io/mds/algebra-polynomials.html#def-sequence-limit) the number $X(\omega)$, where $\omega$ is the [outcome](probability-basics.llms.md#def-experiment-outcome) [\[3\]](#ref-wikipedia_convergence_of_random_variables):
>
> $${\Pr\mathopen{}\left({\mathopen{}\left\{\omega\in \Omega: \lim_{n \to \infty} X_n(\omega) = X(\omega)\right\}\mathclose{}}\right)\mathclose{}} = 1
> \tag{3}$$
>
> The random variable $X$ may be a constant.

> **NOTE:**
>
> **Example 2 (Powers of a uniform variable converge to zero almost surely)**
>
> Let $U$ have the [uniform distribution](random-variables.llms.md#def-uniform) on $\mathopen{}\left[0, 1\right]\mathclose{}$, and let $X_n \stackrel{\text{def}}{=}U^n$. One value $u$ of $U$ fixes the whole [sequence](https://morrison-lab.github.io/mcs/chapters/functions.html#def-sequence) $u, u^2, u^3, \ldots$:
>
> - If $u < 1$, the sequence [converges to](https://morrison-lab.github.io/mds/algebra-polynomials.html#def-sequence-limit) $0$.
> - If $u = 1$, every term is $1$, and the sequence stays at $1$.
>
> The one exception [has probability zero](random-variables.llms.md#thm-zero-point-prob):
>
> $$\begin{aligned}
> {\Pr\mathopen{}\left(\lim_{n \to \infty} X_n = 0\right)\mathclose{}}
> &= {\Pr\mathopen{}\left(U < 1\right)\mathclose{}}
> && \text{(the two cases)} \\
> &= 1
> && \text{(one point has probability } 0 \text{)}
> \end{aligned}
> \tag{4}$$
>
> So $X_n$ [converges almost surely](#def-almost-sure-convergence) to $0$. [Figure 2](#fig-power-paths) draws the sequence for five values of $U$.
>
> > **NOTE:**
> >
> > Show code
> >
> > ``` downlit
> > uniform_values <- c(0.5, 0.8, 0.9, 0.97, 1)
> >
> > power_paths <-
> >   tidyr::expand_grid(
> >     uniform = uniform_values,
> >     exponent = 1:60
> >   ) |>
> >   dplyr::mutate(
> >     power = uniform^exponent,
> >     `Value of U` = factor(uniform)
> >   )
> >
> > exponent_label <- "Exponent (n)"
> > power_label <- "Power of the value of U"
> >
> > power_plot <-
> >   power_paths |>
> >   ggplot2::ggplot() +
> >   ggplot2::aes(
> >     x = exponent,
> >     y = power,
> >     color = `Value of U`,
> >     shape = `Value of U`
> >   ) +
> >   ggplot2::geom_point() +
> >   ggplot2::theme(legend.position = "bottom") +
> >   ggplot2::labs(
> >     x = exponent_label,
> >     y = power_label
> >   )
> >
> > print(power_plot)
> > ```
> >
> > [![Five sets of points against the exponent from 1 to 60. The points for 0.5, 0.8, 0.9, and 0.97 fall toward 0, the larger values more slowly. The points for 1 stay at 1.](almost-sure-convergence_files/figure-html/unnamed-chunk-2-1.png)](almost-sure-convergence_files/figure-html/unnamed-chunk-2-1.png "Figure 2: The powers U^n for five values of U: only the value 1 gives a sequence that does not converge to 0")
> >
> > Figure 2: The [powers](https://morrison-lab.github.io/mds/algebra-basics.html#def-power) $U^n$ for five values of $U$: only the value $1$ gives a [sequence](https://morrison-lab.github.io/mcs/chapters/functions.html#def-sequence) that does not [converge to](https://morrison-lab.github.io/mds/algebra-polynomials.html#def-sequence-limit) $0$

# 2 Events that happen infinitely often

> **NOTE:**
>
> **Theorem 1 (The union bound: the probability of a union of events is at most the sum of their probabilities)**
>
> Let $A_1, A_2, \ldots$ be a [sequence](https://morrison-lab.github.io/mcs/chapters/functions.html#def-sequence) of [events](probability-basics.llms.md#def-event). The [probability](probability-basics.llms.md#def-probability) ${\Pr\mathopen{}\left(\bigcup_{n = 1}^{\infty} A_n\right)\mathclose{}}$ of their [union](https://morrison-lab.github.io/mcs/chapters/set-operations.html#def-indexed-union) is at most the [sum](https://morrison-lab.github.io/mds/algebra-polynomials.html#def-infinite-sum) of their probabilities [\[4\]](#ref-wikipedia_booles_inequality):
>
> $${\Pr\mathopen{}\left(\bigcup_{n = 1}^{\infty} A_n\right)\mathclose{}} \le \sum_{n=1}^{\infty} {\Pr\mathopen{}\left(A_n\right)\mathclose{}}
> \tag{5}$$

> **NOTE:**
>
> *Proof*. Let $B_n$ be the [event](probability-basics.llms.md#def-event) that $A_n$ happens and none of $A_1, \ldots, A_{n - 1}$ does.
>
> - An [outcome](probability-basics.llms.md#def-experiment-outcome) in at least one $A_n$ is in exactly one $B_n$, the one with the smallest such $n$. So the $B_n$ are [pairwise disjoint](https://morrison-lab.github.io/mcs/chapters/set-operations.html#def-pairwise-disjoint), and they have the same [union](https://morrison-lab.github.io/mcs/chapters/set-operations.html#def-indexed-union) as the $A_n$.
> - Each $B_n$ is a [subset of](https://morrison-lab.github.io/mcs/chapters/subsets.html#def-subset) $A_n$, so its [probability](probability-basics.llms.md#def-probability) ${\Pr\mathopen{}\left(B_n\right)\mathclose{}}$ is at most ${\Pr\mathopen{}\left(A_n\right)\mathclose{}}$, by [Theorem: An event has at least the probability of every event inside it](probability-basics.llms.md#thm-prob-monotone).
>
> These facts and [countable additivity](probability-basics.llms.md#thm-kolmogorov-axioms) give:
>
> $$\begin{aligned}
> {\Pr\mathopen{}\left(\bigcup_{n = 1}^{\infty} A_n\right)\mathclose{}}
> &= {\Pr\mathopen{}\left(\bigcup_{n = 1}^{\infty} B_n\right)\mathclose{}}
> && \text{(same union)} \\
> &= \sum_{n=1}^{\infty} {\Pr\mathopen{}\left(B_n\right)\mathclose{}}
> && \text{(countable additivity)} \\
> &\le \sum_{n=1}^{\infty} {\Pr\mathopen{}\left(A_n\right)\mathclose{}}
> && \text{(each } {\Pr\mathopen{}\left(B_n\right)\mathclose{}} \le {\Pr\mathopen{}\left(A_n\right)\mathclose{}} \text{)}
> \end{aligned}
> \tag{6}$$

> **NOTE:**
>
> **Example 3 (A day of only heads, when the number of flips grows by one each day)**
>
> On day $n$, for $n = 1, 2, \ldots$, flip a fair coin $n + 4$ times, with every flip [independent](independence.llms.md#def-indpt) of all the others. Let $A_n$ be the [event](probability-basics.llms.md#def-event) that all the flips of day $n$ are heads. Its [probability](probability-basics.llms.md#def-probability) is $2^{-(n + 4)}$. [Theorem 1](#thm-countable-union-bound) gives a [bound](https://morrison-lab.github.io/mcs/chapters/subsets.html#def-bound) on the probability that such a day ever comes:
>
> $$\begin{aligned}
> {\Pr\mathopen{}\left(\bigcup_{n = 1}^{\infty} A_n\right)\mathclose{}}
> &\le \sum_{n=1}^{\infty} 2^{-(n + 4)}
> && \text{(}\href{#eq-countable-union-bound}{\text{Equation~5}}\text{)} \\
> &= \frac{1}{16} \sum_{n=1}^{\infty} 2^{-n}
> && \text{(factor)} \\
> &= \frac{1}{16}
> && \text{(the powers add up to } 1 \text{)}
> \end{aligned}
> \tag{7}$$
>
> The last equality is [the sum of geometric probabilities](geometric-distribution.llms.md#lem-geometric-partial-sum) with success probability $\frac{1}{2}$.

> **NOTE:**
>
> **Definition 3 (Infinitely often)**
>
> Let $A_1, A_2, \ldots$ be a [sequence](https://morrison-lab.github.io/mcs/chapters/functions.html#def-sequence) of [events](probability-basics.llms.md#def-event). The event that the $A_n$ happen **infinitely often** is the [set](https://morrison-lab.github.io/mcs/chapters/sets.html#def-set) of [outcomes](probability-basics.llms.md#def-experiment-outcome) that are in infinitely many of the $A_n$ [\[5, p. 53\]](#ref-billingsley1995probability). An outcome is in infinitely many of them [exactly when](https://morrison-lab.github.io/mcs/chapters/propositional-logic.html#def-iff), [for every](https://morrison-lab.github.io/mcs/chapters/predicates-quantifiers.html#def-universal-quantifier) $m$, it is in at least one $A_n$ with $n \ge m$. So the event is an [intersection](https://morrison-lab.github.io/mcs/chapters/set-operations.html#def-indexed-intersection) of [unions](https://morrison-lab.github.io/mcs/chapters/set-operations.html#def-indexed-union):
>
> $${\mathopen{}\left\{A_n \text{ infinitely often}\right\}\mathclose{}} \stackrel{\text{def}}{=}\bigcap_{m = 1}^{\infty} \bigcup_{n = m}^{\infty} A_n
> \tag{8}$$

> **NOTE:**
>
> **Example 4 (A fair coin lands heads infinitely often, almost surely)**
>
> Flip a fair coin again and again, with each flip [independent](independence.llms.md#def-indpt) of the others. Let $A_n$ be the [event](probability-basics.llms.md#def-event) that flip $n$ lands heads.
>
> Let $m$ be a positive whole number. If no flip from flip $m$ on lands heads, then the $k$ flips from flip $m$ on are all tails, [for every](https://morrison-lab.github.io/mcs/chapters/predicates-quantifiers.html#def-universal-quantifier) $k$. The flips are [independent](independence.llms.md#def-indpt), so these $k$ flips are all tails with [probability](probability-basics.llms.md#def-probability) $2^{-k}$. So [Theorem: An event has at least the probability of every event inside it](probability-basics.llms.md#thm-prob-monotone) gives:
>
> $${\Pr\mathopen{}\left(\text{no heads from flip } m \text{ on}\right)\mathclose{}} \le 2^{-k}
> \tag{9}$$
>
> The right side [converges to](https://morrison-lab.github.io/mds/algebra-polynomials.html#def-sequence-limit) $0$ as $k$ grows, so the [probability](probability-basics.llms.md#def-probability) on the left is $0$. The $A_n$ fail to happen [infinitely often](#def-infinitely-often) only if, for some $m$, no flip from flip $m$ on lands heads. [Theorem 1](#thm-countable-union-bound) adds up these probabilities over $m$:
>
> $$\begin{aligned}
> &1 - {\Pr\mathopen{}\left(A_n \text{ infinitely often}\right)\mathclose{}} \\
> &\le \sum_{m=1}^{\infty} {\Pr\mathopen{}\left(\text{no heads from flip } m \text{ on}\right)\mathclose{}}
> && \text{(union bound)} \\
> &= 0
> && \text{(each term is } 0 \text{)}
> \end{aligned}
> \tag{10}$$
>
> So the coin lands heads infinitely often, [almost surely](#def-almost-surely). [Figure 3](#fig-infinitely-often) counts the heads in five simulations.
>
> > **NOTE:**
> >
> > Show code
> >
> > ``` downlit
> > set.seed(842)
> > n_coins <- 5
> > n_flips <- 200
> > n_outcomes <- n_coins * n_flips
> > coins <- seq_len(n_coins)
> > flips <- seq_len(n_flips)
> >
> > heads_counts <-
> >   tidyr::expand_grid(
> >     coin = coins,
> >     flip = flips
> >   ) |>
> >   dplyr::mutate(
> >     is_heads = stats::runif(n_outcomes) < 0.5,
> >     Simulation = factor(coin)
> >   ) |>
> >   dplyr::mutate(
> >     heads = cumsum(is_heads),
> >     .by = "coin"
> >   )
> >
> > flip_label <- "Number of flips"
> > heads_label <- "Number of heads so far"
> >
> > heads_count_plot <-
> >   heads_counts |>
> >   ggplot2::ggplot() +
> >   ggplot2::aes(
> >     x = flip,
> >     y = heads,
> >     color = Simulation
> >   ) +
> >   ggplot2::geom_step() +
> >   ggplot2::theme(legend.position = "bottom") +
> >   ggplot2::labs(
> >     x = flip_label,
> >     y = heads_label
> >   )
> >
> > print(heads_count_plot)
> > ```
> >
> > [![Five rising step-like paths of the number of heads against the number of flips from 1 to 200. Every path rises throughout, with short level stretches, and all end between 80 and 120 heads.](almost-sure-convergence_files/figure-html/unnamed-chunk-3-1.png)](almost-sure-convergence_files/figure-html/unnamed-chunk-3-1.png "Figure 3: The number of heads in five simulated sequences of flips: in an infinite sequence, the count almost surely never stops rising")
> >
> > Figure 3: The number of heads in five simulated [sequences](https://morrison-lab.github.io/mcs/chapters/functions.html#def-sequence) of flips: in an infinite sequence, the count [almost surely](#def-almost-surely) never stops rising

> **NOTE:**
>
> **Theorem 2 (The first Borel-Cantelli lemma: the probability of infinitely many of the events is zero when their probabilities have a finite sum)**
>
> Let $A_1, A_2, \ldots$ be a [sequence](https://morrison-lab.github.io/mcs/chapters/functions.html#def-sequence) of [events](probability-basics.llms.md#def-event), and suppose that the [sum](https://morrison-lab.github.io/mds/algebra-polynomials.html#def-infinite-sum) $\sum_{n=1}^{\infty} {\Pr\mathopen{}\left(A_n\right)\mathclose{}}$ of their [probabilities](probability-basics.llms.md#def-probability) is less than $\infty$. Then the probability ${\Pr\mathopen{}\left(A_n \text{ infinitely often}\right)\mathclose{}}$ that the $A_n$ happen [infinitely often](#def-infinitely-often) is $0$ [\[5, p. 59\]](#ref-billingsley1995probability), [\[6\]](#ref-wikipedia_borel_cantelli_lemma):
>
> $${\Pr\mathopen{}\left(A_n \text{ infinitely often}\right)\mathclose{}} = 0
> \tag{11}$$

> **NOTE:**
>
> *Proof*. Let $m$ be a positive whole number. An [outcome](probability-basics.llms.md#def-experiment-outcome) in infinitely many of the $A_n$ is in some $A_n$ with $n \ge m$, so [Theorem: An event has at least the probability of every event inside it](probability-basics.llms.md#thm-prob-monotone) applies:
>
> $$\begin{aligned}
> &{\Pr\mathopen{}\left(A_n \text{ infinitely often}\right)\mathclose{}} \\
> &\le {\Pr\mathopen{}\left(\bigcup_{n = m}^{\infty} A_n\right)\mathclose{}}
> && \text{(subset)} \\
> &\le \sum_{n = m}^{\infty} {\Pr\mathopen{}\left(A_n\right)\mathclose{}}
> && \text{(}\href{#thm-countable-union-bound}{\text{Theorem~1}}\text{)} \\
> &= \sum_{n=1}^{\infty} {\Pr\mathopen{}\left(A_n\right)\mathclose{}} - \sum_{n=1}^{m - 1} {\Pr\mathopen{}\left(A_n\right)\mathclose{}}
> && \text{(the whole sum is less than } \infty \text{)}
> \end{aligned}
> \tag{12}$$
>
> As $m$ grows, the [partial sums](https://morrison-lab.github.io/mds/algebra-polynomials.html#def-partial-sum) $\sum_{n=1}^{m - 1} {\Pr\mathopen{}\left(A_n\right)\mathclose{}}$ [converge to](https://morrison-lab.github.io/mds/algebra-polynomials.html#def-sequence-limit) the whole [sum](https://morrison-lab.github.io/mds/algebra-polynomials.html#def-infinite-sum), so the last line [converges to](https://morrison-lab.github.io/mds/algebra-polynomials.html#def-sequence-limit) $0$. The left side does not depend on $m$, so it is $0$.

> **NOTE:**
>
> **Example 5 (Only finitely many days of only heads)**
>
> In [Example 3](#exm-countable-union-bound), the [probabilities](probability-basics.llms.md#def-probability) of the days of only heads add up to $\frac{1}{16}$. [Theorem 2](#thm-borel-cantelli) shows that such days do not come [infinitely often](#def-infinitely-often), [almost surely](#def-almost-surely):
>
> $${\Pr\mathopen{}\left(A_n \text{ infinitely often}\right)\mathclose{}} = 0
> \tag{13}$$
>
> If the coin is flipped $5$ times on every day instead, each day has the same probability $2^{-5}$ of only heads. The [sum](https://morrison-lab.github.io/mds/algebra-polynomials.html#def-infinite-sum) of those probabilities is $\infty$, so [Theorem 2](#thm-borel-cantelli) says nothing. The [probability](probability-basics.llms.md#def-probability) that none of the first $k$ days is a day of only heads is then $(1 - 2^{-5})^k$, which [converges to](https://morrison-lab.github.io/mds/algebra-polynomials.html#def-sequence-limit) $0$ as $k$ grows. The same reasoning as in [Example 4](#exm-infinitely-often) shows that such days come infinitely often, almost surely. [Figure 4](#fig-heads-days) compares the two [sums](https://morrison-lab.github.io/mds/algebra-sums.html#def-summation).
>
> > **NOTE:**
> >
> > Show code
> >
> > ``` downlit
> > schedule_names <- c("5 flips every day", "one more flip each day")
> >
> > heads_days <-
> >   tibble::tibble(day = 1:60) |>
> >   dplyr::mutate(
> >     fixed_probability = 2^-5,
> >     growing_probability = 2^-(day + 4),
> >     `5 flips every day` = cumsum(fixed_probability),
> >     `one more flip each day` = cumsum(growing_probability)
> >   ) |>
> >   tidyr::pivot_longer(
> >     cols = dplyr::all_of(schedule_names),
> >     names_to = "Schedule",
> >     values_to = "total"
> >   )
> >
> > day_label <- "Number of days"
> > total_label <- "Sum of the probabilities so far"
> >
> > heads_plot <-
> >   heads_days |>
> >   ggplot2::ggplot() +
> >   ggplot2::aes(
> >     x = day,
> >     y = total,
> >     color = Schedule,
> >     shape = Schedule
> >   ) +
> >   ggplot2::geom_point() +
> >   ggplot2::theme(legend.position = "bottom") +
> >   ggplot2::labs(
> >     x = day_label,
> >     y = total_label
> >   )
> >
> > print(heads_plot)
> > ```
> >
> > [![Two sets of points against the number of days from 1 to 60. The points for 5 flips every day rise along a straight line to about 1.9. The points for one more flip each day rise to 0.0625 within a few days and stay there.](almost-sure-convergence_files/figure-html/unnamed-chunk-5-1.png)](almost-sure-convergence_files/figure-html/unnamed-chunk-5-1.png "Figure 4: The sum of the probabilities of a day of only heads, up to each day, for two schedules of flips")
> >
> > Figure 4: The [sum](https://morrison-lab.github.io/mds/algebra-sums.html#def-summation) of the [probabilities](probability-basics.llms.md#def-probability) of a day of only heads, up to each day, for two schedules of flips

# 3 Almost surely and in probability

> **NOTE:**
>
> **Theorem 3 (Almost sure convergence to a constant implies convergence in probability)**
>
> Let the [random variables](random-variables.llms.md#def-random-variable) $X_1, X_2, \ldots$ [converge almost surely](#def-almost-sure-convergence) to a constant $c$. Then they [converge in probability](limit-theorems.llms.md#def-convergence-in-probability) to $c$ [\[5, p. 268\]](#ref-billingsley1995probability):
>
> $$X_n \overset{\scriptstyle p}{\longrightarrow}c
> \tag{14}$$

> **NOTE:**
>
> *Proof*. Let $\varepsilon$ be a positive number. Let $A_n$ be the [event](probability-basics.llms.md#def-event) that $\mathopen{}\left|X_k - c\right|\mathclose{} \ge \varepsilon$ for at least one $k \ge n$. These events shrink as $n$ grows: $A_1 \supseteq A_2 \supseteq \cdots$.
>
> Let $B$ be the [intersection](https://morrison-lab.github.io/mcs/chapters/set-operations.html#def-indexed-intersection) of all the $A_n$. For an [outcome](probability-basics.llms.md#def-experiment-outcome) in $B$, infinitely many of the $X_k$ are at least $\varepsilon$ away from $c$, so the $X_k$ do not [converge to](https://morrison-lab.github.io/mds/algebra-polynomials.html#def-sequence-limit) $c$. [Almost sure convergence](#def-almost-sure-convergence) therefore gives:
>
> $${\Pr\mathopen{}\left(B\right)\mathclose{}} = 0
> \tag{15}$$
>
> The events $A_n \setminus B$ also shrink as $n$ grows, and no outcome is in all of them. [Continuity of probability](probability-basics.llms.md#thm-continuity-probability) shows that the [probability](probability-basics.llms.md#def-probability) ${\Pr\mathopen{}\left(A_n \setminus B\right)\mathclose{}}$ [converges to](https://morrison-lab.github.io/mds/algebra-polynomials.html#def-sequence-limit) $0$. The event $\mathopen{}\left|X_n - c\right|\mathclose{} \ge \varepsilon$ is a [subset of](https://morrison-lab.github.io/mcs/chapters/subsets.html#def-subset) $A_n$, so [Theorem: An event has at least the probability of every event inside it](probability-basics.llms.md#thm-prob-monotone) applies:
>
> $$\begin{aligned}
> {\Pr\mathopen{}\left(\mathopen{}\left|X_n - c\right|\mathclose{} \ge \varepsilon\right)\mathclose{}}
> &\le {\Pr\mathopen{}\left(A_n\right)\mathclose{}}
> && \text{(take } k = n \text{)} \\
> &= {\Pr\mathopen{}\left(A_n \setminus B\right)\mathclose{}} + {\Pr\mathopen{}\left(B\right)\mathclose{}}
> && \text{(} B \subseteq A_n \text{)} \\
> &= {\Pr\mathopen{}\left(A_n \setminus B\right)\mathclose{}}
> && \text{(} {\Pr\mathopen{}\left(B\right)\mathclose{}} = 0 \text{)}
> \end{aligned}
> \tag{16}$$
>
> So ${\Pr\mathopen{}\left(\mathopen{}\left|X_n - c\right|\mathclose{} \ge \varepsilon\right)\mathclose{}}$ converges to $0$, [for every](https://morrison-lab.github.io/mcs/chapters/predicates-quantifiers.html#def-universal-quantifier) positive $\varepsilon$.

> **NOTE:**
>
> **Example 6 (Powers of a uniform variable also converge to zero in probability)**
>
> In [Example 2](#exm-almost-sure-convergence), $X_n = U^n$ [converges almost surely](#def-almost-sure-convergence) to $0$. [Theorem 3](#thm-almost-sure-in-probability) then gives [convergence in probability](limit-theorems.llms.md#def-convergence-in-probability). The [probability](probability-basics.llms.md#def-probability) that $X_n$ is at least $\varepsilon$ away from $0$ can also be computed. Let $\varepsilon\in (0, 1)$:
>
> $$\begin{aligned}
> {\Pr\mathopen{}\left(\mathopen{}\left|X_n - 0\right|\mathclose{} \ge \varepsilon\right)\mathclose{}}
> &= {\Pr\mathopen{}\left(U^n \ge \varepsilon\right)\mathclose{}}
> && \text{(powers of } U \text{ are not negative)} \\
> &= {\Pr\mathopen{}\left(U \ge \varepsilon^{1/n}\right)\mathclose{}}
> && \text{(take the } n \text{th root)} \\
> &= 1 - \varepsilon^{1/n}
> && \text{(uniform distribution)}
> \end{aligned}
> \tag{17}$$
>
> As $n$ grows, $\varepsilon^{1/n}$ [converges to](https://morrison-lab.github.io/mds/algebra-polynomials.html#def-sequence-limit) $1$, so the probability converges to $0$. [Figure 5](#fig-power-tail) draws it for three values of $\varepsilon$.
>
> > **NOTE:**
> >
> > Show code
> >
> > ``` downlit
> > tolerances <- c(0.01, 0.1, 0.5)
> >
> > power_tails <-
> >   tidyr::expand_grid(
> >     tolerance = tolerances,
> >     exponent = 1:60
> >   ) |>
> >   dplyr::mutate(
> >     probability = 1 - tolerance^(1 / exponent),
> >     `Distance` = factor(tolerance)
> >   )
> >
> > exponent_label <- "Exponent (n)"
> > tail_label <- "Probability of at least the distance"
> >
> > tail_plot <-
> >   power_tails |>
> >   ggplot2::ggplot() +
> >   ggplot2::aes(
> >     x = exponent,
> >     y = probability,
> >     color = Distance,
> >     shape = Distance
> >   ) +
> >   ggplot2::geom_point() +
> >   ggplot2::theme(legend.position = "bottom") +
> >   ggplot2::labs(
> >     x = exponent_label,
> >     y = tail_label
> >   )
> >
> > print(tail_plot)
> > ```
> >
> > [![Three falling sets of points against the exponent from 1 to 60. At each exponent the points for 0.01 are highest and those for 0.5 lowest. All three fall toward 0.](almost-sure-convergence_files/figure-html/unnamed-chunk-6-1.png)](almost-sure-convergence_files/figure-html/unnamed-chunk-6-1.png "Figure 5: The probability that U^n is at least 0.01, 0.1, or 0.5 away from 0")
> >
> > Figure 5: The [probability](probability-basics.llms.md#def-probability) that $U^n$ is at least $0.01$, $0.1$, or $0.5$ away from $0$

> **NOTE:**
>
> **Example 7 (Shrinking intervals that keep sweeping across the unit interval)**
>
> The [converse](https://morrison-lab.github.io/mcs/chapters/propositional-logic.html#def-converse) of [Theorem 3](#thm-almost-sure-in-probability) is false. This example is a standard one [\[5, p. 71\]](#ref-billingsley1995probability).
>
> Let $U$ have the [uniform distribution](random-variables.llms.md#def-uniform) on $[0, 1)$. Cut $[0, 1)$ into [intervals](https://morrison-lab.github.io/mcs/chapters/subsets.html#def-interval) in rounds. Round $k$, for $k = 0, 1, 2, \ldots$, has $2^k$ intervals of length $2^{-k}$, from left to right. Number all the intervals in order: $1, 2, 3$, and so on. Let $X_n$ be the [indicator](https://morrison-lab.github.io/mds/indicator-functions.html#def-indicator-function) of the [event](probability-basics.llms.md#def-event) that $U$ is in interval $n$.
>
> Interval $n$ is in some round $k$. Rounds $0$ to $k$ have fewer than $2^{k + 1}$ intervals in all, so $n < 2^{k + 1}$. Let $\varepsilon$ be in $(0, 1]$:
>
> $$\begin{aligned}
> {\Pr\mathopen{}\left(\mathopen{}\left|X_n - 0\right|\mathclose{} \ge \varepsilon\right)\mathclose{}}
> &= {\Pr\mathopen{}\left(X_n = 1\right)\mathclose{}}
> && \text{(the values are } 0 \text{ and } 1 \text{)} \\
> &= 2^{-k}
> && \text{(length of interval } n \text{)} \\
> &< \frac{2}{n}
> && \text{(} n < 2^{k + 1} \text{)}
> \end{aligned}
> \tag{18}$$
>
> For $\varepsilon> 1$, the [probability](probability-basics.llms.md#def-probability) is $0$, because $X_n$ is never more than $1$. So [for every](https://morrison-lab.github.io/mcs/chapters/predicates-quantifiers.html#def-universal-quantifier) positive $\varepsilon$ the probability [converges to](https://morrison-lab.github.io/mds/algebra-polynomials.html#def-sequence-limit) $0$, and $X_n$ [converges in probability](limit-theorems.llms.md#def-convergence-in-probability) to $0$.
>
> Each round covers $[0, 1)$ once. So whatever value $u$ the variable $U$ takes, exactly one interval of each round holds $u$. The [sequence](https://morrison-lab.github.io/mcs/chapters/functions.html#def-sequence) $X_1, X_2, \ldots$ therefore takes the value $1$ once in every round. Every round after round $0$ also has an interval without $u$, so the sequence takes the value $0$ in each of those rounds. Both values come [infinitely often](#def-infinitely-often). Such a sequence has no [limit](https://morrison-lab.github.io/mds/algebra-polynomials.html#def-sequence-limit), whatever $u$ is, so the $X_n$ do not [converge almost surely](#def-almost-sure-convergence). [Figure 6](#fig-sweeping-intervals) draws the first five rounds.
>
> > **NOTE:**
> >
> > Show code
> >
> > ``` downlit
> > uniform_value <- 0.3
> >
> > sweep <-
> >   tibble::tibble(interval = 1:31) |>
> >   dplyr::mutate(
> >     round = floor(log2(interval)),
> >     length = 2^-round,
> >     left = (interval - 2^round) * length,
> >     right = left + length,
> >     is_hit = left <= uniform_value & uniform_value < right,
> >     `Indicator` = dplyr::if_else(is_hit, "1", "0")
> >   )
> >
> > position_label <- "Value of U"
> > interval_label <- "Number of the interval (n)"
> > hit_widths <- c(
> >   "0" = 0.6,
> >   "1" = 1.8
> > )
> >
> > sweep_plot <-
> >   sweep |>
> >   ggplot2::ggplot() +
> >   ggplot2::aes(
> >     x = left,
> >     xend = right,
> >     y = interval,
> >     yend = interval,
> >     color = Indicator,
> >     linewidth = Indicator
> >   ) +
> >   ggplot2::geom_segment() +
> >   ggplot2::geom_vline(
> >     xintercept = uniform_value,
> >     linetype = "dashed"
> >   ) +
> >   ggplot2::scale_linewidth_manual(values = hit_widths) +
> >   ggplot2::theme(legend.position = "bottom") +
> >   ggplot2::labs(
> >     x = position_label,
> >     y = interval_label
> >   )
> >
> > print(sweep_plot)
> > ```
> >
> > [![Horizontal segments for intervals 1 to 31, one above the other. In each of five rounds the segments move from 0 to 1, and they are half as long as in the round before. A dashed vertical line at 0.3 meets one segment of each round, and those five segments are marked.](almost-sure-convergence_files/figure-html/unnamed-chunk-7-1.png)](almost-sure-convergence_files/figure-html/unnamed-chunk-7-1.png "Figure 6: The first 31 intervals, with the value U = 0.3 as a dashed line: the indicator X_n is 1 for the thick segments, one in each round")
> >
> > Figure 6: The first $31$ [intervals](https://morrison-lab.github.io/mcs/chapters/subsets.html#def-interval), with the value $U = 0.3$ as a dashed line: the [indicator](https://morrison-lab.github.io/mds/indicator-functions.html#def-indicator-function) $X_n$ is $1$ for the thick segments, one in each round

> **NOTE:**
>
> **Theorem 4 (Convergence is almost sure when the probabilities of large errors have a finite sum)**
>
> Let $X_1, X_2, \ldots$ be [random variables](random-variables.llms.md#def-random-variable), and let $c$ be a constant. Suppose that, [for every](https://morrison-lab.github.io/mcs/chapters/predicates-quantifiers.html#def-universal-quantifier) positive number $\varepsilon$, the [sum](https://morrison-lab.github.io/mds/algebra-polynomials.html#def-infinite-sum) over $n$ of the [probabilities](probability-basics.llms.md#def-probability) ${\Pr\mathopen{}\left(\mathopen{}\left|X_n - c\right|\mathclose{} \ge \varepsilon\right)\mathclose{}}$ is less than $\infty$. Then the $X_n$ [converge almost surely](#def-almost-sure-convergence) to $c$:
>
> $${\Pr\mathopen{}\left(\lim_{n \to \infty} X_n = c\right)\mathclose{}} = 1
> \tag{19}$$

> **NOTE:**
>
> *Proof*. For $k = 1, 2, \ldots$, let $B_k$ be the [event](probability-basics.llms.md#def-event) that $\mathopen{}\left|X_n - c\right|\mathclose{} \ge \frac{1}{k}$ happens [infinitely often](#def-infinitely-often). The assumption with $\varepsilon= \frac{1}{k}$ and [Theorem 2](#thm-borel-cantelli) give:
>
> $${\Pr\mathopen{}\left(B_k\right)\mathclose{}} = 0
> \tag{20}$$
>
> Consider an [outcome](probability-basics.llms.md#def-experiment-outcome) in none of the $B_k$. Let $\varepsilon$ be a positive number, and choose $k$ with $\frac{1}{k} \le \varepsilon$. Only [finitely many](https://morrison-lab.github.io/mcs/chapters/cardinality.html#def-finite-set) of the $X_n$ are at least $\frac{1}{k}$ away from $c$. So all the $X_n$ from some $n$ on are less than $\varepsilon$ away from $c$. The same is true [for every](https://morrison-lab.github.io/mcs/chapters/predicates-quantifiers.html#def-universal-quantifier) positive $\varepsilon$, so the $X_n$ [converge to](https://morrison-lab.github.io/mds/algebra-polynomials.html#def-sequence-limit) $c$ for this outcome.
>
> The $X_n$ therefore fail to converge to $c$ only for outcomes in at least one $B_k$, so [Theorem: An event has at least the probability of every event inside it](probability-basics.llms.md#thm-prob-monotone) applies:
>
> $$\begin{aligned}
> 1 - {\Pr\mathopen{}\left(\lim_{n \to \infty} X_n = c\right)\mathclose{}}
> &\le {\Pr\mathopen{}\left(\bigcup_{k = 1}^{\infty} B_k\right)\mathclose{}}
> && \text{(subset)} \\
> &\le \sum_{k=1}^{\infty} {\Pr\mathopen{}\left(B_k\right)\mathclose{}}
> && \text{(}\href{#thm-countable-union-bound}{\text{Theorem~1}}\text{)} \\
> &= 0
> && \text{(each term is } 0 \text{)}
> \end{aligned}
> \tag{21}$$

> **NOTE:**
>
> **Example 8 (The smallest of many uniform variables converges to zero almost surely)**
>
> Let $U_1, U_2, \ldots$ be [independent](independence.llms.md#def-indpt) variables with the [uniform distribution](random-variables.llms.md#def-uniform) on $\mathopen{}\left[0, 1\right]\mathclose{}$, and let $X_n$ be the smallest of the first $n$ of them. Let $\varepsilon\in (0, 1)$. [Theorem: The survival function of the smallest of independent variables is the product of their survival functions](largest-smallest.llms.md#thm-survival-smallest) gives the second equality:
>
> $$\begin{aligned}
> {\Pr\mathopen{}\left(\mathopen{}\left|X_n - 0\right|\mathclose{} \ge \varepsilon\right)\mathclose{}}
> &= {\Pr\mathopen{}\left(X_n > \varepsilon\right)\mathclose{}}
> && \text{(}X_n \text{ is continuous and positive)} \\
> &= \prod_{i=1}^n{{\Pr\mathopen{}\left(U_i > \varepsilon\right)\mathclose{}}}
> && \text{(independence)} \\
> &= \mathopen{}\left(1 - \varepsilon\right)\mathclose{}^n
> && \text{(uniform distribution)}
> \end{aligned}
> \tag{22}$$
>
> For $\varepsilon\ge 1$, this [probability](probability-basics.llms.md#def-probability) is $0$. The [powers](https://morrison-lab.github.io/mds/algebra-basics.html#def-power) of $1 - \varepsilon$ add up to a [real number](https://morrison-lab.github.io/mcs/chapters/sets.html#def-real-numbers), by [the sum of geometric probabilities](geometric-distribution.llms.md#lem-geometric-partial-sum) with success probability $\varepsilon$:
>
> $$\sum_{n=1}^{\infty} (1 - \varepsilon)^n = \frac{1 - \varepsilon}{\varepsilon}
> \tag{23}$$
>
> [Theorem 4](#thm-almost-sure-summable) shows that $X_n$ [converges almost surely](#def-almost-sure-convergence) to $0$. [Figure 7](#fig-smallest-uniform) draws five simulated [sequences](https://morrison-lab.github.io/mcs/chapters/functions.html#def-sequence).
>
> > **NOTE:**
> >
> > Show code
> >
> > ``` downlit
> > set.seed(841)
> > n_paths <- 5
> > n_variables <- 1000
> > n_values <- n_paths * n_variables
> > paths <- seq_len(n_paths)
> > counts <- seq_len(n_variables)
> >
> > smallest_paths <-
> >   tidyr::expand_grid(
> >     path = paths,
> >     count = counts
> >   ) |>
> >   dplyr::mutate(
> >     uniform = stats::runif(n_values),
> >     Simulation = factor(path)
> >   ) |>
> >   dplyr::mutate(
> >     smallest = cummin(uniform),
> >     .by = "path"
> >   )
> >
> > count_label <- "Number of variables (n)"
> > smallest_label <- "Smallest value so far"
> >
> > smallest_plot <-
> >   smallest_paths |>
> >   ggplot2::ggplot() +
> >   ggplot2::aes(
> >     x = count,
> >     y = smallest,
> >     color = Simulation
> >   ) +
> >   ggplot2::geom_step() +
> >   ggplot2::scale_x_log10() +
> >   ggplot2::scale_y_log10() +
> >   ggplot2::theme(legend.position = "bottom") +
> >   ggplot2::labs(
> >     x = count_label,
> >     y = smallest_label
> >   )
> >
> > print(smallest_plot)
> > ```
> >
> > [![Five falling step-like paths against the number of variables from 1 to 1000, both axes on a logarithmic scale. Each path stays level for a while and then drops, and all five are below 0.02 at 1000.](almost-sure-convergence_files/figure-html/unnamed-chunk-9-1.png)](almost-sure-convergence_files/figure-html/unnamed-chunk-9-1.png "Figure 7: The smallest of the first n uniform variables in five simulations")
> >
> > Figure 7: The smallest of the first $n$ [uniform](random-variables.llms.md#def-uniform) variables in five simulations

# 4 The strong law of large numbers

> **NOTE:**
>
> **Theorem 5 (The strong law of large numbers: sample means of bounded variables converge almost surely to the population mean)**
>
> Let $X_1, X_2, \ldots$ be [IID](independence.llms.md#def-iid) [random variables](random-variables.llms.md#def-random-variable) with values in an [interval](https://morrison-lab.github.io/mcs/chapters/subsets.html#def-interval) $\mathopen{}\left[a, b\right]\mathclose{}$ of positive length. Let $\mu$ be their [population mean](expectation.llms.md#def-expectation), and let ${{\bar{X}}_{n}}$ be the [mean](https://morrison-lab.github.io/lads/linear-algebra-vectors.html#def-mean) of the first $n$ of them. Then ${{\bar{X}}_{n}}$ [converges almost surely](#def-almost-sure-convergence) to $\mu$ [\[7\]](#ref-wikipedia_law_of_large_numbers):
>
> $${\Pr\mathopen{}\left(\lim_{n \to \infty} {{\bar{X}}_{n}} = \mu\right)\mathclose{}} = 1
> \tag{24}$$

> **NOTE:**
>
> *Proof*. The variables $Z_i \stackrel{\text{def}}{=}\frac{X_i - a}{b - a}$ are [IID](independence.llms.md#def-iid) with values in $\mathopen{}\left[0, 1\right]\mathclose{}$. Their [population mean](expectation.llms.md#def-expectation) is $\frac{\mu- a}{b - a}$, and the [mean](https://morrison-lab.github.io/lads/linear-algebra-vectors.html#def-mean) of the first $n$ of them is $\frac{{{\bar{X}}_{n}} - a}{b - a}$. The two differ by $\frac{{{\bar{X}}_{n}} - \mu}{b - a}$.
>
> Let $\varepsilon$ be a positive number, and let $r \stackrel{\text{def}}{=}\text{e}^{-2 \varepsilon^2 / (b - a)^2}$. The [exponent](https://morrison-lab.github.io/mds/algebra-basics.html#def-power-exponent) is negative, so $r \in (0, 1)$. [Hoeffding’s inequality](limit-theorems.llms.md#cor-hoeffding-two-sided) for the $Z_i$ gives:
>
> $$\begin{aligned}
> {\Pr\mathopen{}\left(\mathopen{}\left|{{\bar{X}}_{n}} - \mu\right|\mathclose{} \ge \varepsilon\right)\mathclose{}}
> &= {\Pr\mathopen{}\left(\mathopen{}\left|\frac{{{\bar{X}}_{n}} - \mu}{b - a}\right|\mathclose{} \ge \frac{\varepsilon}{b - a}\right)\mathclose{}}
> && \text{(divide by } b - a \text{)} \\
> &\le 2 \text{e}^{-2 n \varepsilon^2 / (b - a)^2}
> && \text{(Hoeffding)} \\
> &= 2 r^n
> && \text{(definition of } r \text{)}
> \end{aligned}
> \tag{25}$$
>
> The [sum](https://morrison-lab.github.io/mds/algebra-polynomials.html#def-infinite-sum) of these [bounds](https://morrison-lab.github.io/mcs/chapters/subsets.html#def-bound) over $n$ is less than $\infty$, by [the sum of geometric probabilities](geometric-distribution.llms.md#lem-geometric-partial-sum) with success [probability](probability-basics.llms.md#def-probability) $1 - r$:
>
> $$\begin{aligned}
> \sum_{n=1}^{\infty} {\Pr\mathopen{}\left(\mathopen{}\left|{{\bar{X}}_{n}} - \mu\right|\mathclose{} \ge \varepsilon\right)\mathclose{}}
> &\le \sum_{n=1}^{\infty} 2 r^n
> && \text{(}\href{#eq-prf-strong-law-tail}{\text{Equation~25}}\text{)} \\
> &= \frac{2 r}{1 - r}
> && \text{(sum of powers of } r \text{)}
> \end{aligned}
> \tag{26}$$
>
> [Theorem 4](#thm-almost-sure-summable) then shows that ${{\bar{X}}_{n}}$ [converges almost surely](#def-almost-sure-convergence) to $\mu$.

> **NOTE:**
>
> **Example 9 (The share of European cars settles in every simulated sequence)**
>
> In [Example: The number of cars chosen until the first European one](geometric-distribution.llms.md#exm-geometric-dist), $68$ of the $392$ cars are European. Choose cars [at random](probability-basics.llms.md#def-random-choice) with replacement, again and again. Let $X_i$ be $1$ if car $i$ is European and $0$ if it is not. The $X_i$ are [IID](independence.llms.md#def-iid) with values in $\mathopen{}\left[0, 1\right]\mathclose{}$, so [Theorem 5](#thm-strong-law-bounded) applies to the share ${{\bar{X}}_{n}}$ of European cars among the first $n$:
>
> $${\Pr\mathopen{}\left(\lim_{n \to \infty} {{\bar{X}}_{n}} = \frac{68}{392}\right)\mathclose{}} = 1
> \tag{27}$$
>
> The [weak law](limit-theorems.llms.md#thm-wlln) is about one $n$ at a time: for a large $n$, the share is close to $\frac{68}{392} \approx 0.173$ with high [probability](probability-basics.llms.md#def-probability). The strong law is about one whole [sequence](https://morrison-lab.github.io/mcs/chapters/functions.html#def-sequence) of cars: [almost surely](#def-almost-surely), its share gets close to $0.173$ and stays close. [Figure 8](#fig-strong-law-bounded) draws five simulated sequences.
>
> > **NOTE:**
> >
> > Show code
> >
> > ``` downlit
> > set.seed(836)
> > european_share <- 68 / 392
> > n_sequences <- 5
> > n_cars <- 10000
> > n_choices <- n_sequences * n_cars
> > sequences <- seq_len(n_sequences)
> > car_numbers <- seq_len(n_cars)
> >
> > share_paths <-
> >   tidyr::expand_grid(
> >     sequence = sequences,
> >     cars = car_numbers
> >   ) |>
> >   dplyr::mutate(
> >     is_european = stats::runif(n_choices) < european_share,
> >     Simulation = factor(sequence)
> >   ) |>
> >   dplyr::mutate(
> >     share = cumsum(is_european) / cars,
> >     .by = "sequence"
> >   ) |>
> >   dplyr::filter(cars >= 10)
> >
> > cars_label <- "Number of cars (n)"
> > share_label <- "Share of European cars so far"
> >
> > share_plot <-
> >   share_paths |>
> >   ggplot2::ggplot() +
> >   ggplot2::aes(
> >     x = cars,
> >     y = share,
> >     color = Simulation
> >   ) +
> >   ggplot2::geom_line() +
> >   ggplot2::geom_hline(
> >     yintercept = european_share,
> >     linetype = "dashed"
> >   ) +
> >   ggplot2::scale_x_log10() +
> >   ggplot2::theme(legend.position = "bottom") +
> >   ggplot2::labs(
> >     x = cars_label,
> >     y = share_label
> >   )
> >
> > print(share_plot)
> > ```
> >
> > [![Five paths of the share of European cars against the number of cars from 10 to 10,000, on a logarithmic axis. The paths are spread out at 10 cars. They come together along a dashed line at 0.173, and all are within 0.02 of it from 3000 cars on.](almost-sure-convergence_files/figure-html/unnamed-chunk-11-1.png)](almost-sure-convergence_files/figure-html/unnamed-chunk-11-1.png "Figure 8: The share of European cars among the first n cars in five simulations, with the share \frac{68}{392} in the data as a dashed line")
> >
> > Figure 8: The share of European cars among the first $n$ cars in five simulations, with the share $\frac{68}{392}$ in the data as a dashed line

> **NOTE:**
>
> *Remark 1* (The strong law without bounds on the values).
>
> [Theorem 5](#thm-strong-law-bounded) asks for values in an [interval](https://morrison-lab.github.io/mcs/chapters/subsets.html#def-interval) $\mathopen{}\left[a, b\right]\mathclose{}$ to make the [proof](https://morrison-lab.github.io/mcs/chapters/direct-proof.html#def-proof) short. The same [limit](https://morrison-lab.github.io/mds/algebra-polynomials.html#def-sequence-limit) holds [for all](https://morrison-lab.github.io/mcs/chapters/predicates-quantifiers.html#def-universal-quantifier) [IID](independence.llms.md#def-iid) variables whose [mean](expectation.llms.md#def-expectation) is a [real number](https://morrison-lab.github.io/mcs/chapters/sets.html#def-real-numbers) [\[5, p. 282\]](#ref-billingsley1995probability), with a longer proof.

> **NOTE:**
>
> **Exercise 1 (Finding the limit of the average surprisal of coin flips)**
>
> A coin lands heads with [probability](probability-basics.llms.md#def-probability) $\frac{1}{4}$. The flips of the coin are [independent](independence.llms.md#def-indpt) of each other, and $X_i$ is the side that flip $i$ shows. The [surprisal](entropy.llms.md#def-surprisal) ${\mathbb{s}\mathopen{}\left(X_i\right)\mathclose{}}$ of each flip is in [bits](https://morrison-lab.github.io/itds/entropy.html#def-bit).
>
> To which number does the average surprisal $\frac{1}{n}\sum_{i=1}^n{\mathbb{s}\mathopen{}\left(X_i\right)\mathclose{}}$ [converge almost surely](#def-almost-sure-convergence)?

> **NOTE:**
>
> *Solution 1*.
>
> The [surprisal](entropy.llms.md#def-surprisal) of a flip has two possible values:
>
> - $-\log_2 \frac{1}{4} = 2$ [bits](https://morrison-lab.github.io/itds/entropy.html#def-bit) for heads
> - $-\log_2 \frac{3}{4} \approx 0.415$ bits for tails
>
> The surprisals of the flips are [IID](independence.llms.md#def-iid), because the flips are, and their values are in $\mathopen{}\left[0, 2\right]\mathclose{}$. [Theorem 5](#thm-strong-law-bounded) shows that their average [converges almost surely](#def-almost-sure-convergence) to their [expectation](expectation.llms.md#def-expectation), which is the [entropy](entropy.llms.md#def-entropy) of one flip:
>
> $$\begin{aligned}
> {\mathbb{E}\mathopen{}\left[{\mathbb{s}\mathopen{}\left(X_1\right)\mathclose{}}\right]\mathclose{}}
> &= {\mathbb{H}\mathopen{}\left(X_1\right)\mathclose{}}
> && \text{(definition of entropy)} \\
> &= \tfrac{1}{4} \cdot 2 + \tfrac{3}{4} \cdot\mathopen{}\left(-\log_2 \tfrac{3}{4}\right)\mathclose{}
> && \text{(weight by probability)} \\
> &\approx 0.811 \text{ bits}
> && \text{(compute)}
> \end{aligned}
> \tag{28}$$

# Definitions on this page

- [Definition 1 (Almost surely)](#def-almost-surely)
- [Definition 2 (Almost sure convergence)](#def-almost-sure-convergence)
- [Definition 3 (Infinitely often)](#def-infinitely-often)

# References

\[1\]

Wikipedia contributors, “Almost surely — Wikipedia, the free encyclopedia.” 2027. Available: <https://en.wikipedia.org/wiki/Almost_surely>

\[2\]

Wiktionary contributors, “Almost surely — Wiktionary, the free dictionary.” 2027. Available: <https://en.wiktionary.org/wiki/almost_surely>

\[3\]

Wikipedia contributors, “Convergence of random variables — Wikipedia, the free encyclopedia.” 2026. Available: <https://en.wikipedia.org/wiki/Convergence_of_random_variables>

\[4\]

Wikipedia contributors, “Boole’s inequality — Wikipedia, the free encyclopedia.” 2027. Available: <https://en.wikipedia.org/wiki/Boole%27s_inequality>

\[5\]

P. Billingsley, *Probability and measure*, 3rd ed. in Wiley series in probability and mathematical statistics. New York: Wiley, 1995.

\[6\]

Wikipedia contributors, “Borel–cantelli lemma — Wikipedia, the free encyclopedia.” 2027. Available: <https://en.wikipedia.org/wiki/Borel%E2%80%93Cantelli_lemma>

\[7\]

Wikipedia contributors, “Law of large numbers — Wikipedia, the free encyclopedia.” 2026. Available: <https://en.wikipedia.org/wiki/Law_of_large_numbers>

Back to top
