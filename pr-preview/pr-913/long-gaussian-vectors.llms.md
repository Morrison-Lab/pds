# Gaussian vectors with many entries

Code

Published

Last modified: 2027-01-02 03:57:47 (PST)

The [noise](variance-covariance.llms.md#rem-conditional-marginal-noise) in a long message is a [random vector](random-vectors.llms.md#def-random-vector) with many [Gaussian](random-variables.llms.md#def-normal) entries. One entry varies a lot, but the [length](https://morrison-lab.github.io/lads/linear-algebra-orthogonality.html#def-euclidean-norm) of the whole [vector](https://morrison-lab.github.io/lads/linear-algebra-vectors.html#def-real-coordinate-space) is nearly always close to one value. This page finds the [distribution](random-variables.llms.md#def-distribution) of the length, and it shows that the [angle between](https://morrison-lab.github.io/lads/linear-algebra-angles.html#def-angle) two [independent](independence.llms.md#def-indpt) long vectors is nearly $90^\circ$.

# 1 The squared length

> **NOTE:**
>
> **Exercise 1 (The length of the noise in a message)**
>
> A message holds 100 numbers. [Noise](variance-covariance.llms.md#rem-conditional-marginal-noise) adds a [Gaussian](random-variables.llms.md#def-normal) number with [mean](expectation.llms.md#def-expectation) 0 and [variance](variance-covariance.llms.md#def-variance) 4 to each of them.
>
> What is the mean of the squared [length](https://morrison-lab.github.io/lads/linear-algebra-orthogonality.html#def-euclidean-norm) of the [vector](https://morrison-lab.github.io/lads/linear-algebra-vectors.html#def-real-coordinate-space) of the 100 noise values?

> **NOTE:**
>
> *Solution 1*.
>
> Let $X_1, \ldots, X_{100}$ be the [noise](variance-covariance.llms.md#rem-conditional-marginal-noise) values. Each [mean](expectation.llms.md#def-expectation) is 0, so the mean of each [square](https://morrison-lab.github.io/mds/algebra-basics.html#def-square) [is the variance](variance-covariance.llms.md#lem-second-moment-variance). The squared [length](https://morrison-lab.github.io/lads/linear-algebra-orthogonality.html#def-euclidean-norm) is the [sum](https://morrison-lab.github.io/mds/algebra-sums.html#def-summation) of the squares:
>
> $$\begin{aligned}
> {\mathbb{E}\mathopen{}\left[\sum_{i=1}^{100} X_i^2\right]\mathclose{}}
> &= \sum_{i=1}^{100} {\mathbb{E}\mathopen{}\left[X_i^2\right]\mathclose{}}
> && \text{(linearity)} \\
> &= \sum_{i=1}^{100} 4
> && \text{(mean 0, variance 4)} \\
> &= 400
> && \text{(add 100 equal terms)}
> \end{aligned}
> \tag{1}$$
>
> A [vector](https://morrison-lab.github.io/lads/linear-algebra-vectors.html#def-real-coordinate-space) with a squared length of 400 has length 20.

> **NOTE:**
>
> **Theorem 1 (The square of a Gaussian variable with mean 0 has a gamma distribution)**
>
> Let $X \sim {\operatorname{N}\mathopen{}\left(0, \sigma^2\right)\mathclose{}}$. Its [square](https://morrison-lab.github.io/mds/algebra-basics.html#def-square) $X^2$ has the [gamma distribution](distributions.llms.md#def-gamma) with shape $\tfrac{1}{2}$ and [rate](distributions.llms.md#def-event-rate) $\tfrac{1}{2 \sigma^2}$:
>
> $$X^2 \sim {\operatorname{Gam}\mathopen{}\left(\frac{1}{2}, \frac{1}{2 \sigma^2}\right)\mathclose{}}
> \tag{2}$$

> **NOTE:**
>
> *Proof*. Let $Z \stackrel{\text{def}}{=}X / \sigma$. The [rule for a multiple of a variable](transformations.llms.md#cor-density-linear-function) gives it the [density](random-variables.llms.md#def-pdf) $\tfrac{1}{\sqrt{2 \pi}} \text{e}^{-z^2 / 2}$, so $Z \sim {\operatorname{N}\mathopen{}\left(0, 1\right)\mathclose{}}$. For $y > 0$ the [CDF](cumulative-distributions.llms.md#def-cdf) of $X^2$ is the one of $Z^2$ at $y / \sigma^2$:
>
> $${\Pr\mathopen{}\left(X^2 \le y\right)\mathclose{}} = {\Pr\mathopen{}\left(Z^2 \le \frac{y}{\sigma^2}\right)\mathclose{}}
> \tag{3}$$
>
> The [density of](transformations.llms.md#exm-density-square) $Z^2$ at $y$ is $\tfrac{1}{\sqrt{2 \pi y}} \text{e}^{-y / 2}$. The [chain rule](https://morrison-lab.github.io/mds/calculus-derivatives.html#thm-chain-rule) multiplies its value at $y / \sigma^2$ by $\tfrac{1}{\sigma^2}$:
>
> $$\begin{aligned}
> \mathbb{f}_{X^2}(y)
> &= \frac{1}{\sigma^2} \cdot\frac{1}{\sqrt{2 \pi y / \sigma^2}} \text{e}^{-\frac{y}{2 \sigma^2}}
> && \text{(chain rule)} \\
> &= \frac{1}{\sqrt{2 \pi \sigma^2}} \, y^{-1/2} \text{e}^{-\frac{y}{2 \sigma^2}}
> && \text{(collect factors)}
> \end{aligned}
> \tag{4}$$
>
> The [gamma density](distributions.llms.md#def-gamma) with shape $\tfrac{1}{2}$ and [rate](distributions.llms.md#def-event-rate) $\tfrac{1}{2 \sigma^2}$ is also a fixed number times $y^{-1/2} \text{e}^{-y / (2 \sigma^2)}$. Both densities are $0$ on the negative numbers, and [both integrate to 1](cumulative-distributions.llms.md#thm-density-sums-to-one). So the two fixed numbers are equal, and the densities are the same.

> **NOTE:**
>
> **Example 1 (One squared noise value varies a lot)**
>
> Let $X \sim {\operatorname{N}\mathopen{}\left(0, 4\right)\mathclose{}}$ be one of the [noise](variance-covariance.llms.md#rem-conditional-marginal-noise) values in [Exercise 1](#exr-noise-length). [Theorem 1](#thm-gaussian-square-gamma) says that $X^2 \sim {\operatorname{Gam}\mathopen{}\left(\tfrac{1}{2}, \tfrac{1}{8}\right)\mathclose{}}$. The [mean](expectation.llms.md#def-expectation) of $X^2$ is [the shape divided by the rate](distributions.llms.md#cor-gamma-mean), which is $4$. Its [variance](variance-covariance.llms.md#def-variance) is [the shape divided by the squared rate](distributions.llms.md#cor-gamma-variance), which is $32$. The [standard deviation](variance-covariance.llms.md#def-sd) $\sqrt{32} \approx 5.7$ is larger than the mean, so a squared value is often far from its mean.

> **NOTE:**
>
> **Theorem 2 (The squared length of a vector of independent Gaussian variables has a gamma distribution)**
>
> Let $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{X}}\vphantom{X}}$ be a [random vector](random-vectors.llms.md#def-random-vector) with $n$ [independent](independence.llms.md#def-indpt) entries $X_i\sim {\operatorname{N}\mathopen{}\left(0, \sigma^2\right)\mathclose{}}$. Its squared [length](https://morrison-lab.github.io/lads/linear-algebra-orthogonality.html#def-euclidean-norm) ${\mathopen{}\left\lVert\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{X}}\vphantom{X}}\right\rVert\mathclose{}}^2$ has the [gamma distribution](distributions.llms.md#def-gamma) with shape $\tfrac{n}{2}$ and [rate](distributions.llms.md#def-event-rate) $\tfrac{1}{2 \sigma^2}$:
>
> $${\mathopen{}\left\lVert\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{X}}\vphantom{X}}\right\rVert\mathclose{}}^2 \sim {\operatorname{Gam}\mathopen{}\left(\frac{n}{2}, \frac{1}{2 \sigma^2}\right)\mathclose{}}
> \tag{5}$$

> **NOTE:**
>
> *Proof*. The squared [length](https://morrison-lab.github.io/lads/linear-algebra-orthogonality.html#def-euclidean-norm) ${\mathopen{}\left\lVert\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{X}}\vphantom{X}}\right\rVert\mathclose{}}^2$ is $X_1^2 + \cdots + X_n^2$. [Theorem 1](#thm-gaussian-square-gamma) gives each [square](https://morrison-lab.github.io/mds/algebra-basics.html#def-square) the [distribution](random-variables.llms.md#def-distribution) ${\operatorname{Gam}\mathopen{}\left(\tfrac{1}{2}, \tfrac{1}{2 \sigma^2}\right)\mathclose{}}$. [Functions of independent variables are independent](independence.llms.md#thm-indpt-functions), so the squares are [independent](independence.llms.md#def-indpt). Add them one at a time. Each new square is [independent of the sum so far](independence.llms.md#rem-indpt-groups). The [sum rule for gamma variables](sums.llms.md#thm-gamma-sum) then adds $\tfrac{1}{2}$ to the shape and keeps the [rate](distributions.llms.md#def-event-rate). After $n$ squares the shape is $\tfrac{n}{2}$.

> **NOTE:**
>
> **Example 2 (The squared distance of a dart from the middle of the board is exponential)**
>
> A dart misses the middle of the board by $X_1$ centimeters to the side and $X_2$ centimeters up. The two errors are [independent](independence.llms.md#def-indpt) and have the [Gaussian distribution](random-variables.llms.md#def-normal) ${\operatorname{N}\mathopen{}\left(0, 4\right)\mathclose{}}$. [Theorem 2](#thm-gaussian-length) with $n = 2$ and $\sigma^2= 4$ says that the squared [distance](https://morrison-lab.github.io/lads/linear-algebra-orthogonality.html#def-euclidean-distance) ${\mathopen{}\left\lVert\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{X}}\vphantom{X}}\right\rVert\mathclose{}}^2$ from the middle has the [distribution](random-variables.llms.md#def-distribution) ${\operatorname{Gam}\mathopen{}\left(1, \tfrac{1}{8}\right)\mathclose{}}$. A [gamma distribution](distributions.llms.md#def-gamma) with shape 1 is [an exponential distribution](distributions.llms.md#cor-gamma-exponential) with the same [rate](distributions.llms.md#def-event-rate).
>
> The dart is within $3$ centimeters of the middle when the squared distance is at most $9$:
>
> $$\begin{aligned}
> {\Pr\mathopen{}\left({\mathopen{}\left\lVert\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{X}}\vphantom{X}}\right\rVert\mathclose{}}^2 \le 9\right)\mathclose{}}
> &= 1 - \text{e}^{-9 / 8}
> && \text{(exponential with rate } 1 / 8 \text{)} \\
> &\approx 0.68
> && \text{(evaluate)}
> \end{aligned}
> \tag{6}$$

> **NOTE:**
>
> **Corollary 1 (The squared length has mean** $n \sigma^2$ and variance $2 n \sigma^4$)
>
> Let $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{X}}\vphantom{X}}$ be a [random vector](random-vectors.llms.md#def-random-vector) with $n$ [independent](independence.llms.md#def-indpt) entries $X_i\sim {\operatorname{N}\mathopen{}\left(0, \sigma^2\right)\mathclose{}}$. The [mean](expectation.llms.md#def-expectation) of its squared [length](https://morrison-lab.github.io/lads/linear-algebra-orthogonality.html#def-euclidean-norm) is $n \sigma^2$, and the [variance](variance-covariance.llms.md#def-variance) is $2 n \sigma^4$:
>
> $$\begin{aligned}
> {\mathbb{E}\mathopen{}\left[{\mathopen{}\left\lVert\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{X}}\vphantom{X}}\right\rVert\mathclose{}}^2\right]\mathclose{}} &= n \sigma^2\\
> {\operatorname{Var}\mathopen{}\left({\mathopen{}\left\lVert\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{X}}\vphantom{X}}\right\rVert\mathclose{}}^2\right)\mathclose{}} &= 2 n \sigma^4
> \end{aligned}
> \tag{7}$$

> **NOTE:**
>
> *Proof*. [Theorem 2](#thm-gaussian-length) gives the shape $\tfrac{n}{2}$ and the [rate](distributions.llms.md#def-event-rate) $\tfrac{1}{2 \sigma^2}$. The [mean of a gamma variable](distributions.llms.md#cor-gamma-mean) is the shape divided by the rate:
>
> $$\begin{aligned}
> {\mathbb{E}\mathopen{}\left[{\mathopen{}\left\lVert\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{X}}\vphantom{X}}\right\rVert\mathclose{}}^2\right]\mathclose{}}
> &= \frac{n}{2} \cdot 2 \sigma^2
> && \text{(mean of a gamma variable)} \\
> &= n \sigma^2
> && \text{(cancel)}
> \end{aligned}
> \tag{8}$$
>
> Its [variance](distributions.llms.md#cor-gamma-variance) is the shape divided by the squared rate:
>
> $$\begin{aligned}
> {\operatorname{Var}\mathopen{}\left({\mathopen{}\left\lVert\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{X}}\vphantom{X}}\right\rVert\mathclose{}}^2\right)\mathclose{}}
> &= \frac{n}{2} \cdot\mathopen{}\left(2 \sigma^2\right)\mathclose{}^2
> && \text{(variance of a gamma variable)} \\
> &= 2 n \sigma^4
> && \text{(multiply)}
> \end{aligned}
> \tag{9}$$

