# Markov chains

Code

- [Show All Code](javascript:void(0))

- [Hide All Code](javascript:void(0))

- 

  ------------------------------------------------------------------------

- [View Source](javascript:void(0))

Published

Last modified: 2027-01-01 18:05:48 (PST)

# 1 Dependence on the latest value

> **NOTE:**
>
> **Definition 1 (Markov chain)**
>
> Let $m$ be a [positive integer](https://morrison-lab.github.io/mcs/chapters/sets.html#def-positive-integer). Let $X_1, X_2, \ldots$ be a [stochastic process](random-variables.llms.md#def-stochastic-process) whose [random variables](random-variables.llms.md#def-random-variable) all take values in ${\mathopen{}\left\{1, \ldots, m\right\}\mathclose{}}$. The process is a **Markov chain** if giving the whole history, and not only the latest value, leaves the [conditional probability](probability-basics.llms.md#def-conditional-prob) ${{\Pr\mathopen{}\left(X_{k+ 1} = j \mid X_k= i\right)\mathclose{}}}$ of each next value $j$ the same [\[1\]](#ref-wikipedia_markov_chain), [\[2\]](#ref-wiktionary_markov_chain):
>
> $$\begin{aligned}
> & {{\Pr\mathopen{}\left(X_{k+ 1} = j \mid X_k= i, X_{k- 1} = i_{k- 1}, \ldots, X_1 = i_1\right)\mathclose{}}} \\
> & \quad = {{\Pr\mathopen{}\left(X_{k+ 1} = j \mid X_k= i\right)\mathclose{}}}
> \end{aligned}
> \tag{1}$$
>
> The equation must hold for every time $k\ge 2$, every value $j$, and every history $i_1, \ldots, i_{k- 1}, i$ whose [event](probability-basics.llms.md#def-event) ${\mathopen{}\left\{X_k= i, \ldots, X_1 = i_1\right\}\mathclose{}}$ has positive [probability](probability-basics.llms.md#def-probability).

> **NOTE:**
>
> **Example 1 (A Markov chain model for the strength of a storm)**
>
> Hurricane forecasters keep a database that gives the status of each Atlantic storm every six hours [\[3\]](#ref-landsea2013atlantic). The `storms` data in the `dplyr` package are a part of this Atlantic database. [Figure 1](#fig-markov-chain) shows one storm.
>
> Let $X_k$ be $1$ if the storm is a tropical depression or a tropical storm at its $k$th record, which we call “weaker”, and let $X_k$ be $2$ if it is a hurricane. Consider this model:
>
> - A weaker storm is a hurricane six hours later with [probability](probability-basics.llms.md#def-probability) $0.04$.
> - A hurricane is weaker six hours later with probability $0.07$.
> - Both probabilities stay the same whatever the earlier records were.
>
> In this model, both sides of [Equation 1](#eq-def-markov-chain) are the same number, so $X_1, X_2, \ldots$ is a [Markov chain](#def-markov-chain). [Example 4](#exm-transition-matrix) finds the two numbers from the data.
>
> Show code
>
> ``` downlit
> katrina <-
>   dplyr::storms |>
>   dplyr::filter(
>     name == "Katrina",
>     year == 2005,
>     hour %in% c(0, 6, 12, 18),
>     status %in% c("tropical depression", "tropical storm", "hurricane")
>   ) |>
>   dplyr::mutate(
>     observed_at = ISOdatetime(year, month, day, hour, 0, 0, tz = "UTC"),
>     strength = ifelse(status == "hurricane", "2 (hurricane)", "1 (weaker)")
>   )
>
> date_label <- "Day of August 2005 (UTC)"
> strength_label <- "Value"
>
> katrina_plot <-
>   katrina |>
>   ggplot2::ggplot() +
>   ggplot2::aes(
>     x = observed_at,
>     y = strength
>   ) +
>   ggplot2::geom_point() +
>   ggplot2::scale_x_datetime(
>     date_breaks = "1 day",
>     date_labels = "%d"
>   ) +
>   ggplot2::labs(
>     x = date_label,
>     y = strength_label
>   )
>
> print(katrina_plot)
> ```
>
> > **NOTE:**
> >
> > [![Dots at two heights against the date. The first 9 records are weaker, the next 16 are a hurricane, and the last 4 are weaker again. The hurricane records start on August 26 and end on August 29.](markov-chains_files/figure-html/fig-markov-chain-1.png)](markov-chains_files/figure-html/fig-markov-chain-1.png "Figure 1: The strength of Hurricane Katrina at each six-hourly record from August 23 to August 30, 2005, before it changed to another type of storm")
> >
> > Figure 1: The strength of Hurricane Katrina at each six-hourly record from August 23 to August 30, 2005, before it changed to another type of storm
>
> Katrina weakened while it crossed Florida early on August 26. Its lowest wind speed there in these data is 65 knots, which still counts as a hurricane.

> **NOTE:**
>
> **Example 2 (Recorded storms are not quite a Markov chain)**
>
> In a [Markov chain](#def-markov-chain), the record before the latest one would not matter. [Figure 2](#fig-markov-check) compares records with the same present strength and different strengths six hours earlier.
>
> Show code
>
> ``` downlit
> storm_records <-
>   dplyr::storms |>
>   dplyr::filter(
>     hour %in% c(0, 6, 12, 18),
>     status %in% c("tropical depression", "tropical storm", "hurricane")
>   ) |>
>   dplyr::mutate(
>     observed_at = ISOdatetime(year, month, day, hour, 0, 0, tz = "UTC"),
>     present = ifelse(status == "hurricane", "Hurricane", "Weaker")
>   ) |>
>   dplyr::arrange(name, observed_at) |>
>   dplyr::mutate(
>     .by = c(name, year),
>     earlier = dplyr::lag(present),
>     later = dplyr::lead(present),
>     hours_since = as.numeric(
>       observed_at - dplyr::lag(observed_at),
>       units = "hours"
>     ),
>     hours_until = as.numeric(
>       dplyr::lead(observed_at) - observed_at,
>       units = "hours"
>     )
>   )
> ```
>
> Show code
>
> ``` downlit
> next_shares <-
>   storm_records |>
>   dplyr::filter(
>     hours_since == 6,
>     hours_until == 6
>   ) |>
>   dplyr::summarise(
>     .by = c(earlier, present),
>     share = mean(later == "Hurricane")
>   ) |>
>   dplyr::mutate(
>     share_text = sprintf("%.3f", share),
>     panel = paste("Now:", tolower(present))
>   )
>
> earlier_label <- "Strength six hours earlier"
> share_label <- "Share with a hurricane next"
>
> next_plot <-
>   next_shares |>
>   ggplot2::ggplot() +
>   ggplot2::aes(
>     x = earlier,
>     y = share
>   ) +
>   ggplot2::geom_col(
>     fill = "grey75",
>     colour = "black"
>   ) +
>   ggplot2::geom_text(
>     ggplot2::aes(label = share_text),
>     vjust = -0.5
>   ) +
>   ggplot2::facet_wrap(ggplot2::vars(panel)) +
>   ggplot2::expand_limits(y = 1.1) +
>   ggplot2::labs(
>     x = earlier_label,
>     y = share_label
>   )
>
> print(next_plot)
> ```
>
> > **NOTE:**
> >
> > [![Two panels with two bars each. For records of a hurricane, the bars are 0.932 if it was a hurricane earlier and 0.955 if it was weaker. For records of a weaker storm, the bars are 0.014 and 0.041.](markov-chains_files/figure-html/fig-markov-check-1.png)](markov-chains_files/figure-html/fig-markov-check-1.png "Figure 2: The share of storm records whose next record is of a hurricane, by the present strength (panels) and the strength six hours earlier. The number above each bar is the share, to three decimals")
> >
> > Figure 2: The share of storm records whose next record is of a hurricane, by the present strength (panels) and the strength six hours earlier. The number above each bar is the share, to three decimals
>
> A weaker storm that was a hurricane six hours earlier seldom becomes one again at the next record. Other weaker storms do so about three times as often. So the model of [Example 1](#exm-markov-chain) is a simplification of the recorded storms.

# 2 Transition matrices

> **NOTE:**
>
> **Definition 2 (Time-homogeneous Markov chain)**
>
> A [Markov chain](#def-markov-chain) $X_1, X_2, \ldots$ is **time-homogeneous** if the [conditional probability](probability-basics.llms.md#def-conditional-prob) ${{\Pr\mathopen{}\left(X_{k+ 1} = j \mid X_k= i\right)\mathclose{}}}$ of moving from a value $i$ to a value $j$ is the same at every time $k$ [\[1\]](#ref-wikipedia_markov_chain):
>
> $${{\Pr\mathopen{}\left(X_{k+ 1} = j \mid X_k= i\right)\mathclose{}}} = {{\Pr\mathopen{}\left(X_{\ell + 1} = j \mid X_\ell = i\right)\mathclose{}}}
> \tag{2}$$
>
> The equation must hold for every two values $i$ and $j$, and for every two times $k$ and $\ell$ at which the value $i$ has positive [probability](probability-basics.llms.md#def-probability).

> **NOTE:**
>
> **Example 3 (The storm model is time-homogeneous)**
>
> In the storm model of [Example 1](#exm-markov-chain), a weaker storm is a hurricane six hours later with [probability](probability-basics.llms.md#def-probability) $0.04$, whether the present record is its first or its fiftieth. The probability $0.07$ is also the same at every record. So the model is a [time-homogeneous Markov chain](#def-time-homogeneous).
>
> A model that made storms weaken more often after their first week would not have this property.

> **NOTE:**
>
> **Definition 3 (Transition matrix)**
>
> Let $X_1, X_2, \ldots$ be a [time-homogeneous Markov chain](#def-time-homogeneous) with values in ${\mathopen{}\left\{1, \ldots, m\right\}\mathclose{}}$. A **transition matrix** of the chain is an $m \times m$ [matrix](https://morrison-lab.github.io/lads/linear-algebra-matrices.html#def-matrix) $\mathbf{P}$ whose entries $p_{ij}$ are in $[0, 1]$, whose [rows](https://morrison-lab.github.io/lads/linear-algebra-matrices.html#def-matrix-row) each have [sum](https://morrison-lab.github.io/mds/algebra-sums.html#def-summation) $1$, and which holds the [conditional probabilities](probability-basics.llms.md#def-conditional-prob) of the next value [\[4\]](#ref-wikipedia_stochastic_matrix), [\[5\]](#ref-wiktionary_transition_matrix):
>
> $${{\Pr\mathopen{}\left(X_{k+ 1} = j \mid X_k= i\right)\mathclose{}}} = p_{ij}
> \tag{3}$$
>
> The equation must hold for every two values $i$ and $j$, and for every time $k$ at which the value $i$ has positive [probability](probability-basics.llms.md#def-probability).

> **NOTE:**
>
> **Example 4 (Shares of storm records suggest a transition matrix)**
>
> [Listing 1](#lst-storm-steps) uses the storm records of [Example 2](#exm-markov-check). For each present strength, it finds the share of records with each strength six hours later.
>
> Show code
>
> ``` downlit
> step_shares <-
>   storm_records |>
>   dplyr::filter(hours_until == 6) |>
>   dplyr::count(present, later) |>
>   dplyr::mutate(
>     .by = present,
>     share = n / sum(n)
>   )
>
> print(step_shares)
> #> # A tibble: 4 × 4
> #>   present   later         n  share
> #>   <chr>     <chr>     <int>  <dbl>
> #> 1 Hurricane Hurricane  4432 0.933 
> #> 2 Hurricane Weaker      316 0.0666
> #> 3 Weaker    Hurricane   381 0.0381
> #> 4 Weaker    Weaker     9609 0.962
> ```
>
> Listing 1: Shares of the next strength, for each present strength
>
> Rounded to two decimals, these shares are the entries of the [transition matrix](#def-transition-matrix) of the storm model:
>
> $$\mathbf{P} = \begin{bmatrix}
> 0.96 & 0.04 \\
> 0.07 & 0.93
> \end{bmatrix}
> \tag{4}$$
>
> For example, $p_{12} = 0.04$ is for a weaker storm that becomes a hurricane. [Figure 3](#fig-transition-matrix) draws the same four numbers as arrows.
>
> Show code
>
> ``` downlit
> circle_angles <- seq(0, 2 * pi, length.out = 100)
> loop_angles <- seq(0.23 * pi, 1.77 * pi, length.out = 100)
>
> nodes <- dplyr::tribble(
>   ~node_x, ~node_name,
>   0, "1 (weaker)",
>   4, "2 (hurricane)"
> )
>
> node_outlines <-
>   nodes |>
>   dplyr::reframe(
>     .by = node_name,
>     x = node_x + 0.75 * cos(circle_angles),
>     y = 0.75 * sin(circle_angles)
>   )
>
> loops <-
>   dplyr::tribble(
>     ~loop_x, ~direction,
>     -1.05, 1,
>     5.05, -1
>   ) |>
>   dplyr::reframe(
>     .by = loop_x,
>     x = loop_x + 0.5 * direction * cos(loop_angles),
>     y = 0.5 * sin(loop_angles)
>   )
>
> arrows <- dplyr::tribble(
>   ~x, ~y, ~xend, ~yend,
>   0.6, 0.55, 3.4, 0.55,
>   3.4, -0.55, 0.6, -0.55
> )
>
> arrow_labels <- dplyr::tribble(
>   ~x, ~y, ~probability,
>   2, 1.2, "0.04",
>   2, -1.2, "0.07",
>   -1.95, 0, "0.96",
>   5.95, 0, "0.93"
> )
>
> head_length <- grid::unit(0.1, "inches")
> arrow_head <- grid::arrow(length = head_length)
>
> transition_diagram <-
>   ggplot2::ggplot() +
>   ggplot2::geom_path(
>     data = node_outlines,
>     ggplot2::aes(
>       x = x,
>       y = y,
>       group = node_name
>     )
>   ) +
>   ggplot2::geom_text(
>     data = nodes,
>     ggplot2::aes(
>       x = node_x,
>       y = 0,
>       label = node_name
>     ),
>     size = 3
>   ) +
>   ggplot2::geom_path(
>     data = loops,
>     ggplot2::aes(
>       x = x,
>       y = y,
>       group = loop_x
>     ),
>     arrow = arrow_head
>   ) +
>   ggplot2::geom_curve(
>     data = arrows,
>     ggplot2::aes(
>       x = x,
>       y = y,
>       xend = xend,
>       yend = yend
>     ),
>     curvature = -0.2,
>     arrow = arrow_head
>   ) +
>   ggplot2::geom_text(
>     data = arrow_labels,
>     ggplot2::aes(
>       x = x,
>       y = y,
>       label = probability
>     )
>   ) +
>   ggplot2::coord_equal(clip = "off") +
>   ggplot2::theme_void()
>
> print(transition_diagram)
> ```
>
> > **NOTE:**
> >
> > [![Two circles, 1 (weaker) and 2 (hurricane). An arrow from 1 to 2 is labeled 0.04, an arrow from 2 to 1 is labeled 0.07, a loop at 1 is labeled 0.96, and a loop at 2 is labeled 0.93.](markov-chains_files/figure-html/fig-transition-matrix-1.png)](markov-chains_files/figure-html/fig-transition-matrix-1.png "Figure 3: The transition matrix of the storm model. Each arrow goes from the present value to the next value, and its label is the probability")
> >
> > Figure 3: The transition matrix of the storm model. Each arrow goes from the present value to the next value, and its label is the probability
>
> The shares use only records in which the storm is a depression, a tropical storm, or a hurricane, both now and six hours later. So the model has no value for a storm that has ended.

> **NOTE:**
>
> *Remark 1* (Rows and columns of a transition matrix).
>
> In a [transition matrix](#def-transition-matrix) $\mathbf{P}$ with values $1, \ldots, m$, [row](https://morrison-lab.github.io/lads/linear-algebra-matrices.html#def-matrix-row) $i$ is for the present value $i$, and [column](https://morrison-lab.github.io/lads/linear-algebra-matrices.html#def-matrix-column) $j$ is for the next value $j$. If the chain never takes the value $i$, then [Equation 3](#eq-def-transition-matrix) says nothing about row $i$. Such a row may hold any numbers in $[0, 1]$ with [sum](https://morrison-lab.github.io/mds/algebra-sums.html#def-summation) $1$.

# 3 One step ahead

> **NOTE:**
>
> **Exercise 1 (Probability of a value after one more step)**
>
> Let $X_1, X_2, \ldots$ be a [time-homogeneous Markov chain](#def-time-homogeneous) with values in ${\mathopen{}\left\{1, \ldots, m\right\}\mathclose{}}$ and [transition matrix](#def-transition-matrix) $\mathbf{P}$.
>
> Express ${\Pr\mathopen{}\left(X_{k+ 1} = j\right)\mathclose{}}$ in terms of the [probabilities](probability-basics.llms.md#def-probability) ${\Pr\mathopen{}\left(X_k= i\right)\mathclose{}}$.

> **NOTE:**
>
> *Solution 1* (The present value splits the next probability into parts).
>
> Take a value $i$ with ${\Pr\mathopen{}\left(X_k= i\right)\mathclose{}} > 0$. The [law of conditional probability](probability-basics.llms.md#thm-law-conditional-prob) gives:
>
> $$\begin{aligned}
> &{\Pr\mathopen{}\left(X_{k+ 1} = j, X_k= i\right)\mathclose{}} \\
> &= {\Pr\mathopen{}\left(X_k= i\right)\mathclose{}} \, {{\Pr\mathopen{}\left(X_{k+ 1} = j \mid X_k= i\right)\mathclose{}}}
> && \text{(law of conditional probability)} \\
> &= {\Pr\mathopen{}\left(X_k= i\right)\mathclose{}} \, p_{ij}
> && \text{(}\href{#eq-def-transition-matrix}{\text{Equation~3}}\text{)}
> \end{aligned}
> \tag{5}$$
>
> Now take a value $i$ with ${\Pr\mathopen{}\left(X_k= i\right)\mathclose{}} = 0$. The [event](probability-basics.llms.md#def-event) ${\mathopen{}\left\{X_{k+ 1} = j, X_k= i\right\}\mathclose{}}$ is part of ${\mathopen{}\left\{X_k= i\right\}\mathclose{}}$, so its [probability](probability-basics.llms.md#def-probability) is $0$ too. Then the left side and the last line of [Equation 5](#eq-sol-markov-step-joint) are both $0$, so they are equal for every value $i$.
>
> The variable $X_k$ takes exactly one of the values $1, \ldots, m$, so the events ${\mathopen{}\left\{X_k= 1\right\}\mathclose{}}, \ldots, {\mathopen{}\left\{X_k= m\right\}\mathclose{}}$ form a [partition](probability-basics.llms.md#def-partition). The [law of total probability](probability-basics.llms.md#thm-total-prob) gives:
>
> $$\begin{aligned}
> {\Pr\mathopen{}\left(X_{k+ 1} = j\right)\mathclose{}}
> &= \sum_{i=1}^{m} {\Pr\mathopen{}\left(X_{k+ 1} = j, X_k= i\right)\mathclose{}}
> && \text{(law of total probability)} \\
> &= \sum_{i=1}^{m} {\Pr\mathopen{}\left(X_k= i\right)\mathclose{}} \, p_{ij}
> && \text{(}\href{#eq-sol-markov-step-joint}{\text{Equation~5}}\text{)}
> \end{aligned}
> \tag{6}$$

> **NOTE:**
>
> **Theorem 1 (The next probability of a value is a weighted sum of the present probabilities)**
>
> Let $X_1, X_2, \ldots$ be a [time-homogeneous Markov chain](#def-time-homogeneous) with values in ${\mathopen{}\left\{1, \ldots, m\right\}\mathclose{}}$ and [transition matrix](#def-transition-matrix) $\mathbf{P}$. For every time $k\in {\mathbb{Z}_{> 0}}$, the next [probability](probability-basics.llms.md#def-probability) of a value $j$ is a [weighted sum](https://morrison-lab.github.io/lads/linear-algebra-vectors.html#def-weighted-sum) of the present probabilities, and the weights are the entries $p_{ij}$ in [column](https://morrison-lab.github.io/lads/linear-algebra-matrices.html#def-matrix-column) $j$ of $\mathbf{P}$:
>
> $${\Pr\mathopen{}\left(X_{k+ 1} = j\right)\mathclose{}} = \sum_{i=1}^{m} {\Pr\mathopen{}\left(X_k= i\right)\mathclose{}} \, p_{ij}
> \tag{7}$$

> **NOTE:**
>
> *Proof*. Take a value $i$ with ${\Pr\mathopen{}\left(X_k= i\right)\mathclose{}} > 0$. The [law of conditional probability](probability-basics.llms.md#thm-law-conditional-prob) gives:
>
> $$\begin{aligned}
> &{\Pr\mathopen{}\left(X_{k+ 1} = j, X_k= i\right)\mathclose{}} \\
> &= {\Pr\mathopen{}\left(X_k= i\right)\mathclose{}} \, {{\Pr\mathopen{}\left(X_{k+ 1} = j \mid X_k= i\right)\mathclose{}}}
> && \text{(law of conditional probability)} \\
> &= {\Pr\mathopen{}\left(X_k= i\right)\mathclose{}} \, p_{ij}
> && \text{(}\href{#eq-def-transition-matrix}{\text{Equation~3}}\text{)}
> \end{aligned}
> \tag{8}$$
>
> Now take a value $i$ with ${\Pr\mathopen{}\left(X_k= i\right)\mathclose{}} = 0$. The [event](probability-basics.llms.md#def-event) ${\mathopen{}\left\{X_{k+ 1} = j, X_k= i\right\}\mathclose{}}$ is part of ${\mathopen{}\left\{X_k= i\right\}\mathclose{}}$, so its [probability](probability-basics.llms.md#def-probability) is $0$ too. Then the left side and the last line of [Equation 8](#eq-proof-markov-step-joint) are both $0$, so they are equal for every value $i$.
>
> The variable $X_k$ takes exactly one of the values $1, \ldots, m$, so the events ${\mathopen{}\left\{X_k= 1\right\}\mathclose{}}, \ldots, {\mathopen{}\left\{X_k= m\right\}\mathclose{}}$ form a [partition](probability-basics.llms.md#def-partition). The [law of total probability](probability-basics.llms.md#thm-total-prob) gives:
>
> $$\begin{aligned}
> {\Pr\mathopen{}\left(X_{k+ 1} = j\right)\mathclose{}}
> &= \sum_{i=1}^{m} {\Pr\mathopen{}\left(X_{k+ 1} = j, X_k= i\right)\mathclose{}}
> && \text{(law of total probability)} \\
> &= \sum_{i=1}^{m} {\Pr\mathopen{}\left(X_k= i\right)\mathclose{}} \, p_{ij}
> && \text{(}\href{#eq-proof-markov-step-joint}{\text{Equation~8}}\text{)}
> \end{aligned}
> \tag{9}$$

> **NOTE:**
>
> **Example 5 (In the storm model, a weaker storm is a hurricane 12 hours later with probability 0.0756)**
>
> Suppose the storm in the model of [Example 4](#exm-transition-matrix) is weaker at its first record, so ${\Pr\mathopen{}\left(X_1 = 1\right)\mathclose{}} = 1$ and ${\Pr\mathopen{}\left(X_1 = 2\right)\mathclose{}} = 0$. Six hours later:
>
> $$\begin{aligned}
> {\Pr\mathopen{}\left(X_2 = 2\right)\mathclose{}}
> &= {\Pr\mathopen{}\left(X_1 = 1\right)\mathclose{}} \, p_{12} + {\Pr\mathopen{}\left(X_1 = 2\right)\mathclose{}} \, p_{22}
> && \text{(}\href{#thm-markov-step}{\text{Theorem~1}}\text{)} \\
> &= 1 \cdot 0.04 + 0 \cdot 0.93
> && \text{(substitute the values)} \\
> &= 0.04
> && \text{(multiply and add)}
> \end{aligned}
> \tag{10}$$
>
> The [complement rule](probability-basics.llms.md#cor-p-neg0) gives ${\Pr\mathopen{}\left(X_2 = 1\right)\mathclose{}} = 0.96$. Twelve hours after the first record:
>
> $$\begin{aligned}
> {\Pr\mathopen{}\left(X_3 = 2\right)\mathclose{}}
> &= {\Pr\mathopen{}\left(X_2 = 1\right)\mathclose{}} \, p_{12} + {\Pr\mathopen{}\left(X_2 = 2\right)\mathclose{}} \, p_{22}
> && \text{(}\href{#thm-markov-step}{\text{Theorem~1}}\text{)} \\
> &= 0.96 \cdot 0.04 + 0.04 \cdot 0.93
> && \text{(substitute the values)} \\
> &= 0.0384 + 0.0372
> && \text{(multiply)} \\
> &= 0.0756
> && \text{(add)}
> \end{aligned}
> \tag{11}$$
>
> The model gives this [probability](probability-basics.llms.md#def-probability) to every weaker storm, whether it is a weak depression or a strong tropical storm.

# 4 Stationary distributions

> **NOTE:**
>
> **Definition 4 (Stationary distribution)**
>
> Let $\mathbf{P}$ be an $m \times m$ [transition matrix](#def-transition-matrix) with entries $p_{ij}$. Let $\pi_1, \ldots, \pi_m$ be numbers in $[0, 1]$ whose [sum](https://morrison-lab.github.io/mds/algebra-sums.html#def-summation) is $1$, so that they are the [probabilities](probability-basics.llms.md#def-probability) of the values $1, \ldots, m$ under some [distribution](random-variables.llms.md#def-distribution). That distribution is a **stationary distribution** of $\mathbf{P}$ if every probability is the same at the next time [\[1\]](#ref-wikipedia_markov_chain), [\[6\]](#ref-wiktionary_stationary_distribution):
>
> $$\pi_j = \sum_{i=1}^{m} \pi_i \, p_{ij}, \quad j \in {\mathopen{}\left\{1, \ldots, m\right\}\mathclose{}}
> \tag{12}$$

> **NOTE:**
>
> **Example 6 (The storm model settles at a hurricane probability of 4/11)**
>
> Suppose the storm model of [Example 4](#exm-transition-matrix) has a [stationary distribution](#def-stationary-distribution), with [probabilities](probability-basics.llms.md#def-probability) $\pi_1$ and $\pi_2$. Then:
>
> $$\begin{aligned}
> \pi_2
> &= \pi_1 \, p_{12} + \pi_2 \, p_{22}
> && \text{(}\href{#eq-def-stationary-distribution}{\text{Equation~12}}\text{)} \\
> &= (1 - \pi_2) \, p_{12} + \pi_2 \, p_{22}
> && \text{(the two numbers have sum 1)} \\
> &= (1 - \pi_2) \cdot 0.04 + \pi_2 \cdot 0.93
> && \text{(substitute the values)} \\
> &= 0.04 + 0.89 \, \pi_2
> && \text{(collect terms)}
> \end{aligned}
> \tag{13}$$
>
> So $0.11 \, \pi_2 = 0.04$. The only candidate is therefore $\pi_2 = \frac{4}{11}$ with $\pi_1 = \frac{7}{11}$. To three decimals, $\frac{4}{11}$ is $0.364$.
>
> The candidate satisfies [Equation 12](#eq-def-stationary-distribution) for both values:
>
> $$\begin{aligned}
> \pi_1 \, p_{11} + \pi_2 \, p_{21}
> &= \tfrac{7}{11} \cdot 0.96 + \tfrac{4}{11} \cdot 0.07
> && \text{(substitute the values)} \\
> &= \tfrac{6.72 + 0.28}{11}
> && \text{(multiply)} \\
> &= \tfrac{7}{11}
> && \text{(add)}
> \end{aligned}
> \tag{14}$$
>
> $$\begin{aligned}
> \pi_1 \, p_{12} + \pi_2 \, p_{22}
> &= \tfrac{7}{11} \cdot 0.04 + \tfrac{4}{11} \cdot 0.93
> && \text{(substitute the values)} \\
> &= \tfrac{0.28 + 3.72}{11}
> && \text{(multiply)} \\
> &= \tfrac{4}{11}
> && \text{(add)}
> \end{aligned}
> \tag{15}$$
>
> So the model has exactly one stationary distribution.
>
> Now let $q_k= {\Pr\mathopen{}\left(X_k= 2\right)\mathclose{}}$ be the probability of a hurricane at record $k$. The calculation in [Equation 13](#eq-storm-stationary), with [Theorem 1](#thm-markov-step) as its first reason, gives:
>
> $$q_{k+ 1} = 0.04 + 0.89 \, q_k
> \tag{16}$$
>
> Subtract $\pi_2$ from both sides:
>
> $$\begin{aligned}
> q_{k+ 1} - \pi_2
> &= (0.04 + 0.89 \, q_k) - \pi_2
> && \text{(}\href{#eq-storm-hurricane-step}{\text{Equation~16}}\text{)} \\
> &= (0.04 + 0.89 \, q_k) - (0.04 + 0.89 \, \pi_2)
> && \text{(}\href{#eq-storm-stationary}{\text{Equation~13}}\text{)} \\
> &= 0.89 \, (q_k- \pi_2)
> && \text{(collect terms)}
> \end{aligned}
> \tag{17}$$
>
> Each record multiplies the gap between $q_k$ and $\pi_2$ by $0.89$, so the gap goes to $0$ as $k$ grows. [Figure 4](#fig-stationary-distribution) shows the gap closing for both first values.
>
> Show code
>
> ``` downlit
> stationary_probability <- 4 / 11
> records <- 1:40
>
> storm_paths <-
>   dplyr::tribble(
>     ~first_strength, ~first_probability,
>     "Hurricane", 1,
>     "Weaker", 0
>   ) |>
>   dplyr::reframe(
>     .by = c(first_strength, first_probability),
>     record = records
>   ) |>
>   dplyr::mutate(
>     first_gap = first_probability - stationary_probability,
>     probability = stationary_probability + first_gap * 0.89^(record - 1)
>   )
>
> record_label <- "Record number (k)"
> probability_label <- "Probability of a hurricane"
> first_strength_label <- "First record"
>
> storm_path_plot <-
>   storm_paths |>
>   ggplot2::ggplot() +
>   ggplot2::aes(
>     x = record,
>     y = probability,
>     shape = first_strength
>   ) +
>   ggplot2::geom_hline(
>     yintercept = stationary_probability,
>     linetype = "dashed"
>   ) +
>   ggplot2::geom_point() +
>   ggplot2::labs(
>     x = record_label,
>     y = probability_label,
>     shape = first_strength_label
>   )
>
> print(storm_path_plot)
> ```
>
> > **NOTE:**
> >
> > [![Two sets of dots against the record number. One falls from 1 and the other rises from 0. Both flatten out at a dashed line at height 0.36, and are close to it by record 40.](markov-chains_files/figure-html/fig-stationary-distribution-1.png)](markov-chains_files/figure-html/fig-stationary-distribution-1.png "Figure 4: In the storm model, the probability of a hurricane at each record, for a storm that starts as a hurricane and for one that starts weaker. The dashed line is the stationary probability, 4/11")
> >
> > Figure 4: In the storm model, the probability of a hurricane at each record, for a storm that starts as a hurricane and for one that starts weaker. The dashed line is the stationary probability, 4/11

> **NOTE:**
>
> **Corollary 1 (A Markov chain keeps a stationary distribution that it starts in)**
>
> Let $X_1, X_2, \ldots$ be a [time-homogeneous Markov chain](#def-time-homogeneous) with values in ${\mathopen{}\left\{1, \ldots, m\right\}\mathclose{}}$ and [transition matrix](#def-transition-matrix) $\mathbf{P}$. Let $\pi_1, \ldots, \pi_m$ be the [probabilities](probability-basics.llms.md#def-probability) of a [stationary distribution](#def-stationary-distribution) of $\mathbf{P}$. If the chain starts in this [distribution](random-variables.llms.md#def-distribution), so that ${\Pr\mathopen{}\left(X_1 = j\right)\mathclose{}} = \pi_j$ for every value $j$, then the chain has this distribution at every time $k\in {\mathbb{Z}_{> 0}}$:
>
> $${\Pr\mathopen{}\left(X_k= j\right)\mathclose{}} = \pi_j, \quad j \in {\mathopen{}\left\{1, \ldots, m\right\}\mathclose{}}
> \tag{18}$$

> **NOTE:**
>
> *Proof*. Use [induction](https://morrison-lab.github.io/mcs/chapters/induction.html#def-proof-by-induction) on $k$. For $k= 1$, [Equation 18](#eq-stationary-stays) is what we assumed about $X_1$. Suppose that [Equation 18](#eq-stationary-stays) holds at time $k$. Then:
>
> $$\begin{aligned}
> {\Pr\mathopen{}\left(X_{k+ 1} = j\right)\mathclose{}}
> &= \sum_{i=1}^{m} {\Pr\mathopen{}\left(X_k= i\right)\mathclose{}} \, p_{ij}
> && \text{(}\href{#thm-markov-step}{\text{Theorem~1}}\text{)} \\
> &= \sum_{i=1}^{m} \pi_i \, p_{ij}
> && \text{(}\href{#eq-stationary-stays}{\text{Equation~18}}\text{ at time } k\text{)} \\
> &= \pi_j
> && \text{(}\href{#eq-def-stationary-distribution}{\text{Equation~12}}\text{)}
> \end{aligned}
> \tag{19}$$
>
> So [Equation 18](#eq-stationary-stays) holds at time $k+ 1$.

> **NOTE:**
>
> **Example 7 (A storm model that starts at 4/11 stays at 4/11)**
>
> Suppose the first record in the storm model of [Example 4](#exm-transition-matrix) is a hurricane with [probability](probability-basics.llms.md#def-probability) $\frac{4}{11}$. The [stationary distribution](#def-stationary-distribution) in [Example 6](#exm-stationary-distribution) has the probabilities $\frac{7}{11}$ and $\frac{4}{11}$. [Corollary 1](#cor-stationary-stays) shows that ${\Pr\mathopen{}\left(X_k= 2\right)\mathclose{}} = \frac{4}{11}$ at every record $k$.
>
> The strength of a storm still changes from record to record. Only the probability of each strength stays the same.

# Definitions on this page

- [Definition 1 (Markov chain)](#def-markov-chain)
- [Definition 2 (Time-homogeneous Markov chain)](#def-time-homogeneous)
- [Definition 3 (Transition matrix)](#def-transition-matrix)
- [Definition 4 (Stationary distribution)](#def-stationary-distribution)

# References

\[1\]

Wikipedia contributors, “Markov chain — Wikipedia, the free encyclopedia.” 2026. Available: <https://en.wikipedia.org/wiki/Markov_chain>

\[2\]

Wiktionary contributors, “Markov chain — Wiktionary, the free dictionary.” 2026. Available: <https://en.wiktionary.org/wiki/Markov_chain>

\[3\]

C. W. Landsea and J. L. Franklin, “Atlantic hurricane database uncertainty and presentation of a new database format,” *Monthly Weather Review*, vol. 141, no. 10, pp. 3576–3592, 2013, doi: [10.1175/MWR-D-12-00254.1](https://doi.org/10.1175/MWR-D-12-00254.1).

\[4\]

Wikipedia contributors, “Stochastic matrix — Wikipedia, the free encyclopedia.” 2026. Available: <https://en.wikipedia.org/wiki/Stochastic_matrix>

\[5\]

Wiktionary contributors, “Transition matrix — Wiktionary, the free dictionary.” 2026. Available: <https://en.wiktionary.org/wiki/transition_matrix>

\[6\]

Wiktionary contributors, “Stationary distribution — Wiktionary, the free dictionary.” 2026. Available: <https://en.wiktionary.org/wiki/stationary_distribution>

Back to top
