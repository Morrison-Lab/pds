# Counting rare events with the Poisson distribution

Code

Published

Last modified: 2027-01-01 21:26:18 (PST)

Each of many [independent](independence.llms.md#def-indpt) [events](probability-basics.llms.md#def-event) is rare, and we count the ones that happen. The count is close to a variable with a [Poisson distribution](distributions.llms.md#def-poisson), and the error has a simple [upper bound](https://morrison-lab.github.io/mds/algebra-convexity.html#def-upper-bound).

# 1 One rare event

> **NOTE:**
>
> **Exercise 1 (A rare event that copies a Poisson count)**
>
> Let $N$ have the [Poisson distribution](distributions.llms.md#def-poisson) with [mean](expectation.llms.md#def-expectation) $\tfrac{1}{10}$. Let $X$ be $0$ when $N = 0$, and let $X$ be $1$ when $N \ge 1$.
>
> What is the [probability](probability-basics.llms.md#def-probability) that $X = 1$?

> **NOTE:**
>
> *Solution 1*.
>
> $X$ is $1$ [exactly when](https://morrison-lab.github.io/mcs/chapters/propositional-logic.html#def-iff) $N$ is not $0$:
>
> $$\begin{aligned}
> {\Pr\mathopen{}\left(X = 1\right)\mathclose{}}
> &= 1 - {\Pr\mathopen{}\left(N = 0\right)\mathclose{}}
> && \text{(complement)} \\
> &= 1 - \text{e}^{-\frac{1}{10}}
> && \text{(Poisson mass function)} \\
> &\approx 0.0952
> && \text{(round)}
> \end{aligned}
> \tag{1}$$
>
> The [probability](probability-basics.llms.md#def-probability) is about $0.0952$. It is a little less than $\tfrac{1}{10}$, the [mean](expectation.llms.md#def-expectation) of $N$.

> **NOTE:**
>
> **Theorem 1 (A rare event and a Poisson count can be linked so that they rarely differ)**
>
> Let $\pi\in (0, 1]$. The [distributions](random-variables.llms.md#def-distribution) $\operatorname{Ber}(\pi)$ and $\operatorname{Pois}(\pi)$ have a [coupling](wasserstein-distance.llms.md#def-coupling) whose two variables $X$ and $N$ differ with [probability](probability-basics.llms.md#def-probability) at most $\pi^2$ [\[1, pp. 302–303\]](#ref-billingsley1995probability):
>
> $${\Pr\mathopen{}\left(X \ne N\right)\mathclose{}} = \pi\, \mathopen{}\left(1 - \text{e}^{-\pi}\right)\mathclose{} \le \pi^2
> \tag{2}$$

> **NOTE:**
>
> *Proof*. **The [coupling](wasserstein-distance.llms.md#def-coupling).** Give these [probabilities](probability-basics.llms.md#def-probability) to the values of $X$ and $N$, where $k$ is any [positive integer](https://morrison-lab.github.io/mcs/chapters/sets.html#def-positive-integer):
>
> $$\begin{aligned}
> {\Pr\mathopen{}\left(X = 0, \ N = 0\right)\mathclose{}} &\stackrel{\text{def}}{=}1 - \pi\\
> {\Pr\mathopen{}\left(X = 1, \ N = 0\right)\mathclose{}} &\stackrel{\text{def}}{=}\text{e}^{-\pi} - (1 - \pi) \\
> {\Pr\mathopen{}\left(X = 0, \ N = k\right)\mathclose{}} &\stackrel{\text{def}}{=}0 \\
> {\Pr\mathopen{}\left(X = 1, \ N = k\right)\mathclose{}} &\stackrel{\text{def}}{=}\frac{\pi^k \, \text{e}^{-\pi}}{k!}
> \end{aligned}
> \tag{3}$$
>
> **No probability is negative.** Only the second one, for $X = 1$ and $N = 0$, needs a reason. For $t \ge 0$, $\text{e}^{-t}$ is at most $1$, so its [integral](https://morrison-lab.github.io/mds/measures-integrals.html#def-integral) from $0$ to $\pi$ is at most $\pi$:
>
> $$\begin{aligned}
> 1 - \text{e}^{-\pi}
> &= \int_0^{\pi} \text{e}^{-t} \, dt
> && \text{(integrate)} \\
> &\le \pi
> && \text{(} \text{e}^{-t} \le 1 \text{)}
> \end{aligned}
> \tag{4}$$
>
> So $\text{e}^{-\pi}$ is at least $1 - \pi$, and the second probability is at least $0$.
>
> **The [distributions](random-variables.llms.md#def-distribution) of** $X$ and $N$. Add the probabilities in [Equation 3](#eq-bernoulli-poisson-joint) that share a value:
>
> - For $N = 0$, the first two add up to $\text{e}^{-\pi}$, which is the [Poisson](distributions.llms.md#def-poisson) probability of $0$.
> - For $N = k$, the last two add up to the Poisson probability of $k$.
> - For $X = 0$, the first one and the zeros add up to $1 - \pi$.
>
> The Poisson probabilities add up to $1$, so $X = 1$ has the rest of the probability, $\pi$.
>
> **How often** $X$ and $N$ differ. They agree when both are $0$ or both are $1$:
>
> $$\begin{aligned}
> {\Pr\mathopen{}\left(X \ne N\right)\mathclose{}}
> &= 1 - {\Pr\mathopen{}\left(X = 0, \ N = 0\right)\mathclose{}} - {\Pr\mathopen{}\left(X = 1, \ N = 1\right)\mathclose{}}
> && \text{(complement)} \\
> &= 1 - (1 - \pi) - \pi\, \text{e}^{-\pi}
> && \text{(}\href{#eq-bernoulli-poisson-joint}{\text{Equation~3}}\text{)} \\
> &= \pi\, \mathopen{}\left(1 - \text{e}^{-\pi}\right)\mathclose{}
> && \text{(factor out } \pi\text{)} \\
> &\le \pi^2
> && \text{(}\href{#eq-one-minus-exp-bound}{\text{Equation~4}}\text{)}
> \end{aligned}
> \tag{5}$$

> **NOTE:**
>
> **Example 1 (An event with probability one in ten passes for a Poisson count 99 times in 100)**
>
> Let $\pi= \tfrac{1}{10}$. [Figure 1](#fig-bernoulli-poisson-coupling) shows the [coupling](wasserstein-distance.llms.md#def-coupling) of [Theorem 1](#thm-bernoulli-poisson-coupling). Its two variables rarely differ:
>
> $$\begin{aligned}
> {\Pr\mathopen{}\left(X \ne N\right)\mathclose{}}
> &= \tfrac{1}{10} \, \mathopen{}\left(1 - \text{e}^{-\frac{1}{10}}\right)\mathclose{}
> && \text{(}\href{#eq-bernoulli-poisson-coupling}{\text{Equation~2}}\text{)} \\
> &\approx 0.0095
> && \text{(round)}
> \end{aligned}
> \tag{6}$$
>
> This [probability](probability-basics.llms.md#def-probability) is below $\pi^2 = 0.01$.
>
> The variable $X$ of [Exercise 1](#exr-rare-event-count) is $1$ a little too rarely. The coupling corrects it: when $N = 0$, $X$ is sometimes $1$.
>
> > **NOTE:**
> >
> > Show code
> >
> > ``` downlit
> > event_prob <- 0.1
> >
> > agree_colors <- c("grey90", "skyblue3")
> >
> > linked <-
> >   tidyr::expand_grid(
> >     event = 0:1,
> >     count = 0:3
> >   ) |>
> >   dplyr::mutate(
> >     poisson_prob = stats::dpois(
> >       count,
> >       lambda = event_prob
> >     ),
> >     joint_prob = dplyr::case_when(
> >       event == 0 & count == 0 ~ 1 - event_prob,
> >       event == 0 ~ 0,
> >       count == 0 ~ poisson_prob - (1 - event_prob),
> >       .default = poisson_prob
> >     ),
> >     cell = sprintf("%.4f", joint_prob),
> >     agree = event == count,
> >     event = factor(
> >       event,
> >       levels = c("1", "0")
> >     )
> >   )
> >
> > count_label <- "Poisson count (N)"
> > event_label <- "Event (X)"
> >
> > linked_plot <-
> >   linked |>
> >   ggplot2::ggplot() +
> >   ggplot2::aes(
> >     x = count,
> >     y = event
> >   ) +
> >   ggplot2::geom_tile(
> >     mapping = ggplot2::aes(fill = agree),
> >     color = "white",
> >     linewidth = 1
> >   ) +
> >   ggplot2::geom_text(mapping = ggplot2::aes(label = cell)) +
> >   ggplot2::scale_fill_manual(values = agree_colors) +
> >   ggplot2::labs(
> >     x = count_label,
> >     y = event_label
> >   ) +
> >   ggplot2::theme(legend.position = "none")
> >
> > print(linked_plot)
> > ```
> >
> > [![A table with two rows for the event and four columns for the Poisson count from 0 to 3. In the row for 0, the count 0 has 0.9000 and the other counts have 0. In the row for 1, the counts 0 to 3 have 0.0048, 0.0905, 0.0045, and 0.0002.](poisson-approximation_files/figure-html/unnamed-chunk-1-1.png)](poisson-approximation_files/figure-html/unnamed-chunk-1-1.png "Figure 1: Joint probabilities of an event with probability \tfrac{1}{10} and its Poisson count. The two variables agree in the two dark cells. Counts above 3 together have a probability below 0.00001.")
> >
> > Figure 1: [Joint probabilities](joint-conditional.llms.md#def-joint-pmf) of an [event](probability-basics.llms.md#def-event) with [probability](probability-basics.llms.md#def-probability) $\tfrac{1}{10}$ and its [Poisson](distributions.llms.md#def-poisson) count. The two variables agree in the two dark cells. Counts above 3 together have a probability below 0.00001.

# 2 Many rare events

> **NOTE:**
>
> **Exercise 2 (A message with a few flipped bits)** A message has $1000$ [bits](https://morrison-lab.github.io/mcs/chapters/divisibility.html#def-binary-digit). A noisy channel flips each bit with [probability](probability-basics.llms.md#def-probability) $\tfrac{1}{500}$, [independently](independence.llms.md#def-indpt) of the others. Link each bit to a [Poisson](distributions.llms.md#def-poisson) count of its own, as in [Theorem 1](#thm-bernoulli-poisson-coupling): the count usually equals $1$ if the bit flips and $0$ if it does not. The $1000$ linked pairs are independent.
>
> Show that the number of flipped bits equals the [sum](https://morrison-lab.github.io/mds/algebra-sums.html#def-summation) of the $1000$ counts with probability at least $0.996$.

> **NOTE:**
>
> *Solution 2*.
>
> Let $X_i$ be $1$ if [bit](https://morrison-lab.github.io/mcs/chapters/divisibility.html#def-binary-digit) $i$ flips and $0$ if it does not. Let $N_i$ be the [Poisson](distributions.llms.md#def-poisson) count of bit $i$. If the two [sums](https://morrison-lab.github.io/mds/algebra-sums.html#def-summation) differ, then $X_i$ and $N_i$ differ for at least one $i$. The [union bound](almost-sure-convergence.llms.md#thm-countable-union-bound) takes a [sequence](https://morrison-lab.github.io/mcs/chapters/functions.html#def-sequence) of [events](probability-basics.llms.md#def-event), so let every event after number $1000$ be impossible. With [Theorem: An event has at least the probability of every event inside it](probability-basics.llms.md#thm-prob-monotone), the union bound gives:
>
> $$\begin{aligned}
> {\Pr\mathopen{}\left(\sum_{i=1}^{1000} X_i \ne \sum_{i=1}^{1000} N_i\right)\mathclose{}}
> &\le \sum_{i=1}^{1000} {\Pr\mathopen{}\left(X_i \ne N_i\right)\mathclose{}}
> && \text{(union bound)} \\
> &\le 1000 \cdot\mathopen{}\left(\tfrac{1}{500}\right)\mathclose{}^2
> && \text{(}\href{#eq-bernoulli-poisson-coupling}{\text{Equation~2}}\text{)} \\
> &= 0.004
> && \text{(multiply)}
> \end{aligned}
> \tag{7}$$
>
> So the two sums are equal with [probability](probability-basics.llms.md#def-probability) at least $1 - 0.004 = 0.996$.

> **NOTE:**
>
> **Theorem 2 (Le Cam’s theorem: the number of independent rare events is close to a Poisson variable)**
>
> Let $X_1, \ldots, X_n$ be [independent](independence.llms.md#def-indpt) [random variables](random-variables.llms.md#def-random-variable), where $X_i \sim \operatorname{Ber}(\pi_i)$ and $\pi_i \in (0, 1]$. Let $S \stackrel{\text{def}}{=}\sum_{i=1}^n{X_i}$ be the number of the $n$ [events](probability-basics.llms.md#def-event) that happen. Let $N$ have the [Poisson distribution](distributions.llms.md#def-poisson) with the same [mean](expectation.llms.md#def-expectation), $\sum_{i=1}^n{\pi_i}$. [For every](https://morrison-lab.github.io/mcs/chapters/predicates-quantifiers.html#def-universal-quantifier) [set](https://morrison-lab.github.io/mcs/chapters/sets.html#def-set) $A$ of [non-negative integers](https://morrison-lab.github.io/mcs/chapters/sets.html#def-nonnegative-integers), the [probabilities](probability-basics.llms.md#def-probability) that $S$ and $N$ are in $A$ differ by at most the [sum](https://morrison-lab.github.io/mds/algebra-sums.html#def-summation) of the [squares](https://morrison-lab.github.io/mds/algebra-basics.html#def-square) of the $n$ event probabilities [\[2\]](#ref-wikipedia_le_cams_theorem):
>
> $$\mathopen{}\left|{\Pr\mathopen{}\left(S \in A\right)\mathclose{}} - {\Pr\mathopen{}\left(N \in A\right)\mathclose{}}\right|\mathclose{} \le \sum_{i=1}^n{\pi_i^2} \tag{8}$$

> **NOTE:**
>
> *Proof*. **Linked variables.** For each $i$, draw $X_i$ and $N_i$ together from the [coupling](wasserstein-distance.llms.md#def-coupling) of $\operatorname{Ber}(\pi_i)$ and $\operatorname{Pois}(\pi_i)$ in [Theorem 1](#thm-bernoulli-poisson-coupling). Make the $n$ draws [independent](independence.llms.md#def-indpt). Then $X_1, \ldots, X_n$ have the same [joint distribution](joint-conditional.llms.md#def-joint-distribution) as in the [theorem](https://morrison-lab.github.io/mcs/chapters/direct-proof.html#def-theorem), so their [sum](https://morrison-lab.github.io/mds/algebra-sums.html#def-summation) $S$ has the same [distribution](random-variables.llms.md#def-distribution) as in the theorem.
>
> Let $N \stackrel{\text{def}}{=}\sum_{i=1}^n{N_i}$. The $n$ counts are independent, and $N_i$ has the [Poisson distribution](distributions.llms.md#def-poisson) with [mean](expectation.llms.md#def-expectation) $\pi_i$. Add the counts one at a time. By [Theorem: Functions of separate groups of independent random variables are independent](independence.llms.md#thm-indpt-groups) each count is independent of the sum before it, so by [Theorem: Sum of independent Poisson random variables](distributions.llms.md#thm-sum-pois) each new sum has a Poisson distribution. The last one is $N$, and its mean is $\sum_{i=1}^n{\pi_i}$.
>
> **How often** $S$ and $N$ differ. If $S$ and $N$ differ, then $X_i$ and $N_i$ differ for at least one $i$. The [union bound](almost-sure-convergence.llms.md#thm-countable-union-bound) takes a [sequence](https://morrison-lab.github.io/mcs/chapters/functions.html#def-sequence) of [events](probability-basics.llms.md#def-event), so let every event after number $n$ be impossible. With [Theorem: An event has at least the probability of every event inside it](probability-basics.llms.md#thm-prob-monotone), the union bound gives:
>
> $$\begin{aligned}
> {\Pr\mathopen{}\left(S \ne N\right)\mathclose{}}
> &\le \sum_{i=1}^n{{\Pr\mathopen{}\left(X_i \ne N_i\right)\mathclose{}}}
> && \text{(union bound)} \\
> &\le \sum_{i=1}^n{\pi_i^2}
> && \text{(}\href{#eq-bernoulli-poisson-coupling}{\text{Equation~2}}\text{)}
> \end{aligned}
> \tag{9}$$
>
> **One [set](https://morrison-lab.github.io/mcs/chapters/sets.html#def-set) of values.** If $S$ is in $A$, then $N$ is in $A$ or the two differ, so the same two theorems give:
>
> $$\begin{aligned}
> {\Pr\mathopen{}\left(S \in A\right)\mathclose{}}
> &\le {\Pr\mathopen{}\left(N \in A\right)\mathclose{}} + {\Pr\mathopen{}\left(S \ne N\right)\mathclose{}}
> && \text{(union bound)} \\
> &\le {\Pr\mathopen{}\left(N \in A\right)\mathclose{}} + \sum_{i=1}^n{\pi_i^2}
> && \text{(}\href{#eq-prf-poisson-approximation-differ}{\text{Equation~9}}\text{)}
> \end{aligned}
> \tag{10}$$
>
> The same reasoning with $S$ and $N$ swapped shows that ${\Pr\mathopen{}\left(N \in A\right)\mathclose{}}$ is at most ${\Pr\mathopen{}\left(S \in A\right)\mathclose{}} + \sum_{i=1}^n{\pi_i^2}$. So neither [probability](probability-basics.llms.md#def-probability) is more than $\sum_{i=1}^n{\pi_i^2}$ above the other.

> **NOTE:**
>
> **Example 2 (The number of flipped bits in a message is close to a Poisson variable)**
>
> Let $S$ be the number of flipped [bits](https://morrison-lab.github.io/mcs/chapters/divisibility.html#def-binary-digit) in the message of [Exercise 2](#exr-flipped-bits). Its [mean](expectation.llms.md#def-expectation) is $1000 \cdot\tfrac{1}{500} = 2$, so let $N \sim \operatorname{Pois}(2)$. [Theorem 2](#thm-poisson-approximation) allows an error of at most $1000 \cdot\mathopen{}\left(\tfrac{1}{500}\right)\mathclose{}^2 = 0.004$, [for every](https://morrison-lab.github.io/mcs/chapters/predicates-quantifiers.html#def-universal-quantifier) [set](https://morrison-lab.github.io/mcs/chapters/sets.html#def-set) $A$ of counts.
>
> For example, take $A = {\mathopen{}\left\{0\right\}\mathclose{}}$, the message that arrives with no flipped bit:
>
> $$\begin{aligned}
> {\Pr\mathopen{}\left(S = 0\right)\mathclose{}} &= \mathopen{}\left(1 - \tfrac{1}{500}\right)\mathclose{}^{1000} \approx 0.1351 \\
> {\Pr\mathopen{}\left(N = 0\right)\mathclose{}} &= \text{e}^{-2} \approx 0.1353
> \end{aligned}
> \tag{11}$$
>
> The error is about $0.0003$. [Figure 2](#fig-poisson-approximation) compares the other counts.
>
> > **NOTE:**
> >
> > Show code
> >
> > ``` downlit
> > n_bits <- 1000
> > flip_prob <- 1 / 500
> >
> > flip_counts <-
> >   tibble::tibble(flipped = 0:8) |>
> >   dplyr::mutate(
> >     exact = stats::dbinom(
> >       flipped,
> >       size = n_bits,
> >       prob = flip_prob
> >     ),
> >     poisson = stats::dpois(
> >       flipped,
> >       lambda = n_bits * flip_prob
> >     )
> >   )
> >
> > flipped_label <- "Number of flipped bits"
> > flip_label <- "Probability"
> >
> > flips_plot <-
> >   flip_counts |>
> >   ggplot2::ggplot() +
> >   ggplot2::aes(x = factor(flipped)) +
> >   ggplot2::geom_col(
> >     mapping = ggplot2::aes(y = exact),
> >     fill = "grey75"
> >   ) +
> >   ggplot2::geom_point(
> >     mapping = ggplot2::aes(y = poisson),
> >     size = 2
> >   ) +
> >   ggplot2::labs(
> >     x = flipped_label,
> >     y = flip_label
> >   )
> >
> > print(flips_plot)
> > ```
> >
> > [![Bars show the exact probabilities of 0 to 8 flipped bits, and a dot marks the Poisson probability of each count. Every dot is at the top of its bar. The bars rise from 0.14 at 0 to 0.27 at 1 and 2, then fall to almost 0 at 8.](poisson-approximation_files/figure-html/unnamed-chunk-2-1.png)](poisson-approximation_files/figure-html/unnamed-chunk-2-1.png "Figure 2: Probabilities of the number of flipped bits among 1000. The bars are exact, and the dots are the Poisson probabilities with mean 2.")
> >
> > Figure 2: [Probabilities](probability-basics.llms.md#def-probability) of the number of flipped [bits](https://morrison-lab.github.io/mcs/chapters/divisibility.html#def-binary-digit) among 1000. The bars are exact, and the dots are the [Poisson](distributions.llms.md#def-poisson) probabilities with mean 2.

> **NOTE:**
>
> **Example 3 (Three sensors with different chances to fail)**
>
> Three sensors fail [independently](independence.llms.md#def-indpt) during a week, with [probabilities](probability-basics.llms.md#def-probability) $0.01$, $0.02$, and $0.03$. Let $S$ be the number of sensors that fail. The [mean](expectation.llms.md#def-expectation) of $S$ is $0.06$, so let $N \sim \operatorname{Pois}(0.06)$.
>
> The probability that at least one sensor fails is close to the [Poisson](distributions.llms.md#def-poisson) value:
>
> $$\begin{aligned}
> {\Pr\mathopen{}\left(S \ge 1\right)\mathclose{}} &= 1 - 0.99 \cdot 0.98 \cdot 0.97 \approx 0.0589 \\
> {\Pr\mathopen{}\left(N \ge 1\right)\mathclose{}} &= 1 - \text{e}^{-0.06} \approx 0.0582
> \end{aligned}
> \tag{12}$$
>
> The error is about $0.0007$. [Theorem 2](#thm-poisson-approximation) allows up to $0.01^2 + 0.02^2 + 0.03^2 = 0.0014$.

# 3 The Poisson limit of the binomial distribution

> **NOTE:**
>
> **Exercise 3 (A chance of one in a million, a million times)**
>
> An [event](probability-basics.llms.md#def-event) has [probability](probability-basics.llms.md#def-probability) $\tfrac{1}{n}$ on each of $n$ [independent](independence.llms.md#def-indpt) tries.
>
> Use [Theorem 2](#thm-poisson-approximation) to find the number that the probability of no event at all approaches as $n$ grows.

> **NOTE:**
>
> *Solution 3*.
>
> Let $S$ be the number of tries on which the [event](probability-basics.llms.md#def-event) happens. Its [mean](expectation.llms.md#def-expectation) is $n \cdot\tfrac{1}{n} = 1$, so let $N \sim \operatorname{Pois}(1)$. Use [Theorem 2](#thm-poisson-approximation) with the [set](https://morrison-lab.github.io/mcs/chapters/sets.html#def-set) ${\mathopen{}\left\{0\right\}\mathclose{}}$:
>
> $$\begin{aligned}
> \mathopen{}\left|{\Pr\mathopen{}\left(S = 0\right)\mathclose{}} - \text{e}^{-1}\right|\mathclose{}
> &= \mathopen{}\left|{\Pr\mathopen{}\left(S = 0\right)\mathclose{}} - {\Pr\mathopen{}\left(N = 0\right)\mathclose{}}\right|\mathclose{}
> && \text{(Poisson mass function)} \\
> &\le n \cdot\mathopen{}\left(\tfrac{1}{n}\right)\mathclose{}^2
> && \text{(}\href{#eq-poisson-approximation}{\text{Equation~8}}\text{)} \\
> &= \tfrac{1}{n}
> && \text{(cancel } n \text{)}
> \end{aligned}
> \tag{13}$$
>
> The error goes to $0$ as $n$ grows, so the [probability](probability-basics.llms.md#def-probability) of no event approaches $\text{e}^{-1} \approx 0.368$. With a million tries, the error is at most one in a million.

> **NOTE:**
>
> **Theorem 3 (The Poisson limit: binomial probabilities with a fixed mean approach Poisson probabilities)**
>
> Let $\mu$ be a positive number: $\mu> 0$. For each [integer](https://morrison-lab.github.io/mcs/chapters/sets.html#def-integers) $n \ge \mu$, let $S_n$ have the [binomial distribution](distributions.llms.md#def-binomial) with $n$ trials and [event](probability-basics.llms.md#def-event) [probability](probability-basics.llms.md#def-probability) $\tfrac{\mu}{n}$. For each [non-negative integer](https://morrison-lab.github.io/mcs/chapters/sets.html#def-nonnegative-integers) $k$, the probability that $S_n = k$ approaches the [Poisson](distributions.llms.md#def-poisson) probability of $k$ as $n$ grows [\[1, Theorem 23.2\]](#ref-billingsley1995probability) [\[3\]](#ref-wikipedia_poisson_limit_theorem):
>
> $$\lim_{n \to \infty} {\Pr\mathopen{}\left(S_n = k\right)\mathclose{}} = \frac{\mu^k \, \text{e}^{-\mu}}{k!}
> \tag{14}$$

> **NOTE:**
>
> *Proof*. Let $X_1, \ldots, X_n$ be [independent](independence.llms.md#def-indpt) [Bernoulli](random-variables.llms.md#def-bernoulli) variables with [probability](probability-basics.llms.md#def-probability) $\tfrac{\mu}{n}$. By [Theorem: A sum of IID Bernoulli variables is binomial](distributions.llms.md#thm-binomial-sum-bernoulli) their [sum](https://morrison-lab.github.io/mds/algebra-sums.html#def-summation) has the same [distribution](random-variables.llms.md#def-distribution) as $S_n$. Its [mean](expectation.llms.md#def-expectation) is $n \cdot\tfrac{\mu}{n} = \mu$, so let $N \sim \operatorname{Pois}(\mu)$. Use [Theorem 2](#thm-poisson-approximation) with the [set](https://morrison-lab.github.io/mcs/chapters/sets.html#def-set) ${\mathopen{}\left\{k\right\}\mathclose{}}$:
>
> $$\begin{aligned}
> \mathopen{}\left|{\Pr\mathopen{}\left(S_n = k\right)\mathclose{}} - {\Pr\mathopen{}\left(N = k\right)\mathclose{}}\right|\mathclose{}
> &\le n \cdot\mathopen{}\left(\frac{\mu}{n}\right)\mathclose{}^2
> && \text{(}\href{#eq-poisson-approximation}{\text{Equation~8}}\text{)} \\
> &= \frac{\mu^2}{n}
> && \text{(cancel } n \text{)}
> \end{aligned}
> \tag{15}$$
>
> The right side goes to $0$ as $n$ grows, because $\mu$ is fixed. So ${\Pr\mathopen{}\left(S_n = k\right)\mathclose{}}$ [converges to](https://morrison-lab.github.io/mds/algebra-polynomials.html#def-sequence-limit) ${\Pr\mathopen{}\left(N = k\right)\mathclose{}}$, which is the [Poisson](distributions.llms.md#def-poisson) probability in [Equation 14](#eq-binomial-poisson-limit).

> **NOTE:**
>
> **Example 4 (Two events on average, among more and more tries)**
>
> Let $\mu= 2$, and let $N \sim \operatorname{Pois}(2)$. [Figure 3](#fig-binomial-poisson-limit) compares the [binomial](distributions.llms.md#def-binomial) variable $S_n$ of [Theorem 3](#thm-binomial-poisson-limit) with $N$ for three values of $n$. The [probability](probability-basics.llms.md#def-probability) of exactly two [events](probability-basics.llms.md#def-event) comes close quickly:
>
> $$\begin{aligned}
> {\Pr\mathopen{}\left(S_4 = 2\right)\mathclose{}} &\approx 0.3750 \\
> {\Pr\mathopen{}\left(S_{10} = 2\right)\mathclose{}} &\approx 0.3020 \\
> {\Pr\mathopen{}\left(S_{100} = 2\right)\mathclose{}} &\approx 0.2734 \\
> {\Pr\mathopen{}\left(N = 2\right)\mathclose{}} &\approx 0.2707
> \end{aligned}
> \tag{16}$$
>
> With $4$ tries, the event probability is $\tfrac{1}{2}$. Such an event is not rare, and the two [distributions](random-variables.llms.md#def-distribution) are far apart. With $100$ tries, the event probability is $\tfrac{1}{50}$, and the error is about $0.0027$. The [proof](https://morrison-lab.github.io/mcs/chapters/direct-proof.html#def-proof) of [Theorem 3](#thm-binomial-poisson-limit) allows up to $\tfrac{2^2}{100} = 0.04$.
>
> > **NOTE:**
> >
> > Show code
> >
> > ``` downlit
> > mean_events <- 2
> > try_counts <- c(4, 10, 100)
> > panel_names <- c("4 tries", "10 tries", "100 tries")
> >
> > limit_probs <-
> >   tidyr::expand_grid(
> >     tries = try_counts,
> >     events = 0:7
> >   ) |>
> >   dplyr::mutate(
> >     binomial = stats::dbinom(
> >       events,
> >       size = tries,
> >       prob = mean_events / tries
> >     ),
> >     poisson = stats::dpois(
> >       events,
> >       lambda = mean_events
> >     ),
> >     panel = paste(tries, "tries"),
> >     panel = factor(
> >       panel,
> >       levels = panel_names
> >     )
> >   )
> >
> > events_label <- "Number of events"
> > limit_label <- "Probability"
> >
> > limit_plot <-
> >   limit_probs |>
> >   ggplot2::ggplot() +
> >   ggplot2::aes(x = factor(events)) +
> >   ggplot2::geom_col(
> >     mapping = ggplot2::aes(y = binomial),
> >     fill = "grey75"
> >   ) +
> >   ggplot2::geom_point(
> >     mapping = ggplot2::aes(y = poisson),
> >     size = 1.5
> >   ) +
> >   ggplot2::facet_wrap(facets = ggplot2::vars(panel)) +
> >   ggplot2::labs(
> >     x = events_label,
> >     y = limit_label
> >   )
> >
> > print(limit_plot)
> > ```
> >
> > [![Three panels for 4, 10, and 100 tries. Grey bars show the binomial probabilities of 0 to 7 events, and dots show the same Poisson probabilities in every panel. With 4 tries the bars are too high at 2 and too low at 0. With 10 tries they are closer. With 100 tries the dots are at the tops of the bars.](poisson-approximation_files/figure-html/unnamed-chunk-3-1.png)](poisson-approximation_files/figure-html/unnamed-chunk-3-1.png "Figure 3: Binomial probabilities (bars) and Poisson probabilities (dots), all with mean 2.")
> >
> > Figure 3: [Binomial](distributions.llms.md#def-binomial) [probabilities](probability-basics.llms.md#def-probability) (bars) and [Poisson](distributions.llms.md#def-poisson) probabilities (dots), all with [mean](expectation.llms.md#def-expectation) 2.

# References

\[1\]

P. Billingsley, *Probability and measure*, 3rd ed. in Wiley series in probability and mathematical statistics. New York: Wiley, 1995.

\[2\]

Wikipedia contributors, “Le Cam’s theorem — Wikipedia, the free encyclopedia.” 2027. Available: <https://en.wikipedia.org/wiki/Le_Cam%27s_theorem>

\[3\]

Wikipedia contributors, “Poisson limit theorem — Wikipedia, the free encyclopedia.” 2027. Available: <https://en.wikipedia.org/wiki/Poisson_limit_theorem>

Back to top