> **NOTE:**
>
> **Example 3 (The sum of a hundred squared noise values varies little compared with its mean)**
>
> The [noise](variance-covariance.llms.md#rem-conditional-marginal-noise) in [Exercise 1](#exr-noise-length) has $100$ entries with [variance](variance-covariance.llms.md#def-variance) $4$. Let them be [independent](independence.llms.md#def-indpt). [Corollary 1](#cor-gaussian-length-moments) gives its squared [length](https://morrison-lab.github.io/lads/linear-algebra-orthogonality.html#def-euclidean-norm) the [mean](expectation.llms.md#def-expectation) $400$, as in [Solution 1](#sol-noise-length). The variance of the squared length is $2 \cdot 100 \cdot 4^2 = 3200$. The [standard deviation](variance-covariance.llms.md#def-sd) $\sqrt{3200} \approx 57$ is only about $14\%$ of the mean. For one squared value in [Example 1](#exm-gaussian-square-gamma) it was more than the mean.

# 2 Lengths close to the mean

> **NOTE:**
>
> **Theorem 3 (The squared length of a long Gaussian vector is close to its mean with high probability)**
>
> Let $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{X}}\vphantom{X}}$ be a [random vector](random-vectors.llms.md#def-random-vector) with $n$ [independent](independence.llms.md#def-indpt) entries $X_i\sim {\operatorname{N}\mathopen{}\left(0, \sigma^2\right)\mathclose{}}$. Let $\epsilon$ be a positive number. The [probability](probability-basics.llms.md#def-probability) ${\Pr\mathopen{}\left(\mathopen{}\left|{\mathopen{}\left\lVert\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{X}}\vphantom{X}}\right\rVert\mathclose{}}^2 / (n \sigma^2) - 1\right|\mathclose{} \ge \epsilon\right)\mathclose{}}$ that ${\mathopen{}\left\lVert\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{X}}\vphantom{X}}\right\rVert\mathclose{}}^2 / (n \sigma^2)$ is at least $\epsilon$ away from $1$ is at most $2 / (n \epsilon^2)$:
>
> $${\Pr\mathopen{}\left(\mathopen{}\left|\frac{{\mathopen{}\left\lVert\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{X}}\vphantom{X}}\right\rVert\mathclose{}}^2}{n \sigma^2} - 1\right|\mathclose{} \ge \epsilon\right)\mathclose{}} \le \frac{2}{n \epsilon^2}
> \tag{10}$$

