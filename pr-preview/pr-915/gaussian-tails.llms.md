# Gaussian tails and errors from noise

Code

Published

Last modified: 2027-01-02 04:28:31 (PST)

[Noise](variance-covariance.llms.md#rem-conditional-marginal-noise) on a wire can turn one message into another. It does so only when it is larger than half the [distance](https://morrison-lab.github.io/lads/linear-algebra-orthogonality.html#def-euclidean-distance) between the two. This page finds simple [bounds](https://morrison-lab.github.io/mcs/chapters/subsets.html#def-bound) for the [probability](probability-basics.llms.md#def-probability) that a [Gaussian](random-variables.llms.md#def-normal) variable is that large, and it uses them for two messages and then for many.

# 1 One answer in noise

> **NOTE:**
>
> **Exercise 1 (An answer sent as a voltage)**
>
> A wire carries one answer, yes or no. The sender puts 1 volt on the wire for a yes and $-1$ volt for a no. [Noise](variance-covariance.llms.md#rem-conditional-marginal-noise) adds a [Gaussian](random-variables.llms.md#def-normal) voltage with [mean](expectation.llms.md#def-expectation) 0 and [variance](variance-covariance.llms.md#def-variance) $\tfrac{1}{4}$. The receiver reads a yes if the received voltage is positive, and a no otherwise.
>
> What is the [probability](probability-basics.llms.md#def-probability) that the receiver reads the wrong answer?

> **NOTE:**
>
> *Solution 1*.
>
> Let $X \sim {\operatorname{N}\mathopen{}\left(0, \tfrac{1}{4}\right)\mathclose{}}$ be the [noise](variance-covariance.llms.md#rem-conditional-marginal-noise). Its [standard deviation](variance-covariance.llms.md#def-sd) is $\tfrac{1}{2}$, so $Z \stackrel{\text{def}}{=}2 X$ is a [standard Gaussian](random-variables.llms.md#def-std-normal) variable.
>
> A sent no is read as a yes if $-1 + X$ is positive:
>
> $$\begin{aligned}
> {\Pr\mathopen{}\left(-1 + X > 0\right)\mathclose{}}
> &= {\Pr\mathopen{}\left(Z > 2\right)\mathclose{}}
> && \text{(multiply by 2)} \\
> &= 1 - \Phi(2)
> && \text{(complement)} \\
> &\approx 0.023
> && \text{(evaluate)}
> \end{aligned}
> \tag{1}$$
>
> A sent yes is read as a no if $X \le -1$. The [density of](random-variables.llms.md#def-pdf) $X$ has the same value at $x$ and at $-x$, so this [probability](probability-basics.llms.md#def-probability) is also $0.023$. The receiver reads the wrong answer with probability $0.023$, whichever answer is sent.
>
> MacKay [\[1, Exercise 9.18\]](#ref-mackay2003information) asks for the same probability with letters in place of the numbers.

# 2 Bounds for the tail

> **NOTE:**
>
> **Theorem 1 (A standard Gaussian variable is at least** $z$ with a probability of at most its density at $z$ divided by $z$)
>
> Let $Z$ have the [standard Gaussian distribution](random-variables.llms.md#def-std-normal), with [density](random-variables.llms.md#def-pdf) $\phi$. Let $z$ be a positive number. The [probability](probability-basics.llms.md#def-probability) ${\Pr\mathopen{}\left(Z \ge z\right)\mathclose{}}$ is at most $\phi(z) / z$ [\[2\]](#ref-wikipedia_q_function):
>
> $${\Pr\mathopen{}\left(Z \ge z\right)\mathclose{}} \le \frac{\phi(z)}{z}
> \tag{2}$$

> **NOTE:**
>
> *Proof*. The [density](random-variables.llms.md#def-pdf) is $\phi(u) = \tfrac{1}{\sqrt{2 \pi}} \text{e}^{-u^2 / 2}$. The [chain rule](https://morrison-lab.github.io/mds/calculus-derivatives.html#thm-chain-rule) gives $-\phi$ the [derivative](https://morrison-lab.github.io/mds/calculus-derivatives.html#def-derivative) $u \, \phi(u)$. For $u \ge z$ the number $u / z$ is at least $1$:
>
> $$\begin{aligned}
> {\Pr\mathopen{}\left(Z \ge z\right)\mathclose{}}
> &= \int_z^{\infty} \phi(u) \, du
> && \text{(integrate the density function)} \\
> &\le \int_z^{\infty} \frac{u}{z} \, \phi(u) \, du
> && \text{(} u / z \ge 1 \text{)} \\
> &= \frac{1}{z} \mathopen{}\left(\phi(z) - 0\right)\mathclose{}
> && \text{(antiderivative } -\phi\text{)} \\
> &= \frac{\phi(z)}{z}
> && \text{(multiply)}
> \end{aligned}
> \tag{3}$$
>
> The $0$ is the [limit](https://morrison-lab.github.io/mds/calculus-improper-integrals.html#def-limit-at-infinity) of $\phi(u)$ for large $u$.

> **NOTE:**
>
> **Example 1 (The bound for a wrong answer is a fifth too large)**
>
> The [probability](probability-basics.llms.md#def-probability) of a wrong answer in [Solution 1](#sol-sent-answer) is ${\Pr\mathopen{}\left(Z > 2\right)\mathclose{}} \approx 0.0228$. The [density](random-variables.llms.md#def-pdf) at $2$ is $\tfrac{1}{\sqrt{2 \pi}} \text{e}^{-2} \approx 0.0540$. [Theorem 1](#thm-gaussian-tail-upper) says that the probability is at most $\tfrac{0.0540}{2} = 0.0270$. This [bound](https://morrison-lab.github.io/mcs/chapters/subsets.html#def-bound) is about $19\%$ larger than the exact value. It needs no table and no computer program for $\Phi$.

> **NOTE:**
>
> **Theorem 2 (A standard Gaussian variable is at least** $z$ with a probability of at least $z / (z^2 + 1)$ times its density at $z$)
>
> Let $Z$ have the [standard Gaussian distribution](random-variables.llms.md#def-std-normal), with [density](random-variables.llms.md#def-pdf) $\phi$. Let $z$ be a positive number. The [probability](probability-basics.llms.md#def-probability) ${\Pr\mathopen{}\left(Z \ge z\right)\mathclose{}}$ is at least $z \, \phi(z) / (z^2 + 1)$ [\[2\]](#ref-wikipedia_q_function):
>
> $${\Pr\mathopen{}\left(Z \ge z\right)\mathclose{}} \ge \frac{z}{z^2 + 1} \, \phi(z)
> \tag{4}$$

> **NOTE:**
>
> *Proof*. The [derivative](https://morrison-lab.github.io/mds/calculus-derivatives.html#def-derivative) of $\phi(u)$ is $-u \, \phi(u)$. The [quotient rule](https://morrison-lab.github.io/mds/calculus-derivatives.html#thm-quotient-rule) gives:
>
> $$\begin{aligned}
> \frac{d}{du} \mathopen{}\left(\frac{\phi(u)}{u}\right)\mathclose{}
> &= \frac{-u \, \phi(u) \cdot u - \phi(u)}{u^2}
> && \text{(quotient rule)} \\
> &= -\mathopen{}\left(1 + \frac{1}{u^2}\right)\mathclose{} \phi(u)
> && \text{(divide by } u^2 \text{)}
> \end{aligned}
> \tag{5}$$
>
> The [quotient](https://morrison-lab.github.io/mds/algebra-sums.html#def-quotient) $\phi(u) / u$ goes to $0$ for large $u$. For $u \ge z$ the number $1 / u^2$ is at most $1 / z^2$:
>
> $$\begin{aligned}
> \frac{\phi(z)}{z}
> &= \int_z^{\infty} \mathopen{}\left(1 + \frac{1}{u^2}\right)\mathclose{} \phi(u) \, du
> && \text{(}\href{#eq-gaussian-tail-lower-derivative}{\text{Equation~5}}\text{)} \\
> &\le \mathopen{}\left(1 + \frac{1}{z^2}\right)\mathclose{} \int_z^{\infty} \phi(u) \, du
> && \text{(} 1 / u^2 \le 1 / z^2 \text{)} \\
> &= \frac{z^2 + 1}{z^2} \, {\Pr\mathopen{}\left(Z \ge z\right)\mathclose{}}
> && \text{(common denominator)}
> \end{aligned}
> \tag{6}$$
>
> Multiply both sides by $z^2 / (z^2 + 1)$.

> **NOTE:**
>
> **Example 2 (The two bounds come together for large values)**
>
> [Theorem 2](#thm-gaussian-tail-lower) says that the [probability](probability-basics.llms.md#def-probability) of a wrong answer in [Solution 1](#sol-sent-answer) is at least $\tfrac{2}{5} \cdot 0.0540 = 0.0216$. With [Example 1](#exm-gaussian-tail-upper), it lies between $0.0216$ and $0.0270$.
>
> The [upper bound](https://morrison-lab.github.io/mds/algebra-convexity.html#def-upper-bound) $\phi(z) / z$ is $1 + \tfrac{1}{z^2}$ times the [lower bound](https://morrison-lab.github.io/mds/algebra-convexity.html#def-lower-bound):
>
> - For $z = 2$ it is $25\%$ larger.
> - For $z = 5$ it is $4\%$ larger.
>
> The exact value lies between the two, so each of them is within $4\%$ of it at $z = 5$. [Figure 1](#fig-gaussian-tail-bounds) shows each [bound](https://morrison-lab.github.io/mcs/chapters/subsets.html#def-bound) as a multiple of the exact probability. Near $z = 0$ the two say little: the upper bound grows without end, and the lower bound goes to $0$.
>
> > **NOTE:**
> >
> > Show code
> >
> > ``` downlit
> > thresholds <- seq(
> >   from = 0.5,
> >   to = 5,
> >   by = 0.01
> > )
> > exact_tails <- stats::pnorm(
> >   thresholds,
> >   lower.tail = FALSE
> > )
> > heights <- stats::dnorm(thresholds)
> > upper_ratio <- heights / thresholds / exact_tails
> > lower_ratio <- heights * thresholds / (thresholds^2 + 1) / exact_tails
> > upper_rows <- tibble::tibble(
> >   threshold = thresholds,
> >   ratio = upper_ratio,
> >   bound = "upper bound"
> > )
> > lower_rows <- tibble::tibble(
> >   threshold = thresholds,
> >   ratio = lower_ratio,
> >   bound = "lower bound"
> > )
> > ratio_rows <- dplyr::bind_rows(
> >   upper_rows,
> >   lower_rows
> > )
> > bound_colors <- c("#0072B2", "#D55E00")
> > threshold_label <- "Threshold (z)"
> > ratio_label <- "Bound divided by exact value"
> >
> > ratio_rows |>
> >   ggplot2::ggplot() +
> >   ggplot2::aes(
> >     x = threshold,
> >     y = ratio,
> >     color = bound
> >   ) +
> >   ggplot2::geom_hline(
> >     yintercept = 1,
> >     linetype = "dashed"
> >   ) +
> >   ggplot2::geom_line(linewidth = 1) +
> >   ggplot2::scale_color_manual(
> >     name = NULL,
> >     values = bound_colors
> >   ) +
> >   ggplot2::expand_limits(
> >     x = 0,
> >     y = 0
> >   ) +
> >   ggplot2::labs(
> >     x = threshold_label,
> >     y = ratio_label
> >   ) +
> >   ggplot2::theme_minimal() +
> >   ggplot2::theme(legend.position = "bottom")
> > ```
> >
> > [![Two curves against z from 0.5 to 5. The upper bound divided by the exact value falls from 2.3 to 1.04. The lower bound divided by the exact value rises from 0.46 to nearly 1. A dashed line marks 1.](gaussian-tails_files/figure-html/unnamed-chunk-3-1.png)](gaussian-tails_files/figure-html/unnamed-chunk-3-1.png "Figure 1: The bounds of Theorem 1 and Theorem 2, as multiples of the exact probability {\Pr\mathopen{}\left(Z \ge z\right)\mathclose{}}.")
> >
> > Figure 1: The [bounds](https://morrison-lab.github.io/mcs/chapters/subsets.html#def-bound) of [Theorem 1](#thm-gaussian-tail-upper) and [Theorem 2](#thm-gaussian-tail-lower), as multiples of the exact [probability](probability-basics.llms.md#def-probability) ${\Pr\mathopen{}\left(Z \ge z\right)\mathclose{}}$.

> **NOTE:**
>
> **Theorem 3 (A standard Gaussian variable is at least** $z$ with a probability of at most half of $\text{e}^{-z^2 / 2}$)
>
> Let $Z$ have the [standard Gaussian distribution](random-variables.llms.md#def-std-normal). Let $z$ be a nonnegative number. The [probability](probability-basics.llms.md#def-probability) ${\Pr\mathopen{}\left(Z \ge z\right)\mathclose{}}$ is at most $\tfrac{1}{2} \text{e}^{-z^2 / 2}$:
>
> $${\Pr\mathopen{}\left(Z \ge z\right)\mathclose{}} \le \frac{1}{2} \text{e}^{-\frac{z^2}{2}}
> \tag{7}$$

> **NOTE:**
>
> *Proof*. Let $\phi$ be the [density of](random-variables.llms.md#def-pdf) $Z$. Move the start of the [integral](https://morrison-lab.github.io/mds/measures-integrals.html#def-integral) to $0$, and multiply out the [square](https://morrison-lab.github.io/mds/algebra-basics.html#def-square) in the [exponent](https://morrison-lab.github.io/mds/algebra-basics.html#def-power-exponent):
>
> $$\begin{aligned}
> {\Pr\mathopen{}\left(Z \ge z\right)\mathclose{}}
> &= \int_z^{\infty} \phi(t) \, dt
> && \text{(integrate the density function)} \\
> &= \int_0^{\infty} \phi(z + u) \, du
> && \text{(} t = z + u \text{)} \\
> &= \text{e}^{-\frac{z^2}{2}} \int_0^{\infty} \text{e}^{-z u} \, \phi(u) \, du
> && \text{(} (z + u)^2 = z^2 + 2 z u + u^2 \text{)} \\
> &\le \text{e}^{-\frac{z^2}{2}} \int_0^{\infty} \phi(u) \, du
> && \text{(} \text{e}^{-z u} \le 1 \text{)} \\
> &= \frac{1}{2} \text{e}^{-\frac{z^2}{2}}
> && \text{(half lies above 0)}
> \end{aligned}
> \tag{8}$$
>
> In the last equality, [half of the probability](random-variables.llms.md#exm-std-normal) lies above $0$.

> **NOTE:**
>
> **Example 3 (The bound with the factor one half is exact at 0)**
>
> At $z = 0$ the [bound](https://morrison-lab.github.io/mcs/chapters/subsets.html#def-bound) of [Theorem 3](#thm-gaussian-tail-half) is $\tfrac{1}{2}$, which is the exact [probability](probability-basics.llms.md#def-probability) ${\Pr\mathopen{}\left(Z \ge 0\right)\mathclose{}}$. The bound $\phi(z) / z$ of [Theorem 1](#thm-gaussian-tail-upper) does not exist there.
>
> At $z = 2$ the bound of [Theorem 3](#thm-gaussian-tail-half) is $\tfrac{1}{2} \text{e}^{-2} \approx 0.068$. It is three times the exact value $0.023$ in [Solution 1](#sol-sent-answer), and [Theorem 1](#thm-gaussian-tail-upper) is closer with $0.027$. In general $\phi(z) / z$ is the smaller one of the two when $z$ is more than $\sqrt{2 / \pi} \approx 0.80$.
>
> The bound with $\tfrac{1}{2}$ is still useful for large $z$, because it is simpler. Its [logarithm](https://morrison-lab.github.io/mds/algebra-exponentials.html#def-logarithm) is $-\tfrac{z^2}{2}$ minus a fixed number. The logarithm of $\phi(z) / z$ also has a term with $\log z$.

# 3 Two vectors in noise

> **NOTE:**
>
> **Theorem 4 (Noise moves a vector closer to another one with a probability that depends on the distance of the two)**
>
> Let $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{a}}\vphantom{a}}$ and $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{b}}\vphantom{b}}$ be two [vectors](https://morrison-lab.github.io/lads/linear-algebra-vectors.html#def-real-coordinate-space) with $n$ entries, at a positive [distance](https://morrison-lab.github.io/lads/linear-algebra-orthogonality.html#def-euclidean-distance) $d$ from each other. Let $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{X}}\vphantom{X}}$ be a [random vector](random-vectors.llms.md#def-random-vector) with $n$ [independent](independence.llms.md#def-indpt) entries $X_i\sim {\operatorname{N}\mathopen{}\left(0, \sigma^2\right)\mathclose{}}$, and let $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{Y}}\vphantom{Y}}\stackrel{\text{def}}{=}\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{a}}\vphantom{a}}+ \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{X}}\vphantom{X}}$. The [probability](probability-basics.llms.md#def-probability) ${\Pr\mathopen{}\left(\mathopen{}\left\lVert\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{Y}}\vphantom{Y}}- \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{b}}\vphantom{b}}\right\rVert\mathclose{} \le \mathopen{}\left\lVert\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{Y}}\vphantom{Y}}- \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{a}}\vphantom{a}}\right\rVert\mathclose{}\right)\mathclose{}}$ that $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{Y}}\vphantom{Y}}$ is at least as close to $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{b}}\vphantom{b}}$ as to $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{a}}\vphantom{a}}$ is $1 - \Phi\mathopen{}\left(d / (2 \sigma)\right)\mathclose{}$ [\[3\]](#ref-wikipedia_pairwise_error_probability):
>
> $${\Pr\mathopen{}\left(\mathopen{}\left\lVert\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{Y}}\vphantom{Y}}- \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{b}}\vphantom{b}}\right\rVert\mathclose{} \le \mathopen{}\left\lVert\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{Y}}\vphantom{Y}}- \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{a}}\vphantom{a}}\right\rVert\mathclose{}\right)\mathclose{}} = 1 - \Phi\mathopen{}\left(\frac{d}{2 \sigma}\right)\mathclose{}
> \tag{9}$$

> **NOTE:**
>
> *Proof*. Let $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{u}}\vphantom{u}}\stackrel{\text{def}}{=}\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{b}}\vphantom{b}} - \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{a}}\vphantom{a}}$, which has [length](https://morrison-lab.github.io/lads/linear-algebra-orthogonality.html#def-euclidean-norm) $d$.
>
> **Which values of the [noise](variance-covariance.llms.md#rem-conditional-marginal-noise) matter.** The [vector](https://morrison-lab.github.io/lads/linear-algebra-vectors.html#def-real-coordinate-space) $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{Y}}\vphantom{Y}}- \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{a}}\vphantom{a}}$ is $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{X}}\vphantom{X}}$, and $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{Y}}\vphantom{Y}}- \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{b}}\vphantom{b}}$ is $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{X}}\vphantom{X}}- \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{u}}\vphantom{u}}$:
>
> $$\begin{aligned}
> {\mathopen{}\left\lVert\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{Y}}\vphantom{Y}}- \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{b}}\vphantom{b}}\right\rVert\mathclose{}}^2
> &= {\mathopen{}\left\lVert\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{X}}\vphantom{X}}- \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{u}}\vphantom{u}}\right\rVert\mathclose{}}^2
> && \text{(} \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{Y}}\vphantom{Y}}= \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{a}}\vphantom{a}}+ \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{X}}\vphantom{X}}\text{)} \\
> &= {\mathopen{}\left\lVert\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{X}}\vphantom{X}}\right\rVert\mathclose{}}^2 - 2 \, \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{u}}\vphantom{u}} \cdot \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{X}}\vphantom{X}} + d^2
> && \text{(multiply out)}
> \end{aligned}
> \tag{10}$$
>
> The squared [distance](https://morrison-lab.github.io/lads/linear-algebra-orthogonality.html#def-euclidean-distance) from $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{Y}}\vphantom{Y}}$ to $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{a}}\vphantom{a}}$ is ${\mathopen{}\left\lVert\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{X}}\vphantom{X}}\right\rVert\mathclose{}}^2$. So $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{Y}}\vphantom{Y}}$ is at least as close to $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{b}}\vphantom{b}}$ exactly if the [dot product](https://morrison-lab.github.io/lads/linear-algebra-vectors.html#def-dot-product) $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{u}}\vphantom{u}} \cdot \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{X}}\vphantom{X}}$ is at least $d^2 / 2$.
>
> **The [distribution](random-variables.llms.md#def-distribution) of the dot product.** The dot product is the [sum](https://morrison-lab.github.io/mds/algebra-sums.html#def-summation) of the terms $u_iX_i$. A term with $u_i= 0$ adds nothing. Every term with $u_i\ne 0$ [has the distribution](cumulative-distributions.llms.md#thm-normal-affine) ${\operatorname{N}\mathopen{}\left(0, u_i^2 \sigma^2\right)\mathclose{}}$. The terms are [independent](independence.llms.md#thm-indpt-functions). Add them one at a time. Each new term is [independent of the sum so far](independence.llms.md#rem-indpt-groups), so the [sum rule for Gaussian variables](sums.llms.md#thm-gaussian-sum) adds the [variances](variance-covariance.llms.md#def-variance):
>
> $$\begin{aligned}
> \sum_{i=1}^nu_i^2 \sigma^2
> &= {\mathopen{}\left\lVert\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{u}}\vphantom{u}}\right\rVert\mathclose{}}^2 \, \sigma^2
> && \text{(squared length)} \\
> &= d^2 \sigma^2
> && \text{(length } d \text{)}
> \end{aligned}
> \tag{11}$$
>
> So $Z \stackrel{\text{def}}{=}\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{u}}\vphantom{u}} \cdot \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{X}}\vphantom{X}} / (d \sigma)$ is a [standard Gaussian](random-variables.llms.md#def-std-normal) variable.
>
> **The [probability](probability-basics.llms.md#def-probability).** [Divide](https://morrison-lab.github.io/mds/algebra-sums.html#def-quotient) both sides of the [inequality](https://morrison-lab.github.io/mcs/chapters/divisibility.html#def-inequality) by $d \sigma$:
>
> $$\begin{aligned}
> {\Pr\mathopen{}\left(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{u}}\vphantom{u}} \cdot \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{X}}\vphantom{X}} \ge \frac{d^2}{2}\right)\mathclose{}}
> &= {\Pr\mathopen{}\left(Z \ge \frac{d}{2 \sigma}\right)\mathclose{}}
> && \text{(divide by } d \sigma\text{)} \\
> &= 1 - \Phi\mathopen{}\left(\frac{d}{2 \sigma}\right)\mathclose{}
> && \text{(} Z \text{ is continuous)}
> \end{aligned}
> \tag{12}$$

