# Expectation

Code

- [Show All Code](javascript:void(0))

- [Hide All Code](javascript:void(0))

- 

  ------------------------------------------------------------------------

- [View Source](javascript:void(0))

Published

Last modified: 2026-12-23 11:28:50 (PST)

# 1 Defining expectation

> **NOTE:**
>
> **Definition 1 (Expectation, expected value, population mean)**
>
> The **expectation**, **expected value**, or **population mean** of a [random variable](random-variables.llms.md#def-random-variable) $X$, denoted ${\mathbb{E}\mathopen{}\left[X\right]\mathclose{}}$, $\mu(X)$, or $\mu_X$, is the mean of $X$’s possible values [\[1\]](#ref-wikipedia_expected_value), each weighted by the [probability](probability-basics.llms.md#def-probability) that $X$ lands near it. It is the [integral of](random-variables.llms.md#def-distribution-integral) $x$ against the distribution of $X$, the [measure](https://morrison-lab.github.io/mds/measures-measure-spaces.html#def-measure) that gives each [set](https://morrison-lab.github.io/mcs/chapters/sets.html#def-set) $A$ the probability $\Pr(X \in A)$:
>
> $${\mathbb{E}\mathopen{}\left[X\right]\mathclose{}} \stackrel{\text{def}}{=}\int_{\mathbb{R}} x \, \Pr(X \in dx) \tag{1}$$
>
> The expectation is defined only when this integral [converges absolutely](https://morrison-lab.github.io/mds/measures-integrals.html#def-absolutely-integrable), that is, when it is finite with $\mathopen{}\left|x\right|\mathclose{}$ in place of $x$.

> **NOTE:**
>
> **Example 1 (Expectation of a constant random variable)**
>
> Let $c > 0$ be a [real number](https://morrison-lab.github.io/mcs/chapters/sets.html#def-real-numbers), and let $X$ take the value $c$ on every [outcome](probability-basics.llms.md#def-experiment-outcome). Then $\Pr(X \in A) = 1$ for every [set](https://morrison-lab.github.io/mcs/chapters/sets.html#def-set) $A$ that contains $c$, and $\Pr(X \in A) = 0$ for every set $A$ that does not.
>
> The [positive part](https://morrison-lab.github.io/mds/algebra-basics.html#def-positive-negative-parts) of $x$ is $x^{+} = \max(x, 0)$. Split $\mathbb{R}$ into ${\mathopen{}\left\{c\right\}\mathclose{}}$ and the rest, ${\mathbb{R} \setminus {\mathopen{}\left\{c\right\}\mathclose{}}}$. That split gives the [sum](https://morrison-lab.github.io/mds/algebra-sums.html#def-summation):
>
> $$\begin{aligned}
> \mathopen{}\left(\inf_{x \in {\mathopen{}\left\{c\right\}\mathclose{}}} x^{+}\right)\mathclose{} \Pr(X \in {\mathopen{}\left\{c\right\}\mathclose{}})
> + \mathopen{}\left(\inf_{x \notin {\mathopen{}\left\{c\right\}\mathclose{}}} x^{+}\right)\mathclose{} \Pr(X \notin {\mathopen{}\left\{c\right\}\mathclose{}})
> &= c \cdot 1 + 0 \cdot 0
> && \text{(} X = c \text{ on every outcome; } x^{+} \ge 0 \text{ has infimum } 0 \text{ off } {\mathopen{}\left\{c\right\}\mathclose{}} \text{)} \\
> &= c
> && \text{(arithmetic)}
> \end{aligned}
> \tag{2}$$
>
> Any other split has exactly one piece containing $c$, which contributes at most $c^{+} \cdot 1 = c$, and every other piece contributes $0$, because its [probability](probability-basics.llms.md#def-probability) is $0$. So the [supremum](https://morrison-lab.github.io/mds/algebra-convexity.html#def-supremum) of the sums, the [integral](https://morrison-lab.github.io/mds/measures-integrals.html#def-integral-nonneg) of $x^{+}$, is $c$. The same steps with the [negative part](https://morrison-lab.github.io/mds/algebra-basics.html#def-negative-part) $x^{-} = \max(-x, 0)$ give $c^{-} = 0$. So, by [Definition 1](#def-expectation):
>
> $$\begin{aligned}
> {\mathbb{E}\mathopen{}\left[X\right]\mathclose{}}
> &= c - 0
> && \text{(integral of } x^{+} \text{ minus integral of } x^{-} \text{)} \\
> &= c
> && \text{(subtract } 0 \text{)}
> \end{aligned}
> \tag{3}$$

> **NOTE:**
>
> **Theorem 1 (The expectation is the integral of** $x$ times a density) Let $X$ be a [random variable](random-variables.llms.md#def-random-variable), and let $f_X$ be a [density](random-variables.llms.md#def-density-measure) of the [distribution](random-variables.llms.md#def-distribution) of $X$ with respect to a [measure](https://morrison-lab.github.io/mds/measures-measure-spaces.html#def-measure) $\mu$ on $\mathbb{R}$. Then the [expectation of](#def-expectation) $X$ is the [integral](https://morrison-lab.github.io/mds/measures-integrals.html#def-integral) of $x$ times the density, against $\mu$, and one integral [converges absolutely](https://morrison-lab.github.io/mds/measures-integrals.html#def-absolutely-integrable) exactly when the other does:
>
> $${\mathbb{E}\mathopen{}\left[X\right]\mathclose{}} = \int_{\mathbb{R}} x \, f_X(x) \, d\mu(x)
> \tag{4}$$

> **NOTE:**
>
> *Proof*. Let $A$ be a [set](https://morrison-lab.github.io/mcs/chapters/sets.html#def-set) for which ${\mathopen{}\left\{X \in A\right\}\mathclose{}}$ is an [event](probability-basics.llms.md#def-event). The [integral](https://morrison-lab.github.io/mds/measures-integrals.html#def-integral) of its [indicator function](https://morrison-lab.github.io/mds/indicator-functions.html#def-indicator-function) against the [distribution](random-variables.llms.md#def-distribution) is $\Pr(X \in A)$, and so is its integral against $f_X \, d\mu$, because $f_X$ is a [density](random-variables.llms.md#def-density-measure):
>
> $$\begin{aligned}
> \int_{\mathbb{R}} {\mathbb{1}\mathopen{}\left(x \in A\right)\mathclose{}} \, \Pr(X \in dx)
> &= \Pr(X \in A)
> && \text{(integral of an indicator against the distribution)} \\
> &= \int_{\mathbb{R}} {\mathbb{1}\mathopen{}\left(x \in A\right)\mathclose{}} \, f_X(x) \, d\mu(x)
> && \text{(} f_X \text{ is a density of the distribution of } X \text{)}
> \end{aligned}
> \tag{5}$$
>
> Integrals are linear and pass to increasing [limits](https://morrison-lab.github.io/mds/algebra-polynomials.html#def-sequence-limit), so they agree for every non-negative [function](https://morrison-lab.github.io/mcs/chapters/functions.html#def-function), and in particular for $x^{+}$ and $x^{-}$, the [positive part](https://morrison-lab.github.io/mds/algebra-basics.html#def-positive-negative-parts) and [negative part](https://morrison-lab.github.io/mds/algebra-basics.html#def-negative-part) of $x$. Taking $\mathopen{}\left|x\right|\mathclose{} = x^{+} + x^{-}$ shows that one integral [converges absolutely](https://morrison-lab.github.io/mds/measures-integrals.html#def-absolutely-integrable) exactly when the other does, and taking $x = x^{+} - x^{-}$ gives [Equation 4](#eq-expectation-density). This proof follows Billingsley [\[2, Sec. 16\]](#ref-billingsley1995probability).

> **NOTE:**
>
> **Example 2 (Expected number of heads in two fair coin flips)**
>
> Let $X$ be the number of heads in two fair coin flips, so $\mathcal{R}(X) = {\mathopen{}\left\{0, 1, 2\right\}\mathclose{}}$, with $\mathbb{P}(X = 0) = \tfrac{1}{4}$, $\mathbb{P}(X = 1) = \tfrac{1}{2}$ and $\mathbb{P}(X = 2) = \tfrac{1}{4}$. Let $\mu$ be the [counting measure](https://morrison-lab.github.io/mds/measures-measure-spaces.html#def-counting-measure) on ${\mathopen{}\left\{0, 1, 2\right\}\mathclose{}}$. The [PMF](random-variables.llms.md#def-pmf) $f_X(x) = \mathbb{P}(X = x)$ is a [density with respect to counting measure](random-variables.llms.md#prp-pmf-density-counting) of the [distribution](random-variables.llms.md#def-distribution) of $X$, so [Theorem 1](#thm-expectation-density) applies:
>
> $$\begin{aligned}
> {\mathbb{E}\mathopen{}\left[X\right]\mathclose{}}
> &= \int x \, f_X(x) \, d\mu(x)
> && \text{(the expectation is the integral of } x \text{ times a density)} \\
> &= 0 \cdot\tfrac{1}{4} + 1 \cdot\tfrac{1}{2} + 2 \cdot\tfrac{1}{4}
> && \text{(an integral with respect to counting measure is a sum)} \\
> &= 1
> && \text{(arithmetic)}
> \end{aligned}
> \tag{6}$$
>
> The second step is the [integral with respect to counting measure](https://morrison-lab.github.io/mds/measures-integrals.html#exm-integral-nonneg).

> **NOTE:**
>
> **Corollary 1 (The expectation of a discrete or continuous random variable is a sum or an integral)** **Discrete case.** If $X$ is a [discrete random variable](random-variables.llms.md#def-discrete-rv), then its [expectation](#def-expectation) is the [sum](https://morrison-lab.github.io/mds/algebra-sums.html#def-summation) of its values, each weighted by its [PMF](random-variables.llms.md#def-pmf):
>
> $${\mathbb{E}\mathopen{}\left[X\right]\mathclose{}} = \sum_{x \in \mathcal{R}(X)} x \cdot\mathbb{P}(X=x) \tag{7}$$
>
> **Continuous case.** If $X$ is a [continuous random variable](random-variables.llms.md#def-continuous-rv) with [PDF](random-variables.llms.md#def-pdf) $\mathbb{p}(X=x)$, then its expectation is the [integral](https://morrison-lab.github.io/mds/measures-integrals.html#def-integral) of its values, each weighted by its [density](random-variables.llms.md#def-density-measure):
>
> $${\mathbb{E}\mathopen{}\left[X\right]\mathclose{}} = \int_{x \in \mathcal{R}(X)} x \cdot\mathbb{p}(X=x)\,dx \tag{8}$$
>
> In [each case](point-masses.llms.md#rem-distribution-integral-both-cases), the expectation is defined exactly when the sum or integral [converges absolutely](https://morrison-lab.github.io/mds/measures-integrals.html#def-absolutely-integrable).

> **NOTE:**
>
> *Proof*. In the [discrete](random-variables.llms.md#def-discrete-rv) case, the [PMF](random-variables.llms.md#def-pmf) is a [density with respect to counting measure](random-variables.llms.md#prp-pmf-density-counting) on $\mathcal{R}(X)$, and an [integral with respect to counting measure](https://morrison-lab.github.io/mds/measures-integrals.html#exm-integral-nonneg) is a [sum](https://morrison-lab.github.io/mds/algebra-sums.html#def-summation). In the [continuous](random-variables.llms.md#def-continuous-rv) case, the [PDF](random-variables.llms.md#def-pdf) is a density with respect to [Lebesgue measure](https://morrison-lab.github.io/mds/measures-measure-spaces.html#def-lebesgue-measure), and the [Lebesgue integral](https://morrison-lab.github.io/mds/measures-integrals.html#def-integral) agrees with the [Riemann integral](https://morrison-lab.github.io/mds/calculus-integration.html#def-riemann-integral) whenever the latter is defined ([PMFs and PDFs differ in the reference measure](random-variables.llms.md#rem-pmf-pdf-reference-measures)). So [Theorem 1](#thm-expectation-density) gives [Equation 7](#eq-expectation-discrete) and [Equation 8](#eq-expectation-continuous), each defined exactly when it [converges absolutely](https://morrison-lab.github.io/mds/measures-integrals.html#def-absolutely-integrable).

> **NOTE:**
>
> **Example 3 (Expectation of a uniform random variable)**
>
> Let $X$ have the [uniform distribution](random-variables.llms.md#def-uniform) on $[\alpha, \beta]$, with [density](random-variables.llms.md#def-pdf) $\mathbb{p}(X=x) = \frac{1}{\beta- \alpha}$ for $x \in [\alpha, \beta]$ and $0$ elsewhere. By the [continuous](random-variables.llms.md#def-continuous-rv) case of [Corollary 1](#cor-expectation-pmf-pdf):
>
> $$\begin{aligned}
> {\mathbb{E}\mathopen{}\left[X\right]\mathclose{}}
> &= \int_{\alpha}^{\beta} x \cdot\frac{1}{\beta- \alpha}\,dx
> && \text{(expectation of a continuous random variable; the density is } 0 \text{ outside } [\alpha, \beta] \text{)} \\
> &= \frac{1}{\beta- \alpha} \cdot\frac{\beta^2 - \alpha^2}{2}
> && \text{(antiderivative } x^2/2 \text{)} \\
> &= \frac{1}{\beta- \alpha} \cdot\frac{(\beta- \alpha)(\beta+ \alpha)}{2}
> && \text{(difference of squares)} \\
> &= \frac{\beta+ \alpha}{2} \cdot\frac{\beta- \alpha}{\beta- \alpha}
> && \text{(regroup the factors)} \\
> &= \frac{\beta+ \alpha}{2} \cdot 1
> && \text{(} \beta- \alpha> 0 \text{ divided by itself)} \\
> &= \frac{\beta+ \alpha}{2}
> && \text{(multiply by } 1 \text{)}
> \end{aligned}
> \tag{9}$$
>
> The [expectation](#def-expectation) is the midpoint of the [interval](https://morrison-lab.github.io/mcs/chapters/subsets.html#def-interval). The [integral](https://morrison-lab.github.io/mds/calculus-integration.html#def-riemann-integral) [converges absolutely](https://morrison-lab.github.io/mds/measures-integrals.html#def-absolutely-integrable), because $\mathopen{}\left|x\right|\mathclose{} \le \max(\mathopen{}\left|\alpha\right|\mathclose{}, \mathopen{}\left|\beta\right|\mathclose{})$ on the interval.

> **NOTE:**
>
> **Proposition 1 (The mean of numbers is the expectation of one chosen at random)** Let $a_1, \ldots, a_n$ be distinct [real numbers](https://morrison-lab.github.io/mcs/chapters/sets.html#def-real-numbers), and let $Y$ be one of them [chosen at random](probability-basics.llms.md#def-random-choice). Then the [expectation](#def-expectation) of $Y$ is the [mean](https://morrison-lab.github.io/lads/linear-algebra-vectors.html#def-mean) of the numbers:
>
> $${\mathbb{E}\mathopen{}\left[Y\right]\mathclose{}} = \frac{1}{n}\sum_{i=1}^na_i$$

> **NOTE:**
>
> *Proof*. $$\begin{aligned}
> {\mathbb{E}\mathopen{}\left[Y\right]\mathclose{}}
> &= \sum_{i=1}^na_i \cdot\mathbb{P}(Y = a_i)
> && \text{(expectation of a discrete random variable; the range of } Y \text{ is } {\mathopen{}\left\{a_1, \ldots, a_n\right\}\mathclose{}} \text{)}
> \\&= \sum_{i=1}^na_i \cdot\frac{1}{n}
> && \text{(each of the } n \text{ numbers is chosen with probability } 1/n \text{)}
> \\&= \frac{1}{n}\sum_{i=1}^na_i
> && \text{(definition of the mean)}
> \end{aligned}
> \tag{10}$$

> **NOTE:**
>
> **Example 4 (Expectation of one of four numbers chosen at random)** Let $Y$ be one of the four distinct numbers $2, 3, 5, 10$, [chosen at random](probability-basics.llms.md#def-random-choice). By [Proposition 1](#prp-mean-expectation), the [expectation](#def-expectation) of $Y$ is the [mean](https://morrison-lab.github.io/lads/linear-algebra-vectors.html#def-mean) of the four numbers:
>
> $$\begin{aligned}
> {\mathbb{E}\mathopen{}\left[Y\right]\mathclose{}}
> &= \frac{1}{4} \cdot\mathopen{}\left(2 + 3 + 5 + 10\right)\mathclose{}
> && \text{(the mean of four numbers)}\\
> &= \frac{20}{4}
> && \text{(add)}\\
> &= 5
> && \text{(divide)}
> \end{aligned}$$

> **NOTE:**
>
> **Proposition 2 (The expectation of a randomly chosen unit’s value is the average over the population)** Let a population of $n$ units have values $a_1, \ldots, a_n$, which need not be distinct. Let $U$ be one of the units $1, \ldots, n$, [chosen at random](probability-basics.llms.md#def-random-choice), and let $Y = a_U$ be the value of the chosen unit. Then the [expectation](#def-expectation) of $Y$ is the [mean](https://morrison-lab.github.io/lads/linear-algebra-vectors.html#def-mean) of the values over the whole population:
>
> $${\mathbb{E}\mathopen{}\left[Y\right]\mathclose{}} = \frac{1}{n}\sum_{i=1}^na_i$$

> **NOTE:**
>
> *Proof*. For each possible value $y$ of $Y$, let $n_y$ be the number of units whose value is $y$.
>
> $$\begin{aligned}
> {\mathbb{E}\mathopen{}\left[Y\right]\mathclose{}}
> &= \sum_{y \in \mathcal{R}(Y)} y \cdot\mathbb{P}(Y = y)
> && \text{(expectation of a discrete random variable)}
> \\&= \sum_{y \in \mathcal{R}(Y)} y \cdot\frac{n_y}{n}
> && \text{(each unit is chosen with probability } 1/n \text{, and } n_y \text{ units have value } y \text{)}
> \\&= \frac{1}{n} \sum_{y \in \mathcal{R}(Y)} \; \sum_{i : a_i = y} a_i
> && \text{(} y \cdot n_y \text{ is the sum of the } n_y \text{ values equal to } y \text{)}
> \\&= \frac{1}{n}\sum_{i=1}^na_i
> && \text{(each unit has exactly one value, so the double sum counts every unit once)}
> \end{aligned}
> \tag{11}$$
>
> When the values are distinct, every $n_y$ is $1$, and the proposition reduces to [Proposition 1](#prp-mean-expectation).

> **NOTE:**
>
> **Example 5 (The expected fuel economy of a randomly chosen car is the average over all the cars)** Take the 392 cars in the Auto data [described on the limit theorems page](limit-theorems.llms.md#exm-clt-auto) as the whole population. Both code tabs in this example read this site’s copy, [`data/auto.csv`](data/auto.csv). Choose one car [at random](probability-basics.llms.md#def-random-choice), and let $Y$ be its fuel economy (`mpg`, in miles per gallon).
>
> Many cars share a value: the 392 cars have only 127 distinct `mpg` values. So [Proposition 1](#prp-mean-expectation) does not apply, because it needs distinct numbers, but [Proposition 2](#prp-population-mean-expectation) does. The code tabs compute ${\mathbb{E}\mathopen{}\left[Y\right]\mathclose{}}$ in two ways. The first follows the [definition](#def-expectation): it takes the [sum](https://morrison-lab.github.io/mds/algebra-sums.html#def-summation) of each distinct value times the [fraction](https://morrison-lab.github.io/mds/algebra-sums.html#def-fraction) of cars with that value. The second takes the plain [average](https://morrison-lab.github.io/lads/linear-algebra-vectors.html#def-mean) of `mpg` over all the cars.
>
> ## Python
>
> ``` python
> import pandas as pd
>
> auto = pd.read_csv("data/auto.csv")
>
> pmf = auto["mpg"].value_counts(normalize=True)
> expectation_from_pmf = (pmf.index * pmf).sum()
> population_average = auto["mpg"].mean()
>
> print(f"E(Y) from the PMF:  {expectation_from_pmf:.4f}")
> #> E(Y) from the PMF:  23.4459
> print(f"population average: {population_average:.4f}")
> #> population average: 23.4459
> ```
>
> ## R
>
> ``` downlit
> auto <- readr::read_csv("data/auto.csv", show_col_types = FALSE)
>
> pmf <- auto |>
>   dplyr::count(mpg) |>
>   dplyr::mutate(prob = n / nrow(auto))
>
> expectation_from_pmf <- sum(pmf$mpg * pmf$prob)
> population_average <- mean(auto$mpg)
>
> c(
>   "E(Y) from the PMF" = expectation_from_pmf,
>   "population average" = population_average
> )
> #>  E(Y) from the PMF population average 
> #>           23.44592           23.44592
> ```
>
> Both computations give ${\mathbb{E}\mathopen{}\left[Y\right]\mathclose{}} =$ 23.45 miles per gallon. So the [expectation](#def-expectation) of the `mpg` of one car [chosen at random](probability-basics.llms.md#def-random-choice) is the [population mean](#def-expectation) `mpg` of all 392 cars. Suppose that you instead draw many cars [at random](probability-basics.llms.md#def-random-choice), with replacement. Then the [average](https://morrison-lab.github.io/lads/linear-algebra-vectors.html#def-mean) of their `mpg` values settles near this number, as [the remark on long-run averages](limit-theorems.llms.md#rem-expectation-long-run-average) explains.

> **NOTE:**
>
> *Remark 1* (The expectation extends the population mean to populations without a finite size). Group the units of a [finite](https://morrison-lab.github.io/mcs/chapters/cardinality.html#def-finite-set) population by their values, as in the proof of [Proposition 2](#prp-population-mean-expectation), so that $n_y$ of the $n$ units have value $y$. Then the [population mean](#def-expectation) is
>
> $$\frac{1}{n}\sum_{i=1}^na_i = \sum_{y} y \cdot\frac{n_y}{n},$$
>
> a [sum](https://morrison-lab.github.io/mds/algebra-sums.html#def-summation) over the distinct values, each weighted by its relative frequency $n_y / n$. For a unit [chosen at random](probability-basics.llms.md#def-random-choice), that relative frequency is the [probability mass function](random-variables.llms.md#def-pmf) of its value: $\mathbb{P}(Y = y) = n_y / n$.
>
> The [expectation of a discrete random variable](#cor-expectation-pmf-pdf) keeps the [formula](https://morrison-lab.github.io/mcs/chapters/recurrences-growth.html#def-closed-form-expression) but replaces the relative frequencies with [probabilities](probability-basics.llms.md#def-probability): ${\mathbb{E}\mathopen{}\left[X\right]\mathclose{}} = \sum_{x} x \cdot\mathbb{P}(X = x)$. That version no longer needs a population size $n$ to divide by. So it also covers [random variables](random-variables.llms.md#def-random-variable) that no finite population produces:
>
> - a [discrete random variable](random-variables.llms.md#def-discrete-rv) with infinitely many possible values, such as the number of trials before the first success, where the sum has infinitely many terms;
> - a [continuous random variable](random-variables.llms.md#def-continuous-rv), where every single value has probability $0$. There the [density](random-variables.llms.md#def-pdf) takes the place of the relative frequencies. An [integral](https://morrison-lab.github.io/mds/calculus-integration.html#def-riemann-integral) takes the place of the sum: ${\mathbb{E}\mathopen{}\left[X\right]\mathclose{}} = \int x \cdot\mathbb{p}(X = x)\,dx$.
>
> So the [expectation](#def-expectation) is the population mean of a population that may be infinite, described by its [distribution](random-variables.llms.md#def-cdf) rather than by a list of its units.

> **NOTE:**
>
> **Example 6 (Population means of finer and finer grids approach the expectation of a uniform variable)** For a whole number $n \ge 1$, take the [finite](https://morrison-lab.github.io/mcs/chapters/cardinality.html#def-finite-set) population of $n$ evenly spaced values $\frac{1}{n}, \frac{2}{n}, \ldots, \frac{n}{n}$ in the [interval](https://morrison-lab.github.io/mcs/chapters/subsets.html#def-interval) $(0, 1]$. By [Proposition 2](#prp-population-mean-expectation), the [expectation](#def-expectation) of one value [chosen at random](probability-basics.llms.md#def-random-choice) is the [population mean](#def-expectation):
>
> $$\begin{aligned}
> \frac{1}{n}\sum_{i=1}^n\frac{i}{n}
> &= \frac{1}{n} \frac{1}{n}\sum_{i=1}^ni
> && \text{(take the constant } 1/n \text{ out of each term)}
> \\&= \frac{1}{n} \cdot\frac{1}{n} \sum_{i=1}^ni
> && \text{(definition of the average)}
> \\&= \frac{1}{n^2} \cdot\frac{n(n+1)}{2}
> && \text{(the sum of the first } n \text{ whole numbers)}
> \\&= \frac{1}{2} + \frac{1}{2n}
> && \text{(simplify)}
> \end{aligned}$$
>
> As $n$ grows, the grid fills the interval, and the population mean $\frac{1}{2} + \frac{1}{2n}$ approaches $\frac{1}{2}$.
>
> No finite population has every number in $[0, 1]$ as a unit. Even so, a [random variable](random-variables.llms.md#def-random-variable) $X$ [uniformly distributed](random-variables.llms.md#def-uniform) on $[0, 1]$ has [density](random-variables.llms.md#def-pdf) $\mathbb{p}(X = x) = 1$ there, and the [continuous](random-variables.llms.md#def-continuous-rv) case of [Corollary 1](#cor-expectation-pmf-pdf) gives
>
> $$\begin{aligned}
> {\mathbb{E}\mathopen{}\left[X\right]\mathclose{}}
> &= \int_0^1 x \cdot 1 \,dx
> && \text{(expectation of a continuous random variable, with density } 1 \text{)}
> \\&= \frac{1}{2}
> && \text{(integrate)}
> \end{aligned}
> \tag{12}$$
>
> That value is the [limit](https://morrison-lab.github.io/mds/calculus-derivatives.html#def-limit) of the finite population means.

> **NOTE:**
>
> *Remark 2* (Expectation is a probability-weighted average). The [expectation](#def-expectation) of a [random variable](random-variables.llms.md#def-random-variable) $X$ is a [weighted average](https://morrison-lab.github.io/lads/linear-algebra-vectors.html#def-weighted-average) of the values of $X$, and the probabilities are the [weights](https://morrison-lab.github.io/lads/linear-algebra-vectors.html#def-weight).
>
> - A [discrete random variable](random-variables.llms.md#def-discrete-rv) has a [sum](https://morrison-lab.github.io/mds/algebra-sums.html#def-summation) over its possible values. Each value $x$ is multiplied by its weight $\mathbb{P}(X=x)$, and the products are added. The weights are non-negative and add to $1$.
> - A [continuous random variable](random-variables.llms.md#def-continuous-rv) has an [integral](https://morrison-lab.github.io/mds/calculus-integration.html#def-riemann-integral) over its possible values. Each value $x$ is multiplied by its weight, the [density](random-variables.llms.md#def-pdf) $\mathbb{p}(X=x)$, and the products are accumulated. The density is non-negative and integrates to $1$.
>
> As [Proposition 1](#prp-mean-expectation) shows, the [mean](https://morrison-lab.github.io/lads/linear-algebra-vectors.html#def-mean) of $n$ numbers is the special case with every weight equal to $1/n$.
>
> A value with a larger [probability](probability-basics.llms.md#def-probability) counts for more in the expectation. The expectation is the balance point of the possible values: the point where a ruler would balance if each value $x$ carried a weight proportional to $\mathbb{P}(X=x)$.

> **NOTE:**
>
> **Example 7 (Expectation of a fair die roll)**
>
> Let $Y$ be the result of a fair die roll, so the [range](random-variables.llms.md#def-range) is $\mathcal{R}(Y) ={\mathopen{}\left\{1, 2, 3, 4, 5, 6\right\}\mathclose{}}$ and $\mathbb{P}(Y=y) = 1/6$ for each $y$ in the range. Every value has the same weight, so the [expectation](#def-expectation) is the ordinary [mean](https://morrison-lab.github.io/lads/linear-algebra-vectors.html#def-mean) of $1, \ldots, 6$:
>
> $$\begin{aligned}
> {\mathbb{E}\mathopen{}\left[Y\right]\mathclose{}}
> &= \sum_{y \in {\mathopen{}\left\{1, 2, 3, 4, 5, 6\right\}\mathclose{}}} y \cdot\mathbb{P}(Y=y)
> && \text{(expectation of a discrete random variable)}\\
> &= \mathopen{}\left(1 + 2 + 3 + 4 + 5 + 6\right)\mathclose{} \cdot\frac{1}{6}
> && \text{(every weight is } 1/6 \text{)}\\
> &= \frac{21}{6}
> && \text{(add)}\\
> &= 3.5
> && \text{(divide)}
> \end{aligned}
> \tag{13}$$
>
> Now load the die so that the result $6$ has [probability](probability-basics.llms.md#def-probability) $1/2$, and each of $1, \ldots, 5$ has probability $1/10$. The weights still add to $1$, and the expectation moves toward $6$:
>
> $$\begin{aligned}
> {\mathbb{E}\mathopen{}\left[Y\right]\mathclose{}}
> &= \mathopen{}\left(1 + 2 + 3 + 4 + 5\right)\mathclose{} \cdot\frac{1}{10} + 6 \cdot\frac{1}{2}
> && \text{(weights } 1/10 \text{ and } 1/2 \text{)}\\
> &= 1.5 + 3
> && \text{(multiply)}\\
> &= 4.5
> && \text{(add)}
> \end{aligned}$$

> **NOTE:**
>
> **Example 8 (The standard Cauchy distribution has no expectation)**
>
> Let $X$ have the standard Cauchy distribution, with density $\mathbb{p}(X=x) = \frac{1}{\pi(1 + x^2)}$ for every real $x$. For $x \ge 0$, $\frac{1}{2\pi}\log(1 + x^2)$ is an antiderivative of $\mathopen{}\left|x\right|\mathclose{} \cdot\frac{1}{\pi(1 + x^2)} = \frac{x}{\pi(1 + x^2)}$, and for $x \le 0$, $-\frac{1}{2\pi}\log(1 + x^2)$ is an antiderivative of $\mathopen{}\left|x\right|\mathclose{} \cdot\frac{1}{\pi(1 + x^2)} = \frac{-x}{\pi(1 + x^2)}$. So, integrating over each half-line:
>
> $$\begin{aligned}
> \int_{0}^{\infty} \mathopen{}\left|x\right|\mathclose{} \cdot\frac{1}{\pi(1 + x^2)}\,dx
> &= \lim_{b \to \infty} \mathopen{}\left[\frac{1}{2\pi}\log(1 + x^2)\right]\mathclose{}_{0}^{b}
> && \text{(antiderivative on } [0, \infty) \text{)} \\
> &= \lim_{b \to \infty} \frac{1}{2\pi}\log(1 + b^2)
> && \text{(evaluate at the bounds; } \log 1 = 0 \text{)} \\
> &= \infty
> && \text{(} \log(1 + b^2) \to \infty \text{ as } b \to \infty \text{)}
> \end{aligned}$$
>
> $$\begin{aligned}
> \int_{-\infty}^{0} \mathopen{}\left|x\right|\mathclose{} \cdot\frac{1}{\pi(1 + x^2)}\,dx
> &= \lim_{a \to -\infty} \mathopen{}\left[-\frac{1}{2\pi}\log(1 + x^2)\right]\mathclose{}_{a}^{0}
> && \text{(antiderivative on } (-\infty, 0] \text{)} \\
> &= \lim_{a \to -\infty} \frac{1}{2\pi}\log(1 + a^2)
> && \text{(evaluate at the bounds; } \log 1 = 0 \text{)} \\
> &= \infty
> && \text{(} \log(1 + a^2) \to \infty \text{ as } a \to -\infty \text{)}
> \end{aligned}$$
>
> Both halves diverge, so $\int_{-\infty}^{\infty} \mathopen{}\left|x\right|\mathclose{} \cdot\frac{1}{\pi(1 + x^2)}\,dx$ diverges, and by [Theorem 1](#thm-expectation-density), $X$ has no [expectation](#def-expectation).

> **NOTE:**
>
> **Theorem 2 (Expectation of the Bernoulli distribution)** If $X \sim \operatorname{Ber}(\pi)$ ([Bernoulli distribution](random-variables.llms.md#def-bernoulli)), that is, $\mathbb{P}(X = 1) = \pi$ and $\mathbb{P}(X = 0) = 1 - \pi$, then:
>
> $${\mathbb{E}\mathopen{}\left[X\right]\mathclose{}} = \pi$$

> **NOTE:**
>
> *Proof*. $$\begin{aligned}
> {\mathbb{E}\mathopen{}\left[X\right]\mathclose{}}
> &= \sum_{x\in \mathcal{R}(X)} x \cdot\mathbb{P}(X=x) && \text{(expectation of a discrete random variable)}
> \\&= \sum_{x\in {\mathopen{}\left\{0,1\right\}\mathclose{}}} x \cdot\mathbb{P}(X=x) && \text{(range of Bernoulli r.v. is } \{0, 1\} \text{)}
> \\&= \mathopen{}\left(0 \cdot\mathbb{P}(X=0)\right)\mathclose{} + \mathopen{}\left(1 \cdot\mathbb{P}(X=1)\right)\mathclose{} && \text{(expand sum over } x = 0 \text{ and } x = 1 \text{)}
> \\&= \mathopen{}\left(0 \cdot(1-\pi)\right)\mathclose{} + \mathopen{}\left(1 \cdot\pi\right)\mathclose{} && \text{(substitute Bernoulli PMF values)}
> \\&= 0 + \pi&& \text{(multiplication by 0 and 1)}
> \\&= \pi&& \text{(addition of 0)}
> \end{aligned}
> \tag{14}$$

> **NOTE:**
>
> *Remark 3* (The name “expected value” is misleading). The [expected value](#def-expectation) ${\mathbb{E}\mathopen{}\left[X\right]\mathclose{}}$ is a [probability-weighted average](#rem-expectation-weighted-average) of the possible values of $X$. It need not be one of those values, and it is not the value we should expect to observe. As [Example 7](#exm-expectation-die) shows, a fair die roll has [expectation](#def-expectation) $3.5$, which no roll can show. A [Bernoulli](random-variables.llms.md#def-bernoulli) variable $X \sim \operatorname{Ber}(\pi)$ takes only the values $0$ and $1$. By [Theorem 2](#thm-bernoulli-mean), its expectation is $\pi$, which is neither $0$ nor $1$ whenever $\pi\in (0, 1)$.

> **NOTE:**
>
> **Theorem 3 (Expectation of time-to-event variables)** If $T$ is a non-negative random variable with [survival function](random-variables.llms.md#def-surv-fn) $\mathbb{S}(t)$ and a defined expectation, then:
>
> $${\mathbb{E}\mathopen{}\left[T\right]\mathclose{}} = \int_{t=0}^{\infty} \mathbb{S}(t)\,dt$$

> **NOTE:**
>
> *Proof*. We prove the continuous case, in which $T$ has a density $\mathbb{f}$. The integrand $\mathbb{f}(u) \cdot{\mathbb{1}\mathopen{}\left(0 \le t \le u\right)\mathclose{}}$ is non-negative on $[0, \infty) \times [0, \infty)$, so Tonelli’s theorem (the non-negative case of the [Fubini–Tonelli theorem](https://morrison-lab.github.io/mds/calculus-double-integrals.html#thm-fubini-tonelli); Billingsley [\[2\]](#ref-billingsley1995probability), Theorem 18.3) lets us exchange the order of integration:
>
> $$\begin{aligned}
> {\mathbb{E}\mathopen{}\left[T\right]\mathclose{}}
> &= \int_{u=0}^{\infty} u\,\mathbb{f}(u)\,du
> && \text{(expectation of a continuous random variable; } T \ge 0 \text{)}\\
> &= \int_{u=0}^{\infty}\mathopen{}\left(\int_{t=0}^{u} 1\,dt\right)\mathclose{}\mathbb{f}(u)\,du
> && \text{(} u = \textstyle\int_0^u 1\,dt \text{)}\\
> &= \int_{u=0}^{\infty}\int_{t=0}^{u} \mathbb{f}(u)\,dt\,du
> && \text{(move } \mathbb{f}(u) \text{ inside the inner integral)}\\
> &= \int_{t=0}^{\infty}\int_{u=t}^{\infty} \mathbb{f}(u)\,du\,dt
> && \text{(Tonelli: exchange the order over } 0 \le t \le u \text{)}\\
> &= \int_{t=0}^{\infty}\Pr(T>t)\,dt
> && \text{(integrate the density over } (t, \infty) \text{)}\\
> &= \int_{t=0}^{\infty}\mathbb{S}(t)\,dt
> && \text{(definition of the survival function)}
> \end{aligned}
> \tag{15}$$
>
> Every step also holds when $\int_{u=0}^{\infty} u\,\mathbb{f}(u)\,du$ is infinite, because Tonelli’s theorem needs only a non-negative integrand; so $\int_{t=0}^{\infty} \mathbb{S}(t)\,dt$ is finite exactly when ${\mathbb{E}\mathopen{}\left[T\right]\mathclose{}}$ is defined.
>
> See [\[3\]](#ref-statproofbook:mean-nnrvar) for an alternative presentation of this proof.

> **NOTE:**
>
> **Example 9 (Mean of an exponential random variable via survival function)** Let $T$ be [exponential](random-variables.llms.md#def-exponential) with rate ${\lambda}> 0$, so $\mathbb{S}(t) = \text{e}^{-{\lambda}t}$ for $t \ge 0$, as computed on the [random variables page](random-variables.llms.md#exm-exp-survfn). By [Theorem 3](#thm-surv-mean):
>
> $$\begin{aligned}
> {\mathbb{E}\mathopen{}\left[T\right]\mathclose{}}
> &= \int_0^\infty \mathbb{S}(t)\,dt
> && \text{(expectation via the survival function)}\\
> &= \int_0^\infty \text{e}^{-{\lambda}t}\,dt
> && \text{(substitute the survival function)}\\
> &= \mathopen{}\left[-\frac{1}{{\lambda}}\text{e}^{-{\lambda}t}\right]\mathclose{}_0^\infty
> && \text{(antiderivative)}\\
> &= 0 - \mathopen{}\left(-\frac{1}{{\lambda}}\right)\mathclose{}
> && \text{(evaluate at the bounds)}\\
> &= \frac{1}{{\lambda}}
> && \text{(simplify)}
> \end{aligned}$$

> **NOTE:**
>
> **Definition 2 (Expectation of a random matrix)** For a [random matrix](random-vectors.llms.md#def-random-matrix) $\mathbf{A}$ of size $m \times n$ with $(i,j)$-th element $A_{ij}$, the **expectation** $\mathbb{E}\mathbf{A}$ is the $m \times n$ matrix whose $(i,j)$-th element is ${\mathbb{E}\mathopen{}\left[A_{ij}\right]\mathclose{}}$:
>
> $$\mathbb{E}\mathbf{A} \stackrel{\text{def}}{=}\begin{pmatrix}
>   {\mathbb{E}\mathopen{}\left[A_{11}\right]\mathclose{}} & {\mathbb{E}\mathopen{}\left[A_{12}\right]\mathclose{}} & \cdots & {\mathbb{E}\mathopen{}\left[A_{1n}\right]\mathclose{}} \\
>   {\mathbb{E}\mathopen{}\left[A_{21}\right]\mathclose{}} & {\mathbb{E}\mathopen{}\left[A_{22}\right]\mathclose{}} & \cdots & {\mathbb{E}\mathopen{}\left[A_{2n}\right]\mathclose{}} \\
>   \vdots     & \vdots     & \ddots & \vdots     \\
>   {\mathbb{E}\mathopen{}\left[A_{m1}\right]\mathclose{}} & {\mathbb{E}\mathopen{}\left[A_{m2}\right]\mathclose{}} & \cdots & {\mathbb{E}\mathopen{}\left[A_{mn}\right]\mathclose{}}
> \end{pmatrix}$$

> **NOTE:**
>
> *Remark*. In other words, expectation is applied **element-wise** to a random matrix.

> **NOTE:**
>
> **Example 10 (Expectation of a random vector of coin flips)** For the two fair coin flips in [the independence page’s example](independence.llms.md#exm-indpt), the random vector $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{X}}\vphantom{X}}= {(X_1, X_2)}^{\top}$ is a $2 \times 1$ random matrix, and:
>
> $$\mathbb{E}\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{X}}\vphantom{X}}= \begin{pmatrix}{\mathbb{E}\mathopen{}\left[X_1\right]\mathclose{}} \\ {\mathbb{E}\mathopen{}\left[X_2\right]\mathclose{}}\end{pmatrix} = \begin{pmatrix}1/2 \\ 1/2\end{pmatrix}$$
>
> since each $X_i$ is Bernoulli with $\pi= 1/2$ ([Theorem 2](#thm-bernoulli-mean)).

# 2 The law of the unconscious statistician

> **NOTE:**
>
> **Theorem 4 (Law of the Unconscious Statistician (LOTUS))** **Discrete case.** For any function $g$ of a *discrete* random variable $X$ [\[4\]](#ref-wikipedia_law_of_the_unconscious_statistician):
>
> $${\mathbb{E}\mathopen{}\left[g(X)\right]\mathclose{}} = \sum_{x \in \mathcal{R}(X)} g(x) \cdot\mathbb{P}(X=x)$$
>
> **Continuous case.** For any function $g$ of a *continuous* random variable $X$ with density $\mathbb{p}(X=x)$:
>
> $${\mathbb{E}\mathopen{}\left[g(X)\right]\mathclose{}} = \int_{x \in \mathcal{R}(X)} g(x) \cdot\mathbb{p}(X=x)\, dx$$

> **NOTE:**
>
> *Proof*. We prove the case of a [discrete random variable](random-variables.llms.md#def-discrete-rv) first. Let $Y = g(X)$. For each $y \in \mathcal{R}(Y)$, the event $\{Y = y\}$ is the disjoint union of the events $\{X = x\}$ over the values $x$ with $g(x) = y$, and each $x \in \mathcal{R}(X)$ belongs to exactly one such group.
>
> $$\begin{aligned}
> {\mathbb{E}\mathopen{}\left[g(X)\right]\mathclose{}}
> &= {\mathbb{E}\mathopen{}\left[Y\right]\mathclose{}} && \text{(substitution } Y = g(X) \text{)}
> \\&= \sum_{y \in \mathcal{R}(Y)} y \cdot\mathbb{P}(Y=y) && \text{(expectation of a discrete random variable)}
> \\&= \sum_{y \in \mathcal{R}(Y)} y \cdot\sum_{\substack{x \in \mathcal{R}(X) \\ g(x) = y}} \mathbb{P}(X=x) && \text{(countable additivity over the disjoint events } \{X = x\} \text{)}
> \\&= \sum_{y \in \mathcal{R}(Y)} \sum_{\substack{x \in \mathcal{R}(X) \\ g(x) = y}} y \cdot\mathbb{P}(X=x) && \text{(distribute } y \text{ into the inner sum)}
> \\&= \sum_{y \in \mathcal{R}(Y)} \sum_{\substack{x \in \mathcal{R}(X) \\ g(x) = y}} g(x) \cdot\mathbb{P}(X=x) && \text{(} y = g(x) \text{ for every term of the inner sum)}
> \\&= \sum_{x \in \mathcal{R}(X)} g(x) \cdot\mathbb{P}(X=x) && \text{(the groups partition } \mathcal{R}(X) \text{)}
> \end{aligned}
> \tag{16}$$
>
> The last step regroups a possibly infinite sum, which is valid because ${\mathbb{E}\mathopen{}\left[g(X)\right]\mathclose{}}$ is defined only when the sum converges absolutely.
>
> We prove the case of a [continuous random variable](random-variables.llms.md#def-continuous-rv) $X$ and a [function](https://morrison-lab.github.io/mcs/chapters/functions.html#def-function) $g$ that is strictly increasing and continuously [differentiable on](https://morrison-lab.github.io/mds/calculus-derivatives.html#def-differentiable) $\mathcal{R}(X)$, with [inverse function](https://morrison-lab.github.io/mcs/chapters/functions.html#def-inverse-function) $h = {\mathopen{}\left(g\right)\mathclose{}}^{-1}$. Let $Y = g(X)$. Because $g$ is strictly increasing, $\{Y \le y\} = \{X \le h(y)\}$, so the [CDF](random-variables.llms.md#def-cdf) of $Y$ is $\Pr(Y \le y) = \Pr(X \le h(y))$. Differentiating with the chain rule gives the [density](random-variables.llms.md#def-pdf) of $Y$: $\mathbb{p}(Y=y) = \mathbb{p}(X=h(y)) \cdot h'(y)$.
>
> $$\begin{aligned}
> {\mathbb{E}\mathopen{}\left[g(X)\right]\mathclose{}}
> &= {\mathbb{E}\mathopen{}\left[Y\right]\mathclose{}} && \text{(substitution } Y = g(X) \text{)}
> \\&= \int y \cdot\mathbb{p}(Y=y)\,dy && \text{(expectation of a continuous random variable)}
> \\&= \int y \cdot\mathbb{p}(X=h(y)) \cdot h'(y)\,dy && \text{(density of } Y \text{)}
> \\&= \int g(x) \cdot\mathbb{p}(X=x)\,dx && \text{(substitute } y = g(x) \text{, so } h(y) = x \text{ and } h'(y)\,dy = dx \text{)}
> \end{aligned}
> \tag{17}$$
>
> Each [integral](https://morrison-lab.github.io/mds/calculus-integration.html#def-riemann-integral) runs over the [range of](random-variables.llms.md#def-range) its variable, and $g$ carries $\mathcal{R}(X)$ onto $\mathcal{R}(Y)$. For a strictly decreasing $g$, the same calculation holds with $\Pr(Y \le y) = \Pr(X \ge h(y))$ and $\mathopen{}\left|h'(y)\right|\mathclose{}$ in place of $h'(y)$.

> **NOTE:**
>
> *Remark*. LOTUS says that to compute ${\mathbb{E}\mathopen{}\left[g(X)\right]\mathclose{}}$, we do not need to first find the distribution of $g(X)$; we can compute the expectation directly using the distribution of $X$. The proof for a [continuous random variable](random-variables.llms.md#def-continuous-rv) follows the same plan, weighted by its [density](random-variables.llms.md#def-pdf). The proof above covers a strictly monotone, continuously [differentiable](https://morrison-lab.github.io/mds/calculus-derivatives.html#def-differentiable) $g$; a fully general proof needs the change-of-variables theorem for integrals against a pushforward measure — approximating $g$ by simple functions and passing to the limit — which is beyond this page’s scope [\[2\]](#ref-billingsley1995probability), [\[5\]](#ref-gut2013), [\[6\]](#ref-CaseBerg01), [\[7\]](#ref-wp:lotus).

> **NOTE:**
>
> **Example 11 (Expected value of** $X^2$ for a Bernoulli variable) Let $X \sim \operatorname{Ber}(\pi)$. By LOTUS ([Theorem 4](#thm-lotus), discrete case):
>
> $$\begin{aligned}
> {\mathbb{E}\mathopen{}\left[X^2\right]\mathclose{}}
> &= \sum_{x \in {\mathopen{}\left\{0,1\right\}\mathclose{}}} x^2 \cdot\mathbb{P}(X=x)
> && \text{(LOTUS, discrete case)} \\
> &= 0^2 \cdot\mathbb{P}(X=0) + 1^2 \cdot\mathbb{P}(X=1)
> && \text{(expand sum over } x = 0 \text{ and } x = 1 \text{)} \\
> &= 0^2 \cdot(1-\pi) + 1^2 \cdot\pi
> && \text{(substitute Bernoulli PMF values)} \\
> &= 0 + \pi
> && \text{(simplify each term)} \\
> &= \pi
> && \text{(add)}
> \end{aligned}$$

> **NOTE:**
>
> **Example 12 (Expected value of** $X^2$ for a Uniform(0,1) variable) Let $X \sim \text{Uniform}(0,1)$ ([uniform distribution](random-variables.llms.md#def-uniform)), so $\mathbb{p}(X=x) = 1$ for $x \in [0,1]$. By LOTUS ([Theorem 4](#thm-lotus), continuous case):
>
> $$\begin{aligned}
> {\mathbb{E}\mathopen{}\left[X^2\right]\mathclose{}}
> &= \int_0^1 x^2 \cdot\mathbb{p}(X=x)\,dx
> && \text{(LOTUS, continuous case)}
> \\&= \int_0^1 x^2 \cdot 1\,dx
> && \text{(}\mathbb{p}(X=x) = 1\text{ on } [0,1]\text{)}
> \\&= \mathopen{}\left[\frac{x^3}{3}\right]\mathclose{}_0^1
> && \text{(antiderivative of } x^2\text{)}
> \\&= \frac{1}{3}.
> && \text{(evaluate at the bounds)}
> \end{aligned}$$

> **NOTE:**
>
> **Exercise 1 (Expected value of a density)** Let $X$ be a [continuous random variable](random-variables.llms.md#def-continuous-rv) with [density](random-variables.llms.md#def-pdf) $\mathbb{p}(X=x)$. The density evaluated at $X$ is itself a [random variable](random-variables.llms.md#def-random-variable), $\mathbb{p}(X=X)$.
>
> Use [Theorem 4](#thm-lotus) to write ${\mathbb{E}\mathopen{}\left[\mathbb{p}(X=X)\right]\mathclose{}}$ as an [integral](https://morrison-lab.github.io/mds/calculus-integration.html#def-riemann-integral) of the density.

> **NOTE:**
>
> *Solution 1*. Apply [Theorem 4](#thm-lotus) to a [continuous random variable](random-variables.llms.md#def-continuous-rv), with $g(x) = \mathbb{p}(X=x)$:
>
> $$\begin{aligned}
> {\mathbb{E}\mathopen{}\left[\mathbb{p}(X=X)\right]\mathclose{}}
> &= \int_{x \in \mathcal{R}(X)} \mathbb{p}(X=x) \cdot\mathbb{p}(X=x)\,dx
> && \text{(LOTUS, continuous case, with } g(x) = \mathbb{p}(X=x) \text{)}
> \\&= \int_{x \in \mathcal{R}(X)} \mathopen{}\left[\mathbb{p}(X=x)\right]\mathclose{}^2\,dx.
> && \text{(combine the two factors)}
> \end{aligned}$$
>
> The [expectation](#def-expectation) of the [density](random-variables.llms.md#def-pdf) is the [integral](https://morrison-lab.github.io/mds/calculus-integration.html#def-riemann-integral) of the squared density. It is large when the density is concentrated, because then $X$ tends to land where the density is high.

> **NOTE:**
>
> **Exercise 2 (Expected value of a uniform density)** By [Solution 1](#sol-expected-density), the [expectation](#def-expectation) of the [density](random-variables.llms.md#def-pdf) of a [continuous random variable](random-variables.llms.md#def-continuous-rv) $X$ is $\int_{x \in \mathcal{R}(X)} \mathopen{}\left[\mathbb{p}(X=x)\right]\mathclose{}^2\,dx$.
>
> Evaluate ${\mathbb{E}\mathopen{}\left[\mathbb{p}(X=X)\right]\mathclose{}}$ when $X \sim \text{Uniform}(a, b)$ ([uniform distribution](random-variables.llms.md#def-uniform)).

> **NOTE:**
>
> *Solution 2*. The [density](random-variables.llms.md#def-pdf) is $\mathbb{p}(X=x) = \tfrac{1}{b-a}$ on $[a, b]$ and $0$ elsewhere:
>
> $$\begin{aligned}
> {\mathbb{E}\mathopen{}\left[\mathbb{p}(X=X)\right]\mathclose{}}
> &= \int_a^b \mathopen{}\left(\frac{1}{b-a}\right)\mathclose{}^2\,dx
> && \text{(integral of the squared density; the density is } 0 \text{ outside } [a, b] \text{)}
> \\&= \frac{1}{(b-a)^2} \cdot(b-a)
> && \text{(the integrand does not depend on } x \text{, so the integral is the integrand times the interval length } b-a \text{)}
> \\&= \frac{1}{b-a}.
> && \text{(cancel one factor of } b-a \text{)}
> \end{aligned}$$
>
> The density takes the single value $\tfrac{1}{b-a}$ on $[a, b]$, so its [expectation](#def-expectation) is that same value.

> **NOTE:**
>
> **Exercise 3 (Expected value of a normal density)** By [Solution 1](#sol-expected-density), the [expectation](#def-expectation) of the [density](random-variables.llms.md#def-pdf) of a [continuous random variable](random-variables.llms.md#def-continuous-rv) $X$ is $\int_{x \in \mathcal{R}(X)} \mathopen{}\left[\mathbb{p}(X=x)\right]\mathclose{}^2\,dx$.
>
> Evaluate ${\mathbb{E}\mathopen{}\left[\mathbb{p}(X=X)\right]\mathclose{}}$ when $X \sim {\operatorname{N}\mathopen{}\left(\mu, \sigma^2\right)\mathclose{}}$ ([normal distribution](random-variables.llms.md#def-normal)), using the [integral](https://morrison-lab.github.io/mds/calculus-integration.html#def-riemann-integral) $\int_{-\infty}^{\infty} {\operatorname{exp}\mathopen{}\left\{-u^2\right\}\mathclose{}}\,du = \sqrt{\pi}$.

> **NOTE:**
>
> *Solution 3*. The [density](random-variables.llms.md#def-pdf) is $\mathbb{p}(X=x) = \frac{1}{\sqrt{2\pi\sigma^2}}{\operatorname{exp}\mathopen{}\left\{-\frac{(x-\mu)^2}{2\sigma^2}\right\}\mathclose{}}$:
>
> $$\begin{aligned}
> {\mathbb{E}\mathopen{}\left[\mathbb{p}(X=X)\right]\mathclose{}}
> &= \int_{-\infty}^{\infty} \frac{1}{2\pi\sigma^2}{\operatorname{exp}\mathopen{}\left\{-\frac{(x-\mu)^2}{\sigma^2}\right\}\mathclose{}}\,dx
> && \text{(integral of the squared density; square the density)}
> \\&= \frac{1}{2\pi\sigma^2} \int_{-\infty}^{\infty} {\operatorname{exp}\mathopen{}\left\{-u^2\right\}\mathclose{}}\,\sigma\,du
> && \text{(substitute } u = (x-\mu)/\sigma \text{, so } dx = \sigma\,du \text{)}
> \\&= \frac{\sigma\sqrt{\pi}}{2\pi\sigma^2}
> && \text{(the given integral)}
> \\&= \frac{1}{2\sigma\sqrt{\pi}}.
> && \text{(simplify)}
> \end{aligned}$$
>
> A larger [standard deviation](variance-covariance.llms.md#def-sd) $\sigma$ spreads the density out and lowers its [expected value](#def-expectation).

# 3 Linearity of expectation

> **NOTE:**
>
> **Theorem 5 (Linearity of expectation)** For random variables $X$ and $Y$ with defined expectations, and constants $a$, $b$, and $c$:
>
> $${\mathbb{E}\mathopen{}\left[aX + bY + c\right]\mathclose{}} = a{\mathbb{E}\mathopen{}\left[X\right]\mathclose{}} + b{\mathbb{E}\mathopen{}\left[Y\right]\mathclose{}} + c$$

> **NOTE:**
>
> *Proof*. We prove the discrete case, applying [Theorem 4](#thm-lotus) to the pair $(X, Y)$, which is a single discrete random object with values $(x, y)$, and $g(x, y) = ax + by + c$:
>
> $$\begin{aligned}
> {\mathbb{E}\mathopen{}\left[aX + bY + c\right]\mathclose{}}
> &= \sum_{x \in \mathcal{R}(X)}\sum_{y \in \mathcal{R}(Y)} (ax + by + c) \cdot\mathbb{P}(X=x, Y=y)
> && \text{(LOTUS for the pair } (X, Y) \text{)}\\
> &= a\sum_{x \in \mathcal{R}(X)}\sum_{y \in \mathcal{R}(Y)} x \cdot\mathbb{P}(X=x, Y=y)
> + b\sum_{x \in \mathcal{R}(X)}\sum_{y \in \mathcal{R}(Y)} y \cdot\mathbb{P}(X=x, Y=y)
> + c\sum_{x \in \mathcal{R}(X)}\sum_{y \in \mathcal{R}(Y)} \mathbb{P}(X=x, Y=y)
> && \text{(distribute the sum over the terms; constants factor out)}\\
> &= a\sum_{x \in \mathcal{R}(X)}\sum_{y \in \mathcal{R}(Y)} x \cdot\mathbb{P}(X=x, Y=y)
> + b\sum_{y \in \mathcal{R}(Y)}\sum_{x \in \mathcal{R}(X)} y \cdot\mathbb{P}(X=x, Y=y)
> + c\sum_{x \in \mathcal{R}(X)}\sum_{y \in \mathcal{R}(Y)} \mathbb{P}(X=x, Y=y)
> && \text{(exchange the order of summation in the second term)}\\
> &= a\sum_{x \in \mathcal{R}(X)} x \sum_{y \in \mathcal{R}(Y)} \mathbb{P}(X=x, Y=y)
> + b\sum_{y \in \mathcal{R}(Y)} y \sum_{x \in \mathcal{R}(X)} \mathbb{P}(X=x, Y=y)
> + c \cdot 1
> && \text{(factor } x \text{ and } y \text{ out of the inner sums; total probability is 1)}\\
> &= a\sum_{x \in \mathcal{R}(X)} x \cdot\mathbb{P}(X=x) + b\sum_{y \in \mathcal{R}(Y)} y \cdot\mathbb{P}(Y=y) + c
> && \text{(marginalize: countable additivity)}\\
> &= a{\mathbb{E}\mathopen{}\left[X\right]\mathclose{}} + b{\mathbb{E}\mathopen{}\left[Y\right]\mathclose{}} + c
> && \text{(expectation of a discrete random variable)}
> \end{aligned}
> \tag{18}$$
>
> Splitting and exchanging the sums is valid because the sums converge absolutely, since $\mathopen{}\left|ax + by + c\right|\mathclose{} \le \mathopen{}\left|a\right|\mathclose{}\mathopen{}\left|x\right|\mathclose{} + \mathopen{}\left|b\right|\mathclose{}\mathopen{}\left|y\right|\mathclose{} + \mathopen{}\left|c\right|\mathclose{}$ and ${\mathbb{E}\mathopen{}\left[X\right]\mathclose{}}$ and ${\mathbb{E}\mathopen{}\left[Y\right]\mathclose{}}$ are defined.
>
> Beyond the discrete case, this proof does not carry over by replacing sums with integrals. That replacement would need a joint density for $(X, Y)$, and some pairs have none: if $X$ is continuous, the pair $(X, X)$ has no joint density. In general, expectation is an integral against the probability measure, and the theorem is the linearity of that (Lebesgue) integral [\[2\]](#ref-billingsley1995probability), which is beyond these notes’ scope.

> **NOTE:**
>
> **Example 13 (Expected total of two dice)** Let $X$ and $Y$ be the results of two six-sided die rolls. Each has expectation
>
> $$\begin{aligned}
> \sum_{x=1}^{6} x \cdot\tfrac{1}{6} &= \tfrac{21}{6} \\
> &= 3.5,
> \end{aligned}$$
>
> so:
>
> $$\begin{aligned}
> {\mathbb{E}\mathopen{}\left[X + Y\right]\mathclose{}}
> &= {\mathbb{E}\mathopen{}\left[X\right]\mathclose{}} + {\mathbb{E}\mathopen{}\left[Y\right]\mathclose{}}
> && \text{(linearity of expectation with } a = 1, b = 1, c = 0 \text{)}\\
> &= 3.5 + 3.5
> && \text{(substitute)}\\
> &= 7
> && \text{(add)}
> \end{aligned}$$
>
> This calculation does not need the rolls to be independent.

> **NOTE:**
>
> **Corollary 2 (Expectation of a linear function of one random variable)** For a random variable $X$ with a defined expectation, and constants $a$ and $c$:
>
> $${\mathbb{E}\mathopen{}\left[aX + c\right]\mathclose{}} = a{\mathbb{E}\mathopen{}\left[X\right]\mathclose{}} + c$$

> **NOTE:**
>
> *Proof*. For discrete $X$, this identity is [Theorem 5](#thm-linearity-expectation) with $b = 0$. For continuous $X$ with density $\mathbb{p}(X=x)$, apply [Theorem 4](#thm-lotus) with $g(x) = ax + c$:
>
> $$\begin{aligned}
> {\mathbb{E}\mathopen{}\left[aX + c\right]\mathclose{}}
> &= \int_{x \in \mathcal{R}(X)} (ax + c) \cdot\mathbb{p}(X=x)\,dx
> && \text{(LOTUS, continuous case)} \\
> &= a\int_{x \in \mathcal{R}(X)} x \cdot\mathbb{p}(X=x)\,dx
> + c\int_{x \in \mathcal{R}(X)} \mathbb{p}(X=x)\,dx
> && \text{(linearity of the integral)} \\
> &= a{\mathbb{E}\mathopen{}\left[X\right]\mathclose{}} + c\int_{x \in \mathcal{R}(X)} \mathbb{p}(X=x)\,dx
> && \text{(expectation of a continuous random variable)} \\
> &= a{\mathbb{E}\mathopen{}\left[X\right]\mathclose{}} + c \cdot 1
> && \text{(a density integrates to 1)} \\
> &= a{\mathbb{E}\mathopen{}\left[X\right]\mathclose{}} + c
> && \text{(simplify)}
> \end{aligned}
> \tag{19}$$
>
> Splitting the integral is valid because both pieces converge absolutely: the first because ${\mathbb{E}\mathopen{}\left[X\right]\mathclose{}}$ is defined, and the second because its integrand is a non-negative density.

> **NOTE:**
>
> **Example 14 (Expectation of a rescaled uniform variable)** Let $X \sim \text{Uniform}(0,1)$, so
>
> $$\begin{aligned}
> {\mathbb{E}\mathopen{}\left[X\right]\mathclose{}} &= \int_0^1 x\,dx \\
> &= \tfrac{1}{2}.
> \end{aligned}$$
>
> By [Corollary 2](#cor-linearity-affine) with $a = 2$ and $c = 1$:
>
> $$\begin{aligned}
> {\mathbb{E}\mathopen{}\left[2X + 1\right]\mathclose{}}
> &= 2{\mathbb{E}\mathopen{}\left[X\right]\mathclose{}} + 1
> && \text{(expectation of a linear function)} \\
> &= 2 \cdot\tfrac{1}{2} + 1
> && \text{(substitute } {\mathbb{E}\mathopen{}\left[X\right]\mathclose{}} = \tfrac{1}{2} \text{)} \\
> &= 2
> && \text{(evaluate)}
> \end{aligned}$$

> **NOTE:**
>
> **Lemma 1 (Linearity of expectation for finite sums)** For [random variables](random-variables.llms.md#def-random-variable) $X_1, \ldots, X_n$ with defined [expectations](expectation.llms.md#def-expectation), and constants $a_1, \ldots, a_n$:
>
> $${\mathbb{E}\mathopen{}\left[\sum_{i=1}^na_i X_i\right]\mathclose{}} = \sum_{i=1}^na_i {\mathbb{E}\mathopen{}\left[X_i\right]\mathclose{}}$$

> **NOTE:**
>
> *Proof*. Prove this by induction on $n$, applying [linearity of expectation](expectation.llms.md#thm-linearity-expectation) for two variables in each step.
>
> For $n = 1$:
>
> $$\begin{aligned}
> {\mathbb{E}\mathopen{}\left[a_1 X_1\right]\mathclose{}}
> &= {\mathbb{E}\mathopen{}\left[a_1 X_1 + 0 \cdot X_1\right]\mathclose{}}
> && \text{(} 0 \cdot X_1 = 0 \text{)} \\
> &= {\mathbb{E}\mathopen{}\left[a_1 X_1 + 0 \cdot X_1 + 0\right]\mathclose{}}
> && \text{(} v + 0 = v \text{)} \\
> &= a_1 {\mathbb{E}\mathopen{}\left[X_1\right]\mathclose{}} + 0 \cdot{\mathbb{E}\mathopen{}\left[X_1\right]\mathclose{}} + 0
> && \text{(linearity of expectation, } a = a_1, b = 0, c = 0 \text{)} \\
> &= a_1 {\mathbb{E}\mathopen{}\left[X_1\right]\mathclose{}} + 0
> && \text{(} 0 \cdot v = 0 \text{)} \\
> &= a_1 {\mathbb{E}\mathopen{}\left[X_1\right]\mathclose{}}
> && \text{(} v + 0 = v \text{)}
> \end{aligned}$$
>
> For the inductive step, assume the lemma holds for $n - 1$ variables, and let $W \stackrel{\text{def}}{=}\sum_{i=1}^{n-1} a_i X_i$:
>
> $$\begin{aligned}
> {\mathbb{E}\mathopen{}\left[\sum_{i=1}^na_i X_i\right]\mathclose{}}
> &= {\mathbb{E}\mathopen{}\left[W + a_n X_n\right]\mathclose{}}
> && \text{(split off the last term)} \\
> &= {\mathbb{E}\mathopen{}\left[1 \cdot W + a_n X_n\right]\mathclose{}}
> && \text{(} 1 \cdot W = W \text{)} \\
> &= {\mathbb{E}\mathopen{}\left[1 \cdot W + a_n X_n + 0\right]\mathclose{}}
> && \text{(} v + 0 = v \text{)} \\
> &= 1 \cdot{\mathbb{E}\mathopen{}\left[W\right]\mathclose{}} + a_n {\mathbb{E}\mathopen{}\left[X_n\right]\mathclose{}} + 0
> && \text{(linearity of expectation, } a = 1, b = a_n, c = 0 \text{)} \\
> &= {\mathbb{E}\mathopen{}\left[W\right]\mathclose{}} + a_n {\mathbb{E}\mathopen{}\left[X_n\right]\mathclose{}} + 0
> && \text{(} 1 \cdot v = v \text{)} \\
> &= {\mathbb{E}\mathopen{}\left[W\right]\mathclose{}} + a_n {\mathbb{E}\mathopen{}\left[X_n\right]\mathclose{}}
> && \text{(} v + 0 = v \text{)} \\
> &= \sum_{i=1}^{n-1} a_i {\mathbb{E}\mathopen{}\left[X_i\right]\mathclose{}} + a_n {\mathbb{E}\mathopen{}\left[X_n\right]\mathclose{}}
> && \text{(inductive hypothesis)} \\
> &= \sum_{i=1}^na_i {\mathbb{E}\mathopen{}\left[X_i\right]\mathclose{}}
> && \text{(include the last term in the sum)}
> \end{aligned}$$

> **NOTE:**
>
> **Example 15 (Expected total of five dice)** Let $X_1, \ldots, X_5$ be the [outcomes](probability-basics.llms.md#def-experiment-outcome) of five rolls of a fair die. Each roll has [expectation](expectation.llms.md#def-expectation) ${\mathbb{E}\mathopen{}\left[X_i\right]\mathclose{}} = 3.5$. Applying [Lemma 1](#lem-linearity-finite-sum) with every $a_i = 1$ gives the expected total:
>
> $$\begin{aligned}
> {\mathbb{E}\mathopen{}\left[\sum_{i=1}^5 X_i\right]\mathclose{}}
> &= \sum_{i=1}^5 {\mathbb{E}\mathopen{}\left[X_i\right]\mathclose{}}
> && \text{(linearity of expectation for finite sums)} \\
> &= 5 \cdot 3.5
> && \text{(each roll has expectation } 3.5 \text{)} \\
> &= 17.5
> && \text{(multiply)}
> \end{aligned}$$

> **NOTE:**
>
> **Exercise 4 (Why the sample mean is a random variable)** Let $X_1, \ldots, X_n$ be independent draws from the same distribution, each with population mean $\mu$ and variance $\sigma^2$, and let $\bar X = \frac{1}{n}\sum_{i=1}^nX_i$ be their sample mean.
>
> Use [Theorem 5](#thm-linearity-expectation) to show that $\mathbb{E}[\bar X] = \mu$, and say in one sentence what that does *not* tell us.

> **NOTE:**
>
> *Solution 4*. Pull the constant $1/n$ out and distribute the sum over the terms, both by [Theorem 5](#thm-linearity-expectation):
>
> $$\begin{aligned}
> \mathbb{E}[\bar X]
> &= \mathbb{E}\mathopen{}\left[\frac{1}{n}\sum_{i=1}^nX_i\right]\mathclose{} \\
> &= \frac{1}{n}\sum_{i=1}^n\mathbb{E}[X_i] \\
> &= \frac{1}{n}\,(n\mu) \\
> &= \mu
> \end{aligned}$$
>
> So the sample mean is right *on average*. Independence was never used: [Theorem 5](#thm-linearity-expectation) holds regardless, so this much would be true even for draws that influence one another.
>
> What it does not tell us is how far any *particular* sample mean falls from $\mu$ — that is a statement about variance, not expectation, and it is where independence does the work. The distinction matters because an estimator or fitted model is a function of one particular sample. Knowing that the procedure is right on average says nothing about the estimate actually in front of you, and separating those two statements is foundational to understanding bias and variance.

> **NOTE:**
>
> **Theorem 6 (The expectation of a sample mean)** Let $X_1, \ldots, X_n$ be random variables, with $n \ge 1$, that each have finite population mean $\mu$, and let $\bar X \stackrel{\text{def}}{=}\frac{1}{n}\sum_{i=1}^nX_i$. The $X_i$ need not be independent. Then
>
> $$\mathbb{E}[\bar X] = \mu$$

> **NOTE:**
>
> *Proof*. This is the solution to [Exercise 4](#exr-linearity-use), worked in [Solution 4](#sol-linearity-use). It follows from [Theorem 5](#thm-linearity-expectation), which needs no independence and applies because each $\mathbb{E}[X_i] = \mu$ is finite.

# 4 Conditional expectations

> **NOTE:**
>
> **Definition 3 (Conditional expectation)**
>
> Let $X$ and $Y$ be [jointly distributed random variables](random-variables.llms.md#def-jointly-distributed), and $x$ a value at which the [conditional distribution](random-variables.llms.md#def-cond-distribution) of $Y$ given $X = x$ is defined. The **conditional expectation** of $Y$ given $X = x$ is the mean of $Y$’s possible values, each weighted by its [probability](probability-basics.llms.md#def-probability) given $X = x$ [\[8\]](#ref-wikipedia_conditional_expectation). It is the [integral of](random-variables.llms.md#def-cond-distribution-integral) $y$ against the conditional distribution of $Y$ given $X = x$:
>
> $${\mathbb{E}\mathopen{}\left[Y \mid X = x\right]\mathclose{}} \stackrel{\text{def}}{=}\int_{\mathcal{R}(Y)} y \, \Pr(Y \in dy \mid X = x) \tag{20}$$
>
> The conditional expectation is defined only when this integral [converges absolutely](https://morrison-lab.github.io/mds/measures-integrals.html#def-absolutely-integrable).

> **NOTE:**
>
> **Example 16 (Conditional expectation from real trial and birthweight data)** **Discrete case.** Continuing the [vaccine trial example](random-variables.llms.md#exm-cond-pmf), score the vaccine trial’s response levels $\text{small} = 1$, $\text{moderate} = 2$, $\text{large} = 3$. The [conditional PMF](random-variables.llms.md#def-cond-pmf) of $Y$ given $X = \text{placebo}$, from the [vaccine trial example](random-variables.llms.md#exm-cond-pmf), is:
>
> $$\begin{aligned}
> \mathbb{P}(Y = \text{small} \mid X = \text{placebo}) &= \tfrac{25}{38}
> \\
> \mathbb{P}(Y = \text{moderate} \mid X = \text{placebo}) &= \tfrac{8}{38}
> \\
> \mathbb{P}(Y = \text{large} \mid X = \text{placebo}) &= \tfrac{5}{38}
> \end{aligned}$$
>
> The conditional PMF is a [conditional density](random-variables.llms.md#def-cond-density) with respect to [counting measure](https://morrison-lab.github.io/mds/measures-measure-spaces.html#def-counting-measure), and an [integral](https://morrison-lab.github.io/mds/measures-integrals.html#def-integral) against counting measure is a [sum](https://morrison-lab.github.io/mds/algebra-sums.html#def-summation), so [Definition 3](#def-cond-expectation) and [the integral against the conditional density](random-variables.llms.md#thm-cond-distribution-integral) give:
>
> $$\begin{aligned}
> {\mathbb{E}\mathopen{}\left[Y \mid X = \text{placebo}\right]\mathclose{}}
> &= 1 \cdot\tfrac{25}{38}
> + 2 \cdot\tfrac{8}{38}
> + 3 \cdot\tfrac{5}{38}
> && \text{(conditional expectation as a sum against the conditional PMF)}
> \\&= \frac{56}{38}
> && \text{(common denominator)}
> \\&\approx 1.47
> && \text{(divide)}
> \end{aligned}
> \tag{21}$$
>
> [Figure 1](#fig-cond-expectation-vaccine) marks the [conditional expectation](#def-cond-expectation) on the conditional PMF.
>
> > **NOTE:**
> >
> > Show code
> >
> > ``` downlit
> > n_total <- sum(n_placebo)
> > score <- 1:3
> > placebo_pmf <- tibble::tibble(
> >   `response score y` = score,
> >   `Conditional probability, P(Y = y | placebo)` = n_placebo / n_total
> > )
> > score_total <- sum(score * n_placebo)
> > mean_score <- score_total / n_total
> >
> > placebo_pmf |>
> >   ggplot2::ggplot() +
> >   ggplot2::aes(
> >     x = `response score y`,
> >     y = `Conditional probability, P(Y = y | placebo)`
> >   ) +
> >   ggplot2::geom_col(width = 0.6) +
> >   ggplot2::geom_vline(xintercept = mean_score, linetype = "dashed")
> > ```
> >
> > [![Bar chart of the placebo group's conditional PMF over scores 1 to 3, with a dashed vertical line at the mean, between scores 1 and 2.](expectation_files/figure-html/cond-expectation-vaccine-plot-1.png)](expectation_files/figure-html/cond-expectation-vaccine-plot-1.png "Figure 1: Conditional mean response score in the placebo group (dashed line)")
> >
> > Figure 1: [Conditional mean](expectation.llms.md#def-cond-expectation) response score in the placebo group (dashed line)
>
> **Continuous case.** Continuing the [birthweight example](random-variables.llms.md#exm-cond-pdf), $Y \mid X = 40 \sim {\operatorname{N}\mathopen{}\left(3136.15,\, 188.37^2\right)\mathclose{}}$. The mean of a normal distribution is its location parameter (Casella and Berger [\[6\]](#ref-CaseBerg01)), so integrating $y$ against this conditional density, as [the integral against the conditional density](random-variables.llms.md#thm-cond-distribution-integral) allows with [Lebesgue measure](https://morrison-lab.github.io/mds/measures-measure-spaces.html#def-lebesgue-measure), gives:
>
> $$\begin{aligned}
> {\mathbb{E}\mathopen{}\left[Y \mid X = 40\right]\mathclose{}}
> &= \int_{-\infty}^{\infty} y \cdot\mathbb{p}(Y=y \mid X=40)\,dy
> && \text{(conditional expectation as an integral against the conditional PDF)}
> \\&= 3136.15 \text{ g}
> && \text{(the mean of a normal distribution is its location parameter)}
> \end{aligned}
> \tag{22}$$
>
> matching the fitted regression line’s prediction at $x=40$ weeks exactly, as expected since the conditional mean of a bivariate normal *is* the linear regression of $Y$ on $X$.
>
> [Figure 2](#fig-cond-expectation-birthweight) marks the [conditional expectation](expectation.llms.md#def-cond-expectation) on the conditional density.
>
> > **NOTE:**
> >
> > Show code
> >
> > ``` downlit
> > y_min <- cond_mean - 4 * cond_sd
> > y_max <- cond_mean + 4 * cond_sd
> > y_grid <- seq(y_min, y_max, length.out = 200)
> > density_at_y <- dnorm(y_grid, mean = cond_mean, sd = cond_sd)
> > cond_curve <- tibble::tibble(
> >   `birthweight y (g)` = y_grid,
> >   `Conditional density, p(Y = y | X = 40)` = density_at_y
> > )
> >
> > cond_curve |>
> >   ggplot2::ggplot() +
> >   ggplot2::aes(
> >     x = `birthweight y (g)`,
> >     y = `Conditional density, p(Y = y | X = 40)`
> >   ) +
> >   ggplot2::geom_line() +
> >   ggplot2::geom_vline(xintercept = cond_mean, linetype = "dashed")
> > ```
> >
> > [![Bell-shaped density of birthweight at 40 weeks, with a dashed vertical line through its peak, which is the mean.](expectation_files/figure-html/cond-expectation-birthweight-plot-1.png)](expectation_files/figure-html/cond-expectation-birthweight-plot-1.png "Figure 2: Conditional mean birthweight at 40 weeks (dashed line)")
> >
> > Figure 2: [Conditional mean](expectation.llms.md#def-cond-expectation) birthweight at 40 weeks (dashed line)

> **NOTE:**
>
> **Definition 4 (Conditional density: mixed case)** Suppose exactly one of $X, Y$ is discrete and the other is continuous, with [joint density-mass function](random-variables.llms.md#def-joint-density-mass) $\mathbb{p}(X = x,\, Y = y)$.
>
> $X$ discrete, $Y$ continuous. Here $\mathbb{p}(X=x,\,Y=y)$ is, for each fixed $x$, a probability density in $y$, with $\int_{y \in \mathcal{R}(Y)} \mathbb{p}(X=x,\,Y=y)\,dy = \mathbb{P}(X=x)$. The conditional PDF of $Y$ given $X = x$ (for values of $x$ with $\mathbb{P}(X = x) > 0$) is:
>
> $$\mathbb{p}(Y = y \mid X = x) \stackrel{\text{def}}{=}\frac{\mathbb{p}(X = x,\, Y = y)}{\mathbb{P}(X = x)}$$
>
> $X$ continuous, $Y$ discrete. Here $\mathbb{p}(X=x,\,Y=y)$ is, for each fixed $y$, a probability density in $x$, and $\sum_{y \in \mathcal{R}(Y)} \mathbb{p}(X=x,\,Y=y) = \mathbb{p}(X=x)$ is a density of $X$. The conditional PMF of $Y$ given $X = x$ (for values of $x$ with $\mathbb{p}(X = x) > 0$) is:
>
> $$\mathbb{P}(Y = y \mid X = x) \stackrel{\text{def}}{=}\frac{\mathbb{p}(X = x,\, Y = y)}{\mathbb{p}(X = x)}$$

> **NOTE:**
>
> **Corollary 3 (The conditional expectation of a discrete or continuous** $Y$ is a sum or an integral) Let $X$ and $Y$ be [jointly distributed random variables](random-variables.llms.md#def-jointly-distributed), each [discrete](random-variables.llms.md#def-discrete-rv) or [continuous](random-variables.llms.md#def-continuous-rv), and $x$ a value at which the [conditional PMF](random-variables.llms.md#def-cond-pmf) or [PDF](random-variables.llms.md#def-cond-pdf) of $Y$ given $X = x$ is defined. When exactly one of $X$ and $Y$ is discrete, [Definition 4](#def-cond-mixed) defines them.
>
> **Discrete** $Y$. The [conditional expectation](#def-cond-expectation) of $Y$ given $X = x$ is the [sum](https://morrison-lab.github.io/mds/algebra-sums.html#def-summation) of the values of $Y$, each weighted by its conditional PMF:
>
> $${\mathbb{E}\mathopen{}\left[Y \mid X = x\right]\mathclose{}} = \sum_{y \in \mathcal{R}(Y)} y \cdot\mathbb{P}(Y = y \mid X = x) \tag{23}$$
>
> **Continuous** $Y$. The conditional expectation of $Y$ given $X = x$ is the [integral](https://morrison-lab.github.io/mds/measures-integrals.html#def-integral) of the values of $Y$, each weighted by its [conditional PDF](random-variables.llms.md#def-cond-pdf):
>
> $${\mathbb{E}\mathopen{}\left[Y \mid X = x\right]\mathclose{}} = \int_{\mathcal{R}(Y)} y \cdot\mathbb{p}(Y = y \mid X = x)\,dy \tag{24}$$
>
> In each case, the conditional expectation is defined exactly when the sum or integral [converges absolutely](https://morrison-lab.github.io/mds/measures-integrals.html#def-absolutely-integrable).

> **NOTE:**
>
> *Proof*. Take [counting measure](https://morrison-lab.github.io/mds/measures-measure-spaces.html#def-counting-measure) as the reference [measure](https://morrison-lab.github.io/mds/measures-measure-spaces.html#def-measure) for $X$ or $Y$ when it is [discrete](random-variables.llms.md#def-discrete-rv), and [Lebesgue measure](https://morrison-lab.github.io/mds/measures-measure-spaces.html#def-lebesgue-measure) when it is [continuous](random-variables.llms.md#def-continuous-rv). The [joint PMF](random-variables.llms.md#def-joint-pmf), [joint PDF](random-variables.llms.md#def-joint-pdf) or [joint density-mass function](random-variables.llms.md#def-joint-density-mass) of $X$ and $Y$ is then a [density](random-variables.llms.md#def-density-measure) of their [joint distribution](random-variables.llms.md#def-joint-distribution) with respect to the [product measure](https://morrison-lab.github.io/mds/measures-product.html#def-product-measure), and its [integral](https://morrison-lab.github.io/mds/measures-integrals.html#def-integral) over $y$ is $\mathbb{P}(X = x)$ or $\mathbb{p}(X = x)$. So the [conditional PMF](random-variables.llms.md#def-cond-pmf) or [PDF](random-variables.llms.md#def-cond-pdf) of $Y$ given $X = x$ is its [conditional density](random-variables.llms.md#def-cond-density). With $g(y) = y$, [the integral against the conditional density](random-variables.llms.md#thm-cond-distribution-integral) turns [Equation 20](#eq-cond-expectation) into an integral of $y$ times that conditional density, and one integral [converges absolutely](https://morrison-lab.github.io/mds/measures-integrals.html#def-absolutely-integrable) exactly when the other does. That integral is a [sum](https://morrison-lab.github.io/mds/algebra-sums.html#def-summation) against counting measure, which gives [Equation 23](#eq-cond-expectation-discrete), and an ordinary integral against Lebesgue measure, which gives [Equation 24](#eq-cond-expectation-continuous).

> **NOTE:**
>
> **Example 17 (Conditional expectation, one discrete variable and one continuous variable)** $X$ discrete, $Y$ continuous. The `plasma` dataset in the `dobson` package (Dobson and Barnett [\[9\]](#ref-dobson4e), Table 6.25) records plasma inorganic phosphate levels (mg/dL) one hour after a glucose tolerance test, for hyperinsulinemic obese (`H-O`) and control (`C`) participants. Let $X$ be group and $Y$ be phosphate level.
>
> Show code
>
> ``` downlit
> plasma_summary <-
>   dobson::plasma |>
>   dplyr::filter(Group %in% c("H-O", "C")) |>
>   dplyr::summarise(
>     .by = Group,
>     n = dplyr::n(),
>     mean = mean(phosphate),
>     sd = sd(phosphate)
>   )
> group_stat <- function(group, stat) {
>   plasma_summary[[stat]][plasma_summary[["Group"]] == group]
> }
> n_ho <- group_stat("H-O", "n")
> n_c <- group_stat("C", "n")
> mean_ho <- group_stat("H-O", "mean")
> sd_ho <- group_stat("H-O", "sd")
> mean_c <- group_stat("C", "mean")
> sd_c <- group_stat("C", "sd")
> pander::pander(plasma_summary)
> ```
>
> | Group |  n  | mean  |   sd   |
> |:-----:|:---:|:-----:|:------:|
> |  H-O  | 11  | 3.945 | 0.7776 |
> |   C   | 12  | 2.783 | 0.4086 |
>
> Modeling phosphate as approximately normal within each group, with parameters set equal to each group’s sample mean and SD, and $\mathbb{P}(X = \text{H-O}) = 11/23$:
>
> $$Y \mid X = \text{H-O} \sim {\operatorname{N}\mathopen{}\left(3.95,\, 0.78^2\right)\mathclose{}}$$ $$Y \mid X = \text{C} \sim {\operatorname{N}\mathopen{}\left(2.78,\, 0.41^2\right)\mathclose{}}$$
>
> By the continuous case of [Corollary 3](#cor-cond-expectation-pmf-pdf), since the mean of a [Gaussian distribution](random-variables.llms.md#def-normal) is its location parameter:
>
> $${\mathbb{E}\mathopen{}\left[Y \mid X = \text{H-O}\right]\mathclose{}} = 3.95 \text{ mg/dL}, \qquad
>   {\mathbb{E}\mathopen{}\left[Y \mid X = \text{C}\right]\mathclose{}} = 2.78 \text{ mg/dL}$$
>
> [Figure 3](#fig-cond-mixed-phosphate) marks each mean on its [conditional density](random-variables.llms.md#def-cond-density).
>
> > **NOTE:**
> >
> > Show code
> >
> > ``` downlit
> > grid_min <- min(mean_ho - 4 * sd_ho, mean_c - 4 * sd_c)
> > grid_max <- max(mean_ho + 4 * sd_ho, mean_c + 4 * sd_c)
> > y_grid <- seq(grid_min, grid_max, length.out = 200)
> > density_ho <- dnorm(y_grid, mean = mean_ho, sd = sd_ho)
> > density_c <- dnorm(y_grid, mean = mean_c, sd = sd_c)
> > curve_ho <- tibble::tibble(
> >   group = "H-O",
> >   `phosphate level y (mg/dL)` = y_grid,
> >   `Conditional density, p(Y = y | X = group)` = density_ho
> > )
> > curve_c <- tibble::tibble(
> >   group = "C",
> >   `phosphate level y (mg/dL)` = y_grid,
> >   `Conditional density, p(Y = y | X = group)` = density_c
> > )
> > group_curves <- dplyr::bind_rows(curve_ho, curve_c)
> > group_means <- dplyr::tribble(
> >   ~group, ~mean,
> >   "H-O", mean_ho,
> >   "C", mean_c
> > )
> > mean_mapping <- ggplot2::aes(xintercept = mean, color = group)
> >
> > group_curves |>
> >   ggplot2::ggplot() +
> >   ggplot2::aes(
> >     x = `phosphate level y (mg/dL)`,
> >     y = `Conditional density, p(Y = y | X = group)`,
> >     color = group
> >   ) +
> >   ggplot2::geom_line() +
> >   ggplot2::geom_vline(
> >     mapping = mean_mapping, data = group_means, linetype = "dashed"
> >   )
> > ```
> >
> > [![Two overlapping bell curves, one per group, each with a dashed vertical line at its mean. The hyperinsulinemic obese curve sits farther right.](expectation_files/figure-html/cond-mixed-phosphate-plot-1.png)](expectation_files/figure-html/cond-mixed-phosphate-plot-1.png "Figure 3: Conditional densities of phosphate level, with means (dashed)")
> >
> > Figure 3: [Conditional densities](random-variables.llms.md#def-cond-density) of phosphate level, with [means](expectation.llms.md#def-expectation) (dashed)
>
> $X$ continuous, $Y$ discrete. The `senility` dataset in the `dobson` package (Dobson and Barnett [\[9\]](#ref-dobson4e), Table 7.8) records, for 54 elderly people, a WAIS (Wechsler Adult Intelligence Scale) score and whether symptoms of senility were present. Let $X$ be WAIS score and $Y$ indicate senility symptoms.
>
> Show code
>
> ``` downlit
> senility_fit <- glm(s ~ x, data = dobson::senility, family = binomial)
> b0 <- coef(senility_fit)[["(Intercept)"]]
> b1 <- coef(senility_fit)[["x"]]
> pander::pander(coef(senility_fit))
> ```
>
> | (Intercept) |    x    |
> |:-----------:|:-------:|
> |    2.404    | -0.3235 |
>
> Modeling $\mathbb{P}(Y = 1 \mid X = x)$ with the fitted logistic regression:
>
> $$\operatorname{logit}\mathbb{P}(Y = 1 \mid X = x) = 2.4040 - 0.3235\, x$$
>
> By the discrete case of [Corollary 3](#cor-cond-expectation-pmf-pdf), since $Y \mid X=x$ is [Bernoulli](random-variables.llms.md#def-bernoulli):
>
> $$\begin{aligned}
> {\mathbb{E}\mathopen{}\left[Y \mid X = x\right]\mathclose{}} &= 0 \cdot\mathbb{P}(Y=0 \mid X=x) + 1 \cdot\mathbb{P}(Y=1 \mid X=x)
> && \text{(conditional expectation of a discrete } Y \text{)}
> \\&= \mathbb{P}(Y=1 \mid X=x)
> && \text{(simplify)}
> \\&= \frac{1}{1 + \text{e}^{-(2.4040 - 0.3235\, x)}}
> && \text{(invert the logit)}
> \end{aligned}
> \tag{25}$$
>
> Show code
>
> ``` downlit
> senility_p10 <- predict(
>   senility_fit,
>   newdata = tibble::tibble(x = 10),
>   type = "response"
> )
> senility_p15 <- predict(
>   senility_fit,
>   newdata = tibble::tibble(x = 15),
>   type = "response"
> )
> ```
>
> At $x = 10$: ${\mathbb{E}\mathopen{}\left[Y \mid X=10\right]\mathclose{}} = 0.3$. At $x = 15$: ${\mathbb{E}\mathopen{}\left[Y \mid X=15\right]\mathclose{}} = 0.08$ — a lower WAIS score is associated with higher predicted probability of senility symptoms.
>
> [Figure 4](#fig-cond-mixed-senility) plots this [conditional expectation](#def-cond-expectation) as a function of the WAIS score.
>
> > **NOTE:**
> >
> > Show code
> >
> > ``` downlit
> > score_min <- min(dobson::senility[["x"]])
> > score_max <- max(dobson::senility[["x"]])
> > score_grid <- seq(score_min, score_max, length.out = 100)
> > wais <- tibble::tibble(x = score_grid)
> > fitted_prob <- predict(senility_fit, newdata = wais, type = "response")
> > fitted_curve <- tibble::tibble(
> >   `WAIS score x` = wais[["x"]],
> >   `Probability of symptoms, P(Y = 1 | X = x)` = fitted_prob
> > )
> > observed <- dplyr::rename(
> >   dobson::senility,
> >   `WAIS score x` = x,
> >   `Probability of symptoms, P(Y = 1 | X = x)` = s
> > )
> > marked <- dplyr::tribble(
> >   ~`WAIS score x`, ~`Probability of symptoms, P(Y = 1 | X = x)`,
> >   10, senility_p10,
> >   15, senility_p15
> > )
> >
> > fitted_curve |>
> >   ggplot2::ggplot() +
> >   ggplot2::aes(
> >     x = `WAIS score x`,
> >     y = `Probability of symptoms, P(Y = 1 | X = x)`
> >   ) +
> >   ggplot2::geom_line() +
> >   ggplot2::geom_point(data = observed, alpha = 0.3) +
> >   ggplot2::geom_point(data = marked, shape = 18, size = 5, color = "#D55E00")
> > ```
> >
> > [![A falling S-shaped curve over the observed responses, which sit at 0 or 1, with the points at WAIS scores 10 and 15 marked on the curve.](expectation_files/figure-html/cond-mixed-senility-plot-1.png)](expectation_files/figure-html/cond-mixed-senility-plot-1.png "Figure 4: Fitted probability of senility symptoms by WAIS score")
> >
> > Figure 4: Fitted [probability](probability-basics.llms.md#def-probability) of senility symptoms by WAIS score

> **NOTE:**
>
> **Definition 5 (Conditional expectation function)** The **conditional expectation function** ${\mathbb{E}\mathopen{}\left[Y \mid X\right]\mathclose{}}$ is the function (and hence random variable) of $X$ obtained by evaluating ${\mathbb{E}\mathopen{}\left[Y \mid X = x\right]\mathclose{}}$ at $X$; specifically, ${\mathbb{E}\mathopen{}\left[Y \mid X\right]\mathclose{}} = g(X)$ where $g(x) \stackrel{\text{def}}{=}{\mathbb{E}\mathopen{}\left[Y \mid X = x\right]\mathclose{}}$.

> **NOTE:**
>
> **Example 18 (The conditional expectation function of the birthweight model)** Continuing the [birthweight example](random-variables.llms.md#exm-cond-pdf) and [Example 16](#exm-cond-expectation), $(X, Y)$ (gestational age, birthweight) is modeled as bivariate normal. The general form of the [conditional mean](#def-cond-expectation-function) derived in the [birthweight example](random-variables.llms.md#exm-cond-pdf), evaluated at an arbitrary $x$ instead of just $x=40$, gives the conditional expectation function directly:
>
> $$\begin{aligned}
> g(x) &= \mu_Y + \rho\frac{\sigma_Y}{\sigma_X}(x-\mu_X)
> \\&= -1484.9846 + 115.5283\, x
> \end{aligned}$$
>
> which is exactly the fitted regression line (the general algebraic identity $\mu_Y + \rho\frac{\sigma_Y}{\sigma_X}(x-\mu_X) = \mathopen{}\left(\mu_Y - \rho\frac{\sigma_Y}{\sigma_X}\mu_X\right)\mathclose{} + \rho\frac{\sigma_Y}{\sigma_X}x$ is what makes the bivariate-normal conditional mean linear in $x$). As a check, evaluating at $x = 40$ recovers [Example 16](#exm-cond-expectation)’s result:
>
> $$g(40) = -1484.9846 + 115.5283 \times 40 = 3136.15 \text{ g}$$
>
> [Figure 5](#fig-cond-expectation-function) plots this [conditional expectation function](#def-cond-expectation-function) over the data.
>
> > **NOTE:**
> >
> > Show code
> >
> > ``` downlit
> > observed <- tibble::tibble(
> >   `gestational age x (weeks)` = ga,
> >   `birthweight y (g)` = wt
> > )
> >
> > observed |>
> >   ggplot2::ggplot() +
> >   ggplot2::aes(x = `gestational age x (weeks)`, y = `birthweight y (g)`) +
> >   ggplot2::geom_point() +
> >   ggplot2::geom_abline(intercept = intercept, slope = beta, color = "#0072B2") +
> >   ggplot2::annotate(
> >     "point",
> >     x = x0, y = cond_mean,
> >     shape = 18, size = 5, color = "#D55E00"
> >   )
> > ```
> >
> > [![Scatter plot of birthweight against gestational age with a rising straight line through the points and one marked point on the line at 40 weeks.](expectation_files/figure-html/cond-expectation-function-plot-1.png)](expectation_files/figure-html/cond-expectation-function-plot-1.png "Figure 5: Conditional expectation function of birthweight, over the data")
> >
> > Figure 5: [Conditional expectation function](expectation.llms.md#def-cond-expectation-function) of birthweight, over the data

> **NOTE:**
>
> **Definition 6 (Conditional expectation of a function of** $X$ and $Y$)
>
> Let $X$ and $Y$ be [jointly distributed random variables](random-variables.llms.md#def-jointly-distributed), $h$ a [function](https://morrison-lab.github.io/mcs/chapters/functions.html#def-function) of two [arguments](https://morrison-lab.github.io/mcs/chapters/functions.html#def-argument), and $x$ a value at which the [conditional distribution](random-variables.llms.md#def-cond-distribution) of $Y$ given $X = x$ is defined. The **conditional expectation** of $h(X, Y)$ given $X = x$ is the [integral of](random-variables.llms.md#def-cond-distribution-integral) $h(x, y)$ against the conditional distribution of $Y$ given $X = x$:
>
> $${\mathbb{E}\mathopen{}\left[h(X, Y) \mid X = x\right]\mathclose{}} \stackrel{\text{def}}{=}\int_{\mathcal{R}(Y)} h(x, y) \, \Pr(Y \in dy \mid X = x) \tag{26}$$
>
> when this integral [converges absolutely](https://morrison-lab.github.io/mds/measures-integrals.html#def-absolutely-integrable). Evaluating this function of $x$ at $X$ gives the random variable ${\mathbb{E}\mathopen{}\left[h(X, Y) \mid X\right]\mathclose{}}$.

> **NOTE:**
>
> **Example 19 (The second flip, given the first)**
>
> In the [joint PMF of two coin flips](random-variables.llms.md#exm-joint-pmf), write $X$ for the first flip and $Y$ for the total number of heads. Given $X = 1$, $Y$ is $1$ or $2$ with conditional probability $1/2$ each, and $Y - X$ is the second flip. With $h(x, y) = (y - x)^2$, [Definition 6](#def-cond-expectation-general) and [the integral against the conditional density](random-variables.llms.md#thm-cond-distribution-integral), with [counting measure](https://morrison-lab.github.io/mds/measures-measure-spaces.html#def-counting-measure), under which an integral is a [sum](https://morrison-lab.github.io/mds/algebra-sums.html#def-summation), give:
>
> $$\begin{aligned}
> {\mathbb{E}\mathopen{}\left[(Y - X)^2 \mid X = 1\right]\mathclose{}}
> &= (1 - 1)^2 \cdot\tfrac{1}{2} + (2 - 1)^2 \cdot\tfrac{1}{2}
> && \text{(conditional expectation of a function, as a sum, with } x = 1 \text{)} \\
> &= 0 + \tfrac{1}{2}
> && \text{(evaluate each term)} \\
> &= \tfrac{1}{2}
> && \text{(add)}
> \end{aligned}
> \tag{27}$$

> **NOTE:**
>
> **Corollary 4 (With** $h(x, y) = y$, the general definition gives ${{\mathbb{E}\mathopen{}\left[Y \mid X = x\right]\mathclose{}}}$) For jointly distributed $X$ and $Y$ and $h(x, y) = y$, [Definition 6](#def-cond-expectation-general) gives the conditional expectation of $Y$ given $X = x$ from [Definition 3](#def-cond-expectation):
>
> $${\mathbb{E}\mathopen{}\left[h(X, Y) \mid X = x\right]\mathclose{}} = {\mathbb{E}\mathopen{}\left[Y \mid X = x\right]\mathclose{}}$$

> **NOTE:**
>
> *Proof*. $$\begin{aligned}
> {\mathbb{E}\mathopen{}\left[h(X, Y) \mid X = x\right]\mathclose{}}
> &= \int_{\mathcal{R}(Y)} h(x, y) \, \Pr(Y \in dy \mid X = x)
> && \text{(conditional expectation of a function)} \\
> &= \int_{\mathcal{R}(Y)} y \, \Pr(Y \in dy \mid X = x)
> && \text{(} h(x, y) = y \text{)} \\
> &= {\mathbb{E}\mathopen{}\left[Y \mid X = x\right]\mathclose{}}
> && \text{(conditional expectation)}
> \end{aligned}
> \tag{28}$$

> **NOTE:**
>
> **Theorem 7 (Conditional LOTUS, discrete case)** Let $X$ and $Y$ be jointly distributed discrete random variables, $h$ a function of two arguments, $W \stackrel{\text{def}}{=}h(X, Y)$, and $x$ a value that $X$ takes with positive [probability](probability-basics.llms.md#def-probability), that is, $\mathbb{P}(X = x) > 0$. Then $W$ is [discrete](random-variables.llms.md#def-discrete-rv), that is, the [range of](random-variables.llms.md#def-range) $W$ is [countable](https://morrison-lab.github.io/mcs/chapters/cardinality.html#def-countable-set):
>
> $${\mathopen{}\left|\mathcal{R}(W)\right|\mathclose{}} \le {\mathopen{}\left|{\mathbb{Z}_{> 0}}\right|\mathclose{}}
> \tag{29}$$
>
> The [sum](https://morrison-lab.github.io/mds/algebra-sums.html#def-summation) for ${{\mathbb{E}\mathopen{}\left[W \mid X = x\right]\mathclose{}}}$ in the discrete case of [Corollary 3](#cor-cond-expectation-pmf-pdf) [converges absolutely](https://morrison-lab.github.io/mds/measures-integrals.html#def-absolutely-integrable) exactly when the sum for ${{\mathbb{E}\mathopen{}\left[h(X, Y) \mid X = x\right]\mathclose{}}}$ that [Definition 6](#def-cond-expectation-general) gives, with [counting measure](https://morrison-lab.github.io/mds/measures-measure-spaces.html#def-counting-measure) as the reference [measure](https://morrison-lab.github.io/mds/measures-measure-spaces.html#def-measure) for $Y$, converges absolutely:
>
> $$\sum_{w \in \mathcal{R}(W)} \mathopen{}\left|w\right|\mathclose{} \cdot\mathbb{P}(W = w \mid X = x) < \infty
> \iff
> \sum_{y \in \mathcal{R}(Y)} \mathopen{}\left|h(x, y)\right|\mathclose{} \cdot\mathbb{P}(Y = y \mid X = x) < \infty
> \tag{30}$$
>
> When both sums [converge absolutely](https://morrison-lab.github.io/mds/measures-integrals.html#def-absolutely-integrable), ${{\mathbb{E}\mathopen{}\left[h(X, Y) \mid X = x\right]\mathclose{}}}$ from [Definition 6](#def-cond-expectation-general) equals ${{\mathbb{E}\mathopen{}\left[W \mid X = x\right]\mathclose{}}}$ from [Definition 3](#def-cond-expectation):
>
> $$\sum_{y \in \mathcal{R}(Y)} h(x, y) \cdot\mathbb{P}(Y = y \mid X = x)
> = \sum_{w \in \mathcal{R}(W)} w \cdot\mathbb{P}(W = w \mid X = x)
> \tag{31}$$

> **NOTE:**
>
> *Proof*. $W$ is discrete because its range is contained in ${\mathopen{}\left\{h(u, y) : u \in \mathcal{R}(X),\, y \in \mathcal{R}(Y)\right\}\mathclose{}}$, which is countable. For each $w \in \mathcal{R}(W)$, the event ${\mathopen{}\left\{X = x,\, W = w\right\}\mathclose{}}$ is the disjoint union of the events ${\mathopen{}\left\{X = x,\, Y = y\right\}\mathclose{}}$ over the values $y \in \mathcal{R}(Y)$ with $h(x, y) = w$, so:
>
> $$\begin{aligned}
> \mathbb{P}(W = w \mid X = x)
> &= \frac{\mathbb{P}(X = x,\, W = w)}{\mathbb{P}(X = x)}
> && \text{(conditional PMF of } W \text{)} \\
> &= \frac{1}{\mathbb{P}(X = x)} \sum_{\substack{y \in \mathcal{R}(Y) \\ h(x, y) = w}} \mathbb{P}(X = x,\, Y = y)
> && \text{(countable additivity over the disjoint events } {\mathopen{}\left\{X = x,\, Y = y\right\}\mathclose{}} \text{)} \\
> &= \sum_{\substack{y \in \mathcal{R}(Y) \\ h(x, y) = w}} \mathbb{P}(Y = y \mid X = x)
> && \text{(divide each term; conditional PMF of } Y \text{)}
> \end{aligned}$$
>
> Every $y \in \mathcal{R}(Y)$ with $\mathbb{P}(Y = y \mid X = x) > 0$ has $h(x, y) \in \mathcal{R}(W)$, because some outcome has $X = x$ and $Y = y$, and $W = h(x, y)$ there; the other values of $y$ contribute terms equal to $0$. So the groups ${\mathopen{}\left\{y \in \mathcal{R}(Y) : h(x, y) = w\right\}\mathclose{}}$, over $w \in \mathcal{R}(W)$, contain every $y$ with a non-zero term, each exactly once:
>
> $$\begin{aligned}
> {\mathbb{E}\mathopen{}\left[W \mid X = x\right]\mathclose{}}
> &= \sum_{w \in \mathcal{R}(W)} w \cdot\mathbb{P}(W = w \mid X = x)
> && \text{(conditional expectation of a discrete } W \text{)} \\
> &= \sum_{w \in \mathcal{R}(W)} w \cdot\sum_{\substack{y \in \mathcal{R}(Y) \\ h(x, y) = w}} \mathbb{P}(Y = y \mid X = x)
> && \text{(the display above)} \\
> &= \sum_{w \in \mathcal{R}(W)} \sum_{\substack{y \in \mathcal{R}(Y) \\ h(x, y) = w}} w \cdot\mathbb{P}(Y = y \mid X = x)
> && \text{(distribute } w \text{ into the inner sum)} \\
> &= \sum_{w \in \mathcal{R}(W)} \sum_{\substack{y \in \mathcal{R}(Y) \\ h(x, y) = w}} h(x, y) \cdot\mathbb{P}(Y = y \mid X = x)
> && \text{(} w = h(x, y) \text{ for every term of the inner sum)} \\
> &= \sum_{y \in \mathcal{R}(Y)} h(x, y) \cdot\mathbb{P}(Y = y \mid X = x)
> && \text{(the groups contain every non-zero term once)} \\
> &= {\mathbb{E}\mathopen{}\left[h(X, Y) \mid X = x\right]\mathclose{}}
> && \text{(conditional expectation of a function, as a sum against counting measure)}
> \end{aligned}
> \tag{32}$$
>
> The same steps with $\mathopen{}\left|w\right|\mathclose{}$ and $\mathopen{}\left|h(x, y)\right|\mathclose{}$ in place of $w$ and $h(x, y)$ regroup a sum of non-negative terms, which is valid whether or not it converges, so one sum converges absolutely exactly when the other does, and then the regrouping above is valid too.

> **NOTE:**
>
> *Remark*. [Definition 6](#def-cond-expectation-general) is the conditional version of [LOTUS](#thm-lotus): for discrete $X$, it is LOTUS applied under the probability measure $\Pr(\cdot \mid X = x)$, and by [Theorem 7](#thm-cond-lotus), results about ${\mathbb{E}\mathopen{}\left[W \mid X\right]\mathclose{}}$ apply to it. $Y$ can also be a pair $(Y, Z)$, with the sum or integral taken over both.

> **NOTE:**
>
> **Theorem 8 (Linearity of conditional expectation)** For jointly distributed $X$ and $Y$, functions $h_1$ and $h_2$ whose conditional expectations given $X = x$ are defined, and constants $a$ and $b$:
>
> $${\mathbb{E}\mathopen{}\left[a h_1(X, Y) + b h_2(X, Y) \mid X = x\right]\mathclose{}} = a{\mathbb{E}\mathopen{}\left[h_1(X, Y) \mid X = x\right]\mathclose{}} + b{\mathbb{E}\mathopen{}\left[h_2(X, Y) \mid X = x\right]\mathclose{}}$$
>
> Evaluating both sides at $X$ gives ${\mathbb{E}\mathopen{}\left[a h_1(X, Y) + b h_2(X, Y) \mid X\right]\mathclose{}} = a{\mathbb{E}\mathopen{}\left[h_1(X, Y) \mid X\right]\mathclose{}} + b{\mathbb{E}\mathopen{}\left[h_2(X, Y) \mid X\right]\mathclose{}}$.

> **NOTE:**
>
> *Proof*. For discrete $Y$:
>
> $$\begin{aligned}
> &{\mathbb{E}\mathopen{}\left[a h_1(X, Y) + b h_2(X, Y) \mid X = x\right]\mathclose{}}
> \\&= \sum_{y \in \mathcal{R}(Y)} \mathopen{}\left(a h_1(x, y) + b h_2(x, y)\right)\mathclose{} \cdot\mathbb{P}(Y = y \mid X = x)
> && \text{(conditional expectation of a function; an integral against counting measure is a sum)} \\
> &= a \sum_{y \in \mathcal{R}(Y)} h_1(x, y) \cdot\mathbb{P}(Y = y \mid X = x) + b \sum_{y \in \mathcal{R}(Y)} h_2(x, y) \cdot\mathbb{P}(Y = y \mid X = x)
> && \text{(distribute the sum over the terms; factor out the constants)} \\
> &= a{\mathbb{E}\mathopen{}\left[h_1(X, Y) \mid X = x\right]\mathclose{}} + b{\mathbb{E}\mathopen{}\left[h_2(X, Y) \mid X = x\right]\mathclose{}}
> && \text{(conditional expectation of a function; an integral against counting measure is a sum)}
> \end{aligned}
> \tag{33}$$
>
> Splitting the sum is valid because both sums converge absolutely. For continuous $Y$, the same steps hold with integrals over $y$ in place of the sums, by linearity of the integral: unlike [Theorem 5](#thm-linearity-expectation), only one variable, $y$, is integrated, against one conditional density.

> **NOTE:**
>
> **Example 20 (Linearity, given the first flip)** Continuing [Example 19](#exm-cond-expectation-general), given $X = 1$, $Y$ is $1$ or $2$ with probability $1/2$ each, so ${\mathbb{E}\mathopen{}\left[Y \mid X = 1\right]\mathclose{}} = 3/2$ and
>
> $$\begin{aligned}
> {\mathbb{E}\mathopen{}\left[Y^2 \mid X = 1\right]\mathclose{}} &= (1 + 4)/2 \\
> &= 5/2.
> \end{aligned}$$
>
> By [Theorem 8](#thm-cond-linearity) with
>
> $$\begin{aligned}
> a &= b \\
> &= 1:
> \end{aligned}$$
>
> $$\begin{aligned}
> {\mathbb{E}\mathopen{}\left[Y + Y^2 \mid X = 1\right]\mathclose{}}
> &= {\mathbb{E}\mathopen{}\left[Y \mid X = 1\right]\mathclose{}} + {\mathbb{E}\mathopen{}\left[Y^2 \mid X = 1\right]\mathclose{}}
> && \text{(linearity of conditional expectation)} \\
> &= \tfrac{3}{2} + \tfrac{5}{2}
> && \text{(substitute)} \\
> &= 4
> && \text{(add)}
> \end{aligned}$$
>
> As a check, directly:
>
> $$\begin{aligned}
> (1 + 1) \cdot\tfrac{1}{2} + (2 + 4) \cdot\tfrac{1}{2} &= 1 + 3 \\
> &= 4.
> \end{aligned}$$

> **NOTE:**
>
> **Theorem 9 (A function of** $X$ factors out of a conditional expectation given $X$) For jointly distributed $X$ and $Y$, a function $g$ of one argument, and a function $h$ of two arguments whose conditional expectation given $X = x$ is defined:
>
> $${\mathbb{E}\mathopen{}\left[g(X)\,h(X, Y) \mid X = x\right]\mathclose{}} = g(x) \cdot{\mathbb{E}\mathopen{}\left[h(X, Y) \mid X = x\right]\mathclose{}}$$
>
> Evaluating both sides at $X$ gives ${\mathbb{E}\mathopen{}\left[g(X)\,h(X, Y) \mid X\right]\mathclose{}} = g(X) \cdot{\mathbb{E}\mathopen{}\left[h(X, Y) \mid X\right]\mathclose{}}$. In particular, taking $h = 1$ gives ${\mathbb{E}\mathopen{}\left[g(X) \mid X\right]\mathclose{}} = g(X)$.

> **NOTE:**
>
> *Proof*. For discrete $Y$:
>
> $$\begin{aligned}
> {\mathbb{E}\mathopen{}\left[g(X)\,h(X, Y) \mid X = x\right]\mathclose{}}
> &= \sum_{y \in \mathcal{R}(Y)} g(x)\,h(x, y) \cdot\mathbb{P}(Y = y \mid X = x)
> && \text{(conditional expectation of a function; an integral against counting measure is a sum)} \\
> &= g(x) \sum_{y \in \mathcal{R}(Y)} h(x, y) \cdot\mathbb{P}(Y = y \mid X = x)
> && \text{(} g(x) \text{ does not depend on } y \text{)} \\
> &= g(x) \cdot{\mathbb{E}\mathopen{}\left[h(X, Y) \mid X = x\right]\mathclose{}}
> && \text{(conditional expectation of a function; an integral against counting measure is a sum)}
> \end{aligned}
> \tag{34}$$
>
> For $h = 1$, the remaining sum is $\sum_{y \in \mathcal{R}(Y)} \mathbb{P}(Y = y \mid X = x) = 1$:
>
> $$\begin{aligned}
> \sum_{y \in \mathcal{R}(Y)} \mathbb{P}(Y = y \mid X = x)
> &= \sum_{y \in \mathcal{R}(Y)} \frac{\mathbb{P}(X = x,\, Y = y)}{\mathbb{P}(X = x)}
> && \text{(definition of the conditional PMF)} \\
> &= \frac{\mathbb{P}(X = x)}{\mathbb{P}(X = x)}
> && \text{(marginal PMF from a joint PMF)} \\
> &= 1
> && \text{(divide)}
> \end{aligned}$$
>
> For continuous $Y$, the same steps hold with integrals over $y$ in place of the sums; the conditional density integrates to 1 by [the marginal density theorem](random-variables.llms.md#thm-marginal-density) (or, in the mixed case, by [the joint density-mass function’s](random-variables.llms.md#def-joint-density-mass) marginal identity).

> **NOTE:**
>
> *Remark*. This result is often summarized as “taking out what is known” (e.g., Ross [\[10\]](#ref-ross-probsim), Section 5.6.4): given $X = x$, any function of $X$ is the known constant $g(x)$.

> **NOTE:**
>
> **Example 21 (Taking out the first flip)** Continuing [Example 20](#exm-cond-linearity), with $g(x) = x$ and $h(x, y) = y$:
>
> $$\begin{aligned}
> {\mathbb{E}\mathopen{}\left[XY \mid X = 1\right]\mathclose{}}
> &= 1 \cdot{\mathbb{E}\mathopen{}\left[Y \mid X = 1\right]\mathclose{}}
> && \text{(a function of } X \text{ factors out)} \\
> &= \tfrac{3}{2}
> && \text{(substitute } {\mathbb{E}\mathopen{}\left[Y \mid X = 1\right]\mathclose{}} = \tfrac{3}{2} \text{)}
> \end{aligned}$$
>
> and
>
> $$\begin{aligned}
> {\mathbb{E}\mathopen{}\left[XY \mid X = 0\right]\mathclose{}} &= 0 \cdot{\mathbb{E}\mathopen{}\left[Y \mid X = 0\right]\mathclose{}} \\
> &= 0.
> \end{aligned}$$
>
> As a check, given $X = 1$ the product $XY$ equals $Y$, which is $1$ or $2$ with probability $1/2$ each.

# 5 Fubini–Tonelli for expectations

> **NOTE:**
>
> **Exercise 5 (Expectation of a sum, given a joint PMF)** Let $(X, Y)$ be discrete with joint probability mass function:
>
> |         | $Y = 0$ | $Y = 1$ |
> |:-------:|:-------:|:-------:|
> | $X = 0$ |  $0.2$  |  $0.3$  |
> | $X = 1$ |  $0.1$  |  $0.4$  |
>
> Compute ${\mathbb{E}\mathopen{}\left[X + Y\right]\mathclose{}}$.

> **NOTE:**
>
> *Solution*. Treating $(X, Y)$ as a single discrete random object taking one of the four values $(0,0)$, $(0,1)$, $(1,0)$, $(1,1)$, LOTUS ([Theorem 4](#thm-lotus)) applied to $g(x, y) = x + y$ gives directly:
>
> $$\begin{aligned}
> {\mathbb{E}\mathopen{}\left[X + Y\right]\mathclose{}}
> &= \sum_{x \in \{0,1\}} \sum_{y \in \{0,1\}} (x + y)\,\mathbb{P}(X = x,\, Y = y) && \text{(LOTUS)} \\
> &= (0{+}0)(0.2) + (0{+}1)(0.3) + (1{+}0)(0.1) + (1{+}1)(0.4) && \text{(expand the four terms)} \\
> &= 0 + 0.3 + 0.1 + 0.8 && \text{(multiply)} \\
> &= 1.2 && \text{(add)}
> \end{aligned}$$
>
> As a check:
>
> $$\begin{aligned}
> {\mathbb{E}\mathopen{}\left[X\right]\mathclose{}} &= 0(0.5) + 1(0.5) \\
> &= 0.5
> \end{aligned}$$
>
> and
>
> $$\begin{aligned}
> {\mathbb{E}\mathopen{}\left[Y\right]\mathclose{}} &= 0(0.3) + 1(0.7) \\
> &= 0.7,
> \end{aligned}$$
>
> so
>
> $$\begin{aligned}
> {\mathbb{E}\mathopen{}\left[X + Y\right]\mathclose{}} &= {\mathbb{E}\mathopen{}\left[X\right]\mathclose{}} + {\mathbb{E}\mathopen{}\left[Y\right]\mathclose{}} \\
> &= 1.2
> \end{aligned}$$
>
> by [linearity of expectation](#thm-linearity-expectation).
>
> > **NOTE:**
> >
> > Show code
> >
> > ``` downlit
> > x_labs <- c("X=0", "X=0", "X=1", "X=1")
> > y_labs <- c("Y=0", "Y=1", "Y=0", "Y=1")
> > probs <- c(0.2, 0.3, 0.1, 0.4)
> >
> > plotly::plot_ly(
> >   x = ~y_labs, y = ~probs, color = ~x_labs,
> >   colors = c("steelblue", "tomato"),
> >   type = "bar"
> > ) |>
> >   plotly::layout(
> >     barmode = "group",
> >     xaxis = list(title = "Value of Y"),
> >     yaxis = list(
> >       title = "Joint probability, P(X = x, Y = y)",
> >       range = c(0, 0.5)
> >     ),
> >     legend = list(title = list(text = "X value"))
> >   )
> > ```
> >
> > Figure 6: Joint probability mass function $\mathbb{P}(X = x, Y = y)$. Marginal totals: $\mathbb{P}(X = 0) = 0.5$, $\mathbb{P}(X = 1) = 0.5$, $\mathbb{P}(Y = 0) = 0.3$, $\mathbb{P}(Y = 1) = 0.7$.

> **NOTE:**
>
> *Remark*. Note that $X$ and $Y$ are **not** independent here:
>
> $$\begin{aligned}
> \mathbb{P}(X = 0, Y = 0) &= 0.2 \\
> &\neq 0.15 \\
> &= \mathbb{P}(X = 0)\,\mathbb{P}(Y = 0).
> \end{aligned}$$
>
> LOTUS applies regardless, since it requires only the *actual* joint mass function, not independence.
>
> There are only four $(x,y)$ pairs here, so summing them in any order — row by row, column by column, or any other listing — gives the same total by ordinary commutativity and associativity of addition; no result about interchanging summation order is needed. Once the support is countably infinite, exchanging the order of summation needs a justification, which the Fubini–Tonelli theorem provides.

> **NOTE:**
>
> **Theorem 10 (Fubini–Tonelli theorem, measure-theoretic form)** Let $\mu_1$ and $\mu_2$ be $\sigma$-finite [measures](https://morrison-lab.github.io/mds/measures-measure-spaces.html#def-measure) on $\sigma$-algebras of subsets of sets $S_1$ and $S_2$, and let $f$ be a measurable function on $S_1 \times S_2$. If either
>
> 1.  $f \ge 0$ (Tonelli), or
>
> 2.  $\int_{S_1 \times S_2} \mathopen{}\left|f\right|\mathclose{}\,d(\mu_1 \otimes \mu_2) < \infty$ (Fubini),
>
> then the integral of $f$ against the product measure $\mu_1 \otimes \mu_2$ equals both iterated integrals:
>
> $$\begin{aligned}
> \int_{S_1 \times S_2} f\,d(\mu_1 \otimes \mu_2)
> &= \int_{S_1}\mathopen{}\left(\int_{S_2} f(s_1, s_2)\,d\mu_2(s_2)\right)\mathclose{}\,d\mu_1(s_1)
> \\&= \int_{S_2}\mathopen{}\left(\int_{S_1} f(s_1, s_2)\,d\mu_1(s_1)\right)\mathclose{}\,d\mu_2(s_2).
> \end{aligned}$$
>
> In case (b), each inner integral is finite except on a set of measure $0$, which does not affect the outer integral.

> **NOTE:**
>
> *Remark*. For expectations, we use this measure-theoretic form of the [Fubini–Tonelli theorem](https://morrison-lab.github.io/mds/calculus-double-integrals.html#thm-fubini-tonelli), which lets us exchange the order of integration (or summation) over a [product](https://morrison-lab.github.io/mcs/chapters/cartesian-products.html#def-cartesian-product) of $\sigma$-finite [measure spaces](https://morrison-lab.github.io/mds/measures-measure-spaces.html#def-measure-space), provided the integrand is non-negative (Tonelli) or absolutely integrable (Fubini). Its proof is beyond these notes’ scope [\[2\]](#ref-billingsley1995probability), Theorem 18.3. Lebesgue measure on the real line and [counting measure](https://morrison-lab.github.io/mds/measures-measure-spaces.html#def-counting-measure) on a countable set are both $\sigma$-finite, which gives the theorem a form stated in terms of a joint distribution.

> **NOTE:**
>
> **Corollary 5 (Joint-distribution form (without independence; corollary of Fubini–Tonelli))** Let $(X, Y)$ be jointly distributed random variables whose joint distribution has a density $f_{X,Y}$ with respect to a product of $\sigma$-finite reference measures $\mu_X \otimes \mu_Y$ on $\mathcal{R}(X) \times \mathcal{R}(Y)$, and let $h : \mathcal{R}(X) \times \mathcal{R}(Y) \to \mathbb{R}$ be measurable. If either
>
> 1.  $h(X, Y) \ge 0$ almost surely, or
>
> 2.  ${\mathbb{E}\mathopen{}\left[\mathopen{}\left|h(X, Y)\right|\mathclose{}\right]\mathclose{}} < \infty$,
>
> then the expectation of $h(X, Y)$ can be written as an iterated integral against $f_{X,Y}$, with the order of integration exchangeable:
>
> $$\begin{aligned}
> {\mathbb{E}\mathopen{}\left[h(X, Y)\right]\mathclose{}}
> &= \int_{\mathcal{R}(X)}\mathopen{}\left(\int_{\mathcal{R}(Y)} h(x, y)\,f_{X,Y}(x, y)\,d\mu_Y(y)\right)\mathclose{}\,d\mu_X(x)
> \\&= \int_{\mathcal{R}(Y)}\mathopen{}\left(\int_{\mathcal{R}(X)} h(x, y)\,f_{X,Y}(x, y)\,d\mu_X(x)\right)\mathclose{}\,d\mu_Y(y).
> \end{aligned}$$
>
> The choice of reference measures covers three cases:
>
> - **Both continuous:**
>
>   $$\begin{aligned}
>   \mu_X &= \mu_Y \\
>   &= \text{Lebesgue measure};
>   \end{aligned}$$
>
>   $f_{X,Y}$ is the joint probability density function (PDF), and $\int_{\mathcal{R}(X)} g(x)\,d\mu_X(x) = \int_{\mathcal{R}(X)} g(x)\,dx$.
>
> - **Both discrete:**
>
>   $$\begin{aligned}
>   \mu_X &= \mu_Y \\
>   &= \text{counting measure};
>   \end{aligned}$$
>
>   $f_{X,Y}(x,y) = \mathbb{P}(X = x,\, Y = y)$ is the joint probability mass function (PMF), and $\int_{\mathcal{R}(X)} g(x)\,d\mu_X(x) = \sum_{x \in \mathcal{R}(X)} g(x)$.
>
> - **Mixed** (one continuous, one discrete): one reference measure is Lebesgue and the other is counting; $f_{X,Y}$ is the [joint density-mass function](random-variables.llms.md#def-joint-density-mass), $f_{X,Y}(x,y) = f_{X \mid Y}(x \mid y)\,\mathbb{P}(Y = y)$ (or $\mathbb{P}(X = x \mid Y = y)\,f_Y(y)$ if $X$ is discrete and $Y$ continuous), and the iterated integrals combine an ordinary integral with a sum. The conditional densities/PMFs here are defined the same way as in [Definition 4](#def-cond-mixed), just conditioning on $Y$ instead of $X$.

> **NOTE:**
>
> *Proof*. Apply [Theorem 10](#thm-fubini-tonelli-measure) with $\mu_1 = \mu_X$ and $\mu_2 = \mu_Y$ to the integrand $h(x,y)\,f_{X,Y}(x,y)$ on $\mathcal{R}(X) \times \mathcal{R}(Y)$. Lebesgue measure and counting measure on a countable set are each $\sigma$-finite, so $\mu_X \otimes \mu_Y$ is $\sigma$-finite in all three cases. The relevant condition is (a) when $h \ge 0$ and (b) when ${\mathbb{E}\mathopen{}\left[\mathopen{}\left|h(X, Y)\right|\mathclose{}\right]\mathclose{}} < \infty$. Independence is not required. When $X$ and $Y$ are independent, $f_{X,Y}(x,y) = f_X(x)\,f_Y(y)$ (or $\mathbb{P}(X=x,Y=y) = \mathbb{P}(X=x)\,\mathbb{P}(Y=y)$ in the discrete case), and the iterated integrals factor into separate integrals over the marginals.

> **NOTE:**
>
> **Example 22 (Expectation of a product of independent variables)** Let $X \sim \mathrm{Uniform}(0, 1)$ and $Y \sim \mathrm{Uniform}(0, 2)$, independently distributed. Compute ${\mathbb{E}\mathopen{}\left[XY\right]\mathclose{}}$.
>
> We apply [Corollary 5](#cor-fubini-joint) (both-continuous case) with $h(x, y) = xy$. Since $X$ and $Y$ are independent with densities $f_X(x) = 1$ on $[0,1]$ and $f_Y(y) = \tfrac{1}{2}$ on $[0,2]$, the joint density factors as
>
> $$\begin{aligned}
> f_{X,Y}(x,y) &= f_X(x)\,f_Y(y) \\
> &= \tfrac{1}{2},
> \end{aligned}$$
>
> and
>
> $$\begin{aligned}
> \mu_X &= \mu_Y \\
> &= \text{Lebesgue measure}:
> \end{aligned}$$
>
> $$\begin{aligned}
> {\mathbb{E}\mathopen{}\left[XY\right]\mathclose{}}
> &= \int_0^1 \mathopen{}\left(\int_0^2 xy \cdot\tfrac{1}{2}\,dy\right)\mathclose{}\,dx
> && \text{(joint-distribution form of Fubini--Tonelli)}
> \\&= \int_0^1 x\mathopen{}\left(\frac{1}{2}\int_0^2 y\,dy\right)\mathclose{}\,dx
> && \text{(factor constants out of the inner integral)}
> \\&= \int_0^1 x \cdot\frac{1}{2} \cdot\mathopen{}\left[\frac{y^2}{2}\right]\mathclose{}_0^2\,dx
> && \text{(antiderivative of } y \text{)}
> \\&= \int_0^1 x \cdot\frac{1}{2} \cdot 2\,dx
> && \text{(evaluate at the bounds)}
> \\&= \int_0^1 x\,dx
> && \text{(simplify)}
> \\&= \frac{1}{2}
> && \text{(integrate)}
> \end{aligned}$$
>
> As a check: ${\mathbb{E}\mathopen{}\left[X\right]\mathclose{}} = \tfrac{1}{2}$, ${\mathbb{E}\mathopen{}\left[Y\right]\mathclose{}} = 1$, and ${\mathbb{E}\mathopen{}\left[X\right]\mathclose{}}{\mathbb{E}\mathopen{}\left[Y\right]\mathclose{}} = \tfrac{1}{2}$.

> **NOTE:**
>
> **Example 23 (When independence fails: a counterexample)** Correctly applying [Corollary 5](#cor-fubini-joint) requires the *actual* joint density $f_{X,Y}$ — not the product of marginals $f_X(x)\,f_Y(y)$, which is valid only when $X$ and $Y$ are independent. Using the wrong joint density gives the wrong answer.
>
> Let $X \sim \mathrm{Uniform}(0, 1)$ and set $Y = X$ (so $X$ and $Y$ are perfectly correlated and **not** independent).
>
> **True expectation:**
>
> $$\begin{aligned}
> {\mathbb{E}\mathopen{}\left[XY\right]\mathclose{}}
> &= {\mathbb{E}\mathopen{}\left[X \cdot X\right]\mathclose{}}
> && \text{(} Y = X \text{)}
> \\&= {\mathbb{E}\mathopen{}\left[X^2\right]\mathclose{}}
> && \text{(} X \cdot X = X^2 \text{)}
> \\&= \int_0^1 x^2\,dx
> && \text{(LOTUS, with the uniform density } 1 \text{ on } [0, 1] \text{)}
> \\&= \frac{1}{3}
> && \text{(integrate)}
> \end{aligned}$$
>
> **Erroneously applying the product-measure formula:**
>
> Note that Fubini–Tonelli’s own conditions still hold here ($h(x,y) = xy$ is nonnegative and integrable), so the error is not a failure of [Fubini–Tonelli](https://morrison-lab.github.io/mds/calculus-double-integrals.html#thm-fubini-tonelli) itself. Rather, the error is using the *wrong measure*: the joint distribution of $(X, X)$ is concentrated on the diagonal $\{(x, x) : x \in [0, 1]\} \subset [0, 1]^2$, which has Lebesgue measure zero in $\mathbb{R}^2$. The joint distribution is therefore **not** absolutely continuous with respect to two-dimensional Lebesgue measure, so **no joint density** $f_{X,Y}$ on $[0, 1]^2$ exists, which is the reference density [Corollary 5](#cor-fubini-joint) requires.
>
> The following calculation is what someone would *erroneously* write if they assumed independence and used $f_X(x)\,f_Y(y)$ as a “joint density” — a function that does not in fact correspond to the joint distribution of $(X, X)$. The marginals $X \sim \mathrm{Uniform}(0,1)$ and $Y \sim \mathrm{Uniform}(0,1)$ do have densities
>
> $$\begin{aligned}
> f_X &= f_Y \\
> &= 1,
> \end{aligned}$$
>
> but the *product* $f_X(x)\,f_Y(y) = 1$ on $[0, 1]^2$ is the density of an *independent* pair, not of $(X, X)$:
>
> $$\begin{aligned}
> \int_0^1\!\int_0^1 xy \cdot f_X(x) \cdot f_Y(y)\,dy\,dx
> &= \int_0^1\!\int_0^1 xy\,dy\,dx
> && \text{(} f_X(x)\,f_Y(y) = 1 \text{ on } [0, 1]^2 \text{)}
> \\&= \int_0^1 x\mathopen{}\left(\int_0^1 y\,dy\right)\mathclose{}\,dx
> && \text{(factor } x \text{ out of the inner integral)}
> \\&= \int_0^1 x \cdot\frac{1}{2}\,dx
> && \text{(} \textstyle\int_0^1 y\,dy = \tfrac{1}{2} \text{)}
> \\&= \frac{1}{4}
> && \text{(} \textstyle\int_0^1 \tfrac{x}{2}\,dx = \tfrac{1}{4} \text{)}
> \end{aligned}$$
>
> This calculation recovers ${\mathbb{E}\mathopen{}\left[XY\right]\mathclose{}}$ for *independent* uniforms ($\tfrac{1}{4}$), not ${\mathbb{E}\mathopen{}\left[XX\right]\mathclose{}}$ for the perfectly correlated pair ($\tfrac{1}{3}$). The lesson is that [Corollary 5](#cor-fubini-joint) requires the *actual* joint density $f_{X,Y}$. For independent $(X, Y)$, this density factors as $f_X(x)\,f_Y(y)$; for dependent $(X, Y)$, $f_{X,Y}$ need not factor — and for $(X, X)$, no joint density on $\mathbb{R}^2$ exists at all, so [Corollary 5](#cor-fubini-joint) simply does not apply.
>
> > **NOTE:**
> >
> > Show code
> >
> > ``` downlit
> > set.seed(204)
> > n <- 400
> > x_dep <- runif(n)
> > y_dep <- x_dep
> > x_ind <- runif(n)
> > y_ind <- runif(n)
> >
> > unit_range <- c(0, 1)
> > x_axis <- list(title = "Value of X", range = unit_range, scaleanchor = "y")
> > y_axis <- list(title = "Value of Y", range = unit_range)
> > legend_below <- list(orientation = "h", y = -0.2)
> > ind_marker <- list(size = 5, color = "#999999", opacity = 0.5)
> > dep_marker <- list(size = 6, color = "#b40426")
> >
> > plotly::plot_ly() |>
> >   plotly::add_trace(
> >     type = "scatter", mode = "markers",
> >     x = x_ind, y = y_ind,
> >     name = "Assumed independent (X<sub>1</sub>, X<sub>2</sub>)",
> >     marker = ind_marker
> >   ) |>
> >   plotly::add_trace(
> >     type = "scatter", mode = "markers",
> >     x = x_dep, y = y_dep,
> >     name = "Actual (X, X) on diagonal",
> >     marker = dep_marker
> >   ) |>
> >   plotly::layout(xaxis = x_axis, yaxis = y_axis, legend = legend_below)
> > ```
> >
> > Figure 7: Samples from the joint distribution of $(X, X)$ (red, on the diagonal) versus an independent pair $(X_1, X_2)$ with the same marginals (gray, scattered over $[0, 1]^2$). The actual joint mass for $(X, X)$ is concentrated on a 1-dimensional diagonal — a set of Lebesgue measure zero in $\mathbb{R}^2$ — so no joint density on $[0, 1]^2$ exists, and the “$f_X(x)\,f_Y(y) = 1$” calculation integrates against the wrong measure (the gray distribution).

> **NOTE:**
>
> **Example 24 (Both-continuous case: joint PDF on a non-rectangular support)** Let $(X, Y)$ have joint density $f_{X,Y}(x, y) = 2$ for $0 \le x \le y \le 1$ (and $0$ otherwise). Compute ${\mathbb{E}\mathopen{}\left[X + Y\right]\mathclose{}}$.
>
> By [Corollary 5](#cor-fubini-joint):
>
> $$\begin{aligned}
> {\mathbb{E}\mathopen{}\left[X + Y\right]\mathclose{}}
> &= \int_0^1\!\int_0^y (x + y) \cdot 2\,dx\,dy
> && \text{(joint-distribution form of Fubini--Tonelli, over the support } 0 \le x \le y \le 1 \text{)}
> \\&= 2\int_0^1 \mathopen{}\left[\frac{x^2}{2} + xy\right]\mathclose{}_{x=0}^{x=y}\,dy
> && \text{(antiderivative in } x \text{)}
> \\&= 2\int_0^1 \mathopen{}\left(\frac{y^2}{2} + y^2\right)\mathclose{}\,dy
> && \text{(evaluate at the bounds)}
> \\&= 2\int_0^1 \frac{3y^2}{2}\,dy
> && \text{(add)}
> \\&= 3\int_0^1 y^2\,dy
> && \text{(simplify the constant)}
> \\&= 3 \cdot\frac{1}{3}
> && \text{(integrate)}
> \\&= 1
> && \text{(multiply)}
> \end{aligned}$$
>
> > **NOTE:**
> >
> > Show code
> >
> > ``` downlit
> > n_grid <- 51
> > x_seq <- seq(0, 1, length.out = n_grid)
> > y_seq <- seq(0, 1, length.out = n_grid)
> >
> > above_diagonal <- outer(x_seq, y_seq, ">")
> > z_mat <- matrix(2, nrow = n_grid, ncol = n_grid)
> > z_mat[above_diagonal] <- NA
> > z_plot <- t(z_mat)
> > z_range <- c(0, 2.5)
> > x_axis <- list(title = "Value of X")
> > y_axis <- list(title = "Value of Y")
> > z_axis <- list(title = "Joint density, f(x, y)", range = z_range)
> > camera_eye <- list(x = 1.6, y = -1.6, z = 0.8)
> > camera <- list(eye = camera_eye)
> > scene <- list(xaxis = x_axis, yaxis = y_axis, zaxis = z_axis, camera = camera)
> >
> > plotly::plot_ly(x = ~x_seq, y = ~y_seq, z = ~z_plot) |>
> >   plotly::add_surface(showscale = FALSE) |>
> >   plotly::layout(scene = scene)
> > ```
> >
> > Figure 8: Joint density $f_{X,Y}(x, y) = 2$ on the triangular support $\{(x, y) : 0 \le x \le y \le 1\}$, and zero elsewhere. The total “volume” under the density is $2 \cdot \tfrac{1}{2} = 1$, as required.

> **NOTE:**
>
> **Theorem 11 (Law of iterated expectations)** For any two random variables $X$ and $Y$ with ${\mathbb{E}\mathopen{}\left[\mathopen{}\left|Y\right|\mathclose{}\right]\mathclose{}} < \infty$:
>
> $${\mathbb{E}\mathopen{}\left[Y\right]\mathclose{}} = {\mathbb{E}\mathopen{}\left[{\mathbb{E}\mathopen{}\left[Y \mid X\right]\mathclose{}}\right]\mathclose{}}$$

> **NOTE:**
>
> *Proof*. **Discrete case.** When $X$ and $Y$ are discrete, applying the discrete case of [the formula for the expectation](expectation.llms.md#cor-expectation-pmf-pdf) to ${\mathbb{E}\mathopen{}\left[{\mathbb{E}\mathopen{}\left[Y \mid X\right]\mathclose{}}\right]\mathclose{}}$ and then the [law of total probability](probability-basics.llms.md#thm-total-prob-conditional) applied to the countable partition $\{X = x : x \in \mathcal{R}(X)\}$:
>
> $$\begin{aligned}
> {\mathbb{E}\mathopen{}\left[{\mathbb{E}\mathopen{}\left[Y \mid X\right]\mathclose{}}\right]\mathclose{}}
> &= \sum_{x \in \mathcal{R}(X)} {\mathbb{E}\mathopen{}\left[Y \mid X=x\right]\mathclose{}} \cdot\mathbb{P}(X=x) && \text{(LOTUS for the function } x \mapsto {\mathbb{E}\mathopen{}\left[Y \mid X=x\right]\mathclose{}} \text{)}
> \\&= \sum_{x \in \mathcal{R}(X)} \mathopen{}\left(\sum_{y \in \mathcal{R}(Y)} y \cdot\mathbb{P}(Y=y \mid X=x)\right)\mathclose{} \cdot\mathbb{P}(X=x) && \text{(conditional expectation of a discrete } Y \text{)}
> \\&= \sum_{y \in \mathcal{R}(Y)} y \cdot\sum_{x \in \mathcal{R}(X)} \mathbb{P}(Y=y \mid X=x) \cdot\mathbb{P}(X=x) && \text{(exchange order of summation: Fubini, since } {\mathbb{E}\mathopen{}\left[\mathopen{}\left|Y\right|\mathclose{}\right]\mathclose{}} < \infty \text{)}
> \\&= \sum_{y \in \mathcal{R}(Y)} y \cdot\mathbb{P}(Y=y) && \text{(law of total probability over } X \text{)}
> \\&= {\mathbb{E}\mathopen{}\left[Y\right]\mathclose{}} && \text{(expectation of a discrete random variable)}
> \end{aligned}
> \tag{35}$$
>
> **Continuous case.** When $X$ and $Y$ are continuous:
>
> $$\begin{aligned}
> {\mathbb{E}\mathopen{}\left[{\mathbb{E}\mathopen{}\left[Y \mid X\right]\mathclose{}}\right]\mathclose{}}
> &= \int_{x \in \mathcal{R}(X)} {\mathbb{E}\mathopen{}\left[Y \mid X=x\right]\mathclose{}} \cdot\mathbb{p}(X=x)\, dx
> && \text{(LOTUS)}
> \\&= \int_{x \in \mathcal{R}(X)} \mathopen{}\left(\int_{y \in \mathcal{R}(Y)} y \cdot\mathbb{p}(Y=y \mid X=x)\, dy\right)\mathclose{} \cdot\mathbb{p}(X=x)\, dx
> && \text{(conditional expectation of a continuous } Y \text{)}
> \\&= \int_{x \in \mathcal{R}(X)} \int_{y \in \mathcal{R}(Y)} y \cdot\mathbb{p}(X=x, Y=y)\, dy\, dx
> && \text{(definition of conditional density: } \mathbb{p}(Y=y \mid X=x)\,\mathbb{p}(X=x) = \mathbb{p}(X=x, Y=y) \text{)}
> \\&= \int_{y \in \mathcal{R}(Y)} y \cdot\mathopen{}\left(\int_{x \in \mathcal{R}(X)} \mathbb{p}(X=x, Y=y)\, dx\right)\mathclose{}\, dy
> && \text{(Fubini's theorem, since } {\mathbb{E}\mathopen{}\left[\mathopen{}\left|Y\right|\mathclose{}\right]\mathclose{}} < \infty \text{)}
> \\&= \int_{y \in \mathcal{R}(Y)} y \cdot\mathbb{p}(Y=y)\, dy
> && \text{(marginal density from a joint density)}
> \\&= {\mathbb{E}\mathopen{}\left[Y\right]\mathclose{}}
> && \text{(expectation of a continuous random variable)}
> \end{aligned}
> \tag{36}$$
>
> **Mixed case,** $X$ discrete and $Y$ continuous. With the [joint density-mass function](random-variables.llms.md#def-joint-density-mass) $\mathbb{p}(X = x,\, Y = y)$, [Corollary 5](#cor-fubini-joint) applies with $h(x, y) = y$, counting measure for $X$, and Lebesgue measure for $Y$; its condition (b) holds because ${\mathbb{E}\mathopen{}\left[\mathopen{}\left|Y\right|\mathclose{}\right]\mathclose{}} < \infty$. The sum runs over the $x$ with $\mathbb{P}(X = x) > 0$, where [Definition 4](#def-cond-mixed) defines the [conditional density](random-variables.llms.md#def-cond-density) of $Y$ and the continuous case of [Corollary 3](#cor-cond-expectation-pmf-pdf) gives ${\mathbb{E}\mathopen{}\left[Y \mid X = x\right]\mathclose{}}$:
>
> $$\begin{aligned}
> {\mathbb{E}\mathopen{}\left[{\mathbb{E}\mathopen{}\left[Y \mid X\right]\mathclose{}}\right]\mathclose{}}
> &= \sum_{x \in \mathcal{R}(X)} {\mathbb{E}\mathopen{}\left[Y \mid X=x\right]\mathclose{}} \cdot\mathbb{P}(X=x)
> && \text{(LOTUS, discrete case)}
> \\&= \sum_{x \in \mathcal{R}(X)} \mathopen{}\left(\int_{\mathcal{R}(Y)} y \cdot\mathbb{p}(Y=y \mid X=x)\,dy\right)\mathclose{} \cdot\mathbb{P}(X=x)
> && \text{(conditional expectation of a continuous } Y \text{)}
> \\&= \sum_{x \in \mathcal{R}(X)} \int_{\mathcal{R}(Y)} y \cdot\mathbb{p}(Y=y \mid X=x) \cdot\mathbb{P}(X=x)\,dy
> && \text{(move the constant } \mathbb{P}(X=x) \text{ inside the integral)}
> \\&= \sum_{x \in \mathcal{R}(X)} \int_{\mathcal{R}(Y)} y \cdot\mathbb{p}(X=x,\, Y=y)\,dy
> && \text{(definition of the conditional density, mixed case)}
> \\&= {\mathbb{E}\mathopen{}\left[Y\right]\mathclose{}}
> && \text{(joint-distribution form of Fubini--Tonelli, with } h(x, y) = y \text{)}
> \end{aligned}
> \tag{37}$$
>
> **Mixed case,** $X$ continuous and $Y$ discrete. The same steps apply with the integral and the sum swapped, over the $x$ with $\mathbb{p}(X = x) > 0$; at any other $x$, $\mathbb{p}(X = x,\, Y = y) = 0$ for every $y$, because these non-negative terms sum to $\mathbb{p}(X = x)$:
>
> $$\begin{aligned}
> {\mathbb{E}\mathopen{}\left[{\mathbb{E}\mathopen{}\left[Y \mid X\right]\mathclose{}}\right]\mathclose{}}
> &= \int_{\mathcal{R}(X)} {\mathbb{E}\mathopen{}\left[Y \mid X=x\right]\mathclose{}} \cdot\mathbb{p}(X=x)\,dx
> && \text{(LOTUS, continuous case)}
> \\&= \int_{\mathcal{R}(X)} \mathopen{}\left(\sum_{y \in \mathcal{R}(Y)} y \cdot\mathbb{P}(Y=y \mid X=x)\right)\mathclose{} \cdot\mathbb{p}(X=x)\,dx
> && \text{(conditional expectation of a discrete } Y \text{)}
> \\&= \int_{\mathcal{R}(X)} \sum_{y \in \mathcal{R}(Y)} y \cdot\mathbb{P}(Y=y \mid X=x) \cdot\mathbb{p}(X=x)\,dx
> && \text{(move the constant } \mathbb{p}(X=x) \text{ inside the sum)}
> \\&= \int_{\mathcal{R}(X)} \sum_{y \in \mathcal{R}(Y)} y \cdot\mathbb{p}(X=x,\, Y=y)\,dx
> && \text{(definition of the conditional PMF, mixed case)}
> \\&= {\mathbb{E}\mathopen{}\left[Y\right]\mathclose{}}
> && \text{(joint-distribution form of Fubini--Tonelli, with } h(x, y) = y \text{)}
> \end{aligned}
> \tag{38}$$

> **NOTE:**
>
> *Remark*. Alternate names for this identity include: the **tower rule**, the **tower property**, the **law of total expectation**, and the **smoothing theorem**.

> **NOTE:**
>
> **Example 25 (Fuel economy by number of cylinders)** The Auto data record the number of engine cylinders and the fuel economy (miles per gallon) of 392 car models sold between 1970 and 1982. They come from the StatLib library at Carnegie Mellon University and ship with the book *An Introduction to Statistical Learning*, in the Python package [`ISLP`](https://islp.readthedocs.io/) (`ISLP.load_data("Auto")`) and the R package [`ISLR2`](https://cran.r-project.org/package=ISLR2) (`ISLR2::Auto`). This site has a copy at [`data/auto.csv`](data/auto.csv), and both code tabs below read that file.
>
> Choose one car at random, each with the same probability, and let $X$ be its number of cylinders and $Y$ its miles per gallon. Then $\mathbb{P}(X = x)$ is the fraction of cars with $x$ cylinders, and ${\mathbb{E}\mathopen{}\left[Y \mid X = x\right]\mathclose{}}$ from [Definition 3](#def-cond-expectation) is the average miles per gallon among those cars. The code below computes both for every $x$, then checks [Theorem 11](#thm-lie) by averaging the conditional means with weights $\mathbb{P}(X = x)$.
>
> ## Python
>
> ``` python
> import pandas as pd
>
> auto = pd.read_csv("data/auto.csv")
>
> by_cyl = auto.groupby("cylinders")["mpg"].agg(["count", "mean"])
> by_cyl["P(X = x)"] = by_cyl["count"] / by_cyl["count"].sum()
> by_cyl = by_cyl.rename(columns={"mean": "E(Y | X = x)"})
> by_cyl = by_cyl[["count", "P(X = x)", "E(Y | X = x)"]]
>
> lie_rhs = (by_cyl["P(X = x)"] * by_cyl["E(Y | X = x)"]).sum()
> lie_lhs = auto["mpg"].mean()
>
> by_cyl
> #>            count  P(X = x)  E(Y | X = x)
> #> cylinders                               
> #> 3              4  0.010204     20.550000
> #> 4            199  0.507653     29.283920
> #> 5              3  0.007653     27.366667
> #> 6             83  0.211735     19.973494
> #> 8            103  0.262755     14.963107
> ```
>
> ## R
>
> ``` downlit
> auto <- read.csv("data/auto.csv")
>
> counts <- table(auto$cylinders)
> cond_mean <- tapply(auto$mpg, auto$cylinders, mean)
> by_cyl <- data.frame(
>   count = as.vector(counts),
>   "P(X = x)" = as.vector(counts) / sum(counts),
>   "E(Y | X = x)" = as.vector(cond_mean),
>   row.names = names(counts),
>   check.names = FALSE
> )
>
> lie_rhs <- sum(by_cyl[["P(X = x)"]] * by_cyl[["E(Y | X = x)"]])
> lie_lhs <- mean(auto$mpg)
>
> by_cyl
> ```
>
> The conditional mean ${\mathbb{E}\mathopen{}\left[Y \mid X = x\right]\mathclose{}}$ is the function $g(x)$ of [Definition 5](#def-cond-expectation-function). Four-cylinder cars average 29.3 miles per gallon, and eight-cylinder cars average 15.0. Weighting the 5 conditional means by $\mathbb{P}(X = x)$ gives 23.446, which equals the overall average miles per gallon, 23.446, as [Theorem 11](#thm-lie) states: ${\mathbb{E}\mathopen{}\left[{\mathbb{E}\mathopen{}\left[Y \mid X\right]\mathclose{}}\right]\mathclose{}} = {\mathbb{E}\mathopen{}\left[Y\right]\mathclose{}}$.

> **NOTE:**
>
> **Theorem 12 (Conditional law of iterated expectations)** For random variables $X$, $Y$, and $Z$ with ${\mathbb{E}\mathopen{}\left[\mathopen{}\left|Y\right|\mathclose{}\right]\mathclose{}} < \infty$:
>
> $${\mathbb{E}\mathopen{}\left[Y \mid Z\right]\mathclose{}} = {\mathbb{E}\mathopen{}\left[{\mathbb{E}\mathopen{}\left[Y \mid X,Z\right]\mathclose{}} \mid Z\right]\mathclose{}}$$

> **NOTE:**
>
> *Proof*. Choose a value $z$ with positive [probability](probability-basics.llms.md#def-probability) ([discrete](random-variables.llms.md#def-discrete-rv) case) or positive [density](random-variables.llms.md#def-pdf) ([continuous](random-variables.llms.md#def-continuous-rv) case). Conditioning every probability on $Z = z$ gives a probability measure, and the proof of [Theorem 11](#thm-lie) goes through under it, line by line.
>
> **Discrete case.**
>
> $$\begin{aligned}
> {\mathbb{E}\mathopen{}\left[{\mathbb{E}\mathopen{}\left[Y \mid X,Z\right]\mathclose{}} \mid Z=z\right]\mathclose{}}
> &= \sum_{x \in \mathcal{R}(X)} {\mathbb{E}\mathopen{}\left[Y \mid X=x,Z=z\right]\mathclose{}} \cdot\mathbb{P}(X=x \mid Z=z) && \text{(expectation given } Z=z \text{)}
> \\&= \sum_{x \in \mathcal{R}(X)} \mathopen{}\left(\sum_{y \in \mathcal{R}(Y)} y \cdot\mathbb{P}(Y=y \mid X=x,Z=z)\right)\mathclose{} \cdot\mathbb{P}(X=x \mid Z=z) && \text{(conditional expectation of a discrete } Y \text{ given } X=x,Z=z \text{)}
> \\&= \sum_{y \in \mathcal{R}(Y)} y \cdot\sum_{x \in \mathcal{R}(X)} \mathbb{P}(Y=y \mid X=x,Z=z) \cdot\mathbb{P}(X=x \mid Z=z) && \text{(exchange order of summation)}
> \\&= \sum_{y \in \mathcal{R}(Y)} y \cdot\mathbb{P}(Y=y \mid Z=z) && \text{(law of total probability given } Z=z \text{)}
> \\&= {\mathbb{E}\mathopen{}\left[Y \mid Z=z\right]\mathclose{}} && \text{(conditional expectation of a discrete } Y \text{ given } Z=z \text{)}
> \end{aligned}
> \tag{39}$$
>
> **Continuous case.**
>
> $$\begin{aligned}
> {\mathbb{E}\mathopen{}\left[{\mathbb{E}\mathopen{}\left[Y \mid X,Z\right]\mathclose{}} \mid Z=z\right]\mathclose{}}
> &= \int_{x \in \mathcal{R}(X)} {\mathbb{E}\mathopen{}\left[Y \mid X=x,Z=z\right]\mathclose{}} \cdot\mathbb{p}(X=x \mid Z=z)\, dx
> && \text{(expectation given } Z=z \text{)}
> \\&= \int_{x \in \mathcal{R}(X)} \mathopen{}\left(\int_{y \in \mathcal{R}(Y)} y \cdot\mathbb{p}(Y=y \mid X=x,Z=z)\, dy\right)\mathclose{} \cdot\mathbb{p}(X=x \mid Z=z)\, dx
> && \text{(conditional expectation of a continuous } Y \text{ given } X=x,Z=z \text{)}
> \\&= \int_{x \in \mathcal{R}(X)} \int_{y \in \mathcal{R}(Y)} y \cdot\mathbb{p}(X=x, Y=y \mid Z=z)\, dy\, dx
> && \text{(product of conditional densities is the joint conditional density)}
> \\&= \int_{y \in \mathcal{R}(Y)} y \cdot\mathopen{}\left(\int_{x \in \mathcal{R}(X)} \mathbb{p}(X=x, Y=y \mid Z=z)\, dx\right)\mathclose{}\, dy
> && \text{(Fubini's theorem)}
> \\&= \int_{y \in \mathcal{R}(Y)} y \cdot\mathbb{p}(Y=y \mid Z=z)\, dy
> && \text{(marginalize over } x \text{)}
> \\&= {\mathbb{E}\mathopen{}\left[Y \mid Z=z\right]\mathclose{}}
> && \text{(conditional expectation of a continuous } Y \text{ given } Z=z \text{)}
> \end{aligned}
> \tag{40}$$
>
> Since the two sides agree at every such $z$, they agree as random variables (functions of $Z$): ${\mathbb{E}\mathopen{}\left[Y \mid Z\right]\mathclose{}} = {\mathbb{E}\mathopen{}\left[{\mathbb{E}\mathopen{}\left[Y \mid X,Z\right]\mathclose{}} \mid Z\right]\mathclose{}}$.

> **NOTE:**
>
> *Remark*. This identity is the tower rule applied conditionally on $Z$.

> **NOTE:**
>
> **Example 26 (Marginal expectation from conditional expectations)** Suppose $X$ is a binary random variable indicating treatment assignment ($X=1$ treated, $X=0$ control), with $\mathbb{P}(X=1) = 0.5$, and suppose the outcome $Y$ has conditional expectations:
>
> $${\mathbb{E}\mathopen{}\left[Y \mid X=1\right]\mathclose{}} = 10, \quad {\mathbb{E}\mathopen{}\left[Y \mid X=0\right]\mathclose{}} = 6$$
>
> By the law of iterated expectations ([Theorem 11](#thm-lie)):
>
> $$\begin{aligned}
> {\mathbb{E}\mathopen{}\left[Y\right]\mathclose{}}
> &= {\mathbb{E}\mathopen{}\left[{\mathbb{E}\mathopen{}\left[Y \mid X\right]\mathclose{}}\right]\mathclose{}}
> && \text{(law of iterated expectations)}
> \\&= {\mathbb{E}\mathopen{}\left[Y \mid X=1\right]\mathclose{}} \cdot\mathbb{P}(X=1) + {\mathbb{E}\mathopen{}\left[Y \mid X=0\right]\mathclose{}} \cdot\mathbb{P}(X=0)
> && \text{(LOTUS over the two values of } X \text{)}
> \\&= 10 \cdot 0.5 + 6 \cdot 0.5
> && \text{(substitute)}
> \\&= 5 + 3
> && \text{(multiply)}
> \\&= 8
> && \text{(add)}
> \end{aligned}$$

> **NOTE:**
>
> **Exercise 6 (Both-discrete case, infinite support: joint PMF)** Let $X$ and $Y$ be independent, each Geometric on
>
> $$\begin{aligned}
> \mathcal{R}(X) &= \mathcal{R}(Y) \\
> &= \{0, 1, 2, \dots\}
> \end{aligned}$$
>
> with $\mathbb{P}(X = x) = (1-p)\,p^x$ for a fixed $p \in (0, 1)$ ($X$ counts the number of failures before the first success in a sequence of independent trials with success probability $1-p$; likewise for $Y$). Unlike [Exercise 5](#exr-fubini-joint-disc), the support here is countably infinite. The joint PMF is $\mathbb{P}(X = x,\, Y = y) = (1-p)^2\,p^{x+y}$.
>
> Compute ${\mathbb{E}\mathopen{}\left[X + Y\right]\mathclose{}}$.

> **NOTE:**
>
> *Solution*. Compute ${\mathbb{E}\mathopen{}\left[X + Y\right]\mathclose{}}$ using [Corollary 5](#cor-fubini-joint) with
>
> $$\begin{aligned}
> \mu_X &= \mu_Y \\
> &= \text{counting measure}
> \end{aligned}$$
>
> and $h(x, y) = x + y$. Since $h(x,y) = x + y \ge 0$ for every $(x,y)$ in this support, condition (a) holds, so [Corollary 5](#cor-fubini-joint) (via Tonelli’s theorem) guarantees the order of this now-infinite double sum is exchangeable — unlike the finite case, elementary algebra alone could not establish this.
>
> The derivation uses the standard geometric-series facts $\sum_{y=0}^{\infty} p^y = \frac{1}{1-p}$ and $\sum_{y=0}^{\infty} y\,p^y = \frac{p}{(1-p)^2}$ (e.g. Casella and Berger [\[6\]](#ref-CaseBerg01)). By [Corollary 5](#cor-fubini-joint) (both-discrete case), summing over $y$ first for each fixed $x$:
>
> $$\begin{aligned}
> {\mathbb{E}\mathopen{}\left[X + Y\right]\mathclose{}}
> &= \sum_{x=0}^{\infty} \sum_{y=0}^{\infty} (x + y)\,\mathbb{P}(X = x,\, Y = y)
> && \text{(joint-distribution form of Fubini--Tonelli)}
> \\&= \sum_{x=0}^{\infty} \sum_{y=0}^{\infty} (x + y)(1-p)^2 p^{x+y}
> && \text{(substitute the joint PMF)}
> \\&= \sum_{x=0}^{\infty} (1-p)^2 p^x \sum_{y=0}^{\infty} (x + y)\,p^y
> && \text{(factor } (1-p)^2 p^x \text{ out of the inner sum)}
> \\&= \sum_{x=0}^{\infty} (1-p)^2 p^x
>   \mathopen{}\left(x \sum_{y=0}^{\infty} p^y + \sum_{y=0}^{\infty} y\,p^y\right)\mathclose{}
> && \text{(split the inner sum; factor out } x \text{)}
> \\&= \sum_{x=0}^{\infty} (1-p)^2 p^x
>   \mathopen{}\left(\frac{x}{1-p} + \frac{p}{(1-p)^2}\right)\mathclose{}
> && \text{(geometric-series facts)}
> \\&= \sum_{x=0}^{\infty} p^x \mathopen{}\left[x(1-p) + p\right]\mathclose{}
> && \text{(multiply } (1-p)^2 \text{ into the parentheses)}
> \\&= (1-p) \sum_{x=0}^{\infty} x\,p^x + p \sum_{x=0}^{\infty} p^x
> && \text{(distribute the sum over the terms; factor out the constants)}
> \\&= (1-p) \cdot\frac{p}{(1-p)^2} + p \cdot\frac{1}{1-p}
> && \text{(geometric-series facts)}
> \\&= \frac{p}{1-p} + \frac{p}{1-p}
> && \text{(cancel } 1 - p \text{)}
> \\&= \frac{2p}{1-p}
> && \text{(add)}
> \end{aligned}$$
>
> As a check,
>
> $$\begin{aligned}
> {\mathbb{E}\mathopen{}\left[X\right]\mathclose{}} &= {\mathbb{E}\mathopen{}\left[Y\right]\mathclose{}} \\
> &= \frac{p}{1-p}
> \end{aligned}$$
>
> (the mean of this Geometric distribution; Casella and Berger [\[6\]](#ref-CaseBerg01)), so
>
> $$\begin{aligned}
> {\mathbb{E}\mathopen{}\left[X + Y\right]\mathclose{}} &= {\mathbb{E}\mathopen{}\left[X\right]\mathclose{}} + {\mathbb{E}\mathopen{}\left[Y\right]\mathclose{}} \\
> &= \frac{2p}{1-p}
> \end{aligned}$$
>
> by [linearity of expectation](#thm-linearity-expectation), matching.
>
> Show code
>
> ``` downlit
> p <- 0.4
> exact_sum <- 2 * p / (1 - p)
>
> n_trunc <- 500
> support <- 0:n_trunc
> joint_pmf_fn <- function(x, y) (1 - p)^2 * p^(x + y)
> joint_probs <- outer(support, support, joint_pmf_fn)
> h_vals <- outer(support, support, function(x, y) x + y)
>
> sum_y_first <- sum(rowSums(h_vals * joint_probs))
> sum_x_first <- sum(colSums(h_vals * joint_probs))
>
> tibble::tibble(
>   quantity = c("exact (closed form)", "sum over y first, then x",
>                "sum over x first, then y"),
>   value = round(c(exact_sum, sum_y_first, sum_x_first), 6)
> ) |>
>   pander::pander()
> ```
>
> |         quantity         | value |
> |:------------------------:|:-----:|
> |   exact (closed form)    | 1.333 |
> | sum over y first, then x | 1.333 |
> | sum over x first, then y | 1.333 |
>
> With $p = 0.4$, the truncated sums agree with the closed form $\frac{2p}{1-p} = 1.3333$ up to truncation error, which confirms the closed form. They cannot illustrate Tonelli’s guarantee, though: each truncation is a finite sum, and a finite sum gives the same total in either order, whether or not the infinite sums would agree. That the infinite sums agree is what Tonelli’s theorem supplies.

> **NOTE:**
>
> The calculation in [Exercise 6](#exr-fubini-joint-disc-infinite) only needed condition (a), $h(X,Y) \ge 0$, because $h(x,y) = x+y$ is nonnegative on this support. For a **signed** $h$, interchanging an infinite double sum is not automatically valid — [Corollary 5](#cor-fubini-joint)’s condition (b), ${\mathbb{E}\mathopen{}\left[\mathopen{}\left|h(X,Y)\right|\mathclose{}\right]\mathclose{}} < \infty$, is what licenses it in that case. Without either condition, the two orders can genuinely disagree. A standard example (a signed array, not a probability distribution; see e.g. [\[11\]](#ref-rudin1976principles), Theorem 3.54, p. 76 for the general theory of rearranging series): let $a_{m,n} = 1$ if $m = n$, $a_{m,n} = -1$ if $m = n+1$, and $a_{m,n} = 0$ otherwise, for $m, n = 0, 1, 2, \dots$. Summing each row $m$ first: row $0$ has only the term $a_{0,0}=1$ (there is no valid $n = -1$), so its row sum is $1$; every row $m \ge 1$ has $a_{m,m} = 1$ and $a_{m,m-1} = -1$, so its row sum is $0$. Summing the rows then gives $1 + 0 + 0 + \cdots = 1$. Summing each column $n$ first: every column $n \ge 0$ has $a_{n,n} = 1$ and $a_{n+1,n} = -1$, so its column sum is always $0$, and summing the columns then gives $0 + 0 + \cdots = 0$. The two orders give $1$ and $0$: genuinely different answers, confirming that a condition like (a) or (b) really is needed once the terms are no longer all nonnegative.

> **NOTE:**
>
> **Exercise 7 (Mixed case: one continuous variable, one discrete variable)** Let $Y \sim \mathrm{Bernoulli}(0.6)$ and, given $Y = y$, let $X \mid Y = y \sim \mathrm{Uniform}(0,\, y + 1)$.
>
> Compute ${\mathbb{E}\mathopen{}\left[X\right]\mathclose{}}$.

> **NOTE:**
>
> *Solution*. Compute ${\mathbb{E}\mathopen{}\left[X\right]\mathclose{}}$ using [Corollary 5](#cor-fubini-joint) with $\mu_X = \text{Lebesgue measure}$, $\mu_Y = \text{counting measure}$, and $h(x, y) = x$.
>
> The joint density w.r.t. Lebesgue $\times$ counting measure is $f_{X,Y}(x, y) = f_{X \mid Y}(x \mid y)\,\mathbb{P}(Y = y)$:
>
> $$\begin{aligned}
> f_{X,Y}(x,\, 0) &= 1 \cdot 0.4 \\
> &= 0.4 &&\text{ for } x \in [0,1]; \\
> f_{X,Y}(x,\, 1) &= \tfrac{1}{2} \cdot 0.6 \\
> &= 0.3 &&\text{ for } x \in [0,2].
> \end{aligned}$$
>
> By [Corollary 5](#cor-fubini-joint) (mixed case):
>
> $$\begin{aligned}
> {\mathbb{E}\mathopen{}\left[X\right]\mathclose{}}
> &= \sum_{y \in \{0,1\}} \int_0^{y+1} x\,f_{X,Y}(x,\, y)\,dx
> && \text{(joint-distribution form of Fubini--Tonelli, mixed case)} \\
> &= \int_0^1 x \cdot 0.4\,dx
>    + \int_0^2 x \cdot 0.3\,dx
> && \text{(expand the sum over } y \in \{0, 1\} \text{; substitute } f_{X,Y} \text{)} \\
> &= 0.4 \cdot \frac{1}{2} + 0.3 \cdot 2
> && \text{(} \textstyle\int_0^b x\,dx = b^2/2 \text{)} \\
> &= 0.2 + 0.6
> && \text{(multiply)} \\
> &= 0.8
> && \text{(add)}
> \end{aligned}$$
>
> As a check using the law of iterated expectations ([Theorem 11](#thm-lie)): ${\mathbb{E}\mathopen{}\left[X \mid Y = 0\right]\mathclose{}} = \tfrac{1}{2}$ and ${\mathbb{E}\mathopen{}\left[X \mid Y = 1\right]\mathclose{}} = 1$, so
>
> $$\begin{aligned}
> {\mathbb{E}\mathopen{}\left[X\right]\mathclose{}} &= \tfrac{1}{2}(0.4) + 1(0.6) \\
> &= 0.2 + 0.6 \\
> &= 0.8.
> \end{aligned}$$
>
> > **NOTE:**
> >
> > Show code
> >
> > ``` downlit
> > x_fine <- seq(0, 2, by = 0.005)
> > df <- tibble::tibble(
> >   x = c(x_fine[x_fine <= 1], x_fine),
> >   density = c(rep(0.4, sum(x_fine <= 1)), rep(0.3, length(x_fine))),
> >   label = c(
> >     rep("Y = 0  (P = 0.4)", sum(x_fine <= 1)),
> >     rep("Y = 1  (P = 0.6)", length(x_fine))
> >   )
> > )
> >
> > plotly::plot_ly(
> >   df, x = ~x, y = ~density, color = ~label,
> >   colors = c("steelblue", "tomato")
> > ) |>
> >   plotly::add_lines() |>
> >   plotly::layout(
> >     xaxis = list(title = "Value of X"),
> >     yaxis = list(
> >       title = "Joint density, f<sub>X,Y</sub>(x, y)",
> >       range = c(0, 0.55)
> >     ),
> >     legend = list(title = list(text = "Y value"))
> >   )
> > ```
> >
> > Figure 9: Joint density $f_{X,Y}(x, y) = f_{X \mid Y}(x \mid y)\,\mathbb{P}(Y = y)$ for each value of the discrete variable $Y$. The area under each component integrates to $\mathbb{P}(Y = y)$: $0.4 \cdot 1 = 0.4$ (blue) and $0.3 \cdot 2 = 0.6$ (red), summing to 1.

> **NOTE:**
>
> *Remark*. $Y$ takes only finitely many values here (two), so $\sum_{y \in \{0,1\}} \int_0^{y+1} x\,f_{X,Y}(x,\,y)\,dx$ is just linearity of the integral applied to a two-term sum — $\int g + \int k = \int (g + k)$ — not a genuine interchange of summation and integration order. If $Y$ had a countably infinite range instead, the sum of integrals would be an infinite series, and [Corollary 5](#cor-fubini-joint)’s guarantee would be load-bearing.

> **NOTE:**
>
> **Exercise 8 (Mixed case, infinite discrete support)** Let $Y$ be Geometric on $\{0, 1, 2, \dots\}$ with $\mathbb{P}(Y = y) = (1-q)\,q^y$ for a fixed $q \in (0, 1)$ and, given $Y = y$, let $X \mid Y = y \sim \mathrm{Uniform}(0,\, y+1)$. Unlike [Exercise 7](#exr-fubini-joint-mixed), $Y$’s range here is countably infinite.
>
> Compute ${\mathbb{E}\mathopen{}\left[X\right]\mathclose{}}$.

> **NOTE:**
>
> *Solution*. Compute ${\mathbb{E}\mathopen{}\left[X\right]\mathclose{}}$ using [Corollary 5](#cor-fubini-joint) with $\mu_X = \text{Lebesgue measure}$, $\mu_Y = \text{counting measure}$, and $h(x, y) = x$.
>
> The joint density w.r.t. Lebesgue $\times$ counting measure is
>
> $$\begin{aligned}
> f_{X,Y}(x, y) &= f_{X \mid Y}(x \mid y)\,\mathbb{P}(Y = y) \\
> &= \frac{(1-q)\,q^y}{y+1}
> \end{aligned}$$
>
> for $x \in [0, y+1]$.
>
> Since $h(x, y) = x \ge 0$ on this support, condition (a) holds, so [Corollary 5](#cor-fubini-joint) (via Tonelli’s theorem) guarantees the now-infinite sum-of-integrals expression is valid — unlike in [Exercise 7](#exr-fubini-joint-mixed), this Fubini–Tonelli justification is required because the sum is infinite rather than finite.
>
> By [Corollary 5](#cor-fubini-joint) (mixed case):
>
> $$\begin{aligned}
> {\mathbb{E}\mathopen{}\left[X\right]\mathclose{}}
> &= \sum_{y=0}^{\infty} \int_0^{y+1} x\,f_{X,Y}(x,\,y)\,dx
> && \text{(joint-distribution form of Fubini--Tonelli, mixed case)}
> \\&= \sum_{y=0}^{\infty} \frac{(1-q)\,q^y}{y+1} \int_0^{y+1} x\,dx
> && \text{(} f_{X,Y}(x, y) \text{ is constant in } x \text{ on } [0, y+1] \text{)}
> \\&= \sum_{y=0}^{\infty} \frac{(1-q)\,q^y}{y+1} \cdot\frac{(y+1)^2}{2}
> && \text{(integrate)}
> \\&= \frac{1-q}{2} \sum_{y=0}^{\infty} (y+1)\,q^y
> && \text{(cancel } y + 1 \text{; factor out } \tfrac{1-q}{2} \text{)}
> \\&= \frac{1-q}{2} \mathopen{}\left(\sum_{y=0}^{\infty} y\,q^y + \sum_{y=0}^{\infty} q^y\right)\mathclose{}
> && \text{(distribute the sum over the terms)}
> \\&= \frac{1-q}{2} \mathopen{}\left(\frac{q}{(1-q)^2} + \frac{1}{1-q}\right)\mathclose{}
> && \text{(geometric-series facts)}
> \\&= \frac{1-q}{2} \cdot\frac{q + (1-q)}{(1-q)^2}
> && \text{(common denominator)}
> \\&= \frac{1-q}{2} \cdot\frac{1}{(1-q)^2}
> && \text{(simplify the numerator)}
> \\&= \frac{1}{2(1-q)}
> && \text{(cancel } 1 - q \text{)}
> \end{aligned}$$
>
> using the same geometric-series facts as [Exercise 6](#exr-fubini-joint-disc-infinite) (e.g. Casella and Berger [\[6\]](#ref-CaseBerg01)).
>
> As a check using the law of iterated expectations ([Theorem 11](#thm-lie)) and the expectation of a linear function ([Corollary 2](#cor-linearity-affine)): ${\mathbb{E}\mathopen{}\left[X \mid Y=y\right]\mathclose{}} = \frac{y+1}{2}$ (the mean of $\mathrm{Uniform}(0,y+1)$) and ${\mathbb{E}\mathopen{}\left[Y\right]\mathclose{}} = \frac{q}{1-q}$ (the mean of this Geometric distribution; Casella and Berger [\[6\]](#ref-CaseBerg01)), so:
>
> $$\begin{aligned}
> {\mathbb{E}\mathopen{}\left[X\right]\mathclose{}} &= {\mathbb{E}\mathopen{}\left[{\mathbb{E}\mathopen{}\left[X \mid Y\right]\mathclose{}}\right]\mathclose{}}
> && \text{(law of iterated expectations)}
> \\&= {\mathbb{E}\mathopen{}\left[\frac{Y+1}{2}\right]\mathclose{}}
> && \text{(} {\mathbb{E}\mathopen{}\left[X \mid Y = y\right]\mathclose{}} = \tfrac{y+1}{2} \text{)}
> \\&= \frac{{\mathbb{E}\mathopen{}\left[Y\right]\mathclose{}} + 1}{2}
> && \text{(expectation of a linear function of one random variable)}
> \\&= \frac{1}{2}\mathopen{}\left(\frac{q}{1-q} + 1\right)\mathclose{}
> && \text{(substitute } {\mathbb{E}\mathopen{}\left[Y\right]\mathclose{}} \text{)}
> \\&= \frac{1}{2} \cdot\frac{q + (1-q)}{1-q}
> && \text{(common denominator)}
> \\&= \frac{1}{2(1-q)}
> && \text{(simplify the numerator)}
> \end{aligned}$$
>
> matching.
>
> Show code
>
> ``` downlit
> q <- 0.5
> exact_ex <- 1 / (2 * (1 - q))
>
> n_trunc <- 2000
> y_vals <- 0:n_trunc
> py_vals <- (1 - q) * q^y_vals
> cond_mean_x <- (y_vals + 1) / 2
> trunc_ex <- sum(cond_mean_x * py_vals)
>
> tibble::tibble(
>   quantity = c("exact (closed form)", "truncated sum-of-integrals"),
>   value = round(c(exact_ex, trunc_ex), 6)
> ) |>
>   pander::pander()
> ```
>
> |          quantity          | value |
> |:--------------------------:|:-----:|
> |    exact (closed form)     |   1   |
> | truncated sum-of-integrals |   1   |
>
> With $q = 0.5$, the truncated sum-of-integrals matches the closed form $\frac{1}{2(1-q)} = 1$.

# 6 Further reading

> **TIP:**
>
> Lange’s textbook [\[12\]](#ref-lange2024applied) covers conditioning as a tool for computing [expectations](#def-expectation) in Section 2.3 and tail [probability](probability-basics.llms.md#def-probability) methods in Section 2.5. Evans and Rosenthal’s free textbook [\[13\]](#ref-evans2010probability) covers expectation in Chapter 3.

> **TIP:**
>
> [Mathlib](https://leanprover-community.github.io/), the library of formalized mathematics for the proof assistant [Lean](https://lean-lang.org), states and proves results about [expectation](#def-expectation), [variance](variance-covariance.llms.md#def-variance) and [independence](independence.llms.md#def-indpt), and a computer checks every step. Its documentation lists them by topic, such as [variance](https://leanprover-community.github.io/mathlib4_docs/Mathlib/Probability/Moments/Variance.html) and [independence](https://leanprover-community.github.io/mathlib4_docs/Mathlib/Probability/Independence/Basic.html).

# Definitions on this page

- [Definition 1 (Expectation, expected value, population mean)](#def-expectation)
- [Definition 2 (Expectation of a random matrix)](#def-expectation-matrix)
- [Definition 3 (Conditional expectation)](#def-cond-expectation)
- [Definition 4 (Conditional density: mixed case)](#def-cond-mixed)
- [Definition 5 (Conditional expectation function)](#def-cond-expectation-function)
- [Definition 6 (Conditional expectation of a function of](#def-cond-expectation-general) $X$ and $Y$)

# References

\[1\]

Wikipedia contributors, “Expected value — Wikipedia, the free encyclopedia.” 2026. Available: <https://en.wikipedia.org/wiki/Expected_value>

\[2\]

P. Billingsley, *Probability and measure*, 3rd ed. in Wiley series in probability and mathematical statistics. New York: Wiley, 1995.

\[3\]

J. Soch, “Proof: Expected value of a non-negative random variable.” The Book of Statistical Proofs, 2020. doi: [10.5281/zenodo.4305949](https://doi.org/10.5281/zenodo.4305949).

\[4\]

Wikipedia contributors, “Law of the unconscious statistician — Wikipedia, the free encyclopedia.” 2026. Available: <https://en.wikipedia.org/wiki/Law_of_the_unconscious_statistician>

\[5\]

A. Gut, *Probability: A graduate course*, 2nd ed. in Springer texts in statistics. New York: Springer, 2013. doi: [10.1007/978-1-4614-4708-5](https://doi.org/10.1007/978-1-4614-4708-5).

\[6\]

G. Casella and R. Berger, *Statistical inference*, 2nd ed. Cengage Learning, 2002. Available: <https://www.cengage.com/c/statistical-inference-2e-casella-berger/9780534243128/>

\[7\]

Wikipedia contributors, “Law of the unconscious statistician — Wikipedia, the free encyclopedia.” 2026. Available: <https://en.wikipedia.org/wiki/Law_of_the_unconscious_statistician>

\[8\]

Wikipedia contributors, “Conditional expectation — Wikipedia, the free encyclopedia.” 2026. Available: <https://en.wikipedia.org/wiki/Conditional_expectation>

\[9\]

A. J. Dobson and A. G. Barnett, *An introduction to generalized linear models*, 4th ed. CRC press, 2018. doi: [10.1201/9781315182780](https://doi.org/10.1201/9781315182780).

\[10\]

K. Ross, “An introduction to probability and simulation.” Bookdown, 2022. Available: <https://bookdown.org/kevin_davisross/probsim-book/>

\[11\]

W. Rudin, *Principles of mathematical analysis*, 3rd ed. in International series in pure and applied mathematics. New York: McGraw-Hill, 1976.

\[12\]

K. Lange, *Applied probability*, 3rd ed. in Springer texts in statistics. Springer, 2024. doi: [10.1007/978-1-0716-4172-9](https://doi.org/10.1007/978-1-0716-4172-9).

\[13\]

M. J. Evans and J. S. Rosenthal, *Probability and statistics: The science of uncertainty*, 2nd ed. Freeman, 2010. Available: <https://utstat.utoronto.ca/mikevans/jeffrosenthal/>

Back to top