> **NOTE:**
>
> *Proof*. [Corollary 1](#cor-gaussian-length-moments) gives the squared [length](https://morrison-lab.github.io/lads/linear-algebra-orthogonality.html#def-euclidean-norm) the [mean](expectation.llms.md#def-expectation) $n \sigma^2$ and the [standard deviation](variance-covariance.llms.md#def-sd) $\sigma^2\sqrt{2 n}$. A number that is $\epsilon \, n \sigma^2$ away from the mean is $k$ standard deviations away, with:
>
> $$\begin{aligned}
> k
> &= \frac{\epsilon \, n \sigma^2}{\sigma^2\sqrt{2 n}}
> && \text{(gap over standard deviation)} \\
> &= \epsilon \sqrt{\frac{n}{2}}
> && \text{(cancel)}
> \end{aligned}
> \tag{11}$$
>
> [Chebyshev’s inequality](limit-theorems.llms.md#thm-chebyshev) says that the [probability](probability-basics.llms.md#def-probability) is at most $1 / k^2$, which is $2 / (n \epsilon^2)$.

> **NOTE:**
>
> **Example 4 (Gaussian vectors with a thousand entries nearly all have nearly the same length)**
>
> Take $n = 1000$ entries. [Theorem 3](#thm-gaussian-shell) with $\epsilon = 0.1$ says that the squared [length](https://morrison-lab.github.io/lads/linear-algebra-orthogonality.html#def-euclidean-norm) is at least $10\%$ away from its [mean](expectation.llms.md#def-expectation) with [probability](probability-basics.llms.md#def-probability) at most $\tfrac{2}{1000 \cdot 0.01} = 0.2$. The exact probability from the [gamma distribution](distributions.llms.md#def-gamma) is only about $0.025$.
>
> [Figure 1](#fig-gaussian-shell) [divides](https://morrison-lab.github.io/mds/algebra-sums.html#def-quotient) the length by $\sigma\sqrt{n}$, the length of a [vector](https://morrison-lab.github.io/lads/linear-algebra-vectors.html#def-real-coordinate-space) with the mean squared length. With 4 entries the length varies a lot. With 1000 entries it is nearly always within $5\%$ of $\sigma\sqrt{n}$.
>
> > **NOTE:**
> >
> > Show code
> >
> > ``` downlit
> > entry_counts <- c(4, 50, 1000)
> > relative_lengths <- seq(
> >   from = 0.001,
> >   to = 2,
> >   by = 0.001
> > )
> > length_grid <- tidyr::expand_grid(
> >   entries = entry_counts,
> >   relative = relative_lengths
> > )
> > # For variance 1 the squared length is entries * relative^2
> > length_rows <- length_grid |>
> >   dplyr::mutate(
> >     squared = entries * relative^2,
> >     gamma_density = stats::dgamma(
> >       squared,
> >       shape = entries / 2,
> >       rate = 0.5
> >     ),
> >     density = gamma_density * 2 * entries * relative,
> >     entries = factor(entries)
> >   )
> > curve_colors <- c("#D55E00", "#009E73", "#0072B2")
> > length_label <- "Length divided by the square root of its mean square"
> > density_label <- "Density"
> > entries_label <- "Number of entries"
> >
> > length_rows |>
> >   ggplot2::ggplot() +
> >   ggplot2::aes(
> >     x = relative,
> >     y = density,
> >     color = entries,
> >     linetype = entries
> >   ) +
> >   ggplot2::geom_line(linewidth = 0.9) +
> >   ggplot2::scale_color_manual(
> >     name = entries_label,
> >     values = curve_colors
> >   ) +
> >   ggplot2::scale_linetype_discrete(name = entries_label) +
> >   ggplot2::labs(
> >     x = length_label,
> >     y = density_label
> >   ) +
> >   ggplot2::theme_minimal() +
> >   ggplot2::theme(legend.position = "bottom")
> > ```
> >
> > [![Three densities of the relative length. For 4 entries the curve is low, peaks near 0.9 and reaches from 0 to 2. For 50 entries it peaks near 1, about 4 high. For 1000 entries it is a narrow spike at 1, about 18 high.](long-gaussian-vectors_files/figure-html/unnamed-chunk-1-1.png)](long-gaussian-vectors_files/figure-html/unnamed-chunk-1-1.png "Figure 1: The density of the length of a Gaussian vector, divided by \sigma\sqrt{n}.")
> >
> > Figure 1: The [density of](random-variables.llms.md#def-pdf) the [length](https://morrison-lab.github.io/lads/linear-algebra-orthogonality.html#def-euclidean-norm) of a [Gaussian vector](multivariate-gaussian.llms.md#def-mvn), divided by $\sigma\sqrt{n}$.

> **NOTE:**
>
> **Theorem 4 (The density at length** $\sigma\sqrt{n}$ is $\text{e}^{-n / 2}$ times the density at the center)
>
> Let $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{X}}\vphantom{X}}\sim \operatorname{N}_n\mathopen{}\left(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{0}}\vphantom{0}}, \sigma^2\mathbb{I}\right)\mathclose{}$ be a [Gaussian vector](multivariate-gaussian.llms.md#def-mvn) with $\sigma^2$ times the [identity matrix](https://morrison-lab.github.io/lads/linear-algebra-matrix-multiplication.html#def-identity-matrix) as its [variance](variance-covariance.llms.md#def-variance) parameter, and let $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}$ be a [vector](https://morrison-lab.github.io/lads/linear-algebra-vectors.html#def-real-coordinate-space) with squared [length](https://morrison-lab.github.io/lads/linear-algebra-orthogonality.html#def-euclidean-norm) ${\mathopen{}\left\lVert\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}\right\rVert\mathclose{}}^2 = n \sigma^2$. The [joint density](joint-conditional.llms.md#def-joint-pdf) at $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}$ is the joint density at the [zero vector](https://morrison-lab.github.io/lads/linear-algebra-vectors.html#def-zero-vector) $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{0}}\vphantom{0}}$ times $\text{e}^{-n / 2}$:
>
> $$\mathbb{f}_{\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{X}}\vphantom{X}}}(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}) = \text{e}^{-\frac{n}{2}} \mathbb{f}_{\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{X}}\vphantom{X}}}(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{0}}\vphantom{0}})
> \tag{12}$$

