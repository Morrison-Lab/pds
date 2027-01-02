# The largest and the smallest of independent variables

Code

Published

Last modified: 2027-01-01 21:43:36 (PST)

The [largest](https://morrison-lab.github.io/mds/algebra-basics.html#def-maximum) of several [independent](independence.llms.md#def-indpt) [random variables](random-variables.llms.md#def-random-variable) is a random variable too, and so is the [smallest](https://morrison-lab.github.io/mds/algebra-basics.html#def-minimum). This page finds their [distributions](random-variables.llms.md#def-distribution).

# 1 The largest

> **NOTE:**
>
> **Exercise 1 (Three friends who all arrive early)** Three friends arrive for dinner at [independent](independence.llms.md#def-indpt) times. Each arrival time has the [uniform distribution](random-variables.llms.md#def-uniform) between $0$ and $1$ hour after the door opens.
>
> What is the [probability](probability-basics.llms.md#def-probability) that all three have arrived by half an hour after the door opens?

> **NOTE:**
>
> *Solution 1*.
>
> Let $T_1$, $T_2$, and $T_3$ be the arrival times in hours. All three friends have arrived by half an hour after the door opens [exactly when](https://morrison-lab.github.io/mcs/chapters/propositional-logic.html#def-iff) each of the three times is at most $\tfrac{1}{2}$:
>
> $$\begin{aligned}
> &{\Pr\mathopen{}\left(T_1 \le \tfrac{1}{2}, \ T_2 \le \tfrac{1}{2}, \ T_3 \le \tfrac{1}{2}\right)\mathclose{}} \\
> &= {\Pr\mathopen{}\left(T_1 \le \tfrac{1}{2}\right)\mathclose{}} \cdot{\Pr\mathopen{}\left(T_2 \le \tfrac{1}{2}\right)\mathclose{}} \cdot{\Pr\mathopen{}\left(T_3 \le \tfrac{1}{2}\right)\mathclose{}}
> && \text{(independence)} \\
> &= \tfrac{1}{2} \cdot\tfrac{1}{2} \cdot\tfrac{1}{2}
> && \text{(uniform distribution)} \\
> &= \tfrac{1}{8}
> && \text{(multiply)}
> \end{aligned}
> \tag{1}$$
>
> The [probability](probability-basics.llms.md#def-probability) is $\tfrac{1}{8}$.

> **NOTE:**
>
> **Theorem 1 (The CDF of the largest of independent variables is the product of their CDFs)**
>
> Let $X_1, \ldots, X_n$ be [independent](independence.llms.md#def-indpt) [random variables](random-variables.llms.md#def-random-variable) with [CDFs](cumulative-distributions.llms.md#def-cdf) $\mathbb{F}_1, \ldots, \mathbb{F}_n$. Let $M$ be the [largest](https://morrison-lab.github.io/mds/algebra-basics.html#def-maximum) of them. [For every](https://morrison-lab.github.io/mcs/chapters/predicates-quantifiers.html#def-universal-quantifier) [real number](https://morrison-lab.github.io/mcs/chapters/sets.html#def-real-numbers) $t$, the CDF of $M$ at $t$ is the product of the $n$ CDFs at $t$:
>
> $${\Pr\mathopen{}\left(M \le t\right)\mathclose{}} = \prod_{i=1}^n{\mathbb{F}_i(t)}
> \tag{2}$$

> **NOTE:**
>
> *Proof*. The largest of the variables is at most $t$ [exactly when](https://morrison-lab.github.io/mcs/chapters/propositional-logic.html#def-iff) each of them is at most $t$:
>
> $$\begin{aligned}
> {\Pr\mathopen{}\left(M \le t\right)\mathclose{}}
> &= {\Pr\mathopen{}\left(X_1 \le t, \ldots, X_n \le t\right)\mathclose{}}
> && \text{(each one is at most } t \text{)} \\
> &= \prod_{i=1}^n{{\Pr\mathopen{}\left(X_i \le t\right)\mathclose{}}}
> && \text{(independence)} \\
> &= \prod_{i=1}^n{\mathbb{F}_i(t)}
> && \text{(CDFs)}
> \end{aligned}
> \tag{3}$$

> **NOTE:**
>
> **Example 1 (The last of three friends arrives in the final quarter of the hour more often than not)**
>
> Let $M$ be the time at which the last friend of [Exercise 1](#exr-all-arrived) arrives. [Example: CDF and density of a uniform random variable](cumulative-distributions.llms.md#exm-density-vs-CDF) shows that the uniform [CDF](cumulative-distributions.llms.md#def-cdf) is $t$ for $t \in \mathopen{}\left[0, 1\right]\mathclose{}$, so [Theorem 1](#thm-cdf-largest) gives the CDF of $M$ there:
>
> $$\begin{aligned}
> {\Pr\mathopen{}\left(M \le t\right)\mathclose{}}
> &= t \cdot t \cdot t
> && \text{(}\href{#eq-cdf-largest}{\text{Equation~2}}\text{)} \\
> &= t^3
> && \text{(multiply)}
> \end{aligned}
> \tag{4}$$
>
> At $t = \tfrac{1}{2}$ the value is $\tfrac{1}{8}$, as in [Solution 1](#sol-all-arrived). At $t = \tfrac{3}{4}$ the value is about $0.422$. So the last friend arrives in the final quarter of the hour with [probability](probability-basics.llms.md#def-probability) about $0.578$.
>
> The CDF of $M$ is $0$ for $t < 0$ and $1$ for $t > 1$, so it is [continuous](https://morrison-lab.github.io/mds/calculus-integration.html#def-continuous). Its [derivative](https://morrison-lab.github.io/mds/calculus-derivatives.html#def-derivative) is:
>
> - $3 t^2$ for $t \in (0, 1)$
> - $0$ for $t \notin \mathopen{}\left[0, 1\right]\mathclose{}$
>
> The derivative jumps only at $t = 1$. So [Theorem: A piecewise-smooth CDF has its derivative as a density](cumulative-distributions.llms.md#thm-cdf-derivative-density) gives $M$ the [density](random-variables.llms.md#def-pdf) $3 t^2$ on $\mathopen{}\left[0, 1\right]\mathclose{}$ and $0$ elsewhere. This density is largest at $t = 1$. [Figure 1](#fig-cdf-largest) compares it with simulated dinners. The bin width is 0.05 hours because wider bins flatten the steep rise before 1 hour.
>
> > **NOTE:**
> >
> > Show code
> >
> > ``` downlit
> > set.seed(1)
> > n_dinners <- 10000
> >
> > dinners <-
> >   tidyr::expand_grid(
> >     dinner = 1:n_dinners,
> >     friend = 1:3
> >   ) |>
> >   dplyr::mutate(arrival = stats::runif(n_dinners * 3)) |>
> >   dplyr::summarize(
> >     last_arrival = max(arrival),
> >     .by = dinner
> >   )
> >
> > last_curve <-
> >   tibble::tibble(time = 0:100 / 100) |>
> >   dplyr::mutate(density = 3 * time^2)
> >
> > last_label <- "Arrival of the last friend (hours)"
> > density_label <- "Density"
> >
> > dinners_plot <-
> >   dinners |>
> >   ggplot2::ggplot() +
> >   ggplot2::geom_histogram(
> >     mapping = ggplot2::aes(
> >       x = last_arrival,
> >       y = ggplot2::after_stat(density)
> >     ),
> >     binwidth = 0.05,
> >     boundary = 0,
> >     fill = "grey75",
> >     colour = "white"
> >   ) +
> >   ggplot2::geom_line(
> >     data = last_curve,
> >     mapping = ggplot2::aes(
> >       x = time,
> >       y = density
> >     )
> >   ) +
> >   ggplot2::labs(
> >     x = last_label,
> >     y = density_label
> >   )
> >
> > print(dinners_plot)
> > ```
> >
> > [![A histogram of the last arrival time from 0 to 1 hour. The bars are near 0 at the start and rise faster and faster to a height near 3 at 1 hour. A curve over the bars follows their tops.](largest-smallest_files/figure-html/unnamed-chunk-1-1.png)](largest-smallest_files/figure-html/unnamed-chunk-1-1.png "Figure 1: Histogram of the last arrival at 10,000 simulated dinners with three friends. The curve is the density 3 t^2.")
> >
> > Figure 1: Histogram of the last arrival at 10,000 simulated dinners with three friends. The curve is the [density](random-variables.llms.md#def-pdf) $3 t^2$.

# 2 The smallest

> **NOTE:**
>
> **Exercise 2 (An empty table)** Three friends arrive for dinner at the [independent](independence.llms.md#def-indpt) [uniform](random-variables.llms.md#def-uniform) times of [Exercise 1](#exr-all-arrived).
>
> What is the [probability](probability-basics.llms.md#def-probability) that no friend has arrived by $0.2$ hours after the door opens?

> **NOTE:**
>
> *Solution 2*.
>
> Let $T_1$, $T_2$, and $T_3$ be the arrival times in hours. No friend has arrived by $0.2$ hours after the door opens [exactly when](https://morrison-lab.github.io/mcs/chapters/propositional-logic.html#def-iff) each of the three times is greater than $0.2$:
>
> $$\begin{aligned}
> &{\Pr\mathopen{}\left(T_1 > 0.2, \ T_2 > 0.2, \ T_3 > 0.2\right)\mathclose{}} \\
> &= {\Pr\mathopen{}\left(T_1 > 0.2\right)\mathclose{}} \cdot{\Pr\mathopen{}\left(T_2 > 0.2\right)\mathclose{}} \cdot{\Pr\mathopen{}\left(T_3 > 0.2\right)\mathclose{}}
> && \text{(independence)} \\
> &= 0.8 \cdot 0.8 \cdot 0.8
> && \text{(uniform distribution)} \\
> &= 0.512
> && \text{(multiply)}
> \end{aligned}
> \tag{5}$$
>
> The [probability](probability-basics.llms.md#def-probability) is $0.512$.

> **NOTE:**
>
> **Theorem 2 (The survival function of the smallest of independent variables is the product of their survival functions)**
>
> Let $X_1, \ldots, X_n$ be [independent](independence.llms.md#def-indpt) [random variables](random-variables.llms.md#def-random-variable) with [survival functions](survival-hazard.llms.md#def-surv-fn) $\mathbb{S}_1, \ldots, \mathbb{S}_n$. Let $L$ be the [smallest](https://morrison-lab.github.io/mds/algebra-basics.html#def-minimum) of them. [For every](https://morrison-lab.github.io/mcs/chapters/predicates-quantifiers.html#def-universal-quantifier) [real number](https://morrison-lab.github.io/mcs/chapters/sets.html#def-real-numbers) $t$, the survival function of $L$ at $t$ is the product of the $n$ survival functions at $t$:
>
> $${\Pr\mathopen{}\left(L > t\right)\mathclose{}} = \prod_{i=1}^n{\mathbb{S}_i(t)}
> \tag{6}$$

> **NOTE:**
>
> *Proof*. The smallest of the variables is greater than $t$ [exactly when](https://morrison-lab.github.io/mcs/chapters/propositional-logic.html#def-iff) each of them is greater than $t$:
>
> $$\begin{aligned}
> {\Pr\mathopen{}\left(L > t\right)\mathclose{}}
> &= {\Pr\mathopen{}\left(X_1 > t, \ldots, X_n > t\right)\mathclose{}}
> && \text{(each one is greater than } t \text{)} \\
> &= \prod_{i=1}^n{{\Pr\mathopen{}\left(X_i > t\right)\mathclose{}}}
> && \text{(independence)} \\
> &= \prod_{i=1}^n{\mathbb{S}_i(t)}
> && \text{(survival functions)}
> \end{aligned}
> \tag{7}$$

> **NOTE:**
>
> **Example 2 (With three friends, the first one often arrives within a quarter of an hour)**
>
> Let $L$ be the time at which the first friend of [Exercise 1](#exr-all-arrived) arrives. One friend has the [survival function](survival-hazard.llms.md#def-surv-fn) $1 - t$ for $t \in \mathopen{}\left[0, 1\right]\mathclose{}$, so [Theorem 2](#thm-survival-smallest) gives the survival function of $L$ there:
>
> $$\begin{aligned}
> {\Pr\mathopen{}\left(L > t\right)\mathclose{}}
> &= (1 - t)(1 - t)(1 - t)
> && \text{(}\href{#eq-survival-smallest}{\text{Equation~6}}\text{)} \\
> &= (1 - t)^3
> && \text{(multiply)}
> \end{aligned}
> \tag{8}$$
>
> At $t = 0.2$ the value is $0.512$, as in [Solution 2](#sol-none-arrived). At $t = 0.25$ it is about $0.422$. So the first friend arrives within a quarter of an hour with [probability](probability-basics.llms.md#def-probability) about $0.578$. One friend alone does so with probability only $0.25$. [Figure 2](#fig-survival-smallest) shows both survival functions, with that of the last friend from [Example 1](#exm-cdf-largest).
>
> > **NOTE:**
> >
> > Show code
> >
> > ``` downlit
> > arrival_order <- c("Last of three", "One friend", "First of three")
> >
> > arrivals <-
> >   tibble::tibble(time = 0:100 / 100) |>
> >   dplyr::mutate(
> >     `First of three` = (1 - time)^3,
> >     `One friend` = 1 - time,
> >     `Last of three` = 1 - time^3
> >   ) |>
> >   tidyr::pivot_longer(
> >     cols = !time,
> >     names_to = "Arrival",
> >     values_to = "survival"
> >   ) |>
> >   dplyr::mutate(
> >     Arrival = factor(
> >       Arrival,
> >       levels = arrival_order
> >     )
> >   )
> >
> > time_label <- "Time (hours)"
> > survival_label <- "Probability of a later arrival"
> >
> > arrivals_plot <-
> >   arrivals |>
> >   ggplot2::ggplot() +
> >   ggplot2::aes(
> >     x = time,
> >     y = survival,
> >     color = Arrival,
> >     linetype = Arrival
> >   ) +
> >   ggplot2::geom_line() +
> >   ggplot2::labs(
> >     x = time_label,
> >     y = survival_label
> >   ) +
> >   ggplot2::theme(legend.position = "bottom")
> >
> > print(arrivals_plot)
> > ```
> >
> > [![Three falling curves from 1 at 0 hours to 0 at 1 hour. The curve for the first friend falls fastest at the start and levels off near 1 hour. The curve for one friend is straight. The curve for the last friend stays near 1 at the start and falls steeply near 1 hour.](largest-smallest_files/figure-html/unnamed-chunk-2-1.png)](largest-smallest_files/figure-html/unnamed-chunk-2-1.png "Figure 2: Survival functions of the first arrival, of the arrival of one given friend, and of the last arrival.")
> >
> > Figure 2: [Survival functions](survival-hazard.llms.md#def-surv-fn) of the first arrival, of the arrival of one given friend, and of the last arrival.

# 3 Exponential times

> **NOTE:**
>
> **Exercise 3 (Two machines that both still work)** Machine A runs until it fails, and the time to its failure has the [exponential distribution with rate](random-variables.llms.md#def-exponential) $1$ per year. The time to the failure of machine B has the exponential distribution with rate $2$ per year. The two times are [independent](independence.llms.md#def-indpt).
>
> What is the [probability](probability-basics.llms.md#def-probability) that both machines still work after half a year?

> **NOTE:**
>
> *Solution 3*.
>
> Let $T_A$ and $T_B$ be the two failure times in years. For $t \ge 0$, [Example: Survival function of an exponential distribution](survival-hazard.llms.md#exm-exp-survfn) shows that a time with the [exponential distribution with rate](random-variables.llms.md#def-exponential) ${\lambda}$ is greater than $t$ with [probability](probability-basics.llms.md#def-probability) $\text{e}^{-{\lambda}t}$. Both machines still work after half a year [exactly when](https://morrison-lab.github.io/mcs/chapters/propositional-logic.html#def-iff) both times are greater than $\tfrac{1}{2}$:
>
> $$\begin{aligned}
> &{\Pr\mathopen{}\left(T_A > \tfrac{1}{2}, \ T_B > \tfrac{1}{2}\right)\mathclose{}} \\
> &= {\Pr\mathopen{}\left(T_A > \tfrac{1}{2}\right)\mathclose{}} \cdot{\Pr\mathopen{}\left(T_B > \tfrac{1}{2}\right)\mathclose{}}
> && \text{(independence)} \\
> &= \text{e}^{-1 \cdot\frac{1}{2}} \cdot\text{e}^{-2 \cdot\frac{1}{2}}
> && \text{(}\href{survival-hazard.html#exm-exp-survfn}{\text{Example on another page}}\text{)} \\
> &= \text{e}^{-\frac{3}{2}}
> && \text{(add the exponents)} \\
> &\approx 0.223
> && \text{(round)}
> \end{aligned}
> \tag{9}$$
>
> The probability is about $0.223$.

> **NOTE:**
>
> **Theorem 3 (The smallest of independent exponential variables is exponential)**
>
> Let $T_1, \ldots, T_n$ be [independent](independence.llms.md#def-indpt) [random variables](random-variables.llms.md#def-random-variable), where $T_i$ has the [exponential distribution with rate](random-variables.llms.md#def-exponential) ${\lambda}_i$. Let $L$ be the [smallest](https://morrison-lab.github.io/mds/algebra-basics.html#def-minimum) of them. Then $L$ has the [exponential distribution](random-variables.llms.md#def-exponential) too, and its [rate](distributions.llms.md#def-event-rate) is the [sum](https://morrison-lab.github.io/mds/algebra-sums.html#def-summation) of the $n$ rates [\[1\]](#ref-wikipedia_exponential_distribution). For $t \ge 0$:
>
> $${\Pr\mathopen{}\left(L > t\right)\mathclose{}} = \text{e}^{-\mathopen{}\left(\sum_{i=1}^n{{\lambda}_i}\right)\mathclose{} t}
> \tag{10}$$

> **NOTE:**
>
> *Proof*. For $t \ge 0$:
>
> $$\begin{aligned}
> {\Pr\mathopen{}\left(L > t\right)\mathclose{}}
> &= \prod_{i=1}^n{{\Pr\mathopen{}\left(T_i > t\right)\mathclose{}}}
> && \text{(}\href{#thm-survival-smallest}{\text{Theorem~2}}\text{)} \\
> &= \prod_{i=1}^n{\text{e}^{-{\lambda}_i t}}
> && \text{(}\href{survival-hazard.html#exm-exp-survfn}{\text{Example on another page}}\text{)} \\
> &= \text{e}^{-\sum_{i=1}^n{{\lambda}_i t}}
> && \text{(add the exponents)} \\
> &= \text{e}^{-\mathopen{}\left(\sum_{i=1}^n{{\lambda}_i}\right)\mathclose{} t}
> && \text{(factor out } t \text{)}
> \end{aligned}
> \tag{11}$$
>
> Let $E$ be a variable that has the [exponential distribution with rate](random-variables.llms.md#def-exponential) $\sum_{i=1}^n{{\lambda}_i}$. [Example: Survival function of an exponential distribution](survival-hazard.llms.md#exm-exp-survfn) shows that ${\Pr\mathopen{}\left(E > t\right)\mathclose{}}$ has the same value as ${\Pr\mathopen{}\left(L > t\right)\mathclose{}}$. For $t < 0$, both $L$ and $E$ are greater than $t$ with [probability](probability-basics.llms.md#def-probability) $1$. So $L$ and $E$ have the same [survival function](survival-hazard.llms.md#def-surv-fn). By [Theorem: The survival function is one minus the CDF](survival-hazard.llms.md#thm-survival-expressions-1) the two have the same [CDF](cumulative-distributions.llms.md#def-cdf), and by [Theorem: The CDF determines the distribution](cumulative-distributions.llms.md#thm-cdf-characterizes) the same [distribution](random-variables.llms.md#def-distribution).

> **NOTE:**
>
> **Example 3 (The first failure of two machines comes after four months on average)**
>
> Let $L$ be the time of the first failure among the two machines of [Exercise 3](#exr-two-machines). The [rates](distributions.llms.md#def-event-rate) are $1$ and $2$ per year, so [Theorem 3](#thm-smallest-exponential) gives $L$ the [exponential distribution with rate](random-variables.llms.md#def-exponential) $3$ per year:
>
> $${\Pr\mathopen{}\left(L > t\right)\mathclose{}} = \text{e}^{-3 t}, \qquad t \ge 0
> \tag{12}$$
>
> At $t = \tfrac{1}{2}$ the value is $\text{e}^{-\frac{3}{2}}$, as in [Solution 3](#sol-two-machines). [Corollary: The gamma distribution with shape 1 is the exponential](distributions.llms.md#cor-gamma-exponential) and [Corollary: Mean of the gamma distribution](distributions.llms.md#cor-gamma-mean) give the [mean](expectation.llms.md#def-expectation) of $L$, which is $\tfrac{1}{3}$ of a year, or four months. Machine B alone runs for half a year on average. [Figure 3](#fig-smallest-exponential) compares the [density of](random-variables.llms.md#def-pdf) $L$ with simulated machines. The bin width is 0.05 years because wider bins hide the steep fall at the start.
>
> > **NOTE:**
> >
> > Show code
> >
> > ``` downlit
> > set.seed(1)
> > n_pairs <- 10000
> >
> > a_failure <-
> >   stats::rexp(
> >     n_pairs,
> >     rate = 1
> >   )
> > b_failure <-
> >   stats::rexp(
> >     n_pairs,
> >     rate = 2
> >   )
> > first_failure <-
> >   pmin(
> >     a_failure,
> >     b_failure
> >   )
> > pairs <- tibble::tibble(first_failure)
> >
> > failure_curve <-
> >   tibble::tibble(time = 0:200 / 100) |>
> >   dplyr::mutate(
> >     density = stats::dexp(
> >       time,
> >       rate = 3
> >     )
> >   )
> >
> > failure_limits <- c(0, 2)
> > failure_label <- "Time of the first failure (years)"
> > density_label <- "Density"
> >
> > pairs_plot <-
> >   pairs |>
> >   ggplot2::ggplot() +
> >   ggplot2::geom_histogram(
> >     mapping = ggplot2::aes(
> >       x = first_failure,
> >       y = ggplot2::after_stat(density)
> >     ),
> >     binwidth = 0.05,
> >     boundary = 0,
> >     fill = "grey75",
> >     colour = "white"
> >   ) +
> >   ggplot2::geom_line(
> >     data = failure_curve,
> >     mapping = ggplot2::aes(
> >       x = time,
> >       y = density
> >     )
> >   ) +
> >   ggplot2::coord_cartesian(xlim = failure_limits) +
> >   ggplot2::labs(
> >     x = failure_label,
> >     y = density_label
> >   )
> >
> > print(pairs_plot)
> > ```
> >
> > [![A histogram of the time of the first failure from 0 to 2 years. The bars start near a height of 3 and fall fast, to almost 0 after 1.5 years. A curve over the bars follows their tops.](largest-smallest_files/figure-html/unnamed-chunk-3-1.png)](largest-smallest_files/figure-html/unnamed-chunk-3-1.png "Figure 3: Histogram of the first failure of the two machines in 10,000 simulations. The curve is the density of L.")
> >
> > Figure 3: Histogram of the first failure of the two machines in 10,000 simulations. The curve is the [density of](random-variables.llms.md#def-pdf) $L$.
>
> The horizontal axis stops at 2 years, because few first failures come later.

> **NOTE:**
>
> **Exercise 4 (Machine A fails before machine B)** Take the two machines of [Exercise 3](#exr-two-machines), with [exponential](random-variables.llms.md#def-exponential) failure times and [rates](distributions.llms.md#def-event-rate) $1$ and $2$ per year.
>
> What is the [probability](probability-basics.llms.md#def-probability) that machine A fails before machine B?

> **NOTE:**
>
> *Solution 4*.
>
> Let $T_A$ and $T_B$ be the two failure times in years. [Theorem: Independence with densities: the joint density factors](independence.llms.md#thm-indpt-density) shows that the product of their [densities](random-variables.llms.md#def-pdf) is a [joint density](joint-conditional.llms.md#def-joint-pdf). Both densities are $0$ at negative numbers. Machine A fails first [exactly when](https://morrison-lab.github.io/mcs/chapters/propositional-logic.html#def-iff) the value $s$ of $T_A$ is below the value $t$ of $T_B$:
>
> $$\begin{aligned}
> &{\Pr\mathopen{}\left(T_A < T_B\right)\mathclose{}} \\
> &= \int_0^{\infty} \int_s^{\infty} \text{e}^{-s} \cdot 2 \text{e}^{-2 t} \, dt \, ds
> && \text{(joint density)} \\
> &= \int_0^{\infty} \text{e}^{-s} \int_s^{\infty} 2 \text{e}^{-2 t} \, dt \, ds
> && \text{(constant in } t \text{)} \\
> &= \int_0^{\infty} \text{e}^{-s} \, \text{e}^{-2 s} \, ds
> && \text{(}\href{survival-hazard.html#exm-exp-survfn}{\text{Example on another page}}\text{)} \\
> &= \int_0^{\infty} \text{e}^{-3 s} \, ds
> && \text{(add the exponents)} \\
> &= \tfrac{1}{3}
> && \text{(integrate)}
> \end{aligned}
> \tag{13}$$
>
> The [probability](probability-basics.llms.md#def-probability) is $\tfrac{1}{3}$.

> **NOTE:**
>
> **Theorem 4 (An exponential time comes first with probability equal to its share of the two rates)**
>
> Let $T_1$ and $T_2$ be [independent](independence.llms.md#def-indpt) [random variables](random-variables.llms.md#def-random-variable) that have the [exponential distributions with rates](random-variables.llms.md#def-exponential) ${\lambda}_1$ and ${\lambda}_2$. The [probability](probability-basics.llms.md#def-probability) ${\Pr\mathopen{}\left(T_1 < T_2\right)\mathclose{}}$ that $T_1$ comes first is ${\lambda}_1$ divided by the [sum](https://morrison-lab.github.io/mds/algebra-sums.html#def-summation) of the two [rates](distributions.llms.md#def-event-rate) [\[1\]](#ref-wikipedia_exponential_distribution):
>
> $${\Pr\mathopen{}\left(T_1 < T_2\right)\mathclose{}} = \frac{{\lambda}_1}{{\lambda}_1 + {\lambda}_2}
> \tag{14}$$

> **NOTE:**
>
> *Proof*. [Theorem: Independence with densities: the joint density factors](independence.llms.md#thm-indpt-density) shows that the product of the two [densities](random-variables.llms.md#def-pdf) is a [joint density](joint-conditional.llms.md#def-joint-pdf) of $T_1$ and $T_2$. Both densities are $0$ at negative numbers, so the [integrals](https://morrison-lab.github.io/mds/measures-integrals.html#def-integral) start at $0$ or above. $T_1$ comes first [exactly when](https://morrison-lab.github.io/mcs/chapters/propositional-logic.html#def-iff) the value $s$ of $T_1$ is below the value $t$ of $T_2$:
>
> $$\begin{aligned}
> &{\Pr\mathopen{}\left(T_1 < T_2\right)\mathclose{}} \\
> &= \int_0^{\infty} \int_s^{\infty} {\lambda}_1 \text{e}^{-{\lambda}_1 s} \, {\lambda}_2 \text{e}^{-{\lambda}_2 t} \, dt \, ds
> && \text{(joint density)} \\
> &= \int_0^{\infty} {\lambda}_1 \text{e}^{-{\lambda}_1 s} \int_s^{\infty} {\lambda}_2 \text{e}^{-{\lambda}_2 t} \, dt \, ds
> && \text{(constant in } t \text{)} \\
> &= \int_0^{\infty} {\lambda}_1 \text{e}^{-{\lambda}_1 s} \, \text{e}^{-{\lambda}_2 s} \, ds
> && \text{(}\href{survival-hazard.html#exm-exp-survfn}{\text{Example on another page}}\text{)} \\
> &= \int_0^{\infty} {\lambda}_1 \text{e}^{-({\lambda}_1 + {\lambda}_2) s} \, ds
> && \text{(add the exponents)} \\
> &= \frac{{\lambda}_1}{{\lambda}_1 + {\lambda}_2} \int_0^{\infty} ({\lambda}_1 + {\lambda}_2) \, \text{e}^{-({\lambda}_1 + {\lambda}_2) s} \, ds
> && \text{(multiply and divide)} \\
> &= \frac{{\lambda}_1}{{\lambda}_1 + {\lambda}_2}
> && \text{(density integrates to 1)}
> \end{aligned}
> \tag{15}$$
>
> The last [integrand](https://morrison-lab.github.io/mds/calculus-integration.html#def-integrand) is the [exponential density with rate](random-variables.llms.md#def-exponential) ${\lambda}_1 + {\lambda}_2$, so its [integral](https://morrison-lab.github.io/mds/measures-integrals.html#def-integral) is $1$.

> **NOTE:**
>
> **Example 4 (The friend who writes more often is more likely to write first)**
>
> Ana and Ben each send you messages. The time until the next message from Ana has the [exponential distribution with rate](random-variables.llms.md#def-exponential) $3$ per hour, and the time until the next message from Ben has the exponential distribution with rate $5$ per hour. Let $T_A$ and $T_B$ be these two times, which are [independent](independence.llms.md#def-indpt). [Theorem 4](#thm-first-exponential) gives the [probability](probability-basics.llms.md#def-probability) that Ana writes first:
>
> $$\begin{aligned}
> {\Pr\mathopen{}\left(T_A < T_B\right)\mathclose{}}
> &= \frac{3}{3 + 5}
> && \text{(}\href{#eq-first-exponential}{\text{Equation~14}}\text{)} \\
> &= \frac{3}{8}
> && \text{(add)}
> \end{aligned}
> \tag{16}$$
>
> With the two friends swapped, [Theorem 4](#thm-first-exponential) gives Ben the probability $\tfrac{5}{8}$. The two probabilities add up to $1$, so the two messages come at the same time with probability $0$.

# References

\[1\]

Wikipedia contributors, “Exponential distribution — Wikipedia, the free encyclopedia.” 2026. Available: <https://en.wikipedia.org/wiki/Exponential_distribution>

Back to top
