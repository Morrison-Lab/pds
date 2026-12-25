# Expectation

Code

- [Show All Code](javascript:void(0))

- [Hide All Code](javascript:void(0))

- 

  ------------------------------------------------------------------------

- [View Source](javascript:void(0))

Published

Last modified: 2026-12-25 06:54:02 (PST)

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
> So the [expectation](#def-expectation) is the population mean of a population that may be infinite, described by its [distribution](random-variables.llms.md#def-distribution) rather than by a list of its units.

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
> **Example 9 (Expectation of a random vector of coin flips)** For the two fair coin flips in [the independence page’s example](independence.llms.md#exm-indpt), the random vector $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{X}}\vphantom{X}}= {(X_1, X_2)}^{\top}$ is a $2 \times 1$ random matrix, and:
>
> $$\mathbb{E}\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{X}}\vphantom{X}}= \begin{pmatrix}{\mathbb{E}\mathopen{}\left[X_1\right]\mathclose{}} \\ {\mathbb{E}\mathopen{}\left[X_2\right]\mathclose{}}\end{pmatrix} = \begin{pmatrix}1/2 \\ 1/2\end{pmatrix}$$
>
> since each $X_i$ is Bernoulli with $\pi= 1/2$ ([Theorem 2](#thm-bernoulli-mean)).

# 2 The law of the unconscious statistician

> **NOTE:**
>
> **Theorem 3 (Law of the Unconscious Statistician (LOTUS))** **Discrete case.** For any function $g$ of a *discrete* random variable $X$ [\[3\]](#ref-wikipedia_law_of_the_unconscious_statistician):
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
> \tag{15}$$
>
> The last step regroups a possibly infinite sum, which is valid because ${\mathbb{E}\mathopen{}\left[g(X)\right]\mathclose{}}$ is defined only when the sum converges absolutely.
>
> We prove the case of a [continuous random variable](random-variables.llms.md#def-continuous-rv) $X$ and a [function](https://morrison-lab.github.io/mcs/chapters/functions.html#def-function) $g$ that is strictly increasing and continuously [differentiable on](https://morrison-lab.github.io/mds/calculus-derivatives.html#def-differentiable) $\mathcal{R}(X)$, with [inverse function](https://morrison-lab.github.io/mcs/chapters/functions.html#def-inverse-function) $h = {\mathopen{}\left(g\right)\mathclose{}}^{-1}$. Let $Y = g(X)$. Because $g$ is strictly increasing, $\{Y \le y\} = \{X \le h(y)\}$, so the [CDF](cumulative-distributions.llms.md#def-cdf) of $Y$ is $\Pr(Y \le y) = \Pr(X \le h(y))$. Differentiating with the chain rule gives the [density](random-variables.llms.md#def-pdf) of $Y$: $\mathbb{p}(Y=y) = \mathbb{p}(X=h(y)) \cdot h'(y)$.
>
> $$\begin{aligned}
> {\mathbb{E}\mathopen{}\left[g(X)\right]\mathclose{}}
> &= {\mathbb{E}\mathopen{}\left[Y\right]\mathclose{}} && \text{(substitution } Y = g(X) \text{)}
> \\&= \int y \cdot\mathbb{p}(Y=y)\,dy && \text{(expectation of a continuous random variable)}
> \\&= \int y \cdot\mathbb{p}(X=h(y)) \cdot h'(y)\,dy && \text{(density of } Y \text{)}
> \\&= \int g(x) \cdot\mathbb{p}(X=x)\,dx && \text{(substitute } y = g(x) \text{, so } h(y) = x \text{ and } h'(y)\,dy = dx \text{)}
> \end{aligned}
> \tag{16}$$
>
> Each [integral](https://morrison-lab.github.io/mds/calculus-integration.html#def-riemann-integral) runs over the [range of](random-variables.llms.md#def-range) its variable, and $g$ carries $\mathcal{R}(X)$ onto $\mathcal{R}(Y)$. For a strictly decreasing $g$, the same calculation holds with $\Pr(Y \le y) = \Pr(X \ge h(y))$ and $\mathopen{}\left|h'(y)\right|\mathclose{}$ in place of $h'(y)$.

> **NOTE:**
>
> *Remark*. LOTUS says that to compute ${\mathbb{E}\mathopen{}\left[g(X)\right]\mathclose{}}$, we do not need to first find the distribution of $g(X)$; we can compute the expectation directly using the distribution of $X$. The proof for a [continuous random variable](random-variables.llms.md#def-continuous-rv) follows the same plan, weighted by its [density](random-variables.llms.md#def-pdf). The proof above covers a strictly monotone, continuously [differentiable](https://morrison-lab.github.io/mds/calculus-derivatives.html#def-differentiable) $g$; a fully general proof needs the change-of-variables theorem for integrals against a pushforward measure — approximating $g$ by simple functions and passing to the limit — which is beyond this page’s scope [\[2\]](#ref-billingsley1995probability), [\[4\]](#ref-gut2013), [\[5\]](#ref-CaseBerg01), [\[6\]](#ref-wp:lotus).

> **NOTE:**
>
> **Example 10 (Expected value of** $X^2$ for a Bernoulli variable) Let $X \sim \operatorname{Ber}(\pi)$. By LOTUS ([Theorem 3](#thm-lotus), discrete case):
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
> **Example 11 (Expected value of** $X^2$ for a Uniform(0,1) variable) Let $X \sim \text{Uniform}(0,1)$ ([uniform distribution](random-variables.llms.md#def-uniform)), so $\mathbb{p}(X=x) = 1$ for $x \in [0,1]$. By LOTUS ([Theorem 3](#thm-lotus), continuous case):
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
> Use [Theorem 3](#thm-lotus) to write ${\mathbb{E}\mathopen{}\left[\mathbb{p}(X=X)\right]\mathclose{}}$ as an [integral](https://morrison-lab.github.io/mds/calculus-integration.html#def-riemann-integral) of the density.

> **NOTE:**
>
> *Solution 1*. Apply [Theorem 3](#thm-lotus) to a [continuous random variable](random-variables.llms.md#def-continuous-rv), with $g(x) = \mathbb{p}(X=x)$:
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
> **Theorem 4 (Linearity of expectation)** For random variables $X$ and $Y$ with defined expectations, and constants $a$, $b$, and $c$:
>
> $${\mathbb{E}\mathopen{}\left[aX + bY + c\right]\mathclose{}} = a{\mathbb{E}\mathopen{}\left[X\right]\mathclose{}} + b{\mathbb{E}\mathopen{}\left[Y\right]\mathclose{}} + c$$

> **NOTE:**
>
> *Proof*. We prove the discrete case, applying [Theorem 3](#thm-lotus) to the pair $(X, Y)$, which is a single discrete random object with values $(x, y)$, and $g(x, y) = ax + by + c$:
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
> \tag{17}$$
>
> Splitting and exchanging the sums is valid because the sums converge absolutely, since $\mathopen{}\left|ax + by + c\right|\mathclose{} \le \mathopen{}\left|a\right|\mathclose{}\mathopen{}\left|x\right|\mathclose{} + \mathopen{}\left|b\right|\mathclose{}\mathopen{}\left|y\right|\mathclose{} + \mathopen{}\left|c\right|\mathclose{}$ and ${\mathbb{E}\mathopen{}\left[X\right]\mathclose{}}$ and ${\mathbb{E}\mathopen{}\left[Y\right]\mathclose{}}$ are defined.
>
> Beyond the discrete case, this proof does not carry over by replacing sums with integrals. That replacement would need a joint density for $(X, Y)$, and some pairs have none: if $X$ is continuous, the pair $(X, X)$ has no joint density. In general, expectation is an integral against the probability measure, and the theorem is the linearity of that (Lebesgue) integral [\[2\]](#ref-billingsley1995probability), which is beyond these notes’ scope.

> **NOTE:**
>
> **Example 12 (Expected total of two dice)** Let $X$ and $Y$ be the results of two six-sided die rolls. Each has expectation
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
> *Proof*. For discrete $X$, this identity is [Theorem 4](#thm-linearity-expectation) with $b = 0$. For continuous $X$ with density $\mathbb{p}(X=x)$, apply [Theorem 3](#thm-lotus) with $g(x) = ax + c$:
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
> \tag{18}$$
>
> Splitting the integral is valid because both pieces converge absolutely: the first because ${\mathbb{E}\mathopen{}\left[X\right]\mathclose{}}$ is defined, and the second because its integrand is a non-negative density.

> **NOTE:**
>
> **Example 13 (Expectation of a rescaled uniform variable)** Let $X \sim \text{Uniform}(0,1)$, so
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
> **Example 14 (Expected total of five dice)** Let $X_1, \ldots, X_5$ be the [outcomes](probability-basics.llms.md#def-experiment-outcome) of five rolls of a fair die. Each roll has [expectation](expectation.llms.md#def-expectation) ${\mathbb{E}\mathopen{}\left[X_i\right]\mathclose{}} = 3.5$. Applying [Lemma 1](#lem-linearity-finite-sum) with every $a_i = 1$ gives the expected total:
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
> Use [Theorem 4](#thm-linearity-expectation) to show that $\mathbb{E}[\bar X] = \mu$, and say in one sentence what that does *not* tell us.

> **NOTE:**
>
> *Solution 4*. Pull the constant $1/n$ out and distribute the sum over the terms, both by [Theorem 4](#thm-linearity-expectation):
>
> $$\begin{aligned}
> \mathbb{E}[\bar X]
> &= \mathbb{E}\mathopen{}\left[\frac{1}{n}\sum_{i=1}^nX_i\right]\mathclose{} \\
> &= \frac{1}{n}\sum_{i=1}^n\mathbb{E}[X_i] \\
> &= \frac{1}{n}\,(n\mu) \\
> &= \mu
> \end{aligned}$$
>
> So the sample mean is right *on average*. Independence was never used: [Theorem 4](#thm-linearity-expectation) holds regardless, so this much would be true even for draws that influence one another.
>
> What it does not tell us is how far any *particular* sample mean falls from $\mu$ — that is a statement about variance, not expectation, and it is where independence does the work. The distinction matters because an estimator or fitted model is a function of one particular sample. Knowing that the procedure is right on average says nothing about the estimate actually in front of you, and separating those two statements is foundational to understanding bias and variance.

> **NOTE:**
>
> **Theorem 5 (The expectation of a sample mean)** Let $X_1, \ldots, X_n$ be random variables, with $n \ge 1$, that each have finite population mean $\mu$, and let $\bar X \stackrel{\text{def}}{=}\frac{1}{n}\sum_{i=1}^nX_i$. The $X_i$ need not be independent. Then
>
> $$\mathbb{E}[\bar X] = \mu$$

> **NOTE:**
>
> *Proof*. This is the solution to [Exercise 4](#exr-linearity-use), worked in [Solution 4](#sol-linearity-use). It follows from [Theorem 4](#thm-linearity-expectation), which needs no independence and applies because each $\mathbb{E}[X_i] = \mu$ is finite.

# 4 Conditional expectations

> **NOTE:**
>
> **Definition 3 (Conditional expectation)**
>
> Let $X$ and $Y$ be [jointly distributed random variables](joint-conditional.llms.md#def-jointly-distributed), and $x$ a value at which the [conditional distribution](joint-conditional.llms.md#def-cond-distribution) of $Y$ given $X = x$ is defined. The **conditional expectation** of $Y$ given $X = x$ is the mean of $Y$’s possible values, each weighted by its [probability](probability-basics.llms.md#def-probability) given $X = x$ [\[7\]](#ref-wikipedia_conditional_expectation). It is the [integral of](joint-conditional.llms.md#def-cond-distribution-integral) $y$ against the conditional distribution of $Y$ given $X = x$:
>
> $${\mathbb{E}\mathopen{}\left[Y \mid X = x\right]\mathclose{}} \stackrel{\text{def}}{=}\int_{\mathcal{R}(Y)} y \, \Pr(Y \in dy \mid X = x) \tag{19}$$
>
> The conditional expectation is defined only when this integral [converges absolutely](https://morrison-lab.github.io/mds/measures-integrals.html#def-absolutely-integrable).

> **NOTE:**
>
> **Example 15 (Conditional expectation from real trial and birthweight data)** **Discrete case.** Continuing the [vaccine trial example](joint-conditional.llms.md#exm-cond-pmf), score the vaccine trial’s response levels $\text{small} = 1$, $\text{moderate} = 2$, $\text{large} = 3$. The [conditional PMF](joint-conditional.llms.md#def-cond-pmf) of $Y$ given $X = \text{placebo}$, from the [vaccine trial example](joint-conditional.llms.md#exm-cond-pmf), is:
>
> $$\begin{aligned}
> \mathbb{P}(Y = \text{small} \mid X = \text{placebo}) &= \tfrac{25}{38}
> \\
> \mathbb{P}(Y = \text{moderate} \mid X = \text{placebo}) &= \tfrac{8}{38}
> \\
> \mathbb{P}(Y = \text{large} \mid X = \text{placebo}) &= \tfrac{5}{38}
> \end{aligned}$$
>
> The conditional PMF is a [conditional density](joint-conditional.llms.md#def-cond-density) with respect to [counting measure](https://morrison-lab.github.io/mds/measures-measure-spaces.html#def-counting-measure), and an [integral](https://morrison-lab.github.io/mds/measures-integrals.html#def-integral) against counting measure is a [sum](https://morrison-lab.github.io/mds/algebra-sums.html#def-summation), so [Definition 3](#def-cond-expectation) and [the integral against the conditional density](joint-conditional.llms.md#thm-cond-distribution-integral) give:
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
> \tag{20}$$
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
> **Continuous case.** Continuing the [birthweight example](joint-conditional.llms.md#exm-cond-pdf), $Y \mid X = 40 \sim {\operatorname{N}\mathopen{}\left(3136.15,\, 188.37^2\right)\mathclose{}}$. The mean of a normal distribution is its location parameter (Casella and Berger [\[5\]](#ref-CaseBerg01)), so integrating $y$ against this conditional density, as [the integral against the conditional density](joint-conditional.llms.md#thm-cond-distribution-integral) allows with [Lebesgue measure](https://morrison-lab.github.io/mds/measures-measure-spaces.html#def-lebesgue-measure), gives:
>
> $$\begin{aligned}
> {\mathbb{E}\mathopen{}\left[Y \mid X = 40\right]\mathclose{}}
> &= \int_{-\infty}^{\infty} y \cdot\mathbb{p}(Y=y \mid X=40)\,dy
> && \text{(conditional expectation as an integral against the conditional PDF)}
> \\&= 3136.15 \text{ g}
> && \text{(the mean of a normal distribution is its location parameter)}
> \end{aligned}
> \tag{21}$$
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
> **Definition 4 (Conditional density: mixed case)** Suppose exactly one of $X, Y$ is discrete and the other is continuous, with [joint density-mass function](joint-conditional.llms.md#def-joint-density-mass) $\mathbb{p}(X = x,\, Y = y)$.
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
> **Corollary 3 (The conditional expectation of a discrete or continuous** $Y$ is a sum or an integral) Let $X$ and $Y$ be [jointly distributed random variables](joint-conditional.llms.md#def-jointly-distributed), each [discrete](random-variables.llms.md#def-discrete-rv) or [continuous](random-variables.llms.md#def-continuous-rv), and $x$ a value at which the [conditional PMF](joint-conditional.llms.md#def-cond-pmf) or [PDF](joint-conditional.llms.md#def-cond-pdf) of $Y$ given $X = x$ is defined. When exactly one of $X$ and $Y$ is discrete, [Definition 4](#def-cond-mixed) defines them.
>
> **Discrete** $Y$. The [conditional expectation](#def-cond-expectation) of $Y$ given $X = x$ is the [sum](https://morrison-lab.github.io/mds/algebra-sums.html#def-summation) of the values of $Y$, each weighted by its conditional PMF:
>
> $${\mathbb{E}\mathopen{}\left[Y \mid X = x\right]\mathclose{}} = \sum_{y \in \mathcal{R}(Y)} y \cdot\mathbb{P}(Y = y \mid X = x) \tag{22}$$
>
> **Continuous** $Y$. The conditional expectation of $Y$ given $X = x$ is the [integral](https://morrison-lab.github.io/mds/measures-integrals.html#def-integral) of the values of $Y$, each weighted by its [conditional PDF](joint-conditional.llms.md#def-cond-pdf):
>
> $${\mathbb{E}\mathopen{}\left[Y \mid X = x\right]\mathclose{}} = \int_{\mathcal{R}(Y)} y \cdot\mathbb{p}(Y = y \mid X = x)\,dy \tag{23}$$
>
> In each case, the conditional expectation is defined exactly when the sum or integral [converges absolutely](https://morrison-lab.github.io/mds/measures-integrals.html#def-absolutely-integrable).

> **NOTE:**
>
> *Proof*. Take [counting measure](https://morrison-lab.github.io/mds/measures-measure-spaces.html#def-counting-measure) as the reference [measure](https://morrison-lab.github.io/mds/measures-measure-spaces.html#def-measure) for $X$ or $Y$ when it is [discrete](random-variables.llms.md#def-discrete-rv), and [Lebesgue measure](https://morrison-lab.github.io/mds/measures-measure-spaces.html#def-lebesgue-measure) when it is [continuous](random-variables.llms.md#def-continuous-rv). The [joint PMF](joint-conditional.llms.md#def-joint-pmf), [joint PDF](joint-conditional.llms.md#def-joint-pdf) or [joint density-mass function](joint-conditional.llms.md#def-joint-density-mass) of $X$ and $Y$ is then a [density](random-variables.llms.md#def-density-measure) of their [joint distribution](joint-conditional.llms.md#def-joint-distribution) with respect to the [product measure](https://morrison-lab.github.io/mds/measures-product.html#def-product-measure), and its [integral](https://morrison-lab.github.io/mds/measures-integrals.html#def-integral) over $y$ is $\mathbb{P}(X = x)$ or $\mathbb{p}(X = x)$. So the [conditional PMF](joint-conditional.llms.md#def-cond-pmf) or [PDF](joint-conditional.llms.md#def-cond-pdf) of $Y$ given $X = x$ is its [conditional density](joint-conditional.llms.md#def-cond-density). With $g(y) = y$, [the integral against the conditional density](joint-conditional.llms.md#thm-cond-distribution-integral) turns [Equation 19](#eq-cond-expectation) into an integral of $y$ times that conditional density, and one integral [converges absolutely](https://morrison-lab.github.io/mds/measures-integrals.html#def-absolutely-integrable) exactly when the other does. That integral is a [sum](https://morrison-lab.github.io/mds/algebra-sums.html#def-summation) against counting measure, which gives [Equation 22](#eq-cond-expectation-discrete), and an ordinary integral against Lebesgue measure, which gives [Equation 23](#eq-cond-expectation-continuous).

> **NOTE:**
>
> **Example 16 (Conditional expectation of a continuous variable given a discrete one)** The `plasma` dataset in the `dobson` package (Dobson and Barnett [\[8\]](#ref-dobson4e), Table 6.25) records plasma inorganic phosphate levels (mg/dL) one hour after a glucose tolerance test, for hyperinsulinemic obese (`H-O`) and control (`C`) participants. Let $X$ be group and $Y$ be phosphate level.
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
> [Figure 3](#fig-cond-mixed-phosphate) marks each mean on its [conditional density](joint-conditional.llms.md#def-cond-density).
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
> > Figure 3: [Conditional densities](joint-conditional.llms.md#def-cond-density) of phosphate level, with [means](expectation.llms.md#def-expectation) (dashed)

> **NOTE:**
>
> **Example 17 (Conditional expectation of a discrete variable given a continuous one)** The `senility` dataset in the `dobson` package (Dobson and Barnett [\[8\]](#ref-dobson4e), Table 7.8) records, for 54 elderly people, a WAIS (Wechsler Adult Intelligence Scale) score and whether symptoms of senility were present. Let $X$ be WAIS score and $Y$ indicate senility symptoms.
>
> Show code
>
> ``` downlit
> senility_fit <- glm(s ~ x, data = dobson::senility, family = binomial)
> senility_coefs <- coef(senility_fit)
> b0 <- senility_coefs[["(Intercept)"]]
> b1 <- senility_coefs[["x"]]
> pander::pander(senility_coefs)
> ```
>
> > **NOTE:**
> >
> > | (Intercept) |    x    |
> > |:-----------:|:-------:|
> > |    2.404    | -0.3235 |
> >
> > Table 1: Fitted coefficients for senility symptoms by WAIS score
>
> Modeling ${{\Pr\mathopen{}\left(Y= 1 \mid X= x\right)\mathclose{}}}$ with the [fitted](https://morrison-lab.github.io/sds/model-validation.html#def-fitted-model) [logistic regression](https://morrison-lab.github.io/sds/logistic-inference.html#def-logistic-regression):
>
> $$\operatorname{logit}{{\Pr\mathopen{}\left(Y= 1 \mid X= x\right)\mathclose{}}} = 2.4040 - 0.3235\, x \tag{24}$$
>
> By the [discrete](random-variables.llms.md#def-discrete-rv) case of [Corollary 3](#cor-cond-expectation-pmf-pdf), since $Y$ given $X= x$ is [Bernoulli](random-variables.llms.md#def-bernoulli):
>
> $$\begin{aligned}
> {{\mathbb{E}\mathopen{}\left[Y \mid X= x\right]\mathclose{}}} &= 0 \cdot{{\Pr\mathopen{}\left(Y= 0 \mid X= x\right)\mathclose{}}} + 1 \cdot{{\Pr\mathopen{}\left(Y= 1 \mid X= x\right)\mathclose{}}}
> && \text{(conditional expectation of a discrete } Y\text{)}
> \\&= {{\Pr\mathopen{}\left(Y= 1 \mid X= x\right)\mathclose{}}}
> && \text{(simplify)}
> \\&= \frac{1}{1 + \text{e}^{-(2.4040 - 0.3235\, x)}}
> && \text{(invert the logit)}
> \end{aligned}
> \tag{25}$$
>
> Show code
>
> ``` downlit
> marked_scores <- tibble::tribble(~x, 10, 15)
> marked_probs <- predict(
>   senility_fit,
>   newdata = marked_scores,
>   type = "response"
> )
> senility_p10 <- marked_probs[[1]]
> senility_p15 <- marked_probs[[2]]
> ```
>
> At $x= 10$: ${{\mathbb{E}\mathopen{}\left[Y \mid X= 10\right]\mathclose{}}} = 0.3$. At $x= 15$: ${{\mathbb{E}\mathopen{}\left[Y \mid X= 15\right]\mathclose{}}} = 0.08$ — a lower WAIS score is associated with higher predicted probability of senility symptoms.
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
> **Definition 5 (Conditional expectation function)**
>
> The **conditional expectation function** of $Y$ given $X$ is the [function](https://morrison-lab.github.io/mcs/chapters/functions.html#def-function) $\mu_{Y \mid X}$ whose value at each $x$ is the [conditional expectation of](#def-cond-expectation) $Y$ given $X = x$ [\[7\]](#ref-wikipedia_conditional_expectation):
>
> $${\mu_{Y \mid X}\mathopen{}\left(x\right)\mathclose{}} \stackrel{\text{def}}{=}{{\mathbb{E}\mathopen{}\left[Y \mid X = x\right]\mathclose{}}}.
> \tag{26}$$

> **NOTE:**
>
> **Example 18 (The conditional expectation function of the birthweight model)** Continuing the [birthweight example](joint-conditional.llms.md#exm-cond-pdf) and [Example 15](#exm-cond-expectation), $(X, Y)$ (gestational age, birthweight) is modeled as bivariate normal. The general form of the [conditional mean](#def-cond-expectation-function) derived in the [birthweight example](joint-conditional.llms.md#exm-cond-pdf), evaluated at an arbitrary $x$ instead of just $x=40$, gives the conditional expectation function directly:
>
> $$\begin{aligned}
> {\mu_{Y \mid X}\mathopen{}\left(x\right)\mathclose{}} &= \mu_Y + \rho\frac{\sigma_Y}{\sigma_X}(x-\mu_X)
> \\&= -1484.9846 + 115.5283\, x
> \end{aligned}
> \tag{27}$$
>
> which is exactly the fitted regression line (the general algebraic identity $\mu_Y + \rho\frac{\sigma_Y}{\sigma_X}(x-\mu_X) = \mathopen{}\left(\mu_Y - \rho\frac{\sigma_Y}{\sigma_X}\mu_X\right)\mathclose{} + \rho\frac{\sigma_Y}{\sigma_X}x$ is what makes the bivariate-normal conditional mean linear in $x$). As a check, evaluating at $x = 40$ recovers [Example 15](#exm-cond-expectation)’s result:
>
> $${\mu_{Y \mid X}\mathopen{}\left(40\right)\mathclose{}} = -1484.9846 + 115.5283 \times 40 = 3136.15 \text{ g}
> \tag{28}$$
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
> **Definition 6 (Conditional expectation of** $Y$ given $X$) The **conditional expectation of** $Y$ given $X$ is the [random variable](random-variables.llms.md#def-random-variable) obtained by evaluating the [conditional expectation function](#def-cond-expectation-function) $\mu_{Y \mid X}$ at $X$ [\[7\]](#ref-wikipedia_conditional_expectation). ${{\mathbb{E}\mathopen{}\left[Y \mid X\right]\mathclose{}}}$ [denotes](https://morrison-lab.github.io/mcs/chapters/expressions-algorithms.html#def-denotes) this random variable:
>
> $${{\mathbb{E}\mathopen{}\left[Y \mid X\right]\mathclose{}}} \stackrel{\text{def}}{=}{\mu_{Y \mid X}\mathopen{}\left(X\right)\mathclose{}}.
> \tag{29}$$

> **NOTE:**
>
> **Example 19 (The conditional expectation of birthweight given gestational age)** Evaluating the [conditional expectation function](#def-cond-expectation-function) of [Example 18](#exm-cond-expectation-function) at the gestational age $X$ gives the [conditional expectation of birthweight given gestational age](#def-cond-expectation-rv):
>
> $${{\mathbb{E}\mathopen{}\left[Y \mid X\right]\mathclose{}}} = -1484.9846 + 115.5283\, X,
> \tag{30}$$
>
> a [random variable](random-variables.llms.md#def-random-variable) whose value depends on which baby’s gestational age we observe. At the 24 observed gestational ages, its [realizations](random-variables.llms.md#def-realization) run from 2559 g to 3367 g, while the observed birthweights run from 2412 g to 3473 g. [Figure 6](#fig-cond-expectation-rv) plots both.
>
> > **NOTE:**
> >
> > Show code
> >
> > ``` downlit
> > baby <- seq_along(ga)
> > cond_means <- tibble::tibble(
> >   baby = baby,
> >   `gestational age (weeks)` = ga,
> >   `birthweight (g)` = cond_mean_obs,
> >   quantity = "E[Y | X]"
> > )
> > birthweights <- tibble::tibble(
> >   baby = baby,
> >   `gestational age (weeks)` = ga,
> >   `birthweight (g)` = wt,
> >   quantity = "Y"
> > )
> > values <- dplyr::bind_rows(cond_means, birthweights)
> > quantity_colors <- c(`E[Y | X]` = "#0072B2", Y = "#D55E00")
> >
> > values |>
> >   ggplot2::ggplot() +
> >   ggplot2::aes(
> >     x = `gestational age (weeks)`,
> >     y = `birthweight (g)`,
> >     color = quantity,
> >     group = baby
> >   ) +
> >   ggplot2::geom_line(color = "gray70") +
> >   ggplot2::geom_point() +
> >   ggplot2::scale_color_manual(values = quantity_colors) +
> >   ggplot2::theme(legend.position = "bottom")
> > ```
> >
> > [![Scatter plot of birthweight in grams against gestational age in weeks. Each baby has two points at its gestational age: its observed birthweight, and the conditional mean birthweight, which lies on a rising straight line. A gray vertical segment joins each pair.](expectation_files/figure-html/cond-expectation-rv-plot-1.png)](expectation_files/figure-html/cond-expectation-rv-plot-1.png "Figure 6: Realizations of the conditional expectation of birthweight given gestational age, and the observed birthweights, against gestational age. A gray segment joins each baby’s birthweight to the realization at its gestational age.")
> >
> > Figure 6: [Realizations](random-variables.llms.md#def-realization) of the [conditional expectation of birthweight given gestational age](#def-cond-expectation-rv), and the observed birthweights, against gestational age. A gray segment joins each baby’s birthweight to the realization at its gestational age.

> **NOTE:**
>
> **Definition 7 (Conditional expectation of a function of** $X$ and $Y$)
>
> Let $X$ and $Y$ be [jointly distributed random variables](joint-conditional.llms.md#def-jointly-distributed), $h$ a [function](https://morrison-lab.github.io/mcs/chapters/functions.html#def-function) of two [arguments](https://morrison-lab.github.io/mcs/chapters/functions.html#def-argument), and $x$ a value at which the [conditional distribution](joint-conditional.llms.md#def-cond-distribution) of $Y$ given $X = x$ is defined. The **conditional expectation** of $h(X, Y)$ given $X = x$ is the [integral of](joint-conditional.llms.md#def-cond-distribution-integral) $h(x, y)$ against the conditional distribution of $Y$ given $X = x$:
>
> $${\mathbb{E}\mathopen{}\left[h(X, Y) \mid X = x\right]\mathclose{}} \stackrel{\text{def}}{=}\int_{\mathcal{R}(Y)} h(x, y) \, \Pr(Y \in dy \mid X = x) \tag{31}$$
>
> when this integral [converges absolutely](https://morrison-lab.github.io/mds/measures-integrals.html#def-absolutely-integrable). Evaluating this function of $x$ at $X$ gives the random variable ${\mathbb{E}\mathopen{}\left[h(X, Y) \mid X\right]\mathclose{}}$.

> **NOTE:**
>
> **Example 20 (The second flip, given the first)**
>
> In the [joint PMF of two coin flips](joint-conditional.llms.md#exm-joint-pmf), write $X$ for the first flip and $Y$ for the total number of heads. Given $X = 1$, $Y$ is $1$ or $2$ with conditional probability $1/2$ each, and $Y - X$ is the second flip. With $h(x, y) = (y - x)^2$, [Definition 7](#def-cond-expectation-general) and [the integral against the conditional density](joint-conditional.llms.md#thm-cond-distribution-integral), with [counting measure](https://morrison-lab.github.io/mds/measures-measure-spaces.html#def-counting-measure), under which an integral is a [sum](https://morrison-lab.github.io/mds/algebra-sums.html#def-summation), give:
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
> \tag{32}$$

> **NOTE:**
>
> **Corollary 4 (With** $h(x, y) = y$, the general definition gives ${{\mathbb{E}\mathopen{}\left[Y \mid X = x\right]\mathclose{}}}$) For jointly distributed $X$ and $Y$ and $h(x, y) = y$, [Definition 7](#def-cond-expectation-general) gives the conditional expectation of $Y$ given $X = x$ from [Definition 3](#def-cond-expectation):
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
> \tag{33}$$

> **NOTE:**
>
> **Theorem 6 (Conditional LOTUS, discrete case)** Let $X$ and $Y$ be jointly distributed discrete random variables, $h$ a function of two arguments, $W \stackrel{\text{def}}{=}h(X, Y)$, and $x$ a value that $X$ takes with positive [probability](probability-basics.llms.md#def-probability), that is, $\mathbb{P}(X = x) > 0$. Then $W$ is [discrete](random-variables.llms.md#def-discrete-rv), that is, the [range of](random-variables.llms.md#def-range) $W$ is [countable](https://morrison-lab.github.io/mcs/chapters/cardinality.html#def-countable-set):
>
> $${\mathopen{}\left|\mathcal{R}(W)\right|\mathclose{}} \le {\mathopen{}\left|{\mathbb{Z}_{> 0}}\right|\mathclose{}}
> \tag{34}$$
>
> The [sum](https://morrison-lab.github.io/mds/algebra-sums.html#def-summation) for ${{\mathbb{E}\mathopen{}\left[W \mid X = x\right]\mathclose{}}}$ in the discrete case of [Corollary 3](#cor-cond-expectation-pmf-pdf) [converges absolutely](https://morrison-lab.github.io/mds/measures-integrals.html#def-absolutely-integrable) exactly when the sum for ${{\mathbb{E}\mathopen{}\left[h(X, Y) \mid X = x\right]\mathclose{}}}$ that [Definition 7](#def-cond-expectation-general) gives, with [counting measure](https://morrison-lab.github.io/mds/measures-measure-spaces.html#def-counting-measure) as the reference [measure](https://morrison-lab.github.io/mds/measures-measure-spaces.html#def-measure) for $Y$, converges absolutely:
>
> $$\sum_{w \in \mathcal{R}(W)} \mathopen{}\left|w\right|\mathclose{} \cdot\mathbb{P}(W = w \mid X = x) < \infty
> \iff
> \sum_{y \in \mathcal{R}(Y)} \mathopen{}\left|h(x, y)\right|\mathclose{} \cdot\mathbb{P}(Y = y \mid X = x) < \infty
> \tag{35}$$
>
> When both sums [converge absolutely](https://morrison-lab.github.io/mds/measures-integrals.html#def-absolutely-integrable), ${{\mathbb{E}\mathopen{}\left[h(X, Y) \mid X = x\right]\mathclose{}}}$ from [Definition 7](#def-cond-expectation-general) equals ${{\mathbb{E}\mathopen{}\left[W \mid X = x\right]\mathclose{}}}$ from [Definition 3](#def-cond-expectation):
>
> $$\sum_{y \in \mathcal{R}(Y)} h(x, y) \cdot\mathbb{P}(Y = y \mid X = x)
> = \sum_{w \in \mathcal{R}(W)} w \cdot\mathbb{P}(W = w \mid X = x)
> \tag{36}$$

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
> \tag{37}$$
>
> The same steps with $\mathopen{}\left|w\right|\mathclose{}$ and $\mathopen{}\left|h(x, y)\right|\mathclose{}$ in place of $w$ and $h(x, y)$ regroup a sum of non-negative terms, which is valid whether or not it converges, so one sum converges absolutely exactly when the other does, and then the regrouping above is valid too.

> **NOTE:**
>
> *Remark*. [Definition 7](#def-cond-expectation-general) is the conditional version of [LOTUS](#thm-lotus): for discrete $X$, it is LOTUS applied under the probability measure $\Pr(\cdot \mid X = x)$, and by [Theorem 6](#thm-cond-lotus), results about ${\mathbb{E}\mathopen{}\left[W \mid X\right]\mathclose{}}$ apply to it. $Y$ can also be a pair $(Y, Z)$, with the sum or integral taken over both.

> **NOTE:**
>
> **Theorem 7 (Linearity of conditional expectation)** For jointly distributed $X$ and $Y$, functions $h_1$ and $h_2$ whose conditional expectations given $X = x$ are defined, and constants $a$ and $b$:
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
> \tag{38}$$
>
> Splitting the sum is valid because both sums converge absolutely. For continuous $Y$, the same steps hold with integrals over $y$ in place of the sums, by linearity of the integral: unlike [Theorem 4](#thm-linearity-expectation), only one variable, $y$, is integrated, against one conditional density.

> **NOTE:**
>
> **Example 21 (Linearity, given the first flip)** Continuing [Example 20](#exm-cond-expectation-general), given $X = 1$, $Y$ is $1$ or $2$ with probability $1/2$ each, so ${\mathbb{E}\mathopen{}\left[Y \mid X = 1\right]\mathclose{}} = 3/2$ and
>
> $$\begin{aligned}
> {\mathbb{E}\mathopen{}\left[Y^2 \mid X = 1\right]\mathclose{}} &= (1 + 4)/2 \\
> &= 5/2.
> \end{aligned}$$
>
> By [Theorem 7](#thm-cond-linearity) with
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
> **Theorem 8 (A function of** $X$ factors out of a conditional expectation given $X$) For jointly distributed $X$ and $Y$, a function $g$ of one argument, and a function $h$ of two arguments whose conditional expectation given $X = x$ is defined:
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
> \tag{39}$$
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
> For continuous $Y$, the same steps hold with integrals over $y$ in place of the sums; the conditional density integrates to 1 by [the marginal density theorem](joint-conditional.llms.md#thm-marginal-density) (or, in the mixed case, by [the joint density-mass function’s](joint-conditional.llms.md#def-joint-density-mass) marginal identity).

> **NOTE:**
>
> *Remark*. This result is often summarized as “taking out what is known” (e.g., Ross [\[9\]](#ref-ross-probsim), Section 5.6.4): given $X = x$, any function of $X$ is the known constant $g(x)$.

> **NOTE:**
>
> **Example 22 (Taking out the first flip)** Continuing [Example 21](#exm-cond-linearity), with $g(x) = x$ and $h(x, y) = y$:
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

# 5 Further reading

> **TIP:**
>
> Lange’s textbook [\[10\]](#ref-lange2024applied) covers conditioning as a tool for computing [expectations](#def-expectation) in Section 2.3 and tail [probability](probability-basics.llms.md#def-probability) methods in Section 2.5. Evans and Rosenthal’s free textbook [\[11\]](#ref-evans2010probability) covers expectation in Chapter 3.

> **TIP:**
>
> [Mathlib](https://leanprover-community.github.io/), the library of formalized mathematics for the proof assistant [Lean](https://lean-lang.org), states and proves results about [expectation](#def-expectation), [variance](variance-covariance.llms.md#def-variance) and [independence](independence.llms.md#def-indpt), and a computer checks every step. Its documentation lists them by topic, such as [variance](https://leanprover-community.github.io/mathlib4_docs/Mathlib/Probability/Moments/Variance.html) and [independence](https://leanprover-community.github.io/mathlib4_docs/Mathlib/Probability/Independence/Basic.html).

# Definitions on this page

- [Definition 1 (Expectation, expected value, population mean)](#def-expectation)
- [Definition 2 (Expectation of a random matrix)](#def-expectation-matrix)
- [Definition 3 (Conditional expectation)](#def-cond-expectation)
- [Definition 4 (Conditional density: mixed case)](#def-cond-mixed)
- [Definition 5 (Conditional expectation function)](#def-cond-expectation-function)
- [Definition 6 (Conditional expectation of](#def-cond-expectation-rv) $Y$ given $X$)
- [Definition 7 (Conditional expectation of a function of](#def-cond-expectation-general) $X$ and $Y$)

# References

\[1\]

Wikipedia contributors, “Expected value — Wikipedia, the free encyclopedia.” 2026. Available: <https://en.wikipedia.org/wiki/Expected_value>

\[2\]

P. Billingsley, *Probability and measure*, 3rd ed. in Wiley series in probability and mathematical statistics. New York: Wiley, 1995.

\[3\]

Wikipedia contributors, “Law of the unconscious statistician — Wikipedia, the free encyclopedia.” 2026. Available: <https://en.wikipedia.org/wiki/Law_of_the_unconscious_statistician>

\[4\]

A. Gut, *Probability: A graduate course*, 2nd ed. in Springer texts in statistics. New York: Springer, 2013. doi: [10.1007/978-1-4614-4708-5](https://doi.org/10.1007/978-1-4614-4708-5).

\[5\]

G. Casella and R. Berger, *Statistical inference*, 2nd ed. Cengage Learning, 2002. Available: <https://www.cengage.com/c/statistical-inference-2e-casella-berger/9780534243128/>

\[6\]

Wikipedia contributors, “Law of the unconscious statistician — Wikipedia, the free encyclopedia.” 2026. Available: <https://en.wikipedia.org/wiki/Law_of_the_unconscious_statistician>

\[7\]

Wikipedia contributors, “Conditional expectation — Wikipedia, the free encyclopedia.” 2026. Available: <https://en.wikipedia.org/wiki/Conditional_expectation>

\[8\]

A. J. Dobson and A. G. Barnett, *An introduction to generalized linear models*, 4th ed. CRC press, 2018. doi: [10.1201/9781315182780](https://doi.org/10.1201/9781315182780).

\[9\]

K. Ross, “An introduction to probability and simulation.” Bookdown, 2022. Available: <https://bookdown.org/kevin_davisross/probsim-book/>

\[10\]

K. Lange, *Applied probability*, 3rd ed. in Springer texts in statistics. Springer, 2024. doi: [10.1007/978-1-0716-4172-9](https://doi.org/10.1007/978-1-0716-4172-9).

\[11\]

M. J. Evans and J. S. Rosenthal, *Probability and statistics: The science of uncertainty*, 2nd ed. Freeman, 2010. Available: <https://utstat.utoronto.ca/mikevans/jeffrosenthal/>

Back to top
