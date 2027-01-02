# Random variables

Code

- [Show All Code](javascript:void(0))

- [Hide All Code](javascript:void(0))

- 

  ------------------------------------------------------------------------

- [View Source](javascript:void(0))

Published

Last modified: 2027-01-01 21:56:53 (PST)

# 1 Random variables and their realizations

> **NOTE:**
>
> **Definition 1 (Random variable)** A **random variable** is a [function](https://morrison-lab.github.io/mcs/chapters/functions.html#def-function) from a [sample space](probability-basics.llms.md#def-sample-space) $\Omega$ to the [real numbers](https://morrison-lab.github.io/mcs/chapters/sets.html#def-real-numbers) $\mathbb{R}$ [\[1\]](#ref-wikipedia_random_variable), [\[2\]](#ref-wiktionary_random_variable): it assigns a number to each possible [outcome](probability-basics.llms.md#def-experiment-outcome) of a [random experiment](probability-basics.llms.md#def-random-experiment), or in symbols:
>
> $$X : \Omega\to \mathbb{R}.
> \tag{1}$$

> **NOTE:**
>
> *Remark*. We use uppercase letters ($X$, $Y$, $Z$, …) for [random variables](#def-random-variable), and lowercase letters ($x$, $y$, $z$, …) for their realized (observed) values. We write $\{X = x\}$ for the [event](probability-basics.llms.md#def-event) $\{\omega\in \Omega: X(\omega) = x\}$, and similarly for $\{X \le x\}$ and other [conditions](https://morrison-lab.github.io/mcs/chapters/propositional-logic.html#def-predicate) on $X$. A fully rigorous [definition](https://morrison-lab.github.io/mcs/chapters/direct-proof.html#def-definition) also requires the [function](https://morrison-lab.github.io/mcs/chapters/functions.html#def-function) to be *[measurable](https://morrison-lab.github.io/mds/measures-integrals.html#def-measurable-function)*, so that every such [set](https://morrison-lab.github.io/mcs/chapters/sets.html#def-set) is an event with a [probability](probability-basics.llms.md#def-probability); that requirement never binds in these notes.

> **NOTE:**
>
> *Remark 1* (A random variable as an uncertain quantity). In practice, a [random variable](#def-random-variable) is a quantity whose value we cannot deduce precisely from the information available to us at a given time. The number of heads in two coin flips is a random variable before the flips, because nothing we know fixes it. Once we see the flips, we know its value, and for us it is no longer uncertain.

> **NOTE:**
>
> **Example 1 (Number of heads in two coin flips)**
>
> Flip a fair coin twice. The [sample space](probability-basics.llms.md#def-sample-space) is $\Omega= {\mathopen{}\left\{HH, HT, TH, TT\right\}\mathclose{}}$, each [outcome](probability-basics.llms.md#def-experiment-outcome) with [probability](probability-basics.llms.md#def-probability) $1/4$. Let $X_1$ equal $1$ if the first flip lands heads and $0$ otherwise, and let $X_2$ be the same for the second flip. Let $S= X_1 + X_2$ be the number of heads:
>
> $$\begin{aligned}
> S(HH) &= 2, \\
> S(HT) &= 1, \\
> S(TH) &= 1, \\
> S(TT) &= 0
> \end{aligned}$$
>
> Then $\{S= 1\} = {\mathopen{}\left\{HT, TH\right\}\mathclose{}}$, so
>
> $$\begin{aligned}
> \Pr(S= 1) &= 1/4 + 1/4 \\
> &= 1/2.
> \end{aligned}$$

> **NOTE:**
>
> *Remark 2* (The name “random variable” is misleading). A [random variable](#def-random-variable) $X$ is a fixed [function](https://morrison-lab.github.io/mcs/chapters/functions.html#def-function): it gives each [outcome](probability-basics.llms.md#def-experiment-outcome) $\omega\in \Omega$ the same number $X(\omega)$ every time. Nothing about the function itself is [random](notation.llms.md#def-random), and $X$ is not a variable in the algebra sense, a letter that stands for one unknown number. What [occurs](probability-basics.llms.md#def-occurs) by chance is the outcome $\omega$ of the [random experiment](probability-basics.llms.md#def-random-experiment). The number $X(\omega)$ varies only because $\omega$ varies, so before the experiment we can describe $X(\omega)$ only through [probabilities](probability-basics.llms.md#def-probability). In [Example 1](#exm-random-variable), the rule $S$ that counts heads never changes; only the [sequence](https://morrison-lab.github.io/mcs/chapters/functions.html#def-sequence) of flips does.

> **NOTE:**
>
> **Definition 2 (Range of a random variable)**
>
> The **[range](https://morrison-lab.github.io/mcs/chapters/functions.html#def-range)** of a [random variable](#def-random-variable) $X$, [denoted](https://morrison-lab.github.io/mcs/chapters/expressions-algorithms.html#def-denotes) $\mathcal{R}(X)$, is the [set](https://morrison-lab.github.io/mcs/chapters/sets.html#def-set) of values $X$ can take:
>
> $$\mathcal{R}(X) \stackrel{\text{def}}{=}{\mathopen{}\left\{X(\omega) : \omega\in \Omega\right\}\mathclose{}}$$

> **NOTE:**
>
> *Remark*. The [range](#def-range) of $X$ is the [image](https://morrison-lab.github.io/mcs/chapters/functions.html#def-image) of $X$ as a [function](https://morrison-lab.github.io/mcs/chapters/functions.html#def-function) on $\Omega$. For a general function, these notes say “image”, because some sources use “range” for the codomain instead; for a [random variable](#def-random-variable), “range” is the standard term.

> **NOTE:**
>
> **Example 2 (Range of the number of heads)** In [Example 1](#exm-random-variable), $\mathcal{R}(X) = {\mathopen{}\left\{0, 1, 2\right\}\mathclose{}}$.

> **NOTE:**
>
> **Definition 3 (Discrete random variable)** A [random variable](#def-random-variable) $X$ is **discrete** if its [range](#def-range) $\mathcal{R}(X)$ is [countable](https://morrison-lab.github.io/mcs/chapters/cardinality.html#def-countable-set), so its values can be numbered (the numbering may stop):
>
> $$\mathcal{R}(X) = {\mathopen{}\left\{x_1, x_2, \ldots\right\}\mathclose{}}.
> \tag{2}$$

> **NOTE:**
>
> **Example 3 (Discrete random variables)** The number of heads in [Example 1](#exm-random-variable) is [discrete](#def-discrete-rv), with a [finite](https://morrison-lab.github.io/mcs/chapters/cardinality.html#def-finite-set) [range](#def-range). A count with no [upper bound](https://morrison-lab.github.io/mds/algebra-convexity.html#def-upper-bound), such as the number of emergency-department visits in a day, is discrete with a [countably infinite](https://morrison-lab.github.io/mcs/chapters/cardinality.html#def-countably-infinite) range, ${\mathopen{}\left\{0, 1, 2, \dots\right\}\mathclose{}}$.

> **NOTE:**
>
> **Definition 4 (Continuous random variable)** A [random variable](#def-random-variable) $X$ is **continuous** if each single value has [probability](probability-basics.llms.md#def-probability) 0:
>
> $${\Pr\mathopen{}\left(X = x\right)\mathclose{}} = 0 \quad \text{for every } x \in \mathbb{R}.
> \tag{3}$$

> **NOTE:**
>
> *Remark*. Every [continuous random variable](#def-continuous-rv) in these notes also has a [probability density function](#def-pdf). Continuous random variables without a [density](#def-pdf) exist, but they do not arise in applications.

> **NOTE:**
>
> **Example 4 (A continuous random variable)** Let $X$ satisfy $\Pr(a \le X \le b) = b - a$ [for all](https://morrison-lab.github.io/mcs/chapters/predicates-quantifiers.html#def-universal-quantifier) $0 \le a \le b \le 1$. Taking
>
> $$\begin{aligned}
> a &= b \\
> &= x
> \end{aligned}$$
>
> gives
>
> $$\begin{aligned}
> \Pr(X = x) &= x - x \\
> &= 0
> \end{aligned}$$
>
> for every $x \in [0,1]$. Taking $a = 0$ and $b = 1$ gives $\Pr(0 \le X \le 1) = 1$, so by the [complement rule](probability-basics.llms.md#cor-p-neg0) $X$ falls outside $[0, 1]$ with [probability](probability-basics.llms.md#def-probability) 0, and $\Pr(X = x) = 0$ for every $x$ outside $[0, 1]$ as well. So $X$ is [continuous](#def-continuous-rv). Its [range](#def-range), $[0, 1]$, is uncountable.

> **NOTE:**
>
> **Example 5 (A random variable that is neither discrete nor continuous)** Some [random variables](#def-random-variable) are neither [discrete](#def-discrete-rv) nor [continuous](#def-continuous-rv): a time to event that equals exactly $0$ with positive [probability](probability-basics.llms.md#def-probability), and otherwise spreads over $(0, \infty)$, is one. For instance, let $U$ be the [continuous random variable](#def-continuous-rv) of [Example 4](#exm-continuous-rv), and let $T = 1/(1 - U) - 2$ when $U \in (1/2, 1)$, and $T = 0$ otherwise. On ${\mathopen{}\left\{U \in (1/2, 1)\right\}\mathclose{}}$, $T$ is increasing in $U$ and takes values in $(0, \infty)$, and solving $t = 1/(1 - u) - 2$ for $u$ gives $u = 1 - 1/(t + 2)$. So ${\mathopen{}\left\{T > 0\right\}\mathclose{}} = {\mathopen{}\left\{U \in (1/2, 1)\right\}\mathclose{}}$, and ${\mathopen{}\left\{T = t\right\}\mathclose{}} = {\mathopen{}\left\{U = 1 - 1/(t + 2)\right\}\mathclose{}}$ for each $t > 0$. Since $U$ is continuous ([Example 4](#exm-continuous-rv)), single points have probability zero:
>
> $$\begin{aligned}
> \Pr(U = 1/2) &= \Pr(U = 1) \\
> &= 0
> \end{aligned}$$
>
> Using these values:
>
> $$\begin{aligned}
> \Pr(T > 0)
> &= \Pr(U \in (1/2, 1))
> && \text{(} {\mathopen{}\left\{T > 0\right\}\mathclose{}} = {\mathopen{}\left\{U \in (1/2, 1)\right\}\mathclose{}} \text{)} \\
> &= \Pr(1/2 \le U \le 1) - \Pr(U = 1/2) - \Pr(U = 1)
> && \text{(additivity)} \\
> &= \tfrac{1}{2} - 0 - 0
> && \text{(} \Pr(a \le U \le b) = b - a \text{)} \\
> &= \tfrac{1}{2}
> && \text{(simplify)}
> \end{aligned}$$
>
> $T$ is not continuous, because
>
> $$\begin{aligned}
> \Pr(T = 0) &= 1 - \Pr(T > 0) \\
> &= 1/2
> \end{aligned}$$
>
> by the [complement rule](probability-basics.llms.md#cor-p-neg0).
>
> $T$ is not discrete either. If it were, its [range](#def-range) would be [countable](https://morrison-lab.github.io/mcs/chapters/cardinality.html#def-countable-set), so ${\mathopen{}\left\{T > 0\right\}\mathclose{}}$ would be the [disjoint](https://morrison-lab.github.io/mcs/chapters/set-operations.html#def-disjoint-sets) [union](https://morrison-lab.github.io/mcs/chapters/set-operations.html#def-union) of the [countably many](https://morrison-lab.github.io/mcs/chapters/cardinality.html#def-countable-set) events ${\mathopen{}\left\{T = t\right\}\mathclose{}}$ with $t \in \mathcal{R}(T)$ and $t > 0$, and:
>
> $$\begin{aligned}
> \Pr(T > 0)
> &= \sum_{t \in \mathcal{R}(T),\, t > 0} \Pr(T = t)
> && \text{(countable additivity)} \\
> &= \sum_{t \in \mathcal{R}(T),\, t > 0} {\Pr\mathopen{}\left(U = 1 - \tfrac{1}{t + 2}\right)\mathclose{}}
> && \text{(} {\mathopen{}\left\{T = t\right\}\mathclose{}} = {\mathopen{}\left\{U = 1 - 1/(t + 2)\right\}\mathclose{}} \text{)} \\
> &= 0
> && \text{(} U \text{ is continuous)}
> \end{aligned}$$
>
> which contradicts $\Pr(T > 0) = 1/2$.

> **NOTE:**
>
> **Definition 5 (Realization (observed value))** A **realization** of a [random variable](#def-random-variable) $X$ is the value $x$ it takes at the [outcome](probability-basics.llms.md#def-experiment-outcome) $\omega$ that the [random experiment](probability-basics.llms.md#def-random-experiment) produced:
>
> $$x = X(\omega).
> \tag{4}$$

> **NOTE:**
>
> *Remark*. The [random variable](#def-random-variable) $X$ is the rule, before the experiment is run; the [realization](#def-realization) $x$ is one number, after it is run. [Probabilities](probability-basics.llms.md#def-probability) such as $\Pr(X = x)$ describe the rule, and a realization is a fixed number.

> **NOTE:**
>
> **Example 6 (Realizations of the number of heads)** In [Example 1](#exm-random-variable), let $X$ be the number of heads in two fair coin flips. Run the experiment once and suppose it produces $\omega= HT$. Then the [realization](#def-realization) of $X$ is $x = X(HT) = 1$. Running the experiment again might produce $TT$, with realization $x = 0$. The variable $X$ is the same both times; only its realization changes.

> **NOTE:**
>
> **Definition 6 (Stochastic process, random process)** A **stochastic process**, also called a **random process**, is a [function](https://morrison-lab.github.io/mcs/chapters/functions.html#def-function) that assigns a [random variable](#def-random-variable) $X_k$ to each [element](https://morrison-lab.github.io/mcs/chapters/sets.html#def-element) $k$ of a [set](https://morrison-lab.github.io/mcs/chapters/sets.html#def-set) $\mathcal{K}$ [\[3\]](#ref-Adler2009random), [\[4\]](#ref-Stirzaker2005probability), [\[5\]](#ref-Kallenberg2002foundations), [\[6\]](#ref-wiktionary_stochastic_process), [\[7\]](#ref-wiktionary_random_process):
>
> $$X\stackrel{\text{def}}{=}\mathopen{}\left(X_k\right)\mathclose{}_{k\in \mathcal{K}}.
> \tag{5}$$
>
> The elements of $\mathcal{K}$ are most often times or locations.

> **NOTE:**
>
> **Example 7 (Daily closing values of a stock index)** The DAX summarizes the prices of German stocks. R’s [`EuStockMarkets`](https://stat.ethz.ch/R-manual/R-devel/library/datasets/html/EuStockMarkets.html) data give its closing value on 1860 consecutive trading days between 1991 and 1998. This site has a copy of those values at [`data/dax.csv`](data/dax.csv).
>
> Number the trading days, and let $X_k$ be the closing value on day $k$. Before the day ends, its closing value is not known, and we model it as a [random variable](#def-random-variable). Together, these random variables are a [stochastic process](#def-stochastic-process):
>
> $$X= \mathopen{}\left(X_k\right)\mathclose{}_{k\in \mathcal{K}},
> \qquad
> \mathcal{K}= {\mathopen{}\left\{1, 2, \ldots, 1860\right\}\mathclose{}}.
> \tag{6}$$
>
> [Figure 1](#fig-stochastic-process-dax) shows the one [realization](#def-realization) that history produced.
>
> > **NOTE:**
> >
> > Show code
> >
> > ``` python
> > import matplotlib.pyplot as plt
> > import pandas as pd
> >
> > dax = pd.read_csv("data/dax.csv")
> >
> > fig, ax = plt.subplots(figsize=(6, 3.5), layout="constrained")
> > ax.plot(dax["day"], dax["close"], color="#0072B2", linewidth=0.8)
> > ax.set_xlabel("trading day")
> > ax.set_ylabel("closing value")
> > plt.show()
> > ```
> >
> > Show code
> >
> > ``` downlit
> > dax <- readr::read_csv("data/dax.csv", show_col_types = FALSE)
> > dax |>
> >   dplyr::rename(`trading day` = day, `closing value` = close) |>
> >   ggplot2::ggplot() +
> >   ggplot2::aes(x = `trading day`, y = `closing value`) +
> >   ggplot2::geom_line(colour = "#0072B2", linewidth = 0.3) +
> >   ggplot2::theme_minimal()
> > ```
> >
> > ## Python
> >
> > [![A jagged line of the DAX closing value against the trading day. It stays near 1600 for the first 400 days, rises to about 2100 by day 700, climbs steeply after day 1200, peaks above 6000 near day 1840, and ends below 5500.](random-variables_files/figure-html/stochastic-process-dax-py-1.png)](random-variables_files/figure-html/stochastic-process-dax-py-1.png "Figure 1: The closing value of the DAX on each trading day, which is one realization of a stochastic process.")
> >
> > ## R
> >
> > [![A jagged line of the DAX closing value against the trading day. It stays near 1600 for the first 400 days, rises to about 2100 by day 700, climbs steeply after day 1200, peaks above 6000 near day 1840, and ends below 5500.](random-variables_files/figure-html/stochastic-process-dax-r-3.png)](random-variables_files/figure-html/stochastic-process-dax-r-3.png "Figure 1: The closing value of the DAX on each trading day, which is one realization of a stochastic process.")
> >
> > Figure 1: The closing value of the DAX on each trading day, which is one [realization](#def-realization) of a [stochastic process](#def-stochastic-process).

# 2 Distributions of random variables

> **NOTE:**
>
> **Definition 7 (Distribution, probability distribution)** The **distribution**, or **probability distribution**, of a [random variable](#def-random-variable) $X$ is the [function](https://morrison-lab.github.io/mcs/chapters/functions.html#def-function) that assigns to each [set](https://morrison-lab.github.io/mcs/chapters/sets.html#def-set) $A \subseteq \mathbb{R}$ for which $\{X \in A\}$ is an [event](probability-basics.llms.md#def-event) the [probability](probability-basics.llms.md#def-probability) $\Pr(X \in A)$ that $X$ is in $A$ [\[8\]](#ref-wikipedia_probability_distribution), [\[9\]](#ref-wiktionary_probability_distribution), [\[10\]](#ref-wiktionary_distribution):
>
> $$\mathbb{P}_X(A) \stackrel{\text{def}}{=}\Pr(X \in A).
> \tag{7}$$

> **NOTE:**
>
> **Example 8 (Distribution of the number of heads)** For the number of heads $X$ in two fair coin flips ([Example 1](#exm-random-variable)), the [distribution](#def-distribution) of $X$ assigns to the [set](https://morrison-lab.github.io/mcs/chapters/sets.html#def-set) $A = {\mathopen{}\left\{1, 2\right\}\mathclose{}}$ the [probability](probability-basics.llms.md#def-probability)
>
> $$\begin{aligned}
> \Pr(X \in A)
> &= \Pr({\mathopen{}\left\{HH, HT, TH\right\}\mathclose{}}) \\
> &= \tfrac{3}{4}
> \end{aligned}
> \tag{8}$$
>
> since exactly the [outcomes](probability-basics.llms.md#def-experiment-outcome) $HH$, $HT$ and $TH$ have at least one head.

> **NOTE:**
>
> **Definition 8 (Integral against a distribution)**
>
> Let $X$ be a [random variable](#def-random-variable), and let $g$ be a [measurable function](https://morrison-lab.github.io/mds/measures-integrals.html#def-measurable-function) on $\mathbb{R}$. The [distribution](#def-distribution) of $X$ is a [measure](https://morrison-lab.github.io/mds/measures-measure-spaces.html#def-measure) on $\mathbb{R}$. The **integral of** $g$ against the distribution of $X$ is the [integral](https://morrison-lab.github.io/mds/measures-integrals.html#def-integral) of $g$ with respect to that measure, and is [denoted](https://morrison-lab.github.io/mcs/chapters/expressions-algorithms.html#def-denotes) by:
>
> $$\int_{\mathbb{R}} g(x) \, \Pr(X \in dx) \tag{9}$$
>
> In this notation, $dx$ stands for a small [set](https://morrison-lab.github.io/mcs/chapters/sets.html#def-set) around $x$, so $\Pr(X \in dx)$ [denotes](https://morrison-lab.github.io/mcs/chapters/expressions-algorithms.html#def-denotes) the [probability](probability-basics.llms.md#def-probability) that $X$ lands in that set, and the integral adds up $g(x)$ times these probabilities.

> **NOTE:**
>
> **Example 9 (Integrating an indicator against the distribution of the number of heads)**
>
> For the number of heads $X$ in two fair coin flips, let $A = {\mathopen{}\left\{1, 2\right\}\mathclose{}}$, as in [Example 8](#exm-distribution), and let $g(x) = {\mathbb{1}\mathopen{}\left(x \in A\right)\mathclose{}}$, the [indicator function](https://morrison-lab.github.io/mds/indicator-functions.html#def-indicator-function) of $A$. The [function](https://morrison-lab.github.io/mcs/chapters/functions.html#def-function) $g$ is non-negative, so its [integral against the distribution](#def-distribution-integral) of $X$ is the [supremum](https://morrison-lab.github.io/mds/algebra-convexity.html#def-supremum) in the [integral of a non-negative function](https://morrison-lab.github.io/mds/measures-integrals.html#def-integral-nonneg), over ways of splitting $\mathbb{R}$ into [finitely many](https://morrison-lab.github.io/mcs/chapters/cardinality.html#def-finite-set) [disjoint](https://morrison-lab.github.io/mcs/chapters/set-operations.html#def-disjoint-sets) pieces $A_1, \ldots, A_n$.
>
> The [infimum](https://morrison-lab.github.io/mds/algebra-convexity.html#def-infimum) of $g$ on a piece is $1$ when the piece lies inside $A$, and $0$ otherwise, so each [sum](https://morrison-lab.github.io/mds/algebra-sums.html#def-summation) in that supremum is the total [probability](probability-basics.llms.md#def-probability) of the pieces inside $A$, which is at most $\Pr(X \in A)$. The split into $A$ and the rest of $\mathbb{R}$ reaches that [bound](https://morrison-lab.github.io/mcs/chapters/subsets.html#def-bound), so:
>
> $$\begin{aligned}
> \int_{\mathbb{R}} {\mathbb{1}\mathopen{}\left(x \in A\right)\mathclose{}} \, \Pr(X \in dx)
> &= \Pr(X \in A)
> && \text{(supremum over splits of } \mathbb{R}\text{)} \\
> &= \tfrac{3}{4}
> && \text{(the distribution example)}
> \end{aligned}
> \tag{10}$$

# 3 Probability mass functions

> **NOTE:**
>
> **Definition 9 (Probability mass function (PMF))**
>
> If $X$ is a [discrete random variable](#def-discrete-rv), the **probability mass function** of $X$ at value $x$, [denoted](https://morrison-lab.github.io/mcs/chapters/expressions-algorithms.html#def-denotes) $\mathbb{f}(x)$, $\mathbb{f}_X(x)$, $\mathbb{P}(x)$, $\mathbb{P}_X(x)$, or $\mathbb{P}(X=x)$, is the [probability](probability-basics.llms.md#def-probability) that $X$ takes exactly the value $x$ [\[11\]](#ref-wikipedia_probability_mass_function):
>
> $$\mathbb{P}(X=x) \stackrel{\text{def}}{=}\Pr(\{X=x\})$$

> **NOTE:**
>
> **Example 10 (PMF of the number of heads)** For the number of heads $X$ in two fair coin flips ([Example 1](#exm-random-variable)):
>
> $$\mathbb{P}(X = 0) = \tfrac{1}{4}, \quad \mathbb{P}(X = 1) = \tfrac{1}{2}, \quad \mathbb{P}(X = 2) = \tfrac{1}{4}$$

> **NOTE:**
>
> **Definition 10 (Bernoulli distribution)**
>
> A [discrete random variable](#def-discrete-rv) $X$ has the **Bernoulli [distribution](#def-distribution)** with parameter $\pi\in [0, 1]$, written $X \sim \operatorname{Ber}(\pi)$ [\[12\]](#ref-wikipedia_bernoulli_distribution), if:
>
> $$\begin{aligned}
> \Pr(X=x) &\stackrel{\text{def}}{=}\text{1}_{x\in {\mathopen{}\left\{0,1\right\}\mathclose{}}}\pi^x(1-\pi)^{1-x}\\
> &= \begin{cases}
> \pi, & x=1\\
> 1-\pi, & x=0
> \end{cases}
> \end{aligned}$$

> **NOTE:**
>
> **Example 11 (The first of two coin flips)** In [Example 1](#exm-random-variable), let $X_1$ indicate heads on the first flip, so
>
> $$\begin{aligned}
> X_1(HH) &= X_1(HT) \\
> &= 1
> \end{aligned}$$
>
> and
>
> $$\begin{aligned}
> X_1(TH) &= X_1(TT) \\
> &= 0.
> \end{aligned}$$
>
> Then
>
> $$\begin{aligned}
> \mathbb{P}(X_1 = 1) &= \Pr({\mathopen{}\left\{HH, HT\right\}\mathclose{}}) \\
> &= 1/2
> \end{aligned}$$
>
> and
>
> $$\begin{aligned}
> \mathbb{P}(X_1 = 0) &= \Pr({\mathopen{}\left\{TH, TT\right\}\mathclose{}}) \\
> &= 1/2,
> \end{aligned}$$
>
> so $X_1 \sim \operatorname{Ber}(1/2)$.

# 4 Continuous distributions and densities

> **NOTE:**
>
> **Definition 11 (Probability density function (PDF))**
>
> If $X$ is a [continuous random variable](#def-continuous-rv), a **probability density function** of $X$, [denoted](https://morrison-lab.github.io/mcs/chapters/expressions-algorithms.html#def-denotes) $\mathbb{f}(x)$, $\mathbb{f}_X(x)$, $\mathbb{p}(x)$, $\mathbb{p}_X(x)$, or $\mathbb{p}(X=x)$, is a [function](https://morrison-lab.github.io/mcs/chapters/functions.html#def-function) $\mathbb{f}$ that satisfies [\[13\]](#ref-wikipedia_probability_density_function):
>
> - $\mathbb{f}(x) \ge 0$ [for every](https://morrison-lab.github.io/mcs/chapters/predicates-quantifiers.html#def-universal-quantifier) $x$.
> - The [integral](https://morrison-lab.github.io/mds/measures-integrals.html#def-integral) of $\mathbb{f}$ over any [interval](https://morrison-lab.github.io/mcs/chapters/subsets.html#def-interval) is the [probability](probability-basics.llms.md#def-probability) that $X$ falls in that interval: $${\Pr\mathopen{}\left(X \in \mathopen{}\left[a, b\right]\mathclose{}\right)\mathclose{}} = \int_a^b \mathbb{f}(x)\,dx \quad \text{for all } a \le b \tag{11}$$

> **NOTE:**
>
> **Definition 12 (Uniform distribution on a set)** Let $S$ be a [set](https://morrison-lab.github.io/mcs/chapters/sets.html#def-set) with a [measure](https://morrison-lab.github.io/mds/measures-measure-spaces.html#def-measure) $\mu$ such that $\mu(S) \in (0, \infty)$. The **uniform [distribution](#def-distribution)** on $S$ is the [probability measure](probability-basics.llms.md#def-probability)
>
> $$\Pr(A) \stackrel{\text{def}}{=}\frac{\mu(A)}{\mu(S)}, \quad A \subseteq S.$$

> **NOTE:**
>
> **Definition 13 (Uniform distribution on an interval)**
>
> The **uniform [distribution](#def-distribution) on an [interval](https://morrison-lab.github.io/mcs/chapters/subsets.html#def-interval)** $[\alpha, \beta]$ ([Definition 12](#def-uniform-set) with $\mu$ the length), with $\alpha< \beta$, is the [distribution](#def-distribution) of a [random variable](#def-random-variable) $X$, written $X \sim \text{Uniform}(\alpha, \beta)$, that is [continuous](#def-continuous-rv) with [density](#def-pdf) [\[14\]](#ref-wikipedia_continuous_uniform_distribution):
>
> $$\mathbb{f}(x) \stackrel{\text{def}}{=}\begin{cases}
> \frac{1}{\beta- \alpha}, & x \in \mathopen{}\left[\alpha, \beta\right]\mathclose{} \\
> 0, & \text{otherwise}
> \end{cases}
> \tag{12}$$

> **NOTE:**
>
> **Example 12 (Subinterval probabilities of a uniform random variable)**
>
> For $X \sim \text{Uniform}(\alpha, \beta)$ ([Definition 13](#def-uniform)) and any subinterval $\mathopen{}\left[a, b\right]\mathclose{} \subseteq \mathopen{}\left[\alpha, \beta\right]\mathclose{}$ with $a \le b$:
>
> $$\begin{aligned}
> {\Pr\mathopen{}\left(X \in \mathopen{}\left[a, b\right]\mathclose{}\right)\mathclose{}}
> &= \int_a^b \mathbb{f}(x)\,dx
> && \text{(definition of a density)} \\
> &= \int_a^b \frac{1}{\beta- \alpha}\,dx
> && \text{(} \mathbb{f}(x) = \tfrac{1}{\beta- \alpha} \text{ on } \mathopen{}\left[\alpha, \beta\right]\mathclose{} \text{)} \\
> &= \frac{b - a}{\beta- \alpha}
> && \text{(integrate)}
> \end{aligned}
> \tag{13}$$
>
> In particular, the [probability](probability-basics.llms.md#def-probability) that $X$ falls in any subinterval is [proportional](https://morrison-lab.github.io/mds/algebra-sums.html#def-proportional) to that subinterval’s length. For the standard [uniform distribution](#def-uniform) on $\mathopen{}\left[0, 1\right]\mathclose{}$, $\mathbb{f}(x) = 1$ for $x \in \mathopen{}\left[0, 1\right]\mathclose{}$ and $\mathbb{f}(x) = 0$ otherwise. This choice gives ${\Pr\mathopen{}\left(X \in \mathopen{}\left[a, b\right]\mathclose{}\right)\mathclose{}} = b - a$ [for every](https://morrison-lab.github.io/mcs/chapters/predicates-quantifiers.html#def-universal-quantifier) $\mathopen{}\left[a, b\right]\mathclose{} \subseteq \mathopen{}\left[0, 1\right]\mathclose{}$ with $a \le b$. The part of an [interval](https://morrison-lab.github.io/mcs/chapters/subsets.html#def-interval) outside $\mathopen{}\left[\alpha, \beta\right]\mathclose{}$ adds nothing to the probability, because $\mathbb{f}= 0$ there.
>
> [Figure 2](#fig-exm-pdf) shows the [density](#def-pdf) for $\alpha= 0$ and $\beta= 10$. The shaded area is the probability that $X$ falls in $\mathopen{}\left[2, 5\right]\mathclose{}$. It equals $\frac{5 - 2}{10 - 0} = 0.3$.
>
> Show code
>
> ``` downlit
> density_pieces <- dplyr::tribble(
>   ~from, ~to, ~height,
>   -3, 0, 0,
>   0, 10, 0.1,
>   10, 13, 0
> )
> shaded_part <- dplyr::tibble(
>   from = 2,
>   to = 5,
>   height = 0.1
> )
>
> x_label <- "Value (x)"
> density_label <- "Density"
>
> uniform_plot <-
>   density_pieces |>
>   ggplot2::ggplot() +
>   ggplot2::geom_rect(
>     data = shaded_part,
>     ggplot2::aes(
>       xmin = from,
>       xmax = to,
>       ymin = 0,
>       ymax = height
>     ),
>     fill = "steelblue",
>     alpha = 0.4
>   ) +
>   ggplot2::geom_segment(
>     ggplot2::aes(
>       x = from,
>       xend = to,
>       y = height,
>       yend = height
>     )
>   ) +
>   ggplot2::labs(
>     x = x_label,
>     y = density_label
>   )
>
> print(uniform_plot)
> ```
>
> > **NOTE:**
> >
> > [![A flat line at height 0.1 from 0 to 10, and lines at height 0 on both sides. The rectangle under the flat line from 2 to 5 is shaded.](random-variables_files/figure-html/fig-exm-pdf-1.png)](random-variables_files/figure-html/fig-exm-pdf-1.png "Figure 2: The uniform density on the interval from 0 to 10. The shaded area is the probability of a value from 2 to 5")
> >
> > Figure 2: The uniform density on the interval from 0 to 10. The shaded area is the probability of a value from 2 to 5

When a [random variable](#def-random-variable) $X$ takes values in a continuous space $\mathcal{R}(X) \subseteq \mathbb{R}$, its behavior is described by a **[probability density function](#def-pdf)** (PDF) $\mathbb{p}(x) : \mathcal{R}(X) \to \mathbb{R}_+$ satisfying:

$$\int_{\mathcal{R}(X)} \mathbb{p}(x)\,dx = 1
\tag{14}$$

[Probabilities](probability-basics.llms.md#def-probability) are assigned to [subsets](https://morrison-lab.github.io/mcs/chapters/subsets.html#def-subset) $A \subseteq \mathcal{R}(X)$ by integrating the [density](#def-pdf) over that [set](https://morrison-lab.github.io/mcs/chapters/sets.html#def-set):

$$\Pr(X \in A) = \int_{A} \mathbb{p}(x)\,dx
\tag{15}$$

> **NOTE:**
>
> **Theorem 1 (Points have zero probability in continuous distributions)**
>
> For any [continuous random variable](#def-continuous-rv) $X$ and any one [real number](https://morrison-lab.github.io/mcs/chapters/sets.html#def-real-numbers) $a$, the [probability](probability-basics.llms.md#def-probability) that $X$ equals $a$ is zero:
>
> $$\Pr(X = a) = 0
> \tag{16}$$

Why? As Brian Hutchinson notes [\[15\]](#ref-hutchinson2024data471), what is the probability that someone’s height is *exactly* $6.0000000000\dots$ feet? Zero. A single [real number](https://morrison-lab.github.io/mcs/chapters/sets.html#def-real-numbers) has width zero, so the [integral](https://morrison-lab.github.io/mds/measures-integrals.html#def-integral) over a single number is zero.

An [interval](https://morrison-lab.github.io/mcs/chapters/subsets.html#def-interval) of non-zero width can have a non-zero probability. That of an interval around 6 feet is positive if the density is positive near 6:

$$\begin{aligned}
&{\Pr\mathopen{}\left(X \in \mathopen{}\left[6 - \varepsilon, 6 + \varepsilon\right]\mathclose{}\right)\mathclose{}} \\
&= \int_{6-\varepsilon}^{6+\varepsilon} \mathbb{p}(x)\,dx
&& \text{(probability from a density)} \\
&> 0 && \text{(for } \varepsilon> 0 \text{)}
\end{aligned}
\tag{17}$$

> **NOTE:**
>
> **Definition 14 (Density with respect to a measure, Radon–Nikodym derivative)**
>
> Let $\mu$ be a [measure](https://morrison-lab.github.io/mds/measures-measure-spaces.html#def-measure) on the [range of a random variable](#def-range) $X$, written $\mathcal{R}(X)$. A **density with respect to a measure** $\mu$, or **Radon–Nikodym derivative**, of the [distribution](#def-distribution) of $X$ is a non-negative [measurable function](https://morrison-lab.github.io/mds/measures-integrals.html#def-measurable-function) $\mathbb{f}$ on $\mathcal{R}(X)$ whose [Lebesgue integral](https://morrison-lab.github.io/mds/measures-integrals.html#def-integral) against $\mu$, not its [Riemann integral](https://morrison-lab.github.io/mds/calculus-integration.html#def-riemann-integral), over each [measurable set](https://morrison-lab.github.io/mds/measures-measure-spaces.html#def-measurable-set) $A \subseteq \mathcal{R}(X)$ is the [probability](probability-basics.llms.md#def-probability) that $X$ falls in $A$ [\[16, pp. 213, 423\]](#ref-billingsley1995probability), [\[17\]](#ref-wikipedia_radon_nikodym_theorem):
>
> $$\Pr(X \in A) = \int_A \mathbb{f}(x)\,d\mu(x) \tag{18}$$

> **NOTE:**
>
> **Example 13 (A fair die roll and counting measure)**
>
> Let $X$ be the roll of a fair six-sided die, so $\mathcal{R}(X) = {\mathopen{}\left\{1, 2, 3, 4, 5, 6\right\}\mathclose{}}$. Let $\mu$ be the [counting measure](https://morrison-lab.github.io/mds/measures-measure-spaces.html#def-counting-measure) on $\mathcal{R}(X)$. The [constant function](https://morrison-lab.github.io/mds/algebra-polynomials.html#def-constant-function) $\mathbb{f}(x) = \tfrac{1}{6}$ on $\mathcal{R}(X)$ is a [density with respect to](#def-density-measure) $\mu$ of the [distribution](#def-distribution) of $X$. For each [subset](https://morrison-lab.github.io/mcs/chapters/subsets.html#def-subset) $A \subseteq \mathcal{R}(X)$:
>
> $$\begin{aligned}
> \int_A \mathbb{f}(x)\,d\mu(x)
> &= \sum_{x \in A} \tfrac{1}{6}
> && \text{(counting measure: a sum)} \\
> &= \tfrac{\mathopen{}\left|A\right|\mathclose{}}{6}
> && \text{(} A \text{ has } \mathopen{}\left|A\right|\mathclose{} \text{ terms)} \\
> &= \Pr(X \in A)
> && \text{(the six faces are equally likely)}
> \end{aligned}
> \tag{19}$$
>
> The first equality is the [integral with respect to counting measure](https://morrison-lab.github.io/mds/measures-integrals.html#exm-integral-nonneg). For example, $A = {\mathopen{}\left\{5, 6\right\}\mathclose{}}$ gives $\Pr(X \in A) = \tfrac{2}{6} = \tfrac{1}{3}$.

> **NOTE:**
>
> **Proposition 1 (A PMF is a density with respect to counting measure)**
>
> If $X$ is a [discrete random variable](#def-discrete-rv) with [PMF](#def-pmf) $\mathbb{f}_X$, and $\mu$ is the [counting measure](https://morrison-lab.github.io/mds/measures-measure-spaces.html#def-counting-measure) on $\mathcal{R}(X)$, then $\mathbb{f}_X$ is a [density with respect to](#def-density-measure) $\mu$ of the [distribution](#def-distribution) of $X$. [For every](https://morrison-lab.github.io/mcs/chapters/predicates-quantifiers.html#def-universal-quantifier) [subset](https://morrison-lab.github.io/mcs/chapters/subsets.html#def-subset) $A \subseteq \mathcal{R}(X)$:
>
> $$\Pr(X \in A) = \int_A \mathbb{f}_X(x)\,d\mu(x) \tag{20}$$

> **NOTE:**
>
> *Proof*. The [counting measure](https://morrison-lab.github.io/mds/measures-measure-spaces.html#def-counting-measure) is defined on every [subset](https://morrison-lab.github.io/mcs/chapters/subsets.html#def-subset) of $\mathcal{R}(X)$, so every [function](https://morrison-lab.github.io/mcs/chapters/functions.html#def-function) on $\mathcal{R}(X)$ is [measurable](https://morrison-lab.github.io/mds/measures-integrals.html#def-measurable-function). Each value of $\mathbb{f}_X$ is a [probability](probability-basics.llms.md#def-probability), so $\mathbb{f}_X$ is non-negative. The [range](#def-range) $\mathcal{R}(X)$ is [countable](https://morrison-lab.github.io/mcs/chapters/cardinality.html#def-countable-set), because $X$ is [discrete](#def-discrete-rv), so each $A \subseteq \mathcal{R}(X)$ is countable too, and the [event](probability-basics.llms.md#def-event) ${\mathopen{}\left\{X \in A\right\}\mathclose{}}$ is the [union](https://morrison-lab.github.io/mcs/chapters/set-operations.html#def-union) of the [disjoint](https://morrison-lab.github.io/mcs/chapters/set-operations.html#def-disjoint-sets) events ${\mathopen{}\left\{X = x\right\}\mathclose{}}$ for $x \in A$:
>
> $$\begin{aligned}
> \Pr(X \in A)
> &= \sum_{x \in A} \Pr(X = x)
> && \text{(countable additivity)} \\
> &= \sum_{x \in A} \mathbb{f}_X(x)
> && \text{(definition of the PMF)} \\
> &= \int_A \mathbb{f}_X(x)\,d\mu(x)
> && \text{(counting measure: a sum)}
> \end{aligned}
> \tag{21}$$
>
> The first equality is [countable additivity](https://morrison-lab.github.io/mds/measures-additivity.html#def-countable-additivity), and the last is the [integral with respect to counting measure](https://morrison-lab.github.io/mds/measures-integrals.html#exm-integral-nonneg).

> **NOTE:**
>
> **Example 14 (The number of heads, integrated against counting measure)**
>
> For the number of heads $X$ in two fair coin flips, with the [PMF](#def-pmf) $\mathbb{f}_X$ of [Example 10](#exm-pmf), let $\mu$ be the [counting measure](https://morrison-lab.github.io/mds/measures-measure-spaces.html#def-counting-measure) on $\mathcal{R}(X) = {\mathopen{}\left\{0, 1, 2\right\}\mathclose{}}$. For $A = {\mathopen{}\left\{1, 2\right\}\mathclose{}}$:
>
> $$\begin{aligned}
> \Pr(X \in {\mathopen{}\left\{1, 2\right\}\mathclose{}})
> &= \int_{{\mathopen{}\left\{1, 2\right\}\mathclose{}}} \mathbb{f}_X(x)\,d\mu(x)
> && \text{(the PMF is a density)} \\
> &= \mathbb{f}_X(1) + \mathbb{f}_X(2)
> && \text{(counting measure: a sum)} \\
> &= \tfrac{1}{2} + \tfrac{1}{4}
> && \text{(the PMF of the number of heads)} \\
> &= \tfrac{3}{4}
> && \text{(add)}
> \end{aligned}
> \tag{22}$$
>
> The first equality is [Proposition 1](#prp-pmf-density-counting), and the third uses the PMF values in [Example 10](#exm-pmf).

> **NOTE:**
>
> *Remark 3* (PMFs and PDFs differ in the reference measure).
>
> A [PDF](#def-pdf) plays the role of a [PMF](#def-pmf) with [Lebesgue measure](https://morrison-lab.github.io/mds/measures-measure-spaces.html#def-lebesgue-measure) in place of [counting measure](https://morrison-lab.github.io/mds/measures-measure-spaces.html#def-counting-measure): [Definition 11](#def-pdf) [integrates](https://morrison-lab.github.io/mds/measures-integrals.html#def-integral) it with $dx$. [Definition 14](#def-density-measure) uses the [Lebesgue integral](https://morrison-lab.github.io/mds/measures-integrals.html#def-integral), because the [Riemann integral](https://morrison-lab.github.io/mds/calculus-integration.html#def-riemann-integral) has no version against counting measure. Against counting measure, the Lebesgue integral of a non-negative $\mathbb{f}$ over $A$ adds up the values of $\mathbb{f}$ on $A$, which is how a PMF gives $\Pr(X \in A)$. Against Lebesgue measure, the Lebesgue integral of a non-negative $\mathbb{f}$ over $[a, b]$ agrees with its Riemann integral whenever $\mathbb{f}$ has one ([mds](https://morrison-lab.github.io/mds/measures-integrals.html#rem-integral-nonneg-lower-sums)), so [Definition 11](#def-pdf) gives the same values with either one. If the [CDF](cumulative-distributions.llms.md#def-cdf) $\mathbb{F}$ of a [random variable](#def-random-variable) is [absolutely continuous](https://en.wikipedia.org/wiki/Absolute_continuity), then $\mathbb{F}'$ is a [Radon–Nikodym derivative](#def-density-measure) of its [distribution](#def-distribution) against Lebesgue measure [\[16, p. 423\]](#ref-billingsley1995probability). So a PMF and a PDF are both [densities with respect to a measure](#def-density-measure), for different reference measures. Because the two share that role, these notes let $\mathbb{f}_X$ [denote](https://morrison-lab.github.io/mcs/chapters/expressions-algorithms.html#def-denotes) either one, and the [joint-distribution form of Fubini–Tonelli](fubini-tonelli.llms.md#cor-fubini-joint) holds for a PMF, a PDF, and a density-mass [function](https://morrison-lab.github.io/mcs/chapters/functions.html#def-function) alike.

> **NOTE:**
>
> **Theorem 2 (A density is not unique)**
>
> Let $\mathbb{f}$ be a [density](#def-pdf) of a [continuous random variable](#def-continuous-rv) $X$. Let $g$ be a non-negative [function](https://morrison-lab.github.io/mcs/chapters/functions.html#def-function) that differs from $\mathbb{f}$ at only [finitely many](https://morrison-lab.github.io/mcs/chapters/cardinality.html#def-finite-set) [inputs](https://morrison-lab.github.io/mcs/chapters/functions.html#def-argument). Then $g$ is also a density of $X$:
>
> $${\Pr\mathopen{}\left(X \in \mathopen{}\left[a, b\right]\mathclose{}\right)\mathclose{}} = \int_a^b g(x)\,dx \quad \forall a \le b \tag{23}$$

> **NOTE:**
>
> *Proof*. The [difference](https://morrison-lab.github.io/mds/algebra-basics.html#def-signed-difference) $g - \mathbb{f}$ is $0$ at all but [finitely many](https://morrison-lab.github.io/mcs/chapters/cardinality.html#def-finite-set) [inputs](https://morrison-lab.github.io/mcs/chapters/functions.html#def-argument). So for $a \le b$:
>
> $$\begin{aligned}
> &\int_a^b g(x)\,dx \\
> &\quad = \int_a^b \mathbb{f}(x)\,dx + \int_a^b \mathopen{}\left(g(x) - \mathbb{f}(x)\right)\mathclose{}\,dx
> && \text{(linearity of the integral)} \\
> &\quad = \int_a^b \mathbb{f}(x)\,dx + 0
> && \text{(} g - \mathbb{f}\text{ integrates to 0)} \\
> &\quad = {\Pr\mathopen{}\left(X \in \mathopen{}\left[a, b\right]\mathclose{}\right)\mathclose{}}
> && \text{(} \mathbb{f}\text{ is a density of } X \text{)}
> \end{aligned}
> \tag{24}$$
>
> The second equality holds because a [function](https://morrison-lab.github.io/mcs/chapters/functions.html#def-function) that is 0 at all but finitely many inputs has [integral](https://morrison-lab.github.io/mds/measures-integrals.html#def-integral) 0.
>
> Together with $g \ge 0$, this is [Definition 11](#def-pdf) for $g$.

> **NOTE:**
>
> *Remark*. So the value of a [density](#def-pdf) at a single point carries no [probability](probability-basics.llms.md#def-probability) by itself. These notes use the version that is [continuous](https://morrison-lab.github.io/mds/calculus-integration.html#def-continuous) wherever possible.

> **NOTE:**
>
> **Theorem 3 (Some continuous random variables have no density)**
>
> There is a [continuous random variable](#def-continuous-rv) $X$ that has no [probability density function](#def-pdf). The [probability](probability-basics.llms.md#def-probability) ${\Pr\mathopen{}\left(X = x\right)\mathclose{}}$ of each single value $x$ is zero. But [for every](https://morrison-lab.github.io/mcs/chapters/predicates-quantifiers.html#def-universal-quantifier) nonnegative [function](https://morrison-lab.github.io/mcs/chapters/functions.html#def-function) $\mathbb{f}$, there is an [interval](https://morrison-lab.github.io/mcs/chapters/subsets.html#def-interval) $[a, b]$ whose probability is not the [integral](https://morrison-lab.github.io/mds/measures-integrals.html#def-integral) of $\mathbb{f}$ over it:
>
> $$\begin{aligned}
> &\text{for every } x \in \mathbb{R}:
> && {\Pr\mathopen{}\left(X = x\right)\mathclose{}} = 0 \\
> &\text{for every } \mathbb{f}\ge 0 \text{, there are } a \le b \text{ with:}
> && {\Pr\mathopen{}\left(X \in \mathopen{}\left[a, b\right]\mathclose{}\right)\mathclose{}} \ne \int_a^b \mathbb{f}(x)\,dx
> \end{aligned}
> \tag{25}$$

> **NOTE:**
>
> *Remark*. The [proof](https://morrison-lab.github.io/mcs/chapters/direct-proof.html#def-proof) needs [measure](https://morrison-lab.github.io/mds/measures-measure-spaces.html#def-measure) theory beyond these notes. The standard example is the [Cantor distribution](https://en.wikipedia.org/wiki/Cantor_distribution), which puts no [probability](probability-basics.llms.md#def-probability) on any single point, but puts all of its probability on a [set](https://morrison-lab.github.io/mcs/chapters/sets.html#def-set) of total length 0, so any candidate [density](#def-pdf) would integrate to 0 over a set of probability 1.
>
> Every [continuous random variable](#def-continuous-rv) in these notes also has a [probability density function](#def-pdf). Continuous random variables without a density do not arise in applications.

# 5 Gaussian and exponential distributions

> **NOTE:**
>
> **Definition 15 (Normal distribution (Gaussian distribution))** A [random variable](#def-random-variable) $X$ has the **normal [distribution](#def-distribution)** (or **Gaussian distribution**) with mean parameter $\mu\in \mathbb{R}$ and variance parameter $\sigma^2> 0$, written $X \sim {\operatorname{N}\mathopen{}\left(\mu, \sigma^2\right)\mathclose{}}$ [\[18\]](#ref-wikipedia_normal_distribution), if $X$ is [continuous](#def-continuous-rv) with [density](#def-pdf):
>
> $$\mathbb{p}(X=x) \stackrel{\text{def}}{=}\frac{1}{\sigma\sqrt{2\pi}} \text{e}^{-\frac{(x-\mu)^2}{2\sigma^2}}, \quad x \in \mathbb{R}$$

> **NOTE:**
>
> **Example 15 (Normal densities at their centers)**
>
> For $X \sim {\operatorname{N}\mathopen{}\left(0, 1\right)\mathclose{}}$, the [density](#def-pdf) at $x = 0$ is:
>
> $$\begin{aligned}
> \mathbb{p}(X=0)
> &= \frac{1}{1 \cdot\sqrt{2\pi}} \text{e}^{-\frac{(0-0)^2}{2 \cdot 1}}
> && \text{(normal density with } \mu= 0, \sigma^2= 1 \text{)} \\
> &= \frac{1}{\sqrt{2\pi}}
> && \text{(} \text{e}^0 = 1 \text{)} \\
> &\approx 0.399
> && \text{(evaluate)}
> \end{aligned}$$
>
> For $X \sim {\operatorname{N}\mathopen{}\left(0, 0.1^2\right)\mathclose{}}$, the same calculation gives $\mathbb{p}(X=0) = 1 / (0.1\sqrt{2\pi}) \approx 3.99$, a density greater than 1.

> **NOTE:**
>
> *Remark*. A [density](#def-pdf) is not a [probability](probability-basics.llms.md#def-probability): it can exceed 1, as the second density in [Example 15](#exm-normal) does.

> **NOTE:**
>
> **Theorem 4 (The normal density integrates to 1)**
>
> If $X$ has the [Gaussian distribution](#def-normal) ${\operatorname{N}\mathopen{}\left(\mu, \sigma^2\right)\mathclose{}}$, then the [density](#def-pdf) of $X$ [integrates](https://morrison-lab.github.io/mds/measures-integrals.html#def-integral) to $1$ over $\mathbb{R}$:
>
> $$\int_{-\infty}^{\infty} \frac{1}{\sigma\sqrt{2\pi}} \text{e}^{-\frac{(x-\mu)^2}{2\sigma^2}}\,dx = 1
> \tag{26}$$

> **NOTE:**
>
> **Theorem 5 (The mean and variance of the normal distribution)**
>
> If $X \sim {\operatorname{N}\mathopen{}\left(\mu, \sigma^2\right)\mathclose{}}$ ([Definition 15](#def-normal)), then the [mean](expectation.llms.md#def-expectation) of $X$ is $\mu$, and its [variance](variance-covariance.llms.md#def-variance) is $\sigma^2$:
>
> $$\begin{aligned}
> {\mathbb{E}\mathopen{}\left[X\right]\mathclose{}} &= \mu\\
> {\operatorname{Var}\mathopen{}\left(X\right)\mathclose{}} &= \sigma^2
> \end{aligned}
> \tag{27}$$

> **NOTE:**
>
> *Remark*. The [proofs](https://morrison-lab.github.io/mcs/chapters/direct-proof.html#def-proof) of these two [theorems](https://morrison-lab.github.io/mcs/chapters/direct-proof.html#def-theorem) evaluate three [integrals](https://morrison-lab.github.io/mds/measures-integrals.html#def-integral) by calculus: the total of the [density](#def-pdf), the mean integral and the variance integral. The total is the Gaussian integral. This page omits the proofs [\[19\]](#ref-CaseBerg01). These facts are where the parameters’ names come from.

> **NOTE:**
>
> **Theorem 6 (The maximum of the Gaussian density)** If $X \sim {\operatorname{N}\mathopen{}\left(\mu, \sigma^2\right)\mathclose{}}$ ([Gaussian distribution](random-variables.llms.md#def-normal)), then its [density](random-variables.llms.md#def-pdf) is largest at $x = \mu$, where it equals:
>
> $$\max_x \mathbb{p}(X=x) = \frac{1}{\sigma\sqrt{2\pi}}$$

> **NOTE:**
>
> *Proof*. For each $x \in \mathbb{R}$, the quantity $u(x) \stackrel{\text{def}}{=}(x-\mu)^2 / (2\sigma^2)$ is at least $0$, and it equals $0$ only at $x = \mu$. The factor $\text{e}^{-u(x)}$ of the [density](random-variables.llms.md#def-pdf) is at most $1$:
>
> $$\begin{aligned}
> -u(x)
> &\le 0
> && \text{(a square is non-negative, and } 2\sigma^2> 0 \text{)} \\
> \text{e}^{-u(x)}
> &\le \text{e}^{0}
> && \text{(} \text{e}^t \text{ is increasing in } t \text{)} \\
> &= 1
> && \text{(} \text{e}^0 = 1 \text{)}
> \end{aligned}$$
>
> Multiplying both sides by $1 / (\sigma\sqrt{2\pi}) > 0$ keeps their order:
>
> $$\begin{aligned}
> \mathbb{p}(X=x)
> &= \frac{1}{\sigma\sqrt{2\pi}} \text{e}^{-u(x)}
> && \text{(Gaussian density)} \\
> &\le \frac{1}{\sigma\sqrt{2\pi}}
> && \text{(} \text{e}^{-u(x)} \le 1 \text{)}
> \end{aligned}$$
>
> Equality holds at $x = \mu$, where $u(x) = 0$, so the density peaks there.

> **NOTE:**
>
> **Example 16 (The peak of the Gaussian density grows as the standard deviation shrinks)** By [Theorem 6](#thm-normal-density-max), the peak of the [density](random-variables.llms.md#def-pdf) of ${\operatorname{N}\mathopen{}\left(0, \sigma^2\right)\mathclose{}}$ is $1 / (\sigma\sqrt{2\pi})$. [Figure 3](#fig-normal-density-max) marks each peak for [standard deviations](variance-covariance.llms.md#def-sd) $0.5$, $1$ and $2$.
>
> Show code
>
> ``` downlit
> sds <- c(0.5, 1, 2)
> x_grid <- seq(-6, 6, length.out = 400)
> sd_label <- latex2exp::TeX("$\\sigma$")
> density_label <- "Density"
>
> normal_curves <-
>   dplyr::tibble(sd = sds) |>
>   dplyr::reframe(.by = sd, x = x_grid) |>
>   dplyr::mutate(
>     density = dnorm(x, mean = 0, sd = sd),
>     sd = factor(sd)
>   )
>
> normal_peaks <-
>   dplyr::tibble(sd = sds) |>
>   dplyr::mutate(
>     peak = 1 / (sd * sqrt(2 * pi)),
>     sd = factor(sd)
>   )
>
> normal_plot <-
>   normal_curves |>
>   ggplot2::ggplot() +
>   ggplot2::aes(x = x, y = density, col = sd) +
>   ggplot2::geom_line() +
>   ggplot2::geom_point(
>     data = normal_peaks,
>     ggplot2::aes(x = 0, y = peak)
>   ) +
>   ggplot2::labs(col = sd_label, y = density_label) +
>   ggplot2::theme(legend.position = "bottom")
>
> print(normal_plot)
> ```
>
> > **NOTE:**
> >
> > [![Three Gaussian curves; narrower ones peak higher.](random-variables_files/figure-html/fig-normal-density-max-1.png)](random-variables_files/figure-html/fig-normal-density-max-1.png "Figure 3: Gaussian densities, with each peak marked")
> >
> > Figure 3: Gaussian densities, with each peak marked
>
> As $\sigma \to 0$, the peak $1 / (\sigma\sqrt{2\pi})$ grows indefinitely, so a density can exceed $1$.

> **NOTE:**
>
> **Definition 16 (Standard normal distribution)** The **standard normal distribution** is the [normal distribution](#def-normal) with mean parameter 0 and [variance](variance-covariance.llms.md#def-variance) parameter 1 [\[20\]](#ref-wiktionary_standard_normal_distribution). We [denote](https://morrison-lab.github.io/mcs/chapters/expressions-algorithms.html#def-denotes) that a [random variable](#def-random-variable) $Z$ follows it by:
>
> $$Z \sim {\operatorname{N}\mathopen{}\left(0, 1\right)\mathclose{}}.
> \tag{28}$$

> **NOTE:**
>
> **Example 17 (Half of a standard normal lies below 0)**
>
> If $Z$ has the [standard normal distribution](#def-std-normal), its [density](#def-pdf) $\mathbb{p}(Z=z) = \frac{1}{\sqrt{2\pi}} \text{e}^{-z^2/2}$ takes the same value at $z$ and $-z$, so $\Pr(Z \le 0) = \Pr(Z \ge 0)$. Those two [probabilities](probability-basics.llms.md#def-probability) [sum](https://morrison-lab.github.io/mds/algebra-sums.html#def-summation) to 1, because $\Pr(Z = 0) = 0$ for a [continuous](#def-continuous-rv) $Z$, so each is $\tfrac{1}{2}$.

> **NOTE:**
>
> **Definition 17 (Exponential distribution)**
>
> A [random variable](#def-random-variable) $T$ has the **exponential [distribution](#def-distribution)** with [rate](distributions.llms.md#def-event-rate) ${\lambda}> 0$ [\[21\]](#ref-wikipedia_exponential_distribution), [\[22\]](#ref-wiktionary_exponential_distribution) if $T$ is [continuous](#def-continuous-rv) with [density](#def-pdf):
>
> $$\mathbb{f}(t) \stackrel{\text{def}}{=}\begin{cases}
> {\lambda}\text{e}^{-{\lambda}t}, & t \ge 0 \\
> 0, & t < 0
> \end{cases}
> \tag{29}$$

> **NOTE:**
>
> **Example 18 (Probability of an event within one time unit)**
>
> Let $T$ be [exponential with rate](#def-exponential) ${\lambda}$. The [probability](probability-basics.llms.md#def-probability) that $T$ falls in $\mathopen{}\left[0, 1\right]\mathclose{}$ is:
>
> $$\begin{aligned}
> {\Pr\mathopen{}\left(T \in \mathopen{}\left[0, 1\right]\mathclose{}\right)\mathclose{}}
> &= \int_0^1 {\lambda}\text{e}^{-{\lambda}t}\,dt
> && \text{(definition of a density)} \\
> &= \mathopen{}\left[-\text{e}^{-{\lambda}t}\right]\mathclose{}_{t=0}^{1}
> && \text{(antiderivative of } {\lambda}\text{e}^{-{\lambda}t} \text{)} \\
> &= 1 - \text{e}^{-{\lambda}}
> && \text{(evaluate at the bounds)}
> \end{aligned}
> \tag{30}$$
>
> With ${\lambda}= 0.5$, for example, ${\Pr\mathopen{}\left(T \in \mathopen{}\left[0, 1\right]\mathclose{}\right)\mathclose{}} = 1 - \text{e}^{-0.5} \approx 0.393$. [Figure 4](#fig-exm-exponential) shows that [density](#def-pdf), and the shaded area is this probability.
>
> Show code
>
> ``` downlit
> exponential_density <-
>   dplyr::tibble(time = 0:200 / 20) |>
>   dplyr::mutate(density = dexp(time, rate = 0.5))
>
> shaded_part <-
>   exponential_density |>
>   dplyr::filter(time <= 1)
>
> time_label <- "Time (t)"
> density_label <- "Density"
>
> exponential_plot <-
>   exponential_density |>
>   ggplot2::ggplot() +
>   ggplot2::aes(
>     x = time,
>     y = density
>   ) +
>   ggplot2::geom_area(
>     data = shaded_part,
>     fill = "steelblue",
>     alpha = 0.4
>   ) +
>   ggplot2::geom_line() +
>   ggplot2::labs(
>     x = time_label,
>     y = density_label
>   )
>
> print(exponential_plot)
> ```
>
> > **NOTE:**
> >
> > [![A curve that starts at height 0.5 at time 0 and falls toward 0 as time grows. The area under the curve from 0 to 1 is shaded.](random-variables_files/figure-html/fig-exm-exponential-1.png)](random-variables_files/figure-html/fig-exm-exponential-1.png "Figure 4: The exponential density with rate 0.5. The shaded area is the probability of a value from 0 to 1")
> >
> > Figure 4: The exponential density with rate 0.5. The shaded area is the probability of a value from 0 to 1

# 6 Kernels, normalizing constants, and modes

> **NOTE:**
>
> **Definition 18 (Kernel of a density)** A **kernel** of a [density](#def-pdf) $\mathbb{f}$ is a [function](https://morrison-lab.github.io/mcs/chapters/functions.html#def-function) $g \ge 0$ that equals the density up to a constant factor $c > 0$ that does not depend on $x$:
>
> $$\mathbb{f}(x) = c \, g(x) \quad \forall x
> \tag{31}$$

> **NOTE:**
>
> **Example 19 (A kernel of a density that rises in a straight line)** Let $\mathbb{f}(x) = 2x$ for $x \in \mathopen{}\left[0, 1\right]\mathclose{}$, and $\mathbb{f}(x) = 0$ otherwise. The [function](https://morrison-lab.github.io/mcs/chapters/functions.html#def-function) $\mathbb{f}$ is a [density](#def-pdf), because the triangle under it has area $\frac{1}{2} \cdot 1 \cdot 2 = 1$. Let $g(x) = x$ for $x \in \mathopen{}\left[0, 1\right]\mathclose{}$, and $g(x) = 0$ otherwise. Then $g$ is a [kernel](#def-kernel) of $\mathbb{f}$, with $c = 2$:
>
> $$\mathbb{f}(x) = 2 \, g(x) \quad \forall x
> \tag{32}$$
>
> [Figure 5](#fig-kernel-linear) shows both. The kernel has the shape of the density, but the area under it is $\frac{1}{2}$, not $1$.
>
> > **NOTE:**
> >
> > Show code
> >
> > ``` downlit
> > curves <- tibble::tribble(
> >   ~`Function`, ~`Value of x`, ~`Height of the function`,
> >   "Density", -0.5, 0,
> >   "Density", 0, 0,
> >   "Density", 1, 2,
> >   "Density", 1, 0,
> >   "Density", 1.5, 0,
> >   "Kernel", -0.5, 0,
> >   "Kernel", 0, 0,
> >   "Kernel", 1, 1,
> >   "Kernel", 1, 0,
> >   "Kernel", 1.5, 0
> > )
> > curve_colors <- c(
> >   "Density" = "#0072B2",
> >   "Kernel" = "#D55E00"
> > )
> > curve_types <- c(
> >   "Density" = "solid",
> >   "Kernel" = "dashed"
> > )
> > curves |>
> >   ggplot2::ggplot() +
> >   ggplot2::aes(
> >     x = `Value of x`,
> >     y = `Height of the function`,
> >     color = `Function`,
> >     linetype = `Function`
> >   ) +
> >   ggplot2::geom_path(linewidth = 1) +
> >   ggplot2::scale_color_manual(values = curve_colors) +
> >   ggplot2::scale_linetype_manual(values = curve_types) +
> >   ggplot2::theme_bw() +
> >   ggplot2::theme(legend.position = "bottom")
> > ```
> >
> > [![Two curves against x from -0.5 to 1.5. Both are 0 outside the interval from 0 to 1. Inside it, the density, a solid blue line, rises in a straight line from 0 to 2, and the kernel, a dashed orange line, rises in a straight line from 0 to 1.](random-variables_files/figure-html/kernel-linear-plot-1.png)](random-variables_files/figure-html/kernel-linear-plot-1.png "Figure 5: The density \mathbb{f}(x) = 2x on \mathopen{}\left[0, 1\right]\mathclose{} is twice as high as its kernel g(x) = x everywhere.")
> >
> > Figure 5: The [density](#def-pdf) $\mathbb{f}(x) = 2x$ on $\mathopen{}\left[0, 1\right]\mathclose{}$ is twice as high as its [kernel](#def-kernel) $g(x) = x$ everywhere.

> **NOTE:**
>
> **Definition 19 (Normalizing constant of a density)**
>
> Let $g$ be a [kernel of a density](#def-kernel) $\mathbb{f}$. The **normalizing constant** of $g$ is the constant $c > 0$ with:
>
> $$\mathbb{f}(x) = c \, g(x) \quad \forall x
> \tag{33}$$

> **NOTE:**
>
> **Theorem 7 (The normalizing constant makes the density integrate to 1)**
>
> If $g$ is a [kernel of a density](#def-kernel) $\mathbb{f}$, then its [normalizing constant](#def-normalizing-constant) $c$ is the [reciprocal](https://morrison-lab.github.io/mcs/chapters/sets.html#def-reciprocal) of the [integral](https://morrison-lab.github.io/mds/measures-integrals.html#def-integral) of $g$:
>
> $$c = \frac{1}{\int_{-\infty}^{\infty} g(x)\,dx} \tag{34}$$

> **NOTE:**
>
> *Proof*. A [density](#def-pdf) integrates to 1 over the whole line. So:
>
> $$\begin{aligned}
> 1
> &= \int_{-\infty}^{\infty} \mathbb{f}(x)\,dx
> && \text{(a density integrates to 1)} \\
> &= \int_{-\infty}^{\infty} c\, g(x)\,dx
> && \text{(}\href{#def-normalizing-constant}{\text{Definition~19}}\text{)} \\
> &= c \int_{-\infty}^{\infty} g(x)\,dx
> && \text{(constant factor out of the integral)}
> \end{aligned}
> \tag{35}$$
>
> Dividing by $\int_{-\infty}^{\infty} g(x)\,dx$ gives [Equation 34](#eq-normalizing-constant-formula).

> **NOTE:**
>
> **Definition 20 (Mode of a density or mass function)**
>
> Let $X$ be a [random variable](#def-random-variable) with [density](#def-pdf) or [mass function](#def-pmf) $\mathbb{f}$. The **modes** of $\mathbb{f}$ are the [elements](https://morrison-lab.github.io/mcs/chapters/sets.html#def-element) of the [argmax](https://morrison-lab.github.io/mds/algebra-basics.html#def-argmax) of $\mathbb{f}$ over the [range](#def-range) of $X$:
>
> $${\operatorname{mode}\mathopen{}\left(\mathbb{f}\right)\mathclose{}} = \arg \max_{x \in \mathcal{R}(X)} \mathbb{f}(x) \tag{36}$$
>
> A **mode** of $\mathbb{f}$ is an element of ${\operatorname{mode}\mathopen{}\left(\mathbb{f}\right)\mathclose{}}$.

> **NOTE:**
>
> *Remark 4* (A mode belongs to a density, not to a random variable).
>
> A [mode](#def-mode) is a property of a [density](#def-pdf) or [mass function](#def-pmf), so “the mode of $X$” is shorthand for the mode of a chosen density of $X$.
>
> Two [densities](#def-pdf) of the same [random variable](#def-random-variable) can differ on a [set](https://morrison-lab.github.io/mcs/chapters/sets.html#def-set) of [probability](probability-basics.llms.md#def-probability) zero, and then they can have different [modes](#def-mode). A change of variables also moves the mode, because the density of a transformed variable includes a Jacobian factor.
>
> The [expectation](expectation.llms.md#def-expectation) of $X$ is different: it depends only on the [distribution](#def-distribution) of $X$, so every density of $X$ gives the same value.

> **NOTE:**
>
> **Theorem 8 (A density and its kernel have the same modes)**
>
> If $g$ is a [kernel](#def-kernel) of the [density function](#def-pdf) $\mathbb{f}$ of a [random variable](#def-random-variable) $X$, then the [modes](#def-mode) of $\mathbb{f}$ are the [elements](https://morrison-lab.github.io/mcs/chapters/sets.html#def-element) of the [argmax](https://morrison-lab.github.io/mds/algebra-basics.html#def-argmax) of $g$ over the [range](#def-range) of $X$:
>
> $${\operatorname{mode}\mathopen{}\left(\mathbb{f}\right)\mathclose{}} = \arg \max_{x \in \mathcal{R}(X)} g(x) \tag{37}$$

> **NOTE:**
>
> *Proof*. Because $g$ is a [kernel](#def-kernel) of $\mathbb{f}$, $\mathbb{f}$ is a positive multiple $c\, g$ of $g$. So:
>
> $$\begin{aligned}
> {\operatorname{mode}\mathopen{}\left(\mathbb{f}\right)\mathclose{}}
> &= \arg \max_{x \in \mathcal{R}(X)} \mathbb{f}(x)
> && \text{(definition of the modes)} \\
> &= \arg \max_{x \in \mathcal{R}(X)} c\, g(x)
> && \text{(} g \text{ is a kernel of } \mathbb{f}\text{)} \\
> &= \arg \max_{x \in \mathcal{R}(X)} g(x)
> && \text{(positive multiple)}
> \end{aligned}
> \tag{38}$$
>
> The last equality is [the theorem that a positive multiple has the same argmax](https://morrison-lab.github.io/mds/algebra-basics.html#thm-argmax-positive-multiple).

> **NOTE:**
>
> **Example 20 (The kernel, normalizing constant, and mode of an exponential density)**
>
> The [exponential density with rate](#def-exponential) ${\lambda}$ is $\mathbb{f}(t) = {\lambda}\text{e}^{-{\lambda}t}$ for $t \ge 0$, and $\mathbb{f}(t) = 0$ for $t < 0$. Its [kernel](#def-kernel) is $g(t) = \text{e}^{-{\lambda}t}$ for $t \ge 0$, and $g(t) = 0$ for $t < 0$. The [normalizing constant](#def-normalizing-constant) is:
>
> $$\begin{aligned}
> c
> &= \frac{1}{\int_0^{\infty} \text{e}^{-{\lambda}t}\,dt}
> && \text{(}\href{#thm-normalizing-constant-formula}{\text{Theorem~7}}\text{)} \\
> &= \frac{1}{\mathopen{}\left[-\text{e}^{-{\lambda}t}/{\lambda}\right]\mathclose{}_0^{\infty}}
> && \text{(antiderivative of } \text{e}^{-{\lambda}t} \text{)} \\
> &= \frac{1}{1/{\lambda}}
> && \text{(evaluate at } \infty \text{ and } 0 \text{)} \\
> &= {\lambda}
> && \text{(simplify)}
> \end{aligned}
> \tag{39}$$
>
> The kernel is largest at time 0. The [density](#def-pdf) is a positive multiple of the kernel, so [the two share their modes](#thm-kernel-same-mode). The [mode](#def-mode) of $\mathbb{f}$ is therefore 0.
>
> [Figure 6](#fig-kernel-exponential) shows both for ${\lambda}= 2$.
>
> Show code
>
> ``` downlit
> curve_names <- c("Density", "Kernel")
>
> exponential_curves <-
>   tidyr::expand_grid(
>     time = 0:150 / 50,
>     curve = curve_names
>   ) |>
>   dplyr::mutate(
>     kernel = exp(-2 * time),
>     height = dplyr::if_else(
>       curve == "Density",
>       2 * kernel,
>       kernel
>     )
>   )
>
> curve_colors <- c(
>   "Density" = "#0072B2",
>   "Kernel" = "#D55E00"
> )
> time_label <- "Time (t)"
> height_label <- "Height"
> curve_label <- "Function"
>
> kernel_plot <-
>   exponential_curves |>
>   ggplot2::ggplot() +
>   ggplot2::aes(
>     x = time,
>     y = height,
>     color = curve,
>     linetype = curve
>   ) +
>   ggplot2::geom_line(linewidth = 1) +
>   ggplot2::scale_color_manual(values = curve_colors) +
>   ggplot2::labs(
>     x = time_label,
>     y = height_label,
>     color = curve_label,
>     linetype = curve_label
>   ) +
>   ggplot2::theme(legend.position = "bottom")
>
> print(kernel_plot)
> ```
>
> > **NOTE:**
> >
> > [![Two curves against time from 0 to 3. Both fall toward 0. The density, a solid blue line, starts at 2. The kernel, a dashed orange line, starts at 1.](random-variables_files/figure-html/fig-kernel-exponential-1.png)](random-variables_files/figure-html/fig-kernel-exponential-1.png "Figure 6: The exponential density with rate 2 and its kernel. Both are highest at time 0, and the density is twice as high everywhere")
> >
> > Figure 6: The exponential density with rate 2 and its kernel. Both are highest at time 0, and the density is twice as high everywhere

> **TIP:**
>
> Hutchinson’s [Probability Refresher](https://facultyweb.cs.wwu.edu/~hutchib2/video_lectures/data371/#probability_refresher) (27 min) covers [probability mass functions](#def-pmf) and [probability density functions](#def-pdf) [\[23\]](#ref-hutchinson_wwu_ml_videos). The login for the video site is posted [on Canvas](https://wwu.instructure.com/courses/1906010/modules#module_3922392).

> **NOTE:**
>
> 5MinuteAI explains [discrete random variables](https://www.youtube.com/watch?v=STcqHZyPRI8) and [continuous random variables](https://www.youtube.com/watch?v=xP6uYaU-E0Y) in five minutes each, following the University of Washington’s CSE 312 [\[24\]](#ref-fiveminuteai_probstat).

# 7 Further reading

> **TIP:**
>
> Evans and Rosenthal’s free textbook [\[25\]](#ref-evans2010probability) covers [random variables](#def-random-variable) in Chapter 2.

> **TIP:**
>
> - [MATH 441, Probability](https://catalog.wwu.edu/preview_course_nopop.php?catoid=23&coid=164374) covers [discrete](#def-discrete-rv) and [continuous random variables](#def-continuous-rv), [moment generating functions](moments.llms.md#def-mgf), [joint distributions](joint-conditional.llms.md#def-joint-distribution), and the [normal](#def-normal), chi-square, [gamma](distributions.llms.md#def-gamma), t, and F [distributions](#def-distribution), with an emphasis on theory.

# Definitions on this page

- [Definition 1 (Random variable)](#def-random-variable)
- [Definition 2 (Range of a random variable)](#def-range)
- [Definition 3 (Discrete random variable)](#def-discrete-rv)
- [Definition 4 (Continuous random variable)](#def-continuous-rv)
- [Definition 5 (Realization (observed value))](#def-realization)
- [Definition 6 (Stochastic process, random process)](#def-stochastic-process)
- [Definition 7 (Distribution, probability distribution)](#def-distribution)
- [Definition 8 (Integral against a distribution)](#def-distribution-integral)
- [Definition 9 (Probability mass function (PMF))](#def-pmf)
- [Definition 10 (Bernoulli distribution)](#def-bernoulli)
- [Definition 11 (Probability density function (PDF))](#def-pdf)
- [Definition 12 (Uniform distribution on a set)](#def-uniform-set)
- [Definition 13 (Uniform distribution on an interval)](#def-uniform)
- [Definition 14 (Density with respect to a measure, Radon–Nikodym derivative)](#def-density-measure)
- [Definition 15 (Normal distribution (Gaussian distribution))](#def-normal)
- [Definition 16 (Standard normal distribution)](#def-std-normal)
- [Definition 17 (Exponential distribution)](#def-exponential)
- [Definition 18 (Kernel of a density)](#def-kernel)
- [Definition 19 (Normalizing constant of a density)](#def-normalizing-constant)
- [Definition 20 (Mode of a density or mass function)](#def-mode)

# References

\[1\]

Wikipedia contributors, “Random variable — Wikipedia, the free encyclopedia.” 2026. Available: <https://en.wikipedia.org/wiki/Random_variable>

\[2\]

Wiktionary contributors, “Random variable — Wiktionary, the free dictionary.” 2026. Available: <https://en.wiktionary.org/wiki/random_variable>

\[3\]

R. J. Adler and J. E. Taylor, *Random fields and geometry*. New York: Springer, 2009. doi: [10.1007/978-0-387-48116-6](https://doi.org/10.1007/978-0-387-48116-6).

\[4\]

D. Stirzaker, *Stochastic processes and models*. Oxford: Oxford University Press, 2005. Available: <https://global.oup.com/academic/product/stochastic-processes-and-models-9780198568131>

\[5\]

O. Kallenberg, *Foundations of modern probability*, 2nd ed. New York: Springer, 2002. doi: [10.1007/978-1-4757-4015-8](https://doi.org/10.1007/978-1-4757-4015-8).

\[6\]

Wiktionary contributors, “Stochastic process — Wiktionary, the free dictionary.” 2026. Available: <https://en.wiktionary.org/wiki/stochastic_process>

\[7\]

Wiktionary contributors, “Random process — Wiktionary, the free dictionary.” 2026. Available: <https://en.wiktionary.org/wiki/random_process>

\[8\]

Wikipedia contributors, “Probability distribution — Wikipedia, the free encyclopedia.” 2026. Available: <https://en.wikipedia.org/wiki/Probability_distribution>

\[9\]

Wiktionary contributors, “Probability distribution — Wiktionary, the free dictionary.” 2026. Available: <https://en.wiktionary.org/wiki/probability_distribution>

\[10\]

Wiktionary contributors, “Distribution — Wiktionary, the free dictionary.” 2026. Available: <https://en.wiktionary.org/wiki/distribution>

\[11\]

Wikipedia contributors, “Probability mass function — Wikipedia, the free encyclopedia.” 2026. Available: <https://en.wikipedia.org/wiki/Probability_mass_function>

\[12\]

Wikipedia contributors, “Bernoulli distribution — Wikipedia, the free encyclopedia.” 2026. Available: <https://en.wikipedia.org/wiki/Bernoulli_distribution>

\[13\]

Wikipedia contributors, “Probability density function — Wikipedia, the free encyclopedia.” 2026. Available: <https://en.wikipedia.org/wiki/Probability_density_function>

\[14\]

Wikipedia contributors, “Continuous uniform distribution — Wikipedia, the free encyclopedia.” 2026. Available: <https://en.wikipedia.org/wiki/Continuous_uniform_distribution>

\[15\]

B. Hutchinson, “DATA 471/571: Machine learning.” Western Washington University, 2024.

\[16\]

P. Billingsley, *Probability and measure*, 3rd ed. in Wiley series in probability and mathematical statistics. New York: Wiley, 1995.

\[17\]

Wikipedia contributors, “Radon–Nikodym theorem — Wikipedia, the free encyclopedia.” 2026. Available: <https://en.wikipedia.org/wiki/Radon%E2%80%93Nikodym_theorem>

\[18\]

Wikipedia contributors, “Normal distribution — Wikipedia, the free encyclopedia.” 2026. Available: <https://en.wikipedia.org/wiki/Normal_distribution>

\[19\]

G. Casella and R. Berger, *Statistical inference*, 2nd ed. Cengage Learning, 2002. Available: <https://www.cengage.com/c/statistical-inference-2e-casella-berger/9780534243128/>

\[20\]

Wiktionary contributors, “Standard normal distribution — Wiktionary, the free dictionary.” 2026. Available: <https://en.wiktionary.org/wiki/standard_normal_distribution>

\[21\]

Wikipedia contributors, “Exponential distribution — Wikipedia, the free encyclopedia.” 2026. Available: <https://en.wikipedia.org/wiki/Exponential_distribution>

\[22\]

Wiktionary contributors, “Exponential distribution — Wiktionary, the free dictionary.” 2026. Available: <https://en.wiktionary.org/wiki/exponential_distribution>

\[23\]

B. Hutchinson, “DATA 471/571 (machine learning) and CSCI 481/581 (deep learning) video lectures.” Western Washington University. Accessed: Sep. 28, 2026. \[Online\]. Available: <https://facultyweb.cs.wwu.edu/~hutchib2/video_lectures/data371/>

\[24\]

5MinuteAI, “Probability & statistics.” Video playlist on YouTube. Accessed: Oct. 12, 2026. \[Online\]. Available: <https://www.youtube.com/playlist?list=PLeB45KifGiuHesi4PALNZSYZFhViVGQJK>

\[25\]

M. J. Evans and J. S. Rosenthal, *Probability and statistics: The science of uncertainty*, 2nd ed. Freeman, 2010. Available: <https://utstat.utoronto.ca/mikevans/jeffrosenthal/>

Back to top