> **NOTE:**
>
> *Proof*. The [variance](variance-covariance.llms.md#def-variance) parameter is a [diagonal matrix](https://morrison-lab.github.io/lads/linear-algebra-special-matrices.html#def-diagonal-matrix), so the entries are [independent](independence.llms.md#def-indpt) ${\operatorname{N}\mathopen{}\left(0, \sigma^2\right)\mathclose{}}$ variables and the [joint density](joint-conditional.llms.md#def-joint-pdf) is [the product of their densities](multivariate-gaussian.llms.md#thm-mvn-diagonal-indpt):
>
> $$\begin{aligned}
> \mathbb{f}_{\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{X}}\vphantom{X}}}(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}})
> &= \prod_{i=1}^n{\frac{1}{\sqrt{2 \pi \sigma^2}} \text{e}^{-\frac{x_i^2}{2 \sigma^2}}}
> && \text{(independent entries)} \\
> &= \mathopen{}\left(2 \pi \sigma^2\right)\mathclose{}^{-n / 2} \text{e}^{-\frac{{\mathopen{}\left\lVert\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}\right\rVert\mathclose{}}^2}{2 \sigma^2}}
> && \text{(multiply the powers)}
> \end{aligned}
> \tag{13}$$
>
> At the [zero vector](https://morrison-lab.github.io/lads/linear-algebra-vectors.html#def-zero-vector) the last factor is $1$. At a [vector](https://morrison-lab.github.io/lads/linear-algebra-vectors.html#def-real-coordinate-space) with ${\mathopen{}\left\lVert\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}\right\rVert\mathclose{}}^2 = n \sigma^2$ it is $\text{e}^{-n / 2}$.

> **NOTE:**
>
> **Example 5 (A long Gaussian vector is almost never near the place with the highest density)**
>
> Take $n = 1000$ entries. [Theorem 4](#thm-density-at-typical-length) says that the [density](random-variables.llms.md#def-pdf) at the center is $\text{e}^{500}$ times the density at [length](https://morrison-lab.github.io/lads/linear-algebra-orthogonality.html#def-euclidean-norm) $\sigma\sqrt{1000}$.
>
> Even so, a [vector](https://morrison-lab.github.io/lads/linear-algebra-vectors.html#def-real-coordinate-space) is almost never near the center. [Theorem 3](#thm-gaussian-shell) with $\epsilon = \tfrac{1}{2}$ says that the squared length is less than half of its [mean](expectation.llms.md#def-expectation) with [probability](probability-basics.llms.md#def-probability) at most $\tfrac{2}{1000 \cdot 0.25} = 0.008$. A probability is a density multiplied by a volume, added up over a region. In 1000 dimensions the region near the center is a tiny part of the volume, and its high density does not make up for it. MacKay [\[1, Exercise 6.14\]](#ref-mackay2003information) asks for this comparison.

# 3 Two independent vectors

> **NOTE:**
>
> **Theorem 5 (The dot product of two independent Gaussian vectors has mean 0 and a variance that is** $n$ times the product of their variances)
>
> Let $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{X}}\vphantom{X}}$ and $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{Y}}\vphantom{Y}}$ be [random vectors](random-vectors.llms.md#def-random-vector) with $n$ entries each. Let all $2 n$ entries be [independent](independence.llms.md#def-indpt), with $X_i\sim {\operatorname{N}\mathopen{}\left(0, \sigma^2_X\right)\mathclose{}}$ and $Y_i\sim {\operatorname{N}\mathopen{}\left(0, \sigma^2_Y\right)\mathclose{}}$. The [dot product](https://morrison-lab.github.io/lads/linear-algebra-vectors.html#def-dot-product) $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{X}}\vphantom{X}}\cdot \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{Y}}\vphantom{Y}}$ has [mean](expectation.llms.md#def-expectation) $0$ and [variance](variance-covariance.llms.md#def-variance) $n \sigma^2_X \sigma^2_Y$:
>
> $$\begin{aligned}
> {\mathbb{E}\mathopen{}\left[\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{X}}\vphantom{X}}\cdot \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{Y}}\vphantom{Y}}\right]\mathclose{}} &= 0 \\
> {\operatorname{Var}\mathopen{}\left(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{X}}\vphantom{X}}\cdot \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{Y}}\vphantom{Y}}\right)\mathclose{}} &= n \sigma^2_X \sigma^2_Y
> \end{aligned}
> \tag{14}$$