> **NOTE:**
>
> **Example 4 (Sending an answer more than once)**
>
> The sender of [Exercise 1](#exr-sent-answer) sends the same answer $n$ times. The wire is worse now: the [noise](variance-covariance.llms.md#rem-conditional-marginal-noise) values are [independent](independence.llms.md#def-indpt) with [variance](variance-covariance.llms.md#def-variance) $1$. A yes is the [vector](https://morrison-lab.github.io/lads/linear-algebra-vectors.html#def-real-coordinate-space) $(1, \ldots, 1)$, and a no is $(-1, \ldots, -1)$. Each of the $n$ entries differs by $2$, so the squared [distance](https://morrison-lab.github.io/lads/linear-algebra-orthogonality.html#def-euclidean-distance) is $4 n$, and the distance is $d = 2 \sqrt{n}$.
>
> The receiver picks the closer one of the two vectors. [Theorem 4](#thm-nearest-signal) says that it is wrong with [probability](probability-basics.llms.md#def-probability) $1 - \Phi(\sqrt{n})$:
>
> - $0.159$ for $n = 1$
> - $0.079$ for $n = 2$
> - $0.0013$ for $n = 9$
>
> [Figure 2](#fig-nearest-signal) shows 400 simulated messages for $n = 2$ when a yes is sent. Only the noise in the direction from one sent vector to the other matters. Noise that is [orthogonal](https://morrison-lab.github.io/lads/linear-algebra-orthogonality.html#def-orthogonal-vectors) to this direction moves a received vector parallel to the dashed [line](https://morrison-lab.github.io/mds/algebra-polynomials.html#def-affine-function) in the figure, and never across it.
>
> > **NOTE:**
> >
> > Show code
> >
> > ``` downlit
> > set.seed(912)
> > point_count <- 400
> > first_noise <- stats::rnorm(point_count)
> > second_noise <- stats::rnorm(point_count)
> > first_voltage <- 1 + first_noise
> > second_voltage <- 1 + second_noise
> > is_wrong <- first_voltage + second_voltage <= 0
> > readings <- ifelse(
> >   test = is_wrong,
> >   yes = "read as no",
> >   no = "read as yes"
> > )
> > received <- tibble::tibble(
> >   first = first_voltage,
> >   second = second_voltage,
> >   reading = readings
> > )
> > signals <- tibble::tribble(
> >   ~first, ~second,
> >   1, 1,
> >   -1, -1
> > )
> > reading_colors <- c("#0072B2", "#D55E00")
> > first_label <- "First received voltage"
> > second_label <- "Second received voltage"
> >
> > received |>
> >   ggplot2::ggplot() +
> >   ggplot2::aes(
> >     x = first,
> >     y = second
> >   ) +
> >   ggplot2::geom_abline(
> >     intercept = 0,
> >     slope = -1,
> >     linetype = "dashed"
> >   ) +
> >   ggplot2::geom_point(
> >     mapping = ggplot2::aes(
> >       color = reading,
> >       shape = reading
> >     ),
> >     alpha = 0.6
> >   ) +
> >   ggplot2::geom_point(
> >     data = signals,
> >     size = 4
> >   ) +
> >   ggplot2::scale_color_manual(
> >     name = NULL,
> >     values = reading_colors
> >   ) +
> >   ggplot2::scale_shape_discrete(name = NULL) +
> >   ggplot2::coord_equal() +
> >   ggplot2::labs(
> >     x = first_label,
> >     y = second_label
> >   ) +
> >   ggplot2::theme_minimal() +
> >   ggplot2::theme(legend.position = "bottom")
> > ```
> >
> > [![Scatterplot of the first against the second received voltage. A cloud of 400 points surrounds the sent vector (1, 1). A dashed line with slope minus 1 through the origin separates it from the other vector (-1, -1). Most points are above the line, and a few are below it.](gaussian-tails_files/figure-html/unnamed-chunk-6-1.png)](gaussian-tails_files/figure-html/unnamed-chunk-6-1.png "Figure 2: Received vectors for an answer that is sent two times. The two large dots are the vectors for yes and no, and the vectors on the dashed line are equally far from both.")
> >
> > Figure 2: Received [vectors](https://morrison-lab.github.io/lads/linear-algebra-vectors.html#def-real-coordinate-space) for an answer that is sent two times. The two large dots are the vectors for yes and no, and the vectors on the dashed [line](https://morrison-lab.github.io/mds/algebra-polynomials.html#def-affine-function) are equally far from both.

# 4 Many vectors in noise

> **NOTE:**
>
> **Theorem 5 (If the possible vectors are far apart, noise rarely brings a sent vector closer to another one)**
>
> Let $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{a}}\vphantom{a}}_1, \ldots, \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{a}}\vphantom{a}}_M$ be $M \ge 2$ [vectors](https://morrison-lab.github.io/lads/linear-algebra-vectors.html#def-real-coordinate-space) with $n$ entries each. Let $d$ be a positive number, and let every two of them have a [distance](https://morrison-lab.github.io/lads/linear-algebra-orthogonality.html#def-euclidean-distance) of at least $d$. Let $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{X}}\vphantom{X}}$ be a [random vector](random-vectors.llms.md#def-random-vector) with $n$ [independent](independence.llms.md#def-indpt) entries $X_i\sim {\operatorname{N}\mathopen{}\left(0, \sigma^2\right)\mathclose{}}$, and let $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{Y}}\vphantom{Y}}\stackrel{\text{def}}{=}\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{a}}\vphantom{a}}_1 + \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{X}}\vphantom{X}}$. For each $j$ from $2$ to $M$, let $A_j$ be the [event](probability-basics.llms.md#def-event) that $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{Y}}\vphantom{Y}}$ is at least as close to $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{a}}\vphantom{a}}_j$ as to $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{a}}\vphantom{a}}_1$. The [probability](probability-basics.llms.md#def-probability) ${\Pr\mathopen{}\left(\bigcup_{j = 2}^{M} A_j\right)\mathclose{}}$ that at least one of them happens is at most $\tfrac{M - 1}{2} \text{e}^{-d^2 / (8 \sigma^2)}$:
>
> $${\Pr\mathopen{}\left(\bigcup_{j = 2}^{M} A_j\right)\mathclose{}} \le \frac{M - 1}{2} \text{e}^{-\frac{d^2}{8 \sigma^2}}
> \tag{13}$$

> **NOTE:**
>
> *Proof*. Let $d_j \ge d$ be the [distance](https://morrison-lab.github.io/lads/linear-algebra-orthogonality.html#def-euclidean-distance) between $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{a}}\vphantom{a}}_1$ and $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{a}}\vphantom{a}}_j$. For one $j$, [Theorem 4](#thm-nearest-signal) and [Theorem 3](#thm-gaussian-tail-half) [bound](https://morrison-lab.github.io/mcs/chapters/subsets.html#def-bound) the [probability](probability-basics.llms.md#def-probability):
>
> $$\begin{aligned}
> {\Pr\mathopen{}\left(A_j\right)\mathclose{}}
> &= 1 - \Phi\mathopen{}\left(\frac{d_j}{2 \sigma}\right)\mathclose{}
> && \text{(}\href{#thm-nearest-signal}{\text{Theorem~4}}\text{)} \\
> &\le \frac{1}{2} \text{e}^{-\frac{d_j^2}{8 \sigma^2}}
> && \text{(}\href{#thm-gaussian-tail-half}{\text{Theorem~3}}\text{)} \\
> &\le \frac{1}{2} \text{e}^{-\frac{d^2}{8 \sigma^2}}
> && \text{(} d_j \ge d \text{)}
> \end{aligned}
> \tag{14}$$
>
> There are $M - 1$ [events](probability-basics.llms.md#def-event) $A_j$. The [union bound](almost-sure-convergence.llms.md#thm-countable-union-bound) takes a [sequence](https://morrison-lab.github.io/mcs/chapters/functions.html#def-sequence) of events, so add impossible events, which have probability $0$. The probability of at least one of the $M - 1$ events is then at most $M - 1$ times the bound in [Equation 14](#eq-many-signals-pair).

> **NOTE:**
>
> **Example 5 (A thousand messages in noise that is longer than their distance)**
>
> A sender has $M = 1000$ possible messages. Each is a [vector](https://morrison-lab.github.io/lads/linear-algebra-vectors.html#def-real-coordinate-space) with $n = 400$ entries, and every two are at least $d = 10$ apart. The [noise](variance-covariance.llms.md#rem-conditional-marginal-noise) has [independent](independence.llms.md#def-indpt) [standard Gaussian](random-variables.llms.md#def-std-normal) entries. The receiver picks the message that is closest to the received vector. Number the messages so that the sent one is the first. [Theorem 5](#thm-many-signals) says that the receiver picks a wrong message with a small [probability](probability-basics.llms.md#def-probability):
>
> $$\begin{aligned}
> {\Pr\mathopen{}\left(\text{a wrong message}\right)\mathclose{}}
> &\le \frac{999}{2} \text{e}^{-\frac{100}{8}}
> && \text{(}\href{#thm-many-signals}{\text{Theorem~5}}\text{)} \\
> &= 499.5 \cdot\text{e}^{-12.5}
> && \text{(divide)} \\
> &\approx 0.0019
> && \text{(evaluate)}
> \end{aligned}
> \tag{15}$$
>
> The [length of the noise](long-gaussian-vectors.llms.md#thm-gaussian-shell) is close to $\sqrt{400} = 20$, which is twice the smallest allowed [distance](https://morrison-lab.github.io/lads/linear-algebra-orthogonality.html#def-euclidean-distance) $d = 10$. The receiver is still right nearly always, because only the noise in the direction of another message matters. In one direction the noise has [standard deviation](variance-covariance.llms.md#def-sd) $1$.
>
> A million messages need only a little more distance. To keep $\text{e}^{-d^2 / 8}$ times the number of messages the same, $d^2$ must grow by $8 \log 1000 \approx 55$. Then $d \approx 12.5$ is enough.

# References

\[1\]

D. J. C. MacKay, *Information theory, inference, and learning algorithms*. Cambridge University Press, 2003.

\[2\]

Wikipedia contributors, “Q-function — Wikipedia, the free encyclopedia.” 2027. Available: <https://en.wikipedia.org/wiki/Q-function>

\[3\]

Wikipedia contributors, “Pairwise error probability — Wikipedia, the free encyclopedia.” 2027. Available: <https://en.wikipedia.org/wiki/Pairwise_error_probability>

Back to top
