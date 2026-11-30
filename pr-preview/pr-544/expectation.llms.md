# Expectation

Code

- [Show All Code](javascript:void(0))

- [Hide All Code](javascript:void(0))

- 

  ------------------------------------------------------------------------

- [View Source](javascript:void(0))

Published

Last modified: 2026-11-29 23:12:05 (PST)

> **NOTE:**
>
> **Definition 1 (Expectation, expected value, population mean)** The **expectation**, **expected value**, or **population mean** of a *discrete* random variable $X$, denoted ${\mathbb{E}\mathopen{}\left[X\right]\mathclose{}}$, $\mu(X)$, or $\mu_X$, is the mean of $X$’s possible values [\[1\]](#ref-wikipedia_expected_value), weighted by the [probability mass function](random-variables.llms.md#def-pmf) of those values:
>
> $${\mathbb{E}\mathopen{}\left[X\right]\mathclose{}} \stackrel{\text{def}}{=}\sum_{x \in \mathcal{R}(X)} x \cdot \mathbb{P}(X=x)$$
>
> The **expectation** of a *continuous* random variable $X$ with [probability density function](random-variables.llms.md#def-pdf) $\mathbb{p}(X=x)$ is the mean of $X$’s possible values, weighted by that density:
>
> $${\mathbb{E}\mathopen{}\left[X\right]\mathclose{}} \stackrel{\text{def}}{=}\int_{x\in \mathcal{R}(X)} x \cdot \mathbb{p}(X=x)\,dx$$
>
> In both cases, the expectation is defined only when the [sum](https://morrison-lab.github.io/mds/algebra-sums.html#def-summation) or [integral](https://morrison-lab.github.io/mds/calculus-integration.html#def-riemann-integral) [converges absolutely](https://morrison-lab.github.io/mds/measures-integrals.html#def-absolutely-integrable), that is, when it is finite with $\mathopen{}\left|x\right|\mathclose{}$ in place of $x$.

> **NOTE:**
>
> **Proposition 1 (The mean of numbers is the expectation of one chosen at random)** Let $a_1, \ldots, a_n$ be distinct [real numbers](https://morrison-lab.github.io/mcs/number-systems.html#def-real-numbers), and let $Y$ be one of them [chosen at random](probability-basics.llms.md#def-random-choice). Then the [expectation](#def-expectation) of $Y$ is the [mean](https://morrison-lab.github.io/mds/linear-algebra-vectors.html#def-mean) of the numbers:
>
> $${\mathbb{E}\mathopen{}\left[Y\right]\mathclose{}} = \frac{1}{n}\sum_{i=1}^na_i$$

> **NOTE:**
>
> *Proof*. $$\begin{aligned}
> {\mathbb{E}\mathopen{}\left[Y\right]\mathclose{}}
> &= \sum_{i=1}^na_i \cdot\mathbb{P}(Y = a_i)
> && \text{(definition of expectation; the range of } Y \text{ is } {\mathopen{}\left\{a_1, \ldots, a_n\right\}\mathclose{}} \text{)}
> \\&= \sum_{i=1}^na_i \cdot\frac{1}{n}
> && \text{(each of the } n \text{ numbers is chosen with probability } 1/n \text{)}
> \\&= \frac{1}{n}\sum_{i=1}^na_i
> && \text{(definition of the mean)}
> \end{aligned}$$

> **NOTE:**
>
> **Example 1 (Expectation of one of four numbers chosen at random)** Let $Y$ be one of the four distinct numbers $2, 3, 5, 10$, [chosen at random](probability-basics.llms.md#def-random-choice). By [Proposition 1](#prp-mean-expectation), the [expectation](#def-expectation) of $Y$ is the [mean](https://morrison-lab.github.io/mds/linear-algebra-vectors.html#def-mean) of the four numbers:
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
> **Proposition 2 (The expectation of a randomly chosen unit’s value is the average over the population)** Let a population of $n$ units have values $a_1, \ldots, a_n$, which need not be distinct. Let $U$ be one of the units $1, \ldots, n$, [chosen at random](probability-basics.llms.md#def-random-choice), and let $Y = a_U$ be the value of the chosen unit. Then the [expectation](#def-expectation) of $Y$ is the [mean](https://morrison-lab.github.io/mds/linear-algebra-vectors.html#def-mean) of the values over the whole population:
>
> $${\mathbb{E}\mathopen{}\left[Y\right]\mathclose{}} = \frac{1}{n}\sum_{i=1}^na_i$$

> **NOTE:**
>
> *Proof*. For each possible value $y$ of $Y$, let $n_y$ be the number of units whose value is $y$.
>
> $$\begin{aligned}
> {\mathbb{E}\mathopen{}\left[Y\right]\mathclose{}}
> &= \sum_{y \in \mathcal{R}(Y)} y \cdot\mathbb{P}(Y = y)
> && \text{(definition of expectation)}
> \\&= \sum_{y \in \mathcal{R}(Y)} y \cdot\frac{n_y}{n}
> && \text{(each unit is chosen with probability } 1/n \text{, and } n_y \text{ units have value } y \text{)}
> \\&= \frac{1}{n} \sum_{y \in \mathcal{R}(Y)} \; \sum_{i : a_i = y} a_i
> && \text{(} y \cdot n_y \text{ is the sum of the } n_y \text{ values equal to } y \text{)}
> \\&= \frac{1}{n}\sum_{i=1}^na_i
> && \text{(each unit has exactly one value, so the double sum counts every unit once)}
> \end{aligned}$$
>
> When the values are distinct, every $n_y$ is $1$, and the proposition reduces to [Proposition 1](#prp-mean-expectation).

> **NOTE:**
>
> **Example 2 (The expected fuel economy of a randomly chosen car is the average over all the cars)** Take the 392 cars in the Auto data [described on the limit theorems page](limit-theorems.llms.md#exm-clt-auto) as the whole population. Both code tabs in this example read this site’s copy, [`data/auto.csv`](data/auto.csv). Choose one car [at random](probability-basics.llms.md#def-random-choice), and let $Y$ be its fuel economy (`mpg`, in miles per gallon).
>
> Many cars share a value: the 392 cars have only 127 distinct `mpg` values. So [Proposition 1](#prp-mean-expectation) does not apply, because it needs distinct numbers, but [Proposition 2](#prp-population-mean-expectation) does. The code tabs compute ${\mathbb{E}\mathopen{}\left[Y\right]\mathclose{}}$ in two ways. The first follows the [definition](#def-expectation): it takes the [sum](https://morrison-lab.github.io/mds/algebra-sums.html#def-summation) of each distinct value times the [fraction](https://morrison-lab.github.io/mds/algebra-sums.html#def-fraction) of cars with that value. The second takes the plain [average](https://morrison-lab.github.io/mds/linear-algebra-vectors.html#def-mean) of `mpg` over all the cars.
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
> ``` r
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
> Both computations give ${\mathbb{E}\mathopen{}\left[Y\right]\mathclose{}} =$ 23.45 miles per gallon. So the [expectation](#def-expectation) of the `mpg` of one car [chosen at random](probability-basics.llms.md#def-random-choice) is the [population mean](#def-expectation) `mpg` of all 392 cars. Suppose that you instead draw many cars [at random](probability-basics.llms.md#def-random-choice), with replacement. Then the [average](https://morrison-lab.github.io/mds/linear-algebra-vectors.html#def-mean) of their `mpg` values settles near this number, as [the remark on long-run averages](limit-theorems.llms.md#rem-expectation-long-run-average) explains.

> **NOTE:**
>
> *Remark 1* (The expectation extends the population mean to populations without a finite size). Group the units of a [finite](https://morrison-lab.github.io/mcs/functions.html#def-finite-set) population by their values, as in the proof of [Proposition 2](#prp-population-mean-expectation), so that $n_y$ of the $n$ units have value $y$. Then the [population mean](#def-expectation) is
>
> $$\frac{1}{n}\sum_{i=1}^na_i = \sum_{y} y \cdot\frac{n_y}{n},$$
>
> a [sum](https://morrison-lab.github.io/mds/algebra-sums.html#def-summation) over the distinct values, each weighted by its relative frequency $n_y / n$. For a unit [chosen at random](probability-basics.llms.md#def-random-choice), that relative frequency is the [probability mass function](random-variables.llms.md#def-pmf) of its value: $\mathbb{P}(Y = y) = n_y / n$.
>
> The [definition of expectation](#def-expectation) keeps the [formula](https://morrison-lab.github.io/mcs/expressions-algorithms.html#def-closed-form-expression) but replaces the relative frequencies with [probabilities](probability-basics.llms.md#def-probability): ${\mathbb{E}\mathopen{}\left[X\right]\mathclose{}} = \sum_{x} x \cdot\mathbb{P}(X = x)$. That version no longer needs a population size $n$ to divide by. So it also covers [random variables](random-variables.llms.md#def-random-variable) that no finite population produces:
>
> - a [discrete random variable](random-variables.llms.md#def-discrete-rv) with infinitely many possible values, such as the number of trials before the first success, where the sum has infinitely many terms;
> - a [continuous random variable](random-variables.llms.md#def-continuous-rv), where every single value has probability $0$. There the [density](random-variables.llms.md#def-pdf) takes the place of the relative frequencies. An [integral](https://morrison-lab.github.io/mds/calculus-integration.html#def-riemann-integral) takes the place of the sum: ${\mathbb{E}\mathopen{}\left[X\right]\mathclose{}} = \int x \cdot\mathbb{p}(X = x)\,dx$.
>
> So the [expectation](#def-expectation) is the population mean of a population that may be infinite, described by its [distribution](random-variables.llms.md#def-cdf) rather than by a list of its units.

> **NOTE:**
>
> **Example 3 (Population means of finer and finer grids approach the expectation of a uniform variable)** For a whole number $n \ge 1$, take the [finite](https://morrison-lab.github.io/mcs/functions.html#def-finite-set) population of $n$ evenly spaced values $\frac{1}{n}, \frac{2}{n}, \ldots, \frac{n}{n}$ in the [interval](https://morrison-lab.github.io/mcs/sets.html#def-interval) $(0, 1]$. By [Proposition 2](#prp-population-mean-expectation), the [expectation](#def-expectation) of one value [chosen at random](probability-basics.llms.md#def-random-choice) is the [population mean](#def-expectation):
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
> No finite population has every number in $[0, 1]$ as a unit. Even so, a [random variable](random-variables.llms.md#def-random-variable) $X$ [uniformly distributed](random-variables.llms.md#def-uniform) on $[0, 1]$ has [density](random-variables.llms.md#def-pdf) $\mathbb{p}(X = x) = 1$ there, and [Definition 1](#def-expectation) gives
>
> $$\begin{aligned}
> {\mathbb{E}\mathopen{}\left[X\right]\mathclose{}}
> &= \int_0^1 x \cdot 1 \,dx
> && \text{(definition of expectation, with density } 1 \text{)}
> \\&= \frac{1}{2}
> && \text{(integrate)}
> \end{aligned}$$
>
> That value is the [limit](https://morrison-lab.github.io/mds/calculus-derivatives.html#def-limit) of the finite population means.

> **NOTE:**
>
> *Remark 2* (Expectation is a probability-weighted average). The [expectation](#def-expectation) of a [random variable](random-variables.llms.md#def-random-variable) $X$ is a [weighted average](https://morrison-lab.github.io/mds/linear-algebra-vectors.html#def-weighted-average) of the values of $X$, and the probabilities are the [weights](https://morrison-lab.github.io/mds/linear-algebra-vectors.html#def-weight).
>
> - A [discrete random variable](random-variables.llms.md#def-discrete-rv) has a [sum](https://morrison-lab.github.io/mds/algebra-sums.html#def-summation) over its possible values. Each value $x$ is multiplied by its weight $\mathbb{P}(X=x)$, and the products are added. The weights are non-negative and add to $1$.
> - A [continuous random variable](random-variables.llms.md#def-continuous-rv) has an [integral](https://morrison-lab.github.io/mds/calculus-integration.html#def-riemann-integral) over its possible values. Each value $x$ is multiplied by its weight, the [density](random-variables.llms.md#def-pdf) $\mathbb{p}(X=x)$, and the products are accumulated. The density is non-negative and integrates to $1$.
>
> As [Proposition 1](#prp-mean-expectation) shows, the [mean](https://morrison-lab.github.io/mds/linear-algebra-vectors.html#def-mean) of $n$ numbers is the special case with every weight equal to $1/n$.
>
> A value with a larger [probability](probability-basics.llms.md#def-probability) counts for more in the expectation. The expectation is the balance point of the possible values: the point where a ruler would balance if each value $x$ carried a weight proportional to $\mathbb{P}(X=x)$.

> **NOTE:**
>
> **Example 4 (Expectation of a fair die roll)** Let $Y$ be the result of a fair die roll, so the [range](random-variables.llms.md#def-range) is $\mathcal{R}(Y) ={\mathopen{}\left\{1, 2, 3, 4, 5, 6\right\}\mathclose{}}$ and $\mathbb{P}(Y=y) = 1/6$ for each $y$ in the range. Every value has the same weight, so the [expectation](#def-expectation) is the ordinary [mean](https://morrison-lab.github.io/mds/linear-algebra-vectors.html#def-mean) of $1, \ldots, 6$:
>
> $$\begin{aligned}
> {\mathbb{E}\mathopen{}\left[Y\right]\mathclose{}}
> &= \sum_{y \in {\mathopen{}\left\{1, 2, 3, 4, 5, 6\right\}\mathclose{}}} y \cdot\mathbb{P}(Y=y)
> && \text{(definition of expectation for discrete r.v.)}\\
> &= \mathopen{}\left(1 + 2 + 3 + 4 + 5 + 6\right)\mathclose{} \cdot\frac{1}{6}
> && \text{(every weight is } 1/6 \text{)}\\
> &= \frac{21}{6}
> && \text{(add)}\\
> &= 3.5
> && \text{(divide)}
> \end{aligned}$$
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
> **Example 5 (The standard Cauchy distribution has no expectation)** Let $X$ have the standard Cauchy distribution, with density $\mathbb{p}(X=x) = \frac{1}{\pi(1 + x^2)}$ for every real $x$. For $x \ge 0$, $\frac{1}{2\pi}\log(1 + x^2)$ is an antiderivative of $\mathopen{}\left|x\right|\mathclose{} \cdot\frac{1}{\pi(1 + x^2)} = \frac{x}{\pi(1 + x^2)}$, and for $x \le 0$, $-\frac{1}{2\pi}\log(1 + x^2)$ is an antiderivative of $\mathopen{}\left|x\right|\mathclose{} \cdot\frac{1}{\pi(1 + x^2)} = \frac{-x}{\pi(1 + x^2)}$. So, integrating over each half-line:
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
> Both halves diverge, so $\int_{-\infty}^{\infty} \mathopen{}\left|x\right|\mathclose{} \cdot\frac{1}{\pi(1 + x^2)}\,dx$ diverges, and by [Definition 1](#def-expectation), $X$ has no expectation.

> **NOTE:**
>
> **Theorem 1 (Expectation of the Bernoulli distribution)** If $X \sim \operatorname{Ber}(\pi)$ ([Bernoulli distribution](random-variables.llms.md#def-bernoulli)), that is, $\mathbb{P}(X = 1) = \pi$ and $\mathbb{P}(X = 0) = 1 - \pi$, then:
>
> $${\mathbb{E}\mathopen{}\left[X\right]\mathclose{}} = \pi$$

> **NOTE:**
>
> *Proof*. $$\begin{aligned}
> {\mathbb{E}\mathopen{}\left[X\right]\mathclose{}}
> &= \sum_{x\in \mathcal{R}(X)} x \cdot\mathbb{P}(X=x) && \text{(definition of expectation for discrete r.v.)}
> \\&= \sum_{x\in {\mathopen{}\left\{0,1\right\}\mathclose{}}} x \cdot\mathbb{P}(X=x) && \text{(range of Bernoulli r.v. is } \{0, 1\} \text{)}
> \\&= \mathopen{}\left(0 \cdot\mathbb{P}(X=0)\right)\mathclose{} + \mathopen{}\left(1 \cdot\mathbb{P}(X=1)\right)\mathclose{} && \text{(expand sum over } x = 0 \text{ and } x = 1 \text{)}
> \\&= \mathopen{}\left(0 \cdot(1-\pi)\right)\mathclose{} + \mathopen{}\left(1 \cdot\pi\right)\mathclose{} && \text{(substitute Bernoulli PMF values)}
> \\&= 0 + \pi&& \text{(multiplication by 0 and 1)}
> \\&= \pi&& \text{(addition of 0)}
> \end{aligned}$$

> **NOTE:**
>
> **Theorem 2 (Expectation of time-to-event variables)** If $T$ is a non-negative random variable with [survival function](random-variables.llms.md#def-surv-fn) $\mathbb{S}(t)$ and a defined expectation, then:
>
> $${\mathbb{E}\mathopen{}\left[T\right]\mathclose{}} = \int_{t=0}^{\infty} \mathbb{S}(t)\,dt$$

> **NOTE:**
>
> *Proof*. We prove the continuous case, in which $T$ has a density $\mathbb{f}$. The integrand $\mathbb{f}(u) \cdot{\mathbb{1}\mathopen{}\left(0 \le t \le u\right)\mathclose{}}$ is non-negative on $[0, \infty) \times [0, \infty)$, so Tonelli’s theorem (the non-negative case of the [Fubini–Tonelli theorem](https://morrison-lab.github.io/mds/calculus-double-integrals.html#thm-fubini-tonelli); Billingsley [\[2\]](#ref-billingsley1995probability), Theorem 18.3) lets us exchange the order of integration:
>
> $$\begin{aligned}
> {\mathbb{E}\mathopen{}\left[T\right]\mathclose{}}
> &= \int_{u=0}^{\infty} u\,\mathbb{f}(u)\,du
> && \text{(definition of expectation; } T \ge 0 \text{)}\\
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
> \end{aligned}$$
>
> Every step also holds when $\int_{u=0}^{\infty} u\,\mathbb{f}(u)\,du$ is infinite, because Tonelli’s theorem needs only a non-negative integrand; so $\int_{t=0}^{\infty} \mathbb{S}(t)\,dt$ is finite exactly when ${\mathbb{E}\mathopen{}\left[T\right]\mathclose{}}$ is defined.
>
> See [\[3\]](#ref-statproofbook:mean-nnrvar) for an alternative presentation of this proof.

> **NOTE:**
>
> **Example 6 (Mean of an exponential random variable via survival function)** Let $T$ be [exponential](random-variables.llms.md#def-exponential) with rate ${\lambda}> 0$, so $\mathbb{S}(t) = \text{e}^{-{\lambda}t}$ for $t \ge 0$, as computed on the [random variables page](random-variables.llms.md#exm-exp-survfn). By [Theorem 2](#thm-surv-mean):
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
> **Definition 2 (Expectation of a random matrix)** For a random matrix $\mathbf{A}$ of size $m \times n$ with $(i,j)$-th element $A_{ij}$, the **expectation** $\mathbb{E}\mathbf{A}$ is the $m \times n$ matrix whose $(i,j)$-th element is ${\mathbb{E}\mathopen{}\left[A_{ij}\right]\mathclose{}}$:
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
> **Example 7 (Expectation of a random vector of coin flips)** For the two fair coin flips in [the independence page’s example](independence.llms.md#exm-indpt), the random vector $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{X}}\vphantom{X}}= {(X_1, X_2)}^{\top}$ is a $2 \times 1$ random matrix, and:
>
> $$\mathbb{E}\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{X}}\vphantom{X}}= \begin{pmatrix}{\mathbb{E}\mathopen{}\left[X_1\right]\mathclose{}} \\ {\mathbb{E}\mathopen{}\left[X_2\right]\mathclose{}}\end{pmatrix} = \begin{pmatrix}1/2 \\ 1/2\end{pmatrix}$$
>
> since each $X_i$ is Bernoulli with $\pi= 1/2$ ([Theorem 1](#thm-bernoulli-mean)).

> **NOTE:**
>
> **Theorem 3 (Law of the Unconscious Statistician (LOTUS))** **Discrete case.** For any function $g$ of a *discrete* random variable $X$ [\[4\]](#ref-wikipedia_law_of_the_unconscious_statistician):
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
> \\&= \sum_{y \in \mathcal{R}(Y)} y \cdot\mathbb{P}(Y=y) && \text{(definition of expectation for discrete r.v.)}
> \\&= \sum_{y \in \mathcal{R}(Y)} y \cdot\sum_{\substack{x \in \mathcal{R}(X) \\ g(x) = y}} \mathbb{P}(X=x) && \text{(countable additivity over the disjoint events } \{X = x\} \text{)}
> \\&= \sum_{y \in \mathcal{R}(Y)} \sum_{\substack{x \in \mathcal{R}(X) \\ g(x) = y}} y \cdot\mathbb{P}(X=x) && \text{(distribute } y \text{ into the inner sum)}
> \\&= \sum_{y \in \mathcal{R}(Y)} \sum_{\substack{x \in \mathcal{R}(X) \\ g(x) = y}} g(x) \cdot\mathbb{P}(X=x) && \text{(} y = g(x) \text{ for every term of the inner sum)}
> \\&= \sum_{x \in \mathcal{R}(X)} g(x) \cdot\mathbb{P}(X=x) && \text{(the groups partition } \mathcal{R}(X) \text{)}
> \end{aligned}$$
>
> The last step regroups a possibly infinite sum, which is valid because ${\mathbb{E}\mathopen{}\left[g(X)\right]\mathclose{}}$ is defined only when the sum converges absolutely.
>
> We prove the case of a [continuous random variable](random-variables.llms.md#def-continuous-rv) $X$ and a [function](https://morrison-lab.github.io/mcs/functions.html#def-function) $g$ that is strictly increasing and continuously [differentiable on](https://morrison-lab.github.io/mds/calculus-derivatives.html#def-differentiable) $\mathcal{R}(X)$, with [inverse function](https://morrison-lab.github.io/mcs/functions.html#def-inverse-function) $h = {\mathopen{}\left(g\right)\mathclose{}}^{-1}$. Let $Y = g(X)$. Because $g$ is strictly increasing, $\{Y \le y\} = \{X \le h(y)\}$, so the [CDF](random-variables.llms.md#def-cdf) of $Y$ is $\Pr(Y \le y) = \Pr(X \le h(y))$. Differentiating with the chain rule gives the [density](random-variables.llms.md#def-pdf) of $Y$: $\mathbb{p}(Y=y) = \mathbb{p}(X=h(y)) \cdot h'(y)$.
>
> $$\begin{aligned}
> {\mathbb{E}\mathopen{}\left[g(X)\right]\mathclose{}}
> &= {\mathbb{E}\mathopen{}\left[Y\right]\mathclose{}} && \text{(substitution } Y = g(X) \text{)}
> \\&= \int y \cdot\mathbb{p}(Y=y)\,dy && \text{(definition of expectation for continuous r.v.)}
> \\&= \int y \cdot\mathbb{p}(X=h(y)) \cdot h'(y)\,dy && \text{(density of } Y \text{)}
> \\&= \int g(x) \cdot\mathbb{p}(X=x)\,dx && \text{(substitute } y = g(x) \text{, so } h(y) = x \text{ and } h'(y)\,dy = dx \text{)}
> \end{aligned}$$
>
> Each [integral](https://morrison-lab.github.io/mds/calculus-integration.html#def-riemann-integral) runs over the [range of](random-variables.llms.md#def-range) its variable, and $g$ carries $\mathcal{R}(X)$ onto $\mathcal{R}(Y)$. For a strictly decreasing $g$, the same calculation holds with $\Pr(Y \le y) = \Pr(X \ge h(y))$ and $\mathopen{}\left|h'(y)\right|\mathclose{}$ in place of $h'(y)$.

> **NOTE:**
>
> *Remark*. LOTUS says that to compute ${\mathbb{E}\mathopen{}\left[g(X)\right]\mathclose{}}$, we do not need to first find the distribution of $g(X)$; we can compute the expectation directly using the distribution of $X$. The proof for a [continuous random variable](random-variables.llms.md#def-continuous-rv) follows the same plan, weighted by its [density](random-variables.llms.md#def-pdf). The proof above covers a strictly monotone, continuously [differentiable](https://morrison-lab.github.io/mds/calculus-derivatives.html#def-differentiable) $g$; a fully general proof needs the change-of-variables theorem for integrals against a pushforward measure — approximating $g$ by simple functions and passing to the limit — which is beyond this page’s scope [\[2\]](#ref-billingsley1995probability), [\[5\]](#ref-gut2013), [\[6\]](#ref-CaseBerg01), [\[7\]](#ref-wp:lotus).

> **NOTE:**
>
> **Example 8 (Expected value of** $X^2$ for a Bernoulli variable) Let $X \sim \operatorname{Ber}(\pi)$. By LOTUS ([Theorem 3](#thm-lotus), discrete case):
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
> **Example 9 (Expected value of** $X^2$ for a Uniform(0,1) variable) Let $X \sim \text{Uniform}(0,1)$ ([uniform distribution](random-variables.llms.md#def-uniform)), so $\mathbb{p}(X=x) = 1$ for $x \in [0,1]$. By LOTUS ([Theorem 3](#thm-lotus), continuous case):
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
> && \text{(definition of expectation)}
> \end{aligned}$$
>
> Splitting and exchanging the sums is valid because the sums converge absolutely, since $\mathopen{}\left|ax + by + c\right|\mathclose{} \le \mathopen{}\left|a\right|\mathclose{}\mathopen{}\left|x\right|\mathclose{} + \mathopen{}\left|b\right|\mathclose{}\mathopen{}\left|y\right|\mathclose{} + \mathopen{}\left|c\right|\mathclose{}$ and ${\mathbb{E}\mathopen{}\left[X\right]\mathclose{}}$ and ${\mathbb{E}\mathopen{}\left[Y\right]\mathclose{}}$ are defined.
>
> Beyond the discrete case, this proof does not carry over by replacing sums with integrals. That replacement would need a joint density for $(X, Y)$, and some pairs have none: if $X$ is continuous, the pair $(X, X)$ has no joint density. In general, expectation is an integral against the probability measure, and the theorem is the linearity of that (Lebesgue) integral [\[2\]](#ref-billingsley1995probability), which is beyond these notes’ scope.

> **NOTE:**
>
> **Example 10 (Expected total of two dice)** Let $X$ and $Y$ be the results of two six-sided die rolls. Each has expectation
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
> **Corollary 1 (Expectation of a linear function of one random variable)** For a random variable $X$ with a defined expectation, and constants $a$ and $c$:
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
> && \text{(definition of expectation)} \\
> &= a{\mathbb{E}\mathopen{}\left[X\right]\mathclose{}} + c \cdot 1
> && \text{(a density integrates to 1)} \\
> &= a{\mathbb{E}\mathopen{}\left[X\right]\mathclose{}} + c
> && \text{(simplify)}
> \end{aligned}$$
>
> Splitting the integral is valid because both pieces converge absolutely: the first because ${\mathbb{E}\mathopen{}\left[X\right]\mathclose{}}$ is defined, and the second because its integrand is a non-negative density.

> **NOTE:**
>
> **Example 11 (Expectation of a rescaled uniform variable)** Let $X \sim \text{Uniform}(0,1)$, so
>
> $$\begin{aligned}
> {\mathbb{E}\mathopen{}\left[X\right]\mathclose{}} &= \int_0^1 x\,dx \\
> &= \tfrac{1}{2}.
> \end{aligned}$$
>
> By [Corollary 1](#cor-linearity-affine) with $a = 2$ and $c = 1$:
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
> **Example 12 (Expected total of five dice)** Let $X_1, \ldots, X_5$ be the [outcomes](probability-basics.llms.md#def-experiment-outcome) of five rolls of a fair die. Each roll has [expectation](expectation.llms.md#def-expectation) ${\mathbb{E}\mathopen{}\left[X_i\right]\mathclose{}} = 3.5$. Applying [Lemma 1](#lem-linearity-finite-sum) with every $a_i = 1$ gives the expected total:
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

# 1 Conditional expectations

> **NOTE:**
>
> **Definition 3 (Conditional expectation)** **Discrete case.** Let $X$ and $Y$ be jointly distributed discrete random variables. The **conditional expectation** of $Y$ given $X = x$, using the [conditional PMF](random-variables.llms.md#def-cond-pmf), is [\[8\]](#ref-wikipedia_conditional_expectation):
>
> $${\mathbb{E}\mathopen{}\left[Y \mid X = x\right]\mathclose{}} \stackrel{\text{def}}{=}\sum_{y \in \mathcal{R}(Y)} y \cdot\mathbb{P}(Y = y \mid X = x)$$
>
> **Continuous case.** Let $X$ and $Y$ be jointly distributed continuous random variables. The **conditional expectation** of $Y$ given $X = x$, using the [conditional PDF](random-variables.llms.md#def-cond-pdf), is:
>
> $${\mathbb{E}\mathopen{}\left[Y \mid X = x\right]\mathclose{}} \stackrel{\text{def}}{=}\int_{y \in \mathcal{R}(Y)} y \cdot\mathbb{p}(Y = y \mid X = x)\, dy$$

> **NOTE:**
>
> **Example 13 (Conditional expectation from real trial and birthweight data)**  
>
> **Discrete case.** Continuing the [vaccine trial example](random-variables.llms.md#exm-cond-pmf), score the vaccine trial’s response levels $\text{small} = 1$, $\text{moderate} = 2$, $\text{large} = 3$. The [conditional PMF](random-variables.llms.md#def-cond-pmf) of $Y$ given $X = \text{placebo}$, from the [vaccine trial example](random-variables.llms.md#exm-cond-pmf), is:
>
> $$\begin{aligned}
> \mathbb{P}(Y = \text{small} \mid X = \text{placebo}) &= \tfrac{25}{38}
> \\
> \mathbb{P}(Y = \text{moderate} \mid X = \text{placebo}) &= \tfrac{8}{38}
> \\
> \mathbb{P}(Y = \text{large} \mid X = \text{placebo}) &= \tfrac{5}{38}
> \end{aligned}$$
>
> so:
>
> $$\begin{aligned}
> {\mathbb{E}\mathopen{}\left[Y \mid X = \text{placebo}\right]\mathclose{}}
> &= 1 \cdot\tfrac{25}{38}
> + 2 \cdot\tfrac{8}{38}
> + 3 \cdot\tfrac{5}{38}
> && \text{(definition of conditional expectation)}
> \\&= \frac{56}{38}
> && \text{(common denominator)}
> \\&\approx 1.47
> && \text{(divide)}
> \end{aligned}$$
>
> **Continuous case.** Continuing the [birthweight example](random-variables.llms.md#exm-cond-pdf), $Y \mid X = 40 \sim {\operatorname{N}\mathopen{}\left(3136.15,\, 188.37^2\right)\mathclose{}}$. The mean of a normal distribution is its location parameter (Casella and Berger [\[6\]](#ref-CaseBerg01)), so integrating $y$ against this conditional density gives:
>
> $$\begin{aligned}
> {\mathbb{E}\mathopen{}\left[Y \mid X = 40\right]\mathclose{}}
> &= \int_{-\infty}^{\infty} y \cdot\mathbb{p}(Y=y \mid X=40)\,dy
> && \text{(definition of conditional expectation)}
> \\&= 3136.15 \text{ g}
> && \text{(the mean of a normal distribution is its location parameter)}
> \end{aligned}$$
>
> matching the fitted regression line’s prediction at $x=40$ weeks exactly, as expected since the conditional mean of a bivariate normal *is* the linear regression of $Y$ on $X$.

> **NOTE:**
>
> **Definition 4 (Conditional expectation: mixed case)** Suppose exactly one of $X, Y$ is discrete and the other is continuous, with [joint density-mass function](random-variables.llms.md#def-joint-density-mass) $\mathbb{p}(X = x,\, Y = y)$.
>
> $X$ discrete, $Y$ continuous. Here $\mathbb{p}(X=x,\,Y=y)$ is, for each fixed $x$, a probability density in $y$, with $\int_{y \in \mathcal{R}(Y)} \mathbb{p}(X=x,\,Y=y)\,dy = \mathbb{P}(X=x)$. The conditional PDF of $Y$ given $X = x$ (for values of $x$ with $\mathbb{P}(X = x) > 0$) is:
>
> $$\mathbb{p}(Y = y \mid X = x) \stackrel{\text{def}}{=}\frac{\mathbb{p}(X = x,\, Y = y)}{\mathbb{P}(X = x)}$$
>
> and the conditional expectation of $Y$ given $X = x$ is:
>
> $${\mathbb{E}\mathopen{}\left[Y \mid X = x\right]\mathclose{}} \stackrel{\text{def}}{=}\int_{y \in \mathcal{R}(Y)} y \cdot\mathbb{p}(Y = y \mid X = x)\, dy$$
>
> $X$ continuous, $Y$ discrete. Here $\mathbb{p}(X=x,\,Y=y)$ is, for each fixed $y$, a probability density in $x$, and $\sum_{y \in \mathcal{R}(Y)} \mathbb{p}(X=x,\,Y=y) = \mathbb{p}(X=x)$ is a density of $X$. The conditional PMF of $Y$ given $X = x$ (for values of $x$ with $\mathbb{p}(X = x) > 0$) is:
>
> $$\mathbb{P}(Y = y \mid X = x) \stackrel{\text{def}}{=}\frac{\mathbb{p}(X = x,\, Y = y)}{\mathbb{p}(X = x)}$$
>
> and the conditional expectation of $Y$ given $X = x$ is:
>
> $${\mathbb{E}\mathopen{}\left[Y \mid X = x\right]\mathclose{}} \stackrel{\text{def}}{=}\sum_{y \in \mathcal{R}(Y)} y \cdot\mathbb{P}(Y = y \mid X = x)$$

> **NOTE:**
>
> **Example 14 (Conditional expectation, one discrete variable and one continuous variable)** $X$ discrete, $Y$ continuous. The `plasma` dataset in the `dobson` package (Dobson and Barnett [\[9\]](#ref-dobson4e), Table 6.25) records plasma inorganic phosphate levels (mg/dL) one hour after a glucose tolerance test, for hyperinsulinemic obese (`H-O`) and control (`C`) participants. Let $X$ be group and $Y$ be phosphate level.
>
> Show code
>
> ``` r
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
> By [Definition 4](#def-cond-mixed), since the mean of a normal distribution is its location parameter:
>
> $${\mathbb{E}\mathopen{}\left[Y \mid X = \text{H-O}\right]\mathclose{}} = 3.95 \text{ mg/dL}, \qquad
>   {\mathbb{E}\mathopen{}\left[Y \mid X = \text{C}\right]\mathclose{}} = 2.78 \text{ mg/dL}$$
>
> $X$ continuous, $Y$ discrete. The `senility` dataset in the `dobson` package (Dobson and Barnett [\[9\]](#ref-dobson4e), Table 7.8) records, for 54 elderly people, a WAIS (Wechsler Adult Intelligence Scale) score and whether symptoms of senility were present. Let $X$ be WAIS score and $Y$ indicate senility symptoms.
>
> Show code
>
> ``` r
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
> By [Definition 4](#def-cond-mixed), since $Y \mid X=x$ is Bernoulli:
>
> $$\begin{aligned}
> {\mathbb{E}\mathopen{}\left[Y \mid X = x\right]\mathclose{}} &= 0 \cdot\mathbb{P}(Y=0 \mid X=x) + 1 \cdot\mathbb{P}(Y=1 \mid X=x)
> && \text{(definition of conditional expectation, mixed case)}
> \\&= \mathbb{P}(Y=1 \mid X=x)
> && \text{(simplify)}
> \\&= \frac{1}{1 + \text{e}^{-(2.4040 - 0.3235\, x)}}
> && \text{(invert the logit)}
> \end{aligned}$$
>
> Show code
>
> ``` r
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

> **NOTE:**
>
> **Definition 5 (Conditional expectation function)** The **conditional expectation function** ${\mathbb{E}\mathopen{}\left[Y \mid X\right]\mathclose{}}$ is the function (and hence random variable) of $X$ obtained by evaluating ${\mathbb{E}\mathopen{}\left[Y \mid X = x\right]\mathclose{}}$ at $X$; specifically, ${\mathbb{E}\mathopen{}\left[Y \mid X\right]\mathclose{}} = g(X)$ where $g(x) \stackrel{\text{def}}{=}{\mathbb{E}\mathopen{}\left[Y \mid X = x\right]\mathclose{}}$.

> **NOTE:**
>
> **Example 15 (The conditional expectation function of the birthweight model)**  
>
> Continuing the [birthweight example](random-variables.llms.md#exm-cond-pdf) and [Example 13](#exm-cond-expectation), $(X, Y)$ (gestational age, birthweight) is modeled as bivariate normal. The general form of the [conditional mean](#def-cond-expectation-function) derived in the [birthweight example](random-variables.llms.md#exm-cond-pdf), evaluated at an arbitrary $x$ instead of just $x=40$, gives the conditional expectation function directly:
>
> $$\begin{aligned}
> g(x) &= \mu_Y + \rho\frac{\sigma_Y}{\sigma_X}(x-\mu_X)
> \\&= -1484.9846 + 115.5283\, x
> \end{aligned}$$
>
> which is exactly the fitted regression line (the general algebraic identity $\mu_Y + \rho\frac{\sigma_Y}{\sigma_X}(x-\mu_X) = \mathopen{}\left(\mu_Y - \rho\frac{\sigma_Y}{\sigma_X}\mu_X\right)\mathclose{} + \rho\frac{\sigma_Y}{\sigma_X}x$ is what makes the bivariate-normal conditional mean linear in $x$). As a check, evaluating at $x = 40$ recovers [Example 13](#exm-cond-expectation)’s result:
>
> $$g(40) = -1484.9846 + 115.5283 \times 40 = 3136.15 \text{ g}$$

> **NOTE:**
>
> **Definition 6 (Conditional expectation of a function of** $X$ and $Y$) Let $X$ and $Y$ be jointly distributed random variables, $h$ a function of two arguments, and $x$ a value at which the [conditional PMF](random-variables.llms.md#def-cond-pmf), the [conditional PDF](random-variables.llms.md#def-cond-pdf), or the [mixed-case conditional density](#def-cond-mixed) of $Y$ given $X = x$ is defined. The **conditional expectation** of $h(X, Y)$ given $X = x$ is, for discrete $Y$:
>
> $${\mathbb{E}\mathopen{}\left[h(X, Y) \mid X = x\right]\mathclose{}} \stackrel{\text{def}}{=}\sum_{y \in \mathcal{R}(Y)} h(x, y) \cdot\mathbb{P}(Y = y \mid X = x)$$
>
> and for continuous $Y$:
>
> $${\mathbb{E}\mathopen{}\left[h(X, Y) \mid X = x\right]\mathclose{}} \stackrel{\text{def}}{=}\int_{y \in \mathcal{R}(Y)} h(x, y) \cdot\mathbb{p}(Y = y \mid X = x)\,dy$$
>
> when the sum or integral converges absolutely. Evaluating this function of $x$ at $X$ gives the random variable ${\mathbb{E}\mathopen{}\left[h(X, Y) \mid X\right]\mathclose{}}$.

> **NOTE:**
>
> **Example 16 (The second flip, given the first)** In the [joint PMF of two coin flips](random-variables.llms.md#exm-joint-pmf), write $X$ for the first flip and $Y$ for the total number of heads. Given $X = 1$, $Y$ is $1$ or $2$ with conditional probability $1/2$ each, and $Y - X$ is the second flip. With $h(x, y) = (y - x)^2$:
>
> $$\begin{aligned}
> {\mathbb{E}\mathopen{}\left[(Y - X)^2 \mid X = 1\right]\mathclose{}}
> &= (1 - 1)^2 \cdot\tfrac{1}{2} + (2 - 1)^2 \cdot\tfrac{1}{2}
> && \text{(definition, with } x = 1 \text{)} \\
> &= 0 + \tfrac{1}{2}
> && \text{(evaluate each term)} \\
> &= \tfrac{1}{2}
> && \text{(add)}
> \end{aligned}$$

> **NOTE:**
>
> **Corollary 2 (With** $h(x, y) = y$, the general definition gives ${{\mathbb{E}\mathopen{}\left[Y \mid X = x\right]\mathclose{}}}$) For jointly distributed $X$ and $Y$ and $h(x, y) = y$, [Definition 6](#def-cond-expectation-general) gives the conditional expectation of $Y$ given $X = x$ from [Definition 3](#def-cond-expectation) (when $X$ and $Y$ are both discrete or both continuous) or from [Definition 4](#def-cond-mixed) (when one is discrete and the other continuous):
>
> $${\mathbb{E}\mathopen{}\left[h(X, Y) \mid X = x\right]\mathclose{}} = {\mathbb{E}\mathopen{}\left[Y \mid X = x\right]\mathclose{}}$$

> **NOTE:**
>
> *Proof*. For discrete $Y$:
>
> $$\begin{aligned}
> {\mathbb{E}\mathopen{}\left[h(X, Y) \mid X = x\right]\mathclose{}}
> &= \sum_{y \in \mathcal{R}(Y)} h(x, y) \cdot\mathbb{P}(Y = y \mid X = x)
> && \text{(conditional expectation of a function, discrete } Y \text{)} \\
> &= \sum_{y \in \mathcal{R}(Y)} y \cdot\mathbb{P}(Y = y \mid X = x)
> && \text{(} h(x, y) = y \text{)} \\
> &= {\mathbb{E}\mathopen{}\left[Y \mid X = x\right]\mathclose{}}
> && \text{(conditional expectation, discrete } Y \text{)}
> \end{aligned}$$
>
> The last step is [Definition 3](#def-cond-expectation) when $X$ is discrete and [Definition 4](#def-cond-mixed) when $X$ is continuous. For continuous $Y$, the same steps hold with integrals over $y$ in place of the sums and $\mathbb{p}(Y = y \mid X = x)$ in place of $\mathbb{P}(Y = y \mid X = x)$.

> **NOTE:**
>
> **Theorem 6 (Conditional LOTUS, discrete case)** Let $X$ and $Y$ be jointly distributed discrete random variables, $h$ a function of two arguments, $W \stackrel{\text{def}}{=}h(X, Y)$, and $x$ a value with $\mathbb{P}(X = x) > 0$. Then $W$ is discrete, and ${\mathbb{E}\mathopen{}\left[h(X, Y) \mid X = x\right]\mathclose{}}$ from [Definition 6](#def-cond-expectation-general) equals ${\mathbb{E}\mathopen{}\left[W \mid X = x\right]\mathclose{}}$ from [Definition 3](#def-cond-expectation), with one sum converging absolutely exactly when the other does.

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
> && \text{(conditional expectation of } W \text{)} \\
> &= \sum_{w \in \mathcal{R}(W)} w \cdot\sum_{\substack{y \in \mathcal{R}(Y) \\ h(x, y) = w}} \mathbb{P}(Y = y \mid X = x)
> && \text{(the display above)} \\
> &= \sum_{w \in \mathcal{R}(W)} \sum_{\substack{y \in \mathcal{R}(Y) \\ h(x, y) = w}} w \cdot\mathbb{P}(Y = y \mid X = x)
> && \text{(distribute } w \text{ into the inner sum)} \\
> &= \sum_{w \in \mathcal{R}(W)} \sum_{\substack{y \in \mathcal{R}(Y) \\ h(x, y) = w}} h(x, y) \cdot\mathbb{P}(Y = y \mid X = x)
> && \text{(} w = h(x, y) \text{ for every term of the inner sum)} \\
> &= \sum_{y \in \mathcal{R}(Y)} h(x, y) \cdot\mathbb{P}(Y = y \mid X = x)
> && \text{(the groups contain every non-zero term once)} \\
> &= {\mathbb{E}\mathopen{}\left[h(X, Y) \mid X = x\right]\mathclose{}}
> && \text{(conditional expectation of a function of } X \text{ and } Y \text{)}
> \end{aligned}$$
>
> The same steps with $\mathopen{}\left|w\right|\mathclose{}$ and $\mathopen{}\left|h(x, y)\right|\mathclose{}$ in place of $w$ and $h(x, y)$ regroup a sum of non-negative terms, which is valid whether or not it converges, so one sum converges absolutely exactly when the other does, and then the regrouping above is valid too.

> **NOTE:**
>
> *Remark*. [Definition 6](#def-cond-expectation-general) is the conditional version of [LOTUS](#thm-lotus): for discrete $X$, it is LOTUS applied under the probability measure $\Pr(\cdot \mid X = x)$, and by [Theorem 6](#thm-cond-lotus), results about ${\mathbb{E}\mathopen{}\left[W \mid X\right]\mathclose{}}$ apply to it. $Y$ can also be a pair $(Y, Z)$, with the sum or integral taken over both.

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
> && \text{(definition of conditional expectation)} \\
> &= a \sum_{y \in \mathcal{R}(Y)} h_1(x, y) \cdot\mathbb{P}(Y = y \mid X = x) + b \sum_{y \in \mathcal{R}(Y)} h_2(x, y) \cdot\mathbb{P}(Y = y \mid X = x)
> && \text{(distribute the sum over the terms; factor out the constants)} \\
> &= a{\mathbb{E}\mathopen{}\left[h_1(X, Y) \mid X = x\right]\mathclose{}} + b{\mathbb{E}\mathopen{}\left[h_2(X, Y) \mid X = x\right]\mathclose{}}
> && \text{(definition of conditional expectation)}
> \end{aligned}$$
>
> Splitting the sum is valid because both sums converge absolutely. For continuous $Y$, the same steps hold with integrals over $y$ in place of the sums, by linearity of the integral: unlike [Theorem 4](#thm-linearity-expectation), only one variable, $y$, is integrated, against one conditional density.

> **NOTE:**
>
> **Example 17 (Linearity, given the first flip)** Continuing [Example 16](#exm-cond-expectation-general), given $X = 1$, $Y$ is $1$ or $2$ with probability $1/2$ each, so ${\mathbb{E}\mathopen{}\left[Y \mid X = 1\right]\mathclose{}} = 3/2$ and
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
> && \text{(definition of conditional expectation)} \\
> &= g(x) \sum_{y \in \mathcal{R}(Y)} h(x, y) \cdot\mathbb{P}(Y = y \mid X = x)
> && \text{(} g(x) \text{ does not depend on } y \text{)} \\
> &= g(x) \cdot{\mathbb{E}\mathopen{}\left[h(X, Y) \mid X = x\right]\mathclose{}}
> && \text{(definition of conditional expectation)}
> \end{aligned}$$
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
> **Example 18 (Taking out the first flip)** Continuing [Example 17](#exm-cond-linearity), with $g(x) = x$ and $h(x, y) = y$:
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

# 2 Fubini–Tonelli for expectations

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
> *Solution*. Treating $(X, Y)$ as a single discrete random object taking one of the four values $(0,0)$, $(0,1)$, $(1,0)$, $(1,1)$, LOTUS ([Theorem 3](#thm-lotus)) applied to $g(x, y) = x + y$ gives directly:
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
> > ``` r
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
> > Figure 1: Joint probability mass function $\mathbb{P}(X = x, Y = y)$. Marginal totals: $\mathbb{P}(X = 0) = 0.5$, $\mathbb{P}(X = 1) = 0.5$, $\mathbb{P}(Y = 0) = 0.3$, $\mathbb{P}(Y = 1) = 0.7$.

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
> **Theorem 9 (Fubini–Tonelli theorem, measure-theoretic form)** Let $\mu_1$ and $\mu_2$ be $\sigma$-finite [measures](https://morrison-lab.github.io/mds/measures.html#def-measure) on $\sigma$-algebras of subsets of sets $S_1$ and $S_2$, and let $f$ be a measurable function on $S_1 \times S_2$. If either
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
> *Remark*. For expectations, we use this measure-theoretic form of the [Fubini–Tonelli theorem](https://morrison-lab.github.io/mds/calculus-double-integrals.html#thm-fubini-tonelli), which lets us exchange the order of integration (or summation) over a [product](https://morrison-lab.github.io/mcs/sets.html#def-cartesian-product) of $\sigma$-finite [measure spaces](https://morrison-lab.github.io/mds/measures.html#def-measure-space), provided the integrand is non-negative (Tonelli) or absolutely integrable (Fubini). Its proof is beyond these notes’ scope [\[2\]](#ref-billingsley1995probability), Theorem 18.3. Lebesgue measure on the real line and [counting measure](https://morrison-lab.github.io/mds/measures.html#def-counting-measure) on a countable set are both $\sigma$-finite, which gives the theorem a form stated in terms of a joint distribution.

> **NOTE:**
>
> **Corollary 3 (Joint-distribution form (without independence; corollary of Fubini–Tonelli))** Let $(X, Y)$ be jointly distributed random variables whose joint distribution has a density $f_{X,Y}$ with respect to a product of $\sigma$-finite reference measures $\mu_X \otimes \mu_Y$ on $\mathcal{R}(X) \times \mathcal{R}(Y)$, and let $h : \mathcal{R}(X) \times \mathcal{R}(Y) \to \mathbb{R}$ be measurable. If either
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
> *Proof*. Apply [Theorem 9](#thm-fubini-tonelli-measure) with $\mu_1 = \mu_X$ and $\mu_2 = \mu_Y$ to the integrand $h(x,y)\,f_{X,Y}(x,y)$ on $\mathcal{R}(X) \times \mathcal{R}(Y)$. Lebesgue measure and counting measure on a countable set are each $\sigma$-finite, so $\mu_X \otimes \mu_Y$ is $\sigma$-finite in all three cases. The relevant condition is (a) when $h \ge 0$ and (b) when ${\mathbb{E}\mathopen{}\left[\mathopen{}\left|h(X, Y)\right|\mathclose{}\right]\mathclose{}} < \infty$. Independence is not required. When $X$ and $Y$ are independent, $f_{X,Y}(x,y) = f_X(x)\,f_Y(y)$ (or $\mathbb{P}(X=x,Y=y) = \mathbb{P}(X=x)\,\mathbb{P}(Y=y)$ in the discrete case), and the iterated integrals factor into separate integrals over the marginals.

> **NOTE:**
>
> **Example 19 (Expectation of a product of independent variables)** Let $X \sim \mathrm{Uniform}(0, 1)$ and $Y \sim \mathrm{Uniform}(0, 2)$, independently distributed. Compute ${\mathbb{E}\mathopen{}\left[XY\right]\mathclose{}}$.
>
> We apply [Corollary 3](#cor-fubini-joint) (both-continuous case) with $h(x, y) = xy$. Since $X$ and $Y$ are independent with densities $f_X(x) = 1$ on $[0,1]$ and $f_Y(y) = \tfrac{1}{2}$ on $[0,2]$, the joint density factors as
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
> **Example 20 (When independence fails: a counterexample)** Correctly applying [Corollary 3](#cor-fubini-joint) requires the *actual* joint density $f_{X,Y}$ — not the product of marginals $f_X(x)\,f_Y(y)$, which is valid only when $X$ and $Y$ are independent. Using the wrong joint density gives the wrong answer.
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
> Note that Fubini–Tonelli’s own conditions still hold here ($h(x,y) = xy$ is nonnegative and integrable), so the error is not a failure of [Fubini–Tonelli](https://morrison-lab.github.io/mds/calculus-double-integrals.html#thm-fubini-tonelli) itself. Rather, the error is using the *wrong measure*: the joint distribution of $(X, X)$ is concentrated on the diagonal $\{(x, x) : x \in [0, 1]\} \subset [0, 1]^2$, which has Lebesgue measure zero in $\mathbb{R}^2$. The joint distribution is therefore **not** absolutely continuous with respect to two-dimensional Lebesgue measure, so **no joint density** $f_{X,Y}$ on $[0, 1]^2$ exists, which is the reference density [Corollary 3](#cor-fubini-joint) requires.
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
> This calculation recovers ${\mathbb{E}\mathopen{}\left[XY\right]\mathclose{}}$ for *independent* uniforms ($\tfrac{1}{4}$), not ${\mathbb{E}\mathopen{}\left[XX\right]\mathclose{}}$ for the perfectly correlated pair ($\tfrac{1}{3}$). The lesson is that [Corollary 3](#cor-fubini-joint) requires the *actual* joint density $f_{X,Y}$. For independent $(X, Y)$, this density factors as $f_X(x)\,f_Y(y)$; for dependent $(X, Y)$, $f_{X,Y}$ need not factor — and for $(X, X)$, no joint density on $\mathbb{R}^2$ exists at all, so [Corollary 3](#cor-fubini-joint) simply does not apply.
>
> > **NOTE:**
> >
> > Show code
> >
> > ``` r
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
> > Figure 2: Samples from the joint distribution of $(X, X)$ (red, on the diagonal) versus an independent pair $(X_1, X_2)$ with the same marginals (gray, scattered over $[0, 1]^2$). The actual joint mass for $(X, X)$ is concentrated on a 1-dimensional diagonal — a set of Lebesgue measure zero in $\mathbb{R}^2$ — so no joint density on $[0, 1]^2$ exists, and the “$f_X(x)\,f_Y(y) = 1$” calculation integrates against the wrong measure (the gray distribution).

> **NOTE:**
>
> **Example 21 (Both-continuous case: joint PDF on a non-rectangular support)** Let $(X, Y)$ have joint density $f_{X,Y}(x, y) = 2$ for $0 \le x \le y \le 1$ (and $0$ otherwise). Compute ${\mathbb{E}\mathopen{}\left[X + Y\right]\mathclose{}}$.
>
> By [Corollary 3](#cor-fubini-joint):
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
> > ``` r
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
> > Figure 3: Joint density $f_{X,Y}(x, y) = 2$ on the triangular support $\{(x, y) : 0 \le x \le y \le 1\}$, and zero elsewhere. The total “volume” under the density is $2 \cdot \tfrac{1}{2} = 1$, as required.

> **NOTE:**
>
> **Theorem 10 (Law of iterated expectations)** For any two random variables $X$ and $Y$ with ${\mathbb{E}\mathopen{}\left[\mathopen{}\left|Y\right|\mathclose{}\right]\mathclose{}} < \infty$:
>
> $${\mathbb{E}\mathopen{}\left[Y\right]\mathclose{}} = {\mathbb{E}\mathopen{}\left[{\mathbb{E}\mathopen{}\left[Y \mid X\right]\mathclose{}}\right]\mathclose{}}$$

> **NOTE:**
>
> *Proof*. **Discrete case.** When $X$ and $Y$ are discrete, applying [Definition 1](#def-expectation) to ${\mathbb{E}\mathopen{}\left[{\mathbb{E}\mathopen{}\left[Y \mid X\right]\mathclose{}}\right]\mathclose{}}$ and then the [law of total probability](probability-basics.llms.md#thm-total-prob-conditional) applied to the countable partition $\{X = x : x \in \mathcal{R}(X)\}$:
>
> $$\begin{aligned}
> {\mathbb{E}\mathopen{}\left[{\mathbb{E}\mathopen{}\left[Y \mid X\right]\mathclose{}}\right]\mathclose{}}
> &= \sum_{x \in \mathcal{R}(X)} {\mathbb{E}\mathopen{}\left[Y \mid X=x\right]\mathclose{}} \cdot\mathbb{P}(X=x) && \text{(LOTUS for the function } x \mapsto {\mathbb{E}\mathopen{}\left[Y \mid X=x\right]\mathclose{}} \text{)}
> \\&= \sum_{x \in \mathcal{R}(X)} \mathopen{}\left(\sum_{y \in \mathcal{R}(Y)} y \cdot\mathbb{P}(Y=y \mid X=x)\right)\mathclose{} \cdot\mathbb{P}(X=x) && \text{(definition of conditional expectation } {\mathbb{E}\mathopen{}\left[Y \mid X=x\right]\mathclose{}} \text{)}
> \\&= \sum_{y \in \mathcal{R}(Y)} y \cdot\sum_{x \in \mathcal{R}(X)} \mathbb{P}(Y=y \mid X=x) \cdot\mathbb{P}(X=x) && \text{(exchange order of summation: Fubini, since } {\mathbb{E}\mathopen{}\left[\mathopen{}\left|Y\right|\mathclose{}\right]\mathclose{}} < \infty \text{)}
> \\&= \sum_{y \in \mathcal{R}(Y)} y \cdot\mathbb{P}(Y=y) && \text{(law of total probability over } X \text{)}
> \\&= {\mathbb{E}\mathopen{}\left[Y\right]\mathclose{}} && \text{(definition of expectation of } Y \text{)}
> \end{aligned}$$
>
> **Continuous case.** When $X$ and $Y$ are continuous:
>
> $$\begin{aligned}
> {\mathbb{E}\mathopen{}\left[{\mathbb{E}\mathopen{}\left[Y \mid X\right]\mathclose{}}\right]\mathclose{}}
> &= \int_{x \in \mathcal{R}(X)} {\mathbb{E}\mathopen{}\left[Y \mid X=x\right]\mathclose{}} \cdot\mathbb{p}(X=x)\, dx
> && \text{(LOTUS)}
> \\&= \int_{x \in \mathcal{R}(X)} \mathopen{}\left(\int_{y \in \mathcal{R}(Y)} y \cdot\mathbb{p}(Y=y \mid X=x)\, dy\right)\mathclose{} \cdot\mathbb{p}(X=x)\, dx
> && \text{(definition of conditional expectation)}
> \\&= \int_{x \in \mathcal{R}(X)} \int_{y \in \mathcal{R}(Y)} y \cdot\mathbb{p}(X=x, Y=y)\, dy\, dx
> && \text{(definition of conditional density: } \mathbb{p}(Y=y \mid X=x)\,\mathbb{p}(X=x) = \mathbb{p}(X=x, Y=y) \text{)}
> \\&= \int_{y \in \mathcal{R}(Y)} y \cdot\mathopen{}\left(\int_{x \in \mathcal{R}(X)} \mathbb{p}(X=x, Y=y)\, dx\right)\mathclose{}\, dy
> && \text{(Fubini's theorem, since } {\mathbb{E}\mathopen{}\left[\mathopen{}\left|Y\right|\mathclose{}\right]\mathclose{}} < \infty \text{)}
> \\&= \int_{y \in \mathcal{R}(Y)} y \cdot\mathbb{p}(Y=y)\, dy
> && \text{(marginal density from a joint density)}
> \\&= {\mathbb{E}\mathopen{}\left[Y\right]\mathclose{}}
> && \text{(definition of expectation)}
> \end{aligned}$$
>
> **Mixed case,** $X$ discrete and $Y$ continuous. With the [joint density-mass function](random-variables.llms.md#def-joint-density-mass) $\mathbb{p}(X = x,\, Y = y)$, [Corollary 3](#cor-fubini-joint) applies with $h(x, y) = y$, counting measure for $X$, and Lebesgue measure for $Y$; its condition (b) holds because ${\mathbb{E}\mathopen{}\left[\mathopen{}\left|Y\right|\mathclose{}\right]\mathclose{}} < \infty$. The sum runs over the $x$ with $\mathbb{P}(X = x) > 0$, where [Definition 4](#def-cond-mixed) defines ${\mathbb{E}\mathopen{}\left[Y \mid X = x\right]\mathclose{}}$:
>
> $$\begin{aligned}
> {\mathbb{E}\mathopen{}\left[{\mathbb{E}\mathopen{}\left[Y \mid X\right]\mathclose{}}\right]\mathclose{}}
> &= \sum_{x \in \mathcal{R}(X)} {\mathbb{E}\mathopen{}\left[Y \mid X=x\right]\mathclose{}} \cdot\mathbb{P}(X=x)
> && \text{(LOTUS, discrete case)}
> \\&= \sum_{x \in \mathcal{R}(X)} \mathopen{}\left(\int_{\mathcal{R}(Y)} y \cdot\mathbb{p}(Y=y \mid X=x)\,dy\right)\mathclose{} \cdot\mathbb{P}(X=x)
> && \text{(definition of conditional expectation, mixed case)}
> \\&= \sum_{x \in \mathcal{R}(X)} \int_{\mathcal{R}(Y)} y \cdot\mathbb{p}(Y=y \mid X=x) \cdot\mathbb{P}(X=x)\,dy
> && \text{(move the constant } \mathbb{P}(X=x) \text{ inside the integral)}
> \\&= \sum_{x \in \mathcal{R}(X)} \int_{\mathcal{R}(Y)} y \cdot\mathbb{p}(X=x,\, Y=y)\,dy
> && \text{(definition of the conditional density, mixed case)}
> \\&= {\mathbb{E}\mathopen{}\left[Y\right]\mathclose{}}
> && \text{(joint-distribution form of Fubini--Tonelli, with } h(x, y) = y \text{)}
> \end{aligned}$$
>
> **Mixed case,** $X$ continuous and $Y$ discrete. The same steps apply with the integral and the sum swapped, over the $x$ with $\mathbb{p}(X = x) > 0$; at any other $x$, $\mathbb{p}(X = x,\, Y = y) = 0$ for every $y$, because these non-negative terms sum to $\mathbb{p}(X = x)$:
>
> $$\begin{aligned}
> {\mathbb{E}\mathopen{}\left[{\mathbb{E}\mathopen{}\left[Y \mid X\right]\mathclose{}}\right]\mathclose{}}
> &= \int_{\mathcal{R}(X)} {\mathbb{E}\mathopen{}\left[Y \mid X=x\right]\mathclose{}} \cdot\mathbb{p}(X=x)\,dx
> && \text{(LOTUS, continuous case)}
> \\&= \int_{\mathcal{R}(X)} \mathopen{}\left(\sum_{y \in \mathcal{R}(Y)} y \cdot\mathbb{P}(Y=y \mid X=x)\right)\mathclose{} \cdot\mathbb{p}(X=x)\,dx
> && \text{(definition of conditional expectation, mixed case)}
> \\&= \int_{\mathcal{R}(X)} \sum_{y \in \mathcal{R}(Y)} y \cdot\mathbb{P}(Y=y \mid X=x) \cdot\mathbb{p}(X=x)\,dx
> && \text{(move the constant } \mathbb{p}(X=x) \text{ inside the sum)}
> \\&= \int_{\mathcal{R}(X)} \sum_{y \in \mathcal{R}(Y)} y \cdot\mathbb{p}(X=x,\, Y=y)\,dx
> && \text{(definition of the conditional PMF, mixed case)}
> \\&= {\mathbb{E}\mathopen{}\left[Y\right]\mathclose{}}
> && \text{(joint-distribution form of Fubini--Tonelli, with } h(x, y) = y \text{)}
> \end{aligned}$$

> **NOTE:**
>
> *Remark*. Alternate names for this identity include: the **tower rule**, the **tower property**, the **law of total expectation**, and the **smoothing theorem**.

> **NOTE:**
>
> **Example 22 (Fuel economy by number of cylinders)** The Auto data record the number of engine cylinders and the fuel economy (miles per gallon) of 392 car models sold between 1970 and 1982. They come from the StatLib library at Carnegie Mellon University and ship with the book *An Introduction to Statistical Learning*, in the Python package [`ISLP`](https://islp.readthedocs.io/) (`ISLP.load_data("Auto")`) and the R package [`ISLR2`](https://cran.r-project.org/package=ISLR2) (`ISLR2::Auto`). This site has a copy at [`data/auto.csv`](data/auto.csv), and both code tabs below read that file.
>
> Choose one car at random, each with the same probability, and let $X$ be its number of cylinders and $Y$ its miles per gallon. Then $\mathbb{P}(X = x)$ is the fraction of cars with $x$ cylinders, and ${\mathbb{E}\mathopen{}\left[Y \mid X = x\right]\mathclose{}}$ from [Definition 3](#def-cond-expectation) is the average miles per gallon among those cars. The code below computes both for every $x$, then checks [Theorem 10](#thm-lie) by averaging the conditional means with weights $\mathbb{P}(X = x)$.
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
> ``` r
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
> The conditional mean ${\mathbb{E}\mathopen{}\left[Y \mid X = x\right]\mathclose{}}$ is the function $g(x)$ of [Definition 5](#def-cond-expectation-function). Four-cylinder cars average 29.3 miles per gallon, and eight-cylinder cars average 15.0. Weighting the 5 conditional means by $\mathbb{P}(X = x)$ gives 23.446, which equals the overall average miles per gallon, 23.446, as [Theorem 10](#thm-lie) states: ${\mathbb{E}\mathopen{}\left[{\mathbb{E}\mathopen{}\left[Y \mid X\right]\mathclose{}}\right]\mathclose{}} = {\mathbb{E}\mathopen{}\left[Y\right]\mathclose{}}$.

> **NOTE:**
>
> **Theorem 11 (Conditional law of iterated expectations)** For random variables $X$, $Y$, and $Z$ with ${\mathbb{E}\mathopen{}\left[\mathopen{}\left|Y\right|\mathclose{}\right]\mathclose{}} < \infty$:
>
> $${\mathbb{E}\mathopen{}\left[Y \mid Z\right]\mathclose{}} = {\mathbb{E}\mathopen{}\left[{\mathbb{E}\mathopen{}\left[Y \mid X,Z\right]\mathclose{}} \mid Z\right]\mathclose{}}$$

> **NOTE:**
>
> *Proof*. Choose a value $z$ with positive [probability](probability-basics.llms.md#def-probability) ([discrete](random-variables.llms.md#def-discrete-rv) case) or positive [density](random-variables.llms.md#def-pdf) ([continuous](random-variables.llms.md#def-continuous-rv) case). Conditioning every probability on $Z = z$ gives a probability measure, and the proof of [Theorem 10](#thm-lie) goes through under it, line by line.
>
> **Discrete case.**
>
> $$\begin{aligned}
> {\mathbb{E}\mathopen{}\left[{\mathbb{E}\mathopen{}\left[Y \mid X,Z\right]\mathclose{}} \mid Z=z\right]\mathclose{}}
> &= \sum_{x \in \mathcal{R}(X)} {\mathbb{E}\mathopen{}\left[Y \mid X=x,Z=z\right]\mathclose{}} \cdot\mathbb{P}(X=x \mid Z=z) && \text{(expectation given } Z=z \text{)}
> \\&= \sum_{x \in \mathcal{R}(X)} \mathopen{}\left(\sum_{y \in \mathcal{R}(Y)} y \cdot\mathbb{P}(Y=y \mid X=x,Z=z)\right)\mathclose{} \cdot\mathbb{P}(X=x \mid Z=z) && \text{(definition of } {\mathbb{E}\mathopen{}\left[Y \mid X=x,Z=z\right]\mathclose{}} \text{)}
> \\&= \sum_{y \in \mathcal{R}(Y)} y \cdot\sum_{x \in \mathcal{R}(X)} \mathbb{P}(Y=y \mid X=x,Z=z) \cdot\mathbb{P}(X=x \mid Z=z) && \text{(exchange order of summation)}
> \\&= \sum_{y \in \mathcal{R}(Y)} y \cdot\mathbb{P}(Y=y \mid Z=z) && \text{(law of total probability given } Z=z \text{)}
> \\&= {\mathbb{E}\mathopen{}\left[Y \mid Z=z\right]\mathclose{}} && \text{(definition of conditional expectation given } Z=z \text{)}
> \end{aligned}$$
>
> **Continuous case.**
>
> $$\begin{aligned}
> {\mathbb{E}\mathopen{}\left[{\mathbb{E}\mathopen{}\left[Y \mid X,Z\right]\mathclose{}} \mid Z=z\right]\mathclose{}}
> &= \int_{x \in \mathcal{R}(X)} {\mathbb{E}\mathopen{}\left[Y \mid X=x,Z=z\right]\mathclose{}} \cdot\mathbb{p}(X=x \mid Z=z)\, dx
> && \text{(expectation given } Z=z \text{)}
> \\&= \int_{x \in \mathcal{R}(X)} \mathopen{}\left(\int_{y \in \mathcal{R}(Y)} y \cdot\mathbb{p}(Y=y \mid X=x,Z=z)\, dy\right)\mathclose{} \cdot\mathbb{p}(X=x \mid Z=z)\, dx
> && \text{(definition of } {\mathbb{E}\mathopen{}\left[Y \mid X=x,Z=z\right]\mathclose{}} \text{)}
> \\&= \int_{x \in \mathcal{R}(X)} \int_{y \in \mathcal{R}(Y)} y \cdot\mathbb{p}(X=x, Y=y \mid Z=z)\, dy\, dx
> && \text{(product of conditional densities is the joint conditional density)}
> \\&= \int_{y \in \mathcal{R}(Y)} y \cdot\mathopen{}\left(\int_{x \in \mathcal{R}(X)} \mathbb{p}(X=x, Y=y \mid Z=z)\, dx\right)\mathclose{}\, dy
> && \text{(Fubini's theorem)}
> \\&= \int_{y \in \mathcal{R}(Y)} y \cdot\mathbb{p}(Y=y \mid Z=z)\, dy
> && \text{(marginalize over } x \text{)}
> \\&= {\mathbb{E}\mathopen{}\left[Y \mid Z=z\right]\mathclose{}}
> && \text{(definition of conditional expectation given } Z=z \text{)}
> \end{aligned}$$
>
> Since the two sides agree at every such $z$, they agree as random variables (functions of $Z$): ${\mathbb{E}\mathopen{}\left[Y \mid Z\right]\mathclose{}} = {\mathbb{E}\mathopen{}\left[{\mathbb{E}\mathopen{}\left[Y \mid X,Z\right]\mathclose{}} \mid Z\right]\mathclose{}}$.

> **NOTE:**
>
> *Remark*. This identity is the tower rule applied conditionally on $Z$.

> **NOTE:**
>
> **Example 23 (Marginal expectation from conditional expectations)** Suppose $X$ is a binary random variable indicating treatment assignment ($X=1$ treated, $X=0$ control), with $\mathbb{P}(X=1) = 0.5$, and suppose the outcome $Y$ has conditional expectations:
>
> $${\mathbb{E}\mathopen{}\left[Y \mid X=1\right]\mathclose{}} = 10, \quad {\mathbb{E}\mathopen{}\left[Y \mid X=0\right]\mathclose{}} = 6$$
>
> By the law of iterated expectations ([Theorem 10](#thm-lie)):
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
> *Solution*. Compute ${\mathbb{E}\mathopen{}\left[X + Y\right]\mathclose{}}$ using [Corollary 3](#cor-fubini-joint) with
>
> $$\begin{aligned}
> \mu_X &= \mu_Y \\
> &= \text{counting measure}
> \end{aligned}$$
>
> and $h(x, y) = x + y$. Since $h(x,y) = x + y \ge 0$ for every $(x,y)$ in this support, condition (a) holds, so [Corollary 3](#cor-fubini-joint) (via Tonelli’s theorem) guarantees the order of this now-infinite double sum is exchangeable — unlike the finite case, elementary algebra alone could not establish this.
>
> The derivation uses the standard geometric-series facts $\sum_{y=0}^{\infty} p^y = \frac{1}{1-p}$ and $\sum_{y=0}^{\infty} y\,p^y = \frac{p}{(1-p)^2}$ (e.g. Casella and Berger [\[6\]](#ref-CaseBerg01)). By [Corollary 3](#cor-fubini-joint) (both-discrete case), summing over $y$ first for each fixed $x$:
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
> ``` r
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
> The calculation in [Exercise 6](#exr-fubini-joint-disc-infinite) only needed condition (a), $h(X,Y) \ge 0$, because $h(x,y) = x+y$ is nonnegative on this support. For a **signed** $h$, interchanging an infinite double sum is not automatically valid — [Corollary 3](#cor-fubini-joint)’s condition (b), ${\mathbb{E}\mathopen{}\left[\mathopen{}\left|h(X,Y)\right|\mathclose{}\right]\mathclose{}} < \infty$, is what licenses it in that case. Without either condition, the two orders can genuinely disagree. A standard example (a signed array, not a probability distribution; see e.g. [\[11\]](#ref-rudin1976principles), Theorem 3.54, p. 76 for the general theory of rearranging series): let $a_{m,n} = 1$ if $m = n$, $a_{m,n} = -1$ if $m = n+1$, and $a_{m,n} = 0$ otherwise, for $m, n = 0, 1, 2, \dots$. Summing each row $m$ first: row $0$ has only the term $a_{0,0}=1$ (there is no valid $n = -1$), so its row sum is $1$; every row $m \ge 1$ has $a_{m,m} = 1$ and $a_{m,m-1} = -1$, so its row sum is $0$. Summing the rows then gives $1 + 0 + 0 + \cdots = 1$. Summing each column $n$ first: every column $n \ge 0$ has $a_{n,n} = 1$ and $a_{n+1,n} = -1$, so its column sum is always $0$, and summing the columns then gives $0 + 0 + \cdots = 0$. The two orders give $1$ and $0$: genuinely different answers, confirming that a condition like (a) or (b) really is needed once the terms are no longer all nonnegative.

> **NOTE:**
>
> **Exercise 7 (Mixed case: one continuous variable, one discrete variable)** Let $Y \sim \mathrm{Bernoulli}(0.6)$ and, given $Y = y$, let $X \mid Y = y \sim \mathrm{Uniform}(0,\, y + 1)$.
>
> Compute ${\mathbb{E}\mathopen{}\left[X\right]\mathclose{}}$.

> **NOTE:**
>
> *Solution*. Compute ${\mathbb{E}\mathopen{}\left[X\right]\mathclose{}}$ using [Corollary 3](#cor-fubini-joint) with $\mu_X = \text{Lebesgue measure}$, $\mu_Y = \text{counting measure}$, and $h(x, y) = x$.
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
> By [Corollary 3](#cor-fubini-joint) (mixed case):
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
> As a check using the law of iterated expectations ([Theorem 10](#thm-lie)): ${\mathbb{E}\mathopen{}\left[X \mid Y = 0\right]\mathclose{}} = \tfrac{1}{2}$ and ${\mathbb{E}\mathopen{}\left[X \mid Y = 1\right]\mathclose{}} = 1$, so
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
> > ``` r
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
> > Figure 4: Joint density $f_{X,Y}(x, y) = f_{X \mid Y}(x \mid y)\,\mathbb{P}(Y = y)$ for each value of the discrete variable $Y$. The area under each component integrates to $\mathbb{P}(Y = y)$: $0.4 \cdot 1 = 0.4$ (blue) and $0.3 \cdot 2 = 0.6$ (red), summing to 1.

> **NOTE:**
>
> *Remark*. $Y$ takes only finitely many values here (two), so $\sum_{y \in \{0,1\}} \int_0^{y+1} x\,f_{X,Y}(x,\,y)\,dx$ is just linearity of the integral applied to a two-term sum — $\int g + \int k = \int (g + k)$ — not a genuine interchange of summation and integration order. If $Y$ had a countably infinite range instead, the sum of integrals would be an infinite series, and [Corollary 3](#cor-fubini-joint)’s guarantee would be load-bearing.

> **NOTE:**
>
> **Exercise 8 (Mixed case, infinite discrete support)** Let $Y$ be Geometric on $\{0, 1, 2, \dots\}$ with $\mathbb{P}(Y = y) = (1-q)\,q^y$ for a fixed $q \in (0, 1)$ and, given $Y = y$, let $X \mid Y = y \sim \mathrm{Uniform}(0,\, y+1)$. Unlike [Exercise 7](#exr-fubini-joint-mixed), $Y$’s range here is countably infinite.
>
> Compute ${\mathbb{E}\mathopen{}\left[X\right]\mathclose{}}$.

> **NOTE:**
>
> *Solution*. Compute ${\mathbb{E}\mathopen{}\left[X\right]\mathclose{}}$ using [Corollary 3](#cor-fubini-joint) with $\mu_X = \text{Lebesgue measure}$, $\mu_Y = \text{counting measure}$, and $h(x, y) = x$.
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
> Since $h(x, y) = x \ge 0$ on this support, condition (a) holds, so [Corollary 3](#cor-fubini-joint) (via Tonelli’s theorem) guarantees the now-infinite sum-of-integrals expression is valid — unlike in [Exercise 7](#exr-fubini-joint-mixed), this Fubini–Tonelli justification is required because the sum is infinite rather than finite.
>
> By [Corollary 3](#cor-fubini-joint) (mixed case):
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
> As a check using the law of iterated expectations ([Theorem 10](#thm-lie)) and the expectation of a linear function ([Corollary 1](#cor-linearity-affine)): ${\mathbb{E}\mathopen{}\left[X \mid Y=y\right]\mathclose{}} = \frac{y+1}{2}$ (the mean of $\mathrm{Uniform}(0,y+1)$) and ${\mathbb{E}\mathopen{}\left[Y\right]\mathclose{}} = \frac{q}{1-q}$ (the mean of this Geometric distribution; Casella and Berger [\[6\]](#ref-CaseBerg01)), so:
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
> ``` r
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

# 3 Loss and risk

> **NOTE:**
>
> **Definition 7 (Prediction)** A **prediction** of a random variable $Y$ is a constant $\hat y$, or a function $\hat{Y} \stackrel{\text{def}}{=}g(X)$ of another observable random variable $X$, used as a guess for the value $Y$ takes:
>
> $$\hat y\quad \text{or} \quad \hat{Y} \stackrel{\text{def}}{=}g(X)$$

> **NOTE:**
>
> **Example 24 (Predictions of a die roll)** Let $Y$ be the number shown by a fair six-sided die. The constant $\hat y= 3$ is a [prediction](#def-prediction) of $Y$.
>
> Let $X$ be the indicator that $Y$ is even. The function $g(X) = 2 + 2X$ is also a prediction of $Y$: it guesses $2$ when $Y$ is odd and $4$ when $Y$ is even.

> **NOTE:**
>
> *Remark 3* (A prediction from a random input is random). When no covariate or feature is available, a prediction is a single number $\hat y$ (such as a constant $c$). When an informative random variable $X$ is observed, a prediction is a function $g(X)$, which is itself a random variable because $X$ is random.

> **NOTE:**
>
> **Definition 8 (Loss function)** A **loss function** $L(y, \hat y)$ is a rule that gives a number that is 0 or larger: the cost of [predicting](#def-prediction) $\hat y$ when the true value is $y$ [\[12\]](#ref-wikipedia_loss_function).

> **NOTE:**
>
> **Example 25 (A loss function that charges more for overpredicting)** Let $L(y, \hat y)$ cost $2$ per unit of overprediction and $1$ per unit of underprediction:
>
> $$L(y, \hat y) =
> \begin{cases}
> 2\mathopen{}\left(\hat y- y\right)\mathclose{} & \text{if } \hat y> y \\
> y - \hat y& \text{if } \hat y\le y.
> \end{cases}$$
>
> This is a [loss function](#def-loss-function) because it is never negative. For the true value $y = 2$ and the prediction $\hat y= 7$, the loss is $L(2, 7) = 2 \cdot 5 = 10$. For $y = 7$ and $\hat y= 2$, the loss is $L(7, 2) = 5$.

> **NOTE:**
>
> **Definition 9 (Squared error loss)** The **squared error loss** is the [loss function](#def-loss-function) that charges the square of the difference between the true value $y$ and the [prediction](#def-prediction) $\hat y$:
>
> $$L(y, \hat y) \stackrel{\text{def}}{=}{\mathopen{}\left(y - \hat y\right)\mathclose{}}^{2}$$

> **NOTE:**
>
> **Example 26 (Squared error loss for one prediction)** For the true value $y = 2$ and the prediction $\hat y= 7$, the [squared error loss](#def-squared-error-loss) is
>
> $${\mathopen{}\left(2 - 7\right)\mathclose{}}^{2} = 25.$$

> **NOTE:**
>
> **Definition 10 (Absolute error loss)** The **absolute error loss** is the [loss function](#def-loss-function) that charges the absolute value of the difference between the true value $y$ and the [prediction](#def-prediction) $\hat y$:
>
> $$L(y, \hat y) \stackrel{\text{def}}{=}\mathopen{}\left|y - \hat y\right|\mathclose{}$$

> **NOTE:**
>
> **Example 27 (Absolute error loss for one prediction)** For the true value $y = 2$ and the prediction $\hat y= 7$, the [absolute error loss](#def-absolute-error-loss) is
>
> $$\mathopen{}\left|2 - 7\right|\mathclose{} = 5.$$

> **NOTE:**
>
> *Remark 4* (Squared error loss is the most common choice). Hastie et al. [\[13, p. 18\]](#ref-hastie2009elements) call squared error loss “by far the most common and convenient” choice.

> **NOTE:**
>
> **Definition 11 (Risk (expected loss))** For a random variable $Y$ and a [prediction](#def-prediction) $\hat y$ (a constant, or a function $g(X)$ of a random input $X$), the **risk** is the [expectation](expectation.llms.md#def-expectation) of the [loss](#def-loss-function) [\[14\]](#ref-wikipedia_risk_function):
>
> $$R \stackrel{\text{def}}{=}{\mathbb{E}\mathopen{}\left[L(Y, \hat y)\right]\mathclose{}}$$

> **NOTE:**
>
> **Example 28 (Risk of a constant prediction)** Let $Y$ be a random variable with $\mathbb{P}(Y = 0) = 0.5$ and $\mathbb{P}(Y = 2) = 0.5$, and use the constant [prediction](#def-prediction) $\hat y= 0$. The [risk](#def-risk) under [squared error loss](#def-squared-error-loss) is
>
> $$\begin{aligned}
> {\mathbb{E}\mathopen{}\left[{\mathopen{}\left(Y - 0\right)\mathclose{}}^{2}\right]\mathclose{}}
> &= 0.5 \cdot{\mathopen{}\left(0 - 0\right)\mathclose{}}^{2} + 0.5 \cdot{\mathopen{}\left(2 - 0\right)\mathclose{}}^{2} \\
> &= 2.
> \end{aligned}$$
>
> The risk under [absolute error loss](#def-absolute-error-loss) is
>
> $$\begin{aligned}
> {\mathbb{E}\mathopen{}\left[\mathopen{}\left|Y - 0\right|\mathclose{}\right]\mathclose{}}
> &= 0.5 \cdot\mathopen{}\left|0 - 0\right|\mathclose{} + 0.5 \cdot\mathopen{}\left|2 - 0\right|\mathclose{} \\
> &= 1.
> \end{aligned}$$

> **NOTE:**
>
> *Remark 5* (Risk measures the quality of a prediction). The quality of a prediction is evaluated using a [loss function](#def-loss-function) and its expected value, the [risk](#def-risk).

> **NOTE:**
>
> **Exercise 9 (Squared and absolute loss)**  
>
> 1.  For a true value $y = 3$ and a prediction $\hat y= 5$, compute the [squared error loss](#def-squared-error-loss) ${\mathopen{}\left(y - \hat y\right)\mathclose{}}^{2}$ and the [absolute error loss](#def-absolute-error-loss) $\mathopen{}\left|y - \hat y\right|\mathclose{}$.
>
> 2.  A random variable $Y$ has $\mathbb{P}(Y = 0) = 0.5$ and $\mathbb{P}(Y = 4) = 0.5$. For the constant [prediction](#def-prediction) $c = 1$, compute the [risk](#def-risk) under squared error loss ${\mathbb{E}\mathopen{}\left[{\mathopen{}\left(Y - c\right)\mathclose{}}^{2}\right]\mathclose{}}$ and the risk under absolute error loss ${\mathbb{E}\mathopen{}\left[\mathopen{}\left|Y - c\right|\mathclose{}\right]\mathclose{}}$.
>
> 3.  Repeat part 2 for $c = 2$.
>
> 4.  Which of $c = 1$ and $c = 2$ gives the smaller risk under each loss?

> **NOTE:**
>
> *Solution 5*.
>
> 1.  For squared error loss: $${\mathopen{}\left(3 - 5\right)\mathclose{}}^{2} = 4$$ For absolute error loss: $$\mathopen{}\left|3 - 5\right|\mathclose{} = 2$$
>
> 2.  For $c = 1$: The risk under squared error loss is: $$\begin{aligned}
>     {\mathbb{E}\mathopen{}\left[{\mathopen{}\left(Y - 1\right)\mathclose{}}^{2}\right]\mathclose{}}
>     &= 0.5 \cdot{\mathopen{}\left(0 - 1\right)\mathclose{}}^{2} + 0.5 \cdot{\mathopen{}\left(4 - 1\right)\mathclose{}}^{2} \\
>     &= 0.5 \cdot 1 + 0.5 \cdot 9 \\
>     &= 5
>     \end{aligned}$$ The risk under absolute error loss is: $$\begin{aligned}
>     {\mathbb{E}\mathopen{}\left[\mathopen{}\left|Y - 1\right|\mathclose{}\right]\mathclose{}}
>     &= 0.5 \cdot\mathopen{}\left|0 - 1\right|\mathclose{} + 0.5 \cdot\mathopen{}\left|4 - 1\right|\mathclose{} \\
>     &= 0.5 \cdot 1 + 0.5 \cdot 3 \\
>     &= 2
>     \end{aligned}$$
>
> 3.  For $c = 2$: The risk under squared error loss is: $$\begin{aligned}
>     {\mathbb{E}\mathopen{}\left[{\mathopen{}\left(Y - 2\right)\mathclose{}}^{2}\right]\mathclose{}}
>     &= 0.5 \cdot{\mathopen{}\left(0 - 2\right)\mathclose{}}^{2} + 0.5 \cdot{\mathopen{}\left(4 - 2\right)\mathclose{}}^{2} \\
>     &= 0.5 \cdot 4 + 0.5 \cdot 4 \\
>     &= 4
>     \end{aligned}$$ The risk under absolute error loss is: $$\begin{aligned}
>     {\mathbb{E}\mathopen{}\left[\mathopen{}\left|Y - 2\right|\mathclose{}\right]\mathclose{}}
>     &= 0.5 \cdot\mathopen{}\left|0 - 2\right|\mathclose{} + 0.5 \cdot\mathopen{}\left|4 - 2\right|\mathclose{} \\
>     &= 0.5 \cdot 2 + 0.5 \cdot 2 \\
>     &= 2
>     \end{aligned}$$
>
> 4.  The prediction $c = 2$ has the smaller risk under squared error loss ($4$ versus $5$). The two predictions have the same risk under absolute error loss ($2$), so under absolute error loss this exercise does not choose one of them. The prediction $c = 2$ equals the expectation: $$\begin{aligned}
>     {\mathbb{E}\mathopen{}\left[Y\right]\mathclose{}}
>     &= 0.5 \cdot 0 + 0.5 \cdot 4 \\
>     &= 2
>     \end{aligned}$$

> **NOTE:**
>
> *Remark 6* (The best prediction depends on the loss). In [Exercise 9](#exr-loss) (parts 2 and 3), the [risk](#def-risk) of the prediction $c = 1$ is $5$ for squared error loss and $2$ for absolute error loss. The risk of the prediction $c = 2$ is $4$ for squared error loss and $2$ for absolute error loss.
>
> The prediction with the smallest risk depends on the loss. In [Exercise 9](#exr-loss), every constant $c$ from $0$ to $4$ has absolute error risk $2$, because
>
> $$\begin{aligned}
> {\mathbb{E}\mathopen{}\left[\mathopen{}\left|Y - c\right|\mathclose{}\right]\mathclose{}} &= 0.5\,c + 0.5\,(4 - c) \\
> &= 2.
> \end{aligned}$$
>
> Only $c = 2$ has the smallest squared error risk. Under squared error loss, the prediction function that minimizes risk is the conditional mean ${\mathbb{E}\mathopen{}\left[Y \mid X\right]\mathclose{}}$, proved below ([Theorem 13](#thm-best-predictor)). Hastie et al. [\[13, p. 20\]](#ref-hastie2009elements) state that, for absolute error loss, the best prediction function is the conditional median instead of the conditional mean. This statement is given here without proof.

> **NOTE:**
>
> **Exercise 10 (Comparing prediction functions under squared-error loss)** Let $(X, Y)$ be [jointly distributed](random-variables.llms.md#def-jointly-distributed) [discrete random variables](random-variables.llms.md#def-discrete-rv). $X$ takes values in $\{0, 1\}$ with $\mathbb{P}(X= 0) = 0.5$ and $\mathbb{P}(X= 1) = 0.5$. Given $X= 0$, $Y$ takes values in $\{0, 2\}$ with conditional probabilities $\mathbb{P}(Y= 0 \mid X= 0) = 0.5$ and $\mathbb{P}(Y= 2 \mid X= 0) = 0.5$. Given $X= 1$, $Y$ takes values in $\{4, 6\}$ with conditional probabilities $\mathbb{P}(Y= 4 \mid X= 1) = 0.5$ and $\mathbb{P}(Y= 6 \mid X= 1) = 0.5$.
>
> 1.  Compute the marginal [mean](#def-expectation) ${\mathbb{E}\mathopen{}\left[Y\right]\mathclose{}}$ and the [conditional expectation function](#def-cond-expectation-function) ${f^*\mathopen{}\left(X\right)\mathclose{}} \stackrel{\text{def}}{=}{\mathbb{E}\mathopen{}\left[Y\mid X\right]\mathclose{}}$.
>
> 2.  Consider the constant [prediction](#def-prediction) $f_1\mathopen{}\left(X\right)\mathclose{} \stackrel{\text{def}}{=}{\mathbb{E}\mathopen{}\left[Y\right]\mathclose{}} = 3$, which ignores $X$. Compute its [squared-error risk](#def-risk) ${\mathbb{E}\mathopen{}\left[{\mathopen{}\left(Y- f_1\mathopen{}\left(X\right)\mathclose{}\right)\mathclose{}}^{2}\right]\mathclose{}}$.
>
> 3.  Consider the alternate prediction $f_2\mathopen{}\left(X\right)\mathclose{} \stackrel{\text{def}}{=}4X$. Compute its squared-error risk ${\mathbb{E}\mathopen{}\left[{\mathopen{}\left(Y- f_2\mathopen{}\left(X\right)\mathclose{}\right)\mathclose{}}^{2}\right]\mathclose{}}$.
>
> 4.  Compute the squared-error risk ${\mathbb{E}\mathopen{}\left[{\mathopen{}\left(Y- {f^*\mathopen{}\left(X\right)\mathclose{}}\right)\mathclose{}}^{2}\right]\mathclose{}}$ of the conditional mean predictor ${f^*\mathopen{}\left(X\right)\mathclose{}}$. Which of $f_1$, $f_2$, and $f^*$ achieves the lowest risk?

> **NOTE:**
>
> *Solution 6*.
>
> 1.  For each value of $X$, compute the conditional expectation: $$\begin{aligned}
>     {\mathbb{E}\mathopen{}\left[Y\mid X= 0\right]\mathclose{}}
>     &= 0 \cdot 0.5 + 2 \cdot 0.5 \\
>     &= 1
>     \end{aligned}$$ $$\begin{aligned}
>     {\mathbb{E}\mathopen{}\left[Y\mid X= 1\right]\mathclose{}}
>     &= 4 \cdot 0.5 + 6 \cdot 0.5 \\
>     &= 5
>     \end{aligned}$$ By the law of iterated expectations ([Theorem 10](#thm-lie)), the marginal mean is: $$\begin{aligned}
>     {\mathbb{E}\mathopen{}\left[Y\right]\mathclose{}}
>     &= {\mathbb{E}\mathopen{}\left[{\mathbb{E}\mathopen{}\left[Y\mid X\right]\mathclose{}}\right]\mathclose{}} \\
>     &= 1 \cdot 0.5 + 5 \cdot 0.5 \\
>     &= 3
>     \end{aligned}$$ The conditional expectation function is ${f^*\mathopen{}\left(0\right)\mathclose{}} = 1$ and ${f^*\mathopen{}\left(1\right)\mathclose{}} = 5$, which can also be written ${f^*\mathopen{}\left(X\right)\mathclose{}} = 1 + 4X$.
>
> 2.  For the constant prediction $f_1\mathopen{}\left(X\right)\mathclose{} = 3$: Given $X= 0$: $$\begin{aligned}
>     {\mathbb{E}\mathopen{}\left[{\mathopen{}\left(Y- 3\right)\mathclose{}}^{2} \mid X= 0\right]\mathclose{}}
>     &= {\mathopen{}\left(0 - 3\right)\mathclose{}}^{2} \cdot 0.5 + {\mathopen{}\left(2 - 3\right)\mathclose{}}^{2} \cdot 0.5 \\
>     &= 9 \cdot 0.5 + 1 \cdot 0.5 \\
>     &= 5
>     \end{aligned}$$ Given $X= 1$: $$\begin{aligned}
>     {\mathbb{E}\mathopen{}\left[{\mathopen{}\left(Y- 3\right)\mathclose{}}^{2} \mid X= 1\right]\mathclose{}}
>     &= {\mathopen{}\left(4 - 3\right)\mathclose{}}^{2} \cdot 0.5 + {\mathopen{}\left(6 - 3\right)\mathclose{}}^{2} \cdot 0.5 \\
>     &= 1 \cdot 0.5 + 9 \cdot 0.5 \\
>     &= 5
>     \end{aligned}$$ By the law of iterated expectations ([Theorem 10](#thm-lie)): $$\begin{aligned}
>     {\mathbb{E}\mathopen{}\left[{\mathopen{}\left(Y- f_1\mathopen{}\left(X\right)\mathclose{}\right)\mathclose{}}^{2}\right]\mathclose{}}
>     &= {\mathbb{E}\mathopen{}\left[{\mathbb{E}\mathopen{}\left[{\mathopen{}\left(Y- 3\right)\mathclose{}}^{2} \mid X\right]\mathclose{}}\right]\mathclose{}} \\
>     &= 5 \cdot 0.5 + 5 \cdot 0.5 \\
>     &= 5
>     \end{aligned}$$
>
> 3.  For the prediction $f_2\mathopen{}\left(X\right)\mathclose{} = 4X$: Here $f_2\mathopen{}\left(0\right)\mathclose{} = 0$ and $f_2\mathopen{}\left(1\right)\mathclose{} = 4$. Given $X= 0$: $$\begin{aligned}
>     {\mathbb{E}\mathopen{}\left[{\mathopen{}\left(Y- 0\right)\mathclose{}}^{2} \mid X= 0\right]\mathclose{}}
>     &= {\mathopen{}\left(0 - 0\right)\mathclose{}}^{2} \cdot 0.5 + {\mathopen{}\left(2 - 0\right)\mathclose{}}^{2} \cdot 0.5 \\
>     &= 0 \cdot 0.5 + 4 \cdot 0.5 \\
>     &= 2
>     \end{aligned}$$ Given $X= 1$: $$\begin{aligned}
>     {\mathbb{E}\mathopen{}\left[{\mathopen{}\left(Y- 4\right)\mathclose{}}^{2} \mid X= 1\right]\mathclose{}}
>     &= {\mathopen{}\left(4 - 4\right)\mathclose{}}^{2} \cdot 0.5 + {\mathopen{}\left(6 - 4\right)\mathclose{}}^{2} \cdot 0.5 \\
>     &= 0 \cdot 0.5 + 4 \cdot 0.5 \\
>     &= 2
>     \end{aligned}$$ By [Theorem 10](#thm-lie): $$\begin{aligned}
>     {\mathbb{E}\mathopen{}\left[{\mathopen{}\left(Y- f_2\mathopen{}\left(X\right)\mathclose{}\right)\mathclose{}}^{2}\right]\mathclose{}}
>     &= 2 \cdot 0.5 + 2 \cdot 0.5 \\
>     &= 2
>     \end{aligned}$$
>
> 4.  For the conditional mean predictor ${f^*\mathopen{}\left(X\right)\mathclose{}} = {\mathbb{E}\mathopen{}\left[Y\mid X\right]\mathclose{}}$: Given $X= 0$, ${f^*\mathopen{}\left(0\right)\mathclose{}} = 1$: $$\begin{aligned}
>     {\mathbb{E}\mathopen{}\left[{\mathopen{}\left(Y- 1\right)\mathclose{}}^{2} \mid X= 0\right]\mathclose{}}
>     &= {\mathopen{}\left(0 - 1\right)\mathclose{}}^{2} \cdot 0.5 + {\mathopen{}\left(2 - 1\right)\mathclose{}}^{2} \cdot 0.5 \\
>     &= 1 \cdot 0.5 + 1 \cdot 0.5 \\
>     &= 1
>     \end{aligned}$$ Given $X= 1$, ${f^*\mathopen{}\left(1\right)\mathclose{}} = 5$: $$\begin{aligned}
>     {\mathbb{E}\mathopen{}\left[{\mathopen{}\left(Y- 5\right)\mathclose{}}^{2} \mid X= 1\right]\mathclose{}}
>     &= {\mathopen{}\left(4 - 5\right)\mathclose{}}^{2} \cdot 0.5 + {\mathopen{}\left(6 - 5\right)\mathclose{}}^{2} \cdot 0.5 \\
>     &= 1 \cdot 0.5 + 1 \cdot 0.5 \\
>     &= 1
>     \end{aligned}$$ By [Theorem 10](#thm-lie): $$\begin{aligned}
>     {\mathbb{E}\mathopen{}\left[{\mathopen{}\left(Y- {f^*\mathopen{}\left(X\right)\mathclose{}}\right)\mathclose{}}^{2}\right]\mathclose{}}
>     &= 1 \cdot 0.5 + 1 \cdot 0.5 \\
>     &= 1
>     \end{aligned}$$ The conditional mean predictor $f^*$ achieves the lowest risk ($1$), strictly outperforming $f_2$ ($2$) and the constant prediction $f_1$ ($5$).

> **NOTE:**
>
> **Definition 12 (Outcome)** The **outcome** $Y$ of a data point is the random variable whose value a [prediction](#def-prediction) tries to guess.

> **NOTE:**
>
> **Example 29 (The outcome in the best-predictor exercise)** In [Exercise 10](#exr-best-predictor), the outcome $Y$ takes the values $0$ and $2$ when the input is $0$, and the values $4$ and $6$ when the input is $1$.

> **NOTE:**
>
> **Definition 13 (Input)** The **input** $X$ of a data point (also called its **predictor** or **covariate**) is the observed random variable from which a [prediction](#def-prediction) of its [outcome](#def-outcome) is computed.

> **NOTE:**
>
> **Example 30 (The input in the best-predictor exercise)** In [Exercise 10](#exr-best-predictor), the input $X$ takes the values $0$ and $1$, each with probability $0.5$.

> **NOTE:**
>
> **Definition 14 (Prediction function)** A **prediction function** $f$ is a [function](https://morrison-lab.github.io/mcs/functions.html#def-function) that takes a value $x$ of the [input](#def-input) and returns a [prediction](#def-prediction) ${f\mathopen{}\left(x\right)\mathclose{}}$ of the [outcome](#def-outcome).

> **NOTE:**
>
> **Example 31 (A constant prediction function)** In [Exercise 10](#exr-best-predictor), the [function](https://morrison-lab.github.io/mcs/functions.html#def-function) $f_1\mathopen{}\left(x\right)\mathclose{} = 3$ is a [prediction function](#def-prediction-function): it returns the [prediction](#def-prediction) $3$ for every value of the [input](#def-input).

> **NOTE:**
>
> **Definition 15 (New observation)** A **new observation** is an [input](#def-input) and [outcome](#def-outcome) pair $(X, Y)$ with the same [joint distribution](random-variables.llms.md#def-joint-distribution) as the observations used to choose the prediction, [statistically independent](independence.llms.md#def-indpt) of them, whose input is observed and whose outcome is not yet observed.

> **NOTE:**
>
> **Example 32 (A new observation in the best-predictor exercise)** In [Exercise 10](#exr-best-predictor), suppose the new observation $(X, Y)$ satisfies the suppositions of its [definition](#def-new-observation), with the joint distribution given in the exercise as the population it is drawn from. Suppose also that its input is observed to be $X= 1$. Then its unobserved outcome is $4$ or $6$ with equal probability, and a [prediction](#def-prediction) of $5$ is a guess for that outcome.

> **NOTE:**
>
> **Definition 16 (Prediction error)** The **prediction error** of a [prediction](#def-prediction) $\hat{Y}$ of an [outcome](#def-outcome) $Y$ is the prediction minus the outcome:
>
> $${\varepsilon\mathopen{}\left(\hat{Y}\right)\mathclose{}} \stackrel{\text{def}}{=}\hat{Y} - Y$$

> **NOTE:**
>
> **Example 33 (Prediction error in the best-predictor exercise)** In [Exercise 10](#exr-best-predictor), consider the constant [prediction](#def-prediction) $f_1\mathopen{}\left(X\right)\mathclose{} = 3$. Its [prediction error](#def-prediction-error) is ${\varepsilon\mathopen{}\left(f_1\right)\mathclose{}} = 3 - Y$. This is $3$ when $Y= 0$. It is $-3$ when $Y= 6$.

> **NOTE:**
>
> *Remark 7* (The prediction error of a prediction function). A [prediction function](#def-prediction-function) $f$ makes the [prediction](#def-prediction) ${f\mathopen{}\left(X\right)\mathclose{}}$ for the [outcome](#def-outcome) $Y$ of a [new observation](#def-new-observation) with [input](#def-input) $X$. We write ${\varepsilon\mathopen{}\left(f\right)\mathclose{}}$ for the [prediction error](#def-prediction-error) of that prediction, meaning ${\varepsilon\mathopen{}\left({f\mathopen{}\left(X\right)\mathclose{}}\right)\mathclose{}}$. It is
>
> $${\varepsilon\mathopen{}\left(f\right)\mathclose{}} = {f\mathopen{}\left(X\right)\mathclose{}} - Y$$
>
> The reference value in a prediction error is the observed outcome $Y$, not the [conditional mean](#def-cond-expectation-function) of that outcome.

> **NOTE:**
>
> **Definition 17 (Squared-error risk (expected prediction error))** The **squared-error risk** of a [prediction function](#def-prediction-function) $f$, also called its **expected prediction error** [\[13, p. 18\]](#ref-hastie2009elements), is the expected square of its [prediction error](#def-prediction-error):
>
> $${R\mathopen{}\left(f\right)\mathclose{}} \stackrel{\text{def}}{=}{\mathbb{E}\mathopen{}\left[{\mathopen{}\left({\varepsilon\mathopen{}\left(f\right)\mathclose{}}\right)\mathclose{}}^{2}\right]\mathclose{}}$$

> **NOTE:**
>
> **Example 34 (Squared-error risk in the best-predictor exercise)** In [Exercise 10](#exr-best-predictor), consider the constant [prediction](#def-prediction) $f_1\mathopen{}\left(X\right)\mathclose{} = 3$. Its [squared-error risk](#def-squared-error-risk) is ${R\mathopen{}\left(f_1\right)\mathclose{}} = 5$.

> **NOTE:**
>
> *Remark 8* (The squared-error risk is a risk). The [squared-error risk](#def-squared-error-risk) is the [risk](#def-risk) under [squared error loss](#def-squared-error-loss).

> **NOTE:**
>
> **Lemma 2 (Prediction error splits at the conditional mean)** Let ${\mu\mathopen{}\left(X\right)\mathclose{}} \stackrel{\text{def}}{=}{\mathbb{E}\mathopen{}\left[Y\mid X\right]\mathclose{}}$ be the [conditional expectation function](#def-cond-expectation-function) of $Y$ given $X$. For any [prediction function](#def-prediction-function) $f$, the [prediction error](#def-prediction-error) of $f$ is the prediction error of $\mu$ plus the difference ${\mathopen{}\left({f\mathopen{}\left(X\right)\mathclose{}} - {\mu\mathopen{}\left(X\right)\mathclose{}}\right)\mathclose{}}$ between the [prediction](#def-prediction) ${f\mathopen{}\left(X\right)\mathclose{}}$ and ${\mu\mathopen{}\left(X\right)\mathclose{}}$:
>
> $${\varepsilon\mathopen{}\left(f\right)\mathclose{}} = {\varepsilon\mathopen{}\left(\mu\right)\mathclose{}} + {\mathopen{}\left({f\mathopen{}\left(X\right)\mathclose{}} - {\mu\mathopen{}\left(X\right)\mathclose{}}\right)\mathclose{}}$$

> **NOTE:**
>
> *Proof*. The notation ${\varepsilon\mathopen{}\left(f\right)\mathclose{}}$ is introduced in [Remark 7](#rem-prediction-error).
>
> $$\begin{aligned}
> {\varepsilon\mathopen{}\left(f\right)\mathclose{}}
> &= {f\mathopen{}\left(X\right)\mathclose{}} - Y
> && \text{(prediction error notation)} \\
> &= \mathopen{}\left({\mu\mathopen{}\left(X\right)\mathclose{}} - Y\right)\mathclose{} + {\mathopen{}\left({f\mathopen{}\left(X\right)\mathclose{}} - {\mu\mathopen{}\left(X\right)\mathclose{}}\right)\mathclose{}}
> && \text{(add and subtract } {\mu\mathopen{}\left(X\right)\mathclose{}} \text{)} \\
> &= {\varepsilon\mathopen{}\left(\mu\right)\mathclose{}} + {\mathopen{}\left({f\mathopen{}\left(X\right)\mathclose{}} - {\mu\mathopen{}\left(X\right)\mathclose{}}\right)\mathclose{}}
> && \text{(prediction error notation)}
> \end{aligned}$$

> **NOTE:**
>
> **Example 35 (The split in the best-predictor exercise)** In [Exercise 10](#exr-best-predictor), when $X= 0$ and $Y= 0$, the constant [prediction function](#def-prediction-function) $f_1$, with $f_1\mathopen{}\left(X\right)\mathclose{} = 3$, has [prediction error](#def-prediction-error) ${\varepsilon\mathopen{}\left(f_1\right)\mathclose{}} = 3$. The conditional mean is ${\mu\mathopen{}\left(0\right)\mathclose{}} = 1$, so ${\varepsilon\mathopen{}\left(\mu\right)\mathclose{}} = 1$ and ${\mathopen{}\left(f_1\mathopen{}\left(0\right)\mathclose{} - {\mu\mathopen{}\left(0\right)\mathclose{}}\right)\mathclose{}} = 2$, and $3 = 1 + 2$.

> **NOTE:**
>
> **Lemma 3 (The conditional mean’s error is uncorrelated with any function of the input)** Let ${\mu\mathopen{}\left(X\right)\mathclose{}} \stackrel{\text{def}}{=}{\mathbb{E}\mathopen{}\left[Y\mid X\right]\mathclose{}}$ be the [conditional expectation function](#def-cond-expectation-function) of $Y$ given $X$. For any [prediction function](#def-prediction-function) $f$ with ${\mathbb{E}\mathopen{}\left[{f\mathopen{}\left(X\right)\mathclose{}}^2\right]\mathclose{}} < \infty$:
>
> $${\mathbb{E}\mathopen{}\left[{\varepsilon\mathopen{}\left(\mu\right)\mathclose{}} \cdot\mathopen{}\left({f\mathopen{}\left(X\right)\mathclose{}} - {\mu\mathopen{}\left(X\right)\mathclose{}}\right)\mathclose{}\right]\mathclose{}} = 0$$

> **NOTE:**
>
> *Proof*. Because ${f\mathopen{}\left(X\right)\mathclose{}} - {\mu\mathopen{}\left(X\right)\mathclose{}}$ is a function of $X$, by [Theorem 8](#thm-cond-pull-out) it factors out of the [conditional expectation](#def-cond-expectation):
>
> $$\begin{aligned}
> {\mathbb{E}\mathopen{}\left[{\varepsilon\mathopen{}\left(\mu\right)\mathclose{}}\mathopen{}\left({f\mathopen{}\left(X\right)\mathclose{}} - {\mu\mathopen{}\left(X\right)\mathclose{}}\right)\mathclose{} \mid X\right]\mathclose{}}
> &= \mathopen{}\left({f\mathopen{}\left(X\right)\mathclose{}} - {\mu\mathopen{}\left(X\right)\mathclose{}}\right)\mathclose{} \cdot{\mathbb{E}\mathopen{}\left[{\varepsilon\mathopen{}\left(\mu\right)\mathclose{}} \mid X\right]\mathclose{}}
> && \text{(a function of } X\text{ factors out)} \\
> &= \mathopen{}\left({f\mathopen{}\left(X\right)\mathclose{}} - {\mu\mathopen{}\left(X\right)\mathclose{}}\right)\mathclose{} \cdot{\mathbb{E}\mathopen{}\left[{\mu\mathopen{}\left(X\right)\mathclose{}} - Y\mid X\right]\mathclose{}}
> && \text{(definition of } {\varepsilon\mathopen{}\left(\mu\right)\mathclose{}} \text{)} \\
> &= \mathopen{}\left({f\mathopen{}\left(X\right)\mathclose{}} - {\mu\mathopen{}\left(X\right)\mathclose{}}\right)\mathclose{} \cdot\mathopen{}\left({\mathbb{E}\mathopen{}\left[{\mu\mathopen{}\left(X\right)\mathclose{}} \mid X\right]\mathclose{}} - {\mathbb{E}\mathopen{}\left[Y\mid X\right]\mathclose{}}\right)\mathclose{}
> && \text{(linearity of conditional expectation)} \\
> &= \mathopen{}\left({f\mathopen{}\left(X\right)\mathclose{}} - {\mu\mathopen{}\left(X\right)\mathclose{}}\right)\mathclose{} \cdot\mathopen{}\left({\mu\mathopen{}\left(X\right)\mathclose{}} - {\mu\mathopen{}\left(X\right)\mathclose{}}\right)\mathclose{}
> && \text{(a function of } X\text{ is its own conditional mean, and definition of } {\mu\mathopen{}\left(X\right)\mathclose{}} \text{)} \\
> &= 0
> && \text{(evaluate)}
> \end{aligned}$$
>
> By the law of iterated expectations ([Theorem 10](#thm-lie)):
>
> $$\begin{aligned}
> {\mathbb{E}\mathopen{}\left[{\varepsilon\mathopen{}\left(\mu\right)\mathclose{}}\mathopen{}\left({f\mathopen{}\left(X\right)\mathclose{}} - {\mu\mathopen{}\left(X\right)\mathclose{}}\right)\mathclose{}\right]\mathclose{}}
> &= {\mathbb{E}\mathopen{}\left[{\mathbb{E}\mathopen{}\left[{\varepsilon\mathopen{}\left(\mu\right)\mathclose{}}\mathopen{}\left({f\mathopen{}\left(X\right)\mathclose{}} - {\mu\mathopen{}\left(X\right)\mathclose{}}\right)\mathclose{} \mid X\right]\mathclose{}}\right]\mathclose{}}
> && \text{(law of iterated expectations)} \\
> &= {\mathbb{E}\mathopen{}\left[0\right]\mathclose{}}
> && \text{(the conditional expectation is } 0 \text{)} \\
> &= 0
> && \text{(expectation of a constant)}
> \end{aligned}$$

> **NOTE:**
>
> **Example 36 (The vanishing cross term in the best-predictor exercise)** In [Exercise 10](#exr-best-predictor), take the constant [prediction](#def-prediction) $f_1\mathopen{}\left(X\right)\mathclose{} = 3$. When $X= 0$, ${\mu\mathopen{}\left(0\right)\mathclose{}} = 1$, so $f_1\mathopen{}\left(0\right)\mathclose{} - {\mu\mathopen{}\left(0\right)\mathclose{}} = 2$, and ${\varepsilon\mathopen{}\left(\mu\right)\mathclose{}} = 1 - Y$ is $1$ or $-1$ with equal [probability](#def-probability), so the product has conditional mean $0$. The same cancellation happens when $X= 1$, so the expectation of the product is $0$.

> **NOTE:**
>
> **Theorem 12 (Squared-error risk decomposition)** Let ${\mu\mathopen{}\left(X\right)\mathclose{}} \stackrel{\text{def}}{=}{\mathbb{E}\mathopen{}\left[Y\mid X\right]\mathclose{}}$ be the [conditional expectation function](#def-cond-expectation-function) of $Y$ given $X$. For any [prediction function](#def-prediction-function) $f$ with ${\mathbb{E}\mathopen{}\left[{f\mathopen{}\left(X\right)\mathclose{}}^2\right]\mathclose{}} < \infty$:
>
> $${R\mathopen{}\left(f\right)\mathclose{}} = {R\mathopen{}\left(\mu\right)\mathclose{}} + {\mathbb{E}\mathopen{}\left[{\mathopen{}\left({f\mathopen{}\left(X\right)\mathclose{}} - {\mu\mathopen{}\left(X\right)\mathclose{}}\right)\mathclose{}}^{2}\right]\mathclose{}}$$

> **NOTE:**
>
> *Proof*. The steps use the [squared-error risk](#def-squared-error-risk) definition, [Lemma 2](#lem-prediction-error-split), [Lemma 3](#lem-cross-term-zero), and [Theorem 4](#thm-linearity-expectation):
>
> $$\begin{aligned}
> {R\mathopen{}\left(f\right)\mathclose{}}
> &= {\mathbb{E}\mathopen{}\left[{\mathopen{}\left({\varepsilon\mathopen{}\left(f\right)\mathclose{}}\right)\mathclose{}}^{2}\right]\mathclose{}}
> && \text{(definition of the squared-error risk)} \\
> &= {\mathbb{E}\mathopen{}\left[{\mathopen{}\left({\varepsilon\mathopen{}\left(\mu\right)\mathclose{}} + {\mathopen{}\left({f\mathopen{}\left(X\right)\mathclose{}} - {\mu\mathopen{}\left(X\right)\mathclose{}}\right)\mathclose{}}\right)\mathclose{}}^{2}\right]\mathclose{}}
> && \text{(the prediction error splits at } \mu\text{)} \\
> &= {\mathbb{E}\mathopen{}\left[{\mathopen{}\left({\varepsilon\mathopen{}\left(\mu\right)\mathclose{}}\right)\mathclose{}}^{2}\right]\mathclose{}}
> + 2 \cdot{\mathbb{E}\mathopen{}\left[{\varepsilon\mathopen{}\left(\mu\right)\mathclose{}} \cdot{\mathopen{}\left({f\mathopen{}\left(X\right)\mathclose{}} - {\mu\mathopen{}\left(X\right)\mathclose{}}\right)\mathclose{}}\right]\mathclose{}}
> + {\mathbb{E}\mathopen{}\left[{\mathopen{}\left({\mathopen{}\left({f\mathopen{}\left(X\right)\mathclose{}} - {\mu\mathopen{}\left(X\right)\mathclose{}}\right)\mathclose{}}\right)\mathclose{}}^{2}\right]\mathclose{}}
> && \text{(expand the square; linearity of expectation)} \\
> &= {\mathbb{E}\mathopen{}\left[{\mathopen{}\left({\varepsilon\mathopen{}\left(\mu\right)\mathclose{}}\right)\mathclose{}}^{2}\right]\mathclose{}}
> + 2 \cdot 0
> + {\mathbb{E}\mathopen{}\left[{\mathopen{}\left({\mathopen{}\left({f\mathopen{}\left(X\right)\mathclose{}} - {\mu\mathopen{}\left(X\right)\mathclose{}}\right)\mathclose{}}\right)\mathclose{}}^{2}\right]\mathclose{}}
> && \text{(the cross term is } 0 \text{)} \\
> &= {R\mathopen{}\left(\mu\right)\mathclose{}}
> + {\mathbb{E}\mathopen{}\left[{\mathopen{}\left({\mathopen{}\left({f\mathopen{}\left(X\right)\mathclose{}} - {\mu\mathopen{}\left(X\right)\mathclose{}}\right)\mathclose{}}\right)\mathclose{}}^{2}\right]\mathclose{}}
> && \text{(definition of the squared-error risk of } \mu\text{)}
> \end{aligned}$$

> **NOTE:**
>
> **Example 37 (The risk decomposition in the best-predictor exercise)** In [Exercise 10](#exr-best-predictor), the constant [prediction](#def-prediction) $f_1\mathopen{}\left(X\right)\mathclose{} = 3$ has [squared-error risk](#def-squared-error-risk) ${R\mathopen{}\left(f_1\right)\mathclose{}} = 5$, which [Theorem 12](#thm-risk-decomposition) splits as $5 = 1 + 4$: the risk $1$ of the [conditional expectation function](#def-cond-expectation-function) plus the excess $4$ from using $f_1$.

> **NOTE:**
>
> **Theorem 13 (Conditional mean minimizes squared-error risk)** Let $X$ and $Y$ be [jointly distributed](random-variables.llms.md#def-jointly-distributed) random variables with ${\mathbb{E}\mathopen{}\left[Y^2\right]\mathclose{}} < \infty$. Let ${\mu\mathopen{}\left(X\right)\mathclose{}} \stackrel{\text{def}}{=}{\mathbb{E}\mathopen{}\left[Y\mid X\right]\mathclose{}}$ be the [conditional expectation function](#def-cond-expectation-function) of $Y$ given $X$. Write $f^*\stackrel{\text{def}}{=}\mu$ for the [prediction function](#def-prediction-function) that uses it. Then for any prediction function $f$ with ${\mathbb{E}\mathopen{}\left[{f\mathopen{}\left(X\right)\mathclose{}}^2\right]\mathclose{}} < \infty$:
>
> $${R\mathopen{}\left(f\right)\mathclose{}} \ge {R\mathopen{}\left(f^*\right)\mathclose{}}$$
>
> with equality if and only if $\mathbb{P}({f\mathopen{}\left(X\right)\mathclose{}} = {f^*\mathopen{}\left(X\right)\mathclose{}}) = 1$. That is, $f^*$ minimizes the [squared-error risk](#def-squared-error-risk) among all prediction functions of $X$.

> **NOTE:**
>
> *Proof*. By [Theorem 12](#thm-risk-decomposition):
>
> $$\begin{aligned}
> {R\mathopen{}\left(f\right)\mathclose{}} - {R\mathopen{}\left(f^*\right)\mathclose{}}
> &= {\mathbb{E}\mathopen{}\left[{\mathopen{}\left({f\mathopen{}\left(X\right)\mathclose{}} - {f^*\mathopen{}\left(X\right)\mathclose{}}\right)\mathclose{}}^{2}\right]\mathclose{}}
> && \text{(squared-error risk decomposition)} \\
> &\ge 0
> && \text{(the expectation of a non-negative variable)}
> \end{aligned}$$
>
> The expectation of the non-negative variable ${\mathopen{}\left({f\mathopen{}\left(X\right)\mathclose{}} - {f^*\mathopen{}\left(X\right)\mathclose{}}\right)\mathclose{}}^{2}$ is zero if and only if the variable is $0$ with probability $1$, meaning $\mathbb{P}({f\mathopen{}\left(X\right)\mathclose{}} = {f^*\mathopen{}\left(X\right)\mathclose{}}) = 1$.

> **NOTE:**
>
> **Example 38 (The best predictor in the best-predictor exercise)** In [Exercise 10](#exr-best-predictor), consider the constant [prediction](#def-prediction) $f_1\mathopen{}\left(X\right)\mathclose{} = 3$. Its [squared-error risk](#def-squared-error-risk) is ${R\mathopen{}\left(f_1\right)\mathclose{}} = 5$. The risk of the conditional mean is ${R\mathopen{}\left(f^*\right)\mathclose{}} = 1$. So $f_1$ has the larger risk. The inequality is strict because $f_1\mathopen{}\left(X\right)\mathclose{} \ne {f^*\mathopen{}\left(X\right)\mathclose{}}$.

> **NOTE:**
>
> **Definition 18 (Residual risk (irreducible risk))** The **residual risk** (also called the **irreducible risk**) is the [squared-error risk](#def-squared-error-risk) of the [conditional expectation function](#def-cond-expectation-function) $\mu$ of [Theorem 12](#thm-risk-decomposition):
>
> $${R\mathopen{}\left(\mu\right)\mathclose{}} = {\mathbb{E}\mathopen{}\left[{\mathopen{}\left({\varepsilon\mathopen{}\left(\mu\right)\mathclose{}}\right)\mathclose{}}^{2}\right]\mathclose{}}$$

> **NOTE:**
>
> **Theorem 14 (The residual risk is the expected conditional variance)** Let $X$ and $Y$ be as in [Theorem 13](#thm-best-predictor). Then the [residual risk](#def-irreducible-risk) is the [expectation](#def-expectation) of the [conditional variance](#def-cond-variance) of $Y$ given $X$:
>
> $${R\mathopen{}\left(\mu\right)\mathclose{}} = {\mathbb{E}\mathopen{}\left[{\operatorname{Var}\mathopen{}\left(Y\mid X\right)\mathclose{}}\right]\mathclose{}}.
> \tag{1}$$

> **NOTE:**
>
> *Proof*. $$\begin{aligned}
> {R\mathopen{}\left(\mu\right)\mathclose{}}
> &= {\mathbb{E}\mathopen{}\left[{\mathopen{}\left({\varepsilon\mathopen{}\left(\mu\right)\mathclose{}}\right)\mathclose{}}^{2}\right]\mathclose{}}
> && \text{(definition of the residual risk)} \\
> &= {\mathbb{E}\mathopen{}\left[{\mathopen{}\left({\mu\mathopen{}\left(X\right)\mathclose{}} - Y\right)\mathclose{}}^{2}\right]\mathclose{}}
> && \text{(definition of the prediction error)} \\
> &= {\mathbb{E}\mathopen{}\left[{\mathopen{}\left(Y- {\mu\mathopen{}\left(X\right)\mathclose{}}\right)\mathclose{}}^{2}\right]\mathclose{}}
> && \text{(a square is unchanged by negation)} \\
> &= {\mathbb{E}\mathopen{}\left[{\mathopen{}\left(Y- {\mathbb{E}\mathopen{}\left[Y\mid X\right]\mathclose{}}\right)\mathclose{}}^{2}\right]\mathclose{}}
> && \text{(definition of } \mu\text{)} \\
> &= {\mathbb{E}\mathopen{}\left[{{\mathbb{E}\mathopen{}\left[{\mathopen{}\left(Y- {\mathbb{E}\mathopen{}\left[Y\mid X\right]\mathclose{}}\right)\mathclose{}}^{2} \mid X\right]\mathclose{}}}\right]\mathclose{}}
> && \text{(law of total expectation)} \\
> &= {\mathbb{E}\mathopen{}\left[{\operatorname{Var}\mathopen{}\left(Y\mid X\right)\mathclose{}}\right]\mathclose{}}
> && \text{(definition of conditional variance)}
> \end{aligned}$$

> **NOTE:**
>
> *Remark 9* (The residual risk does not depend on the prediction function). The [residual risk](#def-irreducible-risk) depends only on the [joint distribution](random-variables.llms.md#def-joint-distribution) of $(X, Y)$ and not on the prediction function $f$, so no choice of $f$ can achieve a smaller risk. It is the minimum only among [prediction functions](#def-prediction-function) of the given $X$: the [outcome](#def-outcome) may also depend on variables that $X$ leaves out, and those variables are part of the unexplained variation $Y- {\mathbb{E}\mathopen{}\left[Y\mid X\right]\mathclose{}}$. Measuring one of them and adding it to the variables in $X$ can lower the residual risk, as in [Example 40](#exm-irreducible-risk-added-predictor). [\[15, Sec. 2.1.1\]](#ref-james2021islr2e), p. 18 makes the same point: the error term “may contain unmeasured variables that are useful in predicting \[$Y$\]”.

> **NOTE:**
>
> **Example 39 (Residual risk in the best-predictor exercise)** In [Exercise 10](#exr-best-predictor), ${\operatorname{Var}\mathopen{}\left(Y\mid X= 0\right)\mathclose{}} = 1$ and ${\operatorname{Var}\mathopen{}\left(Y\mid X= 1\right)\mathclose{}} = 1$, so the [residual risk](#def-irreducible-risk) is ${\mathbb{E}\mathopen{}\left[{\operatorname{Var}\mathopen{}\left(Y\mid X\right)\mathclose{}}\right]\mathclose{}} = 1$.

> **NOTE:**
>
> **Example 40 (Adding a predictor lowers the residual risk)** Let $X_1$, $X_2$ and $\varepsilon$ be [independent](independence.llms.md#def-indpt), with ${\operatorname{Var}\mathopen{}\left(X_2\right)\mathclose{}} = 1$ and ${\operatorname{Var}\mathopen{}\left(\varepsilon\right)\mathclose{}} = 1$, and let $Y= X_1 + X_2 + \varepsilon$. A [prediction](#def-prediction) from $X_1$ alone has [conditional variance](#def-cond-variance) ${\operatorname{Var}\mathopen{}\left(Y\mid X_1\right)\mathclose{}} = {\operatorname{Var}\mathopen{}\left(X_2\right)\mathclose{}} + {\operatorname{Var}\mathopen{}\left(\varepsilon\right)\mathclose{}} = 2$, so the [residual risk](#def-irreducible-risk) is $2$. A prediction from $(X_1, X_2)$ has conditional variance ${\operatorname{Var}\mathopen{}\left(Y\mid X_1, X_2\right)\mathclose{}} = {\operatorname{Var}\mathopen{}\left(\varepsilon\right)\mathclose{}} = 1$, so the residual risk is $1$.

> **NOTE:**
>
> **Definition 19 (Reducible risk)** The **reducible risk** of a [prediction function](#def-prediction-function) $f$ is the [expectation](#def-expectation) of the squared difference between ${f\mathopen{}\left(X\right)\mathclose{}}$ and the [conditional mean](#def-cond-expectation-function) ${\mu\mathopen{}\left(X\right)\mathclose{}}$ of the [outcome](#def-outcome):
>
> $${\mathbb{E}\mathopen{}\left[{\mathopen{}\left({f\mathopen{}\left(X\right)\mathclose{}} - {\mu\mathopen{}\left(X\right)\mathclose{}}\right)\mathclose{}}^{2}\right]\mathclose{}}$$

> **NOTE:**
>
> **Proposition 3 (The reducible risk is zero only for the conditional mean)** The [reducible risk](#def-reducible-risk) is zero [if and only if](https://morrison-lab.github.io/mcs/proof-writing.html#def-iff) the [prediction function](#def-prediction-function) $f$ equals the [conditional expectation function](#def-cond-expectation-function) with [probability](probability-basics.llms.md#def-probability) 1:
>
> $${\mathbb{E}\mathopen{}\left[{\mathopen{}\left({\mathbb{E}\mathopen{}\left[Y\mid X\right]\mathclose{}} - {f\mathopen{}\left(X\right)\mathclose{}}\right)\mathclose{}}^{2}\right]\mathclose{}} = 0
> \iff
> \mathbb{P}({f\mathopen{}\left(X\right)\mathclose{}} = {\mathbb{E}\mathopen{}\left[Y\mid X\right]\mathclose{}}) = 1$$

> **NOTE:**
>
> *Proof*. Write $Z = {\mathopen{}\left({\mathbb{E}\mathopen{}\left[Y\mid X\right]\mathclose{}} - {f\mathopen{}\left(X\right)\mathclose{}}\right)\mathclose{}}^{2}$. Since $x^2 \ge 0$ for every $x$, with $x^2 = 0$ only at $x = 0$, $Z \ge 0$, and $Z = 0$ exactly when ${f\mathopen{}\left(X\right)\mathclose{}} = {\mathbb{E}\mathopen{}\left[Y\mid X\right]\mathclose{}}$.
>
> **(**$\Leftarrow$) If $\mathbb{P}(Z = 0) = 1$, then $Z$ takes the value 0 with [probability](probability-basics.llms.md#def-probability) 1, so ${\mathbb{E}\mathopen{}\left[Z\right]\mathclose{}} = 0$ by the [definition of expectation](#def-expectation).
>
> **(**$\Rightarrow$) Suppose ${\mathbb{E}\mathopen{}\left[Z\right]\mathclose{}} = 0$, and fix $a > 0$. Since $Z \ge 0$, and $Z \ge a$ on the [event](probability-basics.llms.md#def-event) ${\mathopen{}\left\{Z \ge a\right\}\mathclose{}}$:
>
> $$\begin{aligned}
> Z &\ge a \cdot\text{1}_{Z \ge a}
> && \text{(on } {\mathopen{}\left\{Z \ge a\right\}\mathclose{}} \text{ the right side is } a \le Z \text{; elsewhere it is } 0 \le Z \text{)}
> \\ {\mathbb{E}\mathopen{}\left[Z\right]\mathclose{}} &\ge {\mathbb{E}\mathopen{}\left[a \cdot\text{1}_{Z \ge a}\right]\mathclose{}}
> && \text{(expectation preserves inequalities)}
> \\ &= a \cdot\mathbb{P}(Z \ge a)
> && \text{(the expectation of an indicator is the probability of its event)}
> \end{aligned}$$
>
> With ${\mathbb{E}\mathopen{}\left[Z\right]\mathclose{}} = 0$, the displayed chain gives $a \cdot\mathbb{P}(Z \ge a) \le 0$, so $\mathbb{P}(Z \ge a) = 0$. The events ${\mathopen{}\left\{Z \ge 1/n\right\}\mathclose{}}$ for $n = 1, 2, \ldots$ increase to the event ${\mathopen{}\left\{Z > 0\right\}\mathclose{}}$, so by the [continuity of probability](probability-basics.llms.md#thm-continuity-probability):
>
> $$\begin{aligned}
> \mathbb{P}(Z > 0)
> &= \lim_{n \to \infty} \mathbb{P}(Z \ge 1/n)
> && \text{(continuity of probability)}
> \\ &= 0
> && \text{(each term is 0, taking } a = 1/n \text{)}
> \end{aligned}$$
>
> Hence $\mathbb{P}(Z = 0) = 1 - \mathbb{P}(Z > 0) = 1$.

> **NOTE:**
>
> **Example 41 (Reducible risk in the best-predictor exercise)** In [Exercise 10](#exr-best-predictor), the constant [prediction function](#def-prediction-function) $f_1$, with $f_1\mathopen{}\left(X\right)\mathclose{} = 3$, has [reducible risk](#def-reducible-risk) $5 - 1 = 4$, and the prediction function $f_2$, with $f_2\mathopen{}\left(X\right)\mathclose{} = 4X$, has reducible risk $2 - 1 = 1$.

> **NOTE:**
>
> *Remark*. This characterization of the best predictor under squared error loss follows Hastie et al. [\[13, Sec. 2.4\]](#ref-hastie2009elements), eq. 2.11. The risk identity in [Theorem 12](#thm-risk-decomposition)
>
> $${\mathbb{E}\mathopen{}\left[{\mathopen{}\left(Y- {f\mathopen{}\left(X\right)\mathclose{}}\right)\mathclose{}}^{2}\right]\mathclose{}} = {\mathbb{E}\mathopen{}\left[{\mathopen{}\left(Y- {\mathbb{E}\mathopen{}\left[Y\mid X\right]\mathclose{}}\right)\mathclose{}}^{2}\right]\mathclose{}} + {\mathbb{E}\mathopen{}\left[{\mathopen{}\left({\mathbb{E}\mathopen{}\left[Y\mid X\right]\mathclose{}} - {f\mathopen{}\left(X\right)\mathclose{}}\right)\mathclose{}}^{2}\right]\mathclose{}}$$
>
> shows that the total squared-error risk is the sum of the residual risk ([Definition 18](#def-irreducible-risk)) and the reducible risk ([Definition 19](#def-reducible-risk)). James et al. [\[15, Sec. 2.1.1\]](#ref-james2021islr2e), pp. 18–19 calls the squared difference between a [prediction function](#def-prediction-function) and the [conditional mean](#def-cond-expectation-function) the “reducible error”.

> **NOTE:**
>
> **Corollary 4 (Conditional mean as the minimizer of squared-error risk)** Let $X$ and $Y$ be [jointly distributed](random-variables.llms.md#def-jointly-distributed) random variables with ${\mathbb{E}\mathopen{}\left[Y^2\right]\mathclose{}} < \infty$. Among [prediction functions](#def-prediction-function) $f$ with ${\mathbb{E}\mathopen{}\left[{f\mathopen{}\left(X\right)\mathclose{}}^2\right]\mathclose{}} < \infty$, the [conditional expectation function](#def-cond-expectation-function) is a [minimizer](https://morrison-lab.github.io/mds/algebra-basics.html#def-global-minimizer) of the [squared-error risk](#def-squared-error-risk):
>
> $${\mathbb{E}\mathopen{}\left[Y\mid X\right]\mathclose{}} \in \arg \min_{f} {\mathbb{E}\mathopen{}\left[{\mathopen{}\left(Y- {f\mathopen{}\left(X\right)\mathclose{}}\right)\mathclose{}}^{2}\right]\mathclose{}},$$
>
> where $\arg \min$ is the [set of minimizers](https://morrison-lab.github.io/mds/algebra-basics.html#def-argmin).

> **NOTE:**
>
> *Proof*. By [Theorem 13](#thm-best-predictor), ${f^*\mathopen{}\left(X\right)\mathclose{}} = {\mathbb{E}\mathopen{}\left[Y\mid X\right]\mathclose{}}$ has [risk](#def-risk) no larger than that of any [prediction function](#def-prediction-function) $f$, so it is a [minimizer](https://morrison-lab.github.io/mds/algebra-basics.html#def-global-minimizer).

> **NOTE:**
>
> **Example 42 (The minimizer in the best-predictor exercise)** In [Exercise 10](#exr-best-predictor), the [conditional expectation function](#def-cond-expectation-function) ${f^*\mathopen{}\left(X\right)\mathclose{}}$ has [risk](#def-risk) $1$. The constant [prediction function](#def-prediction-function) $f_1$, with $f_1\mathopen{}\left(X\right)\mathclose{} = 3$, has risk $5$ and $f_2\mathopen{}\left(X\right)\mathclose{} = 4X$ has risk $2$, both larger than $1$. So $f^*$ is the [minimizer](https://morrison-lab.github.io/mds/algebra-basics.html#def-global-minimizer) among the three.

> **NOTE:**
>
> **Corollary 5 (The minimizer of squared-error risk is unique up to probability-1 equality)** Let $X$ and $Y$ be [jointly distributed](random-variables.llms.md#def-jointly-distributed) random variables with ${\mathbb{E}\mathopen{}\left[Y^2\right]\mathclose{}} < \infty$. Every [prediction function](#def-prediction-function) $f$ with ${\mathbb{E}\mathopen{}\left[{f\mathopen{}\left(X\right)\mathclose{}}^2\right]\mathclose{}} < \infty$ that is a [minimizer](https://morrison-lab.github.io/mds/algebra-basics.html#def-global-minimizer) of the [squared-error risk](#def-squared-error-risk) (see [Corollary 4](#cor-best-predictor-argmin)) satisfies:
>
> $$\mathbb{P}({f\mathopen{}\left(X\right)\mathclose{}} = {\mathbb{E}\mathopen{}\left[Y\mid X\right]\mathclose{}}) = 1$$

> **NOTE:**
>
> *Proof*. If $f$ is a [minimizer](https://morrison-lab.github.io/mds/algebra-basics.html#def-global-minimizer), its [risk](#def-risk) equals that of $f^*$, so the equality case of [Theorem 13](#thm-best-predictor) gives $\mathbb{P}({f\mathopen{}\left(X\right)\mathclose{}} = {f^*\mathopen{}\left(X\right)\mathclose{}}) = 1$.

> **NOTE:**
>
> **Example 43 (Uniqueness in the best-predictor exercise)** In [Exercise 10](#exr-best-predictor), $f_2\mathopen{}\left(X\right)\mathclose{} = 4X$ differs from ${f^*\mathopen{}\left(X\right)\mathclose{}}$ when $X= 0$, which has probability $0.5$. So $f_2$ is not a [minimizer](https://morrison-lab.github.io/mds/algebra-basics.html#def-global-minimizer), which matches its [risk](#def-risk) $2$ being larger than $1$.

# 4 Entropy and cross-entropy

> **NOTE:**
>
> **Definition 20 (Surprisal (**self-information**, **information content**))**  
>
> The **surprisal** of a possible value $x$ of a [discrete random variable](random-variables.llms.md#def-discrete-rv) $X$ with $\mathbb{P}(X=x) > 0$ is
>
> $${\mathbb{S}\mathopen{}\left(x\right)\mathclose{}} \stackrel{\text{def}}{=}-\log \mathbb{P}(X=x).$$
>
> The surprisal is also called the **self-information** [\[16, p. 73\]](#ref-goodfellow2016deep) or the **information content** [\[17, p. 49\]](#ref-bishop2006prml) of $x$. With the natural logarithm, the surprisal is measured in [nats](https://morrison-lab.github.io/ids/entropy.html#def-nat), and with base 2 in [bits](https://morrison-lab.github.io/ids/entropy.html#def-bit). Evaluating ${\mathbb{S}\mathopen{}\left(\cdot\right)\mathclose{}}$ at the [random variable](random-variables.llms.md#def-random-variable) $X$ itself gives the random variable ${\mathbb{S}\mathopen{}\left(X\right)\mathclose{}}$, whose value is ${\mathbb{S}\mathopen{}\left(x\right)\mathclose{}}$ when $X = x$. The notation leaves the [probability mass function](random-variables.llms.md#def-pmf) of $X$ implicit.

> **NOTE:**
>
> **Example 44 (Surprisal of the values of a biased coin flip)**  
>
> Let $X$ be $1$ if one flip of a coin lands heads and $0$ if it lands tails, with $\mathbb{P}(X=1) = \tfrac{1}{4}$ and $\mathbb{P}(X=0) = \tfrac{3}{4}$. Using [logarithms](https://morrison-lab.github.io/mds/algebra-exponentials.html#def-logarithm) to [base](https://morrison-lab.github.io/mds/algebra-exponentials.html#def-power-base) 2, so that [surprisal](#def-surprisal) is measured in [bits](https://morrison-lab.github.io/ids/entropy.html#def-bit), the surprisal of the value $1$ (heads) is ${\mathbb{S}\mathopen{}\left(1\right)\mathclose{}} = -\log_2 \tfrac{1}{4} = 2$ bits, and the surprisal of the value $0$ (tails) is ${\mathbb{S}\mathopen{}\left(0\right)\mathclose{}} = -\log_2 \tfrac{3}{4} = \log_2 \tfrac{4}{3} \approx 0.415$ bits. For a fair coin, each value of $X$ has surprisal $-\log_2 \tfrac{1}{2} = 1$ bit.

> **NOTE:**
>
> *Remark 10* (Rarer values are more surprising). A possible value $x$ with [probability](probability-basics.llms.md#def-probability) $\mathbb{P}(X=x) = 1$ has [surprisal](#def-surprisal) $0$, and the surprisal grows without bound as $\mathbb{P}(X=x) \to 0$.

> **NOTE:**
>
> **Definition 21 (Surprisal of a value of a continuous random variable)**  
>
> The **surprisal** of a possible value $x$ of a [continuous random variable](random-variables.llms.md#def-continuous-rv) $X$ with [probability density function](random-variables.llms.md#def-pdf) $\mathbb{p}(X=x)$ and $\mathbb{p}(X=x) > 0$ is
>
> $${\mathbb{s}\mathopen{}\left(x\right)\mathclose{}} \stackrel{\text{def}}{=}-\log \mathbb{p}(X=x).$$
>
> This extends the [surprisal](#def-surprisal) of a value of a [discrete random variable](random-variables.llms.md#def-discrete-rv), with the [density](random-variables.llms.md#def-pdf) in place of the [probability](probability-basics.llms.md#def-probability). It is written with a lowercase $\mathbb{s}$, as the density $\mathbb{p}$ is, and the surprisal of a [discrete](random-variables.llms.md#def-discrete-rv) value with a capital $\mathbb{S}$, as the probability $\mathbb{P}$ is.

> **NOTE:**
>
> **Example 45 (Surprisal of a value of a uniform random variable)** Let $X$ be [uniformly distributed](random-variables.llms.md#def-uniform) on the interval from $0$ to $a > 0$, so that its [density](random-variables.llms.md#def-pdf) is $\mathbb{p}(X=x) = 1/a$ for $x \in (0, a)$. Every value in the interval has [surprisal](#def-surprisal-continuous)
>
> $${\mathbb{s}\mathopen{}\left(x\right)\mathclose{}} = -\log \tfrac{1}{a} = \log a.$$
>
> With $a = \tfrac{1}{2}$ and logarithms to base 2, the surprisal of every value is $\log_2 \tfrac{1}{2} = -1$ bit. A density value can exceed $1$, so unlike the surprisal of a [discrete](random-variables.llms.md#def-discrete-rv) value, it can be negative.

> **NOTE:**
>
> **Definition 22 (Entropy (differential entropy, for continuous random variables))** The **entropy** of a [discrete](random-variables.llms.md#def-discrete-rv) or [continuous random variable](random-variables.llms.md#def-continuous-rv) $X$ is the [expectation](#def-expectation) of its [surprisal](#def-surprisal) ([discrete](random-variables.llms.md#def-discrete-rv) or [continuous](#def-surprisal-continuous)) [\[18\]](#ref-wikipedia_entropy_information_theory), [\[19, Sec. 8.1\]](#ref-cover2006elements), when that expectation exists:
>
> $${\mathbb{H}\mathopen{}\left(X\right)\mathclose{}} \stackrel{\text{def}}{=}
> \begin{cases}
> {\mathbb{E}\mathopen{}\left[{\mathbb{S}\mathopen{}\left(X\right)\mathclose{}}\right]\mathclose{}} & \text{if } X \text{ is discrete,} \\
> {\mathbb{E}\mathopen{}\left[{\mathbb{s}\mathopen{}\left(X\right)\mathclose{}}\right]\mathclose{}} & \text{if } X \text{ is continuous.}
> \end{cases}$$
>
> For a [continuous random variable](random-variables.llms.md#def-continuous-rv), the entropy is also called the **differential entropy**.

> **NOTE:**
>
> **Theorem 15 (Entropy of a discrete random variable)** Let $X$ be a [discrete random variable](random-variables.llms.md#def-discrete-rv) with [probability mass function](random-variables.llms.md#def-pmf) $\mathbb{P}(X=x)$. Then
>
> $${\mathbb{H}\mathopen{}\left(X\right)\mathclose{}} = -\sum_{x \in \mathcal{R}(X)} \mathbb{P}(X=x) \log \mathbb{P}(X=x).$$
>
> A term with $\mathbb{P}(X=x) = 0$ is taken to be $0$, because $p \log p \to 0$ as $p \to 0$.

> **NOTE:**
>
> *Proof*. Let $g(x) \stackrel{\text{def}}{=}{\mathbb{S}\mathopen{}\left(x\right)\mathclose{}} = -\log \mathbb{P}(X=x)$, which is finite for each value $x$ with $\mathbb{P}(X=x) > 0$. Then [LOTUS](#thm-lotus) gives
>
> $$\begin{aligned}
> {\mathbb{H}\mathopen{}\left(X\right)\mathclose{}}
> &= {\mathbb{E}\mathopen{}\left[{\mathbb{S}\mathopen{}\left(X\right)\mathclose{}}\right]\mathclose{}} && \text{(definition of entropy)} \\
> &= {\mathbb{E}\mathopen{}\left[g(X)\right]\mathclose{}} && \text{(definition of } g \text{)} \\
> &= \sum_{x \in \mathcal{R}(X)} g(x) \cdot\mathbb{P}(X=x) && \text{(LOTUS)} \\
> &= -\sum_{x \in \mathcal{R}(X)} \mathbb{P}(X=x) \log \mathbb{P}(X=x). && \text{(definition of } g \text{)}
> \end{aligned}$$

> **NOTE:**
>
> **Theorem 16 (Entropy of a continuous random variable)** Let $X$ be a [continuous random variable](random-variables.llms.md#def-continuous-rv) with [probability density function](random-variables.llms.md#def-pdf) $\mathbb{p}(X=x)$. Then
>
> $${\mathbb{H}\mathopen{}\left(X\right)\mathclose{}} = -\int_{x \in \mathcal{R}(X)} \mathbb{p}(X=x) \log \mathbb{p}(X=x) \, dx.$$
>
> The integrand is taken to be $0$ where $\mathbb{p}(X=x) = 0$, because $p \log p \to 0$ as $p \to 0$.

> **NOTE:**
>
> *Proof*. Let $g(x) \stackrel{\text{def}}{=}{\mathbb{s}\mathopen{}\left(x\right)\mathclose{}} = -\log \mathbb{p}(X=x)$. Then [LOTUS](#thm-lotus) gives
>
> $$\begin{aligned}
> {\mathbb{H}\mathopen{}\left(X\right)\mathclose{}}
> &= {\mathbb{E}\mathopen{}\left[{\mathbb{s}\mathopen{}\left(X\right)\mathclose{}}\right]\mathclose{}} && \text{(definition of entropy)} \\
> &= {\mathbb{E}\mathopen{}\left[g(X)\right]\mathclose{}} && \text{(definition of } g \text{)} \\
> &= \int_{x \in \mathcal{R}(X)} g(x) \cdot\mathbb{p}(X=x) \, dx && \text{(LOTUS)} \\
> &= -\int_{x \in \mathcal{R}(X)} \mathbb{p}(X=x) \log \mathbb{p}(X=x) \, dx. && \text{(definition of } g \text{)}
> \end{aligned}$$

> **NOTE:**
>
> **Example 46 (Entropy of a uniform random variable)** Let $X$ be [uniformly distributed](random-variables.llms.md#def-uniform) on the interval from $0$ to $a > 0$, as in [Example 45](#exm-surprisal-uniform). By [Theorem 16](#thm-entropy-continuous),
>
> $$\begin{aligned}
> {\mathbb{H}\mathopen{}\left(X\right)\mathclose{}}
> &= -\int_0^a \tfrac{1}{a} \log \tfrac{1}{a} \, dx \\
> &= \log a.
> \end{aligned}$$
>
> Every value has the same [surprisal](#def-surprisal-continuous) $\log a$, so its [expectation](#def-expectation) is also $\log a$. With $a = \tfrac{1}{2}$ and logarithms to base 2, the [entropy](#def-entropy) is $-1$ bit. The entropy of a [continuous random variable](random-variables.llms.md#def-continuous-rv) can be negative [\[19\]](#ref-cover2006elements), Example 8.1.1.

> **NOTE:**
>
> *Remark 11* (The base of the logarithm is a unit). With the natural logarithm, [entropy](#def-entropy) is measured in [*nats*](https://morrison-lab.github.io/ids/entropy.html#def-nat). With base 2, it is measured in [*bits*](https://morrison-lab.github.io/ids/entropy.html#def-bit). Changing the base multiplies every entropy by the same positive constant. It does not change which distribution has the larger entropy.

> **NOTE:**
>
> **Example 47 (Entropy of a coin flip)** Let $X$ be the result of one flip of a coin with $\mathbb{P}(X=1) = \pi$ and $\mathbb{P}(X=0) = 1 - \pi$ ([Bernoulli distribution](random-variables.llms.md#def-bernoulli)). By [Theorem 15](#thm-entropy-discrete), using logarithms to base 2,
>
> $$H(X) = -\pi\log_2 \pi- (1 - \pi) \log_2 (1 - \pi).$$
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
> The outcome is known in advance, so there is no uncertainty to measure. An entropy of $0$ means that all of the probability is on one outcome.

> **NOTE:**
>
> **Theorem 17 (Entropy of a discrete random variable is nonnegative)** Let $X$ be a [discrete random variable](random-variables.llms.md#def-discrete-rv). Then
>
> $${\mathbb{H}\mathopen{}\left(X\right)\mathclose{}} \ge 0.$$

> **NOTE:**
>
> *Proof*. For each value $x$ with $\mathbb{P}(X=x) > 0$, the [probability](probability-basics.llms.md#def-probability) satisfies $\mathbb{P}(X=x) \le 1$, so $\log \mathbb{P}(X=x) \le 0$. Hence the [surprisal](#def-surprisal) ${\mathbb{S}\mathopen{}\left(x\right)\mathclose{}} = -\log \mathbb{P}(X=x)$ is nonnegative. The [expectation](#def-expectation) of a nonnegative [random variable](random-variables.llms.md#def-random-variable) is nonnegative, so ${\mathbb{H}\mathopen{}\left(X\right)\mathclose{}} = {\mathbb{E}\mathopen{}\left[{\mathbb{S}\mathopen{}\left(X\right)\mathclose{}}\right]\mathclose{}} \ge 0$.

> **NOTE:**
>
> **Example 48 (Entropy of a random variable that is not random)** Let $X$ be a [discrete random variable](random-variables.llms.md#def-discrete-rv) that takes one value $x_0$ with [probability](probability-basics.llms.md#def-probability) $1$. By [Theorem 15](#thm-entropy-discrete), the [entropy](#def-entropy) of $X$ is
>
> $${\mathbb{H}\mathopen{}\left(X\right)\mathclose{}} = -1 \cdot \log 1 = 0.$$
>
> The value $0$ is the smallest that [Theorem 17](#thm-entropy-discrete-nonnegative) allows, and the fair coin in [Example 47](#exm-entropy-coin) has a larger entropy.

> **NOTE:**
>
> **Theorem 18 (Rescaling changes entropy by the log of the scale)** Let $X$ be a [continuous random variable](random-variables.llms.md#def-continuous-rv) with [entropy](#def-entropy) ${\mathbb{H}\mathopen{}\left(X\right)\mathclose{}}$, and let $a \ne 0$ be a [real number](https://morrison-lab.github.io/mcs/number-systems.html#def-real-numbers). Then
>
> $${\mathbb{H}\mathopen{}\left(aX\right)\mathclose{}} = {\mathbb{H}\mathopen{}\left(X\right)\mathclose{}} + \log \mathopen{}\left|a\right|\mathclose{}.$$
>
> [\[19\]](#ref-cover2006elements), Theorem 8.6.4

> **NOTE:**
>
> *Proof*. Let $Y \stackrel{\text{def}}{=}aX$. The [density](random-variables.llms.md#def-pdf) of $Y$ is
>
> $$\mathbb{p}(Y=y) = \frac{1}{\mathopen{}\left|a\right|\mathclose{}} {\mathbb{p}\mathopen{}\left(X = \frac{y}{a}\right)\mathclose{}}.$$
>
> At the value $y = ax$, the density of $Y$ is therefore $1/\mathopen{}\left|a\right|\mathclose{}$ times the density of $X$ at $x$. That relation holds at every value $x$, so it holds between the [random variables](random-variables.llms.md#def-random-variable). Taking $-\log$ of both sides turns this relation into one between [surprisals](#def-surprisal):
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
> **Theorem 19 (Shifting does not change entropy)** Let $X$ be a [continuous random variable](random-variables.llms.md#def-continuous-rv) with [entropy](#def-entropy) ${\mathbb{H}\mathopen{}\left(X\right)\mathclose{}}$, and let $c$ be a [real number](https://morrison-lab.github.io/mcs/number-systems.html#def-real-numbers). Then
>
> $${\mathbb{H}\mathopen{}\left(X + c\right)\mathclose{}} = {\mathbb{H}\mathopen{}\left(X\right)\mathclose{}}.$$
>
> [\[19\]](#ref-cover2006elements), Theorem 8.6.3

> **NOTE:**
>
> *Proof*. Let $Y \stackrel{\text{def}}{=}X + c$. The [density](random-variables.llms.md#def-pdf) of $Y$ is
>
> $$\mathbb{p}(Y=y) = \mathbb{p}(X=y-c).$$
>
> At the value $y = x + c$, the density of $Y$ therefore matches the density of $X$ at $x$. That relation holds at every value $x$, so it holds between the [random variables](random-variables.llms.md#def-random-variable). So the [surprisal](#def-surprisal) of $X + c$ matches the surprisal of $X$:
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
> **Example 49 (Rescaling and shifting a uniform random variable)** Let $X$ be [uniformly distributed](random-variables.llms.md#def-uniform) between $0$ and $1$. By [Example 46](#exm-entropy-uniform) with $a = 1$, the [entropy](#def-entropy) of $X$ is ${\mathbb{H}\mathopen{}\left(X\right)\mathclose{}} = \log 1 = 0$.
>
> For a number $a > 0$, the [random variable](random-variables.llms.md#def-random-variable) $aX$ is uniformly distributed between $0$ and $a$, so [Example 46](#exm-entropy-uniform) gives ${\mathbb{H}\mathopen{}\left(aX\right)\mathclose{}} = \log a$. That value matches [Theorem 18](#thm-entropy-scaling), which gives ${\mathbb{H}\mathopen{}\left(aX\right)\mathclose{}} = {\mathbb{H}\mathopen{}\left(X\right)\mathclose{}} + \log a = 0 + \log a$.
>
> For a number $c$, the random variable $X + c$ is uniformly distributed between $c$ and $c + 1$. Its [density](random-variables.llms.md#def-pdf) is $1$ between $c$ and $c + 1$, so by [Theorem 16](#thm-entropy-continuous), its entropy is $-\int_c^{c+1} 1 \cdot \log 1 \, dx = 0 = {\mathbb{H}\mathopen{}\left(X\right)\mathclose{}}$, as [Theorem 19](#thm-entropy-shift) states.

> **NOTE:**
>
> **Theorem 20 (Entropy of a quantized random variable)** Let $X$ be a [continuous random variable](random-variables.llms.md#def-continuous-rv) whose [density](random-variables.llms.md#def-pdf) is [continuous](https://morrison-lab.github.io/mds/calculus-integration.html#def-continuous) and is $0$ outside a [bounded](https://morrison-lab.github.io/mds/algebra-sums.html#def-bounded) [interval](https://morrison-lab.github.io/mcs/chapters/sets.html#def-interval). For a bin width $\Delta > 0$, let $X^\Delta$ be the [discrete random variable](random-variables.llms.md#def-discrete-rv) that equals $i$ when $i\Delta \le X < (i+1)\Delta$. Then
>
> $${\mathbb{H}\mathopen{}\left(X^\Delta\right)\mathclose{}} + \log \Delta \to {\mathbb{H}\mathopen{}\left(X\right)\mathclose{}} \quad \text{as } \Delta \to 0.$$
>
> [\[19\]](#ref-cover2006elements), Theorem 8.3.1

> **NOTE:**
>
> *Proof*. Only [finitely many](https://morrison-lab.github.io/mcs/chapters/sets.html#def-finite-set) bins meet the [bounded](https://morrison-lab.github.io/mds/algebra-sums.html#def-bounded) [interval](https://morrison-lab.github.io/mcs/chapters/sets.html#def-interval), so ${\mathbb{H}\mathopen{}\left(X^\Delta\right)\mathclose{}}$ is a [finite](https://morrison-lab.github.io/mcs/chapters/sets.html#def-finite-set) [sum](https://morrison-lab.github.io/mds/algebra-sums.html#def-summation) over those bins. Because the [density](random-variables.llms.md#def-pdf) is [continuous](https://morrison-lab.github.io/mds/calculus-integration.html#def-continuous), in every bin it takes the value $\mathbb{P}(i\Delta \le X < (i+1)\Delta)/\Delta$ at some point $x_i$ of that bin. If the density is [constant](https://morrison-lab.github.io/mds/algebra-exponentials.html#def-constant-function) on the bin, any point of the bin takes that value. Otherwise $\mathbb{P}(i\Delta \le X < (i+1)\Delta)/\Delta$ equals $\frac{1}{\Delta}\int_{i\Delta}^{(i+1)\Delta} \mathbb{p}(X=x)\,dx$, the density’s [integral](https://morrison-lab.github.io/mds/calculus-integration.html#def-riemann-integral) over the bin divided by the bin’s width, so the value lies strictly between the [minimum](https://morrison-lab.github.io/mds/algebra-basics.html#def-minimum) and the [maximum](https://morrison-lab.github.io/mds/algebra-basics.html#def-maximum) of the density on the closed bin, so by [continuity](https://morrison-lab.github.io/mds/calculus-integration.html#def-continuous) the density takes it at a point strictly between the two, which is inside the bin. By the choice of $x_i$, the [probability mass](random-variables.llms.md#def-pmf) of $X^\Delta$ at $i$ is $\mathbb{P}(X^\Delta = i) = \mathbb{p}(X=x_i)\,\Delta$. By [Theorem 15](#thm-entropy-discrete), with each sum over the bins of positive [probability](probability-basics.llms.md#def-probability) (a bin of probability $0$ adds nothing to the [entropy](#def-entropy)),
>
> $$\begin{aligned}
> {\mathbb{H}\mathopen{}\left(X^\Delta\right)\mathclose{}}
> &= -\sum_i \mathbb{p}(X=x_i)\,\Delta \log \mathopen{}\left(\mathbb{p}(X=x_i)\,\Delta\right)\mathclose{} \\
> &= -\sum_i \Delta\, \mathbb{p}(X=x_i) \log \mathbb{p}(X=x_i) - \sum_i \mathbb{p}(X=x_i)\,\Delta \log \Delta && \text{(log of a product)} \\
> &= -\sum_i \Delta\, \mathbb{p}(X=x_i) \log \mathbb{p}(X=x_i) - \log \Delta. && \text{(the masses sum to } 1 \text{)}
> \end{aligned}$$
>
> Adding $\log \Delta$ to both sides leaves the first sum. A bin of probability $0$ has density $0$ throughout, because a continuous density is never negative, so that bin adds $0$ to this sum too, by the convention $0 \log 0 = 0$ of [Theorem 16](#thm-entropy-continuous). The sum is therefore a [Riemann sum](https://morrison-lab.github.io/mds/calculus-integration.html#def-riemann-sum) for $-\int \mathbb{p}(X=x) \log \mathbb{p}(X=x)\, dx$ over the bounded interval, with mesh $\Delta$ (the bin grid need not line up with where the interval starts and ends, because the density is $0$ outside it), whose [integrand](https://morrison-lab.github.io/mds/calculus-integration.html#def-integrand) is [continuous](https://morrison-lab.github.io/mds/calculus-integration.html#def-continuous). By [Theorem 16](#thm-entropy-continuous), the value of that integral is ${\mathbb{H}\mathopen{}\left(X\right)\mathclose{}}$, and a Riemann sum [converges](https://morrison-lab.github.io/mds/calculus-integration.html#thm-riemann-general) to its [Riemann integral](https://morrison-lab.github.io/mds/calculus-integration.html#def-riemann-integral) as $\Delta \to 0$.

> **NOTE:**
>
> **Corollary 6 (Entropy of a quantized random variable grows without bound)** In the setting of [Theorem 20](#thm-entropy-quantization), the [entropy](#def-entropy) of the quantized variable tends to $\infty$ as the bin width shrinks:
>
> $${\mathbb{H}\mathopen{}\left(X^\Delta\right)\mathclose{}} \to \infty \quad \text{as } \Delta \to 0.$$

> **NOTE:**
>
> *Proof*. By [Theorem 20](#thm-entropy-quantization), ${\mathbb{H}\mathopen{}\left(X^\Delta\right)\mathclose{}} + \log \Delta \to {\mathbb{H}\mathopen{}\left(X\right)\mathclose{}}$ as $\Delta \to 0$. Moving $\log \Delta$ to the other side,
>
> $${\mathbb{H}\mathopen{}\left(X^\Delta\right)\mathclose{}} = \mathopen{}\left({\mathbb{H}\mathopen{}\left(X^\Delta\right)\mathclose{}} + \log \Delta\right)\mathclose{} - \log \Delta.$$
>
> The first quantity on the right tends to ${\mathbb{H}\mathopen{}\left(X\right)\mathclose{}}$, not $\pm\infty$: the [density](random-variables.llms.md#def-pdf) is [continuous](https://morrison-lab.github.io/mds/calculus-integration.html#def-continuous) and $0$ outside a [bounded](https://morrison-lab.github.io/mds/algebra-sums.html#def-bounded) [interval](https://morrison-lab.github.io/mcs/chapters/sets.html#def-interval), so $-\mathbb{p}(X=x) \log \mathbb{p}(X=x)$ is continuous there, with the convention $0 \log 0 = 0$, and a [continuous function](https://morrison-lab.github.io/mds/calculus-integration.html#def-continuous) has an [integral](https://morrison-lab.github.io/mds/calculus-integration.html#def-riemann-integral) over a bounded interval. Also, $-\log \Delta \to \infty$ as $\Delta \to 0$, so ${\mathbb{H}\mathopen{}\left(X^\Delta\right)\mathclose{}} \to \infty$.

> **NOTE:**
>
> **Example 50 (Quantizing a uniform random variable)** Let $X$ be [uniformly distributed](random-variables.llms.md#def-uniform) between $0$ and $1$, and let the bin width be $\Delta = 1/n$ for a positive whole number $n$. Then $X^\Delta$ takes each of $n$ values with [probability](probability-basics.llms.md#def-probability) $1/n$, so by [Theorem 15](#thm-entropy-discrete), its [entropy](#def-entropy) is
>
> $${\mathbb{H}\mathopen{}\left(X^\Delta\right)\mathclose{}} = -n \cdot \tfrac{1}{n} \log \tfrac{1}{n} = \log n = -\log \Delta.$$
>
> Hence ${\mathbb{H}\mathopen{}\left(X^\Delta\right)\mathclose{}} + \log \Delta = 0$, which equals ${\mathbb{H}\mathopen{}\left(X\right)\mathclose{}} = 0$. The [density](random-variables.llms.md#def-pdf) of $X$ jumps at $0$ and $1$, so it is not [continuous](https://morrison-lab.github.io/mds/calculus-integration.html#def-continuous), and [Theorem 20](#thm-entropy-quantization) does not apply as stated. Its conclusion still holds here, because the density takes one value on every bin. Measured in [bits](https://morrison-lab.github.io/ids/entropy.html#def-bit), with $n = 2^k$, the entropy is $k$. It tends to $\infty$ as $k$ grows [\[19\]](#ref-cover2006elements), Example 8.3.1, which agrees with [Corollary 6](#cor-entropy-quantization-diverges).

> **NOTE:**
>
> *Remark 12* (Where the discrete formula comes from). Murphy [\[20, Sec. 2.8.1\]](#ref-murphy2012mlpp), p. 56 gives the [discrete](random-variables.llms.md#def-discrete-rv) formula of [Theorem 15](#thm-entropy-discrete) as the definition, and notes that among distributions on $K$ outcomes it is largest, $\log K$, for the uniform distribution.

> **NOTE:**
>
> **Definition 23 (Surprisal under a mass function or density)** Let $X$ be a [random variable](random-variables.llms.md#def-random-variable), and let $q$ be a [probability mass function](random-variables.llms.md#def-pmf) or [density](random-variables.llms.md#def-pdf) on the possible values of $X$. The **surprisal under** $q$ of a possible value $x$ of $X$ is
>
> $${\mathbb{s}_{q}\mathopen{}\left(x\right)\mathclose{}} \stackrel{\text{def}}{=}-\log q(x),$$
>
> with $-\log 0 \stackrel{\text{def}}{=}\infty$. It is the [surprisal](#def-surprisal) (or its [continuous](#def-surprisal-continuous) form) that $x$ would have if $q$ were the [mass function](random-variables.llms.md#def-pmf) or density of $X$, whether or not it is. Evaluating ${\mathbb{s}_{q}\mathopen{}\left(\cdot\right)\mathclose{}}$ at $X$ itself gives the [random variable](random-variables.llms.md#def-random-variable) ${\mathbb{s}_{q}\mathopen{}\left(X\right)\mathclose{}}$, whose value is ${\mathbb{s}_{q}\mathopen{}\left(x\right)\mathclose{}}$ when $X = x$.

> **NOTE:**
>
> **Example 51 (Surprisal of a fair coin’s values under a biased coin’s mass function)**  
>
> Let $X$ be a fair coin flip, with $X = 1$ for heads and $X = 0$ for tails, so $X$ has [mass function](random-variables.llms.md#def-pmf) $p$ with $p(1) = p(0) = \tfrac{1}{2}$. Let $q$ be the mass function of the biased coin in [Example 44](#exm-surprisal-coin), with $q(1) = \tfrac{1}{4}$ and $q(0) = \tfrac{3}{4}$. Using [logarithms](https://morrison-lab.github.io/mds/algebra-exponentials.html#def-logarithm) to [base](https://morrison-lab.github.io/mds/algebra-exponentials.html#def-power-base) 2, so that [surprisal](#def-surprisal) is measured in [bits](https://morrison-lab.github.io/ids/entropy.html#def-bit), the [surprisal under](#def-surprisal-under) $q$ of the two values is
>
> $$\begin{aligned}
> {\mathbb{s}_{q}\mathopen{}\left(1\right)\mathclose{}} &= -\log_2 \tfrac{1}{4} = 2 \text{ bits}, \\
> {\mathbb{s}_{q}\mathopen{}\left(0\right)\mathclose{}} &= -\log_2 \tfrac{3}{4} \approx 0.415 \text{ bits},
> \end{aligned}$$
>
> while their surprisal under $p$ is ${\mathbb{s}_{p}\mathopen{}\left(1\right)\mathclose{}} = {\mathbb{s}_{p}\mathopen{}\left(0\right)\mathclose{}} = -\log_2 \tfrac{1}{2} = 1$ bit. The surprisal under $q$ of each value depends only on $q$. The mass function $p$ of $X$ enters only through how often ${\mathbb{s}_{q}\mathopen{}\left(X\right)\mathclose{}}$ takes each of its two values, $2$ bits and about $0.415$ bits, which here is with [probability](probability-basics.llms.md#def-probability) $\tfrac{1}{2}$ each.

> **NOTE:**
>
> **Definition 24 (Cross-entropy)** Let $X$ be a [random variable](random-variables.llms.md#def-random-variable) with [probability mass function](random-variables.llms.md#def-pmf) or [density](random-variables.llms.md#def-pdf) $p$, and let $q$ be a [mass function](random-variables.llms.md#def-pmf) or density on the same values. The **cross-entropy** of $q$ relative to $p$ [\[21\]](#ref-wikipedia_cross_entropy) is the [expectation](#def-expectation), when $X$ has [distribution](random-variables.llms.md#def-cdf) $p$, of the [surprisal under](#def-surprisal-under) $q$ of $X$:
>
> $${\mathbb{H}\mathopen{}\left(p, q\right)\mathclose{}} \stackrel{\text{def}}{=}{\mathbb{E}_{X \sim p}\mathopen{}\left[{\mathbb{s}_{q}\mathopen{}\left(X\right)\mathclose{}}\right]\mathclose{}}.$$
>
> The subscript $X \sim p$ records that $p$ is the distribution of $X$ in the expectation. Since ${\mathbb{s}_{q}\mathopen{}\left(x\right)\mathclose{}} = \infty$ when $q(x) = 0$, the cross-entropy is infinite when $\mathbb{P}(q(X) = 0) > 0$.

> **NOTE:**
>
> **Exercise 11 (Mass function of the negative log probability for two mass functions)** Let $X$ have [probability mass function](random-variables.llms.md#def-pmf) $p = (\tfrac{1}{2}, \tfrac{1}{4}, \tfrac{1}{4})$ on ${\mathopen{}\left\{1, 2, 3\right\}\mathclose{}}$, and let $q = (\tfrac{1}{4}, \tfrac{1}{2}, \tfrac{1}{4})$ be another probability mass function on ${\mathopen{}\left\{1, 2, 3\right\}\mathclose{}}$. Write $q_X$ for the [random variable](random-variables.llms.md#def-random-variable) that equals $q_k$ when $X = k$.
>
> Find the probability mass function of $Y = -\log_2 q_X$.

> **NOTE:**
>
> *Solution 7*. The variable $Y$ equals $-\log_2 \tfrac{1}{4} = 2$ when $X \in {\mathopen{}\left\{1, 3\right\}\mathclose{}}$, and $-\log_2 \tfrac{1}{2} = 1$ when $X = 2$. So $\mathbb{P}(Y = 2) = p_1 + p_3 = \tfrac{3}{4}$ and $\mathbb{P}(Y = 1) = p_2 = \tfrac{1}{4}$.

> **NOTE:**
>
> **Exercise 12 (Expected negative log probability for two mass functions)** Using the [mass function](random-variables.llms.md#def-pmf) of $Y = -\log_2 q_X$ from [Exercise 11](#exr-cross-entropy-numeric-pmf), compute ${\mathbb{E}\mathopen{}\left[Y\right]\mathclose{}}$.

> **NOTE:**
>
> *Solution 8*. From the [mass function](random-variables.llms.md#def-pmf) in [Solution 7](#sol-cross-entropy-numeric-pmf),
>
> $$\begin{aligned}
> {\mathbb{E}\mathopen{}\left[Y\right]\mathclose{}}
> &= 2 \cdot\tfrac{3}{4} + 1 \cdot\tfrac{1}{4} \\
> &= \tfrac{7}{4}.
> \end{aligned}$$

> **NOTE:**
>
> **Exercise 13 (Cross-entropy of two mass functions from the definition)** Let $p = (\tfrac{1}{2}, \tfrac{1}{4}, \tfrac{1}{4})$ and $q = (\tfrac{1}{4}, \tfrac{1}{2}, \tfrac{1}{4})$ be [probability mass functions](random-variables.llms.md#def-pmf) on ${\mathopen{}\left\{1, 2, 3\right\}\mathclose{}}$.
>
> Compute the [cross-entropy](#def-cross-entropy) ${\mathbb{H}\mathopen{}\left(p, q\right)\mathclose{}}$ in bits from its definition.

> **NOTE:**
>
> *Solution 9*. From the definition,
>
> $$\begin{aligned}
> {\mathbb{H}\mathopen{}\left(p, q\right)\mathclose{}}
> &= -\tfrac{1}{2} \log_2 \tfrac{1}{4} - \tfrac{1}{4} \log_2 \tfrac{1}{2} - \tfrac{1}{4} \log_2 \tfrac{1}{4} \\
> &= \tfrac{1}{2} \cdot 2 + \tfrac{1}{4} \cdot 1 + \tfrac{1}{4} \cdot 2 \\
> &= \tfrac{7}{4}.
> \end{aligned}$$

> **NOTE:**
>
> **Exercise 14 (Cross-entropy and the expected negative log probability)** Compare your value of ${\mathbb{H}\mathopen{}\left(p, q\right)\mathclose{}}$ from [Exercise 13](#exr-cross-entropy-numeric-definition) with your value of ${\mathbb{E}\mathopen{}\left[-\log_2 q_X\right]\mathclose{}}$ from [Exercise 12](#exr-cross-entropy-numeric-expectation), where $X$ has [probability mass function](random-variables.llms.md#def-pmf) $p$.

> **NOTE:**
>
> *Solution 10*. The [cross-entropy](#def-cross-entropy) equals ${\mathbb{E}\mathopen{}\left[-\log_2 q_X\right]\mathclose{}}$. The two calculations group the same three terms differently: the [expectation](#def-expectation) first combines [outcomes](probability-basics.llms.md#def-experiment-outcome) 1 and 3, which have the same value of $-\log_2 q_X$.

> **NOTE:**
>
> **Exercise 15 (Cross-entropy as a sum when** $q$ is positive where $p$ is) Let $p$ and $q$ be [probability mass functions](random-variables.llms.md#def-pmf) on ${\mathopen{}\left\{1, \ldots, K\right\}\mathclose{}}$ with $q_k > 0$ whenever $p_k > 0$. Let $X$ have [mass function](random-variables.llms.md#def-pmf) $p$, and write $q_X$ for the [random variable](random-variables.llms.md#def-random-variable) that equals $q_k$ when $X = k$. Show that the [cross-entropy](#def-cross-entropy), the [expectation](#def-expectation) ${\mathbb{E}\mathopen{}\left[-\log q_X\right]\mathclose{}}$, equals $-\sum_{k=1}^{K} p_k \log q_k$.

> **NOTE:**
>
> *Solution 11*. Let $g(k) \stackrel{\text{def}}{=}-\log q_k$, so that $-\log q_X = g(X)$. Since $q_k > 0$ whenever $p_k > 0$, $g(k)$ is finite for every value $k$ that $X$ takes with positive [probability](probability-basics.llms.md#def-probability). By [LOTUS](#thm-lotus),
>
> $$\begin{aligned}
> {\mathbb{H}\mathopen{}\left(p, q\right)\mathclose{}}
> &= {\mathbb{E}\mathopen{}\left[-\log q_X\right]\mathclose{}} \\
> &= {\mathbb{E}\mathopen{}\left[g(X)\right]\mathclose{}} \\
> &= \sum_{k : p_k > 0} g(k) \cdot\mathbb{P}(X = k) \\
> &= -\sum_{k : p_k > 0} p_k \log q_k \\
> &= -\sum_{k=1}^{K} p_k \log q_k.
> \end{aligned}$$
>
> The last line adds the terms with $p_k = 0$, which are $0$ by the convention in [Theorem 21](#thm-cross-entropy-discrete).

> **NOTE:**
>
> **Exercise 16 (Cross-entropy when** $q$ gives zero probability to a possible outcome) Let $p$ and $q$ be [probability mass functions](random-variables.llms.md#def-pmf) on ${\mathopen{}\left\{1, \ldots, K\right\}\mathclose{}}$ with $q_k = 0$ for some $k$ with $p_k > 0$. Let $X$ have [mass function](random-variables.llms.md#def-pmf) $p$, and write $q_X$ for the [random variable](random-variables.llms.md#def-random-variable) that equals $q_k$ when $X = k$.
>
> Find the [cross-entropy](#def-cross-entropy) ${\mathbb{H}\mathopen{}\left(p, q\right)\mathclose{}}$.

> **NOTE:**
>
> *Solution 12*. By [Definition 24](#def-cross-entropy), ${\mathbb{H}\mathopen{}\left(p, q\right)\mathclose{}} = \infty$.

> **NOTE:**
>
> **Exercise 17 (Expected negative log probability when** $q$ gives zero probability to a possible outcome) In the setting of [Exercise 16](#exr-cross-entropy-infinite-expectation), find the [expectation](#def-expectation) ${\mathbb{E}\mathopen{}\left[-\log q_X\right]\mathclose{}}$.

> **NOTE:**
>
> *Solution 13*. Here $-\log q_X \ge 0$ always, and $-\log q_X = \infty$ with [probability](probability-basics.llms.md#def-probability) at least $p_k > 0$, so ${\mathbb{E}\mathopen{}\left[-\log q_X\right]\mathclose{}} = \infty$.

> **NOTE:**
>
> **Theorem 21 (Cross-entropy of two mass functions)** Let $p$ and $q$ be [probability mass functions](random-variables.llms.md#def-pmf) on ${\mathopen{}\left\{1, \ldots, K\right\}\mathclose{}}$, with $p_k$ and $q_k$ the probabilities of outcome $k$. Then the [cross-entropy](#def-cross-entropy) is
>
> $${\mathbb{H}\mathopen{}\left(p, q\right)\mathclose{}} = -\sum_{k=1}^{K} p_k \log q_k.$$
>
> A term with $p_k = 0$ is taken to be $0$ whatever $q_k$ is, as for [entropy](#thm-entropy-discrete).

> **NOTE:**
>
> *Proof*. Let $X$ have [mass function](random-variables.llms.md#def-pmf) $p$, and let $g(k) \stackrel{\text{def}}{=}-\log q_k$, so that $-\log q(X) = g(X)$. First suppose $q_k > 0$ whenever $p_k > 0$. Then $g(k)$ is finite for every value $k$ that $X$ takes with positive [probability](probability-basics.llms.md#def-probability), and [LOTUS](#thm-lotus) gives
>
> $$\begin{aligned}
> {\mathbb{H}\mathopen{}\left(p, q\right)\mathclose{}}
> &= {\mathbb{E}\mathopen{}\left[g(X)\right]\mathclose{}} && \text{(definition)} \\
> &= \sum_{k : p_k > 0} g(k) \cdot\mathbb{P}(X = k) && \text{(LOTUS)} \\
> &= -\sum_{k : p_k > 0} p_k \log q_k && \text{(definition of } g \text{ and } \mathbb{P}(X = k) = p_k \text{)} \\
> &= -\sum_{k=1}^{K} p_k \log q_k. && \text{(terms with } p_k = 0 \text{ are } 0 \text{)}
> \end{aligned}$$
>
> Now suppose $q_k = 0$ for some $k$ with $p_k > 0$. Then $-\log q(X) \ge 0$, and $-\log q(X) = \infty$ with probability at least $p_k > 0$, so ${\mathbb{H}\mathopen{}\left(p, q\right)\mathclose{}} = \infty$. The right side is also $\infty$, because its term for $k$ is $-p_k \log 0 = \infty$ and its other terms are finite or $\infty$ but never $-\infty$.

> **NOTE:**
>
> **Theorem 22 (Cross-entropy of two densities)** Let $X$ be a [continuous random variable](random-variables.llms.md#def-continuous-rv) with [density](random-variables.llms.md#def-pdf) $p$ on its [range](random-variables.llms.md#def-range) $\mathcal{R}(X)$, and let $q$ be a density on $\mathcal{R}(X)$. Then the [cross-entropy](#def-cross-entropy) is
>
> $${\mathbb{H}\mathopen{}\left(p, q\right)\mathclose{}} = -\int_{x \in \mathcal{R}(X)} p(x) \log q(x) \, dx.$$
>
> The integrand is taken to be $0$ where $p(x) = 0$. If $\mathbb{P}(q(X) = 0) > 0$, both sides are $\infty$.

> **NOTE:**
>
> *Proof*. Let $g(x) \stackrel{\text{def}}{=}-\log q(x)$, so that $-\log q(X) = g(X)$. Then [LOTUS](#thm-lotus) gives
>
> $$\begin{aligned}
> {\mathbb{H}\mathopen{}\left(p, q\right)\mathclose{}}
> &= {\mathbb{E}\mathopen{}\left[g(X)\right]\mathclose{}} && \text{(definition)} \\
> &= \int_{x \in \mathcal{R}(X)} g(x) \cdot p(x) \, dx && \text{(LOTUS)} \\
> &= -\int_{x \in \mathcal{R}(X)} p(x) \log q(x) \, dx. && \text{(definition of } g \text{)}
> \end{aligned}$$
>
> Now suppose $\mathbb{P}(q(X) = 0) > 0$. Then $-\log q(X) \ge 0$, and $-\log q(X) = \infty$ with positive [probability](probability-basics.llms.md#def-probability), so ${\mathbb{H}\mathopen{}\left(p, q\right)\mathclose{}} = \infty$. The integrand $-p(x) \log q(x)$ is $\infty$ wherever $q(x) = 0$ and $p(x) > 0$, which is a region of positive probability under $p$, and it is never $-\infty$, so the right side is also $\infty$.

> **NOTE:**
>
> **Example 52 (Cross-entropy of two densities on the unit interval)** Let $p(x) = 1$ and $q(x) = 2x$ for $x \in (0, 1)$ be [densities](random-variables.llms.md#def-pdf). By [Theorem 22](#thm-cross-entropy-continuous), using the natural logarithm,
>
> $$\begin{aligned}
> {\mathbb{H}\mathopen{}\left(p, q\right)\mathclose{}}
> &= -\int_0^1 \log (2x) \, dx \\
> &= -\log 2 - \int_0^1 \log x \, dx \\
> &= -\log 2 + 1 \\
> &\approx 0.307 \text{ nats}.
> \end{aligned}$$

> **NOTE:**
>
> **Theorem 23 (Cross-entropy of two mass functions is nonnegative)** Let $X$ be a [discrete random variable](random-variables.llms.md#def-discrete-rv) with [probability mass function](random-variables.llms.md#def-pmf) $p$, and let $q$ be a [mass function](random-variables.llms.md#def-pmf) on the same values. Then the [cross-entropy](#def-cross-entropy) of $q$ relative to $p$ is nonnegative:
>
> $${\mathbb{H}\mathopen{}\left(p, q\right)\mathclose{}} \ge 0. \tag{2}$$

> **NOTE:**
>
> *Proof*. For each value $x$ of $X$, the [mass function](random-variables.llms.md#def-pmf) $q$ satisfies $q(x) \le 1$, so $\log q(x) \le 0$. Hence the [surprisal under](#def-surprisal-under) $q$ of $x$, ${\mathbb{s}_{q}\mathopen{}\left(x\right)\mathclose{}} = -\log q(x)$, is nonnegative, and it is $\infty$ when $q(x) = 0$. A nonnegative [random variable](random-variables.llms.md#def-random-variable) has a nonnegative [expectation](#def-expectation), so ${\mathbb{H}\mathopen{}\left(p, q\right)\mathclose{}} = {\mathbb{E}_{X \sim p}\mathopen{}\left[{\mathbb{s}_{q}\mathopen{}\left(X\right)\mathclose{}}\right]\mathclose{}} \ge 0$.

> **NOTE:**
>
> **Example 53 (Cross-entropy of two densities can be negative)** The proof of [Theorem 23](#thm-cross-entropy-discrete-nonnegative) uses $q(x) \le 1$, which holds for a [mass function](random-variables.llms.md#def-pmf) but not for a [density](random-variables.llms.md#def-pdf). For a [counterexample](https://morrison-lab.github.io/mcs/proof-writing.html#def-counterexample), halve the [interval](https://morrison-lab.github.io/mcs/sets.html#def-interval) in [Example 52](#exm-cross-entropy-continuous): let $p(x) = 2$ and $q(x) = 8x$ for $x \in (0, \tfrac{1}{2})$. Both $p$ and $q$ are densities, since $\int_0^{1/2} 2 \, dx = 1$ and $\int_0^{1/2} 8x \, dx = 4 \cdot\mathopen{}\left(\tfrac{1}{2}\right)\mathclose{}^2 = 1$. An [antiderivative](https://morrison-lab.github.io/mds/calculus-integration.html#def-antiderivative) of $\log x$ is $x \log x - x$, so $\int_0^{1/2} \log x \, dx = \tfrac{1}{2} \log \tfrac{1}{2} - \tfrac{1}{2} = -\tfrac{1}{2} \log 2 - \tfrac{1}{2}$. By [Theorem 22](#thm-cross-entropy-continuous), using the [natural logarithm](https://morrison-lab.github.io/mds/algebra-exponentials.html#def-natural-log),
>
> $$\begin{aligned}
> {\mathbb{H}\mathopen{}\left(p, q\right)\mathclose{}}
> &= -\int_0^{1/2} 2 \log (8x) \, dx \\
> &= -\log 8 - 2 \int_0^{1/2} \log x \, dx \\
> &= -3 \log 2 + \mathopen{}\left(\log 2 + 1\right)\mathclose{} \\
> &= 1 - 2 \log 2 \\
> &\approx -0.386 \text{ nats}.
> \end{aligned}
> \tag{3}$$
>
> This [cross-entropy](#def-cross-entropy) is negative because $q(x) > 1$ for $x > \tfrac{1}{8}$, where the [surprisal under](#def-surprisal-under) $q$ of $x$ is negative. The value $1 - 2 \log 2$ is $\log 2$ less than the value $1 - \log 2$ in [Example 52](#exm-cross-entropy-continuous). Halving the interval lowers the [entropy](#def-entropy) of $p$ by the same amount $\log 2$, as [Example 49](#exm-entropy-rescaled-uniform) shows for a rescaled uniform [random variable](random-variables.llms.md#def-random-variable).

> **NOTE:**
>
> **Exercise 18 (Cross-entropy of a mass function with itself)** Let $p = (\tfrac{1}{2}, \tfrac{1}{4}, \tfrac{1}{4})$ be a [probability mass function](random-variables.llms.md#def-pmf) on ${\mathopen{}\left\{1, 2, 3\right\}\mathclose{}}$. Compute the [cross-entropy](#def-cross-entropy) ${\mathbb{H}\mathopen{}\left(p, p\right)\mathclose{}}$ in bits.

> **NOTE:**
>
> *Solution 14*. $$\begin{aligned}
> {\mathbb{H}\mathopen{}\left(p, p\right)\mathclose{}}
> &= -\tfrac{1}{2} \log_2 \tfrac{1}{2} - \tfrac{1}{4} \log_2 \tfrac{1}{4} - \tfrac{1}{4} \log_2 \tfrac{1}{4} \\
> &= \tfrac{1}{2} \cdot 1 + \tfrac{1}{4} \cdot 2 + \tfrac{1}{4} \cdot 2 \\
> &= \tfrac{3}{2} \text{ bits}.
> \end{aligned}$$

> **NOTE:**
>
> **Exercise 19 (Entropy of a random variable with a given mass function)** Let $X$ be a [discrete random variable](random-variables.llms.md#def-discrete-rv) with [probability mass function](random-variables.llms.md#def-pmf) $p = (\tfrac{1}{2}, \tfrac{1}{4}, \tfrac{1}{4})$ on ${\mathopen{}\left\{1, 2, 3\right\}\mathclose{}}$.
>
> Compute the [entropy](#def-entropy) ${\mathbb{H}\mathopen{}\left(X\right)\mathclose{}}$ in bits from its definition.

> **NOTE:**
>
> *Solution 15*. The [range](random-variables.llms.md#def-range) of $X$ is ${\mathopen{}\left\{1, 2, 3\right\}\mathclose{}}$, and $\mathbb{P}(X = k) = p_k$, so
>
> $$\begin{aligned}
> {\mathbb{H}\mathopen{}\left(X\right)\mathclose{}}
> &= -\sum_{k \in \mathcal{R}(X)} \mathbb{P}(X = k) \log_2 \mathbb{P}(X = k) \\
> &= -\tfrac{1}{2} \log_2 \tfrac{1}{2} - \tfrac{1}{4} \log_2 \tfrac{1}{4} - \tfrac{1}{4} \log_2 \tfrac{1}{4} \\
> &= \tfrac{3}{2} \text{ bits}.
> \end{aligned}$$

> **NOTE:**
>
> **Exercise 20 (Entropy and the cross-entropy of a mass function with itself)** Compare your value of ${\mathbb{H}\mathopen{}\left(X\right)\mathclose{}}$ from [Exercise 19](#exr-cross-entropy-numeric-entropy) with your value of ${\mathbb{H}\mathopen{}\left(p, p\right)\mathclose{}}$ from [Exercise 18](#exr-cross-entropy-numeric-self).

> **NOTE:**
>
> *Solution 16*. The [entropy](#def-entropy) equals ${\mathbb{H}\mathopen{}\left(p, p\right)\mathclose{}}$, because the two [sums](https://morrison-lab.github.io/mds/algebra-sums.html#def-summation) have the same terms.

> **NOTE:**
>
> **Exercise 21 (Entropy as a cross-entropy, for any mass function)** Let $X$ be a [discrete random variable](random-variables.llms.md#def-discrete-rv) with [probability mass function](random-variables.llms.md#def-pmf) $p$ on ${\mathopen{}\left\{1, \ldots, K\right\}\mathclose{}}$. Show that ${\mathbb{H}\mathopen{}\left(p, p\right)\mathclose{}} = {\mathbb{H}\mathopen{}\left(X\right)\mathclose{}}$.

> **NOTE:**
>
> *Solution 17*. By definition, ${\mathbb{H}\mathopen{}\left(p, p\right)\mathclose{}} = {\mathbb{E}\mathopen{}\left[-\log p(X)\right]\mathclose{}}$. Since $\mathbb{P}(X = k) = p_k$, we have $-\log p(X) = {\mathbb{S}\mathopen{}\left(X\right)\mathclose{}}$, the [surprisal](#def-surprisal) of $X$. So ${\mathbb{H}\mathopen{}\left(p, p\right)\mathclose{}} = {\mathbb{E}\mathopen{}\left[{\mathbb{S}\mathopen{}\left(X\right)\mathclose{}}\right]\mathclose{}} = {\mathbb{H}\mathopen{}\left(X\right)\mathclose{}}$ by the definition of [entropy](#def-entropy).

> **NOTE:**
>
> **Corollary 7 (Entropy is the cross-entropy of a distribution with itself)** Let $X$ be a [random variable](random-variables.llms.md#def-random-variable) with [probability mass function](random-variables.llms.md#def-pmf) or [density](random-variables.llms.md#def-pdf) $p$. Then
>
> $${\mathbb{H}\mathopen{}\left(p, p\right)\mathclose{}} = {\mathbb{H}\mathopen{}\left(X\right)\mathclose{}}.$$

> **NOTE:**
>
> *Proof*. By the definition of [cross-entropy](#def-cross-entropy) with $q = p$, ${\mathbb{H}\mathopen{}\left(p, p\right)\mathclose{}} = {\mathbb{E}\mathopen{}\left[-\log p(X)\right]\mathclose{}}$. The [random variable](random-variables.llms.md#def-random-variable) $-\log p(X)$ is the [surprisal](#def-surprisal) ${\mathbb{S}\mathopen{}\left(X\right)\mathclose{}}$ when $X$ is [discrete](random-variables.llms.md#def-discrete-rv), and its [continuous](#def-surprisal-continuous) form ${\mathbb{s}\mathopen{}\left(X\right)\mathclose{}}$ when $X$ is continuous. So ${\mathbb{H}\mathopen{}\left(p, p\right)\mathclose{}}$ is the [expectation](#def-expectation) of that surprisal, which is ${\mathbb{H}\mathopen{}\left(X\right)\mathclose{}}$ by the definition of [entropy](#def-entropy).

> **NOTE:**
>
> *Remark 13* (Cross-entropy is an expected surprisal). By definition, the [cross-entropy](#def-cross-entropy) ${\mathbb{H}\mathopen{}\left(p, q\right)\mathclose{}}$ is the [average](#def-expectation) [surprisal under](#def-surprisal-under) $q$ of the values drawn from $p$. By [Corollary 7](#cor-cross-entropy-entropy), the average surprisal under $p$ itself is the [entropy](#def-entropy).

> **NOTE:**
>
> **Definition 25 (Kullback–Leibler divergence (KL divergence, relative entropy))** For $X$, $p$ and $q$ as in [Definition 24](#def-cross-entropy), the **Kullback–Leibler divergence** (**KL divergence**, or **relative entropy**) of $q$ from $p$ is the [expectation](#def-expectation), when $X$ has [distribution](random-variables.llms.md#def-cdf) $p$, of the amount by which the [surprisal under](#def-surprisal-under) $q$ of $X$ exceeds its surprisal under $p$:
>
> $${{D_{\mathrm{KL}}}\mathopen{}\left(p \,\Vert\, q\right)\mathclose{}} \stackrel{\text{def}}{=}{\mathbb{E}_{X \sim p}\mathopen{}\left[{\mathbb{s}_{q}\mathopen{}\left(X\right)\mathclose{}} - {\mathbb{s}_{p}\mathopen{}\left(X\right)\mathclose{}}\right]\mathclose{}}.$$
>
> As for [cross-entropy](#def-cross-entropy), the divergence is infinite when $\mathbb{P}(q(X) = 0) > 0$, because ${\mathbb{s}_{q}\mathopen{}\left(x\right)\mathclose{}} = \infty$ when $q(x) = 0$.

> **NOTE:**
>
> **Theorem 24 (KL divergence is cross-entropy minus entropy)** For $X$, $p$ and $q$ as in [Definition 24](#def-cross-entropy), suppose the [cross-entropy](#def-cross-entropy) ${\mathbb{H}\mathopen{}\left(p, q\right)\mathclose{}}$ and the [entropy](#def-entropy) ${\mathbb{H}\mathopen{}\left(X\right)\mathclose{}}$ are [real numbers](https://morrison-lab.github.io/mcs/number-systems.html#def-real-numbers). Then the [KL divergence](#def-kl-divergence) is
>
> $${{D_{\mathrm{KL}}}\mathopen{}\left(p \,\Vert\, q\right)\mathclose{}} = {\mathbb{H}\mathopen{}\left(p, q\right)\mathclose{}} - {\mathbb{H}\mathopen{}\left(X\right)\mathclose{}}.$$
>
> This result does not cover the case $\mathbb{P}(q(X) = 0) > 0$, in which the cross-entropy is $\infty$.

> **NOTE:**
>
> *Proof*. By the definition of [cross-entropy](#def-cross-entropy), ${\mathbb{H}\mathopen{}\left(p, q\right)\mathclose{}} = {\mathbb{E}\mathopen{}\left[{\mathbb{s}_{q}\mathopen{}\left(X\right)\mathclose{}}\right]\mathclose{}}$. By [Corollary 7](#cor-cross-entropy-entropy), ${\mathbb{H}\mathopen{}\left(p, p\right)\mathclose{}} = {\mathbb{H}\mathopen{}\left(X\right)\mathclose{}} = {\mathbb{E}\mathopen{}\left[{\mathbb{s}_{p}\mathopen{}\left(X\right)\mathclose{}}\right]\mathclose{}}$. By assumption, both of these [expectations](#def-expectation) exist, so [linearity of expectation](expectation.llms.md#thm-linearity-expectation) applies:
>
> $$\begin{aligned}
> {{D_{\mathrm{KL}}}\mathopen{}\left(p \,\Vert\, q\right)\mathclose{}}
> &= {\mathbb{E}\mathopen{}\left[{\mathbb{s}_{q}\mathopen{}\left(X\right)\mathclose{}} - {\mathbb{s}_{p}\mathopen{}\left(X\right)\mathclose{}}\right]\mathclose{}} && \text{(definition)} \\
> &= {\mathbb{E}\mathopen{}\left[{\mathbb{s}_{q}\mathopen{}\left(X\right)\mathclose{}}\right]\mathclose{}} - {\mathbb{E}\mathopen{}\left[{\mathbb{s}_{p}\mathopen{}\left(X\right)\mathclose{}}\right]\mathclose{}} && \text{(linearity of expectation)} \\
> &= {\mathbb{H}\mathopen{}\left(p, q\right)\mathclose{}} - {\mathbb{H}\mathopen{}\left(X\right)\mathclose{}}. && \text{(the two expectations above)}
> \end{aligned}$$

> **NOTE:**
>
> **Theorem 25 (KL divergence of two mass functions)** Let $p$ and $q$ be [probability mass functions](random-variables.llms.md#def-pmf) on ${\mathopen{}\left\{1, \ldots, K\right\}\mathclose{}}$, with $p_k$ and $q_k$ the probabilities of [outcome](#def-outcome) $k$, and suppose $q_k > 0$ whenever $p_k > 0$. Then the [KL divergence](#def-kl-divergence) is
>
> $${{D_{\mathrm{KL}}}\mathopen{}\left(p \,\Vert\, q\right)\mathclose{}} = \sum_{k=1}^{K} p_k \log \frac{p_k}{q_k}.$$
>
> A term with $p_k = 0$ is taken to be $0$.

> **NOTE:**
>
> *Proof*. Let $X$ have [mass function](random-variables.llms.md#def-pmf) $p$, and let $g(k) \stackrel{\text{def}}{=}-\log q_k + \log p_k$ for each $k$ with $p_k > 0$, so that ${\mathbb{s}_{q}\mathopen{}\left(X\right)\mathclose{}} - {\mathbb{s}_{p}\mathopen{}\left(X\right)\mathclose{}} = g(X)$. Since $q_k > 0$ whenever $p_k > 0$, $g(k)$ is a [real number](https://morrison-lab.github.io/mcs/number-systems.html#def-real-numbers) for every value $k$ that $X$ takes with positive [probability](probability-basics.llms.md#def-probability). By [LOTUS](#thm-lotus),
>
> $$\begin{aligned}
> {{D_{\mathrm{KL}}}\mathopen{}\left(p \,\Vert\, q\right)\mathclose{}}
> &= {\mathbb{E}\mathopen{}\left[g(X)\right]\mathclose{}} && \text{(definition)} \\
> &= \sum_{k : p_k > 0} g(k) \cdot\mathbb{P}(X = k) && \text{(LOTUS)} \\
> &= \sum_{k : p_k > 0} p_k \mathopen{}\left(\log p_k - \log q_k\right)\mathclose{} && \text{(definition of } g \text{ and } \mathbb{P}(X = k) = p_k \text{)} \\
> &= \sum_{k : p_k > 0} p_k \log \frac{p_k}{q_k} && \text{(difference of logarithms)} \\
> &= \sum_{k=1}^{K} p_k \log \frac{p_k}{q_k}. && \text{(terms with } p_k = 0 \text{ are } 0 \text{)}
> \end{aligned}$$

> **NOTE:**
>
> **Theorem 26 (Gibbs’ inequality: the divergence is nonnegative)** For $p$ and $q$ as in [Theorem 25](#thm-kl-divergence-discrete), the [KL divergence](#def-kl-divergence) satisfies
>
> $${{D_{\mathrm{KL}}}\mathopen{}\left(p \,\Vert\, q\right)\mathclose{}} \ge 0,$$
>
> with ${{D_{\mathrm{KL}}}\mathopen{}\left(p \,\Vert\, q\right)\mathclose{}} = 0$ exactly when $p_k = q_k$ for every $k$. The [logarithm](https://morrison-lab.github.io/mds/algebra-exponentials.html#def-logarithm) is natural here. Any other logarithm multiplies the divergence by a positive number.

> **NOTE:**
>
> *Proof*. Every [sum](https://morrison-lab.github.io/mds/algebra-sums.html#def-summation) below runs over the $k$ with $p_k > 0$. By [Theorem 25](#thm-kl-divergence-discrete), ${{D_{\mathrm{KL}}}\mathopen{}\left(p \,\Vert\, q\right)\mathclose{}} = \sum_k p_k \log \frac{p_k}{q_k}
> = -\sum_k p_k \log \frac{q_k}{p_k}$.
>
> By [the bound on the logarithm](https://morrison-lab.github.io/mds/optimization-convexity.html#cor-log-below-tangent), $\log t \le t - 1$ for every $t > 0$, with equality exactly when $t = 1$. Take $t = q_k / p_k$, and multiply by $p_k > 0$:
>
> $$p_k \log \frac{q_k}{p_k} \le q_k - p_k,$$
>
> with equality exactly when $q_k = p_k$. Summing over $k$ gives
>
> $$\begin{aligned}
> \sum_k p_k \log \frac{q_k}{p_k}
> &\le \sum_k q_k - \sum_k p_k && \text{(sum the bound over } k \text{)} \\
> &= \sum_k q_k - 1 && \text{(} p \text{ sums to one)} \\
> &\le 0. && \text{(} q \text{ sums to at most one)}
> \end{aligned}$$
>
> Hence ${{D_{\mathrm{KL}}}\mathopen{}\left(p \,\Vert\, q\right)\mathclose{}} = -\sum_k p_k \log \frac{q_k}{p_k} \ge 0$.
>
> Suppose ${{D_{\mathrm{KL}}}\mathopen{}\left(p \,\Vert\, q\right)\mathclose{}} = 0$. Then both relations above hold with equality. Equality in the first forces $q_k = p_k$ whenever $p_k > 0$. Equality in the second then gives $\sum_k q_k = 1$, so $q_k = 0$ whenever $p_k = 0$. Hence $q_k = p_k$ for every $k$. Conversely, if $q_k = p_k$ for every $k$, every [term](https://morrison-lab.github.io/mds/algebra-sums.html#def-term) $p_k \log \frac{p_k}{q_k}$ is $0$.

> **NOTE:**
>
> *Remark 14* (The divergence is not symmetric). In general, ${{D_{\mathrm{KL}}}\mathopen{}\left(p \,\Vert\, q\right)\mathclose{}} \ne {{D_{\mathrm{KL}}}\mathopen{}\left(q \,\Vert\, p\right)\mathclose{}}$, so [KL divergence](#def-kl-divergence) is not a [distance](https://morrison-lab.github.io/mds/linear-algebra-vectors.html#def-distance-metric) between $p$ and $q$.

> **NOTE:**
>
> **Example 54 (Cross-entropy and divergence for two coins)**  
>
> Let $p = (\tfrac{1}{2}, \tfrac{1}{2})$ be a fair coin and $q = (\tfrac{1}{4}, \tfrac{3}{4})$ a coin biased toward the second outcome. Using logarithms to base 2, $\log_2 \tfrac{1}{4} = -2$ and $\log_2 \tfrac{3}{4} = \log_2 3 - 2$, so
>
> $$\begin{aligned}
> {\mathbb{H}\mathopen{}\left(p, q\right)\mathclose{}} &= -\tfrac{1}{2} \log_2 \tfrac{1}{4} - \tfrac{1}{2} \log_2 \tfrac{3}{4} \\
> &= 1 + \tfrac{1}{2} \mathopen{}\left(2 - \log_2 3\right)\mathclose{} \\
> &= 2 - \tfrac{1}{2} \log_2 3 \\
> &\approx 1.208, \\
> {\mathbb{H}\mathopen{}\left(p, p\right)\mathclose{}} &= -\tfrac{1}{2} \log_2 \tfrac{1}{2} - \tfrac{1}{2} \log_2 \tfrac{1}{2} \\
> &= 1, \\
> {{D_{\mathrm{KL}}}\mathopen{}\left(p \,\Vert\, q\right)\mathclose{}} &= {\mathbb{H}\mathopen{}\left(p, q\right)\mathclose{}} - {\mathbb{H}\mathopen{}\left(p, p\right)\mathclose{}} = 1 - \tfrac{1}{2} \log_2 3 \approx 0.208.
> \end{aligned}$$
>
> Here the cross-entropy is larger than the entropy of $p$, and by [Theorem 24](#thm-kl-divergence-cross-entropy) the divergence is the difference. It is positive, as [Theorem 26](#thm-kl-divergence-nonnegative) requires for $p \ne q$.

> **NOTE:**
>
> **Theorem 27 (Cross-entropy is not symmetric)** Let $p$ be the [mass function](random-variables.llms.md#def-pmf) with $p_k = \tfrac{1}{K}$ for every $k \in {\mathopen{}\left\{1, \ldots, K\right\}\mathclose{}}$, and let $q$ be a mass function on ${\mathopen{}\left\{1, \ldots, K\right\}\mathclose{}}$ that differs from $p$ ($q \ne p$). Then the [cross-entropy](#def-cross-entropy) of $q$ relative to $p$ is larger than the cross-entropy of $p$ relative to $q$:
>
> $${\mathbb{H}\mathopen{}\left(p, q\right)\mathclose{}} > {\mathbb{H}\mathopen{}\left(q, p\right)\mathclose{}}. \tag{4}$$

> **NOTE:**
>
> *Proof*. Let $X$ have [mass function](random-variables.llms.md#def-pmf) $p$. By [Theorem 21](#thm-cross-entropy-discrete),
>
> $$\begin{aligned}
> {\mathbb{H}\mathopen{}\left(q, p\right)\mathclose{}}
> &= -\sum_{k=1}^{K} q_k \log \tfrac{1}{K} && \text{(cross-entropy of two mass functions)} \\
> &= \log K \cdot\sum_{k=1}^{K} q_k && \text{(} -\log \tfrac{1}{K} = \log K \text{)} \\
> &= \log K. && \text{(} q \text{ sums to one)}
> \end{aligned}
> \tag{5}$$
>
> The same steps with $q = p$ give ${\mathbb{H}\mathopen{}\left(p, p\right)\mathclose{}} = \log K$, so the [entropy](#def-entropy) of $X$ is ${\mathbb{H}\mathopen{}\left(X\right)\mathclose{}} = \log K$ by [Corollary 7](#cor-cross-entropy-entropy).
>
> Suppose first that $q_k > 0$ for every $k$. Then each term $-p_k \log q_k$ in [Theorem 21](#thm-cross-entropy-discrete) is a [real number](https://morrison-lab.github.io/mcs/number-systems.html#def-real-numbers), so their [sum](https://morrison-lab.github.io/mds/algebra-sums.html#def-summation) ${\mathbb{H}\mathopen{}\left(p, q\right)\mathclose{}}$ is a real number too, and [Theorem 24](#thm-kl-divergence-cross-entropy) applies:
>
> $$\begin{aligned}
> {\mathbb{H}\mathopen{}\left(p, q\right)\mathclose{}}
> &= {\mathbb{H}\mathopen{}\left(X\right)\mathclose{}} + {{D_{\mathrm{KL}}}\mathopen{}\left(p \,\Vert\, q\right)\mathclose{}} && \text{(KL divergence is cross-entropy minus entropy)} \\
> &= \log K + {{D_{\mathrm{KL}}}\mathopen{}\left(p \,\Vert\, q\right)\mathclose{}} && \text{(}{\mathbb{H}\mathopen{}\left(X\right)\mathclose{}} = \log K\text{)} \\
> &> \log K. && \text{(Gibbs' inequality, with } q \ne p \text{)}
> \end{aligned}
> \tag{6}$$
>
> The last step uses [Theorem 26](#thm-kl-divergence-nonnegative), which gives ${{D_{\mathrm{KL}}}\mathopen{}\left(p \,\Vert\, q\right)\mathclose{}} > 0$ because $q \ne p$.
>
> Now suppose that $q_k = 0$ for some $k$. Then $p_k = \tfrac{1}{K} > 0$, so ${\mathbb{H}\mathopen{}\left(p, q\right)\mathclose{}} = \infty > \log K$ by [Theorem 21](#thm-cross-entropy-discrete).
>
> Whether or not $q$ has a zero entry, ${\mathbb{H}\mathopen{}\left(p, q\right)\mathclose{}} > \log K = {\mathbb{H}\mathopen{}\left(q, p\right)\mathclose{}}$. So swapping the two [arguments](https://morrison-lab.github.io/mcs/functions.html#def-argument) of a [cross-entropy](#def-cross-entropy) can change its value.

> **NOTE:**
>
> **Example 55 (Swapping the two coins)**  
>
> Take the fair coin $p = (\tfrac{1}{2}, \tfrac{1}{2})$ and the biased coin $q = (\tfrac{1}{4}, \tfrac{3}{4})$ from [Example 54](#exm-cross-entropy), which found the [cross-entropy](#def-cross-entropy) ${\mathbb{H}\mathopen{}\left(p, q\right)\mathclose{}} = 2 - \tfrac{1}{2} \log_2 3 \approx 1.208$ [bits](https://morrison-lab.github.io/ids/entropy.html#def-bit). Swapping the coins, with [logarithms](https://morrison-lab.github.io/mds/algebra-exponentials.html#def-logarithm) to [base](https://morrison-lab.github.io/mds/algebra-basics.html#def-power-base) 2,
>
> $$\begin{aligned}
> {\mathbb{H}\mathopen{}\left(q, p\right)\mathclose{}} &= -\tfrac{1}{4} \log_2 \tfrac{1}{2} - \tfrac{3}{4} \log_2 \tfrac{1}{2} \\
> &= \tfrac{1}{4} + \tfrac{3}{4} \\
> &= 1 \text{ bit}.
> \end{aligned}
> \tag{7}$$
>
> So ${\mathbb{H}\mathopen{}\left(p, q\right)\mathclose{}} > {\mathbb{H}\mathopen{}\left(q, p\right)\mathclose{}}$, as [Theorem 27](#thm-cross-entropy-asymmetric) requires with $K = 2$.
>
> Swapping can also turn a [real number](https://morrison-lab.github.io/mcs/number-systems.html#def-real-numbers) into $\infty$. Let $p = (1, 0)$ be a coin that always shows its first side, and keep the fair coin, now called $q = (\tfrac{1}{2}, \tfrac{1}{2})$. By [Theorem 21](#thm-cross-entropy-discrete),
>
> $$\begin{aligned}
> {\mathbb{H}\mathopen{}\left(p, q\right)\mathclose{}} &= -1 \cdot\log_2 \tfrac{1}{2} - 0 \cdot\log_2 \tfrac{1}{2} = 1 \text{ bit}, \\
> {\mathbb{H}\mathopen{}\left(q, p\right)\mathclose{}} &= -\tfrac{1}{2} \log_2 1 - \tfrac{1}{2} \log_2 0 = \infty.
> \end{aligned}
> \tag{8}$$
>
> The value ${\mathbb{H}\mathopen{}\left(q, p\right)\mathclose{}}$ is $\infty$ because $q$ gives the second side [probability](probability-basics.llms.md#def-probability) $\tfrac{1}{2}$, while $p$ gives that side probability $0$.

> **NOTE:**
>
> *Remark 15* (Where the definitions come from). Murphy [\[20, Sec. 2.8.2\]](#ref-murphy2012mlpp), pp. 57–58 defines the KL divergence and the cross-entropy as above, and gives the coding interpretation: the cross-entropy is the average number of bits needed to encode data from a source with distribution $p$ using a code designed for $q$.

# 5 Divergences

> **NOTE:**
>
> **Definition 26 (Divergence)**  
>
> Let ${\mathcal{P}_{K}}$ be the [set](https://morrison-lab.github.io/mcs/sets.html#def-set) of [probability mass functions](random-variables.llms.md#def-pmf) on ${\mathopen{}\left\{1, \ldots, K\right\}\mathclose{}}$. A **[divergence](https://en.wiktionary.org/wiki/divergence)** on ${\mathcal{P}_{K}}$ [\[22\]](#ref-wikipedia_divergence_statistics) is a [function](https://morrison-lab.github.io/mcs/functions.html#def-function) $D: {\mathcal{P}_{K}} \times {\mathcal{P}_{K}} \to [0, \infty]$ that is zero exactly when its two [arguments](https://morrison-lab.github.io/mcs/functions.html#def-argument) are the same [PMF](random-variables.llms.md#def-pmf): [for all](https://morrison-lab.github.io/mcs/proof-writing.html#def-universal-quantifier) $p$ and $q$ in ${\mathcal{P}_{K}}$,
>
> $${D\mathopen{}\left(p \,\Vert\, q\right)\mathclose{}} = 0 \iff p = q.
> \tag{9}$$
>
> The value ${D\mathopen{}\left(p \,\Vert\, q\right)\mathclose{}}$ is the divergence of $q$ from $p$.

> **NOTE:**
>
> **Example 56 (The KL divergence is a divergence)**  
>
> The [KL divergence](#def-kl-divergence) is a [divergence](#def-divergence) on ${\mathcal{P}_{K}}$. Its values are in $[0, \infty]$, and it is zero exactly when $p = q$:
>
> - **When** $q_k > 0$ whenever $p_k > 0$: [Theorem 26](#thm-kl-divergence-nonnegative) gives ${{D_{\mathrm{KL}}}\mathopen{}\left(p \,\Vert\, q\right)\mathclose{}} \ge 0$, with equality exactly when $p = q$.
> - **Otherwise:** some $k$ has $p_k > 0 = q_k$, so $p \ne q$, and ${{D_{\mathrm{KL}}}\mathopen{}\left(p \,\Vert\, q\right)\mathclose{}} = \infty$ by [Definition 25](#def-kl-divergence).
>
> A divergence need not be [symmetric](https://morrison-lab.github.io/mds/algebra-sums.html#def-commutative), and the KL divergence is not. Let $p = (\tfrac{1}{2}, \tfrac{1}{2})$ and $q = (\tfrac{9}{10}, \tfrac{1}{10})$ be the [mass functions](random-variables.llms.md#def-pmf) of a fair coin and of a coin that lands heads with [probability](probability-basics.llms.md#def-probability) $\tfrac{9}{10}$, with heads as [outcome](probability-basics.llms.md#def-experiment-outcome) 1 and tails as outcome 2. By [Theorem 25](#thm-kl-divergence-discrete), with [logarithms](https://morrison-lab.github.io/mds/algebra-exponentials.html#def-logarithm) to [base](https://morrison-lab.github.io/mds/algebra-basics.html#def-power-base) 2,
>
> $$\begin{aligned}
> {{D_{\mathrm{KL}}}\mathopen{}\left(p \,\Vert\, q\right)\mathclose{}} &= \tfrac{1}{2} \log_2 \tfrac{5}{9} + \tfrac{1}{2} \log_2 5 = \log_2 \tfrac{5}{3} \approx 0.737, \\
> {{D_{\mathrm{KL}}}\mathopen{}\left(q \,\Vert\, p\right)\mathclose{}} &= \tfrac{9}{10} \log_2 \tfrac{9}{5} + \tfrac{1}{10} \log_2 \tfrac{1}{5} \approx 0.531.
> \end{aligned}
> \tag{10}$$

> **NOTE:**
>
> **Example 57 (The KL divergence fails the triangle inequality)**  
>
> Take the fair coin $p = (\tfrac{1}{2}, \tfrac{1}{2})$ and the biased coin $q = (\tfrac{9}{10}, \tfrac{1}{10})$ of [Example 56](#exm-divergence-kl), and a third coin $r = (\tfrac{7}{10}, \tfrac{3}{10})$ that lands heads with [probability](probability-basics.llms.md#def-probability) $\tfrac{7}{10}$. By [Theorem 25](#thm-kl-divergence-discrete), with [logarithms](https://morrison-lab.github.io/mds/algebra-exponentials.html#def-logarithm) to [base](https://morrison-lab.github.io/mds/algebra-basics.html#def-power-base) 2,
>
> $$\begin{aligned}
> {{D_{\mathrm{KL}}}\mathopen{}\left(p \,\Vert\, r\right)\mathclose{}} &= \tfrac{1}{2} \log_2 \tfrac{5}{7} + \tfrac{1}{2} \log_2 \tfrac{5}{3} \approx 0.126, \\
> {{D_{\mathrm{KL}}}\mathopen{}\left(r \,\Vert\, q\right)\mathclose{}} &= \tfrac{7}{10} \log_2 \tfrac{7}{9} + \tfrac{3}{10} \log_2 3 \approx 0.222.
> \end{aligned}
> \tag{11}$$
>
> Their [sum](https://morrison-lab.github.io/mds/algebra-sums.html#def-summation), about $0.348$, is less than ${{D_{\mathrm{KL}}}\mathopen{}\left(p \,\Vert\, q\right)\mathclose{}} \approx 0.737$, so going from $p$ to $q$ by way of $r$ costs less, in [KL divergence](#def-kl-divergence), than going directly. A [metric](https://morrison-lab.github.io/mds/linear-algebra-vectors.html#def-distance-metric) can never give a shortcut like this one.

> **NOTE:**
>
> *Remark 16* (Divergences and metrics). A [divergence](#def-divergence) and a [metric](https://morrison-lab.github.io/mds/linear-algebra-vectors.html#def-distance-metric) are both zero exactly when their two [arguments](https://morrison-lab.github.io/mcs/functions.html#def-argument) coincide. A metric must also be [symmetric](https://morrison-lab.github.io/mds/algebra-sums.html#def-commutative) and satisfy the [triangle inequality](https://morrison-lab.github.io/mds/linear-algebra-vectors.html#def-distance-metric), and a divergence need not do either. [Example 56](#exm-divergence-kl) and [Example 57](#exm-kl-triangle) show that the [KL divergence](#def-kl-divergence) does neither, so a divergence gauges how far one [distribution](random-variables.llms.md#def-distribution) is from another without being a distance between them.

> **NOTE:**
>
> *Remark 17* (Stricter definitions of a divergence). In information geometry, a [divergence](#def-divergence) must also be twice [differentiable](https://morrison-lab.github.io/mds/calculus-derivatives.html#def-differentiable), and its [second derivatives](https://morrison-lab.github.io/mds/calculus-derivatives.html#def-second-derivative) where its two [arguments](https://morrison-lab.github.io/mcs/functions.html#def-argument) coincide must form a [matrix](https://morrison-lab.github.io/mds/linear-algebra-matrices.html#def-matrix) that [is positive definite](https://morrison-lab.github.io/mds/linear-algebra-definite-matrices.html#def-positive-definite) [\[22\]](#ref-wikipedia_divergence_statistics). The definition here asks only for the zero condition in [Equation 9](#eq-divergence-zero), which is all that the results on this page use.

> **NOTE:**
>
> **Definition 27 (Jensen–Shannon divergence)** Let $p$ and $q$ be in ${\mathcal{P}_{K}}$, the [set](https://morrison-lab.github.io/mcs/sets.html#def-set) of [probability mass functions](random-variables.llms.md#def-pmf) on ${\mathopen{}\left\{1, \ldots, K\right\}\mathclose{}}$, and let $m \in {\mathcal{P}_{K}}$ be their [average](https://morrison-lab.github.io/mds/linear-algebra-vectors.html#def-mean), with $m_k = \tfrac{1}{2} \mathopen{}\left(p_k + q_k\right)\mathclose{}$ for each $k$. The **Jensen–Shannon divergence** of $p$ and $q$ [\[23\]](#ref-lin1991divergence), [\[24\]](#ref-wikipedia_jensen_shannon) is the average of the [KL divergences](#def-kl-divergence) of $m$ from $p$ and from $q$:
>
> $${{D_{\mathrm{JS}}}\mathopen{}\left(p \,\Vert\, q\right)\mathclose{}} \stackrel{\text{def}}{=}\tfrac{1}{2} {{D_{\mathrm{KL}}}\mathopen{}\left(p \,\Vert\, m\right)\mathclose{}} + \tfrac{1}{2} {{D_{\mathrm{KL}}}\mathopen{}\left(q \,\Vert\, m\right)\mathclose{}}.
> \tag{12}$$

> **NOTE:**
>
> **Example 58 (Jensen–Shannon divergence of two coins)**  
>
> Take the fair coin $p = (\tfrac{1}{2}, \tfrac{1}{2})$ and the biased coin $q = (\tfrac{9}{10}, \tfrac{1}{10})$ of [Example 56](#exm-divergence-kl). Their [average](https://morrison-lab.github.io/mds/linear-algebra-vectors.html#def-mean) is $m = (\tfrac{7}{10}, \tfrac{3}{10})$. By [Theorem 25](#thm-kl-divergence-discrete), with [logarithms](https://morrison-lab.github.io/mds/algebra-exponentials.html#def-logarithm) to [base](https://morrison-lab.github.io/mds/algebra-basics.html#def-power-base) 2,
>
> $$\begin{aligned}
> {{D_{\mathrm{KL}}}\mathopen{}\left(p \,\Vert\, m\right)\mathclose{}} &= \tfrac{1}{2} \log_2 \tfrac{5}{7} + \tfrac{1}{2} \log_2 \tfrac{5}{3} \approx 0.126, \\
> {{D_{\mathrm{KL}}}\mathopen{}\left(q \,\Vert\, m\right)\mathclose{}} &= \tfrac{9}{10} \log_2 \tfrac{9}{7} + \tfrac{1}{10} \log_2 \tfrac{1}{3} \approx 0.168, \\
> {{D_{\mathrm{JS}}}\mathopen{}\left(p \,\Vert\, q\right)\mathclose{}} &= \tfrac{1}{2} \mathopen{}\left(0.126 + 0.168\right)\mathclose{} \approx 0.147.
> \end{aligned}
> \tag{13}$$
>
> Swapping $p$ and $q$ leaves $m$ unchanged and swaps the two terms of [Equation 12](#eq-js-divergence), so ${{D_{\mathrm{JS}}}\mathopen{}\left(q \,\Vert\, p\right)\mathclose{}} \approx 0.147$ too. The [KL divergence](#def-kl-divergence) of the same two coins has ${{D_{\mathrm{KL}}}\mathopen{}\left(p \,\Vert\, q\right)\mathclose{}} \approx 0.737$ but ${{D_{\mathrm{KL}}}\mathopen{}\left(q \,\Vert\, p\right)\mathclose{}} \approx 0.531$.

> **NOTE:**
>
> **Exercise 22 (Jensen–Shannon divergence from a coin that never lands tails)** Let $p = (\tfrac{1}{2}, \tfrac{1}{2})$ be the fair coin of [Example 58](#exm-js-divergence-coins), and let $q = (1, 0)$ be a coin that always lands heads. The [KL divergence](#def-kl-divergence) ${{D_{\mathrm{KL}}}\mathopen{}\left(p \,\Vert\, q\right)\mathclose{}}$ is infinite by [Definition 25](#def-kl-divergence), because $p$ gives tails positive [probability](probability-basics.llms.md#def-probability) and $q$ gives it none.
>
> > **TIP:**
> >
> > Find the [average](https://morrison-lab.github.io/mds/linear-algebra-vectors.html#def-mean) $m$ of $p$ and $q$ first, as in [Definition 27](#def-js-divergence), then use [Theorem 25](#thm-kl-divergence-discrete) for each of the two [KL divergences](#def-kl-divergence) from $m$.
>
> Compute the [Jensen–Shannon divergence](#def-js-divergence) ${{D_{\mathrm{JS}}}\mathopen{}\left(p \,\Vert\, q\right)\mathclose{}}$ in [bits](https://morrison-lab.github.io/ids/entropy.html#def-bit).

> **NOTE:**
>
> *Solution 18*. This solution uses $m = (\tfrac{3}{4}, \tfrac{1}{4})$, the [average](https://morrison-lab.github.io/mds/linear-algebra-vectors.html#def-mean) of $p$ and $q$. By [Theorem 25](#thm-kl-divergence-discrete), with [logarithms](https://morrison-lab.github.io/mds/algebra-exponentials.html#def-logarithm) to [base](https://morrison-lab.github.io/mds/algebra-basics.html#def-power-base) 2, and dropping the term of ${{D_{\mathrm{KL}}}\mathopen{}\left(q \,\Vert\, m\right)\mathclose{}}$ with $q_2 = 0$,
>
> $$\begin{aligned}
> {{D_{\mathrm{KL}}}\mathopen{}\left(p \,\Vert\, m\right)\mathclose{}} &= \tfrac{1}{2} \log_2 \tfrac{2}{3} + \tfrac{1}{2} \log_2 2 \approx 0.208, \\
> {{D_{\mathrm{KL}}}\mathopen{}\left(q \,\Vert\, m\right)\mathclose{}} &= 1 \cdot\log_2 \tfrac{4}{3} \approx 0.415, \\
> {{D_{\mathrm{JS}}}\mathopen{}\left(p \,\Vert\, q\right)\mathclose{}} &= \tfrac{1}{2} \mathopen{}\left(0.208 + 0.415\right)\mathclose{} \approx 0.311 \text{ bits}.
> \end{aligned}
> \tag{14}$$
>
> The [Jensen–Shannon divergence](#def-js-divergence) is a [real number](https://morrison-lab.github.io/mcs/number-systems.html#def-real-numbers), although ${{D_{\mathrm{KL}}}\mathopen{}\left(p \,\Vert\, q\right)\mathclose{}} = \infty$.

> **NOTE:**
>
> **Exercise 23 (The Jensen–Shannon divergence as a divergence)** The [KL divergence](#def-kl-divergence) is a [divergence](#def-divergence) that can be infinite. The [Jensen–Shannon divergence](#def-js-divergence) [averages](https://morrison-lab.github.io/mds/linear-algebra-vectors.html#def-mean) two KL divergences from the average $m$ of $p$ and $q$.
>
> > **TIP:**
> >
> > Use [Theorem 25](#thm-kl-divergence-discrete) and [Theorem 26](#thm-kl-divergence-nonnegative), after checking that $m_k > 0$ wherever $p_k > 0$ or $q_k > 0$.
>
> Show that ${{D_{\mathrm{JS}}}\mathopen{}\left(p \,\Vert\, q\right)\mathclose{}}$ is a [real number](https://morrison-lab.github.io/mcs/number-systems.html#def-real-numbers) in $[0, \infty)$ [for all](https://morrison-lab.github.io/mcs/proof-writing.html#def-universal-quantifier) $p$ and $q$ in ${\mathcal{P}_{K}}$, and that ${{D_{\mathrm{JS}}}\mathopen{}\left(p \,\Vert\, q\right)\mathclose{}} = 0$ exactly when $p = q$.

> **NOTE:**
>
> *Solution 19*. Let $m$ be the [average](https://morrison-lab.github.io/mds/linear-algebra-vectors.html#def-mean) of $p$ and $q$, as in [Definition 27](#def-js-divergence). For each $k$ with $p_k > 0$, $m_k = \tfrac{1}{2} \mathopen{}\left(p_k + q_k\right)\mathclose{} \ge \tfrac{1}{2} p_k > 0$. Likewise $m_k > 0$ for each $k$ with $q_k > 0$. So [Theorem 25](#thm-kl-divergence-discrete) applies to ${{D_{\mathrm{KL}}}\mathopen{}\left(p \,\Vert\, m\right)\mathclose{}}$ and to ${{D_{\mathrm{KL}}}\mathopen{}\left(q \,\Vert\, m\right)\mathclose{}}$, and writes each as a [sum](https://morrison-lab.github.io/mds/algebra-sums.html#def-summation) of $K$ [real numbers](https://morrison-lab.github.io/mcs/number-systems.html#def-real-numbers). By [Theorem 26](#thm-kl-divergence-nonnegative), each is also at least $0$. So their average, ${{D_{\mathrm{JS}}}\mathopen{}\left(p \,\Vert\, q\right)\mathclose{}}$, is a real number in $[0, \infty)$.
>
> The average of two nonnegative numbers is $0$ exactly when both are $0$. By [Theorem 26](#thm-kl-divergence-nonnegative), ${{D_{\mathrm{KL}}}\mathopen{}\left(p \,\Vert\, m\right)\mathclose{}} = 0$ exactly when $p = m$, and ${{D_{\mathrm{KL}}}\mathopen{}\left(q \,\Vert\, m\right)\mathclose{}} = 0$ exactly when $q = m$. If $p = q$, then $m = p = q$, so both [KL divergences](#def-kl-divergence) are $0$. Conversely, if $p = m$, then $p_k = \tfrac{1}{2} \mathopen{}\left(p_k + q_k\right)\mathclose{}$ for each $k$, which gives $p_k = q_k$, so $p = q$. Hence ${{D_{\mathrm{JS}}}\mathopen{}\left(p \,\Vert\, q\right)\mathclose{}} = 0$ exactly when $p = q$.

> **NOTE:**
>
> **Theorem 28 (The Jensen–Shannon divergence is a divergence with real values)** The [Jensen–Shannon divergence](#def-js-divergence) is a [divergence](#def-divergence) on ${\mathcal{P}_{K}}$ whose values are [real numbers](https://morrison-lab.github.io/mcs/number-systems.html#def-real-numbers): [for all](https://morrison-lab.github.io/mcs/proof-writing.html#def-universal-quantifier) $p$ and $q$ in ${\mathcal{P}_{K}}$,
>
> $${{D_{\mathrm{JS}}}\mathopen{}\left(p \,\Vert\, q\right)\mathclose{}} \in [0, \infty),
> \tag{15}$$
>
> with ${{D_{\mathrm{JS}}}\mathopen{}\left(p \,\Vert\, q\right)\mathclose{}} = 0$ exactly when $p = q$.

> **NOTE:**
>
> *Proof*. Let $m$ be the [average](https://morrison-lab.github.io/mds/linear-algebra-vectors.html#def-mean) of $p$ and $q$. Wherever $p_k > 0$, $m_k \ge \tfrac{1}{2} p_k$, so $m_k > 0$, and wherever $q_k > 0$, $m_k \ge \tfrac{1}{2} q_k$, so $m_k > 0$ there too. So [Theorem 25](#thm-kl-divergence-discrete) writes ${{D_{\mathrm{KL}}}\mathopen{}\left(p \,\Vert\, m\right)\mathclose{}}$ and ${{D_{\mathrm{KL}}}\mathopen{}\left(q \,\Vert\, m\right)\mathclose{}}$ as [sums](https://morrison-lab.github.io/mds/algebra-sums.html#def-summation) of $K$ [real numbers](https://morrison-lab.github.io/mcs/number-systems.html#def-real-numbers) each, and [Theorem 26](#thm-kl-divergence-nonnegative) gives ${{D_{\mathrm{KL}}}\mathopen{}\left(p \,\Vert\, m\right)\mathclose{}} \ge 0$ and ${{D_{\mathrm{KL}}}\mathopen{}\left(q \,\Vert\, m\right)\mathclose{}} \ge 0$. Their average ${{D_{\mathrm{JS}}}\mathopen{}\left(p \,\Vert\, q\right)\mathclose{}}$ is then in $[0, \infty)$.
>
> The average is $0$ exactly when ${{D_{\mathrm{KL}}}\mathopen{}\left(p \,\Vert\, m\right)\mathclose{}} = 0$ and ${{D_{\mathrm{KL}}}\mathopen{}\left(q \,\Vert\, m\right)\mathclose{}} = 0$, which by [Theorem 26](#thm-kl-divergence-nonnegative) holds exactly when $p = m$ and $q = m$. Since $p_k = m_k$ holds exactly when $p_k = q_k$, both hold exactly when $p = q$.

> **NOTE:**
>
> **Example 59 (A coin has Jensen–Shannon divergence zero from itself)**  
>
> For the fair coin $p = (\tfrac{1}{2}, \tfrac{1}{2})$, the [average](https://morrison-lab.github.io/mds/linear-algebra-vectors.html#def-mean) of $p$ with itself is $m = p$, so both terms of [Equation 12](#eq-js-divergence) are ${{D_{\mathrm{KL}}}\mathopen{}\left(p \,\Vert\, p\right)\mathclose{}} = 0$, and the [Jensen–Shannon divergence](#def-js-divergence) ${{D_{\mathrm{JS}}}\mathopen{}\left(p \,\Vert\, p\right)\mathclose{}}$ is $0$. For the two different coins of [Example 58](#exm-js-divergence-coins), ${{D_{\mathrm{JS}}}\mathopen{}\left(p \,\Vert\, q\right)\mathclose{}} \approx 0.147 > 0$, as [Theorem 28](#thm-js-divergence-is-divergence) requires.

> **NOTE:**
>
> **Exercise 24 (An upper bound on the Jensen–Shannon divergence)** The [Jensen–Shannon divergence](#def-js-divergence) is less than $\infty$ by [Theorem 28](#thm-js-divergence-is-divergence), and in fact it never exceeds a fixed number that depends on neither $p$ nor $q$.
>
> > **TIP:**
> >
> > Use [Theorem 25](#thm-kl-divergence-discrete) to write ${{D_{\mathrm{KL}}}\mathopen{}\left(p \,\Vert\, m\right)\mathclose{}}$ as a [sum](https://morrison-lab.github.io/mds/algebra-sums.html#def-summation) over the $k$ with $p_k > 0$, and [bound](https://morrison-lab.github.io/mcs/sets.html#def-bound) each [ratio](https://morrison-lab.github.io/mds/algebra-sums.html#def-ratio) $p_k / m_k$, where $m$ is the [average](https://morrison-lab.github.io/mds/linear-algebra-vectors.html#def-mean) of $p$ and $q$.
>
> Show that ${{D_{\mathrm{JS}}}\mathopen{}\left(p \,\Vert\, q\right)\mathclose{}} \le \log 2$ [for all](https://morrison-lab.github.io/mcs/proof-writing.html#def-universal-quantifier) $p$ and $q$ in ${\mathcal{P}_{K}}$, with equality exactly when no $k$ has both $p_k > 0$ and $q_k > 0$.

> **NOTE:**
>
> *Solution 20*. Let $m$ be the [average](https://morrison-lab.github.io/mds/linear-algebra-vectors.html#def-mean) of $p$ and $q$. For each $k$ with $p_k > 0$, $m_k = \tfrac{1}{2} \mathopen{}\left(p_k + q_k\right)\mathclose{} \ge \tfrac{1}{2} p_k$, so $p_k / m_k \le 2$, with equality exactly when $q_k = 0$. The [logarithm](https://morrison-lab.github.io/mds/algebra-exponentials.html#def-logarithm) is increasing, so by [Theorem 25](#thm-kl-divergence-discrete), with every [sum](https://morrison-lab.github.io/mds/algebra-sums.html#def-summation) over the $k$ with $p_k > 0$,
>
> $$\begin{aligned}
> {{D_{\mathrm{KL}}}\mathopen{}\left(p \,\Vert\, m\right)\mathclose{}}
> &= \sum_k p_k \log \frac{p_k}{m_k} \\
> &\le \sum_k p_k \log 2 \\
> &= \log 2,
> \end{aligned}
> \tag{16}$$
>
> with equality exactly when $q_k = 0$ for every $k$ with $p_k > 0$. In the same way, ${{D_{\mathrm{KL}}}\mathopen{}\left(q \,\Vert\, m\right)\mathclose{}} \le \log 2$, with equality exactly when $p_k = 0$ for every $k$ with $q_k > 0$. So ${{D_{\mathrm{JS}}}\mathopen{}\left(p \,\Vert\, q\right)\mathclose{}}$, the average of the two, is at most $\log 2$. The average is $\log 2$ exactly when both [bounds](https://morrison-lab.github.io/mcs/sets.html#def-bound) hold with equality, which is exactly when no $k$ has both $p_k > 0$ and $q_k > 0$.

> **NOTE:**
>
> **Theorem 29 (The Jensen–Shannon divergence is at most one bit)** [For all](https://morrison-lab.github.io/mcs/proof-writing.html#def-universal-quantifier) $p$ and $q$ in ${\mathcal{P}_{K}}$, the [Jensen–Shannon divergence](#def-js-divergence) satisfies
>
> $${{D_{\mathrm{JS}}}\mathopen{}\left(p \,\Vert\, q\right)\mathclose{}} \le \log 2,
> \tag{17}$$
>
> which is $1$ bit with [logarithms](https://morrison-lab.github.io/mds/algebra-exponentials.html#def-logarithm) to [base](https://morrison-lab.github.io/mds/algebra-basics.html#def-power-base) 2. Equality holds exactly when no $k$ has both $p_k > 0$ and $q_k > 0$.

> **NOTE:**
>
> *Proof*. Let $m$ be the [average](https://morrison-lab.github.io/mds/linear-algebra-vectors.html#def-mean) of $p$ and $q$. Every [sum](https://morrison-lab.github.io/mds/algebra-sums.html#def-summation) below runs over the $k$ with $p_k > 0$. For each such $k$, $m_k \ge \tfrac{1}{2} p_k$, so $\log \mathopen{}\left(p_k / m_k\right)\mathclose{} \le \log 2$, with equality exactly when $q_k = 0$. By [Theorem 25](#thm-kl-divergence-discrete),
>
> $$\begin{aligned}
> {{D_{\mathrm{KL}}}\mathopen{}\left(p \,\Vert\, m\right)\mathclose{}}
> &= \sum_k p_k \log \frac{p_k}{m_k} && \text{(KL divergence of two mass functions)} \\
> &\le \sum_k p_k \log 2 && \text{(bound each term)} \\
> &= \log 2, && \text{(} p \text{ sums to one)}
> \end{aligned}
> \tag{18}$$
>
> with equality exactly when $q_k = 0$ for every $k$ with $p_k > 0$. Swapping $p$ and $q$ gives ${{D_{\mathrm{KL}}}\mathopen{}\left(q \,\Vert\, m\right)\mathclose{}} \le \log 2$, with equality exactly when $p_k = 0$ for every $k$ with $q_k > 0$. Averaging the two [bounds](https://morrison-lab.github.io/mcs/sets.html#def-bound) gives [Equation 17](#eq-js-divergence-bound), with equality exactly when both bounds are equalities.

> **NOTE:**
>
> **Example 60 (Two coins that never agree have Jensen–Shannon divergence one bit)**  
>
> Let $p = (1, 0)$ be a coin that always lands heads and $q = (0, 1)$ a coin that always lands tails. No [outcome](probability-basics.llms.md#def-experiment-outcome) has positive [probability](probability-basics.llms.md#def-probability) under both, so [Theorem 29](#thm-js-divergence-bound) says that ${{D_{\mathrm{JS}}}\mathopen{}\left(p \,\Vert\, q\right)\mathclose{}} = \log 2$. Directly, the [average](https://morrison-lab.github.io/mds/linear-algebra-vectors.html#def-mean) of $p$ and $q$ is $m = (\tfrac{1}{2}, \tfrac{1}{2})$, and with [logarithms](https://morrison-lab.github.io/mds/algebra-exponentials.html#def-logarithm) to [base](https://morrison-lab.github.io/mds/algebra-basics.html#def-power-base) 2,
>
> $$\begin{aligned}
> {{D_{\mathrm{KL}}}\mathopen{}\left(p \,\Vert\, m\right)\mathclose{}} &= 1 \cdot\log_2 \frac{1}{1/2} = 1, \\
> {{D_{\mathrm{KL}}}\mathopen{}\left(q \,\Vert\, m\right)\mathclose{}} &= 1 \cdot\log_2 \frac{1}{1/2} = 1, \\
> {{D_{\mathrm{JS}}}\mathopen{}\left(p \,\Vert\, q\right)\mathclose{}} &= \tfrac{1}{2} \mathopen{}\left(1 + 1\right)\mathclose{} = 1 \text{ bit}.
> \end{aligned}
> \tag{19}$$
>
> The two coins of [Example 58](#exm-js-divergence-coins) share both outcomes, and their [Jensen–Shannon divergence](#def-js-divergence), about $0.147$ [bits](https://morrison-lab.github.io/ids/entropy.html#def-bit), is well below the $1$-bit ceiling in [Theorem 29](#thm-js-divergence-bound).

> **NOTE:**
>
> **Definition 28 (Total variation distance, statistical distance, variational distance)** Let $p$ and $q$ be in ${\mathcal{P}_{K}}$, the [set](https://morrison-lab.github.io/mcs/sets.html#def-set) of [probability mass functions](random-variables.llms.md#def-pmf) on ${\mathopen{}\left\{1, \ldots, K\right\}\mathclose{}}$. The **total variation distance**, **statistical distance**, or **variational distance** between $p$ and $q$ [\[25\]](#ref-wikipedia_total_variation) is the largest difference between the [probabilities](probability-basics.llms.md#def-probability) that $p$ and $q$ give to the same [event](probability-basics.llms.md#def-event):
>
> $${{d_{\mathrm{TV}}}\mathopen{}\left(p, q\right)\mathclose{}} \stackrel{\text{def}}{=}\max_{A \subseteq {\mathopen{}\left\{1, \ldots, K\right\}\mathclose{}}} \mathopen{}\left|\sum_{k \in A} p_k - \sum_{k \in A} q_k\right|\mathclose{}.
> \tag{20}$$

> **NOTE:**
>
> **Example 61 (Total variation distance between two coins)** Take the fair coin $p = (\tfrac{1}{2}, \tfrac{1}{2})$ and the biased coin $q = (\tfrac{9}{10}, \tfrac{1}{10})$ of [Example 56](#exm-divergence-kl). The [events](probability-basics.llms.md#def-event) are the four [subsets](https://morrison-lab.github.io/mcs/sets.html#def-subset) of ${\mathopen{}\left\{1, 2\right\}\mathclose{}}$, and the difference between their [probabilities](probability-basics.llms.md#def-probability) under $p$ and under $q$ is:
>
> - **No [outcome](probability-basics.llms.md#def-experiment-outcome),** $A = \emptyset$: $\mathopen{}\left|0 - 0\right|\mathclose{} = 0$.
> - **Heads,** $A = {\mathopen{}\left\{1\right\}\mathclose{}}$: $\mathopen{}\left|\tfrac{1}{2} - \tfrac{9}{10}\right|\mathclose{} = \tfrac{2}{5}$.
> - **Tails,** $A = {\mathopen{}\left\{2\right\}\mathclose{}}$: $\mathopen{}\left|\tfrac{1}{2} - \tfrac{1}{10}\right|\mathclose{} = \tfrac{2}{5}$.
> - **Either outcome,** $A = {\mathopen{}\left\{1, 2\right\}\mathclose{}}$: $\mathopen{}\left|1 - 1\right|\mathclose{} = 0$.
>
> The largest difference is $\tfrac{2}{5}$, so the [total variation distance](#def-tv-distance) is ${{d_{\mathrm{TV}}}\mathopen{}\left(p, q\right)\mathclose{}} = \tfrac{2}{5}$. [Figure 5](#fig-tv-distance-coins) shows the two [mass functions](random-variables.llms.md#def-pmf): $q$ moves $\tfrac{2}{5}$ of the probability of tails onto heads, and that shifted amount is the distance.
>
> Show code
>
> ``` r
> # the two coins' mass functions, in one long table for side-by-side bars
> coins <-
>   dplyr::tribble(
>     ~`mass function`, ~outcome, ~probability,
>     "p: fair", "heads", 0.5,
>     "p: fair", "tails", 0.5,
>     "q: biased", "heads", 0.9,
>     "q: biased", "tails", 0.1
>   )
>
> coins_plot <-
>   coins |>
>   ggplot2::ggplot() +
>   ggplot2::aes(x = outcome, y = probability, fill = `mass function`) +
>   ggplot2::geom_col(position = "dodge") +
>   ggplot2::theme(legend.position = "bottom")
>
> coins_plot
> ```
>
> > **NOTE:**
> >
> > [![Side-by-side bars for heads and tails. The fair coin has 0.5 on each outcome. The biased coin has 0.9 on heads and 0.1 on tails, so its heads bar is 0.4 taller and its tails bar is 0.4 shorter than the fair coin's. ](expectation_files/figure-html/fig-tv-distance-coins-1.png)](expectation_files/figure-html/fig-tv-distance-coins-1.png "Figure 5: Mass functions of a fair coin and a coin biased toward heads")
> >
> > Figure 5: Mass functions of a fair coin and a coin biased toward heads

> **NOTE:**
>
> **Exercise 25 (Total variation distance from the outcome probabilities)** The [total variation distance](#def-tv-distance) is a [maximum](https://morrison-lab.github.io/mds/algebra-basics.html#def-maximum) over all $2^K$ [events](probability-basics.llms.md#def-event), so computing it from its definition requires checking every event, as [Example 61](#exm-tv-distance-coins) does for $K = 2$. Writing the distance in terms of the [outcome](probability-basics.llms.md#def-experiment-outcome) [probabilities](probability-basics.llms.md#def-probability) alone avoids that search.
>
> > **TIP:**
> >
> > Let $B$ be the [set](https://morrison-lab.github.io/mcs/sets.html#def-set) of $k$ with $p_k > q_k$, and compare the difference for any [event](probability-basics.llms.md#def-event) $A$ with the differences for $B$ and for its [complement](probability-basics.llms.md#def-complement).
>
> Show that ${{d_{\mathrm{TV}}}\mathopen{}\left(p, q\right)\mathclose{}} = \tfrac{1}{2} \sum_{k=1}^{K} \mathopen{}\left|p_k - q_k\right|\mathclose{}$ [for all](https://morrison-lab.github.io/mcs/proof-writing.html#def-universal-quantifier) $p$ and $q$ in ${\mathcal{P}_{K}}$.

> **NOTE:**
>
> *Solution 21*. For each $k$, let $d_k \stackrel{\text{def}}{=}p_k - q_k$ denote the difference of the two [probabilities](probability-basics.llms.md#def-probability). Both $p$ and $q$ [sum](https://morrison-lab.github.io/mds/algebra-sums.html#def-summation) to one, so $\sum_{k=1}^{K} d_k = 0$. Let $B$ be the [set](https://morrison-lab.github.io/mcs/sets.html#def-set) of $k$ with $d_k > 0$, and let $s \stackrel{\text{def}}{=}\sum_{k \in B} d_k$. The terms outside $B$ then sum to $-s$, and each of them is at most $0$, so
>
> $$\sum_{k=1}^{K} \mathopen{}\left|d_k\right|\mathclose{} = \sum_{k \in B} d_k - \sum_{k \notin B} d_k = s + s = 2s.
> \tag{21}$$
>
> For any [event](probability-basics.llms.md#def-event) $A \subseteq {\mathopen{}\left\{1, \ldots, K\right\}\mathclose{}}$, the difference $\sum_{k \in A} d_k$ is at most $s$, because dropping the terms of $A$ outside $B$, which are at most $0$, and adding the terms of $B$ outside $A$, which are positive, can only increase it. In the same way, $\sum_{k \in A} d_k$ is at least $\sum_{k \notin B} d_k = -s$. So $\mathopen{}\left|\sum_{k \in A} d_k\right|\mathclose{} \le s$ for every $A$, and $A = B$ attains $s$. The [maximum](https://morrison-lab.github.io/mds/algebra-basics.html#def-maximum) in [Definition 28](#def-tv-distance) is therefore $s = \tfrac{1}{2} \sum_{k=1}^{K} \mathopen{}\left|p_k - q_k\right|\mathclose{}$.

> **NOTE:**
>
> **Theorem 30 (Total variation distance is half the sum of absolute differences)** [For all](https://morrison-lab.github.io/mcs/proof-writing.html#def-universal-quantifier) $p$ and $q$ in ${\mathcal{P}_{K}}$, the [total variation distance](#def-tv-distance) is half the [sum](https://morrison-lab.github.io/mds/algebra-sums.html#def-summation) of the [absolute differences](https://morrison-lab.github.io/mds/algebra-basics.html#def-absolute-value) between their [outcome](probability-basics.llms.md#def-experiment-outcome) [probabilities](probability-basics.llms.md#def-probability):
>
> $${{d_{\mathrm{TV}}}\mathopen{}\left(p, q\right)\mathclose{}} = \tfrac{1}{2} \sum_{k=1}^{K} \mathopen{}\left|p_k - q_k\right|\mathclose{}.
> \tag{22}$$
>
> The largest difference in [Equation 20](#eq-tv-distance) is attained by the [event](probability-basics.llms.md#def-event) $B = {{\mathopen{}\left\{k : p_k > q_k\right\}\mathclose{}}}$.

> **NOTE:**
>
> *Proof*. Let $d_k \stackrel{\text{def}}{=}p_k - q_k$ and $s \stackrel{\text{def}}{=}\sum_{k \in B} d_k$. Since $p$ and $q$ each [sum](https://morrison-lab.github.io/mds/algebra-sums.html#def-summation) to one, $\sum_{k=1}^{K} d_k = 0$, so $\sum_{k \notin B} d_k = -s$. Every $d_k$ with $k \in B$ is positive, and every other $d_k$ is at most $0$, so $\sum_{k=1}^{K} \mathopen{}\left|d_k\right|\mathclose{} = s - (-s) = 2s$.
>
> Let $A$ be any [event](probability-basics.llms.md#def-event). Then
>
> $$\begin{aligned}
> \sum_{k \in A} d_k
> &= \sum_{k \in A \cap B} d_k + \sum_{k \in A \setminus B} d_k && \text{(split } A \text{ by } B \text{)} \\
> &\le \sum_{k \in A \cap B} d_k && \text{(terms outside } B \text{ are at most } 0 \text{)} \\
> &\le \sum_{k \in B} d_k = s. && \text{(terms in } B \text{ are positive)}
> \end{aligned}
> \tag{23}$$
>
> In the same way, $\sum_{k \in A} d_k \ge \sum_{k \notin B} d_k = -s$. So $\mathopen{}\left|\sum_{k \in A} d_k\right|\mathclose{} \le s$ for every event $A$, with equality for $A = B$, and the [maximum](https://morrison-lab.github.io/mds/algebra-basics.html#def-maximum) in [Equation 20](#eq-tv-distance) is $s = \tfrac{1}{2} \sum_{k=1}^{K} \mathopen{}\left|d_k\right|\mathclose{}$.

> **NOTE:**
>
> **Example 62 (Total variation distance between two mass functions on three outcomes)**  
>
> Let $p = (\tfrac{1}{2}, \tfrac{1}{4}, \tfrac{1}{4})$ and $q = (\tfrac{1}{4}, \tfrac{1}{2}, \tfrac{1}{4})$, the [mass functions](random-variables.llms.md#def-pmf) of [Exercise 13](#exr-cross-entropy-numeric-definition). By [Theorem 30](#thm-tv-distance-half-sum),
>
> $$\begin{aligned}
> {{d_{\mathrm{TV}}}\mathopen{}\left(p, q\right)\mathclose{}}
> &= \tfrac{1}{2} \mathopen{}\left(\mathopen{}\left|\tfrac{1}{2} - \tfrac{1}{4}\right|\mathclose{} + \mathopen{}\left|\tfrac{1}{4} - \tfrac{1}{2}\right|\mathclose{} + \mathopen{}\left|\tfrac{1}{4} - \tfrac{1}{4}\right|\mathclose{}\right)\mathclose{} \\
> &= \tfrac{1}{2} \mathopen{}\left(\tfrac{1}{4} + \tfrac{1}{4} + 0\right)\mathclose{} \\
> &= \tfrac{1}{4}.
> \end{aligned}
> \tag{24}$$
>
> The [event](probability-basics.llms.md#def-event) that attains it is $B = {\mathopen{}\left\{1\right\}\mathclose{}}$, whose [probability](probability-basics.llms.md#def-probability) is $\tfrac{1}{2}$ under $p$ and $\tfrac{1}{4}$ under $q$. Checking all eight events from the [definition](#def-tv-distance) gives the same answer.

> **NOTE:**
>
> **Exercise 26 (Is the total variation distance a metric?)** [Example 57](#exm-kl-triangle) shows that the [KL divergence](#def-kl-divergence) is not a [metric](https://morrison-lab.github.io/mds/linear-algebra-vectors.html#def-distance-metric). The [total variation distance](#def-tv-distance), as its name suggests, behaves like a distance.
>
> > **TIP:**
> >
> > Start from [Theorem 30](#thm-tv-distance-half-sum), and apply the [inequality](https://morrison-lab.github.io/mcs/proof-writing.html#def-inequality) $\mathopen{}\left|a + b\right|\mathclose{} \le \mathopen{}\left|a\right|\mathclose{} + \mathopen{}\left|b\right|\mathclose{}$ for [absolute values](https://morrison-lab.github.io/mds/algebra-basics.html#def-absolute-value) of [real numbers](https://morrison-lab.github.io/mcs/number-systems.html#def-real-numbers) to each [outcome](probability-basics.llms.md#def-experiment-outcome).
>
> Show that ${d_{\mathrm{TV}}}$ is a [metric](https://morrison-lab.github.io/mds/linear-algebra-vectors.html#def-distance-metric) on ${\mathcal{P}_{K}}$.

> **NOTE:**
>
> *Solution 22*. Let $p$, $q$ and $r$ be in ${\mathcal{P}_{K}}$. By [Theorem 30](#thm-tv-distance-half-sum), ${{d_{\mathrm{TV}}}\mathopen{}\left(p, q\right)\mathclose{}} = \tfrac{1}{2} \sum_{k=1}^{K} \mathopen{}\left|p_k - q_k\right|\mathclose{}$, which is a [real number](https://morrison-lab.github.io/mcs/number-systems.html#def-real-numbers). The three conditions of a [metric](https://morrison-lab.github.io/mds/linear-algebra-vectors.html#def-distance-metric) hold:
>
> - **Zero exactly at equality:** a [sum](https://morrison-lab.github.io/mds/algebra-sums.html#def-summation) of nonnegative terms is $0$ exactly when every term is $0$, so ${{d_{\mathrm{TV}}}\mathopen{}\left(p, q\right)\mathclose{}} = 0$ exactly when $p_k = q_k$ for every $k$.
> - **Symmetry:** $\mathopen{}\left|p_k - q_k\right|\mathclose{} = \mathopen{}\left|q_k - p_k\right|\mathclose{}$ for every $k$, so ${{d_{\mathrm{TV}}}\mathopen{}\left(p, q\right)\mathclose{}} = {{d_{\mathrm{TV}}}\mathopen{}\left(q, p\right)\mathclose{}}$.
> - **[Triangle inequality](https://morrison-lab.github.io/mds/linear-algebra-vectors.html#def-distance-metric):** for every $k$, $\mathopen{}\left|p_k - r_k\right|\mathclose{} = \mathopen{}\left|{\mathopen{}\left(p_k - q_k\right)\mathclose{}} + {\mathopen{}\left(q_k - r_k\right)\mathclose{}}\right|\mathclose{} \le \mathopen{}\left|p_k - q_k\right|\mathclose{} + \mathopen{}\left|q_k - r_k\right|\mathclose{}$. Summing over $k$ and halving gives ${{d_{\mathrm{TV}}}\mathopen{}\left(p, r\right)\mathclose{}} \le {{d_{\mathrm{TV}}}\mathopen{}\left(p, q\right)\mathclose{}} + {{d_{\mathrm{TV}}}\mathopen{}\left(q, r\right)\mathclose{}}$.
>
> So ${d_{\mathrm{TV}}}$ is a metric on ${\mathcal{P}_{K}}$.

> **NOTE:**
>
> **Theorem 31 (Total variation distance is a metric)** The [total variation distance](#def-tv-distance) ${d_{\mathrm{TV}}}$ is a [metric](https://morrison-lab.github.io/mds/linear-algebra-vectors.html#def-distance-metric) on ${\mathcal{P}_{K}}$: [for all](https://morrison-lab.github.io/mcs/proof-writing.html#def-universal-quantifier) $p$, $q$ and $r$ in ${\mathcal{P}_{K}}$, ${{d_{\mathrm{TV}}}\mathopen{}\left(p, q\right)\mathclose{}} = 0$ exactly when $p = q$, ${{d_{\mathrm{TV}}}\mathopen{}\left(p, q\right)\mathclose{}} = {{d_{\mathrm{TV}}}\mathopen{}\left(q, p\right)\mathclose{}}$, and
>
> $${{d_{\mathrm{TV}}}\mathopen{}\left(p, r\right)\mathclose{}} \le {{d_{\mathrm{TV}}}\mathopen{}\left(p, q\right)\mathclose{}} + {{d_{\mathrm{TV}}}\mathopen{}\left(q, r\right)\mathclose{}}.
> \tag{25}$$

> **NOTE:**
>
> *Proof*. By [Theorem 30](#thm-tv-distance-half-sum), ${{d_{\mathrm{TV}}}\mathopen{}\left(p, q\right)\mathclose{}} = \tfrac{1}{2} \sum_{k=1}^{K} \mathopen{}\left|p_k - q_k\right|\mathclose{}$. This [sum](https://morrison-lab.github.io/mds/algebra-sums.html#def-summation) of nonnegative terms is $0$ exactly when every term is $0$, that is, exactly when $p = q$. Each term is unchanged when $p$ and $q$ swap, so ${{d_{\mathrm{TV}}}\mathopen{}\left(p, q\right)\mathclose{}} = {{d_{\mathrm{TV}}}\mathopen{}\left(q, p\right)\mathclose{}}$. For each $k$,
>
> $$\begin{aligned}
> \mathopen{}\left|p_k - r_k\right|\mathclose{}
> &= \mathopen{}\left|{\mathopen{}\left(p_k - q_k\right)\mathclose{}} + {\mathopen{}\left(q_k - r_k\right)\mathclose{}}\right|\mathclose{} && \text{(add and subtract } q_k \text{)} \\
> &\le \mathopen{}\left|p_k - q_k\right|\mathclose{} + \mathopen{}\left|q_k - r_k\right|\mathclose{}. && \text{(triangle inequality for real numbers)}
> \end{aligned}
> \tag{26}$$
>
> Summing over $k$ and halving gives [Equation 25](#eq-tv-distance-triangle).

> **NOTE:**
>
> **Example 63 (Total variation distance satisfies the triangle inequality where the KL divergence fails it)**  
>
> Take the three coins of [Example 57](#exm-kl-triangle): $p = (\tfrac{1}{2}, \tfrac{1}{2})$, $r = (\tfrac{7}{10}, \tfrac{3}{10})$ and $q = (\tfrac{9}{10}, \tfrac{1}{10})$. By [Theorem 30](#thm-tv-distance-half-sum),
>
> $$\begin{aligned}
> {{d_{\mathrm{TV}}}\mathopen{}\left(p, r\right)\mathclose{}} &= \tfrac{1}{2} \mathopen{}\left(\tfrac{1}{5} + \tfrac{1}{5}\right)\mathclose{} = \tfrac{1}{5}, \\
> {{d_{\mathrm{TV}}}\mathopen{}\left(r, q\right)\mathclose{}} &= \tfrac{1}{2} \mathopen{}\left(\tfrac{1}{5} + \tfrac{1}{5}\right)\mathclose{} = \tfrac{1}{5}, \\
> {{d_{\mathrm{TV}}}\mathopen{}\left(p, q\right)\mathclose{}} &= \tfrac{1}{2} \mathopen{}\left(\tfrac{2}{5} + \tfrac{2}{5}\right)\mathclose{} = \tfrac{2}{5}.
> \end{aligned}
> \tag{27}$$
>
> So ${{d_{\mathrm{TV}}}\mathopen{}\left(p, q\right)\mathclose{}} \le {{d_{\mathrm{TV}}}\mathopen{}\left(p, r\right)\mathclose{}} + {{d_{\mathrm{TV}}}\mathopen{}\left(r, q\right)\mathclose{}}$, with equality, as [Theorem 31](#thm-tv-distance-metric) requires. For the same three coins, the [KL divergence](#def-kl-divergence) from $p$ to $q$ is more than twice the [sum](https://morrison-lab.github.io/mds/algebra-sums.html#def-summation) of the [divergences](#def-divergence) through $r$.

> **NOTE:**
>
> *Remark 18* (Families of divergences). The [KL divergence](#def-kl-divergence), the [Jensen–Shannon divergence](#def-js-divergence), and the [total variation distance](#def-tv-distance) all belong to one family, the $f$-divergences [\[26\]](#ref-wikipedia_f_divergence). Each $f$-divergence [averages](https://morrison-lab.github.io/mds/linear-algebra-vectors.html#def-mean), under $q$, a [convex function](https://morrison-lab.github.io/mds/algebra-convexity.html#def-convex-function) $f$ of the [ratio](https://morrison-lab.github.io/mds/algebra-sums.html#def-ratio) $p_k / q_k$, with $f(1) = 0$, and each choice of $f$ gives a different member. Other members include the squared Hellinger distance and the chi-squared [divergence](#def-divergence). The [square root](https://morrison-lab.github.io/mds/algebra-basics.html#def-square-root) of the Jensen–Shannon divergence is a [metric](https://morrison-lab.github.io/mds/linear-algebra-vectors.html#def-distance-metric) [\[27\]](#ref-endres2003metric), although the Jensen–Shannon divergence itself is not.
>
> Other families of divergences that machine learning uses include the Rényi divergences, which contain the KL divergence as a [limit](https://morrison-lab.github.io/mds/algebra-polynomials.html#def-sequence-limit), and the Bregman divergences, which contain the squared [Euclidean distance](https://morrison-lab.github.io/mds/linear-algebra-vectors.html#def-euclidean-distance). The Wasserstein distance, a metric used to train some generative models, is not an $f$-divergence.

# 6 Further reading

> **TIP:**
>
> Lange’s textbook [\[28\]](#ref-lange2024applied) covers conditioning as a tool for computing [expectations](#def-expectation) in Section 2.3 and tail [probability](probability-basics.llms.md#def-probability) methods in Section 2.5. Evans and Rosenthal’s free textbook [\[29\]](#ref-evans2010probability) covers expectation in Chapter 3.

# Definitions on this page

- [Definition 1 (Expectation, expected value, population mean)](#def-expectation)
- [Definition 2 (Expectation of a random matrix)](#def-expectation-matrix)
- [Definition 3 (Conditional expectation)](#def-cond-expectation)
- [Definition 4 (Conditional expectation: mixed case)](#def-cond-mixed)
- [Definition 5 (Conditional expectation function)](#def-cond-expectation-function)
- [Definition 6 (Conditional expectation of a function of](#def-cond-expectation-general) $X$ and $Y$)
- [Definition 7 (Prediction)](#def-prediction)
- [Definition 8 (Loss function)](#def-loss-function)
- [Definition 9 (Squared error loss)](#def-squared-error-loss)
- [Definition 10 (Absolute error loss)](#def-absolute-error-loss)
- [Definition 11 (Risk (expected loss))](#def-risk)
- [Definition 12 (Outcome)](#def-outcome)
- [Definition 13 (Input)](#def-input)
- [Definition 14 (Prediction function)](#def-prediction-function)
- [Definition 15 (New observation)](#def-new-observation)
- [Definition 16 (Prediction error)](#def-prediction-error)
- [Definition 17 (Squared-error risk (expected prediction error))](#def-squared-error-risk)
- [Definition 18 (Residual risk (irreducible risk))](#def-irreducible-risk)
- [Definition 19 (Reducible risk)](#def-reducible-risk)
- [Definition 20 (Surprisal (**self-information**, **information content**))](#def-surprisal)
- [Definition 21 (Surprisal of a value of a continuous random variable)](#def-surprisal-continuous)
- [Definition 22 (Entropy (differential entropy, for continuous random variables))](#def-entropy)
- [Definition 23 (Surprisal under a mass function or density)](#def-surprisal-under)
- [Definition 24 (Cross-entropy)](#def-cross-entropy)
- [Definition 25 (Kullback–Leibler divergence (KL divergence, relative entropy))](#def-kl-divergence)
- [Definition 26 (Divergence)](#def-divergence)
- [Definition 27 (Jensen–Shannon divergence)](#def-js-divergence)
- [Definition 28 (Total variation distance, statistical distance, variational distance)](#def-tv-distance)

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

Wikipedia contributors, “Loss function — Wikipedia, the free encyclopedia.” 2026. Available: <https://en.wikipedia.org/wiki/Loss_function>

\[13\]

T. Hastie, R. Tibshirani, and J. Friedman, *The elements of statistical learning: Data mining, inference, and prediction*, 2nd ed. Springer, 2009. doi: [10.1007/978-0-387-84858-7](https://doi.org/10.1007/978-0-387-84858-7).

\[14\]

Wikipedia contributors, “Risk function — Wikipedia, the free encyclopedia.” 2026. Available: <https://en.wikipedia.org/wiki/Risk_function>

\[15\]

G. James, D. Witten, T. Hastie, and R. Tibshirani, *An introduction to statistical learning: With applications in R*, 2nd ed. Springer, 2021. doi: [10.1007/978-1-0716-1418-1](https://doi.org/10.1007/978-1-0716-1418-1).

\[16\]

I. Goodfellow, Y. Bengio, and A. Courville, *Deep learning*. Cambridge, MA: MIT Press, 2016. Available: <https://www.deeplearningbook.org/>

\[17\]

C. M. Bishop, *Pattern recognition and machine learning*. in Information science and statistics. New York: Springer, 2006.

\[18\]

Wikipedia contributors, “Entropy (information theory) — Wikipedia, the free encyclopedia.” 2026. Available: <https://en.wikipedia.org/wiki/Entropy_(information_theory)>

\[19\]

T. M. Cover and J. A. Thomas, *Elements of information theory*, 2nd ed. Wiley-Interscience, 2006. doi: [10.1002/047174882X](https://doi.org/10.1002/047174882X).

\[20\]

K. P. Murphy, *Machine learning: A probabilistic perspective*. in Adaptive computation and machine learning. MIT Press, 2012.

\[21\]

Wikipedia contributors, “Cross-entropy — Wikipedia, the free encyclopedia.” 2026. Available: <https://en.wikipedia.org/wiki/Cross-entropy>

\[22\]

Wikipedia contributors, “Divergence (statistics) — Wikipedia, the free encyclopedia.” 2026. Available: <https://en.wikipedia.org/wiki/Divergence_(statistics)>

\[23\]

J. Lin, “Divergence measures based on the Shannon entropy,” *IEEE Transactions on Information Theory*, vol. 37, no. 1, pp. 145–151, 1991, doi: [10.1109/18.61115](https://doi.org/10.1109/18.61115).

\[24\]

Wikipedia contributors, “Jensen–shannon divergence — Wikipedia, the free encyclopedia.” 2026. Available: <https://en.wikipedia.org/wiki/Jensen%E2%80%93Shannon_divergence>

\[25\]

Wikipedia contributors, “Total variation distance of probability measures — Wikipedia, the free encyclopedia.” 2026. Available: <https://en.wikipedia.org/wiki/Total_variation_distance_of_probability_measures>

\[26\]

Wikipedia contributors, “F-divergence — Wikipedia, the free encyclopedia.” 2026. Available: <https://en.wikipedia.org/wiki/F-divergence>

\[27\]

D. M. Endres and J. E. Schindelin, “A new metric for probability distributions,” *IEEE Transactions on Information Theory*, vol. 49, no. 7, pp. 1858–1860, 2003, doi: [10.1109/TIT.2003.813506](https://doi.org/10.1109/TIT.2003.813506).

\[28\]

K. Lange, *Applied probability*, 3rd ed. in Springer texts in statistics. Springer, 2024. doi: [10.1007/978-1-0716-4172-9](https://doi.org/10.1007/978-1-0716-4172-9).

\[29\]

M. J. Evans and J. S. Rosenthal, *Probability and statistics: The science of uncertainty*, 2nd ed. Freeman, 2010. Available: <https://utstat.utoronto.ca/mikevans/jeffrosenthal/>

Back to top
