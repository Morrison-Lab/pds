# Surprisal and entropy

Code

- [Show All Code](javascript:void(0))

- [Hide All Code](javascript:void(0))

- 

  ------------------------------------------------------------------------

- [View Source](javascript:void(0))

Published

Last modified: 2027-01-01 10:23:19 (PST)

# 1 Surprisal

> **NOTE:**
>
> **Definition 1 (Surprisal (**self-information**, **information content**, **Shannon information content**))**
>
> The **surprisal** of a possible value $x$ of a [discrete random variable](random-variables.llms.md#def-discrete-rv) $X$ with $\mathbb{P}(X=x) > 0$ is
>
> $${\mathbb{s}\mathopen{}\left(x\right)\mathclose{}} \stackrel{\text{def}}{=}-\log \mathbb{P}(X=x). \tag{1}$$
>
> The surprisal is also called the **self-information** [\[1, p. 73\]](#ref-goodfellow2016deep) or the **information content** [\[2, p. 49\]](#ref-bishop2006prml) of $x$. With base-2 [logarithms](https://morrison-lab.github.io/mds/algebra-exponentials.html#def-logarithm), it is also called the **Shannon information content** of $x$ [\[3, Sec. 2.4\]](#ref-mackay2003information). Evaluating ${\mathbb{s}\mathopen{}\left(\cdot\right)\mathclose{}}$ at the [random variable](random-variables.llms.md#def-random-variable) $X$ itself gives the random variable ${\mathbb{s}\mathopen{}\left(X\right)\mathclose{}}$, whose value is ${\mathbb{s}\mathopen{}\left(x\right)\mathclose{}}$ when $X = x$. The notation leaves the [probability mass function](random-variables.llms.md#def-pmf) of $X$ implicit.

> **NOTE:**
>
> **Example 1 (Surprisal of the values of a biased coin flip)**
>
> Let $X$ be $1$ if one flip of a coin lands heads and $0$ if it lands tails, with $\mathbb{P}(X=1) = \tfrac{1}{4}$ and $\mathbb{P}(X=0) = \tfrac{3}{4}$. Using [logarithms](https://morrison-lab.github.io/mds/algebra-exponentials.html#def-logarithm) to [base](https://morrison-lab.github.io/mds/algebra-basics.html#def-power-base) 2, so that [surprisal](#def-surprisal) is measured in [bits](https://morrison-lab.github.io/itds/entropy.html#def-bit), the surprisal of the value $1$ (heads) is ${\mathbb{s}\mathopen{}\left(1\right)\mathclose{}} = -\log_2 \tfrac{1}{4} = 2$ bits, and the surprisal of the value $0$ (tails) is ${\mathbb{s}\mathopen{}\left(0\right)\mathclose{}} = -\log_2 \tfrac{3}{4} = \log_2 \tfrac{4}{3} \approx 0.415$ bits. For a fair coin, each value of $X$ has surprisal $-\log_2 \tfrac{1}{2} = 1$ bit.

> **NOTE:**
>
> *Remark 1* (The base of the logarithm sets the unit of surprisal). With the [natural logarithm](https://morrison-lab.github.io/mds/algebra-exponentials.html#def-natural-log), the [surprisal](#def-surprisal) is measured in [nats](https://morrison-lab.github.io/itds/entropy.html#def-nat). With [base](https://morrison-lab.github.io/mds/algebra-exponentials.html#def-logarithm) 2, it is measured in [bits](https://morrison-lab.github.io/itds/entropy.html#def-bit).

> **NOTE:**
>
> **Corollary 1 (The surprisal of a discrete value with positive probability is nonnegative)**
>
> Let $X$ be a [discrete random variable](random-variables.llms.md#def-discrete-rv), and let $x$ be a value of $X$ with positive [probability](probability-basics.llms.md#def-probability), $\mathbb{P}(X=x) > 0$. Then, by [Definition 1](#def-surprisal), the [surprisal](#def-surprisal) of $x$ is nonnegative:
>
> $${\mathbb{s}\mathopen{}\left(x\right)\mathclose{}} \ge 0. \tag{2}$$
>
> Equality holds [exactly when](https://morrison-lab.github.io/mcs/chapters/propositional-logic.html#def-iff) $\mathbb{P}(X=x) = 1$.

> **NOTE:**
>
> *Proof*. By [Definition 1](#def-surprisal), and since a [probability](probability-basics.llms.md#def-probability) is at most $1$:
>
> $$\begin{aligned}
> {\mathbb{s}\mathopen{}\left(x\right)\mathclose{}}
> &= -\log \mathbb{P}(X=x)
> && \text{(definition of the surprisal)} \\
> &\ge -\log 1
> && \text{(} \mathbb{P}(X=x) \le 1 \text{, and } -\log \text{ is decreasing)} \\
> &= 0
> && \text{(} \log 1 = 0 \text{)}
> \end{aligned}
> \tag{3}$$
>
> Since $-\log$ is [strictly](https://morrison-lab.github.io/mds/algebra-basics.html#def-strict-inequality) decreasing, the middle [inequality](https://morrison-lab.github.io/mcs/chapters/divisibility.html#def-inequality) is an equality [exactly when](https://morrison-lab.github.io/mcs/chapters/propositional-logic.html#def-iff) $\mathbb{P}(X=x) = 1$.

> **NOTE:**
>
> **Example 2 (The surprisal of each value of a biased coin flip is nonnegative)**
>
> For the biased coin flip of [Example 1](#exm-surprisal-coin), the [surprisal](#def-surprisal) of heads is ${\mathbb{s}\mathopen{}\left(1\right)\mathclose{}} = 2$ [bits](https://morrison-lab.github.io/itds/entropy.html#def-bit) and the surprisal of tails is ${\mathbb{s}\mathopen{}\left(0\right)\mathclose{}} = \log_2 \tfrac{4}{3} \approx 0.415$ bits. Both are nonnegative, as [Corollary 1](#cor-surprisal-discrete-nonnegative) requires, and both are positive, because neither value has [probability](probability-basics.llms.md#def-probability) $1$. If the coin instead always lands heads, then $\mathbb{P}(X=1) = 1$, and the surprisal of heads is ${\mathbb{s}\mathopen{}\left(1\right)\mathclose{}} = -\log_2 1 = 0$ bits, the case of equality.

> **NOTE:**
>
> *Remark 2* (Rarer values are more surprising). A possible value $x$ with [probability](probability-basics.llms.md#def-probability) $\mathbb{P}(X=x) = 1$ has [surprisal](#def-surprisal) $0$, and the surprisal grows without [bound](https://morrison-lab.github.io/mcs/chapters/subsets.html#def-bound) as $\mathbb{P}(X=x) \to 0$.

> **NOTE:**
>
> **Definition 2 (Surprisal of a value of a continuous random variable)**
>
> The **surprisal** of a possible value $x$ of a [continuous random variable](random-variables.llms.md#def-continuous-rv) $X$ with [probability density function](random-variables.llms.md#def-pdf) $\mathbb{p}(X=x)$ and $\mathbb{p}(X=x) > 0$ is
>
> $${\mathbb{s}\mathopen{}\left(x\right)\mathclose{}} \stackrel{\text{def}}{=}-\log \mathbb{p}(X=x).$$
>
> This extends the [surprisal](#def-surprisal) of a value of a [discrete random variable](random-variables.llms.md#def-discrete-rv), with the [density](random-variables.llms.md#def-pdf) in place of the [probability](probability-basics.llms.md#def-probability).

> **NOTE:**
>
> **Example 3 (Surprisal of a value of a uniform random variable)** Let $X$ be [uniformly distributed](random-variables.llms.md#def-uniform) on the [interval](https://morrison-lab.github.io/mcs/chapters/subsets.html#def-interval) from $0$ to $a > 0$, so that its [density](random-variables.llms.md#def-pdf) is $\mathbb{p}(X=x) = 1/a$ for $x \in (0, a)$. Every value in the interval has [surprisal](#def-surprisal-continuous)
>
> $${\mathbb{s}\mathopen{}\left(x\right)\mathclose{}} = -\log \tfrac{1}{a} = \log a.$$
>
> With $a = \tfrac{1}{2}$ and [logarithms to base](https://morrison-lab.github.io/mds/algebra-exponentials.html#def-logarithm) 2, the surprisal of every value is $\log_2 \tfrac{1}{2} = -1$ [bit](https://morrison-lab.github.io/itds/entropy.html#def-bit). A density value can exceed $1$, so unlike the surprisal of a [discrete](random-variables.llms.md#def-discrete-rv) value, it can be negative.

# 2 Entropy

> **NOTE:**
>
> **Definition 3 (Entropy (differential entropy, for continuous random variables))** The **entropy** of a [discrete](random-variables.llms.md#def-discrete-rv) or [continuous random variable](random-variables.llms.md#def-continuous-rv) $X$ is the [expectation of](expectation.llms.md#def-expectation) its [surprisal](#def-surprisal) ([discrete](random-variables.llms.md#def-discrete-rv) or [continuous](#def-surprisal-continuous)) [\[4\]](#ref-wikipedia_entropy_information_theory), [\[5, Sec. 8.1\]](#ref-cover2006elements), when that [expectation](expectation.llms.md#def-expectation) is defined:
>
> $${\mathbb{H}\mathopen{}\left(X\right)\mathclose{}} \stackrel{\text{def}}{=}{\mathbb{E}\mathopen{}\left[{\mathbb{s}\mathopen{}\left(X\right)\mathclose{}}\right]\mathclose{}}. \tag{4}$$
>
> For a [continuous random variable](random-variables.llms.md#def-continuous-rv), the entropy is also called the **differential entropy**.

> **NOTE:**
>
> **Theorem 1 (Entropy of a discrete random variable)**
>
> Let $X$ be a [discrete random variable](random-variables.llms.md#def-discrete-rv) with [probability mass function](random-variables.llms.md#def-pmf) $\mathbb{P}(X=x)$. Then
>
> $${\mathbb{H}\mathopen{}\left(X\right)\mathclose{}} = -\sum_{x \in \mathcal{R}(X)} \mathbb{P}(X=x) \log \mathbb{P}(X=x).$$
>
> A term with $\mathbb{P}(X=x) = 0$ is taken to be $0$, because $p \log p \to 0$ as $p \to 0$.

> **NOTE:**
>
> *Proof*. Let $g(x) \stackrel{\text{def}}{=}{\mathbb{s}\mathopen{}\left(x\right)\mathclose{}} = -\log \mathbb{P}(X=x)$, which is a [real number](https://morrison-lab.github.io/mcs/chapters/sets.html#def-real-numbers) for each value $x$ with $\mathbb{P}(X=x) > 0$. Then [LOTUS](expectation.llms.md#thm-lotus) gives
>
> $$\begin{aligned}
> {\mathbb{H}\mathopen{}\left(X\right)\mathclose{}}
> &= {\mathbb{E}\mathopen{}\left[{\mathbb{s}\mathopen{}\left(X\right)\mathclose{}}\right]\mathclose{}} && \text{(definition of entropy)} \\
> &= {\mathbb{E}\mathopen{}\left[g(X)\right]\mathclose{}} && \text{(definition of } g \text{)} \\
> &= \sum_{x \in \mathcal{R}(X)} g(x) \cdot\mathbb{P}(X=x) && \text{(LOTUS)} \\
> &= -\sum_{x \in \mathcal{R}(X)} \mathbb{P}(X=x) \log \mathbb{P}(X=x). && \text{(definition of } g \text{)}
> \end{aligned}
> \tag{5}$$

> **NOTE:**
>
> **Theorem 2 (Entropy of a continuous random variable)**
>
> Let $X$ be a [continuous random variable](random-variables.llms.md#def-continuous-rv) with [probability density function](random-variables.llms.md#def-pdf) $\mathbb{p}(X=x)$. Then the [entropy](#def-entropy) of $X$ is minus the [integral](https://morrison-lab.github.io/mds/measures-integrals.html#def-integral) of $\mathbb{p}(X=x)$ multiplied by its [logarithm](https://morrison-lab.github.io/mds/algebra-exponentials.html#def-logarithm):
>
> $${\mathbb{H}\mathopen{}\left(X\right)\mathclose{}} = -\int_{x \in \mathcal{R}(X)} \mathbb{p}(X=x) \log \mathbb{p}(X=x) \, dx
> \tag{6}$$
>
> The [integrand](https://morrison-lab.github.io/mds/calculus-integration.html#def-integrand) is taken to be $0$ where $\mathbb{p}(X=x) = 0$, because $p \log p \to 0$ as $p \to 0$.

> **NOTE:**
>
> *Proof*. Let $g(x) \stackrel{\text{def}}{=}{\mathbb{s}\mathopen{}\left(x\right)\mathclose{}} = -\log \mathbb{p}(X=x)$. Then [LOTUS](expectation.llms.md#thm-lotus) gives
>
> $$\begin{aligned}
> {\mathbb{H}\mathopen{}\left(X\right)\mathclose{}}
> &= {\mathbb{E}\mathopen{}\left[{\mathbb{s}\mathopen{}\left(X\right)\mathclose{}}\right]\mathclose{}} && \text{(definition of entropy)} \\
> &= {\mathbb{E}\mathopen{}\left[g(X)\right]\mathclose{}} && \text{(definition of } g \text{)} \\
> &= \int_{x \in \mathcal{R}(X)} g(x) \cdot\mathbb{p}(X=x) \, dx && \text{(LOTUS)} \\
> &= -\int_{x \in \mathcal{R}(X)} \mathbb{p}(X=x) \log \mathbb{p}(X=x) \, dx && \text{(definition of } g \text{)}
> \end{aligned}
> \tag{7}$$

> **NOTE:**
>
> **Example 4 (Entropy of a uniform random variable)**
>
> Let $X$ be [uniformly distributed](random-variables.llms.md#def-uniform) on the [interval](https://morrison-lab.github.io/mcs/chapters/subsets.html#def-interval) from $0$ to $a > 0$, as in [Example 3](#exm-surprisal-uniform). By [Theorem 2](#thm-entropy-continuous),
>
> $$\begin{aligned}
> {\mathbb{H}\mathopen{}\left(X\right)\mathclose{}}
> &= -\int_0^a \tfrac{1}{a} \log \tfrac{1}{a} \, dx \\
> &= \log a
> \end{aligned}
> \tag{8}$$
>
> Every value has the same [surprisal](#def-surprisal-continuous) $\log a$, so its [expectation](expectation.llms.md#def-expectation) is also $\log a$. With $a = \tfrac{1}{2}$ and [logarithms to base](https://morrison-lab.github.io/mds/algebra-exponentials.html#def-logarithm) 2, the [entropy](#def-entropy) is $-1$ [bit](https://morrison-lab.github.io/itds/entropy.html#def-bit). The entropy of a [continuous random variable](random-variables.llms.md#def-continuous-rv) can be negative [\[5\]](#ref-cover2006elements), Example 8.1.1.

> **NOTE:**
>
> *Remark 3* (The base of the logarithm is a unit). With the [natural logarithm](https://morrison-lab.github.io/mds/algebra-exponentials.html#def-natural-log), [entropy](#def-entropy) is measured in [*nats*](https://morrison-lab.github.io/itds/entropy.html#def-nat). With [base](https://morrison-lab.github.io/mds/algebra-exponentials.html#def-logarithm) 2, it is measured in [*bits*](https://morrison-lab.github.io/itds/entropy.html#def-bit). Changing the base multiplies every entropy by the same positive constant. It does not change which [distribution](random-variables.llms.md#def-distribution) has the larger entropy.

> **NOTE:**
>
> **Example 5 (Entropy of a coin flip)** Flip a coin once, and let $X$ be $1$ if it lands heads and $0$ if it lands tails, with $\mathbb{P}(X=1) = \pi$ and $\mathbb{P}(X=0) = 1 - \pi$ ([Bernoulli distribution](random-variables.llms.md#def-bernoulli)). By [Theorem 1](#thm-entropy-discrete), using [logarithms to base](https://morrison-lab.github.io/mds/algebra-exponentials.html#def-logarithm) 2,
>
> $$H(X) = -\pi\log_2 \pi- (1 - \pi) \log_2 (1 - \pi). \tag{9}$$
>
> [Figure 1](#fig-entropy-coin) plots [Equation 9](#eq-entropy-coin) against $\pi$.
>
> Show code
>
> ``` downlit
> # entropy in bits on a grid of heads probabilities; 0 log 0 is 0 at the ends
> heads_probabilities <- seq(0, 1, by = 0.005)
>
> coin_entropy <-
>   tibble::tibble(probability = heads_probabilities) |>
>   dplyr::mutate(
>     tails = 1 - probability,
>     heads_log = log2(probability),
>     tails_log = log2(tails),
>     heads_term = probability * heads_log,
>     tails_term = tails * tails_log,
>     heads_term = tidyr::replace_na(heads_term, 0),
>     tails_term = tidyr::replace_na(tails_term, 0),
>     entropy = -heads_term - tails_term
>   ) |>
>   dplyr::select(
>     `probability of heads` = probability,
>     `entropy (bits)` = entropy
>   )
>
> coin_entropy_plot <-
>   coin_entropy |>
>   ggplot2::ggplot() +
>   ggplot2::aes(x = `probability of heads`, y = `entropy (bits)`) +
>   ggplot2::geom_line()
>
> coin_entropy_plot
> ```
>
> > **NOTE:**
> >
> > [![A curve that rises from 0 at probability 0 to a peak of 1 bit at probability 0.5, then falls back to 0 at probability 1, symmetric about 0.5. ](entropy_files/figure-html/fig-entropy-coin-1.png)](entropy_files/figure-html/fig-entropy-coin-1.png "Figure 1: Entropy of a coin flip, in bits, against the probability of heads")
> >
> > Figure 1: Entropy of a coin flip, in bits, against the probability of heads
>
> For a fair coin, $\pi= 1/2$, and
>
> $$\begin{aligned}
> H(X)
> &= -\tfrac{1}{2} \log_2 \tfrac{1}{2} - \tfrac{1}{2} \log_2 \tfrac{1}{2} \\
> &= \tfrac{1}{2} + \tfrac{1}{2} \\
> &= 1 \text{ bit}.
> \end{aligned}$$
>
> For a coin that always lands heads, $\pi= 1$, and
>
> $$\begin{aligned}
> H(X) &= -1 \cdot \log_2 1 - 0 \\
> &= 0.
> \end{aligned}$$
>
> The [outcome](probability-basics.llms.md#def-experiment-outcome) is known in advance, so there is no uncertainty. When the [entropy](#def-entropy) is $0$, all of the [probability](probability-basics.llms.md#def-probability) is on one outcome.

> **NOTE:**
>
> **Example 6 (Entropy of the number of cylinders in the Auto data)** The Auto data of the [car model](probability-basics.llms.md#exm-random-experiment) example record each model’s origin: American, European, or Japanese. Choose one of the three origins, pick a car model of that origin [at random](probability-basics.llms.md#def-random-choice), and let $X$ be its number of cylinders. Each [probability](probability-basics.llms.md#def-probability) $\mathbb{P}(X = x)$ is the [fraction](https://morrison-lab.github.io/mds/algebra-sums.html#def-fraction) of the models of that origin with $x$ cylinders. [Theorem 1](#thm-entropy-discrete) gives the [entropy](#def-entropy) of $X$ for each origin. With the [logarithm to base 2](https://morrison-lab.github.io/mds/algebra-exponentials.html#def-logarithm), its unit is the [bit](https://morrison-lab.github.io/itds/entropy.html#def-bit):
>
> ## Python
>
> Show code
>
> ``` python
> import numpy as np
> import pandas as pd
>
> origin_names = {1: "American", 2: "European", 3: "Japanese"}
> auto = pd.read_csv("data/auto.csv")
> auto["origin"] = auto["origin"].map(origin_names)
>
> pmf = (
>     auto.groupby("origin")["cylinders"]
>     .value_counts(normalize=True)
>     .rename("probability")
>     .reset_index()
> )
> pmf["term"] = -pmf["probability"] * np.log2(pmf["probability"])
> entropies = pmf.groupby("origin")["term"].sum()
> entropies.round(2)
> #> origin
> #> American    1.56
> #> European    0.58
> #> Japanese    0.67
> #> Name: term, dtype: float64
> ```
>
> ## R
>
> Show code
>
> ``` downlit
> origin_names <- c("American", "European", "Japanese")
> auto <- readr::read_csv("data/auto.csv", show_col_types = FALSE)
>
> pmf <- auto |>
>   dplyr::mutate(origin = origin_names[origin]) |>
>   dplyr::count(origin, cylinders) |>
>   dplyr::mutate(probability = n / sum(n), .by = origin)
> entropies <- pmf |>
>   dplyr::mutate(term = -probability * log2(probability)) |>
>   dplyr::summarise(entropy = sum(term), .by = origin)
> entropies
> ```
>
> [Figure 2](#fig-entropy-cylinders) shows the three [probability mass functions](random-variables.llms.md#def-pmf).
>
> > **NOTE:**
> >
> > Show code
> >
> > ``` python
> > import matplotlib.pyplot as plt
> >
> > fig, axes = plt.subplots(
> >     1, 3, figsize=(7, 3), sharex=True, sharey=True, layout="constrained"
> > )
> > groups = pmf.groupby("origin")
> > for ax, (origin, group) in zip(axes, groups, strict=True):
> >     bars = ax.bar(
> >         group["cylinders"], group["probability"], color="#0072B2"
> >     )
> >     title = ax.set_title(origin)
> > axes[1].set_xlabel("number of cylinders")
> > axes[0].set_ylabel("probability")
> > plt.show()
> > ```
> >
> > Show code
> >
> > ``` downlit
> > pmf |>
> >   dplyr::rename(`number of cylinders` = cylinders) |>
> >   ggplot2::ggplot() +
> >   ggplot2::aes(x = `number of cylinders`, y = probability) +
> >   ggplot2::geom_col(fill = "#0072B2") +
> >   ggplot2::facet_wrap(ggplot2::vars(origin)) +
> >   ggplot2::theme_minimal()
> > ```
> >
> > ## Python
> >
> > [![Three bar charts of the number of cylinders. The American bars are spread over 4, 6 and 8 cylinders. The European and Japanese bars each have one tall bar at 4 cylinders and short bars elsewhere.](entropy_files/figure-html/entropy-cylinders-py-1.png)](entropy_files/figure-html/entropy-cylinders-py-1.png "Figure 2: Probability mass function of the number of cylinders of a car model picked at random from each origin.")
> >
> > ## R
> >
> > [![Three bar charts of the number of cylinders. The American bars are spread over 4, 6 and 8 cylinders. The European and Japanese bars each have one tall bar at 4 cylinders and short bars elsewhere.](entropy_files/figure-html/entropy-cylinders-r-3.png)](entropy_files/figure-html/entropy-cylinders-r-3.png "Figure 2: Probability mass function of the number of cylinders of a car model picked at random from each origin.")
> >
> > Figure 2: [Probability mass function](random-variables.llms.md#def-pmf) of the number of cylinders of a car model picked [at random](probability-basics.llms.md#def-random-choice) from each origin.
>
> American models have the largest entropy. Their probability is spread over four, six, and eight cylinders. No single guess at the number of cylinders is right for most of them. Most European and Japanese models have four cylinders. Guessing four is therefore usually right.

> **NOTE:**
>
> **Theorem 3 (Entropy of a discrete random variable is nonnegative)** Let $X$ be a [discrete random variable](random-variables.llms.md#def-discrete-rv). Then the [entropy](#def-entropy) of $X$ is zero or more:
>
> $${\mathbb{H}\mathopen{}\left(X\right)\mathclose{}} \ge 0
> \tag{10}$$

> **NOTE:**
>
> *Proof*. For each value $x$ with $\mathbb{P}(X=x) > 0$, the [surprisal](#def-surprisal) ${\mathbb{s}\mathopen{}\left(x\right)\mathclose{}} = -\log \mathbb{P}(X=x)$ is nonnegative, by [Corollary 1](#cor-surprisal-discrete-nonnegative). The [expectation of](expectation.llms.md#def-expectation) a nonnegative [random variable](random-variables.llms.md#def-random-variable) is nonnegative, so ${\mathbb{H}\mathopen{}\left(X\right)\mathclose{}} = {\mathbb{E}\mathopen{}\left[{\mathbb{s}\mathopen{}\left(X\right)\mathclose{}}\right]\mathclose{}} \ge 0$.

> **NOTE:**
>
> **Example 7 (Entropy of a random variable that is not random)** Let $X$ be a [discrete random variable](random-variables.llms.md#def-discrete-rv) that takes one value $x_0$ with [probability](probability-basics.llms.md#def-probability) $1$. By [Theorem 1](#thm-entropy-discrete), the [entropy](#def-entropy) of $X$ is
>
> $${\mathbb{H}\mathopen{}\left(X\right)\mathclose{}} = -1 \cdot \log 1 = 0.$$
>
> The value $0$ is the smallest that [Theorem 3](#thm-entropy-discrete-nonnegative) allows, and the fair coin in [Example 5](#exm-entropy-coin) has a larger entropy.

> **NOTE:**
>
> **Theorem 4 (Rescaling changes entropy by the log of the scale)**
>
> Let $X$ be a [continuous random variable](random-variables.llms.md#def-continuous-rv) with [entropy](#def-entropy) ${\mathbb{H}\mathopen{}\left(X\right)\mathclose{}}$, and let $a$ be a [real number](https://morrison-lab.github.io/mcs/chapters/sets.html#def-real-numbers) that is not zero. Then the entropy of $aX$ is the entropy of $X$ plus the [logarithm](https://morrison-lab.github.io/mds/algebra-exponentials.html#def-logarithm) of the [absolute value](https://morrison-lab.github.io/mds/algebra-basics.html#def-absolute-value) of $a$:
>
> $${\mathbb{H}\mathopen{}\left(aX\right)\mathclose{}} = {\mathbb{H}\mathopen{}\left(X\right)\mathclose{}} + \log \mathopen{}\left|a\right|\mathclose{}.$$
>
> [\[5\]](#ref-cover2006elements), Theorem 8.6.4

> **NOTE:**
>
> *Proof*. Let $Y \stackrel{\text{def}}{=}aX$. The [density](random-variables.llms.md#def-pdf) of $Y$ is
>
> $$\mathbb{p}(Y=y) = \frac{1}{\mathopen{}\left|a\right|\mathclose{}} {\mathbb{p}\mathopen{}\left(X = \frac{y}{a}\right)\mathclose{}}.$$
>
> At the value $y = ax$, the density of $Y$ is therefore $1/\mathopen{}\left|a\right|\mathclose{}$ times the density of $X$ at $x$. That equation holds at every value $x$, so it holds between the [random variables](random-variables.llms.md#def-random-variable). Taking $-\log$ of both sides turns this relation into one between [surprisals](#def-surprisal):
>
> $${\mathbb{s}\mathopen{}\left(aX\right)\mathclose{}} = {\mathbb{s}\mathopen{}\left(X\right)\mathclose{}} + \log \mathopen{}\left|a\right|\mathclose{}.$$
>
> Hence
>
> $$\begin{aligned}
> {\mathbb{H}\mathopen{}\left(aX\right)\mathclose{}}
> &= {\mathbb{E}\mathopen{}\left[{\mathbb{s}\mathopen{}\left(aX\right)\mathclose{}}\right]\mathclose{}} && \text{(definition of entropy)} \\
> &= {\mathbb{E}\mathopen{}\left[{\mathbb{s}\mathopen{}\left(X\right)\mathclose{}} + \log \mathopen{}\left|a\right|\mathclose{}\right]\mathclose{}} && \text{(surprisal of } aX \text{)} \\
> &= {\mathbb{E}\mathopen{}\left[{\mathbb{s}\mathopen{}\left(X\right)\mathclose{}}\right]\mathclose{}} + \log \mathopen{}\left|a\right|\mathclose{} && \text{(linearity of expectation)} \\
> &= {\mathbb{H}\mathopen{}\left(X\right)\mathclose{}} + \log \mathopen{}\left|a\right|\mathclose{}. && \text{(definition of entropy)}
> \end{aligned}$$

> **NOTE:**
>
> **Theorem 5 (Shifting does not change entropy)**
>
> Let $X$ be a [continuous random variable](random-variables.llms.md#def-continuous-rv) with [entropy](#def-entropy) ${\mathbb{H}\mathopen{}\left(X\right)\mathclose{}}$, and let $c$ be a [real number](https://morrison-lab.github.io/mcs/chapters/sets.html#def-real-numbers). Then $X + c$ has the same entropy as $X$:
>
> $${\mathbb{H}\mathopen{}\left(X + c\right)\mathclose{}} = {\mathbb{H}\mathopen{}\left(X\right)\mathclose{}}.$$
>
> [\[5\]](#ref-cover2006elements), Theorem 8.6.3

> **NOTE:**
>
> *Proof*. Let $Y \stackrel{\text{def}}{=}X + c$. The [density](random-variables.llms.md#def-pdf) of $Y$ is
>
> $$\mathbb{p}(Y=y) = \mathbb{p}(X=y-c).$$
>
> At the value $y = x + c$, the density of $Y$ therefore matches the density of $X$ at $x$. That equation holds at every value $x$, so it holds between the [random variables](random-variables.llms.md#def-random-variable). So the [surprisal](#def-surprisal) of $X + c$ matches the surprisal of $X$:
>
> $${\mathbb{s}\mathopen{}\left(X + c\right)\mathclose{}} = {\mathbb{s}\mathopen{}\left(X\right)\mathclose{}}.$$
>
> Hence
>
> $$\begin{aligned}
> {\mathbb{H}\mathopen{}\left(X + c\right)\mathclose{}}
> &= {\mathbb{E}\mathopen{}\left[{\mathbb{s}\mathopen{}\left(X + c\right)\mathclose{}}\right]\mathclose{}} && \text{(definition of entropy)} \\
> &= {\mathbb{E}\mathopen{}\left[{\mathbb{s}\mathopen{}\left(X\right)\mathclose{}}\right]\mathclose{}} && \text{(surprisal of } X + c \text{)} \\
> &= {\mathbb{H}\mathopen{}\left(X\right)\mathclose{}}. && \text{(definition of entropy)}
> \end{aligned}$$

> **NOTE:**
>
> **Example 8 (Rescaling and shifting a uniform random variable)**
>
> Let $X$ be [uniformly distributed](random-variables.llms.md#def-uniform) between $0$ and $1$. By [Example 4](#exm-entropy-uniform) with $a = 1$, the [entropy](#def-entropy) of $X$ is ${\mathbb{H}\mathopen{}\left(X\right)\mathclose{}} = \log 1 = 0$.
>
> For a number $a > 0$, the [random variable](random-variables.llms.md#def-random-variable) $aX$ is uniformly distributed between $0$ and $a$, so [Example 4](#exm-entropy-uniform) gives ${\mathbb{H}\mathopen{}\left(aX\right)\mathclose{}} = \log a$. That value matches [Theorem 4](#thm-entropy-scaling), which gives ${\mathbb{H}\mathopen{}\left(aX\right)\mathclose{}} = {\mathbb{H}\mathopen{}\left(X\right)\mathclose{}} + \log a = 0 + \log a$.
>
> For a number $c$, the random variable $X + c$ is uniformly distributed between $c$ and $c + 1$. Its [density](random-variables.llms.md#def-pdf) is $1$ between $c$ and $c + 1$, so by [Theorem 2](#thm-entropy-continuous):
>
> $$\begin{aligned}
> {\mathbb{H}\mathopen{}\left(X + c\right)\mathclose{}}
> &= -\int_c^{c+1} 1 \cdot\log 1 \, dx
> && \text{(entropy from a density)} \\
> &= 0
> && \text{(} \log 1 = 0 \text{)} \\
> &= {\mathbb{H}\mathopen{}\left(X\right)\mathclose{}}
> && \text{(entropy of } X \text{)}
> \end{aligned}
> \tag{11}$$
>
> The two entropies are equal, as [Theorem 5](#thm-entropy-shift) states.

> **NOTE:**
>
> **Theorem 6 (Entropy of a quantized random variable)**
>
> Let $X$ be a [continuous random variable](random-variables.llms.md#def-continuous-rv) whose [density](random-variables.llms.md#def-pdf) is [continuous](https://morrison-lab.github.io/mds/calculus-integration.html#def-continuous) and is $0$ outside a [bounded](https://morrison-lab.github.io/mds/algebra-convexity.html#def-bounded) [interval](https://morrison-lab.github.io/mcs/chapters/subsets.html#def-interval). For a bin width $\Delta > 0$, let $X^\Delta$ be the [discrete random variable](random-variables.llms.md#def-discrete-rv) that equals $i$ when $i\Delta \le X < (i+1)\Delta$. Then
>
> $${\mathbb{H}\mathopen{}\left(X^\Delta\right)\mathclose{}} + \log \Delta \to {\mathbb{H}\mathopen{}\left(X\right)\mathclose{}} \quad \text{as } \Delta \to 0. \tag{12}$$
>
> [\[5\]](#ref-cover2006elements), Theorem 8.3.1

> **NOTE:**
>
> *Proof*. Only [finitely many](https://morrison-lab.github.io/mcs/chapters/cardinality.html#def-finite-set) bins meet the [bounded](https://morrison-lab.github.io/mds/algebra-convexity.html#def-bounded) [interval](https://morrison-lab.github.io/mcs/chapters/subsets.html#def-interval), so ${\mathbb{H}\mathopen{}\left(X^\Delta\right)\mathclose{}}$ is a [finite](https://morrison-lab.github.io/mcs/chapters/cardinality.html#def-finite-set) [sum](https://morrison-lab.github.io/mds/algebra-sums.html#def-summation) over those bins. Because the [density](random-variables.llms.md#def-pdf) is [continuous](https://morrison-lab.github.io/mds/calculus-integration.html#def-continuous), in every bin it takes the value ${\Pr\mathopen{}\left(X \in [i\Delta, (i+1)\Delta)\right)\mathclose{}}/\Delta$ at some number $x_i$ in that bin. If the density is [constant](https://morrison-lab.github.io/mds/algebra-polynomials.html#def-constant-function) on the bin, any point of the bin takes that value. Otherwise ${\Pr\mathopen{}\left(X \in [i\Delta, (i+1)\Delta)\right)\mathclose{}}/\Delta$ equals $\frac{1}{\Delta}\int_{i\Delta}^{(i+1)\Delta} \mathbb{p}(X=x)\,dx$, the density’s [integral](https://morrison-lab.github.io/mds/calculus-integration.html#def-riemann-integral) over the bin divided by the bin’s width, so the value lies [strictly](https://morrison-lab.github.io/mds/algebra-basics.html#def-strict-inequality) between the [minimum](https://morrison-lab.github.io/mds/algebra-basics.html#def-minimum) and the [maximum](https://morrison-lab.github.io/mds/algebra-basics.html#def-maximum) of the density on the closed bin, so by [continuity](https://morrison-lab.github.io/mds/calculus-integration.html#def-continuous) the density takes it at a point strictly between the two, which is inside the bin. By the choice of $x_i$, the [probability mass](random-variables.llms.md#def-pmf) of $X^\Delta$ at $i$ is $\mathbb{P}(X^\Delta = i) = \mathbb{p}(X=x_i)\,\Delta$. By [Theorem 1](#thm-entropy-discrete), with each sum over the bins of positive [probability](probability-basics.llms.md#def-probability) (a bin of probability $0$ adds nothing to the [entropy](#def-entropy)),
>
> $$\begin{aligned}
> &{\mathbb{H}\mathopen{}\left(X^\Delta\right)\mathclose{}} \\
> &= -\sum_i \mathbb{p}(X=x_i)\,\Delta \log \mathopen{}\left(\mathbb{p}(X=x_i)\,\Delta\right)\mathclose{} \\
> &= -\sum_i \Delta\, \mathbb{p}(X=x_i) \log \mathbb{p}(X=x_i) && \text{(log of a product)} \\
> &\quad - \sum_i \mathbb{p}(X=x_i)\,\Delta \log \Delta \\
> &= -\sum_i \Delta\, \mathbb{p}(X=x_i) \log \mathbb{p}(X=x_i) - \log \Delta && \text{(PMF sums to } 1 \text{)}
> \end{aligned}
> \tag{13}$$
>
> Adding $\log \Delta$ to both sides leaves the first sum. A bin of probability $0$ has density $0$ throughout, because a continuous density is never negative, so that bin adds $0$ to this sum too, by the convention $0 \log 0 = 0$ of [Theorem 2](#thm-entropy-continuous). The sum is therefore a [Riemann sum](https://morrison-lab.github.io/mds/calculus-integration.html#def-riemann-sum) for $-\int \mathbb{p}(X=x) \log \mathbb{p}(X=x)\, dx$ over the bounded interval, with mesh $\Delta$ (the bin grid need not line up with where the interval starts and ends, because the density is $0$ outside it), whose [integrand](https://morrison-lab.github.io/mds/calculus-integration.html#def-integrand) is [continuous](https://morrison-lab.github.io/mds/calculus-integration.html#def-continuous). By [Theorem 2](#thm-entropy-continuous), the value of that integral is ${\mathbb{H}\mathopen{}\left(X\right)\mathclose{}}$, and a Riemann sum [converges](https://morrison-lab.github.io/mds/calculus-integration.html#thm-riemann-general) to its [Riemann integral](https://morrison-lab.github.io/mds/calculus-integration.html#def-riemann-integral) as $\Delta \to 0$.

> **NOTE:**
>
> **Corollary 2 (Entropy of a quantized random variable grows without bound)** In the setting of [Theorem 6](#thm-entropy-quantization), the [entropy](#def-entropy) of the quantized variable [tends to](https://morrison-lab.github.io/mds/calculus-derivatives.html#def-limit) $\infty$ as the bin width shrinks:
>
> $${\mathbb{H}\mathopen{}\left(X^\Delta\right)\mathclose{}} \to \infty \quad \text{as } \Delta \to 0.$$

> **NOTE:**
>
> *Proof*. By [Theorem 6](#thm-entropy-quantization), ${\mathbb{H}\mathopen{}\left(X^\Delta\right)\mathclose{}} + \log \Delta \to {\mathbb{H}\mathopen{}\left(X\right)\mathclose{}}$ as $\Delta \to 0$. Moving $\log \Delta$ to the other side,
>
> $${\mathbb{H}\mathopen{}\left(X^\Delta\right)\mathclose{}} = \mathopen{}\left({\mathbb{H}\mathopen{}\left(X^\Delta\right)\mathclose{}} + \log \Delta\right)\mathclose{} - \log \Delta.$$
>
> The first quantity on the right [tends to](https://morrison-lab.github.io/mds/calculus-derivatives.html#def-limit) ${\mathbb{H}\mathopen{}\left(X\right)\mathclose{}}$, not $\pm\infty$: the [density](random-variables.llms.md#def-pdf) is [continuous](https://morrison-lab.github.io/mds/calculus-integration.html#def-continuous) and $0$ outside a [bounded](https://morrison-lab.github.io/mds/algebra-convexity.html#def-bounded) [interval](https://morrison-lab.github.io/mcs/chapters/subsets.html#def-interval), so $-\mathbb{p}(X=x) \log \mathbb{p}(X=x)$ is continuous there, with the convention $0 \log 0 = 0$, and a [continuous function](https://morrison-lab.github.io/mds/calculus-integration.html#def-continuous) has an [integral](https://morrison-lab.github.io/mds/calculus-integration.html#def-riemann-integral) over a bounded interval. Also, $-\log \Delta \to \infty$ as $\Delta \to 0$, so ${\mathbb{H}\mathopen{}\left(X^\Delta\right)\mathclose{}} \to \infty$.

> **NOTE:**
>
> **Example 9 (Quantizing a uniform random variable)** Let $X$ be [uniformly distributed](random-variables.llms.md#def-uniform) between $0$ and $1$, and let the bin width be $\Delta = 1/n$ for a positive whole number $n$. Then $X^\Delta$ takes each of $n$ values with [probability](probability-basics.llms.md#def-probability) $1/n$, so by [Theorem 1](#thm-entropy-discrete), its [entropy](#def-entropy) is
>
> $${\mathbb{H}\mathopen{}\left(X^\Delta\right)\mathclose{}} = -n \cdot \tfrac{1}{n} \log \tfrac{1}{n} = \log n = -\log \Delta.$$
>
> Hence ${\mathbb{H}\mathopen{}\left(X^\Delta\right)\mathclose{}} + \log \Delta = 0$, which equals ${\mathbb{H}\mathopen{}\left(X\right)\mathclose{}} = 0$. The [density](random-variables.llms.md#def-pdf) of $X$ jumps at $0$ and $1$, so it is not [continuous](https://morrison-lab.github.io/mds/calculus-integration.html#def-continuous), and [Theorem 6](#thm-entropy-quantization) does not apply as stated. Its [conclusion](https://morrison-lab.github.io/mcs/chapters/rules-of-inference.html#def-conclusion) still holds here, because the density takes one value on every bin. Measured in [bits](https://morrison-lab.github.io/itds/entropy.html#def-bit), with $n = 2^k$, the entropy is $k$. It [tends to](https://morrison-lab.github.io/mds/calculus-derivatives.html#def-limit) $\infty$ as $k$ grows [\[5\]](#ref-cover2006elements), Example 8.3.1, which agrees with [Corollary 2](#cor-entropy-quantization-diverges).

> **NOTE:**
>
> *Remark 4* (Where the discrete formula comes from). Murphy [\[6, Sec. 2.8.1\]](#ref-murphy2012mlpp), p. 56 gives the [discrete](random-variables.llms.md#def-discrete-rv) form of [Theorem 1](#thm-entropy-discrete) as the [definition](https://morrison-lab.github.io/mcs/chapters/direct-proof.html#def-definition), and notes that among [distributions](random-variables.llms.md#def-distribution) on $K$ [outcomes](probability-basics.llms.md#def-experiment-outcome) it is largest, $\log K$, for the [uniform distribution](random-variables.llms.md#def-uniform-set).

# Definitions on this page

- [Definition 1 (Surprisal (**self-information**, **information content**, **Shannon information content**))](#def-surprisal)
- [Definition 2 (Surprisal of a value of a continuous random variable)](#def-surprisal-continuous)
- [Definition 3 (Entropy (differential entropy, for continuous random variables))](#def-entropy)

# References

\[1\]

I. Goodfellow, Y. Bengio, and A. Courville, *Deep learning*. Cambridge, MA: MIT Press, 2016. Available: <https://www.deeplearningbook.org/>

\[2\]

C. M. Bishop, *Pattern recognition and machine learning*. in Information science and statistics. New York: Springer, 2006.

\[3\]

D. J. C. MacKay, *Information theory, inference, and learning algorithms*. Cambridge University Press, 2003.

\[4\]

Wikipedia contributors, “Entropy (information theory) — Wikipedia, the free encyclopedia.” 2026. Available: <https://en.wikipedia.org/wiki/Entropy_(information_theory)>

\[5\]

T. M. Cover and J. A. Thomas, *Elements of information theory*, 2nd ed. Wiley-Interscience, 2006. doi: [10.1002/047174882X](https://doi.org/10.1002/047174882X).

\[6\]

K. P. Murphy, *Machine learning: A probabilistic perspective*. in Adaptive computation and machine learning. MIT Press, 2012.

Back to top
