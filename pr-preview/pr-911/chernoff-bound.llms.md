# The Chernoff bound

Code

Published

Last modified: 2027-01-02 03:27:51 (PST)

# 1 One variable

> **NOTE:**
>
> **Theorem 1 (The Chernoff bound: the probability of a large value is at most a multiple of the moment generating function)**
>
> Let $X$ be a [random variable](random-variables.llms.md#def-random-variable), let $a$ be a [real number](https://morrison-lab.github.io/mcs/chapters/sets.html#def-real-numbers), and let $t$ be a positive number where the [moment generating function](moments.llms.md#def-mgf) $M_X$ is defined. Then the [probability](probability-basics.llms.md#def-probability) $\mathbb{P}(X \ge a)$ that $X$ is at least $a$ is at most $\text{e}^{-ta}$ times $M_X(t)$ [\[1\]](#ref-wikipedia_chernoff_bound):
>
> $$\mathbb{P}(X \ge a) \le \text{e}^{-ta} M_X(t)
> \tag{1}$$

> **NOTE:**
>
> *Proof*. The [exponential function](https://morrison-lab.github.io/mds/algebra-exponentials.html#def-exponential-function) is increasing and $t$ is positive, so these two [events](probability-basics.llms.md#def-event) are the same:
>
> $${\mathopen{}\left\{X \ge a\right\}\mathclose{}} = {\mathopen{}\left\{\text{e}^{tX} \ge \text{e}^{ta}\right\}\mathclose{}}
> \tag{2}$$
>
> The variable $\text{e}^{tX}$ is positive, so [Markov’s inequality](limit-theorems.llms.md#thm-markov) applies to it:
>
> $$\begin{aligned}
> \mathbb{P}(X \ge a)
> &= {\Pr\mathopen{}\left(\text{e}^{tX} \ge \text{e}^{ta}\right)\mathclose{}}
> && \text{(same event)} \\
> &\le \frac{{\mathbb{E}\mathopen{}\left[\text{e}^{tX}\right]\mathclose{}}}{\text{e}^{ta}}
> && \text{(Markov's inequality)} \\
> &= \text{e}^{-ta} M_X(t)
> && \text{(moment generating function)}
> \end{aligned}
> \tag{3}$$

> **NOTE:**
>
> **Example 1 (Eight or more heads in ten fair flips)**
>
> Let $X \sim {\operatorname{Bin}\mathopen{}\left(10, \tfrac{1}{2}\right)\mathclose{}}$ be the number of heads in ten fair flips. [Example: Moment generating function of a binomial random variable](moments.llms.md#exm-mgf-binomial) gives its [moment generating function](moments.llms.md#def-mgf):
>
> $$M_X(t) = \mathopen{}\left(\frac{1 + \text{e}^{t}}{2}\right)\mathclose{}^{10}
> \tag{4}$$
>
> Take $t = \log 4$, so that $\text{e}^{t} = 4$:
>
> $$\begin{aligned}
> \mathbb{P}(X \ge 8)
> &\le \text{e}^{-8t} M_X(t)
> && \text{(}\href{#thm-chernoff-bound}{\text{Theorem~1}}\text{)} \\
> &= 4^{-8} \mathopen{}\left(\frac{1 + 4}{2}\right)\mathclose{}^{10}
> && \text{(substitute } \text{e}^{t} = 4 \text{)} \\
> &\approx 0.146
> && \text{(compute)}
> \end{aligned}
> \tag{5}$$
>
> The exact [probability](probability-basics.llms.md#def-probability) is $\frac{45 + 10 + 1}{1024} \approx 0.055$. [Markov’s inequality](limit-theorems.llms.md#thm-markov) applied to $X$ itself gives only $\frac{5}{8} = 0.625$.

# 2 A mean of independent variables

> **NOTE:**
>
> **Theorem 2 (The Chernoff bound for a mean is a power whose exponent is the number of variables)**
>
> Let $X_1, \ldots, X_n$ be [independent and identically distributed](independence.llms.md#def-iid) [random variables](random-variables.llms.md#def-random-variable), let ${{\bar{X}}_{n}} \stackrel{\text{def}}{=}\frac{1}{n}\sum_{i=1}^nX_i$, and let $a$ be a [real number](https://morrison-lab.github.io/mcs/chapters/sets.html#def-real-numbers). Let $t$ be a positive number where their common [moment generating function](moments.llms.md#def-mgf) $M$ is defined. Then the [probability](probability-basics.llms.md#def-probability) ${\Pr\mathopen{}\left({{\bar{X}}_{n}} \ge a\right)\mathclose{}}$ that ${{\bar{X}}_{n}}$ is at least $a$ is at most the $n$th [power](https://morrison-lab.github.io/mds/algebra-basics.html#def-power) of $\text{e}^{-ta} M(t)$:
>
> $${\Pr\mathopen{}\left({{\bar{X}}_{n}} \ge a\right)\mathclose{}} \le \mathopen{}\left(\text{e}^{-ta} M(t)\right)\mathclose{}^n
> \tag{6}$$

> **NOTE:**
>
> *Proof*. Let $S \stackrel{\text{def}}{=}\sum_{i=1}^nX_i$. The [sum](https://morrison-lab.github.io/mds/algebra-sums.html#def-summation) of some of the variables is [independent of the next one](independence.llms.md#thm-indpt-groups). So [Theorem: Moment generating function of a sum of independent random variables](moments.llms.md#thm-mgf-sum), used for one more variable at a time, shows that the [moment generating function](moments.llms.md#def-mgf) of $S$ at $t$ is $M(t)^n$. So:
>
> $$\begin{aligned}
> {\Pr\mathopen{}\left({{\bar{X}}_{n}} \ge a\right)\mathclose{}}
> &= {\Pr\mathopen{}\left(S \ge na\right)\mathclose{}}
> && \text{(multiply by } n \text{)} \\
> &\le \text{e}^{-tna} M(t)^n
> && \text{(}\href{#thm-chernoff-bound}{\text{Theorem~1}}\text{)} \\
> &= \mathopen{}\left(\text{e}^{-ta} M(t)\right)\mathclose{}^n
> && \text{(collect the powers)}
> \end{aligned}
> \tag{7}$$

> **NOTE:**
>
> **Example 2 (The bound for a share of heads of at least 80% falls by the same factor at every flip)**
>
> Flip a fair coin $n$ times [independently](independence.llms.md#def-indpt), and let $X_i$ be $1$ if flip $i$ is a head and $0$ if it is a tail. [Example: Moment generating function of a Bernoulli random variable](moments.llms.md#exm-mgf-bernoulli) gives $M(t) = \frac{1 + \text{e}^{t}}{2}$. Take $t = \log 4$ again:
>
> $$\begin{aligned}
> {\Pr\mathopen{}\left({{\bar{X}}_{n}} \ge 0.8\right)\mathclose{}}
> &\le \mathopen{}\left(4^{-0.8} \cdot\frac{1 + 4}{2}\right)\mathclose{}^n
> && \text{(}\href{#thm-chernoff-mean}{\text{Theorem~2}}\text{)} \\
> &\approx 0.825^n
> && \text{(compute)}
> \end{aligned}
> \tag{8}$$
>
> Ten flips give about $0.146$, as in [Example 1](#exm-chernoff-bound). Twenty flips give about $0.021$, and one hundred flips give about $4 \times 10^{-9}$.

# 3 A share of successes

> **NOTE:**
>
> **Theorem 3 (The Chernoff bound for a share of successes is an exponential of minus n times the KL divergence)**
>
> Let $X_1, \ldots, X_n$ be [independent](independence.llms.md#def-indpt) variables, each with a [Bernoulli distribution](random-variables.llms.md#def-bernoulli) with parameter $\pi\in (0, 1)$, and let $a \in (\pi, 1)$. Let ${{\bar{X}}_{n}} \stackrel{\text{def}}{=}\frac{1}{n}\sum_{i=1}^nX_i$, which is the share of variables equal to $1$, the successes. Let $q$ be the [PMF](random-variables.llms.md#def-pmf) of $\operatorname{Ber}(\pi)$, and let $p$ be the PMF of $\operatorname{Ber}(a)$. Then the [probability](probability-basics.llms.md#def-probability) ${\Pr\mathopen{}\left({{\bar{X}}_{n}} \ge a\right)\mathclose{}}$ that this share is at least $a$ is at most $\text{e}^{-n {{D_{\mathrm{KL}}}\mathopen{}\left(p \,\Vert\, q\right)\mathclose{}}}$, where the [KL divergence](cross-entropy.llms.md#def-kl-divergence) uses [natural logarithms](https://morrison-lab.github.io/mds/algebra-exponentials.html#def-natural-log) [\[1\]](#ref-wikipedia_chernoff_bound):
>
> $${\Pr\mathopen{}\left({{\bar{X}}_{n}} \ge a\right)\mathclose{}} \le \text{e}^{-n {{D_{\mathrm{KL}}}\mathopen{}\left(p \,\Vert\, q\right)\mathclose{}}}
> \tag{9}$$

> **NOTE:**
>
> *Proof*. [Theorem: KL divergence of two mass functions](cross-entropy.llms.md#thm-kl-divergence-discrete) gives the [divergence](cross-entropy.llms.md#def-kl-divergence):
>
> $${{D_{\mathrm{KL}}}\mathopen{}\left(p \,\Vert\, q\right)\mathclose{}} = a \log \frac{a}{\pi} + (1 - a) \log \frac{1 - a}{1 - \pi}
> \tag{10}$$
>
> [Example: Moment generating function of a Bernoulli random variable](moments.llms.md#exm-mgf-bernoulli) gives the [moment generating function](moments.llms.md#def-mgf) of one variable:
>
> $$M(t) = 1 - \pi+ \pi\text{e}^{t}
> \tag{11}$$
>
> Choose the $t$ with
>
> $$\text{e}^{t} = \frac{a (1 - \pi)}{\pi(1 - a)}
> \tag{12}$$
>
> Here $a > \pi$ and $1 - \pi> 1 - a$, so $\text{e}^{t} > 1$ and $t > 0$. For this $t$:
>
> $$\begin{aligned}
> M(t)
> &= (1 - \pi) + \frac{a (1 - \pi)}{1 - a}
> && \text{(substitute } \text{e}^{t} \text{)} \\
> &= \frac{1 - \pi}{1 - a}
> && \text{(add the fractions)}
> \end{aligned}
> \tag{13}$$
>
> So the factor of [Theorem 2](#thm-chernoff-mean) has this [logarithm](https://morrison-lab.github.io/mds/algebra-exponentials.html#def-natural-log):
>
> $$\begin{aligned}
> &\log\mathopen{}\left(\text{e}^{-ta} M(t)\right)\mathclose{} \\
> &= -a t + \log M(t)
> && \text{(log of a product)} \\
> &= -a \log \frac{a}{\pi} - a \log \frac{1 - \pi}{1 - a} + \log \frac{1 - \pi}{1 - a}
> && \text{(substitute)} \\
> &= -a \log \frac{a}{\pi} + (1 - a) \log \frac{1 - \pi}{1 - a}
> && \text{(collect terms)} \\
> &= -{{D_{\mathrm{KL}}}\mathopen{}\left(p \,\Vert\, q\right)\mathclose{}}
> && \text{(}\href{#eq-chernoff-kl-divergence}{\text{Equation~10}}\text{)}
> \end{aligned}
> \tag{14}$$
>
> [Theorem 2](#thm-chernoff-mean) then gives the [bound](https://morrison-lab.github.io/mcs/chapters/subsets.html#def-bound) $\mathopen{}\left(\text{e}^{-{{D_{\mathrm{KL}}}\mathopen{}\left(p \,\Vert\, q\right)\mathclose{}}}\right)\mathclose{}^n$.

> **NOTE:**
>
> **Example 3 (A channel flips at least a fifth of the bits)**
>
> A channel sends $n$ [bits](https://morrison-lab.github.io/mcs/chapters/divisibility.html#def-binary-digit) and flips each one [independently](independence.llms.md#def-indpt) with [probability](probability-basics.llms.md#def-probability) $0.1$. Let $X_i$ be $1$ if bit $i$ is flipped and $0$ if it is not. How likely is it that at least a fifth of the bits are flipped? Here $\pi= 0.1$ and $a = 0.2$:
>
> $$\begin{aligned}
> {{D_{\mathrm{KL}}}\mathopen{}\left(p \,\Vert\, q\right)\mathclose{}}
> &= 0.2 \log \frac{0.2}{0.1} + 0.8 \log \frac{0.8}{0.9}
> && \text{(}\href{#eq-chernoff-kl-divergence}{\text{Equation~10}}\text{)} \\
> &\approx 0.0444
> && \text{(compute)}
> \end{aligned}
> \tag{15}$$
>
> For $n = 100$, [Theorem 3](#thm-chernoff-kl) gives the [bound](https://morrison-lab.github.io/mcs/chapters/subsets.html#def-bound) $\text{e}^{-4.44} \approx 0.012$. [Hoeffding’s inequality](limit-theorems.llms.md#thm-hoeffding) gives $\text{e}^{-2 \cdot 100 \cdot 0.1^2} \approx 0.135$. The exact probability is about $0.002$. [Figure 1](#fig-chernoff-kl) draws the three numbers for other values of $n$. The exact probability comes from the [binomial distribution](distributions.llms.md#def-binomial).
>
> > **NOTE:**
> >
> > Show code
> >
> > ``` downlit
> > flip_probability <- 0.1
> > flipped_share <- 0.2
> > still_share <- 1 - flipped_share
> > still_probability <- 1 - flip_probability
> >
> > flipped_part <- flipped_share * log(flipped_share / flip_probability)
> > still_part <- still_share * log(still_share / still_probability)
> > divergence <- flipped_part + still_part
> >
> > curve_names <- c("Hoeffding", "KL divergence", "exact")
> >
> > flip_bounds <-
> >   tibble::tibble(tens = 1:30) |>
> >   dplyr::mutate(
> >     bits = 10 * tens,
> >     most_below = bits / 5 - 1,
> >     Hoeffding = exp(-2 * bits * (flipped_share - flip_probability)^2),
> >     `KL divergence` = exp(-bits * divergence),
> >     exact = stats::pbinom(
> >       most_below,
> >       size = bits,
> >       prob = flip_probability,
> >       lower.tail = FALSE
> >     )
> >   ) |>
> >   tidyr::pivot_longer(
> >     cols = dplyr::all_of(curve_names),
> >     names_to = "Probability",
> >     values_to = "value"
> >   )
> >
> > bits_label <- "Number of bits (n)"
> > value_label <- "Probability or bound (log scale)"
> >
> > flip_plot <-
> >   flip_bounds |>
> >   ggplot2::ggplot() +
> >   ggplot2::aes(
> >     x = bits,
> >     y = value,
> >     color = Probability,
> >     shape = Probability
> >   ) +
> >   ggplot2::geom_point() +
> >   ggplot2::scale_y_log10() +
> >   ggplot2::theme(legend.position = "bottom") +
> >   ggplot2::labs(
> >     x = bits_label,
> >     y = value_label
> >   )
> >
> > print(flip_plot)
> > ```
> >
> > [![Three falling sets of points against the number of bits from 10 to 300, on a logarithmic scale. Hoeffding's bound is highest and falls slowest, to about 0.002. The bound with the KL divergence and the exact probability fall faster and nearly in parallel, the exact probability lower.](chernoff-bound_files/figure-html/unnamed-chunk-1-1.png)](chernoff-bound_files/figure-html/unnamed-chunk-1-1.png "Figure 1: The probability that a channel flips at least a fifth of the bits, with two bounds for it")
> >
> > Figure 1: The [probability](probability-basics.llms.md#def-probability) that a channel flips at least a fifth of the [bits](https://morrison-lab.github.io/mcs/chapters/divisibility.html#def-binary-digit), with two [bounds](https://morrison-lab.github.io/mcs/chapters/subsets.html#def-bound) for it

> **NOTE:**
>
> **Theorem 4 (No choice of t gives a Chernoff bound smaller than the bound with the KL divergence)**
>
> Let $\pi$, $a$, $p$, and $q$ be as in [Theorem 3](#thm-chernoff-kl), and let $M$ be the [moment generating function](moments.llms.md#def-mgf) of $\operatorname{Ber}(\pi)$. [For every](https://morrison-lab.github.io/mcs/chapters/predicates-quantifiers.html#def-universal-quantifier) $t > 0$, the factor $\text{e}^{-ta} M(t)$ of [Theorem 2](#thm-chernoff-mean) is at least $\text{e}^{-{{D_{\mathrm{KL}}}\mathopen{}\left(p \,\Vert\, q\right)\mathclose{}}}$:
>
> $$\text{e}^{-ta} M(t) \ge \text{e}^{-{{D_{\mathrm{KL}}}\mathopen{}\left(p \,\Vert\, q\right)\mathclose{}}}
> \tag{16}$$

> **NOTE:**
>
> *Proof*. For $x \in {\mathopen{}\left\{0, 1\right\}\mathclose{}}$, let $r(x) \stackrel{\text{def}}{=}\frac{\text{e}^{tx} q(x)}{M(t)}$. The two values of $r$ are positive and add to $1$, so $r$ is a [PMF](random-variables.llms.md#def-pmf). Find the [KL divergence](cross-entropy.llms.md#def-kl-divergence) of $r$ from $p$ with [Theorem: KL divergence of two mass functions](cross-entropy.llms.md#thm-kl-divergence-discrete):
>
> $$\begin{aligned}
> {{D_{\mathrm{KL}}}\mathopen{}\left(p \,\Vert\, r\right)\mathclose{}}
> &= \sum_{x = 0}^{1} p(x) \log \frac{p(x) M(t)}{\text{e}^{tx} q(x)}
> && \text{(definition of } r \text{)} \\
> &= {{D_{\mathrm{KL}}}\mathopen{}\left(p \,\Vert\, q\right)\mathclose{}} + \log M(t) - t \sum_{x = 0}^{1} x \, p(x)
> && \text{(log of a product)} \\
> &= {{D_{\mathrm{KL}}}\mathopen{}\left(p \,\Vert\, q\right)\mathclose{}} + \log M(t) - t a
> && \text{(mean of } \operatorname{Ber}(a) \text{)}
> \end{aligned}
> \tag{17}$$
>
> [Theorem: Gibbs’ inequality: the divergence is nonnegative](cross-entropy.llms.md#thm-kl-divergence-nonnegative) shows that ${{D_{\mathrm{KL}}}\mathopen{}\left(p \,\Vert\, r\right)\mathclose{}}$ is at least $0$. So:
>
> $$-ta + \log M(t) \ge -{{D_{\mathrm{KL}}}\mathopen{}\left(p \,\Vert\, q\right)\mathclose{}}
> \tag{18}$$
>
> Apply the [exponential function](https://morrison-lab.github.io/mds/algebra-exponentials.html#def-exponential-function), which is increasing, to both sides.

> **NOTE:**
>
> **Example 4 (The choice of t for a share of heads of at least 80%)**
>
> In [Example 2](#exm-chernoff-mean), $\pi= 0.5$ and $a = 0.8$. [Equation 12](#eq-chernoff-kl-choice) gives the best $t$:
>
> $$\begin{aligned}
> \text{e}^{t}
> &= \frac{0.8 \cdot 0.5}{0.5 \cdot 0.2}
> && \text{(substitute)} \\
> &= 4
> && \text{(divide)}
> \end{aligned}
> \tag{19}$$
>
> This number is the reason for the choice $t = \log 4$ there. [Figure 2](#fig-chernoff-kl-best) draws the factor for other values of $t$.
>
> > **NOTE:**
> >
> > Show code
> >
> > ``` downlit
> > heads_share <- 0.8
> > best_input <- log(4)
> >
> > factor_curve <-
> >   tibble::tibble(step = 0:300) |>
> >   dplyr::mutate(
> >     input = step / 100,
> >     factor_value = exp(-input * heads_share) * (1 + exp(input)) / 2
> >   )
> >
> > best_point <-
> >   tibble::tibble(input = best_input) |>
> >   dplyr::mutate(
> >     factor_value = exp(-input * heads_share) * (1 + exp(input)) / 2
> >   )
> >
> > input_label <- "Input of the moment generating function (t)"
> > factor_label <- "Factor for each flip"
> >
> > factor_plot <-
> >   factor_curve |>
> >   ggplot2::ggplot() +
> >   ggplot2::aes(
> >     x = input,
> >     y = factor_value
> >   ) +
> >   ggplot2::geom_line() +
> >   ggplot2::geom_point(
> >     data = best_point,
> >     size = 2.5
> >   ) +
> >   ggplot2::labs(
> >     x = input_label,
> >     y = factor_label
> >   )
> >
> > print(factor_plot)
> > ```
> >
> > [![A curve that starts at 1 when t is 0, falls to a lowest point of about 0.82 near t = 1.39, where there is a dot, and rises again to about 0.96 at t = 3.](chernoff-bound_files/figure-html/unnamed-chunk-3-1.png)](chernoff-bound_files/figure-html/unnamed-chunk-3-1.png "Figure 2: The factor by which the bound for a share of heads of at least 80% falls at each flip, with a dot at the best t")
> >
> > Figure 2: The factor by which the [bound](https://morrison-lab.github.io/mcs/chapters/subsets.html#def-bound) for a share of heads of at least 80% falls at each flip, with a dot at the best t

> **NOTE:**
>
> **Exercise 1 (Finding how many bits make a 5% share of flips improbable)**
>
> A channel flips each [bit](https://morrison-lab.github.io/mcs/chapters/divisibility.html#def-binary-digit) [independently](independence.llms.md#def-indpt) with [probability](probability-basics.llms.md#def-probability) $0.01$.
>
> For which numbers of bits $n$ does [Theorem 3](#thm-chernoff-kl) show that at least $5\%$ of the bits are flipped with probability at most $0.01$?

> **NOTE:**
>
> *Solution 1*.
>
> Here $\pi= 0.01$ and $a = 0.05$:
>
> $$\begin{aligned}
> {{D_{\mathrm{KL}}}\mathopen{}\left(p \,\Vert\, q\right)\mathclose{}}
> &= 0.05 \log \frac{0.05}{0.01} + 0.95 \log \frac{0.95}{0.99}
> && \text{(}\href{#eq-chernoff-kl-divergence}{\text{Equation~10}}\text{)} \\
> &\approx 0.0413
> && \text{(compute)}
> \end{aligned}
> \tag{20}$$
>
> The [bound](https://morrison-lab.github.io/mcs/chapters/subsets.html#def-bound) is at most $0.01$ when $n$ is large enough:
>
> $$\begin{aligned}
> \text{e}^{-n {{D_{\mathrm{KL}}}\mathopen{}\left(p \,\Vert\, q\right)\mathclose{}}} \le 0.01
> &\iff n \ge \frac{\log 100}{{{D_{\mathrm{KL}}}\mathopen{}\left(p \,\Vert\, q\right)\mathclose{}}}
> && \text{(take logarithms)} \\
> &\iff n \ge 112
> && \text{(} 4.605 / 0.0413 \approx 111.5 \text{)}
> \end{aligned}
> \tag{21}$$
>
> So [Theorem 3](#thm-chernoff-kl) shows it for $n \ge 112$. [Hoeffding’s inequality](limit-theorems.llms.md#thm-hoeffding) needs $\text{e}^{-2n \cdot 0.04^2} \le 0.01$, which holds only from $n = 1440$ on.

# 4 The divergence as a rate

> **NOTE:**
>
> **Theorem 5 (The probability of a large share of successes is at least the Chernoff bound over n + 1)**
>
> Let $X_1, \ldots, X_n$, $\pi$, $a$, $p$, and $q$ be as in [Theorem 3](#thm-chernoff-kl), and let $na$ be a whole number. Then the [probability](probability-basics.llms.md#def-probability) ${\Pr\mathopen{}\left({{\bar{X}}_{n}} \ge a\right)\mathclose{}}$ that this share is at least $a$ is at least $\text{e}^{-n {{D_{\mathrm{KL}}}\mathopen{}\left(p \,\Vert\, q\right)\mathclose{}}}$ over $n + 1$:
>
> $${\Pr\mathopen{}\left({{\bar{X}}_{n}} \ge a\right)\mathclose{}} \ge \frac{1}{n + 1} \, \text{e}^{-n {{D_{\mathrm{KL}}}\mathopen{}\left(p \,\Vert\, q\right)\mathclose{}}}
> \tag{22}$$

> **NOTE:**
>
> *Proof*. Let $k \stackrel{\text{def}}{=}na$, and let $S \stackrel{\text{def}}{=}\sum_{i=1}^nX_i$, which has a [binomial distribution](distributions.llms.md#thm-binomial-sum-bernoulli). Let $T \sim {\operatorname{Bin}\mathopen{}\left(n, a\right)\mathclose{}}$.
>
> First compare the [probabilities](probability-basics.llms.md#def-probability) that $S$ and $T$ give to $k$:
>
> $$\begin{aligned}
> \frac{\mathbb{P}(S = k)}{\mathbb{P}(T = k)}
> &= \frac{\pi^k (1 - \pi)^{n - k}}{a^k (1 - a)^{n - k}}
> && \text{(binomial PMFs)} \\
> &= \mathopen{}\left(\frac{\pi}{a}\right)\mathclose{}^{na} \mathopen{}\left(\frac{1 - \pi}{1 - a}\right)\mathclose{}^{n(1 - a)}
> && \text{(} k = na \text{)} \\
> &= \text{e}^{-n {{D_{\mathrm{KL}}}\mathopen{}\left(p \,\Vert\, q\right)\mathclose{}}}
> && \text{(}\href{#eq-chernoff-kl-divergence}{\text{Equation~10}}\text{)}
> \end{aligned}
> \tag{23}$$
>
> Next, no value of $T$ is more likely than $k$. For $j \in {\mathopen{}\left\{0, \ldots, n - 1\right\}\mathclose{}}$:
>
> $$\frac{\mathbb{P}(T = j + 1)}{\mathbb{P}(T = j)} = \frac{(n - j) a}{(j + 1)(1 - a)}
> \tag{24}$$
>
> This [ratio](https://morrison-lab.github.io/mds/algebra-sums.html#def-ratio) is at least $1$ [exactly when](https://morrison-lab.github.io/mcs/chapters/propositional-logic.html#def-iff) $j + 1 \le na + a$. If $j < k$, then $j + 1 \le na$, so the probabilities do not fall before $k$. If $j \ge k$, then $j + 1 \ge na + 1$, which is more than $na + a$, so the probabilities fall after $k$.
>
> The $n + 1$ probabilities of the values of $T$ add to $1$, and the largest is $\mathbb{P}(T = k)$:
>
> $$\mathbb{P}(T = k) \ge \frac{1}{n + 1}
> \tag{25}$$
>
> If $S = k$, then the share of successes is $a$. So [Theorem: An event has at least the probability of every event inside it](probability-basics.llms.md#thm-prob-monotone) gives:
>
> $$\begin{aligned}
> {\Pr\mathopen{}\left({{\bar{X}}_{n}} \ge a\right)\mathclose{}}
> &\ge \mathbb{P}(S = k)
> && \text{(} S = k \text{ gives the share } a \text{)} \\
> &= \mathbb{P}(T = k) \, \text{e}^{-n {{D_{\mathrm{KL}}}\mathopen{}\left(p \,\Vert\, q\right)\mathclose{}}}
> && \text{(}\href{#eq-chernoff-kl-lower-ratio}{\text{Equation~23}}\text{)} \\
> &\ge \frac{1}{n + 1} \, \text{e}^{-n {{D_{\mathrm{KL}}}\mathopen{}\left(p \,\Vert\, q\right)\mathclose{}}}
> && \text{(}\href{#eq-chernoff-kl-lower-largest}{\text{Equation~25}}\text{)}
> \end{aligned}
> \tag{26}$$

> **NOTE:**
>
> **Example 5 (The rate at which a large share of flipped bits becomes improbable)**
>
> Take the channel of [Example 3](#exm-chernoff-kl), with a number $n$ of [bits](https://morrison-lab.github.io/mcs/chapters/divisibility.html#def-binary-digit) that is a multiple of $5$. Then $0.2 n$ is a whole number, as [Theorem 5](#thm-chernoff-kl-lower) asks. Let $r_n$ be this [rate](https://morrison-lab.github.io/mds/algebra-sums.html#def-rate) per bit:
>
> $$r_n \stackrel{\text{def}}{=}-\frac{1}{n} \log {\Pr\mathopen{}\left({{\bar{X}}_{n}} \ge 0.2\right)\mathclose{}}
> \tag{27}$$
>
> Take the [logarithm](https://morrison-lab.github.io/mds/algebra-exponentials.html#def-natural-log) of both sides of [Equation 9](#eq-chernoff-kl) and of [Equation 22](#eq-chernoff-kl-lower), and multiply by $-\frac{1}{n}$:
>
> $$r_n \in \mathopen{}\left[{{D_{\mathrm{KL}}}\mathopen{}\left(p \,\Vert\, q\right)\mathclose{}}, \; {{D_{\mathrm{KL}}}\mathopen{}\left(p \,\Vert\, q\right)\mathclose{}} + \frac{\log(n + 1)}{n}\right]\mathclose{}
> \tag{28}$$
>
> The last [fraction](https://morrison-lab.github.io/mds/algebra-sums.html#def-fraction) [tends to](https://morrison-lab.github.io/mds/algebra-polynomials.html#def-sequence-limit) $0$ as $n$ grows through the multiples of $5$, so $r_n$ tends to the [KL divergence](cross-entropy.llms.md#def-kl-divergence). [Figure 3](#fig-chernoff-kl-lower) shows $r_n$ and the ends of the [interval](https://morrison-lab.github.io/mcs/chapters/subsets.html#def-interval).
>
> > **NOTE:**
> >
> > Show code
> >
> > ``` downlit
> > channel_flip <- 0.1
> > channel_share <- 0.2
> > flip_term <- channel_share * log(channel_share / channel_flip)
> > kept_share <- 1 - channel_share
> > channel_kept <- 1 - channel_flip
> > still_term <- kept_share * log(kept_share / channel_kept)
> > channel_divergence <- flip_term + still_term
> >
> > bit_counts <- c(10, 20, 50, 100, 200, 300, 500, 750, 1000, 1500, 2000)
> >
> > flip_rates <-
> >   tibble::tibble(bits = bit_counts) |>
> >   dplyr::mutate(
> >     most_below = bits / 5 - 1,
> >     log_probability = stats::pbinom(
> >       most_below,
> >       size = bits,
> >       prob = channel_flip,
> >       lower.tail = FALSE,
> >       log.p = TRUE
> >     ),
> >     rate = -log_probability / bits,
> >     upper_rate = channel_divergence + log(bits + 1) / bits
> >   )
> >
> > rate_bits_label <- "Number of bits (n)"
> > rate_label <- "Rate per bit"
> >
> > rates_plot <-
> >   flip_rates |>
> >   ggplot2::ggplot() +
> >   ggplot2::aes(x = bits) +
> >   ggplot2::geom_line(ggplot2::aes(y = upper_rate)) +
> >   ggplot2::geom_point(ggplot2::aes(y = rate)) +
> >   ggplot2::geom_hline(
> >     yintercept = channel_divergence,
> >     linetype = "dashed"
> >   ) +
> >   ggplot2::expand_limits(y = 0) +
> >   ggplot2::labs(
> >     x = rate_bits_label,
> >     y = rate_label
> >   )
> >
> > print(rates_plot)
> > ```
> >
> > [![Dots for the rate fall from about 0.13 at 10 bits toward a dashed horizontal line at 0.0444. They stay above that line and below a falling solid curve, and the gap shrinks as the number of bits grows to 2000.](chernoff-bound_files/figure-html/unnamed-chunk-5-1.png)](chernoff-bound_files/figure-html/unnamed-chunk-5-1.png "Figure 3: The rate per bit in Equation 27, drawn as dots, between the KL divergence, drawn as a dashed line, and the upper end of the interval in Equation 28, drawn as a solid curve")
> >
> > Figure 3: The [rate](https://morrison-lab.github.io/mds/algebra-sums.html#def-rate) per [bit](https://morrison-lab.github.io/mcs/chapters/divisibility.html#def-binary-digit) in [Equation 27](#eq-exm-chernoff-kl-rate), drawn as dots, between the [KL divergence](cross-entropy.llms.md#def-kl-divergence), drawn as a dashed line, and the upper end of the [interval](https://morrison-lab.github.io/mcs/chapters/subsets.html#def-interval) in [Equation 28](#eq-exm-chernoff-kl-lower), drawn as a solid curve

# References

\[1\]

Wikipedia contributors, “Chernoff bound — Wikipedia, the free encyclopedia.” 2027. Available: <https://en.wikipedia.org/wiki/Chernoff_bound>

Back to top