> **NOTE:**
>
> *Proof*. The factors of each product $X_iY_i$ are [independent](independence.llms.md#def-indpt), so its [mean](expectation.llms.md#def-expectation) is [the product of their means](covariance.llms.md#thm-indpt-uncorrelated), which is $0$. [Linearity](expectation.llms.md#lem-linearity-finite-sum) gives the [dot product](https://morrison-lab.github.io/lads/linear-algebra-vectors.html#def-dot-product) the mean $0$.
>
> The [variance](variance-covariance.llms.md#def-variance) of one product is the mean of its [square](https://morrison-lab.github.io/mds/algebra-basics.html#def-square). The squares of the two factors are [independent too](independence.llms.md#thm-indpt-functions):
>
> $$\begin{aligned}
> {\operatorname{Var}\mathopen{}\left(X_iY_i\right)\mathclose{}}
> &= {\mathbb{E}\mathopen{}\left[X_i^2 \, Y_i^2\right]\mathclose{}}
> && \text{(the mean is 0)} \\
> &= {\mathbb{E}\mathopen{}\left[X_i^2\right]\mathclose{}} \cdot{\mathbb{E}\mathopen{}\left[Y_i^2\right]\mathclose{}}
> && \text{(independent squares)} \\
> &= \sigma^2_X \sigma^2_Y
> && \text{(both means are 0)}
> \end{aligned}
> \tag{15}$$
>
> The $n$ products use separate entries, so they are [independent](independence.llms.md#rem-indpt-groups). Add them one at a time. Their variances [add up](covariance-matrix.llms.md#cor-var-sum-indpt) to $n \sigma^2_X \sigma^2_Y$.

> **NOTE:**
>
> **Example 6 (Two long random vectors are nearly perpendicular)**
>
> Let $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{X}}\vphantom{X}}$ and $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{Y}}\vphantom{Y}}$ be [random vectors](random-vectors.llms.md#def-random-vector) with $n$ entries each. Let all $2 n$ entries be [independent](independence.llms.md#def-indpt) with the [standard Gaussian distribution](random-variables.llms.md#def-normal) ${\operatorname{N}\mathopen{}\left(0, 1\right)\mathclose{}}$. [Theorem 3](#thm-gaussian-shell) says that for large $n$ both nearly always have a [length](https://morrison-lab.github.io/lads/linear-algebra-orthogonality.html#def-euclidean-norm) close to $\sqrt{n}$. [Theorem 5](#thm-gaussian-dot-product) gives their [dot product](https://morrison-lab.github.io/lads/linear-algebra-vectors.html#def-dot-product) the [standard deviation](variance-covariance.llms.md#def-sd) $\sqrt{n}$.
>
> The [cosine](https://morrison-lab.github.io/lads/linear-algebra-angles.html#def-cosine-similarity) of the [angle between](https://morrison-lab.github.io/lads/linear-algebra-angles.html#def-angle) them is the dot product divided by both [lengths](https://morrison-lab.github.io/lads/linear-algebra-orthogonality.html#def-euclidean-norm). For large $n$ its typical size is about $\tfrac{\sqrt{n}}{\sqrt{n} \cdot\sqrt{n}} = \tfrac{1}{\sqrt{n}}$. For $n = 1000$ this size is about $0.03$, so the [angle](https://morrison-lab.github.io/lads/linear-algebra-angles.html#def-angle) is typically within about $2^\circ$ of $90^\circ$. [Figure 2](#fig-gaussian-dot-product) shows simulated angles, which move closer to $90^\circ$ as the number of entries grows. Its axis has a mark at every $45^\circ$, and its bins are $3^\circ$ wide because the angles with 1000 entries differ by less than $16^\circ$.
>
> > **NOTE:**
> >
> > Show code
> >
> > ``` downlit
> > set.seed(1)
> > pair_count <- 2000
> > entry_counts <- c(3, 30, 1000)
> > panel_order <- paste(entry_counts, "entries")
> > angle_tables <- list()
> > for (index in seq_along(entry_counts)) {
> >   entries <- entry_counts[[index]]
> >   value_count <- pair_count * entries
> >   x_values <- rnorm(value_count)
> >   y_values <- rnorm(value_count)
> >   x_vectors <- matrix(x_values, nrow = pair_count)
> >   y_vectors <- matrix(y_values, nrow = pair_count)
> >   dot_products <- rowSums(x_vectors * y_vectors)
> >   x_squared <- rowSums(x_vectors^2)
> >   y_squared <- rowSums(y_vectors^2)
> >   cosines <- dot_products / sqrt(x_squared * y_squared)
> >   angle_tables[[index]] <- tibble::tibble(
> >     entries = entries,
> >     angle = acos(cosines) * 180 / pi
> >   )
> > }
> > angle_rows <- angle_tables |>
> >   dplyr::bind_rows() |>
> >   dplyr::mutate(
> >     panel_name = paste(entries, "entries"),
> >     panel = factor(
> >       panel_name,
> >       levels = panel_order
> >     )
> >   )
> > angle_ticks <- c(0, 45, 90, 135, 180)
> > angle_label <- "Angle (degrees)"
> > count_label <- "Number of pairs"
> >
> > angle_rows |>
> >   ggplot2::ggplot() +
> >   ggplot2::aes(x = angle) +
> >   ggplot2::geom_histogram(
> >     binwidth = 3,
> >     boundary = 0,
> >     fill = "#0072B2"
> >   ) +
> >   ggplot2::facet_wrap(
> >     ggplot2::vars(panel),
> >     ncol = 1,
> >     scales = "free_y"
> >   ) +
> >   ggplot2::scale_x_continuous(breaks = angle_ticks) +
> >   ggplot2::labs(
> >     x = angle_label,
> >     y = count_label
> >   ) +
> >   ggplot2::theme_minimal()
> > ```
> >
> > [![Three histograms of angles between 0 and 180 degrees, one above the other. With 3 entries the angles spread over the whole range. With 30 entries most are between 65 and 115 degrees. With 1000 entries all are close to 90 degrees.](long-gaussian-vectors_files/figure-html/unnamed-chunk-3-1.png)](long-gaussian-vectors_files/figure-html/unnamed-chunk-3-1.png "Figure 2: The angle between two independent Gaussian vectors, for 2000 simulated cases with each number of entries.")
> >
> > Figure 2: The [angle between](https://morrison-lab.github.io/lads/linear-algebra-angles.html#def-angle) two [independent](independence.llms.md#def-indpt) [Gaussian vectors](multivariate-gaussian.llms.md#def-mvn), for 2000 simulated cases with each number of entries.

> **NOTE:**
>
> **Example 7 (A message and its noise make a right triangle)**
>
> A sender picks a message $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{X}}\vphantom{X}}$ with $n = 1000$ entries from ${\operatorname{N}\mathopen{}\left(0, 4\right)\mathclose{}}$. [Noise](variance-covariance.llms.md#rem-conditional-marginal-noise) $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{Y}}\vphantom{Y}}$ with $n$ entries from ${\operatorname{N}\mathopen{}\left(0, 1\right)\mathclose{}}$ is added to it. All $2 n$ entries are [independent](independence.llms.md#def-indpt). The receiver gets $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{X}}\vphantom{X}}+ \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{Y}}\vphantom{Y}}$, whose entries [have the distribution](sums.llms.md#thm-gaussian-sum) ${\operatorname{N}\mathopen{}\left(0, 5\right)\mathclose{}}$.
>
> [Corollary 1](#cor-gaussian-length-moments) gives the mean squared [lengths](https://morrison-lab.github.io/lads/linear-algebra-orthogonality.html#def-euclidean-norm). Their [square roots](https://morrison-lab.github.io/mds/algebra-basics.html#def-square-root) are the values that the three lengths are close to:
>
> - $\sqrt{1000 \cdot 4} \approx 63.2$ for the message
> - $\sqrt{1000 \cdot 1} \approx 31.6$ for the noise
> - $\sqrt{1000 \cdot 5} \approx 70.7$ for the received [vector](https://morrison-lab.github.io/lads/linear-algebra-vectors.html#def-real-coordinate-space)
>
> The squared lengths $4000$ and $1000$ add up to $5000$, as in a triangle whose two short sides are [orthogonal](https://morrison-lab.github.io/lads/linear-algebra-orthogonality.html#def-orthogonal-vectors). In [Figure 3](#fig-noise-sphere) the short sides are the message and the noise.
>
> The received vector differs from the message by the noise, whose length is close to $31.6$. So the received vector is close to a sphere with radius $31.6$ around the message. MacKay [\[1, Ch. 11\]](#ref-mackay2003information) counts how many such spheres fit side by side, to find how much information a noisy channel can carry.
>
> > **NOTE:**
> >
> > Show code
> >
> > ``` downlit
> > message_length <- sqrt(4000)
> > noise_length <- sqrt(1000)
> > sides <- tibble::tribble(
> >   ~side, ~x, ~y, ~x_end, ~y_end,
> >   "message", 0, 0, message_length, 0,
> >   "noise", message_length, 0, message_length, noise_length,
> >   "received", 0, 0, message_length, noise_length
> > )
> > names_of_sides <- tibble::tribble(
> >   ~side, ~x, ~y, ~text,
> >   "message", 32, -3, "message, length 63.2",
> >   "noise", 77, 16, "noise, length 31.6",
> >   "received", 20, 20, "received, length 70.7"
> > )
> > side_colors <- c("#0072B2", "#D55E00", "#000000")
> > head_size <- grid::unit(
> >   x = 0.1,
> >   units = "inches"
> > )
> > arrow_head <- grid::arrow(length = head_size)
> > width_limits <- c(0, 92)
> >
> > ggplot2::ggplot() +
> >   ggplot2::geom_segment(
> >     data = sides,
> >     mapping = ggplot2::aes(
> >       x = x,
> >       y = y,
> >       xend = x_end,
> >       yend = y_end,
> >       color = side
> >     ),
> >     arrow = arrow_head,
> >     linewidth = 1
> >   ) +
> >   ggplot2::geom_text(
> >     data = names_of_sides,
> >     mapping = ggplot2::aes(
> >       x = x,
> >       y = y,
> >       label = text,
> >       color = side
> >     )
> >   ) +
> >   ggplot2::scale_color_manual(values = side_colors) +
> >   ggplot2::coord_equal(xlim = width_limits) +
> >   ggplot2::theme_void() +
> >   ggplot2::theme(legend.position = "none")
> > ```
> >
> > [![A right triangle. The message is the horizontal side, 63.2 long. The noise is the vertical side at its right end, 31.6 long. The received vector is the slanted side from the left corner to the top of the noise, 70.7 long.](long-gaussian-vectors_files/figure-html/unnamed-chunk-5-1.png)](long-gaussian-vectors_files/figure-html/unnamed-chunk-5-1.png "Figure 3: The values that the lengths are close to, for a message, its noise, and the received vector.")
> >
> > Figure 3: The values that the [lengths](https://morrison-lab.github.io/lads/linear-algebra-orthogonality.html#def-euclidean-norm) are close to, for a message, its [noise](variance-covariance.llms.md#rem-conditional-marginal-noise), and the received [vector](https://morrison-lab.github.io/lads/linear-algebra-vectors.html#def-real-coordinate-space).

# References

\[1\]

D. J. C. MacKay, *Information theory, inference, and learning algorithms*. Cambridge University Press, 2003.

Back to top
