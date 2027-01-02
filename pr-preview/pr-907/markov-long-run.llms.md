# Markov chains in the long run

Code

Published

Last modified: 2027-01-02 02:14:15 (PST)

A [Markov chain](markov-chains.llms.md#def-markov-chain) that starts in a [stationary distribution](markov-chains.llms.md#def-stationary-distribution) [keeps it](markov-chains.llms.md#cor-stationary-stays). A chain that starts anywhere else can approach the stationary distribution. The [transition matrix](markov-chains.llms.md#def-transition-matrix) says how fast.

# 1 The distance after one transition

> **NOTE:**
>
> **Theorem 1 (After a transition, the distance between two distributions is at most a fixed share of what it was)**
>
> Let $\mathbf{P}$ be an $m \times m$ [transition matrix](markov-chains.llms.md#def-transition-matrix) with entries $p_{ij}$. Take the [smallest](https://morrison-lab.github.io/mds/algebra-basics.html#def-minimum) entry in each [column](https://morrison-lab.github.io/lads/linear-algebra-matrices.html#def-matrix-column) of $\mathbf{P}$, and let $c$ be the [sum](https://morrison-lab.github.io/mds/algebra-sums.html#def-summation) of these $m$ entries:
>
> $$c \stackrel{\text{def}}{=}\sum_{j=1}^{m} \min_i p_{ij}
> \tag{1}$$
>
> This number $c$ is in $[0, 1]$.
>
> Let $r$ and $s$ be two [probability mass functions](random-variables.llms.md#def-pmf) on ${\mathopen{}\left\{1, \ldots, m\right\}\mathclose{}}$. [Theorem: The next probability of a value is a weighted sum of the present probabilities](markov-chains.llms.md#thm-markov-step) shows that one transition turns them into $r'$ and $s'$:
>
> $$r'_j = \sum_{i=1}^{m} r_i \, p_{ij}, \qquad s'_j = \sum_{i=1}^{m} s_i \, p_{ij}
> \tag{2}$$
>
> After the transition, the [total variation distance](divergences.llms.md#def-tv-distance) between the two is at most $1 - c$ times what it was:
>
> $${{d_{\mathrm{TV}}}\mathopen{}\left(r', s'\right)\mathclose{}} \le (1 - c) \, {{d_{\mathrm{TV}}}\mathopen{}\left(r, s\right)\mathclose{}}
> \tag{3}$$

> **NOTE:**
>
> *Proof*. Let $u_j$ be the smallest entry in [column](https://morrison-lab.github.io/lads/linear-algebra-matrices.html#def-matrix-column) $j$, so that $c = \sum_{j=1}^{m} u_j$. The numbers $r_i$ have [sum](https://morrison-lab.github.io/mds/algebra-sums.html#def-summation) $1$, and so do the numbers $s_i$. Their [differences](https://morrison-lab.github.io/mds/algebra-basics.html#def-signed-difference) $r_i - s_i$ therefore have sum $0$:
>
> $$\begin{aligned}
> r'_j - s'_j
> &= \sum_{i=1}^{m} (r_i - s_i) \, p_{ij}
> && \text{(}\href{#eq-step-closer-step}{\text{Equation~2}}\text{)} \\
> &= \sum_{i=1}^{m} (r_i - s_i) \, p_{ij} - u_j \sum_{i=1}^{m} (r_i - s_i)
> && \text{(the last sum is } 0 \text{)} \\
> &= \sum_{i=1}^{m} (r_i - s_i) (p_{ij} - u_j)
> && \text{(collect terms)}
> \end{aligned}
> \tag{4}$$
>
> No $p_{ij} - u_j$ is negative. For one $i$, these numbers have the sum $1 - c$ over $j$, because [row](https://morrison-lab.github.io/lads/linear-algebra-matrices.html#def-matrix-row) $i$ of $\mathbf{P}$ has sum $1$. So $1 - c$ is not negative, and $c$ is in $[0, 1]$. The [total variation distance](divergences.llms.md#def-tv-distance) after the transition is:
>
> $$\begin{aligned}
> & {{d_{\mathrm{TV}}}\mathopen{}\left(r', s'\right)\mathclose{}} \\
> &= \tfrac{1}{2} \sum_{j=1}^{m} \mathopen{}\left|r'_j - s'_j\right|\mathclose{}
> && \text{(}\href{divergences.html#thm-tv-distance-half-sum}{\text{Theorem on another page}}\text{)} \\
> &= \tfrac{1}{2} \sum_{j=1}^{m} \mathopen{}\left|\sum_{i=1}^{m} (r_i - s_i) (p_{ij} - u_j)\right|\mathclose{}
> && \text{(}\href{#eq-prf-step-closer-shift}{\text{Equation~4}}\text{)} \\
> &\le \tfrac{1}{2} \sum_{j=1}^{m} \sum_{i=1}^{m} \mathopen{}\left|r_i - s_i\right|\mathclose{} (p_{ij} - u_j)
> && \text{(triangle inequality)} \\
> &= \tfrac{1}{2} \sum_{i=1}^{m} \mathopen{}\left|r_i - s_i\right|\mathclose{} \sum_{j=1}^{m} (p_{ij} - u_j)
> && \text{(exchange the sums)} \\
> &= (1 - c) \, \tfrac{1}{2} \sum_{i=1}^{m} \mathopen{}\left|r_i - s_i\right|\mathclose{}
> && \text{(the inner sum is } 1 - c \text{)} \\
> &= (1 - c) \, {{d_{\mathrm{TV}}}\mathopen{}\left(r, s\right)\mathclose{}}
> && \text{(}\href{divergences.html#thm-tv-distance-half-sum}{\text{Theorem on another page}}\text{)}
> \end{aligned}
> \tag{5}$$

> **NOTE:**
>
> **Example 1 (One record brings a hurricane and a weaker storm closer by a factor of 0.89)**
>
> In the storm model of [Example: Shares of storm records suggest a transition matrix](markov-chains.llms.md#exm-transition-matrix), the smallest entries in the two [columns](https://morrison-lab.github.io/lads/linear-algebra-matrices.html#def-matrix-column) are $0.07$ and $0.04$. The number $c$ of [Theorem 1](#thm-step-closer) is their [sum](https://morrison-lab.github.io/mds/algebra-sums.html#def-summation), $0.11$.
>
> Compare a storm that is a hurricane now with a storm that is weaker now. Their [mass functions](random-variables.llms.md#def-pmf) are $r = (0, 1)$ and $s = (1, 0)$. The [total variation distance](divergences.llms.md#def-tv-distance) between these two is $1$. One record later, the mass functions are the two [rows](https://morrison-lab.github.io/lads/linear-algebra-matrices.html#def-matrix-row) of the [transition matrix](markov-chains.llms.md#def-transition-matrix):
>
> $$r' = (0.07, 0.93), \qquad s' = (0.96, 0.04)
> \tag{6}$$
>
> The total variation distance is now $0.93 - 0.04$, which is $0.89$. This number is exactly the [bound](https://morrison-lab.github.io/mcs/chapters/subsets.html#def-bound) $(1 - c) \cdot 1$ of [Theorem 1](#thm-step-closer).

# 2 Converging to the stationary distribution

> **NOTE:**
>
> **Theorem 2 (The distance from the distribution of a Markov chain to a stationary distribution is at most a power of a fixed number)**
>
> Let $X_1, X_2, \ldots$ be a [time-homogeneous Markov chain](markov-chains.llms.md#def-time-homogeneous) with values in ${\mathopen{}\left\{1, \ldots, m\right\}\mathclose{}}$ and [transition matrix](markov-chains.llms.md#def-transition-matrix) $\mathbf{P}$. Let $\pi$ be the [probability mass function](random-variables.llms.md#def-pmf) of a [stationary distribution](markov-chains.llms.md#def-stationary-distribution) of $\mathbf{P}$, and let $q_k$ be the probability mass function of $X_k$. Let $c$ be the [sum](https://morrison-lab.github.io/mds/algebra-sums.html#def-summation) in [Equation 1](#eq-step-closer-overlap) of the smallest entry in each [column](https://morrison-lab.github.io/lads/linear-algebra-matrices.html#def-matrix-column) of $\mathbf{P}$. [For every](https://morrison-lab.github.io/mcs/chapters/predicates-quantifiers.html#def-universal-quantifier) time $k\in {\mathbb{Z}_{> 0}}$, the [total variation distance](divergences.llms.md#def-tv-distance) between $q_k$ and $\pi$ is at most a [power](https://morrison-lab.github.io/mds/algebra-basics.html#def-power) of $1 - c$:
>
> $${{d_{\mathrm{TV}}}\mathopen{}\left(q_k, \pi\right)\mathclose{}} \le (1 - c)^{k- 1}
> \tag{7}$$

> **NOTE:**
>
> *Proof*. Use [induction](https://morrison-lab.github.io/mcs/chapters/induction.html#def-proof-by-induction) on $k$. For $k= 1$, the right side of [Equation 7](#eq-markov-converges) is the zeroth [power](https://morrison-lab.github.io/mds/algebra-basics.html#def-power) of a number, which is $1$, and no [total variation distance](divergences.llms.md#def-tv-distance) is larger than $1$.
>
> Suppose that [Equation 7](#eq-markov-converges) holds at time $k$. The number $1 - c$ is not negative, by [Theorem 1](#thm-step-closer). One transition turns $q_k$ into $q_{k+ 1}$, by [Theorem: The next probability of a value is a weighted sum of the present probabilities](markov-chains.llms.md#thm-markov-step), and it leaves $\pi$ as it is, by [Definition: Stationary distribution](markov-chains.llms.md#def-stationary-distribution). Then:
>
> $$\begin{aligned}
> {{d_{\mathrm{TV}}}\mathopen{}\left(q_{k+ 1}, \pi\right)\mathclose{}}
> &\le (1 - c) \, {{d_{\mathrm{TV}}}\mathopen{}\left(q_k, \pi\right)\mathclose{}}
> && \text{(}\href{#thm-step-closer}{\text{Theorem~1}}\text{)} \\
> &\le (1 - c) \, (1 - c)^{k- 1}
> && \text{(}\href{#eq-markov-converges}{\text{Equation~7}}\text{ at time } k\text{)} \\
> &= (1 - c)^k
> && \text{(multiply)}
> \end{aligned}
> \tag{8}$$
>
> So [Equation 7](#eq-markov-converges) holds at time $k+ 1$.

> **NOTE:**
>
> **Example 2 (The weather forgets its first day within two weeks)**
>
> Suppose that each day is sunny (1), cloudy (2), or rainy (3), and that the days form a [time-homogeneous Markov chain](markov-chains.llms.md#def-time-homogeneous) with this [transition matrix](markov-chains.llms.md#def-transition-matrix):
>
> $$\mathbf{P} = \begin{bmatrix}
> 0.7 & 0.3 & 0 \\
> 0.3 & 0.4 & 0.3 \\
> 0.2 & 0.4 & 0.4
> \end{bmatrix}
> \tag{9}$$
>
> The numbers are made up, to keep the arithmetic short. The [stationary distribution](markov-chains.llms.md#def-stationary-distribution) has the [probabilities](probability-basics.llms.md#def-probability) $\frac{8}{17}$, $\frac{6}{17}$, and $\frac{3}{17}$, as the equation in [Definition: Stationary distribution](markov-chains.llms.md#def-stationary-distribution) confirms:
>
> $$\begin{aligned}
> \tfrac{8}{17} \cdot 0.7 + \tfrac{6}{17} \cdot 0.3 + \tfrac{3}{17} \cdot 0.2
> &= \tfrac{5.6 + 1.8 + 0.6}{17} \\
> &= \tfrac{8}{17} \\[1ex]
> \tfrac{8}{17} \cdot 0.3 + \tfrac{6}{17} \cdot 0.4 + \tfrac{3}{17} \cdot 0.4
> &= \tfrac{2.4 + 2.4 + 1.2}{17} \\
> &= \tfrac{6}{17} \\[1ex]
> \tfrac{8}{17} \cdot 0 + \tfrac{6}{17} \cdot 0.3 + \tfrac{3}{17} \cdot 0.4
> &= \tfrac{0 + 1.8 + 1.2}{17} \\
> &= \tfrac{3}{17}
> \end{aligned}
> \tag{10}$$
>
> The smallest entries in the three [columns](https://morrison-lab.github.io/lads/linear-algebra-matrices.html#def-matrix-column) are $0.2$, $0.3$, and $0$. So $c = 0.5$. Let $q_k$ be the [mass function](random-variables.llms.md#def-pmf) of the weather on day $k$, and let $\pi$ be that of the stationary distribution. [Theorem 2](#thm-markov-converges) gives:
>
> $${{d_{\mathrm{TV}}}\mathopen{}\left(q_k, \pi\right)\mathclose{}} \le 0.5^{k- 1}
> \tag{11}$$
>
> After two weeks, the [bound](https://morrison-lab.github.io/mcs/chapters/subsets.html#def-bound) is $0.5^{14}$, which is less than $0.0001$. By then the [probability](probability-basics.llms.md#def-probability) of rain is within $0.0001$ of $\frac{3}{17}$, whatever the first day was like. [Figure 1](#fig-weather-converges) compares the bound with the actual [total variation distances](divergences.llms.md#def-tv-distance).
>
> > **NOTE:**
> >
> > Show code
> >
> > ``` downlit
> > weather_entries <- c(
> >   0.7, 0.3, 0,
> >   0.3, 0.4, 0.3,
> >   0.2, 0.4, 0.4
> > )
> > weather_matrix <- matrix(
> >   weather_entries,
> >   nrow = 3,
> >   byrow = TRUE
> > )
> > weather_stationary <- c(8, 6, 3) / 17
> > weather_days <- 1:15
> >
> > # Row i holds the distribution on each day after first day i.
> > day_rows <- diag(3)
> > stationary_rows <- matrix(
> >   weather_stationary,
> >   nrow = 3,
> >   ncol = 3,
> >   byrow = TRUE
> > )
> > distance_table <- matrix(
> >   0,
> >   nrow = 3,
> >   ncol = 15
> > )
> > for (day in weather_days) {
> >   gaps <- abs(day_rows - stationary_rows)
> >   distance_table[, day] <- rowSums(gaps) / 2 # nolint: base_subset_linter.
> >   day_rows <- day_rows %*% weather_matrix
> > }
> >
> > first_days <- c("Sunny", "Cloudy", "Rainy")
> > weather_distances <-
> >   tidyr::expand_grid(
> >     day = weather_days,
> >     `First day` = first_days
> >   ) |>
> >   dplyr::mutate(distance = as.vector(distance_table))
> > weather_bound <- tibble::tibble(
> >   day = weather_days,
> >   distance = 0.5^(day - 1)
> > )
> >
> > day_label <- "Day (k)"
> > distance_label <- "Total variation distance"
> >
> > weather_plot <-
> >   weather_distances |>
> >   ggplot2::ggplot() +
> >   ggplot2::aes(
> >     x = day,
> >     y = distance
> >   ) +
> >   ggplot2::geom_line(
> >     data = weather_bound,
> >     linetype = "dashed"
> >   ) +
> >   ggplot2::geom_point(
> >     ggplot2::aes(
> >       color = `First day`,
> >       shape = `First day`
> >     )
> >   ) +
> >   ggplot2::scale_y_log10() +
> >   ggplot2::theme(legend.position = "bottom") +
> >   ggplot2::labs(
> >     x = day_label,
> >     y = distance_label
> >   )
> >
> > print(weather_plot)
> > ```
> >
> > [![Distance to the stationary distribution against the day, on a logarithmic scale, for a sunny, a cloudy, and a rainy first day. All three sets of dots fall along nearly straight lines. A dashed line for the bound lies above them and falls less steeply.](markov-long-run_files/figure-html/unnamed-chunk-1-1.png)](markov-long-run_files/figure-html/unnamed-chunk-1-1.png "Figure 1: The total variation distance between the distribution of the weather on each day and the stationary distribution, for three first days (dots), and the bound of Equation 11 (dashed line)")
> >
> > Figure 1: The [total variation distance](divergences.llms.md#def-tv-distance) between the [distribution](random-variables.llms.md#def-distribution) of the weather on each day and the [stationary distribution](markov-chains.llms.md#def-stationary-distribution), for three first days (dots), and the [bound](https://morrison-lab.github.io/mcs/chapters/subsets.html#def-bound) of [Equation 11](#eq-weather-bound) (dashed line)

> **NOTE:**
>
> **Corollary 1 (The distribution of a Markov chain converges to its stationary distribution if one value can follow every value)**
>
> Let $X_1, X_2, \ldots$ be a [time-homogeneous Markov chain](markov-chains.llms.md#def-time-homogeneous) with values in ${\mathopen{}\left\{1, \ldots, m\right\}\mathclose{}}$ and [transition matrix](markov-chains.llms.md#def-transition-matrix) $\mathbf{P}$. Let $\pi$ be the [probability mass function](random-variables.llms.md#def-pmf) of a [stationary distribution](markov-chains.llms.md#def-stationary-distribution) of $\mathbf{P}$. Suppose that at least one [column](https://morrison-lab.github.io/lads/linear-algebra-matrices.html#def-matrix-column) of $\mathbf{P}$ has only positive entries: the value of this column can follow every value. Then the [probability](probability-basics.llms.md#def-probability) ${\Pr\mathopen{}\left(X_k= j\right)\mathclose{}}$ of each value $j$ [converges to](https://morrison-lab.github.io/mds/algebra-polynomials.html#def-sequence-limit) its probability $\pi_j$ under the stationary distribution, whatever value the chain starts with:
>
> $$\lim_{k\to \infty} {\Pr\mathopen{}\left(X_k= j\right)\mathclose{}} = \pi_j
> \tag{12}$$

> **NOTE:**
>
> *Proof*. Let $q_k$ be the [probability mass function](random-variables.llms.md#def-pmf) of $X_k$, and let $c$ be the [sum](https://morrison-lab.github.io/mds/algebra-sums.html#def-summation) in [Equation 1](#eq-step-closer-overlap). The [event](probability-basics.llms.md#def-event) ${\mathopen{}\left\{j\right\}\mathclose{}}$ is one of the events in [Definition: Total variation distance, statistical distance, variational distance](divergences.llms.md#def-tv-distance):
>
> $$\begin{aligned}
> & \mathopen{}\left|{\Pr\mathopen{}\left(X_k= j\right)\mathclose{}} - \pi_j\right|\mathclose{} \\
> &\le {{d_{\mathrm{TV}}}\mathopen{}\left(q_k, \pi\right)\mathclose{}}
> && \text{(one event)} \\
> &\le (1 - c)^{k- 1}
> && \text{(}\href{#thm-markov-converges}{\text{Theorem~2}}\text{)}
> \end{aligned}
> \tag{13}$$
>
> The [column](https://morrison-lab.github.io/lads/linear-algebra-matrices.html#def-matrix-column) with only positive entries makes $c$ positive, and $c$ is at most $1$, by [Theorem 1](#thm-step-closer). So $1 - c$ is in $[0, 1)$, and its [powers](https://morrison-lab.github.io/mds/algebra-basics.html#def-power) [converge to](https://morrison-lab.github.io/mds/algebra-polynomials.html#def-sequence-limit) $0$.

> **NOTE:**
>
> **Example 3 (The probability of rain approaches 3/17)**
>
> In the weather chain of [Example 2](#exm-markov-converges), the first [column](https://morrison-lab.github.io/lads/linear-algebra-matrices.html#def-matrix-column) of the [transition matrix](markov-chains.llms.md#def-transition-matrix) has the entries $0.7$, $0.3$, and $0.2$. All three are positive: a sunny day can follow every kind of day. [Corollary 1](#cor-markov-limit) gives the [probability](probability-basics.llms.md#def-probability) of rain far in the future:
>
> $$\lim_{k\to \infty} {\Pr\mathopen{}\left(X_k= 3\right)\mathclose{}} = \tfrac{3}{17}
> \tag{14}$$
>
> The third column has the entry $0$, because rain never follows a sunny day. [Corollary 1](#cor-markov-limit) covers rain all the same, because it asks for only one column with positive entries.

> **NOTE:**
>
> **Example 4 (A chain that switches every time need not settle)**
>
> Consider a [Markov chain](markov-chains.llms.md#def-markov-chain) with two values that changes its value every time:
>
> $$\mathbf{P} = \begin{bmatrix}
> 0 & 1 \\
> 1 & 0
> \end{bmatrix}
> \tag{15}$$
>
> The [probabilities](probability-basics.llms.md#def-probability) $\frac{1}{2}$ and $\frac{1}{2}$ satisfy the equation in [Definition: Stationary distribution](markov-chains.llms.md#def-stationary-distribution), so this chain has a [stationary distribution](markov-chains.llms.md#def-stationary-distribution). The smallest entry in each [column](https://morrison-lab.github.io/lads/linear-algebra-matrices.html#def-matrix-column) is $0$, so $c = 0$. The [bound](https://morrison-lab.github.io/mcs/chapters/subsets.html#def-bound) of [Theorem 2](#thm-markov-converges) is then $1$ at every time, and it says nothing.
>
> If the chain starts at the value $1$, then ${\Pr\mathopen{}\left(X_k= 1\right)\mathclose{}}$ is $1$ at the first time, $0$ at the second time, and so on in turn. These probabilities have no [limit](https://morrison-lab.github.io/mds/algebra-polynomials.html#def-sequence-limit). So [Corollary 1](#cor-markov-limit) needs its requirement on the columns.

> **NOTE:**
>
> *Remark 1* (More chains that settle). [Corollary 1](#cor-markov-limit) asks that one value can follow every value after one transition. [Equation 12](#eq-markov-converges-limit) also holds when, after some fixed number of transitions, every value can follow every value [\[1, pp. 131–132\]](#ref-billingsley1995probability).

> **NOTE:**
>
> **Exercise 1 (Counting the records that the storm model needs to settle)** In the storm model of [Example: Shares of storm records suggest a transition matrix](markov-chains.llms.md#exm-transition-matrix), the [stationary distribution](markov-chains.llms.md#def-stationary-distribution) gives a hurricane the [probability](probability-basics.llms.md#def-probability) $\frac{4}{11}$.
>
> Find a record number from which on the probability of a hurricane is within $0.01$ of $\frac{4}{11}$, whatever the first record was.

> **NOTE:**
>
> *Solution 1* (Counting the records that the storm model needs to settle).
>
> [Example 1](#exm-step-closer) found $c = 0.11$. Let $q_k$ be the [mass function](random-variables.llms.md#def-pmf) of the strength at record $k$. The [probability](probability-basics.llms.md#def-probability) of a hurricane at this record differs from $\frac{4}{11}$ by at most the [total variation distance](divergences.llms.md#def-tv-distance) between $q_k$ and the [stationary distribution](markov-chains.llms.md#def-stationary-distribution) $\pi$. [Theorem 2](#thm-markov-converges) gives:
>
> $${{d_{\mathrm{TV}}}\mathopen{}\left(q_k, \pi\right)\mathclose{}} \le 0.89^{k- 1}
> \tag{16}$$
>
> The right side is at most $0.01$ when $k$ is large enough:
>
> $$\begin{aligned}
> 0.89^{k- 1} &\le 0.01 \\
> (k- 1) {\operatorname{log}\mathopen{}\left\{0.89\right\}\mathclose{}} &\le {\operatorname{log}\mathopen{}\left\{0.01\right\}\mathclose{}}
> && \text{(take logarithms)} \\
> k- 1 &\ge \frac{{\operatorname{log}\mathopen{}\left\{0.01\right\}\mathclose{}}}{{\operatorname{log}\mathopen{}\left\{0.89\right\}\mathclose{}}}
> && \text{(divide by } {\operatorname{log}\mathopen{}\left\{0.89\right\}\mathclose{}} < 0 \text{)}
> \end{aligned}
> \tag{17}$$
>
> The last number is about $39.52$, and $k- 1$ is a whole number, so $k- 1$ must be at least $40$. Record $41$ is enough, which comes ten days after the first record, at four records a day.

# 3 The share of time at a value

> **NOTE:**
>
> **Theorem 3 (The expected squared difference between a share of time and the stationary probability is less than a constant over the number of times)**
>
> Let $X_1, X_2, \ldots$ be a [time-homogeneous Markov chain](markov-chains.llms.md#def-time-homogeneous) with values in ${\mathopen{}\left\{1, \ldots, m\right\}\mathclose{}}$ and [transition matrix](markov-chains.llms.md#def-transition-matrix) $\mathbf{P}$. Suppose that at least one [column](https://morrison-lab.github.io/lads/linear-algebra-matrices.html#def-matrix-column) of $\mathbf{P}$ has only positive entries. Then the [sum](https://morrison-lab.github.io/mds/algebra-sums.html#def-summation) $c$ in [Equation 1](#eq-step-closer-overlap) is a positive number. Let $\pi$ be the [probability mass function](random-variables.llms.md#def-pmf) of a [stationary distribution](markov-chains.llms.md#def-stationary-distribution) of $\mathbf{P}$. For a value $j$, let $A_n$ be the share of the first $n$ times at which the chain is at $j$:
>
> $$A_n \stackrel{\text{def}}{=}\frac{1}{n}\sum_{k=1}^{n} \mathbb{1}_{{\mathopen{}\left\{X_k= j\right\}\mathclose{}}}
> \tag{18}$$
>
> The [expectation](expectation.llms.md#def-expectation) ${\mathbb{E}\mathopen{}\left[(A_n - \pi_j)^2\right]\mathclose{}}$ is less than a constant divided by $n$:
>
> $${\mathbb{E}\mathopen{}\left[(A_n - \pi_j)^2\right]\mathclose{}} < \frac{2}{c \, n}
> \tag{19}$$

> **NOTE:**
>
> *Proof*. For each time $k$, let $D_k\stackrel{\text{def}}{=}\mathbb{1}_{{\mathopen{}\left\{X_k= j\right\}\mathclose{}}} - \pi_j$. Every $D_k$ is in $[-1, 1]$, and $A_n - \pi_j$ is the [mean](https://morrison-lab.github.io/lads/linear-algebra-vectors.html#def-mean) of the first $n$ of them.
>
> **Two times.** Let $h < k$ be two times, and let $i$ be a value with ${\Pr\mathopen{}\left(X_h = i\right)\mathclose{}} > 0$. Given the [event](probability-basics.llms.md#def-event) ${\mathopen{}\left\{X_h = i\right\}\mathclose{}}$, the variables $X_h, X_{h + 1}, \ldots$ are a [time-homogeneous Markov chain](markov-chains.llms.md#def-time-homogeneous) with the same [transition matrix](markov-chains.llms.md#def-transition-matrix). To check this claim, take a history from time $h$ on with positive [probability](probability-basics.llms.md#def-probability), which starts at $i$ and ends at a value $a$. Split its event by the values at the times before $h$. Given each part with positive probability, the next value is $j$ with probability $p_{aj}$, by [Definition: Markov chain](markov-chains.llms.md#def-markov-chain) and [Definition: Transition matrix](markov-chains.llms.md#def-transition-matrix). The [law of total probability](probability-basics.llms.md#thm-total-prob-conditional) then gives $p_{aj}$ for the whole history. Every history that ends at $a$ gives this same number, so the value $a$ alone gives it too, by the same law.
>
> This chain starts at $i$, and $X_k$ is its variable number $k- h + 1$. The [conditional expectation](conditional-expectation.llms.md#def-cond-expectation) of $D_k$ is ${{\Pr\mathopen{}\left(X_k= j \mid X_h = i\right)\mathclose{}}} - \pi_j$. The event ${\mathopen{}\left\{j\right\}\mathclose{}}$ is one of the events in [Definition: Total variation distance, statistical distance, variational distance](divergences.llms.md#def-tv-distance), so [Theorem 2](#thm-markov-converges) gives:
>
> $$\mathopen{}\left|{{\mathbb{E}\mathopen{}\left[D_k \mid X_h = i\right]\mathclose{}}}\right|\mathclose{} \le (1 - c)^{k- h}
> \tag{20}$$
>
> Given $X_h = i$, the number $D_h$ is the constant $\mathbb{1}_{{\mathopen{}\left\{i = j\right\}\mathclose{}}} - \pi_j$. This constant is in $[-1, 1]$. In the next display, $i$ runs over the values with ${\Pr\mathopen{}\left(X_h = i\right)\mathclose{}} > 0$:
>
> $$\begin{aligned}
> & \mathopen{}\left|{\mathbb{E}\mathopen{}\left[D_h D_k\right]\mathclose{}}\right|\mathclose{} \\
> &= \mathopen{}\left|\sum_i {\Pr\mathopen{}\left(X_h = i\right)\mathclose{}} \, {{\mathbb{E}\mathopen{}\left[D_h D_k \mid X_h = i\right]\mathclose{}}}\right|\mathclose{}
> && \text{(iterated expectations)} \\
> &\le \sum_i {\Pr\mathopen{}\left(X_h = i\right)\mathclose{}} \, \mathopen{}\left|{{\mathbb{E}\mathopen{}\left[D_k \mid X_h = i\right]\mathclose{}}}\right|\mathclose{}
> && \text{(} D_h \text{ is in } [-1, 1] \text{)} \\
> &\le \sum_i {\Pr\mathopen{}\left(X_h = i\right)\mathclose{}} \, (1 - c)^{k- h}
> && \text{(}\href{#eq-prf-markov-share-given}{\text{Equation~20}}\text{)} \\
> &= (1 - c)^{k- h}
> && \text{(probabilities have sum 1)}
> \end{aligned}
> \tag{21}$$
>
> The first line uses the [law of iterated expectations for a function of two variables](fubini-tonelli.llms.md#cor-lie-function). The product $D_h D_k$ does not depend on the order of the two times. So for $k< h$ the same [bound](https://morrison-lab.github.io/mcs/chapters/subsets.html#def-bound) holds with the [exponent](https://morrison-lab.github.io/mds/algebra-basics.html#def-power-exponent) $h - k$.
>
> **All times.** For $h = k$, the [expectation of](expectation.llms.md#def-expectation) $D_h^2$ is at most $1$. For one time $h$, add the [bounds](https://morrison-lab.github.io/mcs/chapters/subsets.html#def-bound) over all times $k$. Each gap $d = 1, 2, \ldots$ between two times comes at most twice:
>
> $$\begin{aligned}
> \sum_{k=1}^{n} \mathopen{}\left|{\mathbb{E}\mathopen{}\left[D_h D_k\right]\mathclose{}}\right|\mathclose{}
> &\le 1 + 2 \sum_{d=1}^{n} (1 - c)^d
> && \text{(}\href{#eq-prf-markov-share-two}{\text{Equation~21}}\text{)} \\
> &\le 1 + 2 \mathopen{}\left(\frac{1}{c} - 1\right)\mathclose{}
> && \text{(geometric sum)} \\
> &< \frac{2}{c}
> && \text{(subtract)}
> \end{aligned}
> \tag{22}$$
>
> The second line uses [Lemma: The geometric probabilities add up to one](geometric-distribution.llms.md#lem-geometric-partial-sum) with success probability $c$: the terms $c \, (1 - c)^{d - 1}$ have a [sum](https://morrison-lab.github.io/mds/algebra-sums.html#def-summation) of at most $1$, and $(1 - c)^d$ is $\frac{1 - c}{c}$ times such a term. For $c = 1$, every [power](https://morrison-lab.github.io/mds/algebra-basics.html#def-power) in the sum is $0$, and so is $\frac{1}{c} - 1$.
>
> **The sum over both times.** There are $n$ times $h$, so:
>
> $$\begin{aligned}
> {\mathbb{E}\mathopen{}\left[(A_n - \pi_j)^2\right]\mathclose{}}
> &= \frac{1}{n^2} \sum_{h=1}^{n} \sum_{k=1}^{n} {\mathbb{E}\mathopen{}\left[D_h D_k\right]\mathclose{}}
> && \text{(multiply out)} \\
> &< \frac{1}{n^2} \cdot n \cdot\frac{2}{c}
> && \text{(}\href{#eq-prf-markov-share-row}{\text{Equation~22}}\text{)} \\
> &= \frac{2}{c \, n}
> && \text{(cancel } n \text{)}
> \end{aligned}
> \tag{23}$$

> **NOTE:**
>
> **Example 5 (After 20,000 records, the share of hurricane records is expected to be close to 4/11)**
>
> In the storm model of [Example: Shares of storm records suggest a transition matrix](markov-chains.llms.md#exm-transition-matrix), $c = 0.11$. Let $A_n$ be the share of the first $n$ records at which the storm is a hurricane. No storm lasts thousands of records, so this example is about the model only.
>
> For $n = 20\,000$, [Theorem 3](#thm-markov-share) gives:
>
> $${\mathbb{E}\mathopen{}\left[(A_n - \tfrac{4}{11})^2\right]\mathclose{}}
> < \frac{2}{0.11 \cdot 20\,000}
> \approx 0.00091
> \tag{24}$$
>
> Take [square roots](https://morrison-lab.github.io/mds/algebra-basics.html#def-square-root): the root-mean-square [difference](https://morrison-lab.github.io/mds/algebra-basics.html#def-signed-difference) between $A_n$ and $\frac{4}{11}$ is less than about $0.03$.

> **NOTE:**
>
> **Corollary 2 (The long-run share of time at a value is its stationary probability)**
>
> In the setting of [Theorem 3](#thm-markov-share), the share $A_n$ [converges in probability](limit-theorems.llms.md#def-convergence-in-probability) to $\pi_j$, whatever the chain starts with:
>
> $$A_n \overset{\scriptstyle p}{\longrightarrow}\pi_j
> \tag{25}$$

> **NOTE:**
>
> *Proof*. Use [Markov’s inequality](limit-theorems.llms.md#thm-markov), and then the [bound](https://morrison-lab.github.io/mcs/chapters/subsets.html#def-bound) $\frac{2}{c \, n}$ of [Theorem 3](#thm-markov-share). For a positive number $\varepsilon$:
>
> $$\begin{aligned}
> & {\Pr\mathopen{}\left(\mathopen{}\left|A_n - \pi_j\right|\mathclose{} \ge \varepsilon\right)\mathclose{}} \\
> &= {\Pr\mathopen{}\left((A_n - \pi_j)^2 \ge \varepsilon^2\right)\mathclose{}}
> && \text{(square both sides)} \\
> &\le \frac{{\mathbb{E}\mathopen{}\left[(A_n - \pi_j)^2\right]\mathclose{}}}{\varepsilon^2}
> && \text{(Markov's inequality)} \\
> &< \frac{2}{c \, n \, \varepsilon^2}
> && \text{(bound)}
> \end{aligned}
> \tag{26}$$
>
> The last line [converges to](https://morrison-lab.github.io/mds/algebra-polynomials.html#def-sequence-limit) $0$ as $n$ grows.

> **NOTE:**
>
> **Example 6 (Long storm histories spend about 4/11 of their records as hurricanes)**
>
> Let $A_n$ be the share of hurricane records among the first $n$ records in the storm model of [Example: Shares of storm records suggest a transition matrix](markov-chains.llms.md#exm-transition-matrix). [Corollary 2](#cor-markov-share) shows that $A_n$ [converges in probability](limit-theorems.llms.md#def-convergence-in-probability) to $\frac{4}{11}$:
>
> $$A_n \overset{\scriptstyle p}{\longrightarrow}\tfrac{4}{11}
> \tag{27}$$
>
> [Figure 2](#fig-markov-share) shows five simulated histories of $20\,000$ records. Three start with a weaker storm, and two start with a hurricane. All five shares end within $0.02$ of $\frac{4}{11}$.
>
> > **NOTE:**
> >
> > Show code
> >
> > ``` downlit
> > set.seed(846)
> > n_histories <- 5
> > n_records <- 20000
> > to_hurricane <- c(0.04, 0.93)
> > first_values <- c(1, 2, 1, 2, 1)
> > n_draws <- n_histories * n_records
> >
> > uniforms <- stats::runif(n_draws)
> > draws <- matrix(
> >   uniforms,
> >   nrow = n_histories
> > )
> > values <- matrix(
> >   first_values,
> >   nrow = n_histories,
> >   ncol = n_records
> > )
> > for (record in 2:n_records) {
> >   # nolint start: base_subset_linter.
> >   present <- values[, record - 1]
> >   is_hurricane <- draws[, record] < to_hurricane[present]
> >   values[, record] <- 1 + is_hurricane
> >   # nolint end
> > }
> >
> > record_numbers <- seq_len(n_records)
> > histories <- seq_len(n_histories)
> >
> > storm_shares <-
> >   tidyr::expand_grid(
> >     record = record_numbers,
> >     history = histories
> >   ) |>
> >   dplyr::mutate(
> >     value = as.vector(values),
> >     Simulation = factor(history)
> >   ) |>
> >   dplyr::mutate(
> >     share = cumsum(value == 2) / record,
> >     .by = "history"
> >   )
> >
> > records_label <- "Number of records (n)"
> > share_label <- "Share of hurricane records"
> >
> > share_plot <-
> >   storm_shares |>
> >   ggplot2::ggplot() +
> >   ggplot2::aes(
> >     x = record,
> >     y = share,
> >     color = Simulation
> >   ) +
> >   ggplot2::geom_hline(
> >     yintercept = 4 / 11,
> >     linetype = "dashed"
> >   ) +
> >   ggplot2::geom_line() +
> >   ggplot2::scale_x_log10() +
> >   ggplot2::theme(legend.position = "bottom") +
> >   ggplot2::labs(
> >     x = records_label,
> >     y = share_label
> >   )
> >
> > print(share_plot)
> > ```
> >
> > [![Five paths of the share of hurricane records against the number of records from 1 to 20,000, on a logarithmic scale. The paths start at 0 or 1, swing widely up to about 100 records, and come together near a dashed line at 0.36.](markov-long-run_files/figure-html/unnamed-chunk-4-1.png)](markov-long-run_files/figure-html/unnamed-chunk-4-1.png "Figure 2: The share of hurricane records in five simulated histories of the storm model, with a weaker storm first in three of them, a hurricane first in the other two, and the probability \frac{4}{11} as a dashed line")
> >
> > Figure 2: The share of hurricane records in five simulated histories of the storm model, with a weaker storm first in three of them, a hurricane first in the other two, and the [probability](probability-basics.llms.md#def-probability) $\frac{4}{11}$ as a dashed line

# References

\[1\]

P. Billingsley, *Probability and measure*, 3rd ed. in Wiley series in probability and mathematical statistics. New York: Wiley, 1995.

Back to top
