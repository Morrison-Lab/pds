# The delta method

Code

- [Show All Code](javascript:void(0))

- [Hide All Code](javascript:void(0))

- 

  ------------------------------------------------------------------------

- [View Source](javascript:void(0))

Published

Last modified: 2027-01-01 20:38:43 (PST)

The [central limit theorem](limit-theorems.llms.md#thm-clt) describes the error of a [sample mean](https://morrison-lab.github.io/lads/linear-algebra-vectors.html#def-mean). The delta method describes the error of a [function](https://morrison-lab.github.io/mcs/chapters/functions.html#def-function) of that mean, such as the [log-odds](probability-basics.llms.md#def-log-odds) of an estimated [probability](probability-basics.llms.md#def-probability).

The first two sections ask a simpler question: what value does such a function settle at?

# 1 A continuous function of an estimate

> **NOTE:**
>
> **Exercise 1 (Bounding the error of the estimated entropy of a fair coin)**
>
> The [entropy](entropy.llms.md#def-entropy) of a coin toss, with [natural logarithms](https://morrison-lab.github.io/mds/algebra-exponentials.html#def-natural-log), depends only on the [probability](probability-basics.llms.md#def-probability) of heads. For a probability in $[0.4, 0.6]$, the entropy is at least $0.673$. It is at most $\log 2 \approx 0.693$, the entropy of a fair coin.
>
> Toss a fair coin $1000$ times, [independently](independence.llms.md#def-indpt), and let ${{\bar{X}}_{n}}$ with $n = 1000$ be the share of heads. The estimated entropy is the entropy of a coin whose probability of heads is ${{\bar{X}}_{n}}$. It is a plug-in estimate: it puts the share in the sample in place of the probability.
>
> Use [Chebyshev’s inequality](limit-theorems.llms.md#thm-chebyshev-sample-mean) to show that the estimated entropy is $0.021$ or more away from $\log 2$ with probability at most $0.025$.

> **NOTE:**
>
> *Solution 1*.
>
> If the share of heads ${{\bar{X}}_{n}}$ is in $[0.4, 0.6]$, then the estimated [entropy](entropy.llms.md#def-entropy) is less than $0.021$ away from $\log 2$. So an error of $0.021$ or more needs a share outside that [interval](https://morrison-lab.github.io/mcs/chapters/subsets.html#def-interval). One toss has a [Bernoulli distribution](random-variables.llms.md#def-bernoulli) with [variance](variance-covariance.llms.md#def-variance) $\tfrac{1}{2} \cdot\tfrac{1}{2} = \tfrac{1}{4}$. A share outside the interval is at least $\tfrac{1}{10}$ away from $\tfrac{1}{2}$, so [Theorem: An event has at least the probability of every event inside it](probability-basics.llms.md#thm-prob-monotone) gives:
>
> $$\begin{aligned}
> {\Pr\mathopen{}\left({{\bar{X}}_{n}} \notin [0.4, 0.6]\right)\mathclose{}}
> &\le {\Pr\mathopen{}\left(\mathopen{}\left|{{\bar{X}}_{n}} - \tfrac{1}{2}\right|\mathclose{} \ge \tfrac{1}{10}\right)\mathclose{}}
> && \text{(larger event)} \\
> &\le \frac{1/4}{1000 \cdot(1/10)^2}
> && \text{(Chebyshev's inequality)} \\
> &= 0.025
> && \text{(divide)}
> \end{aligned}
> \tag{1}$$
>
> The [probability](probability-basics.llms.md#def-probability) of an entropy error of $0.021$ or more is no larger, again by [Theorem: An event has at least the probability of every event inside it](probability-basics.llms.md#thm-prob-monotone).

> **NOTE:**
>
> **Theorem 1 (Continuous mapping theorem: a continuous function keeps convergence in probability to a constant)**
>
> Let the [random variables](random-variables.llms.md#def-random-variable) $X_1, X_2, \ldots$ [converge in probability](limit-theorems.llms.md#def-convergence-in-probability) to a constant $\theta$. Let $g$ be a [function](https://morrison-lab.github.io/mcs/chapters/functions.html#def-function) from the [real numbers](https://morrison-lab.github.io/mcs/chapters/sets.html#def-real-numbers) to the real numbers that is [continuous at](https://morrison-lab.github.io/mds/calculus-integration.html#def-continuous) $\theta$. Then $g(X_1), g(X_2), \ldots$ converge in probability to $g(\theta)$ [\[1, Theorem 25.7, Corollary 2\]](#ref-billingsley1995probability) [\[2\]](#ref-wikipedia_continuous_mapping_theorem):
>
> $$g(X_n) \overset{\scriptstyle p}{\longrightarrow}g(\theta)
> \tag{2}$$

> **NOTE:**
>
> *Proof*. Take any $\varepsilon> 0$. Because $g$ is [continuous at](https://morrison-lab.github.io/mds/calculus-integration.html#def-continuous) $\theta$, there is a number $\delta > 0$ with:
>
> $$g(t) \in (g(\theta) - \varepsilon, g(\theta) + \varepsilon)
> \quad \text{for every } t \in (\theta- \delta, \theta+ \delta)
> \tag{3}$$
>
> If $g(X_n)$ is at least $\varepsilon$ away from $g(\theta)$, then $X_n$ is outside the [interval](https://morrison-lab.github.io/mcs/chapters/subsets.html#def-interval) $(\theta- \delta, \theta+ \delta)$. It is then at least $\delta$ away from $\theta$, so [Theorem: An event has at least the probability of every event inside it](probability-basics.llms.md#thm-prob-monotone) gives:
>
> $$\begin{aligned}
> {\Pr\mathopen{}\left(\mathopen{}\left|g(X_n) - g(\theta)\right|\mathclose{} \ge \varepsilon\right)\mathclose{}}
> &\le {\Pr\mathopen{}\left(\mathopen{}\left|X_n - \theta\right|\mathclose{} \ge \delta\right)\mathclose{}}
> && \text{(larger event)} \\
> &\to 0
> && \text{(convergence in probability)}
> \end{aligned}
> \tag{4}$$

> **NOTE:**
>
> **Example 1 (The estimated entropy of a coin converges in probability to its entropy)**
>
> A coin lands heads with [probability](probability-basics.llms.md#def-probability) $\pi\in (0, 1)$. Toss it again and again, [independently](independence.llms.md#def-indpt). The share of heads ${{\bar{X}}_{n}}$ among the first $n$ tosses [converges in probability](limit-theorems.llms.md#def-convergence-in-probability) to $\pi$, as [Theorem: Weak law of large numbers](limit-theorems.llms.md#thm-wlln) says.
>
> Let $g(t)$ be the [entropy](entropy.llms.md#def-entropy) of a toss of a coin that lands heads with probability $t$, for $t \in (0, 1)$. Let $g(t) \stackrel{\text{def}}{=}0$ if $t$ is any other [real number](https://morrison-lab.github.io/mcs/chapters/sets.html#def-real-numbers). This [function](https://morrison-lab.github.io/mcs/chapters/functions.html#def-function) is [continuous at](https://morrison-lab.github.io/mds/calculus-integration.html#def-continuous) $\pi$, so the [continuous mapping theorem](#thm-continuous-mapping) gives:
>
> $$g({{\bar{X}}_{n}}) \overset{\scriptstyle p}{\longrightarrow}g(\pi)
> \tag{5}$$
>
> The entropy estimated from $n$ tosses converges in probability to the entropy of the coin.
>
> [Figure 1](#fig-continuous-mapping) shows why, for $\pi= 0.3$. A share of heads in $[0.2, 0.4]$ gives an estimated entropy in $[0.500, 0.674]$. A narrower band of shares gives a narrower band of entropies.
>
> > **NOTE:**
> >
> > Show code
> >
> > ``` downlit
> > toss_entropy <-
> >   tibble::tibble(heads = seq_len(999) / 1000) |>
> >   dplyr::mutate(entropy = -heads * log(heads) - (1 - heads) * log(1 - heads))
> >
> > band_ends <-
> >   toss_entropy |>
> >   dplyr::filter(
> >     dplyr::near(heads, 0.2) | dplyr::near(heads, 0.4)
> >   )
> > true_coin <- dplyr::filter(toss_entropy, dplyr::near(heads, 0.3))
> >
> > heads_label <- "Probability or share of heads"
> > toss_label <- "Entropy"
> > low <- min(band_ends$entropy)
> > high <- max(band_ends$entropy)
> > band_color <- "skyblue3"
> >
> > mapping_plot <-
> >   toss_entropy |>
> >   ggplot2::ggplot() +
> >   ggplot2::aes(
> >     x = heads,
> >     y = entropy
> >   ) +
> >   ggplot2::annotate(
> >     "rect",
> >     xmin = 0.2,
> >     xmax = 0.4,
> >     ymin = 0,
> >     ymax = high,
> >     fill = band_color,
> >     alpha = 0.3
> >   ) +
> >   ggplot2::annotate(
> >     "rect",
> >     xmin = 0,
> >     xmax = 0.4,
> >     ymin = low,
> >     ymax = high,
> >     fill = band_color,
> >     alpha = 0.3
> >   ) +
> >   ggplot2::geom_line() +
> >   ggplot2::geom_point(
> >     data = true_coin,
> >     size = 2
> >   ) +
> >   ggplot2::labs(
> >     x = heads_label,
> >     y = toss_label
> >   )
> >
> > print(mapping_plot)
> > ```
> >
> > [![An arch shows the entropy of a coin against the probability of heads. It is 0 at both ends and about 0.69 at 0.5. A vertical band covers the probabilities from 0.2 to 0.4. Where it meets the arch, a horizontal band runs left to the axis and covers the entropies from 0.50 to 0.67. A dot on the arch at 0.3 is inside both bands.](delta-method_files/figure-html/unnamed-chunk-1-1.png)](delta-method_files/figure-html/unnamed-chunk-1-1.png "Figure 1: Entropy of a coin toss. The dot is a coin with probability 0.3 of heads. The bands show the shares of heads within 0.1 of 0.3 and the entropies that they give.")
> >
> > Figure 1: [Entropy](entropy.llms.md#def-entropy) of a coin toss. The dot is a coin with [probability](probability-basics.llms.md#def-probability) $0.3$ of heads. The bands show the shares of heads within $0.1$ of $0.3$ and the entropies that they give.

> **NOTE:**
>
> **Example 2 (A function with a jump can break the convergence)**
>
> Let $g(t)$ be $1$ if $t > \tfrac{1}{2}$ and $0$ otherwise. This [function](https://morrison-lab.github.io/mcs/chapters/functions.html#def-function) is [not continuous](https://morrison-lab.github.io/mds/calculus-integration.html#def-discontinuous) at $\tfrac{1}{2}$.
>
> Toss a fair coin $n$ times, [independently](independence.llms.md#def-indpt), and let ${{\bar{X}}_{n}}$ be the share of heads. Then $g({{\bar{X}}_{n}})$ is $1$ if heads win the majority. The share [converges in probability](limit-theorems.llms.md#def-convergence-in-probability) to $\tfrac{1}{2}$, as [Theorem: Weak law of large numbers](limit-theorems.llms.md#thm-wlln) says. The value of $g$ there is $0$.
>
> Suppose that $n$ is [odd](https://morrison-lab.github.io/mcs/chapters/sets.html#def-odd), so that there is no tie. The coin is fair, so heads and tails win with the same [probability](probability-basics.llms.md#def-probability):
>
> $$\begin{aligned}
> {\Pr\mathopen{}\left(\mathopen{}\left|g({{\bar{X}}_{n}}) - g(\tfrac{1}{2})\right|\mathclose{} \ge 1\right)\mathclose{}}
> &= {\Pr\mathopen{}\left({{\bar{X}}_{n}} > \tfrac{1}{2}\right)\mathclose{}}
> && \text{(definition of } g \text{)} \\
> &= \tfrac{1}{2}
> && \text{(fair coin, no tie)}
> \end{aligned}
> \tag{6}$$
>
> This probability does not approach $0$ as $n$ grows, so $g({{\bar{X}}_{n}})$ does not [converge in probability](limit-theorems.llms.md#def-convergence-in-probability) to $g(\tfrac{1}{2})$.

# 2 Sums of estimates

> **NOTE:**
>
> **Exercise 2 (Two estimates that are rarely far off)**
>
> Each of two estimates is $\tfrac{1}{2}$ or more away from its target with [probability](probability-basics.llms.md#def-probability) at most $\tfrac{1}{100}$.
>
> Show that the [sum](https://morrison-lab.github.io/mds/algebra-sums.html#def-summation) of the two estimates is $1$ or more away from the sum of the two targets with probability at most $\tfrac{2}{100}$.

> **NOTE:**
>
> *Solution 2*. If both estimates are less than $\tfrac{1}{2}$ away from their targets, then their [sum](https://morrison-lab.github.io/mds/algebra-sums.html#def-summation) is less than $1$ away from the sum of the targets. So a sum that is $1$ or more away needs at least one estimate that is $\tfrac{1}{2}$ or more away. The [addition rule](probability-basics.llms.md#thm-prob-union) adds the [probabilities](probability-basics.llms.md#def-probability) of the two large errors and subtracts the probability of both. Without the subtraction the number can only be larger, so the probability of at least one such estimate is at most $\tfrac{1}{100} + \tfrac{1}{100} = \tfrac{2}{100}$. The probability that the sum is $1$ or more away is no larger, as [Theorem: An event has at least the probability of every event inside it](probability-basics.llms.md#thm-prob-monotone) says.

> **NOTE:**
>
> **Theorem 2 (A sum of convergent sequences converges in probability to the sum of their limits)**
>
> Let $k$ be a [positive integer](https://morrison-lab.github.io/mcs/chapters/sets.html#def-positive-integer), and let $\theta_1, \ldots, \theta_k$ be [constants](https://morrison-lab.github.io/mcs/chapters/functions.html#def-constant). For each $j \in {\mathopen{}\left\{1, \ldots, k\right\}\mathclose{}}$, let the [random variables](random-variables.llms.md#def-random-variable) $X_{1,j}, X_{2,j}, \ldots$ [converge in probability](limit-theorems.llms.md#def-convergence-in-probability) to $\theta_j$. For each $n$, let $X_{n,1}, \ldots, X_{n,k}$ come from the same [random experiment](probability-basics.llms.md#def-random-experiment). Then the [sums](https://morrison-lab.github.io/mds/algebra-sums.html#def-summation) over $j$ converge in probability to the sum of the $\theta_j$ [\[1, Problem 20.20\]](#ref-billingsley1995probability):
>
> $$\sum_{j=1}^{k} X_{n,j} \overset{\scriptstyle p}{\longrightarrow}\sum_{j=1}^{k} \theta_j
> \tag{7}$$

> **NOTE:**
>
> *Proof*. Take any $\varepsilon> 0$. If each $X_{n,j}$ is less than $\tfrac{\varepsilon}{k}$ away from $\theta_j$, then the $k$ errors add up to less than $\varepsilon$ in [absolute value](https://morrison-lab.github.io/mds/algebra-basics.html#def-absolute-value). So if the two [sums](https://morrison-lab.github.io/mds/algebra-sums.html#def-summation) are at least $\varepsilon$ apart, then at least one $X_{n,j}$ is at least $\tfrac{\varepsilon}{k}$ away from $\theta_j$.
>
> The [union bound](almost-sure-convergence.llms.md#thm-countable-union-bound) takes a [sequence](https://morrison-lab.github.io/mcs/chapters/functions.html#def-sequence) of [events](probability-basics.llms.md#def-event), so let every event after number $k$ be impossible. With [Theorem: An event has at least the probability of every event inside it](probability-basics.llms.md#thm-prob-monotone), the union bound gives:
>
> $$\begin{aligned}
> &{\Pr\mathopen{}\left(\mathopen{}\left|\sum_{j=1}^{k} X_{n,j} - \sum_{j=1}^{k} \theta_j\right|\mathclose{} \ge \varepsilon\right)\mathclose{}} \\
> &\le \sum_{j=1}^{k} {\Pr\mathopen{}\left(\mathopen{}\left|X_{n,j} - \theta_j\right|\mathclose{} \ge \tfrac{\varepsilon}{k}\right)\mathclose{}}
> && \text{(union bound)} \\
> &\to 0
> && \text{(each of the } k \text{ terms goes to } 0 \text{)}
> \end{aligned}
> \tag{8}$$

> **NOTE:**
>
> **Example 3 (The variance estimated from a sample converges in probability to the variance)**
>
> Draw cars [at random](probability-basics.llms.md#def-random-choice), with replacement, from the Auto data of [Example: The average fuel economy of many randomly drawn cars settles near the population mean](limit-theorems.llms.md#exm-wlln-auto), and let $X_i$ be the fuel economy of car $i$. The draws are [IID](independence.llms.md#def-iid). Let $\mu$ be their [mean](expectation.llms.md#def-expectation) and $\sigma^2$ their [variance](variance-covariance.llms.md#def-variance). The variance is ${\mathbb{E}\mathopen{}\left[X_1^2\right]\mathclose{}} - \mu^2$, as [Theorem: Simplified expression for variance](variance-covariance.llms.md#thm-variance) says. The plug-in estimate of $\sigma^2$ puts an [average](https://morrison-lab.github.io/lads/linear-algebra-vectors.html#def-mean) over the draws in place of each of the two [expectations](expectation.llms.md#def-expectation):
>
> $$\frac{1}{n}\sum_{i=1}^nX_i^2 - {\mathopen{}\left({{\bar{X}}_{n}}\right)\mathclose{}}^{2}
> \tag{9}$$
>
> The data hold $392$ cars, and their fuel economies are not all equal. So $X_i$ and $X_i^2$ each have a [variance](variance-covariance.llms.md#def-variance) in $(0, \infty)$. Each of the two terms of the estimate [converges in probability](limit-theorems.llms.md#def-convergence-in-probability):
>
> - The [squares](https://morrison-lab.github.io/mds/algebra-basics.html#def-square) $X_i^2$ are IID too, so their average converges in probability to ${\mathbb{E}\mathopen{}\left[X_1^2\right]\mathclose{}}$, as [Theorem: Weak law of large numbers](limit-theorems.llms.md#thm-wlln) says.
> - The average ${{\bar{X}}_{n}}$ converges in probability to $\mu$, again by [Theorem: Weak law of large numbers](limit-theorems.llms.md#thm-wlln). Let $g(t) \stackrel{\text{def}}{=}-t^2$. This [function](https://morrison-lab.github.io/mcs/chapters/functions.html#def-function) is [continuous](https://morrison-lab.github.io/mds/calculus-integration.html#def-continuous), so $-{\mathopen{}\left({{\bar{X}}_{n}}\right)\mathclose{}}^{2}$ converges in probability to $-\mu^2$, as [Theorem 1](#thm-continuous-mapping) says.
>
> [Theorem 2](#thm-sum-in-probability) shows that the estimate converges in probability to ${\mathbb{E}\mathopen{}\left[X_1^2\right]\mathclose{}} - \mu^2$, which is $\sigma^2$.

> **NOTE:**
>
> **Theorem 3 (The estimated entropy of a variable with finitely many values converges in probability to its entropy)**
>
> Let $X$ be a [discrete random variable](random-variables.llms.md#def-discrete-rv) with $k$ possible values $x_1, \ldots, x_k$. Let $\pi_j \stackrel{\text{def}}{=}{\Pr\mathopen{}\left(X= x_j\right)\mathclose{}}$ be positive [for every](https://morrison-lab.github.io/mcs/chapters/predicates-quantifiers.html#def-universal-quantifier) $j$. Let $X_1, X_2, \ldots$ be [IID](independence.llms.md#def-iid) with the [distribution](random-variables.llms.md#def-distribution) of $X$, and let $\hat{\pi}_{n,j}$ be the share of the variables $X_1, \ldots, X_n$ that equal $x_j$. Let $g$ be this [function](https://morrison-lab.github.io/mcs/chapters/functions.html#def-function) of a [real number](https://morrison-lab.github.io/mcs/chapters/sets.html#def-real-numbers):
>
> $$g(t) \stackrel{\text{def}}{=}
> \begin{cases}
> -t \log t & \text{if } t > 0 \\
> 0 & \text{if } t \le 0
> \end{cases}
> \tag{10}$$
>
> The plug-in estimate $\sum_{j=1}^{k} g(\hat{\pi}_{n,j})$ of the [entropy](entropy.llms.md#def-entropy) of $X$ puts the shares $\hat{\pi}_{n,j}$ in place of the [probabilities](probability-basics.llms.md#def-probability) $\pi_j$. This estimated entropy [converges in probability](limit-theorems.llms.md#def-convergence-in-probability) to the entropy:
>
> $$\sum_{j=1}^{k} g(\hat{\pi}_{n,j}) \overset{\scriptstyle p}{\longrightarrow}{\mathbb{H}\mathopen{}\left(X\right)\mathclose{}}
> \tag{11}$$

> **NOTE:**
>
> *Proof*. **One value.** If $k = 1$, then every draw equals $x_1$, so its share and its [probability](probability-basics.llms.md#def-probability) are both $1$. The estimate and the [entropy](entropy.llms.md#def-entropy) are both $0$.
>
> **Two or more values.** Every $\pi_j$ is then in $(0, 1)$.
>
> *Each share settles.* Fix $j$. Let the [indicator](https://morrison-lab.github.io/mds/indicator-functions.html#def-indicator-function) of draw $i$ be $1$ if $X_i = x_j$ and $0$ if not. These indicators are [IID](independence.llms.md#def-iid) with a [Bernoulli distribution](random-variables.llms.md#def-bernoulli) that has [mean](expectation.llms.md#def-expectation) $\pi_j$ and [variance](variance-covariance.llms.md#def-variance) $\pi_j (1 - \pi_j) > 0$. Their average is $\hat{\pi}_{n,j}$, so $\hat{\pi}_{n,j} \overset{\scriptstyle p}{\longrightarrow}\pi_j$, as [Theorem: Weak law of large numbers](limit-theorems.llms.md#thm-wlln) says.
>
> *Each term settles.* The [function](https://morrison-lab.github.io/mcs/chapters/functions.html#def-function) $g$ is [continuous at](https://morrison-lab.github.io/mds/calculus-integration.html#def-continuous) the positive number $\pi_j$, so $g(\hat{\pi}_{n,j}) \overset{\scriptstyle p}{\longrightarrow}g(\pi_j)$, as [Theorem 1](#thm-continuous-mapping) says.
>
> *The [sum](https://morrison-lab.github.io/mds/algebra-sums.html#def-summation) settles.* [Theorem 2](#thm-sum-in-probability) shows that the estimate [converges in probability](limit-theorems.llms.md#def-convergence-in-probability) to $\sum_{j=1}^{k} g(\pi_j)$. [Theorem: Entropy of a discrete random variable](entropy.llms.md#thm-entropy-discrete) shows that this sum is the entropy:
>
> $$\begin{aligned}
> \sum_{j=1}^{k} g(\pi_j)
> &= -\sum_{j=1}^{k} \pi_j \log \pi_j
> && \text{(definition of } g \text{)} \\
> &= {\mathbb{H}\mathopen{}\left(X\right)\mathclose{}}
> && \text{(entropy formula)}
> \end{aligned}
> \tag{12}$$

> **NOTE:**
>
> **Example 4 (The estimated entropy of the number of cylinders settles in five simulations)**
>
> Draw cars [at random](probability-basics.llms.md#def-random-choice), with replacement, from the Auto data of [Example: The average fuel economy of many randomly drawn cars settles near the population mean](limit-theorems.llms.md#exm-wlln-auto), and let $X$ be the number of cylinders of one draw. It has five possible values: $3$, $4$, $5$, $6$, and $8$. [Theorem 3](#thm-estimated-entropy-in-probability) says that the [entropy](entropy.llms.md#def-entropy) estimated from the first $n$ draws [converges in probability](limit-theorems.llms.md#def-convergence-in-probability) to ${\mathbb{H}\mathopen{}\left(X\right)\mathclose{}}$. [Figure 2](#fig-estimated-entropy-in-probability) draws $5000$ cars in each of five simulations.
>
> > **NOTE:**
> >
> > Show code
> >
> > ``` downlit
> > set.seed(883)
> > auto <- readr::read_csv(
> >   "data/auto.csv",
> >   show_col_types = FALSE
> > )
> > cylinder_shares <-
> >   auto |>
> >   dplyr::count(cylinders) |>
> >   dplyr::mutate(
> >     share = n / sum(n),
> >     term = -share * log(share)
> >   )
> > cylinder_entropy <- sum(cylinder_shares$term)
> > n_simulations <- 5
> > n_draws <- 5000
> > simulation_numbers <- seq_len(n_simulations)
> > draw_numbers <- seq_len(n_draws)
> >
> > entropy_paths <-
> >   tidyr::expand_grid(
> >     simulation = simulation_numbers,
> >     draws = draw_numbers
> >   ) |>
> >   dplyr::mutate(
> >     drawn = sample(
> >       auto$cylinders,
> >       size = dplyr::n(),
> >       replace = TRUE
> >     )
> >   ) |>
> >   tidyr::expand_grid(cylinders = cylinder_shares$cylinders) |>
> >   dplyr::mutate(
> >     share = cumsum(drawn == cylinders) / draws,
> >     term = dplyr::if_else(
> >       share > 0,
> >       -share * log(share),
> >       0
> >     ),
> >     .by = c("simulation", "cylinders")
> >   ) |>
> >   dplyr::summarize(
> >     entropy = sum(term),
> >     .by = c("simulation", "draws")
> >   ) |>
> >   dplyr::mutate(Simulation = factor(simulation)) |>
> >   dplyr::filter(draws >= 10)
> >
> > draws_label <- "Number of draws (n)"
> > estimate_label <- "Estimated entropy"
> >
> > entropy_plot <-
> >   entropy_paths |>
> >   ggplot2::ggplot() +
> >   ggplot2::aes(
> >     x = draws,
> >     y = entropy,
> >     color = Simulation
> >   ) +
> >   ggplot2::geom_line() +
> >   ggplot2::geom_hline(
> >     yintercept = cylinder_entropy,
> >     linetype = "dashed"
> >   ) +
> >   ggplot2::expand_limits(y = 0) +
> >   ggplot2::scale_x_log10() +
> >   ggplot2::theme(legend.position = "bottom") +
> >   ggplot2::labs(
> >     x = draws_label,
> >     y = estimate_label
> >   )
> >
> > print(entropy_plot)
> > ```
> >
> > [![Five paths of the estimated entropy against the number of draws from 10 to 5000, on a logarithmic axis. The paths are spread out at 10 draws. They come together along a dashed line at 1.11, and all are within 0.05 of it from 2000 draws on.](delta-method_files/figure-html/unnamed-chunk-3-1.png)](delta-method_files/figure-html/unnamed-chunk-3-1.png "Figure 2: Entropy of the number of cylinders, estimated from the first n draws in five simulations, with dashes at the entropy in the data.")
> >
> > Figure 2: [Entropy](entropy.llms.md#def-entropy) of the number of cylinders, estimated from the first $n$ draws in five simulations, with dashes at the entropy in the data.
>
> The entropy in the data is ${\mathbb{H}\mathopen{}\left(X\right)\mathclose{}} \approx$ 1.11, with [natural logarithms](https://morrison-lab.github.io/mds/algebra-exponentials.html#def-natural-log). From draw $2000$ on, no estimate in the figure is more than 0.022 away from it.

# 3 Small terms and factors

> **NOTE:**
>
> **Lemma 1 (A sum has the same limit in distribution when the added term converges in probability to zero)**
>
> Let the [random variables](random-variables.llms.md#def-random-variable) $X_1, X_2, \ldots$ [converge in distribution](limit-theorems.llms.md#def-convergence-in-distribution) to a [continuous random variable](random-variables.llms.md#def-continuous-rv) $X$. Let the random variables $R_1, R_2, \ldots$ [converge in probability](limit-theorems.llms.md#def-convergence-in-probability) to $0$, where $R_n$ comes from the same [random experiment](probability-basics.llms.md#def-random-experiment) as $X_n$. Then the [sums](https://morrison-lab.github.io/mds/algebra-sums.html#def-summation) converge in distribution to the same random variable $X$:
>
> $$X_n + R_n \overset{\scriptstyle d}{\longrightarrow}X
> \tag{13}$$

> **NOTE:**
>
> *Proof*. Each single value of the [continuous random variable](random-variables.llms.md#def-continuous-rv) $X$ has [probability](probability-basics.llms.md#def-probability) $0$, so the [CDF](cumulative-distributions.llms.md#def-cdf) of $X$ has no jump: it is a [continuous function](https://morrison-lab.github.io/mds/calculus-integration.html#def-continuous). Therefore the CDF of $X_n$ approaches the CDF of $X$ at every number.
>
> Take any [real number](https://morrison-lab.github.io/mcs/chapters/sets.html#def-real-numbers) $x$ and any $\varepsilon> 0$. A [sum](https://morrison-lab.github.io/mds/algebra-sums.html#def-summation) of at most $x$ requires a first term of at most $x+ \varepsilon$ or a second term of at most $-\varepsilon$. Therefore:
>
> $$\begin{aligned}
> {\Pr\mathopen{}\left(X_n + R_n \le x\right)\mathclose{}}
> &\le {\Pr\mathopen{}\left(X_n \le x+ \varepsilon\right)\mathclose{}} + {\Pr\mathopen{}\left(\mathopen{}\left|R_n\right|\mathclose{} \ge \varepsilon\right)\mathclose{}}
> && \text{(union bound)} \\
> &\to {\Pr\mathopen{}\left(X\le x+ \varepsilon\right)\mathclose{}}
> && \text{(convergence)}
> \end{aligned}
> \tag{14}$$
>
> A first term of at most $x- \varepsilon$ gives a sum of at most $x$, unless the second term is more than $\varepsilon$. Therefore:
>
> $$\begin{aligned}
> {\Pr\mathopen{}\left(X_n + R_n \le x\right)\mathclose{}}
> &\ge {\Pr\mathopen{}\left(X_n \le x- \varepsilon\right)\mathclose{}} - {\Pr\mathopen{}\left(\mathopen{}\left|R_n\right|\mathclose{} \ge \varepsilon\right)\mathclose{}}
> && \text{(union bound)} \\
> &\to {\Pr\mathopen{}\left(X\le x- \varepsilon\right)\mathclose{}}
> && \text{(convergence)}
> \end{aligned}
> \tag{15}$$
>
> Because the CDF of $X$ has no jump, both [limits](https://morrison-lab.github.io/mds/algebra-polynomials.html#def-sequence-limit) are as close to ${\Pr\mathopen{}\left(X\le x\right)\mathclose{}}$ as we like, once $\varepsilon$ is small enough. Hence ${\Pr\mathopen{}\left(X_n + R_n \le x\right)\mathclose{}}$ approaches ${\Pr\mathopen{}\left(X\le x\right)\mathclose{}}$.

> **NOTE:**
>
> **Example 5 (Adding one half to a count does not change its limit in distribution)**
>
> Let $S_n$ be the number of eight-cylinder cars among the $n$ [random](probability-basics.llms.md#def-random-choice) draws of [Example: The standardized count of eight-cylinder cars converges in distribution to a standard Gaussian random variable](limit-theorems.llms.md#exm-clt-in-distribution), and let $\pi$ be their share in the data. The standardized count $\frac{S_n - n\pi}{\sqrt{n\pi(1 - \pi)}}$ [converges in distribution](limit-theorems.llms.md#def-convergence-in-distribution) to a [standard Gaussian](random-variables.llms.md#def-std-normal) [random variable](random-variables.llms.md#def-random-variable). Add $\frac{1}{2}$ to the count before standardizing it:
>
> $$\frac{S_n + \frac{1}{2} - n\pi}{\sqrt{n\pi(1 - \pi)}}
> = \frac{S_n - n\pi}{\sqrt{n\pi(1 - \pi)}} + R_n,
> \quad \text{where } R_n \stackrel{\text{def}}{=}\frac{1}{2\sqrt{n\pi(1 - \pi)}}
> \tag{16}$$
>
> The number $R_n$ is a constant for each $n$, and it approaches $0$. So $R_n$ [converges in probability](limit-theorems.llms.md#def-convergence-in-probability) to $0$. As [Lemma 1](#lem-indist-plus-small) says, the left side of [Equation 16](#eq-indist-plus-small-correction) has the same [limit in distribution](limit-theorems.llms.md#def-convergence-in-distribution) as the standardized count.

> **NOTE:**
>
> **Lemma 2 (A product converges in probability to zero when one factor does and the other converges in distribution)**
>
> Let the [random variables](random-variables.llms.md#def-random-variable) $X_1, X_2, \ldots$ [converge in distribution](limit-theorems.llms.md#def-convergence-in-distribution) to a [continuous random variable](random-variables.llms.md#def-continuous-rv) $X$. Let the random variables $R_1, R_2, \ldots$ [converge in probability](limit-theorems.llms.md#def-convergence-in-probability) to $0$, where $R_n$ comes from the same [random experiment](probability-basics.llms.md#def-random-experiment) as $X_n$. Then the products converge in probability to $0$:
>
> $$R_n X_n \overset{\scriptstyle p}{\longrightarrow}0
> \tag{17}$$

> **NOTE:**
>
> *Proof*. Each single value of the [continuous random variable](random-variables.llms.md#def-continuous-rv) $X$ has [probability](probability-basics.llms.md#def-probability) $0$, so the [CDF](cumulative-distributions.llms.md#def-cdf) of $X$ has no jump: it is a [continuous function](https://morrison-lab.github.io/mds/calculus-integration.html#def-continuous). Therefore the CDF of $X_n$ approaches the CDF of $X$ at every number.
>
> Take any $\varepsilon> 0$ and any cutoff $b > 0$. A product with an [absolute value](https://morrison-lab.github.io/mds/algebra-basics.html#def-absolute-value) of at least $\varepsilon$ requires a $X_n$ outside $\mathopen{}\left[-b, b\right]\mathclose{}$ or a factor $R_n$ of at least $\frac{\varepsilon}{b}$ in absolute value. Therefore:
>
> $$\begin{aligned}
> {\Pr\mathopen{}\left(\mathopen{}\left|R_n X_n\right|\mathclose{} \ge \varepsilon\right)\mathclose{}}
> &\le {\Pr\mathopen{}\left(\mathopen{}\left|X_n\right|\mathclose{} > b\right)\mathclose{}} + {\Pr\mathopen{}\left(\mathopen{}\left|R_n\right|\mathclose{} \ge \tfrac{\varepsilon}{b}\right)\mathclose{}}
> && \text{(union bound)}
> \end{aligned}
> \tag{18}$$
>
> The last probability approaches $0$ as $n$ grows, because $R_n$ [converges in probability](limit-theorems.llms.md#def-convergence-in-probability) to $0$. The one before it satisfies:
>
> $$\begin{aligned}
> {\Pr\mathopen{}\left(\mathopen{}\left|X_n\right|\mathclose{} > b\right)\mathclose{}}
> &\le 1 - {\Pr\mathopen{}\left(X_n \le b\right)\mathclose{}} + {\Pr\mathopen{}\left(X_n \le -b\right)\mathclose{}}
> && \text{(complement rule)} \\
> &\to 1 - {\Pr\mathopen{}\left(X\le b\right)\mathclose{}} + {\Pr\mathopen{}\left(X\le -b\right)\mathclose{}}
> && \text{(convergence)}
> \end{aligned}
> \tag{19}$$
>
> As [Theorem: Properties of a CDF](cumulative-distributions.llms.md#thm-cdf-properties) shows, ${\Pr\mathopen{}\left(X\le b\right)\mathclose{}}$ approaches $1$ as $b$ grows, and ${\Pr\mathopen{}\left(X\le -b\right)\mathclose{}}$ approaches $0$. So a large enough $b$ makes the last line of [Equation 19](#eq-indist-times-small-tails) as small as we like. Hence ${\Pr\mathopen{}\left(\mathopen{}\left|R_n X_n\right|\mathclose{} \ge \varepsilon\right)\mathclose{}}$ approaches $0$.

> **NOTE:**
>
> **Example 6 (The share of eight-cylinder cars in a sample converges in probability to the share in the data)**
>
> Let ${{\bar{X}}_{n}}$ be the share of eight-cylinder cars among the $n$ [random](probability-basics.llms.md#def-random-choice) draws of [Example: The standardized count of eight-cylinder cars converges in distribution to a standard Gaussian random variable](limit-theorems.llms.md#exm-clt-in-distribution), and let $\pi$ be their share in the data. The error of the sample’s share is a product:
>
> $${{\bar{X}}_{n}} - \pi
> = \sqrt{\frac{\pi(1 - \pi)}{n}} \cdot \frac{\sqrt{n}\,{\mathopen{}\left({{\bar{X}}_{n}} - \pi\right)\mathclose{}}}{\sqrt{\pi(1 - \pi)}}
> \tag{20}$$
>
> The first factor is a constant that approaches $0$ as $n$ grows. The second factor [converges in distribution](limit-theorems.llms.md#def-convergence-in-distribution) to a [standard Gaussian](random-variables.llms.md#def-std-normal) [random variable](random-variables.llms.md#def-random-variable). As [Lemma 2](#lem-indist-times-small) says, the product [converges in probability](limit-theorems.llms.md#def-convergence-in-probability) to $0$. So ${{\bar{X}}_{n}}$ converges in probability to $\pi$, as [Theorem: Weak law of large numbers](limit-theorems.llms.md#thm-wlln) also shows.

> **NOTE:**
>
> **Lemma 3 (Multiplying by a nonzero constant multiplies the limit in distribution by that constant)**
>
> Let the [random variables](random-variables.llms.md#def-random-variable) $X_1, X_2, \ldots$ [converge in distribution](limit-theorems.llms.md#def-convergence-in-distribution) to a [continuous random variable](random-variables.llms.md#def-continuous-rv) $X$, and let $a$ be a nonzero constant. Then the products converge in distribution to $aX$:
>
> $$aX_n \overset{\scriptstyle d}{\longrightarrow}aX
> \tag{21}$$

> **NOTE:**
>
> *Proof*. Each single value of the [continuous random variable](random-variables.llms.md#def-continuous-rv) $X$ has [probability](probability-basics.llms.md#def-probability) $0$, so the [CDF](cumulative-distributions.llms.md#def-cdf) of $X$ has no jump: it is a [continuous function](https://morrison-lab.github.io/mds/calculus-integration.html#def-continuous). Therefore the CDF of $X_n$ approaches the CDF of $X$ at every number.
>
> Take any [real number](https://morrison-lab.github.io/mcs/chapters/sets.html#def-real-numbers) $x$.
>
> *A positive constant.* If $a > 0$, then dividing by $a$ keeps the direction of the [inequality](https://morrison-lab.github.io/mcs/chapters/divisibility.html#def-inequality):
>
> $$\begin{aligned}
> {\Pr\mathopen{}\left(aX_n \le x\right)\mathclose{}}
> &= {\Pr\mathopen{}\left(X_n \le \tfrac{x}{a}\right)\mathclose{}}
> && \text{(divide by } a \text{)} \\
> &\to {\Pr\mathopen{}\left(X\le \tfrac{x}{a}\right)\mathclose{}}
> && \text{(convergence in distribution)} \\
> &= {\Pr\mathopen{}\left(aX\le x\right)\mathclose{}}
> && \text{(multiply by } a \text{)}
> \end{aligned}
> \tag{22}$$
>
> *A negative constant.* If $a < 0$, then dividing by $a$ turns the inequality around:
>
> $$\begin{aligned}
> {\Pr\mathopen{}\left(aX_n \le x\right)\mathclose{}}
> &= {\Pr\mathopen{}\left(X_n \ge \tfrac{x}{a}\right)\mathclose{}}
> && \text{(divide by } a \text{)} \\
> &= 1 - {\Pr\mathopen{}\left(X_n < \tfrac{x}{a}\right)\mathclose{}}
> && \text{(complement rule)}
> \end{aligned}
> \tag{23}$$
>
> For any $\varepsilon> 0$, the last probability is between two values of the CDF of $X_n$:
>
> $${\Pr\mathopen{}\left(X_n < \tfrac{x}{a}\right)\mathclose{}}
> \in \mathopen{}\left[{\Pr\mathopen{}\left(X_n \le \tfrac{x}{a} - \varepsilon\right)\mathclose{}}, {\Pr\mathopen{}\left(X_n \le \tfrac{x}{a}\right)\mathclose{}}\right]\mathclose{}
> \tag{24}$$
>
> The two ends approach ${\Pr\mathopen{}\left(X\le \frac{x}{a} - \varepsilon\right)\mathclose{}}$ and ${\Pr\mathopen{}\left(X\le \frac{x}{a}\right)\mathclose{}}$ as $n$ grows. The CDF of $X$ has no jump, so these two [limits](https://morrison-lab.github.io/mds/algebra-polynomials.html#def-sequence-limit) are as close together as we like once $\varepsilon$ is small enough. Hence ${\Pr\mathopen{}\left(X_n < \frac{x}{a}\right)\mathclose{}}$ approaches ${\Pr\mathopen{}\left(X\le \frac{x}{a}\right)\mathclose{}}$, and:
>
> $$\begin{aligned}
> {\Pr\mathopen{}\left(aX_n \le x\right)\mathclose{}}
> &\to 1 - {\Pr\mathopen{}\left(X\le \tfrac{x}{a}\right)\mathclose{}}
> && \text{(the limit that we found)} \\
> &= {\Pr\mathopen{}\left(X> \tfrac{x}{a}\right)\mathclose{}}
> && \text{(complement rule)} \\
> &= {\Pr\mathopen{}\left(X\ge \tfrac{x}{a}\right)\mathclose{}}
> && \text{(} X\text{ is continuous)} \\
> &= {\Pr\mathopen{}\left(aX\le x\right)\mathclose{}}
> && \text{(multiply by } a \text{)}
> \end{aligned}
> \tag{25}$$

> **NOTE:**
>
> **Example 7 (The scaled error of a sample mean converges in distribution to a Gaussian random variable)**
>
> Let ${{\bar{X}}_{n}}$ be the [sample mean](https://morrison-lab.github.io/lads/linear-algebra-vectors.html#def-mean) of $n$ [IID](independence.llms.md#def-iid) [random variables](random-variables.llms.md#def-random-variable) with [population mean](expectation.llms.md#def-expectation) $\mu$ and [standard deviation](variance-covariance.llms.md#def-sd) $\sigma\in (0, \infty)$. [Corollary: The standardized sample mean converges in distribution to a standard Gaussian random variable](limit-theorems.llms.md#cor-clt-in-distribution) gives the [limit in distribution](limit-theorems.llms.md#def-convergence-in-distribution) of the standardized sample mean. Multiply the standardized sample mean by the constant $\sigma$. If $X\sim {\operatorname{N}\mathopen{}\left(0, 1\right)\mathclose{}}$, then $\sigma X\sim {\operatorname{N}\mathopen{}\left(0, \sigma^2\right)\mathclose{}}$, as [Theorem: Gaussian distributions are closed under affine transformations](cumulative-distributions.llms.md#thm-normal-affine) shows. So [Lemma 3](#lem-indist-scale) gives:
>
> $$\sqrt{n}\,{\mathopen{}\left({{\bar{X}}_{n}} - \mu\right)\mathclose{}} \overset{\scriptstyle d}{\longrightarrow}{\operatorname{N}\mathopen{}\left(0, \sigma^2\right)\mathclose{}}
> \tag{26}$$

# 4 A function of an estimate

> **NOTE:**
>
> **Lemma 4 (The scaled change in a differentiable function is close to its derivative times the scaled error)**
>
> Let $X_1, X_2, \ldots$ be [random variables](random-variables.llms.md#def-random-variable), and let $\theta$ be a constant. Suppose that the scaled error $Z_n \stackrel{\text{def}}{=}\sqrt{n}\,(X_n - \theta)$ [converges in distribution](limit-theorems.llms.md#def-convergence-in-distribution) to a [continuous random variable](random-variables.llms.md#def-continuous-rv). Let $g$ be a [function](https://morrison-lab.github.io/mcs/chapters/functions.html#def-function) from the [real numbers](https://morrison-lab.github.io/mcs/chapters/sets.html#def-real-numbers) to the real numbers that is [differentiable at](https://morrison-lab.github.io/mds/calculus-derivatives.html#def-differentiable) $\theta$. Then the gap between the scaled change in $g$ and its [derivative](https://morrison-lab.github.io/mds/calculus-derivatives.html#def-derivative) $g'(\theta)$ times the scaled error $Z_n$ [converges in probability](limit-theorems.llms.md#def-convergence-in-probability) to $0$:
>
> $$\sqrt{n}\,(g(X_n) - g(\theta)) - g'(\theta) \, Z_n \overset{\scriptstyle p}{\longrightarrow}0
> \tag{27}$$

> **NOTE:**
>
> *Proof*. Let $h(t)$ be the [difference quotient](https://morrison-lab.github.io/mds/calculus-derivatives.html#def-difference-quotient) of $g$ between $\theta$ and $t$, minus the [derivative](https://morrison-lab.github.io/mds/calculus-derivatives.html#def-derivative) $g'(\theta)$:
>
> $$h(t) \stackrel{\text{def}}{=}
> \begin{cases}
> \dfrac{g(t) - g(\theta)}{t - \theta} - g'(\theta) & \text{if } t \ne \theta\\
> 0 & \text{if } t = \theta
> \end{cases}
> \tag{28}$$
>
> Then $g(t) - g(\theta) = \mathopen{}\left(g'(\theta) + h(t)\right)\mathclose{} (t - \theta)$ for every $t$. Put $X_n$ in place of $t$, and multiply by $\sqrt{n}$:
>
> $$\sqrt{n}\,(g(X_n) - g(\theta)) - g'(\theta) \, Z_n
> = h(X_n) \, Z_n
> \tag{29}$$
>
> It is enough to show that $h(X_n)$ [converges in probability](limit-theorems.llms.md#def-convergence-in-probability) to $0$. Then [Lemma 2](#lem-indist-times-small) shows that the right side of [Equation 29](#eq-delta-method-exact) does too.
>
> *The error approaches zero.* The error $X_n - \theta$ is $\frac{1}{\sqrt{n}}$ times $Z_n$. The first factor approaches $0$, so $X_n - \theta$ converges in probability to $0$, as [Lemma 2](#lem-indist-times-small) says.
>
> *The [difference quotient](https://morrison-lab.github.io/mds/calculus-derivatives.html#def-difference-quotient) approaches the derivative.* The derivative is the [limit](https://morrison-lab.github.io/mds/calculus-derivatives.html#def-limit) of the difference quotient, so $h$ is [continuous at](https://morrison-lab.github.io/mds/calculus-integration.html#def-continuous) $\theta$. Its value there is $0$. The variables $X_n$ [converge in probability](limit-theorems.llms.md#def-convergence-in-probability) to $\theta$, so [Theorem 1](#thm-continuous-mapping) gives:
>
> $$h(X_n) \overset{\scriptstyle p}{\longrightarrow}h(\theta)
> \tag{30}$$
>
> The right side is $0$.

> **NOTE:**
>
> **Example 8 (For a square, the gap is the scaled error times the error)**
>
> Take $X_n$, $\theta$, and the scaled error $Z_n$ from [Lemma 4](#lem-delta-method-linear). Let $g(t) \stackrel{\text{def}}{=}t^2$, whose [derivative](https://morrison-lab.github.io/mds/calculus-derivatives.html#def-derivative) at $\theta$ is $2\theta$. The gap in [Equation 27](#eq-delta-method-linear) is:
>
> $$\begin{aligned}
> \sqrt{n}\,(X_n^2 - \theta^2) - 2\theta Z_n
> &= Z_n (X_n + \theta) - 2\theta Z_n
> && \text{(factor)} \\
> &= (X_n - \theta) \, Z_n
> && \text{(collect terms)}
> \end{aligned}
> \tag{31}$$
>
> The scaled error $Z_n$ [converges in distribution](limit-theorems.llms.md#def-convergence-in-distribution) to a [continuous random variable](random-variables.llms.md#def-continuous-rv). The error $X_n - \theta$ is $\frac{1}{\sqrt{n}} Z_n$, which [converges in probability](limit-theorems.llms.md#def-convergence-in-probability) to $0$, as [Lemma 2](#lem-indist-times-small) says. As [Lemma 2](#lem-indist-times-small) also says, the product $(X_n - \theta) \, Z_n$ then converges in probability to $0$.

> **NOTE:**
>
> **Theorem 4 (Delta method: a function with a nonzero derivative turns a Gaussian limit into another Gaussian limit)**
>
> Let $X_1, X_2, \ldots$ be [random variables](random-variables.llms.md#def-random-variable), let $\theta$ be a [real number](https://morrison-lab.github.io/mcs/chapters/sets.html#def-real-numbers), and let $\sigma$ be a positive real number. Suppose that $\sqrt{n}\,(X_n - \theta) \overset{\scriptstyle d}{\longrightarrow}{\operatorname{N}\mathopen{}\left(0, \sigma^2\right)\mathclose{}}$. Let $g$ be a [function](https://morrison-lab.github.io/mcs/chapters/functions.html#def-function) from the real numbers to the real numbers that is [differentiable at](https://morrison-lab.github.io/mds/calculus-derivatives.html#def-differentiable) $\theta$ with a nonzero [derivative](https://morrison-lab.github.io/mds/calculus-derivatives.html#def-derivative) $g'(\theta)$. Then the scaled change in $g$ [converges in distribution](limit-theorems.llms.md#def-convergence-in-distribution) to a [Gaussian](random-variables.llms.md#def-normal) random variable, whose [variance](variance-covariance.llms.md#def-variance) is $\sigma^2$ times the [square](https://morrison-lab.github.io/mds/algebra-basics.html#def-square) of $g'(\theta)$ [\[3, Theorem 5.5.24\]](#ref-CaseBerg01), [\[4\]](#ref-wikipedia_delta_method):
>
> $$\sqrt{n}\,(g(X_n) - g(\theta)) \overset{\scriptstyle d}{\longrightarrow}{\operatorname{N}\mathopen{}\left(0, g'(\theta)^2 \, \sigma^2\right)\mathclose{}}
> \tag{32}$$

> **NOTE:**
>
> *Proof*. Split the scaled change in $g$ into two terms:
>
> $$\sqrt{n}\,(g(X_n) - g(\theta))
> = g'(\theta) \cdot \sqrt{n}\,(X_n - \theta) + R_n
> \tag{33}$$
>
> Here $R_n$ is the gap in [Lemma 4](#lem-delta-method-linear), which [converges in probability](limit-theorems.llms.md#def-convergence-in-probability) to $0$. Let $X\sim {\operatorname{N}\mathopen{}\left(0, \sigma^2\right)\mathclose{}}$. Since $g'(\theta)$ is not $0$, the first term [converges in distribution](limit-theorems.llms.md#def-convergence-in-distribution) to $g'(\theta) X$, as [Lemma 3](#lem-indist-scale) says. The [distribution](random-variables.llms.md#def-distribution) of $g'(\theta) X$ is ${\operatorname{N}\mathopen{}\left(0, g'(\theta)^2 \, \sigma^2\right)\mathclose{}}$, as [Theorem: Gaussian distributions are closed under affine transformations](cumulative-distributions.llms.md#thm-normal-affine) shows. Adding $R_n$ does not change the [limit in distribution](limit-theorems.llms.md#def-convergence-in-distribution), as [Lemma 1](#lem-indist-plus-small) says.

> **NOTE:**
>
> **Example 9 (The error of the estimated log-odds of an eight-cylinder car)**
>
> Draw $n$ cars from the [Auto data](limit-theorems.llms.md#exm-clt-auto) [at random](probability-basics.llms.md#def-random-choice), with replacement. Let ${{\bar{X}}_{n}}$ be the share of eight-cylinder cars among the draws, and let $\pi$ be their share in the data. The [log-odds](probability-basics.llms.md#def-log-odds) of a [probability](probability-basics.llms.md#def-probability) $t \in (0, 1)$ are $g(t) \stackrel{\text{def}}{=}{\operatorname{log}\mathopen{}\left\{\frac{t}{1 - t}\right\}\mathclose{}}$. A sample can have a share of $0$ or $1$, where the log-odds do not exist. Let $g(t) \stackrel{\text{def}}{=}0$ for those and every other [real number](https://morrison-lab.github.io/mcs/chapters/sets.html#def-real-numbers) $t$. Any other value gives the same [limit in distribution](limit-theorems.llms.md#def-convergence-in-distribution), because the [distribution](random-variables.llms.md#def-distribution) in [Equation 32](#eq-delta-method) depends on $g$ only through its [derivative](https://morrison-lab.github.io/mds/calculus-derivatives.html#def-derivative) at $\pi$. The calculations in the code use the value $0$.
>
> *The derivative.* For $t \in (0, 1)$:
>
> $$\begin{aligned}
> g'(t)
> &= \frac{\partial }{\partial t} \mathopen{}\left(\log t - {\operatorname{log}\mathopen{}\left\{1 - t\right\}\mathclose{}}\right)\mathclose{}
> && \text{(log of a quotient)} \\
> &= \frac{1}{t} + \frac{1}{1 - t}
> && \text{(derivatives of logs)} \\
> &= \frac{1}{t(1 - t)}
> && \text{(add)}
> \end{aligned}
> \tag{34}$$
>
> *The limit in distribution.* Each draw has a [Bernoulli distribution](random-variables.llms.md#def-bernoulli) with [variance](variance-covariance.llms.md#def-variance) $\pi(1 - \pi)$, so $\sqrt{n}\,{\mathopen{}\left({{\bar{X}}_{n}} - \pi\right)\mathclose{}} \overset{\scriptstyle d}{\longrightarrow}{\operatorname{N}\mathopen{}\left(0, \pi(1 - \pi)\right)\mathclose{}}$, as [Example 7](#exm-indist-scale) shows. The derivative at $\pi$ is not $0$, so [Theorem 4](#thm-delta-method) applies. The variance in [Equation 32](#eq-delta-method) is:
>
> $$\begin{aligned}
> g'(\pi)^2 \, \pi(1 - \pi)
> &= \frac{\pi(1 - \pi)}{\mathopen{}\left(\pi(1 - \pi)\right)\mathclose{}^2}
> && \text{(substitute)} \\
> &= \frac{1}{\pi(1 - \pi)}
> && \text{(cancel)}
> \end{aligned}
> \tag{35}$$
>
> Therefore:
>
> $$\sqrt{n}\,(g({{\bar{X}}_{n}}) - g(\pi))
> \overset{\scriptstyle d}{\longrightarrow}{\operatorname{N}\mathopen{}\left(0, \frac{1}{\pi(1 - \pi)}\right)\mathclose{}}
> \tag{36}$$
>
> *How good is the [Gaussian](random-variables.llms.md#def-normal) approximation?* The number of eight-cylinder cars among the draws has a [binomial distribution](distributions.llms.md#def-binomial), so the code can calculate the [CDF](cumulative-distributions.llms.md#def-cdf) of the standardized estimate $\sqrt{n\pi(1 - \pi)}\,(g({{\bar{X}}_{n}}) - g(\pi))$ without simulation. [Figure 3](#fig-delta-method-log-odds) compares it with the [standard Gaussian](random-variables.llms.md#def-std-normal) CDF.
>
> Show code
>
> ``` downlit
> auto <- readr::read_csv("data/auto.csv", show_col_types = FALSE)
> eight_share <- mean(auto$cylinders == 8)
> true_log_odds <- log(eight_share / (1 - eight_share))
>
> sizes <- c(20, 100, 500)
> # the possible values of the standardized estimate, and their probabilities
> log_odds_values <-
>   tibble::tibble(n = sizes) |>
>   dplyr::reframe(
>     .by = n,
>     count = 0:n,
>     probability = dbinom(count, n, eight_share),
>     share = count / n,
>     is_between = share > 0 & share < 1,
>     share_log_odds = log(share / (1 - share)),
>     estimate = dplyr::if_else(is_between, share_log_odds, 0),
>     scale = sqrt(n * eight_share * (1 - eight_share)),
>     z = scale * (estimate - true_log_odds)
>   )
> # one flat piece of the staircase per value; before the first value it is 0
> log_odds_pieces <-
>   log_odds_values |>
>   dplyr::arrange(n, z) |>
>   dplyr::mutate(
>     .by = n,
>     running_sum = cumsum(probability)
>   ) |>
>   dplyr::reframe(
>     .by = n,
>     cdf = c(0, running_sum),
>     from = c(-Inf, z),
>     to = c(z, Inf)
>   ) |>
>   dplyr::filter(from < to) |>
>   dplyr::mutate(dot_size = dplyr::if_else(n == 20, 1.5, 0.6))
> closed_ends <- dplyr::filter(log_odds_pieces, n < 500, from > -Inf)
> open_ends <- dplyr::filter(log_odds_pieces, n < 500, to < Inf)
> z_grid <- seq(-300, 300) / 100
> gaussian_cdf <-
>   tibble::tibble(z = z_grid) |>
>   dplyr::mutate(cdf = pnorm(z))
> z_limits <- c(-3, 3)
> z_label <- "Standardized log-odds (z)"
> cdf_label <- "Cumulative probability"
>
> log_odds_plot <-
>   log_odds_pieces |>
>   ggplot2::ggplot() +
>   ggplot2::aes(y = cdf) +
>   ggplot2::geom_line(
>     data = gaussian_cdf,
>     ggplot2::aes(x = z),
>     linetype = "dashed"
>   ) +
>   ggplot2::geom_segment(
>     ggplot2::aes(
>       x = from,
>       xend = to,
>       yend = cdf
>     )
>   ) +
>   ggplot2::geom_point(
>     data = closed_ends,
>     ggplot2::aes(
>       x = from,
>       size = dot_size
>     )
>   ) +
>   ggplot2::geom_point(
>     data = open_ends,
>     ggplot2::aes(
>       x = to,
>       size = dot_size
>     ),
>     shape = 21,
>     stroke = 0.3,
>     fill = "white"
>   ) +
>   ggplot2::facet_wrap(~n, labeller = ggplot2::label_both) +
>   ggplot2::scale_size_identity() +
>   ggplot2::coord_cartesian(xlim = z_limits) +
>   ggplot2::labs(
>     x = z_label,
>     y = cdf_label
>   )
>
> print(log_odds_plot)
> ```
>
> > **NOTE:**
> >
> > [![Three panels for 20, 100, and 500 draws. In each, flat steps follow a dashed S-shaped curve from 0 to 1. The steps are large for 20 draws, smaller for 100, and close to the curve for 500.](delta-method_files/figure-html/fig-delta-method-log-odds-1.png)](delta-method_files/figure-html/fig-delta-method-log-odds-1.png "Figure 3: CDFs of the standardized log-odds of eight-cylinder cars in n draws (solid), and the standard Gaussian CDF (dashed). At each jump, the closed dot is the value of the CDF; the dots are left out for n = 500")
> >
> > Figure 3: CDFs of the standardized log-odds of eight-cylinder cars in n draws (solid), and the standard Gaussian CDF (dashed). At each jump, the closed dot is the value of the CDF; the dots are left out for n = 500
>
> The share is $\pi\approx$ 0.26. The [standard deviation](variance-covariance.llms.md#def-sd) in [Equation 36](#eq-delta-method-log-odds), divided by $\sqrt{n}$, is $\frac{1}{\sqrt{n\pi(1 - \pi)}}$. At $n = 100$ it is 0.227, and the standard deviation of the estimate is 0.232. At $n = 500$ the two are 0.102 and 0.102.

> **NOTE:**
>
> **Exercise 3 (Find the limit in distribution of the estimated entropy of a coin)**
>
> A coin lands heads with [probability](probability-basics.llms.md#def-probability) $\pi\in (0, 1)$. The [entropy](entropy.llms.md#def-entropy) of one toss, with [natural logarithms](https://morrison-lab.github.io/mds/algebra-exponentials.html#def-natural-log), is $g(\pi)$, where:
>
> $$g(t) \stackrel{\text{def}}{=}-t \log t - (1 - t) {\operatorname{log}\mathopen{}\left\{1 - t\right\}\mathclose{}}
> \quad \text{for } t \in (0, 1)
> \tag{37}$$
>
> Let $g(t) \stackrel{\text{def}}{=}0$ for every other $t$. Toss the coin $n$ times, [independently](independence.llms.md#def-indpt), and let ${{\bar{X}}_{n}}$ be the share of heads. Suppose that $\pi\ne \frac{1}{2}$.
>
> Find the [limit in distribution](limit-theorems.llms.md#def-convergence-in-distribution) of $\sqrt{n}\,(g({{\bar{X}}_{n}}) - g(\pi))$.

> **NOTE:**
>
> *Solution 3*.
>
> *The [derivative](https://morrison-lab.github.io/mds/calculus-derivatives.html#def-derivative).* For $t \in (0, 1)$, the [product rule](https://morrison-lab.github.io/mds/calculus-derivatives.html#thm-product-rule) gives:
>
> $$\begin{aligned}
> g'(t)
> &= -\log t - 1 + {\operatorname{log}\mathopen{}\left\{1 - t\right\}\mathclose{}} + 1
> && \text{(product rule)} \\
> &= {\operatorname{log}\mathopen{}\left\{1 - t\right\}\mathclose{}} - \log t
> && \text{(cancel)} \\
> &= -{\operatorname{log}\mathopen{}\left\{\frac{t}{1 - t}\right\}\mathclose{}}
> && \text{(log of a quotient)}
> \end{aligned}
> \tag{38}$$
>
> The derivative is minus the [log-odds](probability-basics.llms.md#def-log-odds) of $t$. The log-odds are $0$ only at $t = \frac{1}{2}$, so $g'(\pi) \ne 0$.
>
> *The [limit in distribution](limit-theorems.llms.md#def-convergence-in-distribution).* Each toss has a [Bernoulli distribution](random-variables.llms.md#def-bernoulli) with [variance](variance-covariance.llms.md#def-variance) $\pi(1 - \pi)$, so $\sqrt{n}\,{\mathopen{}\left({{\bar{X}}_{n}} - \pi\right)\mathclose{}} \overset{\scriptstyle d}{\longrightarrow}{\operatorname{N}\mathopen{}\left(0, \pi(1 - \pi)\right)\mathclose{}}$, as [Example 7](#exm-indist-scale) shows. [Theorem 4](#thm-delta-method) then gives:
>
> $$\sqrt{n}\,(g({{\bar{X}}_{n}}) - g(\pi))
> \overset{\scriptstyle d}{\longrightarrow}{\operatorname{N}\mathopen{}\left(0, \pi(1 - \pi) \mathopen{}\left({\operatorname{log}\mathopen{}\left\{\frac{\pi}{1 - \pi}\right\}\mathclose{}}\right)\mathclose{}^2\right)\mathclose{}}
> \tag{39}$$
>
> [Figure 4](#fig-delta-method-entropy) shows what the delta method does: near $\pi$, it replaces the curve $g$ by its [tangent line](https://morrison-lab.github.io/mds/calculus-derivatives.html#def-tangent-line).
>
> Show code
>
> ``` downlit
> p_grid <- seq(1, 999) / 1000
> arch <-
>   tibble::tibble(p = p_grid) |>
>   dplyr::mutate(entropy = -p * log(p) - (1 - p) * log(1 - p))
> touching_points <- c(0.1, 0.5)
> touching <-
>   tibble::tibble(p = touching_points) |>
>   dplyr::mutate(
>     entropy = -p * log(p) - (1 - p) * log(1 - p),
>     slope = -log(p / (1 - p)),
>     from = p - 0.09,
>     to = p + 0.2,
>     entropy_from = entropy + slope * (from - p),
>     entropy_to = entropy + slope * (to - p)
>   )
> p_label <- "Probability of heads"
> entropy_label <- "Entropy"
>
> arch_plot <-
>   arch |>
>   ggplot2::ggplot() +
>   ggplot2::aes(
>     x = p,
>     y = entropy
>   ) +
>   ggplot2::geom_line() +
>   ggplot2::geom_segment(
>     data = touching,
>     ggplot2::aes(
>       x = from,
>       xend = to,
>       y = entropy_from,
>       yend = entropy_to
>     ),
>     linetype = "dashed"
>   ) +
>   ggplot2::geom_point(
>     data = touching,
>     size = 2
>   ) +
>   ggplot2::labs(
>     x = p_label,
>     y = entropy_label
>   )
>
> print(arch_plot)
> ```
>
> > **NOTE:**
> >
> > [![An arch that is 0 at both ends and highest at 0.5, where it is about 0.69. A dashed line touches the arch at 0.1 and rises steeply. A level dashed line touches the top of the arch at 0.5.](delta-method_files/figure-html/fig-delta-method-entropy-1.png)](delta-method_files/figure-html/fig-delta-method-entropy-1.png "Figure 4: The entropy of a coin (solid) for each probability of heads, with its tangent lines (dashed) at the probabilities 0.1 and 0.5")
> >
> > Figure 4: The entropy of a coin (solid) for each probability of heads, with its tangent lines (dashed) at the probabilities 0.1 and 0.5

> **NOTE:**
>
> **Corollary 1 (The scaled error of the estimated entropy of an unfair coin converges in distribution to a Gaussian random variable)**
>
> Let an unfair coin land heads with [probability](probability-basics.llms.md#def-probability) $\pi\in (0, 1)$, so that $\pi\ne \frac{1}{2}$. Toss the coin $n$ times, [independently](independence.llms.md#def-indpt), and let ${{\bar{X}}_{n}}$ be the share of heads. Let $g(t)$ be the [entropy](entropy.llms.md#def-entropy) in [Equation 37](#eq-delta-method-entropy-function) for $t \in (0, 1)$, and let $g(t) \stackrel{\text{def}}{=}0$ for every other [real number](https://morrison-lab.github.io/mcs/chapters/sets.html#def-real-numbers) $t$. Then $\sqrt{n}\,(g({{\bar{X}}_{n}}) - g(\pi))$ [converges in distribution](limit-theorems.llms.md#def-convergence-in-distribution) to a [Gaussian](random-variables.llms.md#def-normal) [random variable](random-variables.llms.md#def-random-variable):
>
> $$\sqrt{n}\,(g({{\bar{X}}_{n}}) - g(\pi))
> \overset{\scriptstyle d}{\longrightarrow}{\operatorname{N}\mathopen{}\left(0, \pi(1 - \pi) \mathopen{}\left({\operatorname{log}\mathopen{}\left\{\frac{\pi}{1 - \pi}\right\}\mathclose{}}\right)\mathclose{}^2\right)\mathclose{}}
> \tag{40}$$

> **NOTE:**
>
> *Proof*. Each toss has a [Bernoulli distribution](random-variables.llms.md#def-bernoulli) with [variance](variance-covariance.llms.md#def-variance) $\pi(1 - \pi)$. Hence $\sqrt{n}\,{\mathopen{}\left({{\bar{X}}_{n}} - \pi\right)\mathclose{}} \overset{\scriptstyle d}{\longrightarrow}{\operatorname{N}\mathopen{}\left(0, \pi(1 - \pi)\right)\mathclose{}}$, as [Example 7](#exm-indist-scale) shows. The [product rule](https://morrison-lab.github.io/mds/calculus-derivatives.html#thm-product-rule), applied to each term of [Equation 37](#eq-delta-method-entropy-function), gives the [derivative](https://morrison-lab.github.io/mds/calculus-derivatives.html#def-derivative) at $\pi$:
>
> $$\begin{aligned}
> g'(\pi)
> &= -(\log \pi+ 1) + ({\operatorname{log}\mathopen{}\left\{1 - \pi\right\}\mathclose{}} + 1)
> && \text{(product rule)} \\
> &= -{\operatorname{log}\mathopen{}\left\{\frac{\pi}{1 - \pi}\right\}\mathclose{}}
> && \text{(log of a quotient)}
> \end{aligned}
> \tag{41}$$
>
> Since $\pi\ne \frac{1}{2}$, the [ratio](https://morrison-lab.github.io/mds/algebra-sums.html#def-ratio) $\frac{\pi}{1 - \pi}$ is not $1$, so $g'(\pi) \ne 0$. The claim follows from [Theorem 4](#thm-delta-method) with $\theta= \pi$ and $\sigma^2= \pi(1 - \pi)$.

> **NOTE:**
>
> **Example 10 (The estimated entropy of a coin that lands heads one time in ten)**
>
> Let the [probability](probability-basics.llms.md#def-probability) of heads be $\pi= 0.1$. The [variance](variance-covariance.llms.md#def-variance) in [Equation 40](#eq-estimated-entropy-limit) is $0.1 \cdot 0.9 \cdot \mathopen{}\left(\log 9\right)\mathclose{}^2$, because ${\operatorname{log}\mathopen{}\left\{\frac{0.1}{0.9}\right\}\mathclose{}} = -\log 9$. Its [square root](https://morrison-lab.github.io/mds/algebra-basics.html#def-square-root) times $\frac{1}{\sqrt{n}}$ approximates the [standard deviation](variance-covariance.llms.md#def-sd) of the estimated [entropy](entropy.llms.md#def-entropy). The code compares this approximation with the exact standard deviation, which it calculates from the [binomial distribution](distributions.llms.md#def-binomial) of the number of heads:
>
> Show code
>
> ``` downlit
> heads_probability <- 0.1
> toss_counts <- c(10, 100, 1000)
> entropy_errors <-
>   tibble::tibble(n = toss_counts) |>
>   dplyr::reframe(
>     .by = n,
>     heads = 0:n,
>     share = heads / n,
>     entropy = dplyr::if_else(
>       share > 0 & share < 1,
>       -share * log(share) - (1 - share) * log(1 - share),
>       0
>     ),
>     probability = dbinom(heads, n, heads_probability)
>   ) |>
>   dplyr::summarize(
>     .by = n,
>     center = sum(probability * entropy),
>     variance = sum(probability * (entropy - center)^2)
>   ) |>
>   dplyr::mutate(
>     exact = sqrt(variance),
>     approximate = sqrt(0.1 * 0.9 / n) * log(9)
>   ) |>
>   dplyr::select(n, exact, approximate)
> entropy_errors
> ```

# 5 A derivative of zero

> **NOTE:**
>
> **Example 11 (For a fair coin, the scaled error of the estimated entropy converges in probability to zero)**
>
> [Exercise 3](#exr-delta-method-entropy) leaves out the fair coin, where $\pi= \frac{1}{2}$. Take that case here, with the same $g$ and ${{\bar{X}}_{n}}$. The [derivative](https://morrison-lab.github.io/mds/calculus-derivatives.html#def-derivative) $g'(\pi)$ is then $0$. So [Theorem 4](#thm-delta-method) does not apply. The scaled error $\sqrt{n}\,{\mathopen{}\left({{\bar{X}}_{n}} - \pi\right)\mathclose{}}$ still [converges in distribution](limit-theorems.llms.md#def-convergence-in-distribution) to a [Gaussian](random-variables.llms.md#def-normal) [random variable](random-variables.llms.md#def-random-variable), as [Example 7](#exm-indist-scale) shows, so [Lemma 4](#lem-delta-method-linear) applies. The second term in [Equation 27](#eq-delta-method-linear) is $0$, so $\sqrt{n}\,(g({{\bar{X}}_{n}}) - g(\pi))$ [converges in probability](limit-theorems.llms.md#def-convergence-in-probability) to $0$. The code calculates the [probability](probability-basics.llms.md#def-probability) that $\sqrt{n}\,(g({{\bar{X}}_{n}}) - g(\pi))$ is at least $0.1$ away from $0$:
>
> Show code
>
> ``` downlit
> tosses <- c(10, 100, 1000)
> fair_coin <-
>   tibble::tibble(n = tosses) |>
>   dplyr::reframe(
>     .by = n,
>     heads = 0:n,
>     share = heads / n,
>     entropy = dplyr::if_else(
>       share > 0 & share < 1,
>       -share * log(share) - (1 - share) * log(1 - share),
>       0
>     ),
>     scaled_error = sqrt(n) * (entropy - log(2)),
>     is_far = abs(scaled_error) >= 0.1,
>     probability = dbinom(heads, n, 0.5)
>   ) |>
>   dplyr::summarize(
>     .by = n,
>     far_from_zero = sum(probability[is_far])
>   )
> fair_coin
> ```
>
> The probability falls from 0.34 at 10 tosses to 0.01 at 1000 tosses.

# References

\[1\]

P. Billingsley, *Probability and measure*, 3rd ed. in Wiley series in probability and mathematical statistics. New York: Wiley, 1995.

\[2\]

Wikipedia contributors, “Continuous mapping theorem — Wikipedia, the free encyclopedia.” 2027. Available: <https://en.wikipedia.org/wiki/Continuous_mapping_theorem>

\[3\]

G. Casella and R. Berger, *Statistical inference*, 2nd ed. Cengage Learning, 2002. Available: <https://www.cengage.com/c/statistical-inference-2e-casella-berger/9780534243128/>

\[4\]

Wikipedia contributors, “Delta method — Wikipedia, the free encyclopedia.” 2026. Available: <https://en.wikipedia.org/wiki/Delta_method>

Back to top
