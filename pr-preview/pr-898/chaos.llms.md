# Chaos and probability

Code

- [Show All Code](javascript:void(0))

- [Hide All Code](javascript:void(0))

- 

  ------------------------------------------------------------------------

- [View Source](javascript:void(0))

Published

Last modified: 2027-01-01 23:20:34 (PST)

# 1 A rule without chance

> **NOTE:**
>
> **Definition 1 (Doubling map, dyadic transformation)**
>
> The **doubling map**, also called the **dyadic transformation**, is the [function](https://morrison-lab.github.io/mcs/chapters/functions.html#def-function) $D : [0, 1] \to [0, 1]$ that doubles its [argument](https://morrison-lab.github.io/mcs/chapters/functions.html#def-argument) $x$, and then subtracts $1$ if $x$ is at least $\frac{1}{2}$ [\[1\]](#ref-wikipedia_dyadic_transformation):
>
> $$D(x) \stackrel{\text{def}}{=}\begin{cases}
> 2x, & x < \frac{1}{2} \\
> 2x - 1, & x \ge \frac{1}{2}
> \end{cases}
> \tag{1}$$
>
> Billingsley [\[2, Example 24.3\]](#ref-billingsley1995probability) uses the second name, and defines $D\mathopen{}\left(\frac{1}{2}\right)\mathclose{} = 1$ instead of $0$.

> **NOTE:**
>
> **Example 1 (The doubling map turns a start of 0.3 into a sequence that repeats)**
>
> [Figure 1](#fig-doubling-map) draws the [doubling map](#def-doubling-map) $D$. Its [graph](https://morrison-lab.github.io/mcs/chapters/functions.html#def-graph) is two parallel [line segments](https://morrison-lab.github.io/mds/algebra-convexity.html#def-line-segment), one over each half of $[0, 1]$.
>
> Start from $x_0 = 0.3$, and apply $D$ again and again:
>
> $$\begin{aligned}
> x_1 &= 0.6
> && \text{(} 2 \cdot 0.3 \text{)} \\
> x_2 &= 0.2
> && \text{(} 2 \cdot 0.6 - 1 \text{)} \\
> x_3 &= 0.4
> && \text{(} 2 \cdot 0.2 \text{)} \\
> x_4 &= 0.8
> && \text{(} 2 \cdot 0.4 \text{)} \\
> x_5 &= 0.6
> && \text{(} 2 \cdot 0.8 - 1 \text{)}
> \end{aligned}
> \tag{2}$$
>
> The value $x_5$ equals $x_1$. So the four values 0.6, 0.2, 0.4, and 0.8 repeat forever. No chance is involved: the start decides every later value.
>
> > **NOTE:**
> >
> > Show code
> >
> > ``` downlit
> > doubling_segments <-
> >   dplyr::tribble(
> >     ~x_from, ~y_from, ~x_to, ~y_to,
> >     0,       0,       0.5,   1,
> >     0.5,     0,       1,     1
> >   )
> > doubling_ends <-
> >   dplyr::tribble(
> >     ~x,  ~y, ~end,
> >     0.5, 1,  "left out",
> >     0.5, 0,  "included"
> >   )
> > end_fills <- c(
> >   "left out" = "white",
> >   "included" = "black"
> > )
> >
> > argument_label <- "Argument (x)"
> > image_label <- "Value of the doubling map"
> >
> > doubling_graph <-
> >   doubling_segments |>
> >   ggplot2::ggplot() +
> >   ggplot2::geom_segment(
> >     ggplot2::aes(
> >       x = x_from,
> >       y = y_from,
> >       xend = x_to,
> >       yend = y_to
> >     )
> >   ) +
> >   ggplot2::geom_point(
> >     data = doubling_ends,
> >     ggplot2::aes(
> >       x = x,
> >       y = y,
> >       fill = end
> >     ),
> >     shape = 21,
> >     size = 2.5,
> >     show.legend = FALSE
> >   ) +
> >   ggplot2::scale_fill_manual(values = end_fills) +
> >   ggplot2::labs(
> >     x = argument_label,
> >     y = image_label
> >   )
> >
> > print(doubling_graph)
> > ```
> >
> > [![Two parallel rising line segments. The first goes from 0 at 0 up to 1 at one half, where an open dot marks that the end is left out. The second goes from a closed dot at one half, height 0, up to 1 at 1.](chaos_files/figure-html/unnamed-chunk-1-1.png)](chaos_files/figure-html/unnamed-chunk-1-1.png "Figure 1: The doubling map. At one half, its value is 0 (closed dot) and not 1 (open dot)")
> >
> > Figure 1: The [doubling map](#def-doubling-map). At one half, its value is 0 (closed dot) and not 1 (open dot)

> **NOTE:**
>
> **Definition 2 (Sensitive dependence on the start, sensitivity to initial conditions)**
>
> Let $T : [0, 1] \to [0, 1]$ be a [function](https://morrison-lab.github.io/mcs/chapters/functions.html#def-function). From a start $x_0 \in [0, 1]$, let $x_n \stackrel{\text{def}}{=}T(x_{n - 1})$ be the value after $n$ applications of $T$, and let $y_n$ be the same for a start $y_0$. The function $T$ has **sensitive dependence on the start**, also called **sensitivity to initial conditions** [\[3\]](#ref-wikipedia_chaos_theory), if one gap $\delta > 0$ works [for every](https://morrison-lab.github.io/mcs/chapters/predicates-quantifiers.html#def-universal-quantifier) start $x_0$: as close to $x_0$ as we like, within any $\varepsilon > 0$, there is another start $y_0$ whose values are at some time at least $\delta$ away from those of $x_0$:
>
> $$y_0 \in [0, 1] \cap (x_0 - \varepsilon, x_0 + \varepsilon)
> \quad \text{and} \quad
> \mathopen{}\left|y_n - x_n\right|\mathclose{} \ge \delta \text{ for some } n \ge 0
> \tag{3}$$

> **NOTE:**
>
> **Example 2 (Starts of 0.3 and 0.301 separate after eight applications of the doubling map)**
>
> [Figure 2](#fig-doubling-sensitive) applies the [doubling map](#def-doubling-map) to the start $x_0 = 0.3$, and to the start $y_0 = 0.301$. The gap between them is $0.001$. Each of the first seven applications doubles the gap, up to $0.128$. The two values are then $0.4$ and $0.528$, which are in different halves of $[0, 1]$. So the eighth application moves them far apart, to $0.8$ and $0.056$. The horizontal axis has a mark at each number of applications, because fewer marks would leave out the eighth.
>
> > **NOTE:**
> >
> > Show code
> >
> > ``` downlit
> > steps <- 0:12
> > two_starts <- c("0.3", "0.301")
> >
> > doubling_values <-
> >   tidyr::expand_grid(
> >     start = two_starts,
> >     step = steps
> >   ) |>
> >   dplyr::mutate(
> >     .by = start,
> >     value = purrr::accumulate(
> >       step[-1],
> >       \(x, step) (2 * x) %% 1,
> >       .init = as.numeric(start[1])
> >     )
> >   )
> >
> > gaps <-
> >   doubling_values |>
> >   dplyr::summarise(
> >     .by = step,
> >     gap = abs(diff(value))
> >   )
> > doubled_gaps <- 0.001 * 2^(0:7)
> > far_gap <- 0.8 - 0.056
> > expected_gaps <- c(doubled_gaps, far_gap)
> > gap_errors <- abs(gaps$gap[1:9] - expected_gaps)
> > stopifnot(gap_errors < 1e-9)
> >
> > step_label <- "Number of applications"
> > value_label <- "Value"
> > start_label <- "Start"
> >
> > doubling_plot <-
> >   doubling_values |>
> >   ggplot2::ggplot() +
> >   ggplot2::aes(
> >     x = step,
> >     y = value,
> >     colour = start,
> >     linetype = start
> >   ) +
> >   ggplot2::geom_line() +
> >   ggplot2::geom_point() +
> >   ggplot2::scale_x_continuous(breaks = steps) +
> >   ggplot2::labs(
> >     x = step_label,
> >     y = value_label,
> >     colour = start_label,
> >     linetype = start_label
> >   )
> >
> > print(doubling_plot)
> > ```
> >
> > [![Two lines over 0 to 12 applications. They lie on top of each other up to 4, then drift apart a little, and from 8 on they move separately.](chaos_files/figure-html/unnamed-chunk-2-1.png)](chaos_files/figure-html/unnamed-chunk-2-1.png "Figure 2: The values of the doubling map from two starts that are 0.001 apart")
> >
> > Figure 2: The values of the [doubling map](#def-doubling-map) from two starts that are 0.001 apart

> **NOTE:**
>
> *Remark 1* (Chaos means more than sensitive dependence).
>
> Wiktionary explains “chaotic” in mathematics as highly [sensitive to the start](#def-sensitive-dependence) [\[4\]](#ref-wiktionary_chaotic). Mathematicians do not all use the same [definition](https://morrison-lab.github.io/mcs/chapters/direct-proof.html#def-definition) of chaos. A common one, by Devaney, adds two more requirements [\[3\]](#ref-wikipedia_chaos_theory). This page uses only [sensitive dependence](#def-sensitive-dependence).

> **NOTE:**
>
> **Theorem 1 (Any two different starts of the doubling map are at some time at least 1/4 apart)**
>
> Let $x_0$ and $y_0$ be two different starts in $[0, 1]$, and apply the [doubling map](#def-doubling-map) $D$ to each of them again and again: $x_n \stackrel{\text{def}}{=}D(x_{n - 1})$ and $y_n \stackrel{\text{def}}{=}D(y_{n - 1})$. Then the two values are at least $\frac{1}{4}$ apart after some number $n \ge 0$ of applications:
>
> $$\mathopen{}\left|y_n - x_n\right|\mathclose{} \ge \frac{1}{4} \quad \text{for some } n \ge 0
> \tag{4}$$

> **NOTE:**
>
> *Proof*. Call $\left[0, \frac{1}{2}\right)$ the left half and $\left[\frac{1}{2}, 1\right]$ the right half.
>
> **At some time the two values are in different halves.** While $x_n$ and $y_n$ are in the same half, [Equation 1](#eq-def-doubling-map) subtracts the same number from $2 x_n$ and $2 y_n$. So one more application doubles the gap between them:
>
> $$\mathopen{}\left|y_{n + 1} - x_{n + 1}\right|\mathclose{} = 2 \mathopen{}\left|y_n - x_n\right|\mathclose{}
> \tag{5}$$
>
> Two numbers in the same half are at most $\frac{1}{2}$ apart. A positive gap cannot double forever and stay at or below $\frac{1}{2}$. So there is a first number $m$ of applications after which the two values are in different halves.
>
> **The gap is then at least 1/4, at once or after one more application.** Let $x_m$ be the value in the left half. If it is $y_m$ instead, exchange the two names. If $y_m - x_m \ge \frac{1}{4}$, then $n = m$ proves the [theorem](https://morrison-lab.github.io/mcs/chapters/direct-proof.html#def-theorem). If $y_m - x_m < \frac{1}{4}$, apply $D$ once more:
>
> $$\begin{aligned}
> x_{m + 1} - y_{m + 1}
> &= 2 x_m - (2 y_m - 1)
> && \text{(}\href{#eq-def-doubling-map}{\text{Equation~1}}\text{)} \\
> &= 1 - 2 (y_m - x_m)
> && \text{(collect terms)} \\
> &> 1 - 2 \cdot\frac{1}{4}
> && \text{(} y_m - x_m < \tfrac{1}{4} \text{)} \\
> &= \frac{1}{2}
> && \text{(subtract)}
> \end{aligned}
> \tag{6}$$
>
> So $n = m + 1$ proves the theorem.

> **NOTE:**
>
> *Remark 2* (The doubling map has sensitive dependence on the start).
>
> [Theorem 1](#thm-doubling-sensitive) shows that the [doubling map](#def-doubling-map) has [sensitive dependence on the start](#def-sensitive-dependence), with the gap $\delta = \frac{1}{4}$. For a start $x_0$ and any $\varepsilon > 0$, take any other start $y_0$ within $\varepsilon$ of $x_0$. The two starts are different, so [Theorem 1](#thm-doubling-sensitive) applies to them.

> **NOTE:**
>
> **Example 3 (An error of one millionth in the start grows to at least 1/4 within 18 applications)**
>
> Suppose that we know a start only up to an error of $10^{-6}$: the true start is $x_0$, and ours is $y_0 = x_0 + 10^{-6}$. As long as the two values stay in the same half, each application of the [doubling map](#def-doubling-map) doubles the gap. After 18 applications, the gap would be:
>
> $$\begin{aligned}
> 2^{18} \cdot 10^{-6}
> &= 262144 \cdot 10^{-6}
> && \text{(power of 2)} \\
> &\approx 0.262
> && \text{(multiply)}
> \end{aligned}
> \tag{7}$$
>
> This gap is more than $\frac{1}{4}$. If the values are in different halves at an earlier time, then the [proof](https://morrison-lab.github.io/mcs/chapters/direct-proof.html#def-proof) of [Theorem 1](#thm-doubling-sensitive) gives a gap of at least $\frac{1}{4}$ at that time or right after it. So the values that we work out are wrong by at least $\frac{1}{4}$ at least once in the first 18 applications. An error of $10^{-12}$ in place of $10^{-6}$ only about doubles this number of applications: $2^{38} \cdot 10^{-12} \approx 0.275$.

# 2 A random start

> **NOTE:**
>
> **Theorem 2 (The doubling map keeps a uniform distribution uniform)**
>
> If $X$ has a [uniform distribution](random-variables.llms.md#def-uniform) on $[0, 1]$, then its image $D(X)$ under the [doubling map](#def-doubling-map) has the same [distribution](random-variables.llms.md#def-distribution) [\[2, Example 24.3\]](#ref-billingsley1995probability):
>
> $$X \sim \text{Uniform}(0, 1)
> \quad \Longrightarrow \quad
> D(X) \sim \text{Uniform}(0, 1)
> \tag{8}$$

> **NOTE:**
>
> *Proof*. Take any $y \in [0, 1)$. A number $x < \frac{1}{2}$ has $D(x) = 2x \le y$ [exactly when](https://morrison-lab.github.io/mcs/chapters/propositional-logic.html#def-iff) $x \le \frac{y}{2}$. A number $x \ge \frac{1}{2}$ has $D(x) = 2x - 1 \le y$ exactly when $x \le \frac{1 + y}{2}$:
>
> $$\begin{aligned}
> {\Pr\mathopen{}\left(D(X) \le y\right)\mathclose{}}
> &= {\Pr\mathopen{}\left(X \in \mathopen{}\left[0, \tfrac{y}{2}\right]\mathclose{}\right)\mathclose{}} + {\Pr\mathopen{}\left(X \in \mathopen{}\left[\tfrac{1}{2}, \tfrac{1 + y}{2}\right]\mathclose{}\right)\mathclose{}}
> && \text{(additivity)} \\
> &= \frac{y}{2} + \frac{y}{2}
> && \text{(length)} \\
> &= y
> && \text{(sum)}
> \end{aligned}
> \tag{9}$$
>
> The [values](https://morrison-lab.github.io/mcs/chapters/functions.html#def-value) of $D$ are in $[0, 1]$, so ${\Pr\mathopen{}\left(D(X) \le y\right)\mathclose{}}$ is $0$ for $y < 0$ and $1$ for $y \ge 1$. This [CDF](cumulative-distributions.llms.md#def-cdf) is the CDF of the [uniform distribution](random-variables.llms.md#def-uniform) on $[0, 1]$. [Theorem: The CDF determines the distribution](cumulative-distributions.llms.md#thm-cdf-characterizes) shows that the two [distributions](random-variables.llms.md#def-distribution) are the same.

> **NOTE:**
>
> **Example 4 (After one application, a uniform start is at most 0.4 with probability 0.4)**
>
> Let $X \sim \text{Uniform}(0, 1)$. Then $D(X) \le 0.4$ in two cases: $X$ is in $[0, 0.2]$, or $X$ is in $[0.5, 0.7]$. Each of these two [intervals](https://morrison-lab.github.io/mcs/chapters/subsets.html#def-interval) has length $0.2$:
>
> $$\begin{aligned}
> {\Pr\mathopen{}\left(D(X) \le 0.4\right)\mathclose{}}
> &= 0.2 + 0.2
> && \text{(additivity)} \\
> &= 0.4
> && \text{(add)}
> \end{aligned}
> \tag{10}$$
>
> [Theorem 2](#thm-doubling-uniform) gives the same number without the two cases.

> **NOTE:**
>
> **Exercise 1 (Finding the starts that visit the right, left, and right half in turn)**
>
> Let $x_1 = D(x_0)$ and $x_2 = D(x_1)$ be the first two values that the [doubling map](#def-doubling-map) $D$ gives from a start $x_0 \in [0, 1]$.
>
> Find the starts $x_0$ with:
>
> $$x_0 \ge \frac{1}{2},
> \quad
> x_1 < \frac{1}{2},
> \quad
> x_2 \ge \frac{1}{2}
> \tag{11}$$

> **NOTE:**
>
> *Solution 1*.
>
> Work backward from the last [condition](https://morrison-lab.github.io/mcs/chapters/propositional-logic.html#def-predicate).
>
> - **Last condition.** Since $x_1 < \frac{1}{2}$, the next value is $x_2 = 2 x_1$. So $x_2 \ge \frac{1}{2}$ [exactly when](https://morrison-lab.github.io/mcs/chapters/propositional-logic.html#def-iff) $x_1 \ge \frac{1}{4}$.
> - **First two conditions.** Since $x_0 \ge \frac{1}{2}$, the next value is $x_1 = 2 x_0 - 1$, that is, $x_0 = \frac{1 + x_1}{2}$.
>
> For a start in the right half, $x_1$ is in $\left[\frac{1}{4}, \frac{1}{2}\right)$ exactly when:
>
> $$x_0 \in \left[\frac{1 + 1/4}{2}, \frac{1 + 1/2}{2}\right)
> = \left[\frac{5}{8}, \frac{6}{8}\right)
> \tag{12}$$
>
> These starts are an [interval](https://morrison-lab.github.io/mcs/chapters/subsets.html#def-interval) of length $\frac{1}{8} = 2^{-3}$, one factor of $\frac{1}{2}$ for each of the three conditions.

> **NOTE:**
>
> **Theorem 3 (The doubling map turns a uniform start into independent fair coin flips)**
>
> Let the start $X_0$ have a [uniform distribution](random-variables.llms.md#def-uniform) on $[0, 1]$, and let $X_i \stackrel{\text{def}}{=}D(X_{i - 1})$ be the value after $i$ applications of the [doubling map](#def-doubling-map) $D$. Let the flip $B_i$ be $1$ if $X_{i - 1}$ is in the right half $\left[\frac{1}{2}, 1\right]$, and $0$ if it is in the left half. Then, for any number $n$ of flips, the flips $B_1, \ldots, B_n$ are [independent and identically distributed](independence.llms.md#def-iid), each with a [Bernoulli distribution](random-variables.llms.md#def-bernoulli) with parameter $\frac{1}{2}$:
>
> $$B_1, \ldots, B_n \ \operatorname{iid}\ \operatorname{Ber}\mathopen{}\left(\tfrac{1}{2}\right)\mathclose{}
> \tag{13}$$

> **NOTE:**
>
> *Proof*. **Each flip is fair.** Applying [Theorem 2](#thm-doubling-uniform) $i - 1$ times shows that $X_{i - 1}$ has a [uniform distribution](random-variables.llms.md#def-uniform) on $[0, 1]$:
>
> $$\begin{aligned}
> {\Pr\mathopen{}\left(B_i = 1\right)\mathclose{}}
> &= {\Pr\mathopen{}\left(X_{i - 1} \in \mathopen{}\left[\tfrac{1}{2}, 1\right]\mathclose{}\right)\mathclose{}}
> && \text{(definition of } B_i \text{)} \\
> &= \frac{1}{2}
> && \text{(length of the interval)}
> \end{aligned}
> \tag{14}$$
>
> **The starts that give one [sequence](https://morrison-lab.github.io/mcs/chapters/functions.html#def-finite-sequence) of flips form an [interval](https://morrison-lab.github.io/mcs/chapters/subsets.html#def-interval).** Let $b_1, \ldots, b_n$ be a sequence of zeros and ones. We show by [induction](https://morrison-lab.github.io/mcs/chapters/induction.html#def-proof-by-induction) on $n$ that the starts $x_0 \in [0, 1]$ that give these flips form an [interval](https://morrison-lab.github.io/mcs/chapters/subsets.html#def-interval) of length $2^{-n}$.
>
> - **One flip.** The starts are $\left[0, \frac{1}{2}\right)$ if $b_1 = 0$, and $\left[\frac{1}{2}, 1\right]$ if $b_1 = 1$. Each of the two has length $\frac{1}{2}$.
>
> - **From** $n - 1$ flips to $n$ flips. A start $x_0$ gives the flips $b_1, \ldots, b_n$ under two [conditions](https://morrison-lab.github.io/mcs/chapters/propositional-logic.html#def-predicate): it is in the half that $b_1$ names, and its next value $x_1 = D(x_0)$ gives the flips $b_2, \ldots, b_n$. We assume the claim for $n - 1$ flips: the numbers that give $b_2, \ldots, b_n$ form an interval $J$ of length $2^{-(n - 1)}$. In the half that $b_1$ names, $x_1 = 2 x_0 - b_1$. This equation gives the start:
>
>   $$x_0 = \frac{x_1 + b_1}{2}
>   \tag{15}$$
>
>   So the starts are the interval $J$, moved by $b_1$ and divided by $2$. (If $b_1 = 0$ and $J$ holds $1$, leave out the start $\frac{1}{2}$, which is in the right half.) They form an interval of length $\frac{1}{2} \cdot 2^{-(n - 1)} = 2^{-n}$.
>
> **The flips are [independent](independence.llms.md#def-indpt).** A uniform start falls in an interval inside $[0, 1]$ with [probability](probability-basics.llms.md#def-probability) equal to the length of the interval:
>
> $$\begin{aligned}
> {\Pr\mathopen{}\left(B_1=b_1, \ldots, B_n = b_n\right)\mathclose{}}
> &= 2^{-n}
> && \text{(length of the interval)} \\
> &= \prod_{i=1}^n{\frac{1}{2}}
> && \text{(} n \text{ equal factors)} \\
> &= \prod_{i=1}^n{{\Pr\mathopen{}\left(B_i = b_i\right)\mathclose{}}}
> && \text{(each flip is fair)}
> \end{aligned}
> \tag{16}$$
>
> If some $b_i$ is neither $0$ nor $1$, then both ends of [Equation 16](#eq-doubling-coin-flips-product) are $0$. So the [joint PMF](joint-conditional.llms.md#def-joint-pmf) factors, and [Theorem: Independence of discrete random variables: the joint PMF factors](independence.llms.md#thm-indpt-pmf) shows that the flips are [independent](independence.llms.md#def-indpt).

> **NOTE:**
>
> **Example 5 (R’s version of the start 0.3 gives only zeros after 54 flips)**
>
> Express a start as an [infinite sum](https://morrison-lab.github.io/mds/algebra-polynomials.html#def-infinite-sum) of halves, quarters, eighths, and so on, each of them taken 0 or 1 times, such as $\frac{5}{8} = \frac{1}{2} + \frac{0}{4} + \frac{1}{8}$. If a start has two such forms, take the one that has only zeros from some term on. (For the start $1$, take every term once.) The flip $B_i$ of [Theorem 3](#thm-doubling-coin-flips) is the number of times that $\frac{1}{2^i}$ is taken [\[2, Example 24.3\]](#ref-billingsley1995probability). R stores 0.3 as a nearby number whose form has only zeros from some term on. [Listing 1](#lst-doubling-coin-flips) applies the [doubling map](#def-doubling-map) until the value is $0$.
>
> Show code
>
> ``` downlit
> value <- 0.3
> flips <- integer(0)
> value_is_positive <- value > 0
> while (value_is_positive) {
>   flip <- as.integer(value >= 1 / 2)
>   flips <- c(flips, flip)
>   value <- 2 * value - flip
>   value_is_positive <- value > 0
> }
> paste(flips, collapse = "")
> #> [1] "010011001100110011001100110011001100110011001100110011"
> ```
>
> Listing 1: The flips that R’s version of the start 0.3 gives
>
> The first flip is 0, and then the four flips 1, 0, 0, and 1 repeat, as the values in [Example 1](#exm-doubling-map) do. After 54 flips the value is $0$, and every later flip is 0. The exact number $0.3$ would repeat its four flips forever. The start decides all of the flips. If the start is [random](notation.llms.md#def-random), the flips are random for that reason alone, and the [doubling map](#def-doubling-map) adds no chance.

> **NOTE:**
>
> *Remark 3* (A probability can describe what we do not know about a start).
>
> - The [doubling map](#def-doubling-map) has no chance in it. Someone who knows the start exactly can work out every flip in [Theorem 3](#thm-doubling-coin-flips).
> - Someone who knows only an [interval](https://morrison-lab.github.io/mcs/chapters/subsets.html#def-interval) of length $2^{-m}$ that holds the start can work out at most the first $m$ flips. Each further flip needs an interval half as long.
> - So even without chance in the rule, a person who knows the start only within an interval cannot work out the values far ahead. A [probability](probability-basics.llms.md#def-probability) then describes what we do not know about the start.
> - A [random experiment](probability-basics.llms.md#def-random-experiment) has an [outcome](probability-basics.llms.md#def-experiment-outcome) that we have not determined in advance. The outcome may still have a cause.

# 3 A map that keeps a beta distribution

> **NOTE:**
>
> **Definition 3 (Logistic map)**
>
> Let $r \in [0, 4]$. The **logistic map** with parameter $r$ is the [function](https://morrison-lab.github.io/mcs/chapters/functions.html#def-function) $L : [0, 1] \to [0, 1]$ that multiplies $r$, its [argument](https://morrison-lab.github.io/mcs/chapters/functions.html#def-argument) $x$, and $1 - x$ [\[5\]](#ref-may1976simple), [\[6\]](#ref-wikipedia_logistic_map):
>
> $$L(x) \stackrel{\text{def}}{=}r x (1 - x)
> \tag{17}$$

> **NOTE:**
>
> **Example 6 (The logistic map can describe the size of a population )**
>
> In one use of the [logistic map](#def-logistic-map), $x$ is the size of a population, as a share of the largest possible size [\[6\]](#ref-wikipedia_logistic_map). [Figure 3](#fig-logistic-map) draws the [map](https://morrison-lab.github.io/mcs/chapters/functions.html#def-function) with $r = 4$. When $x$ is small, the next size is about $r$ times as large. When $x$ is near $1$, the factor $1 - x$ makes the next size small. From a start of $x_0 = 0.2$:
>
> $$\begin{aligned}
> x_1 &= 0.64
> && \text{(} 4 \cdot 0.2 \cdot 0.8 \text{)} \\
> x_2 &= 0.9216
> && \text{(} 4 \cdot 0.64 \cdot 0.36 \text{)} \\
> x_3 &\approx 0.289
> && \text{(} 4 \cdot 0.9216 \cdot 0.0784 \text{)}
> \end{aligned}
> \tag{18}$$
>
> > **NOTE:**
> >
> > Show code
> >
> > ``` downlit
> > logistic_curve <-
> >   tibble::tibble(x = 0:200 / 200) |>
> >   dplyr::mutate(y = 4 * x * (1 - x))
> >
> > argument_label <- "Argument (x)"
> > image_label <- "Value of the logistic map"
> >
> > logistic_graph <-
> >   logistic_curve |>
> >   ggplot2::ggplot() +
> >   ggplot2::aes(
> >     x = x,
> >     y = y
> >   ) +
> >   ggplot2::geom_line() +
> >   ggplot2::labs(
> >     x = argument_label,
> >     y = image_label
> >   )
> >
> > print(logistic_graph)
> > ```
> >
> > [![An arch that starts at 0, rises to 1 at one half, and falls back to 0 at 1.](chaos_files/figure-html/unnamed-chunk-4-1.png)](chaos_files/figure-html/unnamed-chunk-4-1.png "Figure 3: The logistic map with parameter 4")
> >
> > Figure 3: The [logistic map](#def-logistic-map) with parameter 4

> **NOTE:**
>
> **Theorem 4 (The logistic map with parameter 4 keeps a beta distribution with shapes 1/2 and 1/2 )**
>
> Let $L$ be the [logistic map](#def-logistic-map) with parameter $4$. If $X$ has a [beta distribution](beta-distribution.llms.md#def-beta-dist) with both shapes equal to $\frac{1}{2}$, then its image $L(X) = 4X(1 - X)$ has the same [distribution](random-variables.llms.md#def-distribution) [\[6\]](#ref-wikipedia_logistic_map):
>
> $$X \sim {\operatorname{Beta}\mathopen{}\left(\tfrac{1}{2}, \tfrac{1}{2}\right)\mathclose{}}
> \quad \Longrightarrow \quad
> 4X(1 - X) \sim {\operatorname{Beta}\mathopen{}\left(\tfrac{1}{2}, \tfrac{1}{2}\right)\mathclose{}}
> \tag{19}$$

> **NOTE:**
>
> *Proof*. Let $Y \stackrel{\text{def}}{=}4X(1 - X)$, let $\mathbb{F}$ be the [CDF](cumulative-distributions.llms.md#def-cdf) of $X$, and let $c \stackrel{\text{def}}{=}1 / B\mathopen{}\left(\frac{1}{2}, \frac{1}{2}\right)\mathclose{}$. By the [definition of a beta distribution](beta-distribution.llms.md#def-beta-dist), the [density](random-variables.llms.md#def-pdf) of $X$ is:
>
> $$\mathbb{f}(x) = \frac{c}{\sqrt{x (1 - x)}}, \quad x \in (0, 1)
> \tag{20}$$
>
> **The CDF of** $Y$. Take any $y \in (0, 1)$, and let:
>
> $$a(y) \stackrel{\text{def}}{=}\frac{1 - \sqrt{1 - y}}{2}
> \tag{21}$$
>
> Since $4x(1 - x) = 1 - (1 - 2x)^2$, the value $4x(1 - x)$ is at most $y$ [exactly when](https://morrison-lab.github.io/mcs/chapters/propositional-logic.html#def-iff) $\mathopen{}\left|1 - 2x\right|\mathclose{} \ge \sqrt{1 - y}$, that is, when $x \le a(y)$ or $x \ge 1 - a(y)$. The [density](random-variables.llms.md#def-pdf) has the same value at $x$ and at $1 - x$, so the two cases have the same [probability](probability-basics.llms.md#def-probability):
>
> $$\begin{aligned}
> {\Pr\mathopen{}\left(Y \le y\right)\mathclose{}}
> &= {\Pr\mathopen{}\left(X \le a(y)\right)\mathclose{}} + {\Pr\mathopen{}\left(X \ge 1 - a(y)\right)\mathclose{}}
> && \text{(additivity)} \\
> &= 2 {\mathbb{F}\mathopen{}\left(a(y)\right)\mathclose{}}
> && \text{(symmetry about } \tfrac{1}{2} \text{)}
> \end{aligned}
> \tag{22}$$
>
> This [CDF](cumulative-distributions.llms.md#def-cdf) is $0$ for $y \le 0$ and $1$ for $y \ge 1$. As $y$ falls to $0$, $a(y)$ [tends to](https://morrison-lab.github.io/mds/calculus-derivatives.html#def-limit) $0$ and the CDF to $2 {\mathbb{F}\mathopen{}\left(0\right)\mathclose{}} = 0$. As $y$ rises to $1$, $a(y)$ tends to $\frac{1}{2}$ and the CDF to $2 {\mathbb{F}\mathopen{}\left(\frac{1}{2}\right)\mathclose{}}$. That [limit](https://morrison-lab.github.io/mds/calculus-derivatives.html#def-limit) is $1$ by symmetry. Between $0$ and $1$, both $\mathbb{F}$ and $a$ are [continuous](https://morrison-lab.github.io/mds/calculus-integration.html#def-continuous). So the CDF of $Y$ is continuous everywhere.
>
> **The density of** $Y$. For $y \in (0, 1)$, two facts about $a(y)$ follow from [Equation 21](#eq-logistic-beta-point):
>
> $$a(y) \, (1 - a(y)) = \frac{y}{4},
> \quad
> a'(y) = \frac{1}{4 \sqrt{1 - y}}
> \tag{23}$$
>
> The [density function](random-variables.llms.md#def-pdf) $\mathbb{f}$ is [continuous on](https://morrison-lab.github.io/mds/calculus-integration.html#def-continuous-on-interval) $(0, 1)$. So $\mathbb{F}' = \mathbb{f}$ there, by [Theorem: The derivative of the CDF is the density where the density is continuous](cumulative-distributions.llms.md#thm-cdf-derivative-is-density):
>
> $$\begin{aligned}
> \frac{\partial}{\partial y} 2 {\mathbb{F}\mathopen{}\left(a(y)\right)\mathclose{}}
> &= 2 \, \mathbb{f}(a(y)) \, a'(y)
> && \text{(chain rule)} \\
> &= \frac{2c}{\sqrt{a(y) \, (1 - a(y))}} \, a'(y)
> && \text{(}\href{#eq-logistic-beta-density}{\text{Equation~20}}\text{)} \\
> &= \frac{2c}{\sqrt{y / 4}} \cdot\frac{1}{4 \sqrt{1 - y}}
> && \text{(}\href{#eq-logistic-beta-facts}{\text{Equation~23}}\text{)} \\
> &= \frac{c}{\sqrt{y (1 - y)}}
> && \text{(} \sqrt{y / 4} = \sqrt{y} / 2 \text{)}
> \end{aligned}
> \tag{24}$$
>
> [Theorem: A piecewise-smooth CDF has its derivative as a density](cumulative-distributions.llms.md#thm-cdf-derivative-density) shows that this [derivative](https://morrison-lab.github.io/mds/calculus-derivatives.html#def-derivative) is a [density](random-variables.llms.md#def-pdf) of $Y$. It is the density in [Equation 20](#eq-logistic-beta-density), so $X$ and $Y$ have the same [CDF](cumulative-distributions.llms.md#def-cdf). [Theorem: The CDF determines the distribution](cumulative-distributions.llms.md#thm-cdf-characterizes) shows that they have the same [distribution](random-variables.llms.md#def-distribution).

> **NOTE:**
>
> **Example 7 (The values from the start 0.2 of the logistic map spread out like a beta distribution )**
>
> [Figure 4](#fig-logistic-beta) shows 10,000 values of the [logistic map](#def-logistic-map) with parameter $r = 4$, all from the single start 0.2 of [Example 6](#exm-logistic-map). The curve is the [density](random-variables.llms.md#def-pdf) of the [beta distribution](beta-distribution.llms.md#def-beta-dist) with shapes $\frac{1}{2}$ and $\frac{1}{2}$. The bars follow the curve: many values are near $0$ or $1$, and few are near $\frac{1}{2}$. The bins are 0.05 wide, because wider bins hide how steep the curve is near $0$ and $1$. [Theorem 4](#thm-logistic-beta) is about a start that has this [distribution](random-variables.llms.md#def-distribution). It does not prove that the values from one fixed start spread out the same way, and some starts are different: the start $\frac{3}{4}$ gives $\frac{3}{4}$ every time. The figure suggests that the values from 0.2 do spread out this way. R rounds each value, so the figure shows a rounded version of the exact [sequence](https://morrison-lab.github.io/mcs/chapters/functions.html#def-finite-sequence).
>
> > **NOTE:**
> >
> > Show code
> >
> > ``` downlit
> > n_values <- 10000
> > logistic_values <- numeric(n_values)
> > value <- 0.2
> > for (step in seq_len(n_values)) {
> >   value <- 4 * value * (1 - value)
> >   logistic_values[[step]] <- value
> > }
> > logistic_data <- tibble::tibble(value = logistic_values)
> >
> > beta_density <-
> >   tibble::tibble(value = 1:199 / 200) |>
> >   dplyr::mutate(
> >     density = dbeta(
> >       value,
> >       shape1 = 1 / 2,
> >       shape2 = 1 / 2
> >     )
> >   )
> >
> > value_label <- "Value"
> > density_label <- "Density"
> > density_limits <- c(0, 4)
> >
> > logistic_plot <-
> >   logistic_data |>
> >   ggplot2::ggplot() +
> >   ggplot2::geom_histogram(
> >     ggplot2::aes(
> >       x = value,
> >       y = ggplot2::after_stat(density)
> >     ),
> >     binwidth = 0.05,
> >     boundary = 0,
> >     fill = "grey75",
> >     colour = "white"
> >   ) +
> >   ggplot2::geom_line(
> >     data = beta_density,
> >     ggplot2::aes(
> >       x = value,
> >       y = density
> >     )
> >   ) +
> >   ggplot2::coord_cartesian(ylim = density_limits) +
> >   ggplot2::labs(
> >     x = value_label,
> >     y = density_label
> >   )
> >
> > print(logistic_plot)
> > ```
> >
> > [![A histogram with 20 bars that is shaped like a letter U. The first and last bars are about 2.9 high and the middle bars about 0.6. A smooth curve follows the tops of the bars.](chaos_files/figure-html/unnamed-chunk-5-1.png)](chaos_files/figure-html/unnamed-chunk-5-1.png "Figure 4: Histogram of 10,000 values of the logistic map from the start 0.2, with the density of a beta distribution. The vertical axis stops at 4, and the density has no upper bound near 0 and 1")
> >
> > Figure 4: Histogram of 10,000 values of the [logistic map](#def-logistic-map) from the start 0.2, with the [density](random-variables.llms.md#def-pdf) of a [beta distribution](beta-distribution.llms.md#def-beta-dist). The vertical axis stops at 4, and the density has no [upper bound](https://morrison-lab.github.io/mds/algebra-convexity.html#def-upper-bound) near 0 and 1

# Definitions on this page

- [Definition 1 (Doubling map, dyadic transformation)](#def-doubling-map)
- [Definition 2 (Sensitive dependence on the start, sensitivity to initial conditions)](#def-sensitive-dependence)
- [Definition 3 (Logistic map)](#def-logistic-map)

# References

\[1\]

Wikipedia contributors, “Dyadic transformation — Wikipedia, the free encyclopedia.” 2027. Available: <https://en.wikipedia.org/wiki/Dyadic_transformation>

\[2\]

P. Billingsley, *Probability and measure*, 3rd ed. in Wiley series in probability and mathematical statistics. New York: Wiley, 1995.

\[3\]

Wikipedia contributors, “Chaos theory — Wikipedia, the free encyclopedia.” 2027. Available: <https://en.wikipedia.org/wiki/Chaos_theory>

\[4\]

Wiktionary contributors, “Chaotic — Wiktionary, the free dictionary.” 2027. Available: <https://en.wiktionary.org/wiki/chaotic>

\[5\]

R. M. May, “Simple mathematical models with very complicated dynamics,” *Nature*, vol. 261, pp. 459–467, 1976, doi: [10.1038/261459a0](https://doi.org/10.1038/261459a0).

\[6\]

Wikipedia contributors, “Logistic map — Wikipedia, the free encyclopedia.” 2027. Available: <https://en.wikipedia.org/wiki/Logistic_map>

Back to top
