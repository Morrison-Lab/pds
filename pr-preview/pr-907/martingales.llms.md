# Martingales

Code

Published

Last modified: 2027-01-02 02:14:15 (PST)

In a fair game, your mean winnings after the next round are what you have now, no matter how the earlier rounds went. A [sequence](https://morrison-lab.github.io/mcs/chapters/functions.html#def-sequence) of [random variables](random-variables.llms.md#def-random-variable) with this property is a [martingale](#def-martingale). Shares, forecasts, and fair bets can all be martingales.

# 1 Conditioning on more and more variables

[Theorem: Law of iterated expectations: the mean of a conditional expectation is the mean](fubini-tonelli.llms.md#thm-lie) and [Theorem: Conditional law of iterated expectations: conditioning on more variables first changes nothing](fubini-tonelli.llms.md#thm-conditional-lie) are for one or two given variables. This section extends them to any number of given variables.

> **NOTE:**
>
> **Theorem 1 (Law of iterated expectations for a list of variables: the mean of a conditional expectation is the mean)**
>
> Let $X_1, \ldots, X_n$ be [jointly distributed random variables](joint-conditional.llms.md#def-jointly-distributed). Each is [discrete](random-variables.llms.md#def-discrete-rv) or [continuous](random-variables.llms.md#def-continuous-rv). Let $\mathbb{f}$ be a [density of](random-variables.llms.md#def-density-measure) their [joint distribution](joint-conditional.llms.md#def-joint-distribution) with respect to a [product measure](https://morrison-lab.github.io/mds/measures-product.html#def-product-measure), with one factor for each variable: [counting measure](https://morrison-lab.github.io/mds/measures-measure-spaces.html#def-counting-measure) if the variable is discrete, and [Lebesgue measure](https://morrison-lab.github.io/mds/measures-measure-spaces.html#def-lebesgue-measure) if it is continuous. Let $h$ be a [measurable function](https://morrison-lab.github.io/mds/measures-integrals.html#def-measurable-function) of the $n$ variables, and let $Y \stackrel{\text{def}}{=}h(X_1, \ldots, X_n)$, where the [mean](expectation.llms.md#def-expectation) of $\mathopen{}\left|Y\right|\mathclose{}$ is less than infinity. Let $m$ be a [positive integer](https://morrison-lab.github.io/mcs/chapters/sets.html#def-positive-integer) that is at most $n$: $m \le n$. Then the mean of the [conditional expectation of](conditional-expectation.llms.md#def-cond-expectation-general) $Y$ given the first $m$ variables is the mean of $Y$:
>
> $${\mathbb{E}\mathopen{}\left[{{\mathbb{E}\mathopen{}\left[Y \mid X_1, \ldots, X_m\right]\mathclose{}}}\right]\mathclose{}} = {\mathbb{E}\mathopen{}\left[Y\right]\mathclose{}}
> \tag{1}$$

> **NOTE:**
>
> *Proof*. Let $U \stackrel{\text{def}}{=}(X_1, \ldots, X_m)$ be the first $m$ variables, and let $W \stackrel{\text{def}}{=}(X_{m + 1}, \ldots, X_n)$ be the others. The [product measure](https://morrison-lab.github.io/mds/measures-product.html#def-product-measure) splits in the same way, into $\mu_U \otimes \mu_W$. If $m = n$, leave out $W$ and the [integral](https://morrison-lab.github.io/mds/measures-integrals.html#def-integral) over its values.
>
> Let $S$ be the [set](https://morrison-lab.github.io/mcs/chapters/sets.html#def-set) of values $u$ where ${\mathbb{p}\mathopen{}\left(U = u\right)\mathclose{}}$ is positive and less than infinity and ${{\mathbb{E}\mathopen{}\left[\mathopen{}\left|Y\right|\mathclose{} \mid U = u\right]\mathclose{}}}$ is less than infinity. The values outside $S$ add nothing to the integrals over $u$:
>
> - Where ${\mathbb{p}\mathopen{}\left(U = u\right)\mathclose{}} = 0$, the integral of ${\mathbb{p}\mathopen{}\left(U = u,\, W = w\right)\mathclose{}}$ over $w$ is $0$, so ${\mathbb{p}\mathopen{}\left(U = u,\, W = w\right)\mathclose{}} = 0$ for [almost every](https://morrison-lab.github.io/mds/measures-measure-spaces.html#def-almost-everywhere) $w$.
> - The values with ${\mathbb{p}\mathopen{}\left(U = u\right)\mathclose{}} = \infty$ have [measure](https://morrison-lab.github.io/mds/measures-measure-spaces.html#def-measure-zero) $0$, because the integral of ${\mathbb{p}\mathopen{}\left(U = u\right)\mathclose{}}$ is $1$.
> - The integral of $\mathopen{}\left|h(u, w)\right|\mathclose{} \cdot{\mathbb{p}\mathopen{}\left(U = u,\, W = w\right)\mathclose{}}$ over $u$ and $w$ is ${\mathbb{E}\mathopen{}\left[\mathopen{}\left|Y\right|\mathclose{}\right]\mathclose{}}$, which is less than infinity. [Theorem: Fubini–Tonelli theorem, measure-theoretic form](fubini-tonelli.llms.md#thm-fubini-tonelli-measure) says that its integral over $w$ is then less than infinity for almost every $u$. So the other values $u$ where ${{\mathbb{E}\mathopen{}\left[\mathopen{}\left|Y\right|\mathclose{} \mid U = u\right]\mathclose{}}} = \infty$ also have measure $0$.
>
> [Theorem: Fubini–Tonelli theorem, measure-theoretic form](fubini-tonelli.llms.md#thm-fubini-tonelli-measure) also gives the last line:
>
> $$\begin{aligned}
> &{\mathbb{E}\mathopen{}\left[{{\mathbb{E}\mathopen{}\left[Y \mid U\right]\mathclose{}}}\right]\mathclose{}}
> \\&= \int_{S} {{\mathbb{E}\mathopen{}\left[Y \mid U = u\right]\mathclose{}}} \cdot{\mathbb{p}\mathopen{}\left(U = u\right)\mathclose{}}\, d\mu_U(u)
> && \text{(LOTUS)}
> \\&= \int_{S} \mathopen{}\left(\int h(u, w) \cdot\frac{{\mathbb{p}\mathopen{}\left(U = u,\, W = w\right)\mathclose{}}}{{\mathbb{p}\mathopen{}\left(U = u\right)\mathclose{}}}\, d\mu_W(w)\right)\mathclose{}
> \\&\qquad \cdot{\mathbb{p}\mathopen{}\left(U = u\right)\mathclose{}}\, d\mu_U(u)
> && \text{(definition)}
> \\&= \int_{S} \int h(u, w) \cdot{\mathbb{p}\mathopen{}\left(U = u,\, W = w\right)\mathclose{}}\, d\mu_W(w)\, d\mu_U(u)
> && \text{(cancel)}
> \\&= \int \int h(u, w) \cdot{\mathbb{p}\mathopen{}\left(U = u,\, W = w\right)\mathclose{}}\, d\mu_W(w)\, d\mu_U(u)
> && \text{(0 outside } S \text{)}
> \\&= {\mathbb{E}\mathopen{}\left[Y\right]\mathclose{}}
> && \text{(Fubini)}
> \end{aligned}
> \tag{2}$$

> **NOTE:**
>
> **Example 1 (The mean number of heads in three flips, after two flips)**
>
> Flip a fair coin three times, where the flips are [independent](independence.llms.md#def-indpt). Let $X_i$ be $1$ if flip $i$ shows heads, and $0$ otherwise. Let $Y \stackrel{\text{def}}{=}X_1 + X_2 + X_3$ be the number of heads. Its [mean](expectation.llms.md#def-expectation) is $\tfrac{3}{2}$.
>
> After two flips, the third one adds $\tfrac{1}{2}$ head on average:
>
> $${{\mathbb{E}\mathopen{}\left[Y \mid X_1, X_2\right]\mathclose{}}} = X_1 + X_2 + \tfrac{1}{2}
> \tag{3}$$
>
> The mean of this [random variable](random-variables.llms.md#def-random-variable) is also $\tfrac{3}{2}$, as [Theorem 1](#thm-lie-list) says:
>
> $$\begin{aligned}
> {\mathbb{E}\mathopen{}\left[X_1 + X_2 + \tfrac{1}{2}\right]\mathclose{}}
> &= {\mathbb{E}\mathopen{}\left[X_1\right]\mathclose{}} + {\mathbb{E}\mathopen{}\left[X_2\right]\mathclose{}} + \tfrac{1}{2}
> && \text{(linearity)} \\
> &= \tfrac{1}{2} + \tfrac{1}{2} + \tfrac{1}{2}
> && \text{(fair coin)} \\
> &= \tfrac{3}{2}
> && \text{(add)}
> \end{aligned}
> \tag{4}$$

> **NOTE:**
>
> **Theorem 2 (Conditioning on more of the variables first changes nothing)**
>
> Let $X_1, \ldots, X_n$ be [jointly distributed random variables](joint-conditional.llms.md#def-jointly-distributed). Each is [discrete](random-variables.llms.md#def-discrete-rv) or [continuous](random-variables.llms.md#def-continuous-rv). Let $\mathbb{f}$ be a [density of](random-variables.llms.md#def-density-measure) their [joint distribution](joint-conditional.llms.md#def-joint-distribution) with respect to a [product measure](https://morrison-lab.github.io/mds/measures-product.html#def-product-measure), with one factor for each variable: [counting measure](https://morrison-lab.github.io/mds/measures-measure-spaces.html#def-counting-measure) if the variable is discrete, and [Lebesgue measure](https://morrison-lab.github.io/mds/measures-measure-spaces.html#def-lebesgue-measure) if it is continuous. Let $h$ be a [measurable function](https://morrison-lab.github.io/mds/measures-integrals.html#def-measurable-function) of the $n$ variables, and let $Y \stackrel{\text{def}}{=}h(X_1, \ldots, X_n)$, where the [mean](expectation.llms.md#def-expectation) of $\mathopen{}\left|Y\right|\mathclose{}$ is less than infinity. Let $k$ and $m$ be [positive integers](https://morrison-lab.github.io/mcs/chapters/sets.html#def-positive-integer), where $k$ is at most $m$ and $m$ is at most $n$: $k \le m$ and $m \le n$.
>
> The [conditional expectation of](conditional-expectation.llms.md#def-cond-expectation-general) $Y$ given the first $m$ variables is itself a [random variable](random-variables.llms.md#def-random-variable). Its conditional expectation given the first $k$ variables is that of $Y$ given those $k$ variables, with [probability](probability-basics.llms.md#def-probability) 1:
>
> $${{\mathbb{E}\mathopen{}\left[{{\mathbb{E}\mathopen{}\left[Y \mid X_1, \ldots, X_m\right]\mathclose{}}} \mid X_1, \ldots, X_k\right]\mathclose{}}}
> = {{\mathbb{E}\mathopen{}\left[Y \mid X_1, \ldots, X_k\right]\mathclose{}}}
> \tag{5}$$

> **NOTE:**
>
> *Proof*. Split the variables into three groups:
>
> - $U \stackrel{\text{def}}{=}(X_1, \ldots, X_k)$
> - $V \stackrel{\text{def}}{=}(X_{k + 1}, \ldots, X_m)$
> - $W \stackrel{\text{def}}{=}(X_{m + 1}, \ldots, X_n)$
>
> The [product measure](https://morrison-lab.github.io/mds/measures-product.html#def-product-measure) splits in the same way, into $\mu_U \otimes \mu_V \otimes \mu_W$. If $k = m$, leave out $V$ and the [integral](https://morrison-lab.github.io/mds/measures-integrals.html#def-integral) over its values. If $m = n$, do the same for $W$.
>
> Choose a value $u$ of $U$ where ${\mathbb{p}\mathopen{}\left(U = u\right)\mathclose{}}$ is positive and less than infinity and ${{\mathbb{E}\mathopen{}\left[\mathopen{}\left|Y\right|\mathclose{} \mid U = u\right]\mathclose{}}}$ is less than infinity. The [proof](https://morrison-lab.github.io/mcs/chapters/direct-proof.html#def-proof) of [Theorem 1](#thm-lie-list) shows that $U$ takes such a value with [probability](probability-basics.llms.md#def-probability) 1. With $u$ fixed, let $g$ be this [function](https://morrison-lab.github.io/mcs/chapters/functions.html#def-function) of $v$ and $w$:
>
> $$g(v, w) \stackrel{\text{def}}{=}h(u, v, w) \cdot\frac{{\mathbb{p}\mathopen{}\left(U = u,\, V = v,\, W = w\right)\mathclose{}}}{{\mathbb{p}\mathopen{}\left(U = u\right)\mathclose{}}}
> \tag{6}$$
>
> The integral of $\mathopen{}\left|g\right|\mathclose{}$ is ${{\mathbb{E}\mathopen{}\left[\mathopen{}\left|Y\right|\mathclose{} \mid U = u\right]\mathclose{}}}$, which is less than infinity. So [Theorem: Fubini–Tonelli theorem, measure-theoretic form](fubini-tonelli.llms.md#thm-fubini-tonelli-measure) applies to $g$, and the integral of $\mathopen{}\left|g(v, w)\right|\mathclose{}$ over $w$ is less than infinity for [almost every](https://morrison-lab.github.io/mds/measures-measure-spaces.html#def-almost-everywhere) $v$. For almost every $v$ where ${\mathbb{p}\mathopen{}\left(U = u,\, V = v\right)\mathclose{}}$ is positive, ${{\mathbb{E}\mathopen{}\left[Y \mid U = u,\, V = v\right]\mathclose{}}}$ is therefore defined. Where ${\mathbb{p}\mathopen{}\left(U = u,\, V = v\right)\mathclose{}}$ is $0$, $g(v, w)$ is $0$ for almost every $w$, so these values add nothing:
>
> $$\begin{aligned}
> &{{\mathbb{E}\mathopen{}\left[{{\mathbb{E}\mathopen{}\left[Y \mid U, V\right]\mathclose{}}} \mid U = u\right]\mathclose{}}}
> \\&= \int {{\mathbb{E}\mathopen{}\left[Y \mid U = u,\, V = v\right]\mathclose{}}} \cdot\frac{{\mathbb{p}\mathopen{}\left(U = u,\, V = v\right)\mathclose{}}}{{\mathbb{p}\mathopen{}\left(U = u\right)\mathclose{}}}\, d\mu_V(v)
> && \text{(definition)}
> \\&= \int \mathopen{}\left(\int h(u, v, w) \cdot\frac{{\mathbb{p}\mathopen{}\left(U = u,\, V = v,\, W = w\right)\mathclose{}}}{{\mathbb{p}\mathopen{}\left(U = u,\, V = v\right)\mathclose{}}}\, d\mu_W(w)\right)\mathclose{}
> \\&\qquad \cdot\frac{{\mathbb{p}\mathopen{}\left(U = u,\, V = v\right)\mathclose{}}}{{\mathbb{p}\mathopen{}\left(U = u\right)\mathclose{}}}\, d\mu_V(v)
> && \text{(definition)}
> \\&= \int \int g(v, w)\, d\mu_W(w)\, d\mu_V(v)
> && \text{(cancel)}
> \\&= {{\mathbb{E}\mathopen{}\left[Y \mid U = u\right]\mathclose{}}}
> && \text{(Fubini)}
> \end{aligned}
> \tag{7}$$
>
> The two sides are equal at every such $u$, so they are equal as [random variables](random-variables.llms.md#def-random-variable) with probability 1.

> **NOTE:**
>
> **Example 2 (The expected number of heads after one flip)**
>
> Flip a fair coin three times, where the flips are [independent](independence.llms.md#def-indpt). Let $X_i$ be $1$ if flip $i$ shows heads, and $0$ otherwise. Let $Y \stackrel{\text{def}}{=}X_1 + X_2 + X_3$ be the number of heads.
>
> After two flips, the third one adds $\tfrac{1}{2}$ head on average:
>
> $${{\mathbb{E}\mathopen{}\left[Y \mid X_1, X_2\right]\mathclose{}}} = X_1 + X_2 + \tfrac{1}{2}
> \tag{8}$$
>
> Now take the [conditional expectation](conditional-expectation.llms.md#def-cond-expectation-general) of this [random variable](random-variables.llms.md#def-random-variable) given the first flip alone:
>
> $$\begin{aligned}
> &{{\mathbb{E}\mathopen{}\left[{{\mathbb{E}\mathopen{}\left[Y \mid X_1, X_2\right]\mathclose{}}} \mid X_1\right]\mathclose{}}}
> \\&= {{\mathbb{E}\mathopen{}\left[X_1 + X_2 + \tfrac{1}{2} \mid X_1\right]\mathclose{}}}
> && \text{(}\href{#eq-exm-tower-list-two}{\text{Equation~8}}\text{)}
> \\&= X_1 + {{\mathbb{E}\mathopen{}\left[X_2 \mid X_1\right]\mathclose{}}} + \tfrac{1}{2}
> && \text{(linearity, } X_1 \text{ is known)}
> \\&= X_1 + \tfrac{1}{2} + \tfrac{1}{2}
> && \text{(independent flips)}
> \\&= X_1 + 1
> && \text{(add)}
> \end{aligned}
> \tag{9}$$
>
> After one flip, the other two add $1$ head on average. So ${{\mathbb{E}\mathopen{}\left[Y \mid X_1\right]\mathclose{}}}$ is also $X_1 + 1$, as [Theorem 2](#thm-tower-list) says.

# 2 Martingales

> **NOTE:**
>
> **Exercise 1 (One more ball in an urn)** An urn holds 3 red balls and 2 blue balls. A ball is [chosen at random](probability-basics.llms.md#def-random-choice). It goes back into the urn together with one new ball of the same color.
>
> What is the [mean](expectation.llms.md#def-expectation) of the share of red balls in the urn now?

> **NOTE:**
>
> *Solution 1*. The [urn with one more ball](#exr-urn-share) holds 6 balls. With [probability](probability-basics.llms.md#def-probability) $\tfrac{3}{5}$ the chosen ball is red, and then 4 of the 6 are red. With probability $\tfrac{2}{5}$ it is blue, and then 3 of the 6 are red:
>
> $$\begin{aligned}
> \tfrac{3}{5} \cdot\tfrac{4}{6} + \tfrac{2}{5} \cdot\tfrac{3}{6}
> &= \tfrac{12}{30} + \tfrac{6}{30}
> && \text{(multiply)} \\
> &= \tfrac{18}{30}
> && \text{(add)} \\
> &= \tfrac{3}{5}
> && \text{(reduce)}
> \end{aligned}
> \tag{10}$$
>
> The mean share is $\tfrac{3}{5}$, the same as the share before the draw.

> **NOTE:**
>
> **Definition 1 (Martingale)**
>
> Let $X_1, X_2, \ldots$ be a [sequence](https://morrison-lab.github.io/mcs/chapters/functions.html#def-sequence) of [random variables](random-variables.llms.md#def-random-variable). Let $M_{0}$ be a [real number](https://morrison-lab.github.io/mcs/chapters/sets.html#def-real-numbers). For each $i\ge 1$, let $M_{i}$ be a [measurable function](https://morrison-lab.github.io/mds/measures-integrals.html#def-measurable-function) of $X_1, \ldots, X_i$, where the [mean](expectation.llms.md#def-expectation) of $\mathopen{}\left|M_{i}\right|\mathclose{}$ is less than infinity. The sequence $M_{0}, M_{1}, \ldots$ is a **martingale** if, given what has been seen, the mean of each next term is the current term, with [probability](probability-basics.llms.md#def-probability) 1 [\[1\]](#ref-wikipedia_martingale), [\[2\]](#ref-wiktionary_martingale):
>
> $${{\mathbb{E}\mathopen{}\left[M_{i} \mid X_1, \ldots, X_{i- 1}\right]\mathclose{}}} = M_{i- 1}
> \tag{11}$$
>
> The equation must hold [for every](https://morrison-lab.github.io/mcs/chapters/predicates-quantifiers.html#def-universal-quantifier) $i\ge 1$. For $i= 1$ nothing has been seen, and the left side is the mean of $M_{1}$.
>
> The same words define a martingale with [finitely many](https://morrison-lab.github.io/mcs/chapters/cardinality.html#def-finite-set) terms, $M_{0}, \ldots, M_{n}$.

> **NOTE:**
>
> *Remark 1* (The first term can also be random). Section 35 of Billingsley [\[3\]](#ref-billingsley1995probability) lets the first term be any [random variable](random-variables.llms.md#def-random-variable). Here it is a number, such as the money that a player starts with.

> **NOTE:**
>
> **Example 3 (The share of red balls in an urn is a martingale)** An urn starts with one red ball and one blue ball. At each draw, [choose one ball at random](probability-basics.llms.md#def-random-choice), and put it back together with one new ball of the same color. This experiment is called Pólya’s urn [\[1\]](#ref-wikipedia_martingale).
>
> Let $X_i$ be $1$ if the ball at draw $i$ is red, and $0$ otherwise. Let $M_{i}$ be the share of red balls after draw $i$, with $M_{0} = \tfrac{1}{2}$. Before draw $i$ the urn holds $i+ 1$ balls, and $(i+ 1) \cdot M_{i- 1}$ of them are red. After draw $i$ the urn holds $i+ 2$ balls:
>
> $$M_{i} = \frac{(i+ 1) \cdot M_{i- 1} + X_i}{i+ 2}
> \tag{12}$$
>
> Each share is between $0$ and $1$, and the first $i$ colors decide $M_{i}$. Given the colors before draw $i$, the value of $M_{i- 1}$ is known, and the next ball is red with [probability](probability-basics.llms.md#def-probability) $M_{i- 1}$:
>
> $$\begin{aligned}
> &{{\mathbb{E}\mathopen{}\left[M_{i} \mid X_1, \ldots, X_{i- 1}\right]\mathclose{}}}
> \\&= \frac{(i+ 1) \cdot M_{i- 1} + {{\mathbb{E}\mathopen{}\left[X_i \mid X_1, \ldots, X_{i- 1}\right]\mathclose{}}}}{i+ 2}
> && \text{(linearity)}
> \\&= \frac{(i+ 1) \cdot M_{i- 1} + M_{i- 1}}{i+ 2}
> && \text{(probability of red)}
> \\&= M_{i- 1}
> && \text{(cancel } i+ 2 \text{)}
> \end{aligned}
> \tag{13}$$
>
> So the shares are a [martingale](#def-martingale). [Figure 1](#fig-urn-paths) shows the shares in five simulated urns.
>
> > **NOTE:**
> >
> > Show code
> >
> > ``` downlit
> > set.seed(20270101)
> > n_urns <- 5
> > n_draws <- 200
> >
> > urn_paths <-
> >   tidyr::expand_grid(
> >     urn = 1:n_urns,
> >     draw = 0:n_draws
> >   ) |>
> >   dplyr::mutate(
> >     Urn = factor(urn),
> >     uniform = stats::runif(n_urns * (n_draws + 1))
> >   ) |>
> >   # The ball is red when the uniform number is below the share of red balls.
> >   dplyr::mutate(
> >     red = purrr::accumulate2(
> >       .x = uniform[-1],
> >       .y = draw[-1],
> >       .f = \(red, uniform, draw) red + (uniform < red / (draw + 1)),
> >       .init = 1
> >     ),
> >     share = red / (draw + 2),
> >     .by = urn
> >   )
> >
> > share_limits <- c(0, 1)
> > draws_label <- "Number of draws"
> > share_label <- "Share of red balls"
> >
> > urn_plot <-
> >   urn_paths |>
> >   ggplot2::ggplot() +
> >   ggplot2::aes(
> >     x = draw,
> >     y = share,
> >     color = Urn,
> >     linetype = Urn
> >   ) +
> >   ggplot2::geom_hline(
> >     yintercept = 0.5,
> >     color = "gray70"
> >   ) +
> >   ggplot2::geom_line() +
> >   ggplot2::scale_y_continuous(limits = share_limits) +
> >   ggplot2::theme(legend.position = "bottom") +
> >   ggplot2::labs(
> >     x = draws_label,
> >     y = share_label
> >   )
> >
> > print(urn_plot)
> > ```
> >
> > [![Five jagged lines of the share of red balls against the number of draws, from 0 to 200. All start at one half. The lines jump a lot in the first draws, then flatten: two near 0.1 or lower, one near 0.4, two near 0.9.](martingales_files/figure-html/unnamed-chunk-1-1.png)](martingales_files/figure-html/unnamed-chunk-1-1.png "Figure 1: Share of red balls in five simulated urns. Each urn starts with one red ball and one blue ball. The gray line is at \tfrac{1}{2}.")
> >
> > Figure 1: Share of red balls in five simulated urns. Each urn starts with one red ball and one blue ball. The gray line is at $\tfrac{1}{2}$.

# 3 The mean of a martingale

> **NOTE:**
>
> **Exercise 2 (The mean share after two draws)** Start the urn of [Example 3](#exm-martingale-urn) with one red ball and one blue ball.
>
> What is the [mean](expectation.llms.md#def-expectation) of the share of red balls after two draws?

> **NOTE:**
>
> *Solution 2*. Use the [martingale](#def-martingale) equation once for each draw:
>
> $$\begin{aligned}
> {\mathbb{E}\mathopen{}\left[M_{2}\right]\mathclose{}}
> &= {\mathbb{E}\mathopen{}\left[{{\mathbb{E}\mathopen{}\left[M_{2} \mid X_1\right]\mathclose{}}}\right]\mathclose{}}
> && \text{(iterated expectations)} \\
> &= {\mathbb{E}\mathopen{}\left[M_{1}\right]\mathclose{}}
> && \text{(martingale)} \\
> &= M_{0}
> && \text{(martingale)} \\
> &= \tfrac{1}{2}
> && \text{(one ball of each color)}
> \end{aligned}
> \tag{14}$$
>
> The [mean](expectation.llms.md#def-expectation) share is still $\tfrac{1}{2}$.

> **NOTE:**
>
> **Theorem 3 (Every term of a martingale has the same mean)**
>
> Let $M_{0}, M_{1}, \ldots$ be a [martingale](#def-martingale), where [for every](https://morrison-lab.github.io/mcs/chapters/predicates-quantifiers.html#def-universal-quantifier) $n$ the variables $X_1, \ldots, X_n$ have a [density](random-variables.llms.md#def-density-measure) $\mathbb{f}$ as in [Theorem 1](#thm-lie-list). Then the [mean](expectation.llms.md#def-expectation) of every term $M_{i}$ is the first term, $M_{0}$:
>
> $${\mathbb{E}\mathopen{}\left[M_{i}\right]\mathclose{}} = M_{0}
> \tag{15}$$

> **NOTE:**
>
> *Proof*. For $i= 1$, [Equation 11](#eq-def-martingale) says that ${\mathbb{E}\mathopen{}\left[M_{1}\right]\mathclose{}} = M_{0}$. For $i\ge 2$, each term has the same [mean](expectation.llms.md#def-expectation) as the one before it:
>
> $$\begin{aligned}
> {\mathbb{E}\mathopen{}\left[M_{i}\right]\mathclose{}}
> &= {\mathbb{E}\mathopen{}\left[{{\mathbb{E}\mathopen{}\left[M_{i} \mid X_1, \ldots, X_{i- 1}\right]\mathclose{}}}\right]\mathclose{}}
> && \text{(}\href{#thm-lie-list}{\text{Theorem~1}}\text{)} \\
> &= {\mathbb{E}\mathopen{}\left[M_{i- 1}\right]\mathclose{}}
> && \text{(}\href{#eq-def-martingale}{\text{Equation~11}}\text{)}
> \end{aligned}
> \tag{16}$$
>
> Use [Equation 16](#eq-martingale-mean-proof) again for the term before, and so on down to $M_{1}$, whose mean is $M_{0}$.

> **NOTE:**
>
> **Example 4 (The share of red balls after three draws)** In [Example 3](#exm-martingale-urn), [Theorem 3](#thm-martingale-mean) says that the [mean](expectation.llms.md#def-expectation) share of red balls is $\tfrac{1}{2}$ after any number of draws. Check it for three draws, when the urn holds 5 balls.
>
> The [probability](probability-basics.llms.md#def-probability) that all three draws are red is a product:
>
> $$\tfrac{1}{2} \cdot\tfrac{2}{3} \cdot\tfrac{3}{4} = \tfrac{1}{4}
> \tag{17}$$
>
> Two red draws and one blue draw can come in three orders. Each order multiplies the same numbers of matching balls, 1, 2, and 1, in some order:
>
> $$3 \cdot\frac{1 \cdot 2 \cdot 1}{2 \cdot 3 \cdot 4} = \tfrac{1}{4}
> \tag{18}$$
>
> The urn starts with one ball of each color, so three blue draws are as probable as three red ones, and one red draw is as probable as two. The urn therefore ends with 1, 2, 3, or 4 red balls, each with probability $\tfrac{1}{4}$:
>
> $$\begin{aligned}
> {\mathbb{E}\mathopen{}\left[M_{3}\right]\mathclose{}}
> &= \tfrac{1}{4} \cdot\mathopen{}\left(\tfrac{1}{5} + \tfrac{2}{5} + \tfrac{3}{5} + \tfrac{4}{5}\right)\mathclose{}
> && \text{(mean of four values)} \\
> &= \tfrac{1}{4} \cdot 2
> && \text{(add)} \\
> &= \tfrac{1}{2}
> && \text{(multiply)}
> \end{aligned}
> \tag{19}$$
>
> [Figure 2](#fig-urn-three-draws) shows that the share itself is never $\tfrac{1}{2}$ after three draws. Only its mean is.
>
> > **NOTE:**
> >
> > Show code
> >
> > ``` downlit
> > three_draws <- tibble::tibble(
> >   share = (1:4) / 5,
> >   probability = 1 / 4
> > )
> >
> > mean_share <- with(three_draws, sum(share * probability))
> >
> > share_limits <- c(0, 1)
> > probability_limits <- c(0, 0.3)
> > share_label <- "Share of red balls after three draws"
> > probability_label <- "Probability"
> >
> > three_draws_plot <-
> >   three_draws |>
> >   ggplot2::ggplot() +
> >   ggplot2::aes(
> >     x = share,
> >     y = probability
> >   ) +
> >   ggplot2::geom_vline(
> >     xintercept = mean_share,
> >     linetype = "dashed"
> >   ) +
> >   ggplot2::geom_segment(
> >     mapping = ggplot2::aes(xend = share),
> >     yend = 0
> >   ) +
> >   ggplot2::geom_point(size = 3) +
> >   ggplot2::scale_x_continuous(limits = share_limits) +
> >   ggplot2::scale_y_continuous(limits = probability_limits) +
> >   ggplot2::labs(
> >     x = share_label,
> >     y = probability_label
> >   )
> >
> > print(three_draws_plot)
> > ```
> >
> > [![Four points of equal height, one quarter, at shares of 0.2, 0.4, 0.6, and 0.8. A dashed vertical line marks the mean share, 0.5, between the two middle points.](martingales_files/figure-html/unnamed-chunk-2-1.png)](martingales_files/figure-html/unnamed-chunk-2-1.png "Figure 2: Probability mass function of the share of red balls after three draws. The dashed line marks the mean share.")
> >
> > Figure 2: [Probability mass function](random-variables.llms.md#def-pmf) of the share of red balls after three draws. The dashed line marks the mean share.

# 4 Forecasts from growing data

> **NOTE:**
>
> **Exercise 3 (The next forecast of the number of heads)** Flip a fair coin three times. After each flip, forecast the number of heads in all three flips by its [conditional expectation](conditional-expectation.llms.md#def-cond-expectation-rv) given the flips so far. The first flip shows heads.
>
> Before the second flip, what is the [mean](expectation.llms.md#def-expectation) of the forecast that you will make after it?

> **NOTE:**
>
> *Solution 3*. After two flips, the third one adds $\tfrac{1}{2}$ head on average. If the second flip shows heads, the forecast will be $2 + \tfrac{1}{2}$. If it shows tails, the forecast will be $1 + \tfrac{1}{2}$. Each has [probability](probability-basics.llms.md#def-probability) $\tfrac{1}{2}$:
>
> $$\begin{aligned}
> \tfrac{1}{2} \cdot\tfrac{5}{2} + \tfrac{1}{2} \cdot\tfrac{3}{2}
> &= \tfrac{5}{4} + \tfrac{3}{4}
> && \text{(multiply)} \\
> &= 2
> && \text{(add)}
> \end{aligned}
> \tag{20}$$
>
> The [mean](expectation.llms.md#def-expectation) of the next forecast is $2$. The forecast now is also $2$: one head so far, and $1$ more on average from the two flips to come.

> **NOTE:**
>
> **Definition 2 (Doob martingale)**
>
> Let $X_1, \ldots, X_n$ be [jointly distributed random variables](joint-conditional.llms.md#def-jointly-distributed), and let $Y \stackrel{\text{def}}{=}h(X_1, \ldots, X_n)$ be a [measurable function](https://morrison-lab.github.io/mds/measures-integrals.html#def-measurable-function) of them, where the [mean](expectation.llms.md#def-expectation) of $\mathopen{}\left|Y\right|\mathclose{}$ is less than infinity. The **Doob martingale** of $Y$ is the [finite sequence](https://morrison-lab.github.io/mcs/chapters/functions.html#def-finite-sequence) of its [conditional expectations](conditional-expectation.llms.md#def-cond-expectation-general) given more and more of the variables [\[1\]](#ref-wikipedia_martingale), [\[4\]](#ref-wikipedia_doob_martingale):
>
> $$\begin{aligned}
> M_{0} &\stackrel{\text{def}}{=}{\mathbb{E}\mathopen{}\left[Y\right]\mathclose{}}
> \\
> M_{i} &\stackrel{\text{def}}{=}{{\mathbb{E}\mathopen{}\left[Y \mid X_1, \ldots, X_i\right]\mathclose{}}},
> \qquad i\in {\mathopen{}\left\{1, \ldots, n\right\}\mathclose{}}
> \end{aligned}
> \tag{21}$$

> **NOTE:**
>
> **Example 5 (Forecasts of the number of heads in three flips)**
>
> Flip a fair coin three times, where the flips are [independent](independence.llms.md#def-indpt). Let $X_i$ be $1$ if flip $i$ shows heads, and $0$ otherwise, and let $Y \stackrel{\text{def}}{=}X_1 + X_2 + X_3$. After $i$ flips, each of the $3 - i$ flips to come adds $\tfrac{1}{2}$ head on average, so the [Doob martingale](#def-doob-martingale) of $Y$ is the forecast:
>
> $$M_{i} = X_1 + \cdots + X_i+ \frac{3 - i}{2}
> \tag{22}$$
>
> [Figure 3](#fig-forecast-tree) shows every possible forecast. The next flip moves the forecast up or down by $\tfrac{1}{2}$ with equal [probability](probability-basics.llms.md#def-probability).
>
> > **NOTE:**
> >
> > Show code
> >
> > ``` downlit
> > branches <-
> >   tidyr::expand_grid(
> >     flips = 0:2,
> >     heads = 0:2,
> >     next_flip = 0:1
> >   ) |>
> >   dplyr::filter(heads <= flips) |>
> >   dplyr::mutate(
> >     forecast = heads + (3 - flips) / 2,
> >     next_forecast = heads + next_flip + (2 - flips) / 2
> >   )
> >
> > forecast_points <-
> >   tidyr::expand_grid(
> >     flips = 0:3,
> >     heads = 0:3
> >   ) |>
> >   dplyr::filter(heads <= flips) |>
> >   dplyr::mutate(forecast = heads + (3 - flips) / 2)
> >
> > flips_label <- "Number of flips seen"
> > forecast_label <- "Forecast of the number of heads"
> >
> > forecast_plot <-
> >   forecast_points |>
> >   ggplot2::ggplot() +
> >   ggplot2::aes(
> >     x = flips,
> >     y = forecast
> >   ) +
> >   ggplot2::geom_segment(
> >     data = branches,
> >     mapping = ggplot2::aes(
> >       xend = flips + 1,
> >       yend = next_forecast
> >     ),
> >     color = "gray50"
> >   ) +
> >   ggplot2::geom_point(size = 3) +
> >   ggplot2::geom_text(
> >     mapping = ggplot2::aes(label = forecast),
> >     nudge_y = 0.22
> >   ) +
> >   ggplot2::labs(
> >     x = flips_label,
> >     y = forecast_label
> >   )
> >
> > print(forecast_plot)
> > ```
> >
> > [![A tree that grows from left to right. The forecast is 1.5 before any flip, 1 or 2 after one flip, 0.5, 1.5 or 2.5 after two flips, and 0, 1, 2 or 3 after three flips. Each point leads to one point half a unit above it and one half a unit below it.](martingales_files/figure-html/unnamed-chunk-3-1.png)](martingales_files/figure-html/unnamed-chunk-3-1.png "Figure 3: Forecasts of the number of heads in three flips of a fair coin, after 0, 1, 2, and 3 flips.")
> >
> > Figure 3: Forecasts of the number of heads in three flips of a fair coin, after 0, 1, 2, and 3 flips.

> **NOTE:**
>
> **Theorem 4 (The Doob martingale is a martingale)**
>
> Let $X_1, \ldots, X_n$ and $Y = h(X_1, \ldots, X_n)$ be as in [Theorem 1](#thm-lie-list). Then the [Doob martingale](#def-doob-martingale) $M_{0}, \ldots, M_{n}$ of $Y$ is a [martingale](#def-martingale): given the variables seen so far, the [conditional expectation](conditional-expectation.llms.md#def-cond-expectation-general) ${{\mathbb{E}\mathopen{}\left[\cdot \mid\cdot\right]\mathclose{}}}$ of each next term is the current term, with [probability](probability-basics.llms.md#def-probability) 1 and for each $i$ from $1$ to $n$:
>
> $${{\mathbb{E}\mathopen{}\left[M_{i} \mid X_1, \ldots, X_{i- 1}\right]\mathclose{}}} = M_{i- 1}
> \tag{23}$$

> **NOTE:**
>
> *Proof*. Each $M_{i}$ with $i\ge 1$ is a [measurable function](https://morrison-lab.github.io/mds/measures-integrals.html#def-measurable-function) of $X_1, \ldots, X_i$. The [mean](expectation.llms.md#def-expectation) of its [absolute value](https://morrison-lab.github.io/mds/algebra-basics.html#def-absolute-value) is less than infinity:
>
> $$\begin{aligned}
> {\mathbb{E}\mathopen{}\left[\mathopen{}\left|M_{i}\right|\mathclose{}\right]\mathclose{}}
> &= {\mathbb{E}\mathopen{}\left[\mathopen{}\left|{{\mathbb{E}\mathopen{}\left[Y \mid X_1, \ldots, X_i\right]\mathclose{}}}\right|\mathclose{}\right]\mathclose{}}
> && \text{(}\href{#eq-doob-terms}{\text{Equation~21}}\text{)} \\
> &\le {\mathbb{E}\mathopen{}\left[{{\mathbb{E}\mathopen{}\left[\mathopen{}\left|Y\right|\mathclose{} \mid X_1, \ldots, X_i\right]\mathclose{}}}\right]\mathclose{}}
> && \text{(} \mathopen{}\left|\cdot\right|\mathclose{} \text{ of an integral)} \\
> &= {\mathbb{E}\mathopen{}\left[\mathopen{}\left|Y\right|\mathclose{}\right]\mathclose{}}
> && \text{(}\href{#thm-lie-list}{\text{Theorem~1}}\text{)} \\
> &< \infty
> && \text{(given)}
> \end{aligned}
> \tag{24}$$
>
> For $i= 1$, the [martingale](#def-martingale) equation is ${\mathbb{E}\mathopen{}\left[{{\mathbb{E}\mathopen{}\left[Y \mid X_1\right]\mathclose{}}}\right]\mathclose{}} = {\mathbb{E}\mathopen{}\left[Y\right]\mathclose{}}$, which is [Equation 1](#eq-lie-list) with $m = 1$. For $i\ge 2$:
>
> $$\begin{aligned}
> &{{\mathbb{E}\mathopen{}\left[M_{i} \mid X_1, \ldots, X_{i- 1}\right]\mathclose{}}}
> \\&= {{\mathbb{E}\mathopen{}\left[{{\mathbb{E}\mathopen{}\left[Y \mid X_1, \ldots, X_i\right]\mathclose{}}} \mid X_1, \ldots, X_{i- 1}\right]\mathclose{}}}
> && \text{(}\href{#eq-doob-terms}{\text{Equation~21}}\text{)}
> \\&= {{\mathbb{E}\mathopen{}\left[Y \mid X_1, \ldots, X_{i- 1}\right]\mathclose{}}}
> && \text{(}\href{#thm-tower-list}{\text{Theorem~2}}\text{)}
> \\&= M_{i- 1}
> && \text{(}\href{#eq-doob-terms}{\text{Equation~21}}\text{)}
> \end{aligned}
> \tag{25}$$

> **NOTE:**
>
> **Example 6 (The forecasts of the number of heads are a martingale)**
>
> [Theorem 4](#thm-doob-martingale) says that the forecasts in [Example 5](#exm-doob-martingale) are a [martingale](#def-martingale). Check it for the last flip. After three flips the forecast $M_{3}$ is the number of heads. After two flips the forecast $M_{2}$ adds $\tfrac{1}{2}$ for the flip to come:
>
> $$\begin{aligned}
> &{{\mathbb{E}\mathopen{}\left[M_{3} \mid X_1, X_2\right]\mathclose{}}}
> \\&= {{\mathbb{E}\mathopen{}\left[X_1 + X_2 + X_3 \mid X_1, X_2\right]\mathclose{}}}
> && \text{(number of heads)}
> \\&= X_1 + X_2 + {{\mathbb{E}\mathopen{}\left[X_3 \mid X_1, X_2\right]\mathclose{}}}
> && \text{(linearity, known values)}
> \\&= X_1 + X_2 + {\mathbb{E}\mathopen{}\left[X_3\right]\mathclose{}}
> && \text{(independent flips)}
> \\&= X_1 + X_2 + \tfrac{1}{2}
> && \text{(fair coin)}
> \\&= M_{2}
> && \text{(forecast after two flips)}
> \end{aligned}
> \tag{26}$$

# 5 Stopping at a random time

A gambler quits at some time, and a person who watches data stops when the data are clear enough. In both cases the numbers seen so far decide when to stop.

## 5.1 Quitting a fair game

> **NOTE:**
>
> **Exercise 4 (Double the stake after each loss)** A player bets on flips of a fair coin and can play at most 4 rounds. The first stake is 1 dollar. After a loss the player doubles the stake, and after the first win the player quits.
>
> What are the player’s [mean](expectation.llms.md#def-expectation) winnings in dollars?

> **NOTE:**
>
> *Solution 4*. If the first win comes in round $i$, the earlier stakes $1, 2, 4, \ldots$ are lost. They add up to $1$ dollar less than the stake that wins, so the player ends with $1$ dollar. If all 4 rounds are lost, the player has lost $1 + 2 + 4 + 8 = 15$ dollars. The [probability](probability-basics.llms.md#def-probability) of four losses is $\mathopen{}\left(\tfrac{1}{2}\right)\mathclose{}^4 = \tfrac{1}{16}$:
>
> $$\begin{aligned}
> \tfrac{15}{16} \cdot 1 + \tfrac{1}{16} \cdot(-15)
> &= \tfrac{15}{16} - \tfrac{15}{16}
> && \text{(multiply)} \\
> &= 0
> && \text{(subtract)}
> \end{aligned}
> \tag{27}$$
>
> The [mean](expectation.llms.md#def-expectation) winnings are $0$ dollars, the same as without playing.

> **NOTE:**
>
> **Definition 3 (Stopping time)**
>
> Let $X_1, X_2, \ldots$ be a [sequence](https://morrison-lab.github.io/mcs/chapters/functions.html#def-sequence) of [random variables](random-variables.llms.md#def-random-variable). Let $T$ be a [function](https://morrison-lab.github.io/mcs/chapters/functions.html#def-function) on their [sample space](probability-basics.llms.md#def-sample-space) whose values are [nonnegative integers](https://morrison-lab.github.io/mcs/chapters/sets.html#def-nonnegative-integers) or $\infty$. $T$ is a **stopping time** if what has been seen by each time decides whether to stop at that time [\[5\]](#ref-wikipedia_stopping_time), [\[6\]](#ref-wiktionary_stopping_time): [for every](https://morrison-lab.github.io/mcs/chapters/predicates-quantifiers.html#def-universal-quantifier) $i\ge 0$, there is a [measurable function](https://morrison-lab.github.io/mds/measures-integrals.html#def-measurable-function) $h_i$ with
>
> $${\mathbb{1}\mathopen{}\left(T = i\right)\mathclose{}} = h_i(X_1, \ldots, X_i).
> \tag{28}$$
>
> For $i= 0$ nothing has been seen, and $h_0$ is a [real number](https://morrison-lab.github.io/mcs/chapters/sets.html#def-real-numbers).

> **NOTE:**
>
> **Example 7 (The first win is a stopping time, and the last win is not)**
>
> Let $X_i$ be $1$ if round $i$ is a win, and $0$ if it is a loss. Let $T$ be the round of the first win, or $\infty$ if no round is a win. $T$ is never $0$, so $h_0 = 0$. For $i\ge 1$, the first $i$ rounds decide whether the first win is in round $i$:
>
> $${\mathbb{1}\mathopen{}\left(T = i\right)\mathclose{}} = (1 - X_1) \cdots (1 - X_{i- 1}) \cdot X_i
> \tag{29}$$
>
> So $T$ is a [stopping time](#def-stopping-time). [Figure 4](#fig-stopping-time) marks the first win in four games.
>
> The round of the last win in a game of 4 rounds is not a stopping time. In games 1 and 2 of [Figure 4](#fig-stopping-time) the first two rounds are the same. Round 2 is the last win in game 1, but not in game 2, so the first two rounds do not decide whether round 2 is the last win.
>
> > **NOTE:**
> >
> > Show code
> >
> > ``` downlit
> > games <-
> >   tibble::tribble(
> >     ~game, ~results,
> >     1, "LWLL",
> >     2, "LWLW",
> >     3, "WLWW",
> >     4, "LLLW"
> >   ) |>
> >   tidyr::separate_longer_position(
> >     cols = results,
> >     width = 1
> >   ) |>
> >   dplyr::mutate(
> >     round = dplyr::row_number(),
> >     is_first_win = results == "W" & cumsum(results == "W") == 1,
> >     .by = game
> >   )
> >
> > win_colors <- c("white", "#56B4E9")
> > round_label <- "Round"
> > game_label <- "Game"
> >
> > games_plot <-
> >   games |>
> >   ggplot2::ggplot() +
> >   ggplot2::aes(
> >     x = round,
> >     y = game
> >   ) +
> >   ggplot2::geom_tile(
> >     mapping = ggplot2::aes(fill = is_first_win),
> >     color = "gray50",
> >     show.legend = FALSE
> >   ) +
> >   ggplot2::geom_text(mapping = ggplot2::aes(label = results)) +
> >   ggplot2::scale_fill_manual(values = win_colors) +
> >   ggplot2::scale_y_reverse() +
> >   ggplot2::labs(
> >     x = round_label,
> >     y = game_label
> >   )
> >
> > print(games_plot)
> > ```
> >
> > [![A grid of four games with four rounds each, with W for a win and L for a loss. Game 1 is L W L L, game 2 is L W L W, game 3 is W L W W, and game 4 is L L L W. The first win of each game is shaded: rounds 2, 2, 1, and 4.](martingales_files/figure-html/unnamed-chunk-4-1.png)](martingales_files/figure-html/unnamed-chunk-4-1.png "Figure 4: Wins (W) and losses (L) in four games of 4 rounds. The shaded round is the first win, T.")
> >
> > Figure 4: Wins (W) and losses (L) in four games of 4 rounds. The shaded round is the first win, $T$.

> **NOTE:**
>
> **Theorem 5 (Optional stopping theorem: a martingale has the same mean at every bounded stopping time)**
>
> Let $M_{0}, M_{1}, \ldots$ be a [martingale](#def-martingale), where [for every](https://morrison-lab.github.io/mcs/chapters/predicates-quantifiers.html#def-universal-quantifier) $n$ the variables $X_1, \ldots, X_n$ have a [density](random-variables.llms.md#def-density-measure) $\mathbb{f}$ as in [Theorem 1](#thm-lie-list). Let $T$ be a [stopping time](#def-stopping-time) for the same variables that is never larger than some [positive integer](https://morrison-lab.github.io/mcs/chapters/sets.html#def-positive-integer) $n$: $T \le n$. Let $M_{T}$ be the [random variable](random-variables.llms.md#def-random-variable) that equals $M_{i}$ when $T = i$. Then the [mean](expectation.llms.md#def-expectation) ${\mathbb{E}\mathopen{}\left[\cdot\right]\mathclose{}}$ of the martingale at the time $T$ is its first term [\[7\]](#ref-wikipedia_optional_stopping):
>
> $${\mathbb{E}\mathopen{}\left[M_{T}\right]\mathclose{}} = M_{0}
> \tag{30}$$

> **NOTE:**
>
> *Proof*. When $T = t$, the [sum](https://morrison-lab.github.io/mds/algebra-sums.html#def-summation) below keeps the first $t$ changes $M_{i} - M_{i- 1}$, and they add up to $M_{t} - M_{0}$:
>
> $$M_{T} = M_{0} + \sum_{i= 1}^{n} {\mathbb{1}\mathopen{}\left(T \ge i\right)\mathclose{}} \cdot\mathopen{}\left(M_{i} - M_{i- 1}\right)\mathclose{}
> \tag{31}$$
>
> The [absolute value](https://morrison-lab.github.io/mds/algebra-basics.html#def-absolute-value) of term $i$ of the sum is at most $\mathopen{}\left|M_{i}\right|\mathclose{} + \mathopen{}\left|M_{i- 1}\right|\mathclose{}$, whose mean is less than infinity, so each term has a mean.
>
> **The first term.** ${\mathbb{1}\mathopen{}\left(T \ge 1\right)\mathclose{}} = 1 - {\mathbb{1}\mathopen{}\left(T = 0\right)\mathclose{}}$ is the number $1 - h_0$, and ${\mathbb{E}\mathopen{}\left[M_{1}\right]\mathclose{}} = M_{0}$ by [Equation 11](#eq-def-martingale). So the mean of the first term of the sum is $0$.
>
> **The other terms.** Let $i\ge 2$. The first $i- 1$ variables decide whether $T \ge i$:
>
> $${\mathbb{1}\mathopen{}\left(T \ge i\right)\mathclose{}} = 1 - {\mathbb{1}\mathopen{}\left(T = 0\right)\mathclose{}} - \cdots - {\mathbb{1}\mathopen{}\left(T = i- 1\right)\mathclose{}}
> \tag{32}$$
>
> So ${\mathbb{1}\mathopen{}\left(T \ge i\right)\mathclose{}}$ factors out of the [conditional expectation](conditional-expectation.llms.md#def-cond-expectation-general) given these variables, as in [Theorem: A function of](conditional-expectation.llms.md#thm-cond-pull-out) $X$ factors out of a conditional expectation given $X$, and the value of $M_{i- 1}$ is known:
>
> $$\begin{aligned}
> &{{\mathbb{E}\mathopen{}\left[{\mathbb{1}\mathopen{}\left(T \ge i\right)\mathclose{}} \cdot\mathopen{}\left(M_{i} - M_{i- 1}\right)\mathclose{} \mid X_1, \ldots, X_{i- 1}\right]\mathclose{}}}
> \\&= {\mathbb{1}\mathopen{}\left(T \ge i\right)\mathclose{}} \cdot{{\mathbb{E}\mathopen{}\left[M_{i} - M_{i- 1} \mid X_1, \ldots, X_{i- 1}\right]\mathclose{}}}
> && \text{(factor out)}
> \\&= {\mathbb{1}\mathopen{}\left(T \ge i\right)\mathclose{}} \cdot\mathopen{}\left({{\mathbb{E}\mathopen{}\left[M_{i} \mid X_1, \ldots, X_{i- 1}\right]\mathclose{}}} - M_{i- 1}\right)\mathclose{}
> && \text{(linearity)}
> \\&= {\mathbb{1}\mathopen{}\left(T \ge i\right)\mathclose{}} \cdot\mathopen{}\left(M_{i- 1} - M_{i- 1}\right)\mathclose{}
> && \text{(martingale)}
> \\&= 0
> && \text{(subtract)}
> \end{aligned}
> \tag{33}$$
>
> The mean of term $i$ is the mean of this conditional expectation, as [Theorem 1](#thm-lie-list) says, so it is also $0$.
>
> **The mean of the whole.** By [linearity of expectation](expectation.llms.md#thm-linearity-expectation), the mean of $M_{T}$ is $M_{0}$ plus the mean of each term of the sum, and the mean of each term is $0$.

> **NOTE:**
>
> **Example 8 (With at most** $n$ rounds, doubling the stake leaves the mean winnings at 0)
>
> Flip a fair coin again and again, where the flips are [independent](independence.llms.md#def-indpt). Let $X_i$ be $1$ if flip $i$ is a win, and $0$ otherwise. Think of a player who never quits, doubles the stake after each loss, and goes back to a stake of 1 dollar after each win. Let $s_i$ be the stake on flip $i$, which the earlier flips decide, and let $M_{i}$ be the winnings after $i$ flips, with $M_{0} = 0$:
>
> $$M_{i} = M_{i- 1} + s_i\cdot(2 X_i- 1)
> \tag{34}$$
>
> Given the earlier flips, the mean of $2 X_i- 1$ is $2 \cdot\tfrac{1}{2} - 1 = 0$, so the winnings are a [martingale](#def-martingale).
>
> The player of [Exercise 4](#exr-doubling-stake) makes the same bets, but quits after the first win or after round $n$, so the time $T$ of quitting is a [stopping time](#def-stopping-time) with $T \le n$. [Theorem 5](#thm-optional-stopping) says that the [mean](expectation.llms.md#def-expectation) of this player’s winnings $M_{T}$ is $0$.
>
> Check it as in [Solution 4](#sol-doubling-stake). Losing all $n$ rounds has [probability](probability-basics.llms.md#def-probability) $2^{-n}$ and loses $2^n - 1$ dollars:
>
> $$\begin{aligned}
> {\mathbb{E}\mathopen{}\left[M_{T}\right]\mathclose{}}
> &= \mathopen{}\left(1 - 2^{-n}\right)\mathclose{} \cdot 1 - 2^{-n} \cdot\mathopen{}\left(2^n - 1\right)\mathclose{}
> && \text{(two outcomes)} \\
> &= 1 - 2^{-n} - 1 + 2^{-n}
> && \text{(multiply)} \\
> &= 0
> && \text{(subtract)}
> \end{aligned}
> \tag{35}$$
>
> [Figure 5](#fig-doubling-loss) shows the probability and the size of the loss. A longer game makes a loss rarer and larger, and the two effects cancel in the mean.
>
> > **NOTE:**
> >
> > Show code
> >
> > ``` downlit
> > loss_by_limit <-
> >   tibble::tibble(rounds = 1:8) |>
> >   dplyr::mutate(
> >     `Probability of a loss` = 2^(-rounds),
> >     `Size of the loss (dollars)` = 2^rounds - 1
> >   ) |>
> >   tidyr::pivot_longer(
> >     cols = -rounds,
> >     names_to = "quantity"
> >   )
> >
> > rounds_label <- "Largest number of rounds"
> >
> > loss_plot <-
> >   loss_by_limit |>
> >   ggplot2::ggplot() +
> >   ggplot2::aes(
> >     x = rounds,
> >     y = value
> >   ) +
> >   ggplot2::geom_point(size = 2) +
> >   ggplot2::facet_wrap(
> >     facets = ggplot2::vars(quantity),
> >     scales = "free_y"
> >   ) +
> >   ggplot2::labs(
> >     x = rounds_label,
> >     y = NULL
> >   )
> >
> > print(loss_plot)
> > ```
> >
> > [![Two panels against the largest number of rounds, from 1 to 8. The probability of a loss halves each time, from 0.5 to about 0.004. The size of the loss about doubles each time, from 1 to 255 dollars.](martingales_files/figure-html/unnamed-chunk-5-1.png)](martingales_files/figure-html/unnamed-chunk-5-1.png "Figure 5: Chance and size of the loss when the player doubles the stake after each loss, against the largest number of rounds.")
> >
> > Figure 5: Chance and size of the loss when the player doubles the stake after each loss, against the largest number of rounds.

> **NOTE:**
>
> **Example 9 (With no largest number of rounds, the mean can change)**
>
> Let $M_{i}$ be the winnings in [Example 8](#exm-optional-stopping). Let the player of [Exercise 4](#exr-doubling-stake) play as many rounds as it takes, with as much money as it takes, and quit at the first win, at the time $T$. The first win is a [stopping time](#def-stopping-time), and the [probability](probability-basics.llms.md#def-probability) that no win ever comes is at most the probability $2^{-n}$ of $n$ losses, [for every](https://morrison-lab.github.io/mcs/chapters/predicates-quantifiers.html#def-universal-quantifier) $n$, so it is $0$. With probability $1$ the player therefore quits with $1$ dollar, more than the $M_{0} = 0$ dollars at the start:
>
> $${\mathbb{E}\mathopen{}\left[M_{T}\right]\mathclose{}} = 1 > M_{0}
> \tag{36}$$
>
> [Theorem 5](#thm-optional-stopping) does not apply, because no number $n$ is at least as large as every value of $T$. No player has enough money for this strategy: after 20 losses the next stake is $2^{20}$ dollars, more than a million. [Example: The two sides can differ when the expected absolute values have an infinite sum](fubini-tonelli.llms.md#exm-doubling-sum) adds up the same player’s winnings round by round.

## 5.2 Reaching a high value in a fair game

> **NOTE:**
>
> **Exercise 5 (Multiplying one’s money by ten in a fair game)**
>
> A player starts with 1 dollar and makes fair bets. No bet is larger than what the player has, so the player never owes money. The player quits on reaching 10 dollars or more, and after round 50 at the latest. The amount won or lost in each round is a [discrete random variable](random-variables.llms.md#def-discrete-rv), and the amounts of money after each round are a [martingale](#def-martingale) for these variables.
>
> Show that the [probability](probability-basics.llms.md#def-probability) of reaching 10 dollars is at most $\frac{1}{10}$.

> **NOTE:**
>
> *Solution 5*.
>
> The player quits at a [stopping time](#def-stopping-time), because the rounds so far decide whether to quit now. This time is at most 50. [Theorem 5](#thm-optional-stopping) says that the player quits with a [mean](expectation.llms.md#def-expectation) of 1 dollar.
>
> Let $a$ be the [probability](probability-basics.llms.md#def-probability) of reaching 10 dollars. If the player reaches 10 dollars, then the amount at the end is at least 10 dollars. If not, it is at least 0 dollars:
>
> $$\begin{aligned}
> 1
> &\ge a \cdot 10 + (1 - a) \cdot 0
> && \text{(mean amount at the end)} \\
> &= 10 a
> && \text{(multiply)}
> \end{aligned}
> \tag{37}$$
>
> So $a$ is at most $\frac{1}{10}$.

> **NOTE:**
>
> **Theorem 6 (Ville’s inequality: a nonnegative martingale is at or above a level at some time with probability at most its first value over the level)**
>
> Let $M_{0}, M_{1}, \ldots$ be a [martingale](#def-martingale) whose values are never negative, where [for every](https://morrison-lab.github.io/mcs/chapters/predicates-quantifiers.html#def-universal-quantifier) $n$ the variables $X_1, \ldots, X_n$ have a [density](random-variables.llms.md#def-density-measure) $\mathbb{f}$ as in [Theorem 1](#thm-lie-list). Let $c$ be a positive number ($c > 0$). Let $B$ be the [event](probability-basics.llms.md#def-event) that the martingale is at least $c$ at one or more times. The [probability](probability-basics.llms.md#def-probability) $\Pr(B)$ of this event is at most the first value $M_{0}$ over the level $c$ [\[8\]](#ref-wikipedia_villes_inequality):
>
> $$\Pr(B) \le \frac{M_{0}}{c}
> \tag{38}$$

> **NOTE:**
>
> *Proof*. If $M_{0} \ge c$, then $M_{0} / c$ is at least $1$, and no [probability](probability-basics.llms.md#def-probability) is larger than $1$. So let $M_{0} < c$.
>
> **The first** $n$ times. Let $n$ be a [positive integer](https://morrison-lab.github.io/mcs/chapters/sets.html#def-positive-integer). Let $T$ be the first time up to $n$ at which the [martingale](#def-martingale) is at least $c$. If there is no such time, let $T$ be $n$. The time $T$ is never $0$. [For every](https://morrison-lab.github.io/mcs/chapters/predicates-quantifiers.html#def-universal-quantifier) $i$ from $1$ to $n - 1$, the first $i$ variables decide whether $T = i$:
>
> $${\mathbb{1}\mathopen{}\left(T = i\right)\mathclose{}}
> = {\mathbb{1}\mathopen{}\left(M_{1} < c\right)\mathclose{}} \cdots {\mathbb{1}\mathopen{}\left(M_{i- 1} < c\right)\mathclose{}} \cdot{\mathbb{1}\mathopen{}\left(M_{i} \ge c\right)\mathclose{}}
> \tag{39}$$
>
> The first $n - 1$ variables decide whether $T = n$, because $T = n$ when none of the times before $n$ is $T$. So $T$ is a [stopping time](#def-stopping-time) with $T \le n$.
>
> If $M_{T} \ge c$, then $c \cdot{\mathbb{1}\mathopen{}\left(M_{T} \ge c\right)\mathclose{}}$ is $c$, which is at most $M_{T}$. If not, it is $0$, which is at most $M_{T}$ too. So [Theorem: The expectation of a random variable is at most the expectation of any variable that is never smaller](expectation.llms.md#thm-expectation-monotone) says that its [mean](expectation.llms.md#def-expectation) is at most the mean of $M_{T}$:
>
> $$\begin{aligned}
> c \cdot\Pr(M_{T} \ge c)
> &= {\mathbb{E}\mathopen{}\left[c \cdot{\mathbb{1}\mathopen{}\left(M_{T} \ge c\right)\mathclose{}}\right]\mathclose{}}
> && \text{(mean of an indicator)} \\
> &\le {\mathbb{E}\mathopen{}\left[M_{T}\right]\mathclose{}}
> && \text{(compare the means)} \\
> &= M_{0}
> && \text{(}\href{#thm-optional-stopping}{\text{Theorem~5}}\text{)}
> \end{aligned}
> \tag{40}$$
>
> **All times.** For each $i\ge 1$, let $A_i$ be the [event](probability-basics.llms.md#def-event) that $i$ is the first time with $M_{i} \ge c$. No two of these events can happen together, and [Corollary: Probability measures are finitely additive](probability-basics.llms.md#cor-probability-finitely-additive) adds the probabilities of such events. The event $B$ happens [exactly when](https://morrison-lab.github.io/mcs/chapters/propositional-logic.html#def-iff) one of them does. One of $A_1, \ldots, A_n$ happens exactly when $M_{T} \ge c$:
>
> $$\begin{aligned}
> \sum_{i= 1}^{n} \Pr(A_i)
> &= \Pr(M_{T} \ge c)
> && \text{(no two happen together)} \\
> &\le \frac{M_{0}}{c}
> && \text{(}\href{#eq-ville-finite}{\text{Equation~40}}\text{, divided by } c \text{)}
> \end{aligned}
> \tag{41}$$
>
> The right side is the same [for every](https://morrison-lab.github.io/mcs/chapters/predicates-quantifiers.html#def-universal-quantifier) $n$, so the [infinite sum](https://morrison-lab.github.io/mds/algebra-polynomials.html#def-infinite-sum) is at most $M_{0} / c$ too:
>
> $$\begin{aligned}
> \Pr(B)
> &= \sum_{i= 1}^{\infty} \Pr(A_i)
> && \text{(}\href{probability-basics.html#thm-kolmogorov-axioms}{\text{Theorem: Kolmogorov axioms}}\text{)} \\
> &\le \frac{M_{0}}{c}
> && \text{(}\href{#eq-ville-partial}{\text{Equation~41}}\text{ for every } n \text{)}
> \end{aligned}
> \tag{42}$$

> **NOTE:**
>
> **Example 10 (Checking a fair coin after every flip)**
>
> A friend says that the flips of a coin are [independent](independence.llms.md#def-indpt), and that each flip is heads with [probability](probability-basics.llms.md#def-probability) $0.6$. In fact the flips are independent, but the coin is fair. Let $X_i$ be $1$ if flip $i$ is heads, and $0$ if it is tails.
>
> The friend’s claim gives a probability to the first $i$ flips, and so does a fair coin. Let $M_{i}$ be the [ratio](https://morrison-lab.github.io/mds/algebra-sums.html#def-ratio) of the first probability to the second, with $M_{0} = 1$. Heads multiplies the ratio by $0.6 / 0.5 = 1.2$, and tails multiplies it by $0.4 / 0.5 = 0.8$. The first $i$ flips decide $M_{i}$, which is a product of positive numbers and is at most $1.2^i$. Its [mean](expectation.llms.md#def-expectation) given the earlier flips is the ratio before the flip:
>
> $$\begin{aligned}
> &{{\mathbb{E}\mathopen{}\left[M_{i} \mid X_1, \ldots, X_{i- 1}\right]\mathclose{}}} \\
> &= \tfrac{1}{2} \cdot 1.2 \, M_{i- 1} + \tfrac{1}{2} \cdot 0.8 \, M_{i- 1}
> && \text{(fair coin, independent flips)} \\
> &= M_{i- 1}
> && \text{(add)}
> \end{aligned}
> \tag{43}$$
>
> So the ratio is a [martingale](#def-martingale), and it is never negative.
>
> A person checks the ratio after every flip, and stops to agree with the friend as soon as it is at least $20$. [Theorem 6](#thm-ville) with $c = 20$ says that this mistake has probability at most $\frac{1}{20} = 0.05$, however long the person goes on. [Figure 6](#fig-ville) shows the probability that the person has made the mistake by each flip. It never goes down as the person looks again, but it stays below $0.05$.
>
> > **NOTE:**
> >
> > Show code
> >
> > ``` downlit
> > n_flips <- 1000
> > heads <- 0:n_flips
> > log_up <- log(1.2)
> > log_down <- log(0.8)
> > log_level <- log(20)
> > # Probability of each count of heads, ratio below 20 so far
> > below <- as.numeric(heads == 0)
> > first_reach <- numeric(n_flips)
> > for (flip in seq_len(n_flips)) {
> >   one_less_head <- dplyr::lag(below, default = 0)
> >   below <- (below + one_less_head) / 2
> >   log_ratio <- heads * log_up + (flip - heads) * log_down
> >   is_reached <- log_ratio >= log_level
> >   first_reach[flip] <- sum(below[is_reached])
> >   below[is_reached] <- 0
> > }
> > flip_numbers <- seq_len(n_flips)
> > mistake_so_far <- cumsum(first_reach)
> > mistakes <- tibble::tibble(
> >   flips = flip_numbers,
> >   mistake = mistake_so_far
> > )
> > upper_limit <- 0.05
> > flips_label <- "Number of flips"
> > mistake_label <- "Probability of a mistake so far"
> >
> > mistakes |>
> >   ggplot2::ggplot() +
> >   ggplot2::aes(
> >     x = flips,
> >     y = mistake
> >   ) +
> >   ggplot2::geom_step(color = "#0072B2") +
> >   ggplot2::geom_hline(
> >     yintercept = upper_limit,
> >     linetype = "dashed"
> >   ) +
> >   ggplot2::expand_limits(y = 0) +
> >   ggplot2::labs(
> >     x = flips_label,
> >     y = mistake_label
> >   ) +
> >   ggplot2::theme_minimal()
> > ```
> >
> > [![The probability that the ratio has reached 20, against the number of flips from 1 to 1000. It is 0 for the first 16 flips, rises quickly to 0.035 at flip 200 and more slowly to 0.045 at flip 500, and then stays near 0.046. A dashed horizontal line marks the upper limit 0.05.](martingales_files/figure-html/unnamed-chunk-6-1.png)](martingales_files/figure-html/unnamed-chunk-6-1.png "Figure 6: The probability that the ratio has been at least 20 by each flip of a fair coin. The dashes mark 0.05, the largest value that Theorem 6 allows.")
> >
> > Figure 6: The [probability](probability-basics.llms.md#def-probability) that the [ratio](https://morrison-lab.github.io/mds/algebra-sums.html#def-ratio) has been at least $20$ by each flip of a fair coin. The dashes mark $0.05$, the largest value that [Theorem 6](#thm-ville) allows.

## 5.3 A sum with a random number of terms

> **NOTE:**
>
> **Exercise 6 (The total of all rolls up to the first six)**
>
> Roll a fair die until it shows a six. The rolls are [independent](independence.llms.md#def-indpt). The total counts all the numbers rolled, the six included, and it has a defined [expectation](expectation.llms.md#def-expectation).
>
> What is the [expectation of](expectation.llms.md#def-expectation) the total?

> **NOTE:**
>
> *Solution 6*.
>
> Let $a$ be the [expectation of](expectation.llms.md#def-expectation) the total. The first roll adds $3.5$ on average. With [probability](probability-basics.llms.md#def-probability) $\tfrac{5}{6}$ it is not a six. The rolling then starts again, and the later rolls have the same [expected](expectation.llms.md#def-expectation) total $a$. So they add $\tfrac{5}{6} \cdot a$ on average:
>
> $$a = 3.5 + \frac{5}{6} \cdot a
> \tag{44}$$
>
> Subtract $\tfrac{5}{6} \cdot a$ from both sides, and multiply by $6$:
>
> $$\begin{aligned}
> a
> &= 6 \cdot 3.5
> && \text{(multiply by } 6 \text{)} \\
> &= 21
> && \text{(multiply)}
> \end{aligned}
> \tag{45}$$
>
> The expected total is $21$. The number of rolls is a total in which every roll counts as $1$. With $1$ in place of $3.5$ above, the expected number of rolls is $6 \cdot 1 = 6$. The expected total is the expected number of rolls times the expectation of one roll.

> **NOTE:**
>
> **Theorem 7 (Wald’s identity: the expectation of a randomly stopped sum is the expected number of terms times the expectation of one term)**
>
> Let $X_1, X_2, \ldots$ be a [sequence](https://morrison-lab.github.io/mcs/chapters/functions.html#def-sequence) of [random variables](random-variables.llms.md#def-random-variable), where the first $n$ of them are [independent and identically distributed](independence.llms.md#def-iid) [for every](https://morrison-lab.github.io/mcs/chapters/predicates-quantifiers.html#def-universal-quantifier) $n$. They are all [discrete](random-variables.llms.md#def-discrete-rv), or they all have a [density](random-variables.llms.md#def-pdf) $\mathbb{f}$. Their [expectation](expectation.llms.md#def-expectation) is $\mu$. Let $T$ be a [stopping time](#def-stopping-time) for them with an expectation ${\mathbb{E}\mathopen{}\left[T\right]\mathclose{}}$ less than infinity. Let $S_T \stackrel{\text{def}}{=}X_1 + \cdots + X_T$ be the [sum](https://morrison-lab.github.io/mds/algebra-sums.html#def-summation) of the variables up to the time $T$, which is $0$ when $T = 0$. Its [expectation](expectation.llms.md#def-expectation) ${\mathbb{E}\mathopen{}\left[S_T\right]\mathclose{}}$ is ${\mathbb{E}\mathopen{}\left[T\right]\mathclose{}}$ times $\mu$ [\[9\]](#ref-wikipedia_walds_equation):
>
> $${\mathbb{E}\mathopen{}\left[S_T\right]\mathclose{}} = {\mathbb{E}\mathopen{}\left[T\right]\mathclose{}} \cdot\mu
> \tag{46}$$

> **NOTE:**
>
> *Proof*. The [expectation](expectation.llms.md#def-expectation) ${\mathbb{E}\mathopen{}\left[T\right]\mathclose{}}$ is less than infinity, so $T$ is less than infinity with [probability](probability-basics.llms.md#def-probability) $1$. The other [outcomes](probability-basics.llms.md#def-experiment-outcome) have probability $0$ and add nothing to any expectation below. The [sum](https://morrison-lab.github.io/mds/algebra-polynomials.html#def-infinite-sum) $S_T$ has the term $X_i$ [exactly when](https://morrison-lab.github.io/mcs/chapters/propositional-logic.html#def-iff) $T \ge i$:
>
> $$S_T = \sum_{i= 1}^{\infty} {\mathbb{1}\mathopen{}\left(T \ge i\right)\mathclose{}} \cdot X_i
> \tag{47}$$
>
> **The [expectation of](expectation.llms.md#def-expectation) one term.** Let $g$ be a [function](https://morrison-lab.github.io/mcs/chapters/functions.html#def-function) for which $g(X_1)$ has a defined [expectation](expectation.llms.md#def-expectation). The first $i- 1$ variables decide whether $T \ge i$:
>
> $${\mathbb{1}\mathopen{}\left(T \ge i\right)\mathclose{}} = 1 - {\mathbb{1}\mathopen{}\left(T = 0\right)\mathclose{}} - \cdots - {\mathbb{1}\mathopen{}\left(T = i- 1\right)\mathclose{}}
> \tag{48}$$
>
> Let $i\ge 2$. The variable $X_i$ is [independent](independence.llms.md#def-indpt) of the variables before it, so its [conditional density](joint-conditional.llms.md#def-cond-density) or [conditional PMF](joint-conditional.llms.md#def-cond-pmf) given them is its own [density](random-variables.llms.md#def-pdf) or [PMF](random-variables.llms.md#def-pmf). The [conditional expectation](conditional-expectation.llms.md#def-cond-expectation-general) of $g(X_i)$ is therefore its own expectation. [Theorem: A function of](conditional-expectation.llms.md#thm-cond-pull-out) $X$ factors out of a conditional expectation given $X$ takes the known factor ${\mathbb{1}\mathopen{}\left(T \ge i\right)\mathclose{}}$ out:
>
> $$\begin{aligned}
> &{{\mathbb{E}\mathopen{}\left[{\mathbb{1}\mathopen{}\left(T \ge i\right)\mathclose{}} \cdot g(X_i) \mid X_1, \ldots, X_{i- 1}\right]\mathclose{}}}
> \\&= {\mathbb{1}\mathopen{}\left(T \ge i\right)\mathclose{}} \cdot{{\mathbb{E}\mathopen{}\left[g(X_i) \mid X_1, \ldots, X_{i- 1}\right]\mathclose{}}}
> && \text{(factor out)}
> \\&= {\mathbb{1}\mathopen{}\left(T \ge i\right)\mathclose{}} \cdot{\mathbb{E}\mathopen{}\left[g(X_1)\right]\mathclose{}}
> && \text{(independent, same distribution)}
> \end{aligned}
> \tag{49}$$
>
> The [absolute value](https://morrison-lab.github.io/mds/algebra-basics.html#def-absolute-value) of ${\mathbb{1}\mathopen{}\left(T \ge i\right)\mathclose{}} \cdot g(X_i)$ is at most $\mathopen{}\left|g(X_i)\right|\mathclose{}$, so its expectation is less than infinity. [Theorem 1](#thm-lie-list) then says that the conditional expectation in [Equation 49](#eq-wald-conditional) has the same expectation as ${\mathbb{1}\mathopen{}\left(T \ge i\right)\mathclose{}} \cdot g(X_i)$:
>
> $${\mathbb{E}\mathopen{}\left[{\mathbb{1}\mathopen{}\left(T \ge i\right)\mathclose{}} \cdot g(X_i)\right]\mathclose{}} = {\Pr\mathopen{}\left(T \ge i\right)\mathclose{}} \cdot{\mathbb{E}\mathopen{}\left[g(X_1)\right]\mathclose{}}
> \tag{50}$$
>
> For $i= 1$, nothing has been seen and ${\mathbb{1}\mathopen{}\left(T \ge 1\right)\mathclose{}}$ is a number, so [Equation 50](#eq-wald-term) holds too.
>
> **The sum of the terms.** Use [Equation 50](#eq-wald-term) with the [absolute value](https://morrison-lab.github.io/mds/algebra-basics.html#def-absolute-value) for $g$. [Theorem: The expectation of a count is the sum of the probabilities that it is at least 1, at least 2, and so on](fubini-tonelli.llms.md#thm-mean-tail-sum) adds up the [probabilities](probability-basics.llms.md#def-probability):
>
> $$\begin{aligned}
> &\sum_{i= 1}^{\infty} {\mathbb{E}\mathopen{}\left[\mathopen{}\left|{\mathbb{1}\mathopen{}\left(T \ge i\right)\mathclose{}} \cdot X_i\right|\mathclose{}\right]\mathclose{}} \\
> &= \sum_{i= 1}^{\infty} {\Pr\mathopen{}\left(T \ge i\right)\mathclose{}} \cdot{\mathbb{E}\mathopen{}\left[\mathopen{}\left|X_1\right|\mathclose{}\right]\mathclose{}}
> && \text{(}\href{#eq-wald-term}{\text{Equation~50}}\text{)} \\
> &= {\mathbb{E}\mathopen{}\left[T\right]\mathclose{}} \cdot{\mathbb{E}\mathopen{}\left[\mathopen{}\left|X_1\right|\mathclose{}\right]\mathclose{}}
> && \text{(add the probabilities)} \\
> &< \infty
> && \text{(both are less than infinity)}
> \end{aligned}
> \tag{51}$$
>
> So [Theorem: The expectation of an infinite sum is the sum of the expectations when the expected absolute values have a finite sum](fubini-tonelli.llms.md#thm-expectation-infinite-sum) exchanges the expectation and the sum in [Equation 47](#eq-wald-sum). Use [Equation 50](#eq-wald-term) again, now with $g(X_i) = X_i$:
>
> $$\begin{aligned}
> {\mathbb{E}\mathopen{}\left[S_T\right]\mathclose{}}
> &= \sum_{i= 1}^{\infty} {\mathbb{E}\mathopen{}\left[{\mathbb{1}\mathopen{}\left(T \ge i\right)\mathclose{}} \cdot X_i\right]\mathclose{}}
> && \text{(exchange)} \\
> &= \sum_{i= 1}^{\infty} {\Pr\mathopen{}\left(T \ge i\right)\mathclose{}} \cdot\mu
> && \text{(}\href{#eq-wald-term}{\text{Equation~50}}\text{)} \\
> &= {\mathbb{E}\mathopen{}\left[T\right]\mathclose{}} \cdot\mu
> && \text{(add the probabilities)}
> \end{aligned}
> \tag{52}$$

> **NOTE:**
>
> **Example 11 (The roll of the first six is a stopping time, and the roll before it is not)**
>
> In [Exercise 6](#exr-rolls-until-six), let $T$ be the number of the roll that shows the first six. The rolls up to now decide whether to stop now, so $T$ is a [stopping time](#def-stopping-time). [Solution 6](#sol-rolls-until-six) found that ${\mathbb{E}\mathopen{}\left[T\right]\mathclose{}} = 6$. [Theorem 7](#thm-wald) gives the [expectation of](expectation.llms.md#def-expectation) the total $S_T$ again:
>
> $$\begin{aligned}
> {\mathbb{E}\mathopen{}\left[S_T\right]\mathclose{}}
> &= {\mathbb{E}\mathopen{}\left[T\right]\mathclose{}} \cdot 3.5
> && \text{(}\href{#thm-wald}{\text{Theorem~7}}\text{)} \\
> &= 21
> && \text{(multiply)}
> \end{aligned}
> \tag{53}$$
>
> Now leave the six out, and add only the $T - 1$ rolls before it. Their total is $S_T - 6$, with the [expectation](expectation.llms.md#def-expectation) $21 - 6 = 15$. The [expected](expectation.llms.md#def-expectation) number of these rolls is $6 - 1 = 5$, and $5 \cdot 3.5$ is $17.5$, not $15$. [Theorem 7](#thm-wald) does not apply, because $T - 1$ is not a stopping time: only the next roll shows that it is time to stop. None of the rolls before the first six is a six, so each of them has the expectation $3$ and not $3.5$.

> **NOTE:**
>
> *Remark 2* (Wald’s identity extends optional stopping for sums of independent variables with one distribution).
>
> Let $S_n$ be the [sum](https://morrison-lab.github.io/mds/algebra-sums.html#def-summation) of the first $n$ variables in [Theorem 7](#thm-wald), with $S_0 = 0$. Each variable is [independent](independence.llms.md#def-indpt) of the ones before it. Given those earlier variables, the variable minus $\mu$ therefore still has the [expectation](expectation.llms.md#def-expectation) $0$. So the sums $S_n - n \cdot\mu$ are a [martingale](#def-martingale) that starts at $0$.
>
> [Theorem 5](#thm-optional-stopping) says that this martingale has the expectation $0$ at each [stopping time](#def-stopping-time) that is never larger than some number. [Theorem 7](#thm-wald) says the same about this martingale for each stopping time whose expectation is less than infinity. Other martingales can have another expectation at such a time. In [Example 9](#exm-unbounded-stopping) the stakes double without end, and the expectation goes from $0$ to $1$.

> **NOTE:**
>
> **Theorem 8 (The expected number of terms until a sum reaches a level is close to the level over the expectation of one term when no term is large compared with the level)**
>
> Let $X_1, X_2, \ldots$ be [random variables](random-variables.llms.md#def-random-variable) as in [Theorem 7](#thm-wald). Let each variable have a positive [expectation](expectation.llms.md#def-expectation) $\mu$, and let $b$ be a number that none of their values exceeds. Let $S_n \stackrel{\text{def}}{=}X_1 + \cdots + X_n$ be the [sum](https://morrison-lab.github.io/mds/algebra-sums.html#def-summation) of the first $n$ variables. Let $a$ be a positive number. Let $T$ be the number of variables in the first sum that is at least $a$, or $\infty$ if no sum is that large. Then $T$ is less than infinity with [probability](probability-basics.llms.md#def-probability) $1$. Its [expectation](expectation.llms.md#def-expectation) ${\mathbb{E}\mathopen{}\left[T\right]\mathclose{}}$ is at least $a / \mu$ and at most $(a + b) / \mu$:
>
> $${\mathbb{E}\mathopen{}\left[T\right]\mathclose{}} \in \mathopen{}\left[\frac{a}{\mu},\; \frac{a + b}{\mu}\right]\mathclose{}
> \tag{54}$$

> **NOTE:**
>
> *Proof*. **Stopping at time** $n$ at the latest. Let $n$ be a [positive integer](https://morrison-lab.github.io/mcs/chapters/sets.html#def-positive-integer), and let $T_n$ be the smaller of $T$ and $n$. The variables up to a time decide whether $T_n$ is that time, so $T_n$ is a [stopping time](#def-stopping-time). Its values are at most $n$, so [Theorem 7](#thm-wald) applies to it.
>
> The [sum](https://morrison-lab.github.io/mds/algebra-sums.html#def-summation) $S_{T_n}$ is at most $a + b$:
>
> - If $T \le n$, the sum was less than $a$ before the last variable was added, and this variable is at most $b$.
> - If $T > n$, the sum is still less than $a$, and $b$ is positive because $\mu$ is.
>
> [Theorem: The expectation of a random variable is at most the expectation of any variable that is never smaller](expectation.llms.md#thm-expectation-monotone) says that the [expectation of](expectation.llms.md#def-expectation) $S_{T_n}$ is at most $a + b$ too:
>
> $$\begin{aligned}
> {\mathbb{E}\mathopen{}\left[T_n\right]\mathclose{}} \cdot\mu
> &= {\mathbb{E}\mathopen{}\left[S_{T_n}\right]\mathclose{}}
> && \text{(}\href{#thm-wald}{\text{Theorem~7}}\text{)} \\
> &\le a + b
> && \text{(} S_{T_n} \text{ is at most } a + b \text{)}
> \end{aligned}
> \tag{55}$$
>
> **The larger end.** For $i$ from $1$ to $n$, $T_n \ge i$ [exactly when](https://morrison-lab.github.io/mcs/chapters/propositional-logic.html#def-iff) $T \ge i$. $T_n$ is never more than $n$, so the [probabilities](probability-basics.llms.md#def-probability) that it is at least $n + 1$, $n + 2$, and so on are $0$. [Theorem: The expectation of a count is the sum of the probabilities that it is at least 1, at least 2, and so on](fubini-tonelli.llms.md#thm-mean-tail-sum) adds up the others:
>
> $$\begin{aligned}
> \sum_{i= 1}^{n} {\Pr\mathopen{}\left(T \ge i\right)\mathclose{}}
> &= {\mathbb{E}\mathopen{}\left[T_n\right]\mathclose{}}
> && \text{(add the probabilities)} \\
> &\le \frac{a + b}{\mu}
> && \text{(}\href{#eq-time-to-level-stopped}{\text{Equation~55}}\text{)}
> \end{aligned}
> \tag{56}$$
>
> Each of the $n$ probabilities is at least ${\Pr\mathopen{}\left(T = \infty\right)\mathclose{}}$:
>
> $$n \cdot{\Pr\mathopen{}\left(T = \infty\right)\mathclose{}} \le \frac{a + b}{\mu}
> \tag{57}$$
>
> The right side is the same [for every](https://morrison-lab.github.io/mcs/chapters/predicates-quantifiers.html#def-universal-quantifier) $n$, so ${\Pr\mathopen{}\left(T = \infty\right)\mathclose{}}$ is $0$. The [infinite sum](https://morrison-lab.github.io/mds/algebra-polynomials.html#def-infinite-sum) of the probabilities ${\Pr\mathopen{}\left(T \ge i\right)\mathclose{}}$ is at most $(a + b) / \mu$ as well. [Theorem: The expectation of a count is the sum of the probabilities that it is at least 1, at least 2, and so on](fubini-tonelli.llms.md#thm-mean-tail-sum) says that this infinite sum is ${\mathbb{E}\mathopen{}\left[T\right]\mathclose{}}$.
>
> **The smaller end.** The first $i$ variables decide whether $T = i$, so $T$ is a [stopping time](#def-stopping-time). ${\mathbb{E}\mathopen{}\left[T\right]\mathclose{}}$ is less than infinity, so [Theorem 7](#thm-wald) applies to $T$ itself. The sum $S_T$ is at least $a$ with probability $1$, and [Theorem: The expectation of a random variable is at most the expectation of any variable that is never smaller](expectation.llms.md#thm-expectation-monotone) says that its [expectation](expectation.llms.md#def-expectation) is too:
>
> $$\begin{aligned}
> {\mathbb{E}\mathopen{}\left[T\right]\mathclose{}} \cdot\mu
> &= {\mathbb{E}\mathopen{}\left[S_T\right]\mathclose{}}
> && \text{(}\href{#thm-wald}{\text{Theorem~7}}\text{)} \\
> &\ge a
> && \text{(} S_T \text{ is at least } a \text{)}
> \end{aligned}
> \tag{58}$$
>
> So ${\mathbb{E}\mathopen{}\left[T\right]\mathclose{}}$ is at least $a / \mu$.

> **NOTE:**
>
> **Example 12 (The expected number of flips until the data favor the true coin by a factor of 20)**
>
> In [Example 10](#exm-ville) a friend said that a coin shows heads with [probability](probability-basics.llms.md#def-probability) $0.6$. Now let the friend be right. The flips are [independent](independence.llms.md#def-indpt). A person again compares the friend’s claim with a fair coin after every flip, and stops when the friend’s claim gives the flips a probability at least $20$ times as large. Let $T$ be the number of flips at which the person stops.
>
> Each flip multiplies this [ratio](https://morrison-lab.github.io/mds/algebra-sums.html#def-ratio) by $1.2$ for heads and by $0.8$ for tails. So it adds $\log(1.2) \approx 0.182$ or $\log(0.8) \approx -0.223$ to the [natural logarithm](https://morrison-lab.github.io/mds/algebra-exponentials.html#def-natural-log) of the ratio. The [expectation of](expectation.llms.md#def-expectation) the number added is positive:
>
> $$\begin{aligned}
> \mu
> &= 0.6 \cdot\log(1.2) + 0.4 \cdot\log(0.8)
> && \text{(two outcomes)} \\
> &\approx 0.0201
> && \text{(calculate)}
> \end{aligned}
> \tag{59}$$
>
> The level is $a = \log(20) \approx 3.00$, and the largest number added is $b = \log(1.2)$. [Theorem 8](#thm-time-to-level) gives an [interval](https://morrison-lab.github.io/mcs/chapters/subsets.html#def-interval) for the [expected](expectation.llms.md#def-expectation) number of flips ${\mathbb{E}\mathopen{}\left[T\right]\mathclose{}}$:
>
> $${\mathbb{E}\mathopen{}\left[T\right]\mathclose{}} \in \mathopen{}\left[\frac{\log(20)}{\mu},\; \frac{\log(20) + \log(1.2)}{\mu}\right]\mathclose{}
> \tag{60}$$
>
> Its two ends are about $148.8$ and $157.8$, which are close together.
>
> [Figure 7](#fig-time-to-level) shows the probability that the person needs at least a given number of flips. [Theorem: The expectation of a count is the sum of the probabilities that it is at least 1, at least 2, and so on](fubini-tonelli.llms.md#thm-mean-tail-sum) says that all these probabilities add up to ${\mathbb{E}\mathopen{}\left[T\right]\mathclose{}}$, which is about $152.9$. The person often stops much earlier, and sometimes much later: the probability of more than $300$ flips is about $0.10$.
>
> > **NOTE:**
> >
> > Show code
> >
> > ``` downlit
> > most_flips <- 3000
> > heads <- 0:most_flips
> > log_up <- log(1.2)
> > log_down <- log(0.8)
> > log_level <- log(20)
> > # Probability of each count of heads, ratio below 20 so far
> > below <- as.numeric(heads == 0)
> > still_below <- numeric(most_flips)
> > for (flip in seq_len(most_flips)) {
> >   still_below[flip] <- sum(below)
> >   one_less_head <- dplyr::lag(below, default = 0)
> >   below <- 0.4 * below + 0.6 * one_less_head
> >   log_ratio <- heads * log_up + (flip - heads) * log_down
> >   is_reached <- log_ratio >= log_level
> >   below[is_reached] <- 0
> > }
> > flip_numbers <- seq_len(most_flips)
> > flips_needed <- tibble::tibble(
> >   flips = flip_numbers,
> >   at_least = still_below
> > )
> > expected_flips <- sum(still_below)
> > flips_label <- "Number of flips"
> > tail_label <- "Probability of needing at least this many"
> >
> > flips_needed |>
> >   dplyr::filter(flips <= 600) |>
> >   ggplot2::ggplot() +
> >   ggplot2::aes(
> >     x = flips,
> >     y = at_least
> >   ) +
> >   ggplot2::geom_step(color = "#0072B2") +
> >   ggplot2::geom_vline(
> >     xintercept = expected_flips,
> >     linetype = "dashed"
> >   ) +
> >   ggplot2::labs(
> >     x = flips_label,
> >     y = tail_label
> >   ) +
> >   ggplot2::theme_minimal()
> > ```
> >
> > [![A falling curve of the probability that at least a given number of flips is needed, for 1 to 600 flips. It stays at 1 for the first 17 flips, falls to about one half near flip 117, and is close to 0 at flip 600. A dashed vertical line marks the expected number of flips, about 153.](martingales_files/figure-html/unnamed-chunk-8-1.png)](martingales_files/figure-html/unnamed-chunk-8-1.png "Figure 7: The probability that at least a given number of flips is needed. The dashes mark the expected number of flips.")
> >
> > Figure 7: The [probability](probability-basics.llms.md#def-probability) that at least a given number of flips is needed. The dashes mark the [expected](expectation.llms.md#def-expectation) number of flips.

# 6 Further reading

- Section 35 of Billingsley [\[3\]](#ref-billingsley1995probability) defines [martingales](#def-martingale), and proves much more about them.

# Definitions on this page

- [Definition 1 (Martingale)](#def-martingale)
- [Definition 2 (Doob martingale)](#def-doob-martingale)
- [Definition 3 (Stopping time)](#def-stopping-time)

# References

\[1\]

Wikipedia contributors, “Martingale (probability theory) — Wikipedia, the free encyclopedia.” 2027. Available: <https://en.wikipedia.org/wiki/Martingale_(probability_theory)>

\[2\]

Wiktionary contributors, “Martingale — Wiktionary, the free dictionary.” 2027. Available: <https://en.wiktionary.org/wiki/martingale>

\[3\]

P. Billingsley, *Probability and measure*, 3rd ed. in Wiley series in probability and mathematical statistics. New York: Wiley, 1995.

\[4\]

Wikipedia contributors, “Doob martingale — Wikipedia, the free encyclopedia.” 2027. Available: <https://en.wikipedia.org/wiki/Doob_martingale>

\[5\]

Wikipedia contributors, “Stopping time — Wikipedia, the free encyclopedia.” 2027. Available: <https://en.wikipedia.org/wiki/Stopping_time>

\[6\]

Wiktionary contributors, “Stopping time — Wiktionary, the free dictionary.” 2027. Available: <https://en.wiktionary.org/wiki/stopping_time>

\[7\]

Wikipedia contributors, “Optional stopping theorem — Wikipedia, the free encyclopedia.” 2027. Available: <https://en.wikipedia.org/wiki/Optional_stopping_theorem>

\[8\]

Wikipedia contributors, “Ville’s inequality — Wikipedia, the free encyclopedia.” 2027. Available: <https://en.wikipedia.org/wiki/Ville%27s_inequality>

\[9\]

Wikipedia contributors, “Wald’s equation — Wikipedia, the free encyclopedia.” 2027. Available: <https://en.wikipedia.org/wiki/Wald%27s_equation>

Back to top
