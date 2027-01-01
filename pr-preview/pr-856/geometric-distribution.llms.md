# Geometric distribution

Code

- [Show All Code](javascript:void(0))

- [Hide All Code](javascript:void(0))

- 

  ------------------------------------------------------------------------

- [View Source](javascript:void(0))

Published

Last modified: 2027-01-01 09:23:47 (PST)

# 1 Counting trials until a success

> **NOTE:**
>
> **Definition 1 (Geometric distribution)**
>
> Let $\pi$ be a number [strictly](https://morrison-lab.github.io/mds/algebra-basics.html#def-strict-inequality) between $0$ and $1$. A [discrete random variable](random-variables.llms.md#def-discrete-rv) $X$ has the **geometric [distribution](random-variables.llms.md#def-distribution)** with success [probability](probability-basics.llms.md#def-probability) $\pi$ [\[1\]](#ref-wikipedia_geometric_distribution), [\[2\]](#ref-wiktionary_geometric_distribution) if:
>
> $${\Pr\mathopen{}\left(X = x\right)\mathclose{}} \stackrel{\text{def}}{=}\pi\cdot\mathopen{}\left(1 - \pi\right)\mathclose{}^{x - 1}, \quad x \in {\mathbb{Z}_{> 0}}
> \tag{1}$$
>
> See also Casella and Berger [\[3, Sec. 3.2\]](#ref-CaseBerg01).

> **NOTE:**
>
> **Example 1 (The number of cars chosen until the first European one)**
>
> [Choose a car at random](probability-basics.llms.md#def-random-choice) from the [Auto data](probability-basics.llms.md#exm-random-choice-auto) [\[4\]](#ref-james2021islr2e), put it back, and choose again, until the chosen car is European. Let $X$ be the number of choices. Of the 392 cars, 68 are European, so [Theorem 1](#thm-geometric-first-success) will show that $X$ has the [geometric distribution](#def-geometric-dist) with success [probability](probability-basics.llms.md#def-probability) $\frac{68}{392}$.
>
> [Figure 1](#fig-geometric-dist) draws its [mass function](random-variables.llms.md#def-pmf). One choice is the most likely number. Each further choice multiplies the probability by $1 - \frac{68}{392}$, which is about $0.83$.
>
> Show code
>
> ``` downlit
> european_probability <- 68 / 392
> wait_label <- "Number of choices until the first European car"
> wait_probability_label <- "Probability"
>
> # dgeom() counts the failures before the first success,
> # which is one less than the number of choices
> wait_masses <-
>   tibble::tibble(choices = 1:25) |>
>   dplyr::mutate(
>     failures = choices - 1,
>     probability = dgeom(failures, prob = european_probability)
>   )
>
> wait_plot <-
>   wait_masses |>
>   ggplot2::ggplot() +
>   ggplot2::aes(
>     x = choices,
>     y = probability
>   ) +
>   ggplot2::geom_col(
>     fill = "grey75",
>     colour = "black"
>   ) +
>   ggplot2::labs(
>     x = wait_label,
>     y = wait_probability_label
>   )
>
> print(wait_plot)
> ```
>
> > **NOTE:**
> >
> > [![Twenty-five vertical bars, one for each number of choices from 1 to 25. The first bar is about 0.17 high. Each bar is about 0.83 times as high as the bar before it, so the bars shrink toward zero without reaching it.](geometric-distribution_files/figure-html/fig-geometric-dist-1.png)](geometric-distribution_files/figure-html/fig-geometric-dist-1.png "Figure 1: The geometric distribution with success probability 68/392, drawn for 1 to 25 choices")
> >
> > Figure 1: The geometric distribution with success probability 68/392, drawn for 1 to 25 choices

> **NOTE:**
>
> *Remark 1* (Some references count the failures instead of the trials).
>
> Let $X$ have the [geometric distribution](#def-geometric-dist) with success [probability](probability-basics.llms.md#def-probability) $\pi$. Some references give the name “geometric distribution” to the [distribution](random-variables.llms.md#def-distribution) of $Y = X - 1$ instead, which starts at $0$ [\[1\]](#ref-wikipedia_geometric_distribution):
>
> $${\Pr\mathopen{}\left(Y = y\right)\mathclose{}} = \pi\cdot\mathopen{}\left(1 - \pi\right)\mathclose{}^{y}, \quad y \in {\mathbb{Z}_{\geq 0}}
> \tag{2}$$
>
> If $X$ is the number of trials until the first success, then $Y$ is the number of failures before it. R’s [`dgeom()`](https://stat.ethz.ch/R-manual/R-devel/library/stats/html/Geometric.html) computes [Equation 2](#eq-geometric-starts-at-zero).

> **NOTE:**
>
> **Lemma 1 (The geometric probabilities add up to one)**
>
> Let $\pi$ be a number [strictly](https://morrison-lab.github.io/mds/algebra-basics.html#def-strict-inequality) between $0$ and $1$. [For every](https://morrison-lab.github.io/mcs/chapters/predicates-quantifiers.html#def-universal-quantifier) [positive integer](https://morrison-lab.github.io/mcs/chapters/sets.html#def-positive-integer) $w$, the first $w$ [probabilities](probability-basics.llms.md#def-probability) of a [geometric distribution](#def-geometric-dist) add up to $1 - \mathopen{}\left(1 - \pi\right)\mathclose{}^w$:
>
> $$\sum_{x=1}^{w} \pi\cdot\mathopen{}\left(1 - \pi\right)\mathclose{}^{x - 1} = 1 - \mathopen{}\left(1 - \pi\right)\mathclose{}^w
> \tag{3}$$
>
> All of them together add up to $1$:
>
> $$\sum_{x=1}^{\infty} \pi\cdot\mathopen{}\left(1 - \pi\right)\mathclose{}^{x - 1} = 1
> \tag{4}$$

> **NOTE:**
>
> *Proof*. Each term is the [difference](https://morrison-lab.github.io/mds/algebra-basics.html#def-signed-difference) of two neighboring [powers](https://morrison-lab.github.io/mds/algebra-basics.html#def-power):
>
> $$\begin{aligned}
> \pi\cdot\mathopen{}\left(1 - \pi\right)\mathclose{}^{x - 1}
> &= \mathopen{}\left(1 - \mathopen{}\left(1 - \pi\right)\mathclose{}\right)\mathclose{} \cdot\mathopen{}\left(1 - \pi\right)\mathclose{}^{x - 1}
> && \text{(} \pi= 1 - \mathopen{}\left(1 - \pi\right)\mathclose{} \text{)}
> \\
> &= \mathopen{}\left(1 - \pi\right)\mathclose{}^{x - 1} - \mathopen{}\left(1 - \pi\right)\mathclose{}^x
> && \text{(distribute)}
> \end{aligned}
> \tag{5}$$
>
> In the [sum](https://morrison-lab.github.io/mds/algebra-sums.html#def-summation) of these differences for $x = 1, \dots, w$, the power that one term subtracts is the power that the next term adds. Only the first power added and the last power subtracted are left:
>
> $$\begin{aligned}
> \sum_{x=1}^{w} \pi\cdot\mathopen{}\left(1 - \pi\right)\mathclose{}^{x - 1}
> &= \mathopen{}\left(1 - \pi\right)\mathclose{}^0 - \mathopen{}\left(1 - \pi\right)\mathclose{}^w
> && \text{(first minus last)}
> \\
> &= 1 - \mathopen{}\left(1 - \pi\right)\mathclose{}^w
> && \text{(zeroth power)}
> \end{aligned}
> \tag{6}$$
>
> The number $1 - \pi$ is [strictly](https://morrison-lab.github.io/mds/algebra-basics.html#def-strict-inequality) between $0$ and $1$, so $\mathopen{}\left(1 - \pi\right)\mathclose{}^w$ [converges](https://morrison-lab.github.io/mds/algebra-polynomials.html#def-convergent-sequence) to $0$ as $w$ grows. The [partial sums](https://morrison-lab.github.io/mds/algebra-polynomials.html#def-partial-sum) in [Equation 3](#eq-geometric-partial-sum) therefore [converge to](https://morrison-lab.github.io/mds/algebra-polynomials.html#def-convergent-sequence) $1$, and their [limit](https://morrison-lab.github.io/mds/calculus-derivatives.html#def-limit) is the [infinite sum](https://morrison-lab.github.io/mds/algebra-polynomials.html#def-infinite-sum) in [Equation 4](#eq-geometric-total).

> **NOTE:**
>
> **Example 2 (The first three probabilities for a fair coin)**
>
> For $\pi= \frac{1}{2}$ and $w = 3$, [Lemma 1](#lem-geometric-partial-sum) says that the first three [probabilities](probability-basics.llms.md#def-probability) add up to $1 - \mathopen{}\left(\frac{1}{2}\right)\mathclose{}^3 = \frac{7}{8}$. Adding them by hand gives the same number:
>
> $$\frac{1}{2} + \frac{1}{4} + \frac{1}{8} = \frac{7}{8}
> \tag{7}$$

# 2 The first success in independent trials

> **NOTE:**
>
> **Theorem 1 (The number of trials until the first success has a geometric distribution)**
>
> Let $B_1, B_2, \dots$ be [random variables](random-variables.llms.md#def-random-variable), each with the [Bernoulli distribution](random-variables.llms.md#def-bernoulli) $\operatorname{Ber}(\pi)$, where $\pi$ is [strictly](https://morrison-lab.github.io/mds/algebra-basics.html#def-strict-inequality) between $0$ and $1$. Suppose that $B_1, \dots, B_n$ are [independent](independence.llms.md#def-indpt) [for every](https://morrison-lab.github.io/mcs/chapters/predicates-quantifiers.html#def-universal-quantifier) [positive integer](https://morrison-lab.github.io/mcs/chapters/sets.html#def-positive-integer) $n$. Let $X$ be the number of the first trial that succeeds, and let $X$ be $0$ if no trial succeeds. A trial succeeds [if](https://morrison-lab.github.io/mcs/chapters/propositional-logic.html#def-implies) its variable is $1$. Then $X$ has the [geometric distribution](#def-geometric-dist) with success [probability](probability-basics.llms.md#def-probability) $\pi$:
>
> $${\Pr\mathopen{}\left(X = x\right)\mathclose{}} = \pi\cdot\mathopen{}\left(1 - \pi\right)\mathclose{}^{x - 1}, \quad x \in {\mathbb{Z}_{> 0}}
> \tag{8}$$

> **NOTE:**
>
> *Proof*. Let $x$ be a [positive integer](https://morrison-lab.github.io/mcs/chapters/sets.html#def-positive-integer). The first trial that succeeds is trial $x$ [exactly when](https://morrison-lab.github.io/mcs/chapters/propositional-logic.html#def-iff) the first $x - 1$ trials fail and trial $x$ succeeds:
>
> $$\begin{aligned}
> &{\Pr\mathopen{}\left(X = x\right)\mathclose{}}
> \\
> &= {\Pr\mathopen{}\left(B_1 = 0, \dots, B_{x - 1} = 0, B_x = 1\right)\mathclose{}}
> && \text{(definition of } X \text{)}
> \\
> &= {\Pr\mathopen{}\left(B_1 = 0\right)\mathclose{}} \cdots {\Pr\mathopen{}\left(B_{x - 1} = 0\right)\mathclose{}} \cdot{\Pr\mathopen{}\left(B_x = 1\right)\mathclose{}}
> && \text{(independence)}
> \\
> &= \mathopen{}\left(1 - \pi\right)\mathclose{}^{x - 1} \cdot\pi
> && \text{(Bernoulli distribution)}
> \\
> &= \pi\cdot\mathopen{}\left(1 - \pi\right)\mathclose{}^{x - 1}
> && \text{(reorder)}
> \end{aligned}
> \tag{9}$$
>
> [Lemma 1](#lem-geometric-partial-sum) shows that these [probabilities](probability-basics.llms.md#def-probability) add up to $1$, so $X = 0$ has probability $0$.

> **NOTE:**
>
> **Example 3 (Flipping a fair coin until the first head)**
>
> Flip a fair coin until it lands heads, and let $X$ be the number of flips. [Theorem 1](#thm-geometric-first-success) applies with $\pi= \frac{1}{2}$. Only one [sequence](https://morrison-lab.github.io/mcs/chapters/functions.html#def-sequence) of flips gives each value of $X$:
>
> - **One flip:** heads at once, with [probability](probability-basics.llms.md#def-probability) $\frac{1}{2}$.
> - **Two flips:** tails and then heads, with probability $\frac{1}{4}$.
> - **Three flips:** two tails and then heads, with probability $\frac{1}{8}$.
>
> Here both factors in [Equation 8](#eq-geometric-first-success) are [powers](https://morrison-lab.github.io/mds/algebra-basics.html#def-power) of one half:
>
> $${\Pr\mathopen{}\left(X = x\right)\mathclose{}} = \mathopen{}\left(\frac{1}{2}\right)\mathclose{}^{x}, \quad x \in {\mathbb{Z}_{> 0}}
> \tag{10}$$

# 3 Waiting longer

> **NOTE:**
>
> **Theorem 2 (The probability of a wait longer than a given number of trials is a power)**
>
> Let $X$ have the [geometric distribution](#def-geometric-dist) with success [probability](probability-basics.llms.md#def-probability) $\pi$. [For every](https://morrison-lab.github.io/mcs/chapters/predicates-quantifiers.html#def-universal-quantifier) [non-negative integer](https://morrison-lab.github.io/mcs/chapters/sets.html#def-nonnegative-integers) $w$, the probability that $X$ is more than $w$ is the $w$th [power](https://morrison-lab.github.io/mds/algebra-basics.html#def-power) of $1 - \pi$:
>
> $${\Pr\mathopen{}\left(X > w\right)\mathclose{}} = \mathopen{}\left(1 - \pi\right)\mathclose{}^w, \quad w \in {\mathbb{Z}_{\geq 0}}
> \tag{11}$$

> **NOTE:**
>
> *Proof*. For $w = 0$, both sides are $1$, because $X$ is a [positive integer](https://morrison-lab.github.io/mcs/chapters/sets.html#def-positive-integer) with [probability](probability-basics.llms.md#def-probability) $1$. For a positive integer $w$:
>
> $$\begin{aligned}
> {\Pr\mathopen{}\left(X > w\right)\mathclose{}}
> &= 1 - {\Pr\mathopen{}\left(X \le w\right)\mathclose{}}
> && \text{(complement rule)}
> \\
> &= 1 - \sum_{x=1}^{w} \pi\cdot\mathopen{}\left(1 - \pi\right)\mathclose{}^{x - 1}
> && \text{(add the masses)}
> \\
> &= 1 - \mathopen{}\left(1 - \mathopen{}\left(1 - \pi\right)\mathclose{}^w\right)\mathclose{}
> && \text{(first } w \text{ probabilities)}
> \\
> &= \mathopen{}\left(1 - \pi\right)\mathclose{}^w
> && \text{(simplify)}
> \end{aligned}
> \tag{12}$$
>
> The first line uses [Corollary: Complement rule](probability-basics.llms.md#cor-p-neg0), and the third uses [Lemma 1](#lem-geometric-partial-sum).

> **NOTE:**
>
> **Example 4 (More than ten choices before a European car)**
>
> In [Example 1](#exm-geometric-dist), $X$ is the number of cars chosen until the first European one. [Theorem 2](#thm-geometric-tail) gives the [probability](probability-basics.llms.md#def-probability) that ten choices are not enough:
>
> $$\begin{aligned}
> {\Pr\mathopen{}\left(X > 10\right)\mathclose{}}
> &= \mathopen{}\left(1 - \frac{68}{392}\right)\mathclose{}^{10}
> && \text{(} w = 10 \text{)}
> \\
> &\approx 0.149
> && \text{(evaluate)}
> \end{aligned}
> \tag{13}$$

> **NOTE:**
>
> **Definition 2 (Memoryless distribution of a number of trials)**
>
> Let $X$ be a [random variable](random-variables.llms.md#def-random-variable) whose values are [positive integers](https://morrison-lab.github.io/mcs/chapters/sets.html#def-positive-integer), such as a number of trials, with ${\Pr\mathopen{}\left(X > v\right)\mathclose{}} > 0$ [for every](https://morrison-lab.github.io/mcs/chapters/predicates-quantifiers.html#def-universal-quantifier) $v \in {\mathbb{Z}_{\geq 0}}$. The [distribution](random-variables.llms.md#def-distribution) of $X$ is **memoryless** if, [for all](https://morrison-lab.github.io/mcs/chapters/predicates-quantifiers.html#def-universal-quantifier) $v, w \in {\mathbb{Z}_{\geq 0}}$, the [conditional probability](probability-basics.llms.md#def-conditional-prob) that $X > v + w$, given that $X > v$, equals the [probability](probability-basics.llms.md#def-probability) ${\Pr\mathopen{}\left(X > w\right)\mathclose{}}$ [\[5\]](#ref-wikipedia_memorylessness), [\[6\]](#ref-wiktionary_memoryless):
>
> $${{\Pr\mathopen{}\left(X > v + w \mid X > v\right)\mathclose{}}} = {\Pr\mathopen{}\left(X > w\right)\mathclose{}} \quad \text{for all } v, w \in {\mathbb{Z}_{\geq 0}}
> \tag{14}$$

> **NOTE:**
>
> **Example 5 (Ten rolls without a six do not change the chances for the next rolls)**
>
> Roll a fair die again and again, with each roll [independent](independence.llms.md#def-indpt) of the others, and let $X$ be the number of the roll that first shows a six. [Theorem 1](#thm-geometric-first-success) shows that $X$ has the [geometric distribution](#def-geometric-dist) with success [probability](probability-basics.llms.md#def-probability) $\frac{1}{6}$. Suppose that the first ten rolls show no six. The [conditional probability](probability-basics.llms.md#def-conditional-prob) that the next three rolls also show no six is:
>
> $$\begin{aligned}
> {{\Pr\mathopen{}\left(X > 10 + 3 \mid X > 10\right)\mathclose{}}}
> &= \frac{{\Pr\mathopen{}\left(X > 13, \, X > 10\right)\mathclose{}}}{{\Pr\mathopen{}\left(X > 10\right)\mathclose{}}}
> && \text{(conditional probability)} \\
> &= \frac{{\Pr\mathopen{}\left(X > 13\right)\mathclose{}}}{{\Pr\mathopen{}\left(X > 10\right)\mathclose{}}}
> && \text{(same event)} \\
> &= \frac{\mathopen{}\left(5/6\right)\mathclose{}^{13}}{\mathopen{}\left(5/6\right)\mathclose{}^{10}}
> && \text{(}\href{#thm-geometric-tail}{\text{Theorem~2}}\text{)} \\
> &= \mathopen{}\left(\frac{5}{6}\right)\mathclose{}^3
> && \text{(cancel)} \\
> &= {\Pr\mathopen{}\left(X > 3\right)\mathclose{}}
> && \text{(}\href{#thm-geometric-tail}{\text{Theorem~2}}\text{)}
> \end{aligned}
> \tag{15}$$
>
> This number is about $0.579$. Before any roll, the [probability](probability-basics.llms.md#def-probability) that the first three rolls show no six is the same, as [Equation 14](#eq-def-memoryless) asks for $v = 10$ and $w = 3$. [Figure 2](#fig-memoryless) makes the same comparison for each $w$ from $0$ to $15$.
>
> > **NOTE:**
> >
> > Show code
> >
> > ``` downlit
> > failure_probability <- 5 / 6
> > rolls_so_far <- 10
> > wait_names <- c("new wait", "after ten rolls")
> >
> > waits <-
> >   tibble::tibble(further_rolls = 0:15) |>
> >   dplyr::mutate(
> >     total_rolls = rolls_so_far + further_rolls,
> >     `new wait` = failure_probability^further_rolls,
> >     total_wait = failure_probability^total_rolls,
> >     `after ten rolls` = total_wait / failure_probability^rolls_so_far
> >   ) |>
> >   tidyr::pivot_longer(
> >     cols = dplyr::all_of(wait_names),
> >     names_to = "Wait",
> >     values_to = "probability"
> >   )
> >
> > further_label <- "Number of further rolls (w)"
> > longer_label <- "Probability of a longer wait"
> > wait_shapes <- c(
> >   "new wait" = 1,
> >   "after ten rolls" = 16
> > )
> > wait_sizes <- c(
> >   "new wait" = 4,
> >   "after ten rolls" = 1.5
> > )
> >
> > waits_plot <-
> >   waits |>
> >   ggplot2::ggplot() +
> >   ggplot2::aes(
> >     x = further_rolls,
> >     y = probability,
> >     shape = Wait,
> >     size = Wait
> >   ) +
> >   ggplot2::geom_point() +
> >   ggplot2::expand_limits(y = 0) +
> >   ggplot2::scale_shape_manual(values = wait_shapes) +
> >   ggplot2::scale_size_manual(values = wait_sizes) +
> >   ggplot2::labs(
> >     x = further_label,
> >     y = longer_label
> >   ) +
> >   ggplot2::theme(legend.position = "bottom")
> >
> > print(waits_plot)
> > ```
> >
> > [![Sixteen open circles, for a new wait, that fall from 1 at 0 to about 0.06 at 15. Each circle has a small dot, for the wait after ten rolls, at its center.](geometric-distribution_files/figure-html/unnamed-chunk-4-1.png)](geometric-distribution_files/figure-html/unnamed-chunk-4-1.png "Figure 2: The probability that a wait for a six lasts more than w further rolls, for a new wait and after ten rolls without a six")
> >
> > Figure 2: The [probability](probability-basics.llms.md#def-probability) that a wait for a six lasts more than $w$ further rolls, for a new wait and after ten rolls without a six

> **NOTE:**
>
> **Theorem 3 (The geometric distribution is memoryless)**
>
> Let $X$ have the [geometric distribution](#def-geometric-dist) with success [probability](probability-basics.llms.md#def-probability) $\pi$. The [distribution](random-variables.llms.md#def-distribution) of $X$ is [memoryless](#def-memoryless). That is, [for all](https://morrison-lab.github.io/mcs/chapters/predicates-quantifiers.html#def-universal-quantifier) [non-negative integers](https://morrison-lab.github.io/mcs/chapters/sets.html#def-nonnegative-integers) $v$ and $w$, given that the first $v$ trials failed, the [conditional probability](probability-basics.llms.md#def-conditional-prob) of waiting more than $w$ further trials is the probability of waiting more than $w$ trials from the start:
>
> $${{\Pr\mathopen{}\left(X > v + w \mid X > v\right)\mathclose{}}} = {\Pr\mathopen{}\left(X > w\right)\mathclose{}}
> \tag{16}$$

> **NOTE:**
>
> *Proof*. [Theorem 2](#thm-geometric-tail) gives ${\Pr\mathopen{}\left(X > v\right)\mathclose{}} = \mathopen{}\left(1 - \pi\right)\mathclose{}^v$, which is positive, so the [conditional probability](probability-basics.llms.md#def-conditional-prob) is defined.
>
> $$\begin{aligned}
> &{{\Pr\mathopen{}\left(X > v + w \mid X > v\right)\mathclose{}}}
> \\
> &= \frac{{\Pr\mathopen{}\left(X > v + w, \ X > v\right)\mathclose{}}}{{\Pr\mathopen{}\left(X > v\right)\mathclose{}}}
> && \text{(conditional probability)}
> \\
> &= \frac{{\Pr\mathopen{}\left(X > v + w\right)\mathclose{}}}{{\Pr\mathopen{}\left(X > v\right)\mathclose{}}}
> && \text{(} X > v \text{ whenever } X > v + w \text{)}
> \\
> &= \frac{\mathopen{}\left(1 - \pi\right)\mathclose{}^{v + w}}{\mathopen{}\left(1 - \pi\right)\mathclose{}^v}
> && \text{(wait longer than } v + w \text{ and } v \text{)}
> \\
> &= \mathopen{}\left(1 - \pi\right)\mathclose{}^w
> && \text{(divide powers)}
> \\
> &= {\Pr\mathopen{}\left(X > w\right)\mathclose{}}
> && \text{(wait longer than } w \text{)}
> \end{aligned}
> \tag{17}$$

> **NOTE:**
>
> **Example 6 (Nine tails in a row do not make heads more likely)**
>
> Flip a fair coin until the first head, as in [Example 3](#exm-geometric-first-success), and suppose that the first nine flips were all tails. [Theorem 3](#thm-geometric-memoryless) with $v = 9$ and $w = 1$ gives the [probability](probability-basics.llms.md#def-probability) that the tenth flip is a tail too:
>
> $$\begin{aligned}
> {{\Pr\mathopen{}\left(X > 10 \mid X > 9\right)\mathclose{}}}
> &= {\Pr\mathopen{}\left(X > 1\right)\mathclose{}}
> && \text{(memoryless)}
> \\
> &= \frac{1}{2}
> && \text{(wait longer than } 1 \text{)}
> \end{aligned}
> \tag{18}$$
>
> The nine tails change nothing: the next flip is still as likely to be heads as tails.

# 4 Mean and variance

> **NOTE:**
>
> **Theorem 4 (The mean of a geometric distribution is one divided by its success probability)**
>
> Let $X$ have the [geometric distribution](#def-geometric-dist) with success [probability](probability-basics.llms.md#def-probability) $\pi$. The [expectation of](expectation.llms.md#def-expectation) $X$ is one divided by the success probability $\pi$:
>
> $${\mathbb{E}\mathopen{}\left[X\right]\mathclose{}} = \frac{1}{\pi}
> \tag{19}$$

> **NOTE:**
>
> *Proof*. A [positive integer](https://morrison-lab.github.io/mcs/chapters/sets.html#def-positive-integer) $x$ is the number of [integers](https://morrison-lab.github.io/mcs/chapters/sets.html#def-integers) $w$ from $0$ to $x - 1$. So the [sum](https://morrison-lab.github.io/mds/algebra-sums.html#def-summation) that defines the [expectation](expectation.llms.md#def-expectation) is a double sum. Its terms are non-negative, so [Tonelli’s theorem](https://morrison-lab.github.io/mds/calculus-double-integrals.html#thm-tonelli-measure) lets us add them in the other order:
>
> $$\begin{aligned}
> {\mathbb{E}\mathopen{}\left[X\right]\mathclose{}}
> &= \sum_{x=1}^{\infty} x \cdot{\Pr\mathopen{}\left(X = x\right)\mathclose{}}
> && \text{(definition of expectation)}
> \\
> &= \sum_{x=1}^{\infty} \sum_{w = 0}^{x - 1} {\Pr\mathopen{}\left(X = x\right)\mathclose{}}
> && \text{(} x \text{ equal terms)}
> \\
> &= \sum_{w = 0}^{\infty} \sum_{x = w + 1}^{\infty} {\Pr\mathopen{}\left(X = x\right)\mathclose{}}
> && \text{(Tonelli's theorem)}
> \\
> &= \sum_{w = 0}^{\infty} {\Pr\mathopen{}\left(X > w\right)\mathclose{}}
> && \text{(add the masses)}
> \end{aligned}
> \tag{20}$$
>
> [Theorem 2](#thm-geometric-tail) gives each of these [probabilities](probability-basics.llms.md#def-probability):
>
> $$\begin{aligned}
> \sum_{w = 0}^{\infty} {\Pr\mathopen{}\left(X > w\right)\mathclose{}}
> &= \sum_{w = 0}^{\infty} \mathopen{}\left(1 - \pi\right)\mathclose{}^w
> && \text{(wait longer than } w \text{)}
> \\
> % <!-- check-macro-expansions: allow: the exponent belongs to each term, so sumtof does not fit -->
> &= \sum_{x=1}^{\infty} \mathopen{}\left(1 - \pi\right)\mathclose{}^{x - 1}
> && \text{(} x = w + 1 \text{)}
> \\
> &= \frac{1}{\pi} \cdot\sum_{x=1}^{\infty} \pi\cdot\mathopen{}\left(1 - \pi\right)\mathclose{}^{x - 1}
> && \text{(multiply and divide by } \pi\text{)}
> \\
> &= \frac{1}{\pi}
> && \text{(the probabilities add up to } 1 \text{)}
> \end{aligned}
> \tag{21}$$
>
> The last line uses [Lemma 1](#lem-geometric-partial-sum).

> **NOTE:**
>
> **Example 7 (A European car takes almost six choices on average)**
>
> In [Example 1](#exm-geometric-dist), the success [probability](probability-basics.llms.md#def-probability) is $\frac{68}{392}$. [Theorem 4](#thm-geometric-mean) gives the [expectation of](expectation.llms.md#def-expectation) the number of choices $X$:
>
> $$\begin{aligned}
> {\mathbb{E}\mathopen{}\left[X\right]\mathclose{}}
> &= \frac{392}{68}
> && \text{(one over } \pi\text{)}
> \\
> &\approx 5.76
> && \text{(evaluate)}
> \end{aligned}
> \tag{22}$$

> **NOTE:**
>
> **Exercise 1 (Finding the expected number of rolls until every face has shown)**
>
> Roll a fair die until each of its six faces has shown at least once.
>
> What is the [expected](expectation.llms.md#def-expectation) number of rolls?

> **NOTE:**
>
> *Solution 1*.
>
> No face has shown before roll $1$, so that roll always shows a new face. For $k = 2, \ldots, 6$, let $T_k$ be the number of rolls from just after new face number $k - 1$ up to and including new face number $k$. Then the number of rolls until every face has shown is $1 + \sum_{k = 2}^{6} T_k$.
>
> Suppose that new face number $k - 1$ shows on roll $t$, and fix which faces have shown by then. The other $7 - k$ faces are still missing. Each later roll shows a missing face with [probability](probability-basics.llms.md#def-probability) $\frac{7 - k}{6}$. The later rolls are [independent](independence.llms.md#def-indpt) of each other and of the first $t$ rolls. Count roll $t + 1$ as the first trial, and count a missing face as a success. [Theorem 1](#thm-geometric-first-success) then shows that, given the first $t$ rolls, $T_k$ has the [geometric distribution](#def-geometric-dist) with success probability $\frac{7 - k}{6}$. This success probability is the same [for all](https://morrison-lab.github.io/mcs/chapters/predicates-quantifiers.html#def-universal-quantifier) $t$, whatever the first $t$ rolls show, so $T_k$ also has this geometric distribution when nothing is given.
>
> The [expected](expectation.llms.md#def-expectation) number of rolls is:
>
> $$\begin{aligned}
> {\mathbb{E}\mathopen{}\left[1 + \sum_{k = 2}^{6} T_k\right]\mathclose{}}
> &= 1 + \sum_{k = 2}^{6} {\mathbb{E}\mathopen{}\left[T_k\right]\mathclose{}}
> && \text{(linearity)} \\
> &= 1 + \sum_{k = 2}^{6} \frac{6}{7 - k}
> && \text{(}\href{#thm-geometric-mean}{\text{Theorem~4}}\text{)} \\
> &= 1 + \frac{6}{5} + \frac{6}{4} + 2 + 3 + 6
> && \text{(write out the terms)} \\
> &= 14.7
> && \text{(add)}
> \end{aligned}
> \tag{23}$$
>
> The first equality uses the [linearity of expectation](expectation.llms.md#thm-linearity-expectation).
>
> The last new face alone takes six rolls on average.

> **NOTE:**
>
> **Theorem 5 (The variance of a geometric distribution is the failure probability over the squared success probability)**
>
> Let $X$ have the [geometric distribution](#def-geometric-dist) with success [probability](probability-basics.llms.md#def-probability) $\pi$. The [variance](variance-covariance.llms.md#def-variance) of $X$ is the failure probability $1 - \pi$ divided by the [square](https://morrison-lab.github.io/mds/algebra-basics.html#def-square) of the success probability $\pi$:
>
> $${\operatorname{Var}\mathopen{}\left(X\right)\mathclose{}} = \frac{1 - \pi}{\pi^2}
> \tag{24}$$

> **NOTE:**
>
> *Proof*. The [integers](https://morrison-lab.github.io/mcs/chapters/sets.html#def-integers) from $0$ to $x - 1$ add up to $\frac{x (x - 1)}{2}$, so $x (x - 1)$ is twice their [sum](https://morrison-lab.github.io/mds/algebra-sums.html#def-summation). [LOTUS](expectation.llms.md#thm-lotus) and the same change of order as in the [proof](https://morrison-lab.github.io/mcs/chapters/direct-proof.html#def-proof) of [Theorem 4](#thm-geometric-mean) give:
>
> $$\begin{aligned}
> {\mathbb{E}\mathopen{}\left[X (X - 1)\right]\mathclose{}}
> &= \sum_{x=1}^{\infty} x (x - 1) \cdot{\Pr\mathopen{}\left(X = x\right)\mathclose{}}
> && \text{(LOTUS)}
> \\
> &= 2 \cdot\sum_{x=1}^{\infty} \sum_{w = 0}^{x - 1} w \cdot{\Pr\mathopen{}\left(X = x\right)\mathclose{}}
> && \text{(twice the sum)}
> \\
> &= 2 \cdot\sum_{w = 0}^{\infty} \sum_{x = w + 1}^{\infty} w \cdot{\Pr\mathopen{}\left(X = x\right)\mathclose{}}
> && \text{(Tonelli's theorem)}
> \\
> &= 2 \cdot\sum_{w = 0}^{\infty} w \cdot{\Pr\mathopen{}\left(X > w\right)\mathclose{}}
> && \text{(add the masses)}
> \end{aligned}
> \tag{25}$$
>
> The term for $w = 0$ is $0$. The other terms are multiples of the terms of ${\mathbb{E}\mathopen{}\left[X\right]\mathclose{}}$:
>
> $$\begin{aligned}
> &2 \cdot\sum_{w=1}^{\infty} w \cdot{\Pr\mathopen{}\left(X > w\right)\mathclose{}}
> \\
> &= 2 \cdot\sum_{w=1}^{\infty} w \cdot\mathopen{}\left(1 - \pi\right)\mathclose{}^w
> && \text{(wait longer than } w \text{)}
> \\
> &= \frac{2 \mathopen{}\left(1 - \pi\right)\mathclose{}}{\pi} \cdot\sum_{w=1}^{\infty} w \cdot\pi\cdot\mathopen{}\left(1 - \pi\right)\mathclose{}^{w - 1}
> && \text{(factor)}
> \\
> &= \frac{2 \mathopen{}\left(1 - \pi\right)\mathclose{}}{\pi} \cdot{\mathbb{E}\mathopen{}\left[X\right]\mathclose{}}
> && \text{(definition of expectation)}
> \\
> &= \frac{2 \mathopen{}\left(1 - \pi\right)\mathclose{}}{\pi^2}
> && \text{(mean } 1 / \pi\text{)}
> \end{aligned}
> \tag{26}$$
>
> Since $X^2 = X (X - 1) + X$, [Theorem: Simplified expression for variance](variance-covariance.llms.md#thm-variance) and [linearity of expectation](expectation.llms.md#thm-linearity-expectation) give:
>
> $$\begin{aligned}
> {\operatorname{Var}\mathopen{}\left(X\right)\mathclose{}}
> &= {\mathbb{E}\mathopen{}\left[X^2\right]\mathclose{}} - {\mathopen{}\left({\mathbb{E}\mathopen{}\left[X\right]\mathclose{}}\right)\mathclose{}}^{2}
> && \text{(simplified variance)}
> \\
> &= {\mathbb{E}\mathopen{}\left[X (X - 1)\right]\mathclose{}} + {\mathbb{E}\mathopen{}\left[X\right]\mathclose{}} - {\mathopen{}\left({\mathbb{E}\mathopen{}\left[X\right]\mathclose{}}\right)\mathclose{}}^{2}
> && \text{(linearity)}
> \\
> &= \frac{2 \mathopen{}\left(1 - \pi\right)\mathclose{}}{\pi^2} + \frac{1}{\pi} - \frac{1}{\pi^2}
> && \text{(substitute)}
> \\
> &= \frac{2 - 2 \pi+ \pi- 1}{\pi^2}
> && \text{(common denominator)}
> \\
> &= \frac{1 - \pi}{\pi^2}
> && \text{(simplify)}
> \end{aligned}
> \tag{27}$$

> **NOTE:**
>
> **Example 8 (The number of choices varies almost as much as its own mean)**
>
> [Theorem 5](#thm-geometric-variance) gives the [variance](variance-covariance.llms.md#def-variance) of the number of choices $X$ in [Example 7](#exm-geometric-mean):
>
> $$\begin{aligned}
> {\operatorname{Var}\mathopen{}\left(X\right)\mathclose{}}
> &= \mathopen{}\left(1 - \frac{68}{392}\right)\mathclose{} \cdot\mathopen{}\left(\frac{392}{68}\right)\mathclose{}^2
> && \text{(substitute)}
> \\
> &\approx 27.47
> && \text{(evaluate)}
> \end{aligned}
> \tag{28}$$
>
> The [standard deviation](variance-covariance.llms.md#def-sd) is the [square root](https://morrison-lab.github.io/mds/algebra-basics.html#def-square-root) of the variance, about $5.24$ choices. The standard deviation is close to the mean, $5.76$ choices.

# 5 Entropy of the wait

> **NOTE:**
>
> **Theorem 6 (The entropy of a geometric distribution is its mean times the entropy of one trial)**
>
> Let $X$ have the [geometric distribution](#def-geometric-dist) with success [probability](probability-basics.llms.md#def-probability) $\pi$, and let $B$ have the [Bernoulli distribution](random-variables.llms.md#def-bernoulli) $\operatorname{Ber}(\pi)$. The [entropy](entropy.llms.md#def-entropy) of $X$ is the [expectation of](expectation.llms.md#def-expectation) the number of trials times the entropy of one trial:
>
> $${\mathbb{H}\mathopen{}\left(X\right)\mathclose{}} = {\mathbb{E}\mathopen{}\left[X\right]\mathclose{}} \cdot{\mathbb{H}\mathopen{}\left(B\right)\mathclose{}}
> \tag{29}$$

> **NOTE:**
>
> *Proof*. The [surprisal](entropy.llms.md#def-surprisal) of a value $x$ is:
>
> $$\begin{aligned}
> {\mathbb{s}\mathopen{}\left(x\right)\mathclose{}}
> &= -\log \mathopen{}\left(\pi\cdot\mathopen{}\left(1 - \pi\right)\mathclose{}^{x - 1}\right)\mathclose{}
> && \text{(definition of surprisal)}
> \\
> &= -\log \pi- (x - 1) \log \mathopen{}\left(1 - \pi\right)\mathclose{}
> && \text{(logarithm of a product)}
> \end{aligned}
> \tag{30}$$
>
> [Linearity of expectation](expectation.llms.md#thm-linearity-expectation) and [Theorem 4](#thm-geometric-mean) then give:
>
> $$\begin{aligned}
> {\mathbb{H}\mathopen{}\left(X\right)\mathclose{}}
> &= {\mathbb{E}\mathopen{}\left[{\mathbb{s}\mathopen{}\left(X\right)\mathclose{}}\right]\mathclose{}}
> && \text{(definition of entropy)}
> \\
> &= -\log \pi- \mathopen{}\left({\mathbb{E}\mathopen{}\left[X\right]\mathclose{}} - 1\right)\mathclose{} \log \mathopen{}\left(1 - \pi\right)\mathclose{}
> && \text{(linearity)}
> \\
> &= -\log \pi- \mathopen{}\left(\frac{1}{\pi} - 1\right)\mathclose{} \log \mathopen{}\left(1 - \pi\right)\mathclose{}
> && \text{(mean } 1 / \pi\text{)}
> \\
> &= \frac{1}{\pi} \cdot\mathopen{}\left(-\pi\log \pi- \mathopen{}\left(1 - \pi\right)\mathclose{} \log \mathopen{}\left(1 - \pi\right)\mathclose{}\right)\mathclose{}
> && \text{(factor)}
> \\
> &= \frac{1}{\pi} \cdot{\mathbb{H}\mathopen{}\left(B\right)\mathclose{}}
> && \text{(entropy of } B \text{)}
> \\
> &= {\mathbb{E}\mathopen{}\left[X\right]\mathclose{}} \cdot{\mathbb{H}\mathopen{}\left(B\right)\mathclose{}}
> && \text{(mean } 1 / \pi\text{)}
> \end{aligned}
> \tag{31}$$
>
> The fifth line uses [Theorem: Entropy of a discrete random variable](entropy.llms.md#thm-entropy-discrete), applied to the two values of $B$.

> **NOTE:**
>
> **Example 9 (The wait for the first head has an entropy of two bits)**
>
> Flip a fair coin until the first head, as in [Example 3](#exm-geometric-first-success). [Example: Entropy of a coin flip](entropy.llms.md#exm-entropy-coin) shows that one flip $B$ has an [entropy](entropy.llms.md#def-entropy) of $1$ [bit](https://morrison-lab.github.io/itds/entropy.html#def-bit). The [expectation of](expectation.llms.md#def-expectation) the number of flips $X$ is $2$, because $\frac{1}{\pi} = 2$. [Theorem 6](#thm-geometric-entropy) multiplies the two numbers:
>
> $$\begin{aligned}
> {\mathbb{H}\mathopen{}\left(X\right)\mathclose{}}
> &= {\mathbb{E}\mathopen{}\left[X\right]\mathclose{}} \cdot{\mathbb{H}\mathopen{}\left(B\right)\mathclose{}}
> && \text{(geometric entropy)}
> \\
> &= 2 \cdot 1 \text{ bit}
> && \text{(substitute)}
> \\
> &= 2 \text{ bits}
> && \text{(multiply)}
> \end{aligned}
> \tag{32}$$
>
> [Figure 3](#fig-geometric-entropy) shows the [entropy](entropy.llms.md#def-entropy) for success [probabilities](probability-basics.llms.md#def-probability) from $0.02$ up. A rare success has a long wait whose length varies a lot, so its entropy is large. A success that is almost certain has a wait that is almost always one trial, so its entropy is close to $0$.
>
> Show code
>
> ``` downlit
> success_grid <- seq(0.02, 0.995, by = 0.005)
>
> geometric_entropy <-
>   tibble::tibble(success = success_grid) |>
>   dplyr::mutate(
>     failure = 1 - success,
>     success_bits = -log2(success),
>     failure_bits = -log2(failure),
>     trial_entropy = success * success_bits + failure * failure_bits,
>     wait_entropy = trial_entropy / success
>   )
> fair_coin <- tibble::tibble(
>   success = 0.5,
>   wait_entropy = 2
> )
> success_label <- "Success probability"
> wait_entropy_label <- "Entropy of the wait (bits)"
>
> entropy_plot <-
>   geometric_entropy |>
>   ggplot2::ggplot() +
>   ggplot2::aes(
>     x = success,
>     y = wait_entropy
>   ) +
>   ggplot2::geom_line() +
>   ggplot2::geom_point(
>     data = fair_coin,
>     size = 3
>   ) +
>   ggplot2::labs(
>     x = success_label,
>     y = wait_entropy_label
>   )
>
> print(entropy_plot)
> ```
>
> > **NOTE:**
> >
> > [![A curve that falls from about 7 bits at success probability 0.02 to 0 at success probability 1. A dot on the curve marks 2 bits at success probability 0.5.](geometric-distribution_files/figure-html/fig-geometric-entropy-1.png)](geometric-distribution_files/figure-html/fig-geometric-entropy-1.png "Figure 3: Entropy of the geometric distribution, in bits, against the success probability. The dot marks a fair coin")
> >
> > Figure 3: Entropy of the geometric distribution, in bits, against the success probability. The dot marks a fair coin

# Definitions on this page

- [Definition 1 (Geometric distribution)](#def-geometric-dist)
- [Definition 2 (Memoryless distribution of a number of trials)](#def-memoryless)

# References

\[1\]

Wikipedia contributors, “Geometric distribution — Wikipedia, the free encyclopedia.” 2026. Available: <https://en.wikipedia.org/wiki/Geometric_distribution>

\[2\]

Wiktionary contributors, “Geometric distribution — Wiktionary, the free dictionary.” 2026. Available: <https://en.wiktionary.org/wiki/geometric_distribution>

\[3\]

G. Casella and R. Berger, *Statistical inference*, 2nd ed. Cengage Learning, 2002. Available: <https://www.cengage.com/c/statistical-inference-2e-casella-berger/9780534243128/>

\[4\]

G. James, D. Witten, T. Hastie, and R. Tibshirani, *An introduction to statistical learning: With applications in R*, 2nd ed. Springer, 2021. doi: [10.1007/978-1-0716-1418-1](https://doi.org/10.1007/978-1-0716-1418-1).

\[5\]

Wikipedia contributors, “Memorylessness — Wikipedia, the free encyclopedia.” 2027. Available: <https://en.wikipedia.org/wiki/Memorylessness>

\[6\]

Wiktionary contributors, “Memoryless — Wiktionary, the free dictionary.” 2027. Available: <https://en.wiktionary.org/wiki/memoryless>

Back to top
