# Expectation

Code

- [Show All Code](javascript:void(0))

- [Hide All Code](javascript:void(0))

- 

  ------------------------------------------------------------------------

- [View Source](javascript:void(0))

Published

Last modified: 2027-01-02 00:29:57 (PST)

# 1 Defining expectation

> **NOTE:**
>
> **Definition 1 (Expectation, expected value, population mean)**
>
> The **expectation**, also called the **expected value** or the **population mean**, of a [random variable](random-variables.llms.md#def-random-variable) $X$, [denoted](https://morrison-lab.github.io/mcs/chapters/expressions-algorithms.html#def-denotes) ${\mathbb{E}\mathopen{}\left[X\right]\mathclose{}}$, $\mu(X)$, or $\mu_X$, is the mean of $X$’s possible values [\[1\]](#ref-wiktionary_expectation), [\[2\]](#ref-wiktionary_expected_value), [\[3\]](#ref-wiktionary_population_mean), [\[4\]](#ref-wikipedia_expected_value), each weighted by the [probability](probability-basics.llms.md#def-probability) that $X$ lands near it. It is the [integral of](random-variables.llms.md#def-distribution-integral) $x$ against the distribution of $X$, the [measure](https://morrison-lab.github.io/mds/measures-measure-spaces.html#def-measure) that gives each [set](https://morrison-lab.github.io/mcs/chapters/sets.html#def-set) $A$ the probability $\Pr(X \in A)$:
>
> $${\mathbb{E}\mathopen{}\left[X\right]\mathclose{}} \stackrel{\text{def}}{=}\int_{\mathbb{R}} x \, \Pr(X \in dx) \tag{1}$$
>
> The expectation is defined only when this [integral](https://morrison-lab.github.io/mds/measures-integrals.html#def-integral) [converges absolutely](https://morrison-lab.github.io/mds/measures-integrals.html#def-absolutely-integrable), that is, when it is a [real number](https://morrison-lab.github.io/mcs/chapters/sets.html#def-real-numbers) with $\mathopen{}\left|x\right|\mathclose{}$ in place of $x$.

> **NOTE:**
>
> **Example 1 (Expectation of a constant random variable)**
>
> Let $c > 0$ be a [real number](https://morrison-lab.github.io/mcs/chapters/sets.html#def-real-numbers), and let $X$ take the value $c$ on every [outcome](probability-basics.llms.md#def-experiment-outcome). Then $\Pr(X \in A) = 1$ for every [set](https://morrison-lab.github.io/mcs/chapters/sets.html#def-set) $A$ that contains $c$, and $\Pr(X \in A) = 0$ for every set $A$ that does not.
>
> The [positive part](https://morrison-lab.github.io/mds/algebra-basics.html#def-positive-negative-parts) of $x$ is $x^{+} = \max(x, 0)$. Split $\mathbb{R}$ into ${\mathopen{}\left\{c\right\}\mathclose{}}$ and the rest, ${\mathbb{R} \setminus {\mathopen{}\left\{c\right\}\mathclose{}}}$. Outside ${\mathopen{}\left\{c\right\}\mathclose{}}$, the [infimum](https://morrison-lab.github.io/mds/algebra-convexity.html#def-infimum) of $x^{+}$ is $0$. The split gives the [sum](https://morrison-lab.github.io/mds/algebra-sums.html#def-summation):
>
> $$\begin{aligned}
> &\mathopen{}\left(\inf_{x \in {\mathopen{}\left\{c\right\}\mathclose{}}} x^{+}\right)\mathclose{} \Pr(X \in {\mathopen{}\left\{c\right\}\mathclose{}})
> + \mathopen{}\left(\inf_{x \notin {\mathopen{}\left\{c\right\}\mathclose{}}} x^{+}\right)\mathclose{} \Pr(X \notin {\mathopen{}\left\{c\right\}\mathclose{}}) \\
> &= c \cdot 1 + 0 \cdot 0
> && \text{(} X = c \text{ on every outcome)} \\
> &= c
> && \text{(arithmetic)}
> \end{aligned}
> \tag{2}$$
>
> Any other split has exactly one piece that contains the value $c$, and the term of that piece is at most $c$. Every other piece contributes $0$, because its [probability](probability-basics.llms.md#def-probability) is $0$. Therefore, the [supremum](https://morrison-lab.github.io/mds/algebra-convexity.html#def-supremum) of the sums, the [integral](https://morrison-lab.github.io/mds/measures-integrals.html#def-integral-nonneg) of $x^{+}$, is $c$. The same calculation with the [negative part](https://morrison-lab.github.io/mds/algebra-basics.html#def-negative-part) $x^{-} = \max(-x, 0)$ gives $c^{-} = 0$. So, by [Definition 1](#def-expectation):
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
> **Theorem 1 (The expectation is the integral of** $x$ times a density)
>
> Let $X$ be a [random variable](random-variables.llms.md#def-random-variable), and let $\mathbb{f}_X$ be a [density](random-variables.llms.md#def-density-measure) of the [distribution](random-variables.llms.md#def-distribution) of $X$ with respect to a [measure](https://morrison-lab.github.io/mds/measures-measure-spaces.html#def-measure) $\mu$ on $\mathbb{R}$. Then the [expectation of](#def-expectation) $X$ is the [integral](https://morrison-lab.github.io/mds/measures-integrals.html#def-integral) of $x$ times the density, against $\mu$, and one integral [converges absolutely](https://morrison-lab.github.io/mds/measures-integrals.html#def-absolutely-integrable) [exactly when](https://morrison-lab.github.io/mcs/chapters/propositional-logic.html#def-iff) the other does:
>
> $${\mathbb{E}\mathopen{}\left[X\right]\mathclose{}} = \int_{\mathbb{R}} x \, \mathbb{f}_X(x) \, d\mu(x)
> \tag{4}$$

> **NOTE:**
>
> *Proof*. Let $A$ be a [set](https://morrison-lab.github.io/mcs/chapters/sets.html#def-set) for which ${\mathopen{}\left\{X \in A\right\}\mathclose{}}$ is an [event](probability-basics.llms.md#def-event). The [integral](https://morrison-lab.github.io/mds/measures-integrals.html#def-integral) of its [indicator function](https://morrison-lab.github.io/mds/indicator-functions.html#def-indicator-function) against the [distribution](random-variables.llms.md#def-distribution) is $\Pr(X \in A)$, and so is its integral against $\mathbb{f}_X \, d\mu$, because $\mathbb{f}_X$ is a [density](random-variables.llms.md#def-density-measure):
>
> $$\begin{aligned}
> &\int_{\mathbb{R}} {\mathbb{1}\mathopen{}\left(x \in A\right)\mathclose{}} \, \Pr(X \in dx) \\
> &= \Pr(X \in A)
> && \text{(indicator)} \\
> &= \int_{\mathbb{R}} {\mathbb{1}\mathopen{}\left(x \in A\right)\mathclose{}} \, \mathbb{f}_X(x) \, d\mu(x)
> && \text{(density)}
> \end{aligned}
> \tag{5}$$
>
> Integrals are linear and pass to increasing [limits](https://morrison-lab.github.io/mds/algebra-polynomials.html#def-sequence-limit), so they agree for every non-negative [function](https://morrison-lab.github.io/mcs/chapters/functions.html#def-function), and in particular for $x^{+}$ and $x^{-}$, the [positive part](https://morrison-lab.github.io/mds/algebra-basics.html#def-positive-negative-parts) and [negative part](https://morrison-lab.github.io/mds/algebra-basics.html#def-negative-part) of $x$. Taking $\mathopen{}\left|x\right|\mathclose{} = x^{+} + x^{-}$ shows that one integral [converges absolutely](https://morrison-lab.github.io/mds/measures-integrals.html#def-absolutely-integrable) [exactly when](https://morrison-lab.github.io/mcs/chapters/propositional-logic.html#def-iff) the other does, and taking $x = x^{+} - x^{-}$ gives [Equation 4](#eq-expectation-density). This [proof](https://morrison-lab.github.io/mcs/chapters/direct-proof.html#def-proof) follows Billingsley [\[5, Sec. 16\]](#ref-billingsley1995probability).

> **NOTE:**
>
> **Example 2 (Expected number of heads in two fair coin flips)**
>
> Let $X$ be the number of heads in two fair coin flips. Its [PMF](random-variables.llms.md#def-pmf) is:
>
> $$\mathbb{f}_X(x) = \begin{cases}
> \tfrac{1}{4}, & x = 0 \\
> \tfrac{1}{2}, & x = 1 \\
> \tfrac{1}{4}, & x = 2
> \end{cases}
> \tag{6}$$
>
> Let $\mu$ be the [counting measure](https://morrison-lab.github.io/mds/measures-measure-spaces.html#def-counting-measure) on ${\mathopen{}\left\{0, 1, 2\right\}\mathclose{}}$. The PMF $\mathbb{f}_X$ is a [density with respect to counting measure](random-variables.llms.md#prp-pmf-density-counting) of the [distribution](random-variables.llms.md#def-distribution) of $X$, so [Theorem 1](#thm-expectation-density) applies:
>
> $$\begin{aligned}
> {\mathbb{E}\mathopen{}\left[X\right]\mathclose{}}
> &= \int x \, \mathbb{f}_X(x) \, d\mu(x)
> && \text{(expectation from a density)} \\
> &= 0 \cdot\tfrac{1}{4} + 1 \cdot\tfrac{1}{2} + 2 \cdot\tfrac{1}{4}
> && \text{(integral as a sum)} \\
> &= 1
> && \text{(arithmetic)}
> \end{aligned}
> \tag{7}$$
>
> The second equality is the [integral with respect to counting measure](https://morrison-lab.github.io/mds/measures-integrals.html#exm-integral-nonneg).

> **NOTE:**
>
> **Exercise 1 (The expected number of heads, without an integral)** Let $X$ be the number of heads in two fair coin flips.
>
> Express the [expectation of](#def-expectation) $X$ as a [sum](https://morrison-lab.github.io/mds/algebra-sums.html#def-summation), using [Theorem 1](#thm-expectation-density) with [counting measure](https://morrison-lab.github.io/mds/measures-measure-spaces.html#def-counting-measure).

> **NOTE:**
>
> *Solution 1*.
>
> The [PMF](random-variables.llms.md#def-pmf) of $X$ is a [density with respect to counting measure](random-variables.llms.md#prp-pmf-density-counting) on ${\mathopen{}\left\{0, 1, 2\right\}\mathclose{}}$, and an [integral with respect to counting measure](https://morrison-lab.github.io/mds/measures-integrals.html#exm-integral-nonneg) is a [sum](https://morrison-lab.github.io/mds/algebra-sums.html#def-summation):
>
> $$\begin{aligned}
> {\mathbb{E}\mathopen{}\left[X\right]\mathclose{}}
> &= \sum_{x\in {\mathopen{}\left\{0, 1, 2\right\}\mathclose{}}} x\cdot\mathbb{P}(X=x)
> && \text{(integral against counting measure)} \\
> &= 0 \cdot\tfrac{1}{4} + 1 \cdot\tfrac{1}{2} + 2 \cdot\tfrac{1}{4}
> && \text{(substitute the probabilities)} \\
> &= 1
> && \text{(add)}
> \end{aligned}
> \tag{8}$$

> **NOTE:**
>
> **Corollary 1 (The expectation of a discrete random variable is a sum)** If $X$ is a [discrete random variable](random-variables.llms.md#def-discrete-rv), then its [expectation](#def-expectation) is the [sum](https://morrison-lab.github.io/mds/algebra-sums.html#def-summation) of its values, each weighted by its [PMF](random-variables.llms.md#def-pmf):
>
> $${\mathbb{E}\mathopen{}\left[X\right]\mathclose{}} = \sum_{x\in \mathcal{R}(X)} x\cdot\mathbb{P}(X=x) \tag{9}$$
>
> The expectation is defined [exactly when](https://morrison-lab.github.io/mcs/chapters/propositional-logic.html#def-iff) the sum [converges absolutely](https://morrison-lab.github.io/mds/measures-integrals.html#def-absolutely-integrable).

> **NOTE:**
>
> *Proof*. The [PMF](random-variables.llms.md#def-pmf) is a [density with respect to counting measure](random-variables.llms.md#prp-pmf-density-counting) on $\mathcal{R}(X)$, and an [integral with respect to counting measure](https://morrison-lab.github.io/mds/measures-integrals.html#exm-integral-nonneg) is a [sum](https://morrison-lab.github.io/mds/algebra-sums.html#def-summation). So [Theorem 1](#thm-expectation-density) gives [Equation 9](#eq-expectation-discrete), which is defined [exactly when](https://morrison-lab.github.io/mcs/chapters/propositional-logic.html#def-iff) the sum [converges absolutely](https://morrison-lab.github.io/mds/measures-integrals.html#def-absolutely-integrable).

> **NOTE:**
>
> **Example 3 (Expectation of a fair die roll)**
>
> Let $Y$ be the number that a roll of a fair die shows, so the [range](random-variables.llms.md#def-range) is $\mathcal{R}(Y) ={\mathopen{}\left\{1, 2, 3, 4, 5, 6\right\}\mathclose{}}$ and $\mathbb{P}(Y=y) = 1/6$ for each $y$ in the range. Every value has the same weight, so the [expectation](#def-expectation) is the ordinary [mean](https://morrison-lab.github.io/lads/linear-algebra-vectors.html#def-mean) of $1, \ldots, 6$:
>
> $$\begin{aligned}
> {\mathbb{E}\mathopen{}\left[Y\right]\mathclose{}}
> &= \sum_{y \in {\mathopen{}\left\{1, 2, 3, 4, 5, 6\right\}\mathclose{}}} y \cdot\mathbb{P}(Y=y)
> && \text{(expectation from a PMF)}\\
> &= \mathopen{}\left(1 + 2 + 3 + 4 + 5 + 6\right)\mathclose{} \cdot\frac{1}{6}
> && \text{(every weight is } 1/6 \text{)}\\
> &= \frac{21}{6}
> && \text{(add)}\\
> &= 3.5
> && \text{(divide)}
> \end{aligned}
> \tag{10}$$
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
> **Exercise 2 (The expectation of a density that rises along a line)** Let $X$ have [PDF](random-variables.llms.md#def-pdf) $\mathbb{p}(X=x) = 2x$ for $x\in [0, 1]$ and $0$ elsewhere.
>
> Compute the [expectation of](#def-expectation) $X$, using [Theorem 1](#thm-expectation-density) with [Lebesgue measure](https://morrison-lab.github.io/mds/measures-measure-spaces.html#def-lebesgue-measure).

> **NOTE:**
>
> *Solution 2*.
>
> The [PDF](random-variables.llms.md#def-pdf) is a [density with respect to](random-variables.llms.md#def-density-measure) [Lebesgue measure](https://morrison-lab.github.io/mds/measures-measure-spaces.html#def-lebesgue-measure), so the [expectation](#def-expectation) is an ordinary [integral](https://morrison-lab.github.io/mds/calculus-integration.html#def-riemann-integral):
>
> $$\begin{aligned}
> {\mathbb{E}\mathopen{}\left[X\right]\mathclose{}}
> &= \int_0^1 x\cdot 2x\, dx
> && \text{(the density is } 0 \text{ outside } [0, 1] \text{)} \\
> &= \int_0^1 2 x^2 \, dx
> && \text{(multiply)} \\
> &= \frac{2}{3}
> && \text{(antiderivative } 2x^3/3 \text{)}
> \end{aligned}
> \tag{11}$$
>
> The expectation is above the midpoint $\frac{1}{2}$, because larger values have a larger [density](random-variables.llms.md#def-pdf).

> **NOTE:**
>
> **Corollary 2 (The expectation of a continuous random variable is an integral)** If $X$ is a [continuous random variable](random-variables.llms.md#def-continuous-rv) with [PDF](random-variables.llms.md#def-pdf) $\mathbb{p}(X=x)$, then its [expectation](#def-expectation) is the [integral](https://morrison-lab.github.io/mds/measures-integrals.html#def-integral) of its values, each weighted by its [density](random-variables.llms.md#def-pdf):
>
> $${\mathbb{E}\mathopen{}\left[X\right]\mathclose{}} = \int_{x\in \mathcal{R}(X)} x\cdot\mathbb{p}(X=x)\, dx \tag{12}$$
>
> The expectation is defined [exactly when](https://morrison-lab.github.io/mcs/chapters/propositional-logic.html#def-iff) the integral [converges absolutely](https://morrison-lab.github.io/mds/measures-integrals.html#def-absolutely-integrable). The [discrete](random-variables.llms.md#def-discrete-rv) case is compared with this one in [Remark: One integral covers both discrete and continuous distributions](point-masses.llms.md#rem-distribution-integral-both-cases).

> **NOTE:**
>
> *Proof*. The [PDF](random-variables.llms.md#def-pdf) is a [density with respect to](random-variables.llms.md#def-density-measure) [Lebesgue measure](https://morrison-lab.github.io/mds/measures-measure-spaces.html#def-lebesgue-measure), and the [Lebesgue integral](https://morrison-lab.github.io/mds/measures-integrals.html#def-integral) agrees with the [Riemann integral](https://morrison-lab.github.io/mds/calculus-integration.html#def-riemann-integral) whenever the latter is defined. So [Theorem 1](#thm-expectation-density) gives [Equation 12](#eq-expectation-continuous), which is defined [exactly when](https://morrison-lab.github.io/mcs/chapters/propositional-logic.html#def-iff) the [integral](https://morrison-lab.github.io/mds/measures-integrals.html#def-integral) [converges absolutely](https://morrison-lab.github.io/mds/measures-integrals.html#def-absolutely-integrable). [Remark: PMFs and PDFs differ in the reference measure](random-variables.llms.md#rem-pmf-pdf-reference-measures) compares the two reference [measures](https://morrison-lab.github.io/mds/measures-measure-spaces.html#def-measure).

> **NOTE:**
>
> **Example 4 (Expectation of a uniform random variable)**
>
> Let $X$ have the [uniform distribution](random-variables.llms.md#def-uniform) on $[\alpha, \beta]$, with [density](random-variables.llms.md#def-pdf) $\mathbb{p}(X=x) = \frac{1}{\beta- \alpha}$ for $x \in [\alpha, \beta]$ and $0$ elsewhere. [Corollary 2](#cor-expectation-continuous) gives the [expectation](#def-expectation). The density is $0$ outside $[\alpha, \beta]$, so the [integral](https://morrison-lab.github.io/mds/calculus-integration.html#def-riemann-integral) runs over that [interval](https://morrison-lab.github.io/mcs/chapters/subsets.html#def-interval):
>
> $$\begin{aligned}
> {\mathbb{E}\mathopen{}\left[X\right]\mathclose{}}
> &= \int_{\alpha}^{\beta} x \cdot\frac{1}{\beta- \alpha}\,dx
> && \text{(expectation from a density)} \\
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
> \tag{13}$$
>
> The [expectation](#def-expectation) is the midpoint of the [interval](https://morrison-lab.github.io/mcs/chapters/subsets.html#def-interval). The [integral](https://morrison-lab.github.io/mds/calculus-integration.html#def-riemann-integral) [converges absolutely](https://morrison-lab.github.io/mds/measures-integrals.html#def-absolutely-integrable), because $\mathopen{}\left|x\right|\mathclose{} \le \max(\mathopen{}\left|\alpha\right|\mathclose{}, \mathopen{}\left|\beta\right|\mathclose{})$ on the interval.

> **NOTE:**
>
> **Proposition 1 (The mean of numbers is the expectation of one chosen at random)**
>
> Let $a_1, \ldots, a_n$ be distinct [real numbers](https://morrison-lab.github.io/mcs/chapters/sets.html#def-real-numbers), and let $Y$ be one of them [chosen at random](probability-basics.llms.md#def-random-choice). Then the [expectation](#def-expectation) of $Y$ is the [mean](https://morrison-lab.github.io/lads/linear-algebra-vectors.html#def-mean) of the numbers:
>
> $${\mathbb{E}\mathopen{}\left[Y\right]\mathclose{}} = \frac{1}{n}\sum_{i=1}^na_i$$

> **NOTE:**
>
> *Proof*. The [range of](random-variables.llms.md#def-range) $Y$ is ${\mathopen{}\left\{a_1, \ldots, a_n\right\}\mathclose{}}$, and $Y$ is each of these $n$ numbers with [probability](probability-basics.llms.md#def-probability) $1/n$.
>
> $$\begin{aligned}
> {\mathbb{E}\mathopen{}\left[Y\right]\mathclose{}}
> &= \sum_{i=1}^na_i \cdot\mathbb{P}(Y = a_i)
> && \text{(expectation from a PMF)}
> \\&= \sum_{i=1}^na_i \cdot\frac{1}{n}
> && \text{(random choice)}
> \\&= \frac{1}{n}\sum_{i=1}^na_i
> && \text{(definition of the mean)}
> \end{aligned}
> \tag{14}$$

> **NOTE:**
>
> **Example 5 (Expectation of one of four numbers chosen at random)** Let $Y$ be one of the four distinct numbers $2, 3, 5, 10$, [chosen at random](probability-basics.llms.md#def-random-choice). By [Proposition 1](#prp-mean-expectation), the [expectation](#def-expectation) of $Y$ is the [mean](https://morrison-lab.github.io/lads/linear-algebra-vectors.html#def-mean) of the four numbers:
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
> **Proposition 2 (The expectation of a randomly chosen unit’s value is the average over the population)**
>
> Let a population of $n$ units have values $a_1, \ldots, a_n$, which need not be distinct. Let $U$ be one of the units $1, \ldots, n$, [chosen at random](probability-basics.llms.md#def-random-choice), and let $Y = a_U$ be the value of the chosen unit. Then the [expectation](#def-expectation) of $Y$ is the [mean](https://morrison-lab.github.io/lads/linear-algebra-vectors.html#def-mean) of the values over the whole population:
>
> $${\mathbb{E}\mathopen{}\left[Y\right]\mathclose{}} = \frac{1}{n}\sum_{i=1}^na_i$$

> **NOTE:**
>
> *Proof*. For each possible value $y$ of $Y$, let $n_y$ be the number of units whose value is $y$. Each unit is chosen with [probability](probability-basics.llms.md#def-probability) $1/n$, so $n_y / n$ is the probability that $Y = y$. The product $y \cdot n_y$ is the [sum](https://morrison-lab.github.io/mds/algebra-sums.html#def-summation) of the $n_y$ values equal to $y$. Each unit has exactly one value, so a sum over each value $y$ and each unit with that value counts every unit once.
>
> $$\begin{aligned}
> {\mathbb{E}\mathopen{}\left[Y\right]\mathclose{}}
> &= \sum_{y \in \mathcal{R}(Y)} y \cdot\mathbb{P}(Y = y)
> && \text{(expectation from a PMF)}
> \\&= \sum_{y \in \mathcal{R}(Y)} y \cdot\frac{n_y}{n}
> && \text{(random choice)}
> \\&= \frac{1}{n} \sum_{y \in \mathcal{R}(Y)} \; \sum_{i : a_i = y} a_i
> && \text{(write } y \cdot n_y \text{ as a sum)}
> \\&= \frac{1}{n}\sum_{i=1}^na_i
> && \text{(every unit counted once)}
> \end{aligned}
> \tag{15}$$
>
> When the values are distinct, every $n_y$ is $1$, and [Proposition 2](#prp-population-mean-expectation) reduces to [Proposition 1](#prp-mean-expectation).

> **NOTE:**
>
> **Example 6 (The expected fuel economy of a randomly chosen car is the average over all the cars)** Take the 392 cars in the Auto data [described on the limit theorems page](limit-theorems.llms.md#exm-clt-auto) as the whole population. Both code tabs in this example read this site’s copy, [`data/auto.csv`](data/auto.csv). Choose one car [at random](probability-basics.llms.md#def-random-choice), and let $Y$ be its fuel economy (`mpg`, in miles per gallon).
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
> *Remark 1* (The expectation extends the population mean to populations without a finite size).
>
> Group the units of a [finite](https://morrison-lab.github.io/mcs/chapters/cardinality.html#def-finite-set) population by their values, as in the [proof](https://morrison-lab.github.io/mcs/chapters/direct-proof.html#def-proof) of [Proposition 2](#prp-population-mean-expectation), so that $n_y$ of the $n$ units have value $y$. Then the [population mean](#def-expectation) is
>
> $$\frac{1}{n}\sum_{i=1}^na_i = \sum_{y} y \cdot\frac{n_y}{n},$$
>
> a [sum](https://morrison-lab.github.io/mds/algebra-sums.html#def-summation) over the distinct values, each weighted by its relative frequency $n_y / n$. For a unit [chosen at random](probability-basics.llms.md#def-random-choice), that relative frequency is the [probability mass function](random-variables.llms.md#def-pmf) of its value: $\mathbb{P}(Y = y) = n_y / n$.
>
> The [expectation of a discrete random variable](#cor-expectation-discrete) keeps the [formula](https://morrison-lab.github.io/mcs/chapters/recurrences-growth.html#def-closed-form-expression) but replaces the relative frequencies with [probabilities](probability-basics.llms.md#def-probability): ${\mathbb{E}\mathopen{}\left[X\right]\mathclose{}} = \sum_{x} x \cdot\mathbb{P}(X = x)$. That version no longer needs a population size $n$ to divide by. So it also covers [random variables](random-variables.llms.md#def-random-variable) that no finite population produces:
>
> - a [discrete random variable](random-variables.llms.md#def-discrete-rv) with infinitely many possible values, such as the number of trials before the first success, where the sum has infinitely many terms;
> - a [continuous random variable](random-variables.llms.md#def-continuous-rv), where every single value has probability $0$. There the [density](random-variables.llms.md#def-pdf) takes the place of the relative frequencies. An [integral](https://morrison-lab.github.io/mds/calculus-integration.html#def-riemann-integral) takes the place of the sum: ${\mathbb{E}\mathopen{}\left[X\right]\mathclose{}} = \int x \cdot\mathbb{p}(X = x)\,dx$.
>
> So the [expectation](#def-expectation) is the population mean of a population that may be infinite, described by its [distribution](random-variables.llms.md#def-distribution) rather than by a list of its units.

> **NOTE:**
>
> **Example 7 (Population means of finer and finer grids approach the expectation of a uniform variable)**
>
> For a whole number $n \ge 1$, take the [finite](https://morrison-lab.github.io/mcs/chapters/cardinality.html#def-finite-set) population of $n$ evenly spaced values $\frac{1}{n}, \frac{2}{n}, \ldots, \frac{n}{n}$ in the [interval](https://morrison-lab.github.io/mcs/chapters/subsets.html#def-interval) $(0, 1]$. By [Proposition 2](#prp-population-mean-expectation), the [expectation](#def-expectation) of one value [chosen at random](probability-basics.llms.md#def-random-choice) is the [population mean](#def-expectation):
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
> No finite population has every number in $[0, 1]$ as a unit. Even so, a [random variable](random-variables.llms.md#def-random-variable) $X$ [uniformly distributed](random-variables.llms.md#def-uniform) on $[0, 1]$ has [density](random-variables.llms.md#def-pdf) $\mathbb{p}(X = x) = 1$ there, and [Corollary 2](#cor-expectation-continuous) gives
>
> $$\begin{aligned}
> {\mathbb{E}\mathopen{}\left[X\right]\mathclose{}}
> &= \int_0^1 x \cdot 1 \,dx
> && \text{(expectation from a density)}
> \\&= \frac{1}{2}
> && \text{(integrate)}
> \end{aligned}
> \tag{16}$$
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
> A value with a larger [probability](probability-basics.llms.md#def-probability) counts for more in the [expectation](#def-expectation). The expectation is the balance point of the possible values: the point where a ruler would balance if each value $x$ carried a weight [proportional](https://morrison-lab.github.io/mds/algebra-sums.html#def-proportional) to $\mathbb{P}(X=x)$.

> **NOTE:**
>
> **Example 8 (The standard Cauchy distribution has no expectation)**
>
> Let $X$ have the standard Cauchy [distribution](random-variables.llms.md#def-distribution), with [density](random-variables.llms.md#def-pdf) $\mathbb{p}(X=x) = \frac{1}{\pi(1 + x^2)}$ for every [real](https://morrison-lab.github.io/mcs/chapters/sets.html#def-real-numbers) $x$. For $x \ge 0$, $\frac{1}{2\pi}\log(1 + x^2)$ is an [antiderivative](https://morrison-lab.github.io/mds/calculus-integration.html#def-antiderivative) of $\mathopen{}\left|x\right|\mathclose{} \cdot\frac{1}{\pi(1 + x^2)} = \frac{x}{\pi(1 + x^2)}$, and for $x \le 0$, $-\frac{1}{2\pi}\log(1 + x^2)$ is an antiderivative of $\mathopen{}\left|x\right|\mathclose{} \cdot\frac{1}{\pi(1 + x^2)} = \frac{-x}{\pi(1 + x^2)}$. So, integrating over each half-line:
>
> $$\begin{aligned}
> &\int_{0}^{\infty} \mathopen{}\left|x\right|\mathclose{} \cdot\frac{1}{\pi(1 + x^2)}\,dx \\
> &= \lim_{b \to \infty} \mathopen{}\left[\frac{1}{2\pi}\log(1 + x^2)\right]\mathclose{}_{0}^{b}
> && \text{(antiderivative on } [0, \infty) \text{)} \\
> &= \lim_{b \to \infty} \frac{1}{2\pi}\log(1 + b^2)
> && \text{(evaluate at the bounds; } \log 1 = 0 \text{)} \\
> &= \infty
> && \text{(} \log(1 + b^2) \to \infty \text{ as } b \to \infty \text{)}
> \end{aligned}
> \tag{17}$$
>
> $$\begin{aligned}
> &\int_{-\infty}^{0} \mathopen{}\left|x\right|\mathclose{} \cdot\frac{1}{\pi(1 + x^2)}\,dx \\
> &= \lim_{a \to -\infty} \mathopen{}\left[-\frac{1}{2\pi}\log(1 + x^2)\right]\mathclose{}_{a}^{0}
> && \text{(antiderivative on } (-\infty, 0] \text{)} \\
> &= \lim_{a \to -\infty} \frac{1}{2\pi}\log(1 + a^2)
> && \text{(evaluate at the bounds; } \log 1 = 0 \text{)} \\
> &= \infty
> && \text{(} \log(1 + a^2) \to \infty \text{ as } a \to -\infty \text{)}
> \end{aligned}
> \tag{18}$$
>
> Both halves are infinite, so $\int_{-\infty}^{\infty} \mathopen{}\left|x\right|\mathclose{} \cdot\frac{1}{\pi(1 + x^2)}\,dx$ is infinite, and by [Theorem 1](#thm-expectation-density), $X$ has no [expectation](#def-expectation).

> **NOTE:**
>
> **Theorem 2 (Expectation of the Bernoulli distribution)**
>
> Let $X$ have the [Bernoulli distribution](random-variables.llms.md#def-bernoulli) $\operatorname{Ber}(\pi)$, so that $\mathbb{P}(X = 1) = \pi$ and $\mathbb{P}(X = 0) = 1 - \pi$. The [expectation of](#def-expectation) $X$ is $\pi$:
>
> $${\mathbb{E}\mathopen{}\left[X\right]\mathclose{}} = \pi \tag{19}$$

> **NOTE:**
>
> *Proof*. $$\begin{aligned}
> {\mathbb{E}\mathopen{}\left[X\right]\mathclose{}}
> &= \sum_{x\in \mathcal{R}(X)} x \cdot\mathbb{P}(X=x) && \text{(expectation from a PMF)}
> \\&= \sum_{x\in {\mathopen{}\left\{0,1\right\}\mathclose{}}} x \cdot\mathbb{P}(X=x) && \text{(range of } X \text{)}
> \\&= \mathopen{}\left(0 \cdot\mathbb{P}(X=0)\right)\mathclose{} + \mathopen{}\left(1 \cdot\mathbb{P}(X=1)\right)\mathclose{} && \text{(expand the sum)}
> \\&= \mathopen{}\left(0 \cdot(1-\pi)\right)\mathclose{} + \mathopen{}\left(1 \cdot\pi\right)\mathclose{} && \text{(Bernoulli PMF)}
> \\&= 0 + \pi&& \text{(multiplication by 0 and 1)}
> \\&= \pi&& \text{(addition of 0)}
> \end{aligned}
> \tag{20}$$

> **NOTE:**
>
> *Remark 3* (The name “expected value” is misleading). The [expected value](#def-expectation) ${\mathbb{E}\mathopen{}\left[X\right]\mathclose{}}$ is a [probability-weighted average](#rem-expectation-weighted-average) of the possible values of $X$. It need not be one of those values, and it is not the value we should expect to observe. As [Example 3](#exm-expectation-die) shows, a fair die roll has [expectation](#def-expectation) $3.5$, which no roll can show. A [Bernoulli](random-variables.llms.md#def-bernoulli) variable $X \sim \operatorname{Ber}(\pi)$ takes only the values $0$ and $1$. By [Theorem 2](#thm-bernoulli-mean), its expectation is $\pi$, which is neither $0$ nor $1$ whenever $\pi\in (0, 1)$.

> **NOTE:**
>
> **Definition 2 (Expectation of a random matrix)**
>
> For a [random matrix](random-vectors.llms.md#def-random-matrix) $\mathbf{A}$ of size $m \times n$ with $(i,j)$-th entry $A_{ij}$, the **[expectation](#def-expectation)** $\mathbb{E}\mathbf{A}$ is the $m \times n$ [matrix](https://morrison-lab.github.io/lads/linear-algebra-matrices.html#def-matrix) whose $(i,j)$-th entry is ${\mathbb{E}\mathopen{}\left[A_{ij}\right]\mathclose{}}$:
>
> $$\mathbb{E}\mathbf{A} \stackrel{\text{def}}{=}\begin{pmatrix}
>   {\mathbb{E}\mathopen{}\left[A_{11}\right]\mathclose{}} & {\mathbb{E}\mathopen{}\left[A_{12}\right]\mathclose{}} & \cdots & {\mathbb{E}\mathopen{}\left[A_{1n}\right]\mathclose{}} \\
>   {\mathbb{E}\mathopen{}\left[A_{21}\right]\mathclose{}} & {\mathbb{E}\mathopen{}\left[A_{22}\right]\mathclose{}} & \cdots & {\mathbb{E}\mathopen{}\left[A_{2n}\right]\mathclose{}} \\
>   \vdots     & \vdots     & \ddots & \vdots     \\
>   {\mathbb{E}\mathopen{}\left[A_{m1}\right]\mathclose{}} & {\mathbb{E}\mathopen{}\left[A_{m2}\right]\mathclose{}} & \cdots & {\mathbb{E}\mathopen{}\left[A_{mn}\right]\mathclose{}}
> \end{pmatrix}$$

> **NOTE:**
>
> *Remark*. In other words, [expectation](#def-expectation) is applied to each entry of a [random matrix](random-vectors.llms.md#def-random-matrix).

> **NOTE:**
>
> **Example 9 (Expectation of a random vector of coin flips)** For the two fair coin flips in [the independence page’s example](independence.llms.md#exm-indpt), the [random vector](random-vectors.llms.md#def-random-vector) $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{X}}\vphantom{X}}= {(X_1, X_2)}^{\top}$ is a $2 \times 1$ [random matrix](random-vectors.llms.md#def-random-matrix), and:
>
> $$\mathbb{E}\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{X}}\vphantom{X}}= \begin{pmatrix}{\mathbb{E}\mathopen{}\left[X_1\right]\mathclose{}} \\ {\mathbb{E}\mathopen{}\left[X_2\right]\mathclose{}}\end{pmatrix} = \begin{pmatrix}1/2 \\ 1/2\end{pmatrix}$$
>
> since each $X_i$ is [Bernoulli](random-variables.llms.md#def-bernoulli) with $\pi= 1/2$ ([Theorem 2](#thm-bernoulli-mean)).

# 2 The law of the unconscious statistician

> **NOTE:**
>
> **Theorem 3 (Law of the Unconscious Statistician (LOTUS))**
>
> The [expectation of](#def-expectation) a [function](https://morrison-lab.github.io/mcs/chapters/functions.html#def-function) $g$ of a [random variable](random-variables.llms.md#def-random-variable) $X$ is the total of $g(x)$ over the values $x$ of $X$, each weighted by the [probability](probability-basics.llms.md#def-probability) $\mathbb{P}(X=x)$ or the [density](random-variables.llms.md#def-pdf) $\mathbb{p}(X=x)$.
>
> **[Discrete](random-variables.llms.md#def-discrete-rv) case.** For any function $g$ of a *discrete* random variable $X$ [\[6\]](#ref-wikipedia_law_of_the_unconscious_statistician):
>
> $${\mathbb{E}\mathopen{}\left[g(X)\right]\mathclose{}} = \sum_{x \in \mathcal{R}(X)} g(x) \cdot\mathbb{P}(X=x) \tag{21}$$
>
> **[Continuous](random-variables.llms.md#def-continuous-rv) case.** For any function $g$ of a *continuous* random variable $X$:
>
> $${\mathbb{E}\mathopen{}\left[g(X)\right]\mathclose{}} = \int_{x \in \mathcal{R}(X)} g(x) \cdot\mathbb{p}(X=x)\, dx \tag{22}$$

> **NOTE:**
>
> *Proof*. We prove the case of a [discrete random variable](random-variables.llms.md#def-discrete-rv) first. Let $Y = g(X)$. For each $y \in \mathcal{R}(Y)$, the [event](probability-basics.llms.md#def-event) $\{Y = y\}$ is the [disjoint](https://morrison-lab.github.io/mcs/chapters/set-operations.html#def-disjoint-sets) [union](https://morrison-lab.github.io/mcs/chapters/set-operations.html#def-union) of the events $\{X = x\}$ over the values $x$ with $g(x) = y$, and each $x \in \mathcal{R}(X)$ belongs to exactly one such group.
>
> $$\begin{aligned}
> {\mathbb{E}\mathopen{}\left[g(X)\right]\mathclose{}}
> &= {\mathbb{E}\mathopen{}\left[Y\right]\mathclose{}} && \text{(substitution } Y = g(X) \text{)}
> \\&= \sum_{y \in \mathcal{R}(Y)} y \cdot\mathbb{P}(Y=y) && \text{(expectation from a PMF)}
> \\&= \sum_{y \in \mathcal{R}(Y)} y \cdot\sum_{\substack{x \in \mathcal{R}(X) \\ g(x) = y}} \mathbb{P}(X=x) && \text{(countable additivity)}
> \\&= \sum_{y \in \mathcal{R}(Y)} \sum_{\substack{x \in \mathcal{R}(X) \\ g(x) = y}} y \cdot\mathbb{P}(X=x) && \text{(move } y \text{ inside)}
> \\&= \sum_{y \in \mathcal{R}(Y)} \sum_{\substack{x \in \mathcal{R}(X) \\ g(x) = y}} g(x) \cdot\mathbb{P}(X=x) && \text{(} y = g(x) \text{ in each term)}
> \\&= \sum_{x \in \mathcal{R}(X)} g(x) \cdot\mathbb{P}(X=x) && \text{(groups partition } \mathcal{R}(X) \text{)}
> \end{aligned}
> \tag{23}$$
>
> The third equality uses [countable additivity](https://morrison-lab.github.io/mds/measures-additivity.html#def-countable-additivity) over the disjoint events $\{X = x\}$.
>
> The last equality regroups a possibly [infinite sum](https://morrison-lab.github.io/mds/algebra-polynomials.html#def-infinite-sum), which is valid because ${\mathbb{E}\mathopen{}\left[g(X)\right]\mathclose{}}$ is defined only when the [sum](https://morrison-lab.github.io/mds/algebra-sums.html#def-summation) [converges absolutely](https://morrison-lab.github.io/mds/measures-integrals.html#def-absolutely-integrable).
>
> We prove the case of a [continuous random variable](random-variables.llms.md#def-continuous-rv) $X$ and a [function](https://morrison-lab.github.io/mcs/chapters/functions.html#def-function) $g$ that is [strictly](https://morrison-lab.github.io/mds/algebra-basics.html#def-strict-inequality) increasing and continuously [differentiable on](https://morrison-lab.github.io/mds/calculus-derivatives.html#def-differentiable) $\mathcal{R}(X)$, with [inverse function](https://morrison-lab.github.io/mcs/chapters/functions.html#def-inverse-function) $h = {\mathopen{}\left(g\right)\mathclose{}}^{-1}$. Let $Y = g(X)$. Because $g$ is strictly increasing, $\{Y \le y\} = \{X \le h(y)\}$, so the [CDF](cumulative-distributions.llms.md#def-cdf) of $Y$ is $\Pr(Y \le y) = \Pr(X \le h(y))$. Differentiating with the chain rule gives the [density](random-variables.llms.md#def-pdf) of $Y$: $\mathbb{p}(Y=y) = \mathbb{p}(X=h(y)) \cdot h'(y)$. The calculation substitutes $y = g(x)$, so that $h(y) = x$ and $h'(y)\,dy = dx$.
>
> $$\begin{aligned}
> {\mathbb{E}\mathopen{}\left[g(X)\right]\mathclose{}}
> &= {\mathbb{E}\mathopen{}\left[Y\right]\mathclose{}} && \text{(substitution } Y = g(X) \text{)}
> \\&= \int y \cdot\mathbb{p}(Y=y)\,dy && \text{(expectation from a density)}
> \\&= \int y \cdot\mathbb{p}(X=h(y)) \cdot h'(y)\,dy && \text{(density of } Y \text{)}
> \\&= \int g(x) \cdot\mathbb{p}(X=x)\,dx && \text{(substitute } y = g(x) \text{)}
> \end{aligned}
> \tag{24}$$
>
> Each [integral](https://morrison-lab.github.io/mds/calculus-integration.html#def-riemann-integral) runs over the [range of](random-variables.llms.md#def-range) its variable, and $g$ carries $\mathcal{R}(X)$ onto $\mathcal{R}(Y)$. For a strictly decreasing $g$, the same calculation holds with $\Pr(Y \le y) = \Pr(X \ge h(y))$ and $\mathopen{}\left|h'(y)\right|\mathclose{}$ in place of $h'(y)$.

> **NOTE:**
>
> *Remark*. LOTUS says that to compute ${\mathbb{E}\mathopen{}\left[g(X)\right]\mathclose{}}$, we do not need to first find the [distribution](random-variables.llms.md#def-distribution) of $g(X)$; we can compute the [expectation](#def-expectation) directly using the distribution of $X$. The [proof](https://morrison-lab.github.io/mcs/chapters/direct-proof.html#def-proof) for a [continuous random variable](random-variables.llms.md#def-continuous-rv) follows the same plan, weighted by its [density](random-variables.llms.md#def-pdf). The proof above covers a [strictly](https://morrison-lab.github.io/mds/algebra-basics.html#def-strict-inequality) monotone, continuously [differentiable](https://morrison-lab.github.io/mds/calculus-derivatives.html#def-differentiable) $g$; a fully general proof needs the change-of-variables [theorem](https://morrison-lab.github.io/mcs/chapters/direct-proof.html#def-theorem) for [integrals](https://morrison-lab.github.io/mds/measures-integrals.html#def-integral) against a pushforward [measure](https://morrison-lab.github.io/mds/measures-measure-spaces.html#def-measure) — approximating $g$ by simple [functions](https://morrison-lab.github.io/mcs/chapters/functions.html#def-function) and passing to the [limit](https://morrison-lab.github.io/mds/calculus-derivatives.html#def-limit) — which is beyond this page’s scope [\[5\]](#ref-billingsley1995probability), [\[7\]](#ref-gut2013), [\[8\]](#ref-CaseBerg01), [\[9\]](#ref-wp:lotus).

> **NOTE:**
>
> **Example 10 (Expected value of** $X^2$ for a Bernoulli variable) Let $X \sim \operatorname{Ber}(\pi)$. By LOTUS ([Theorem 3](#thm-lotus), [discrete](random-variables.llms.md#def-discrete-rv) case):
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
> **Example 11 (Expected value of** $X^2$ for a Uniform(0,1) variable)
>
> Let $X \sim \text{Uniform}(0,1)$ ([uniform distribution](random-variables.llms.md#def-uniform)), so $\mathbb{p}(X=x) = 1$ for $x \in [0,1]$. By LOTUS ([Theorem 3](#thm-lotus), [continuous](random-variables.llms.md#def-continuous-rv) case):
>
> $$\begin{aligned}
> {\mathbb{E}\mathopen{}\left[X^2\right]\mathclose{}}
> &= \int_0^1 x^2 \cdot\mathbb{p}(X=x)\,dx
> && \text{(LOTUS, continuous case)}
> \\&= \int_0^1 x^2 \cdot 1\,dx
> && \text{(}\mathbb{p}(X=x) = 1\text{ on } [0,1]\text{)}
> \\&= \mathopen{}\left[\frac{x^3}{3}\right]\mathclose{}_0^1
> && \text{(antiderivative of } x^2\text{)}
> \\&= \frac{1}{3}
> && \text{(evaluate at the bounds)}
> \end{aligned}
> \tag{25}$$

> **NOTE:**
>
> **Exercise 3 (Expected value of a density)** Let $X$ be a [continuous random variable](random-variables.llms.md#def-continuous-rv) with [density](random-variables.llms.md#def-pdf) $\mathbb{p}(X=x)$. The density evaluated at $X$ is itself a [random variable](random-variables.llms.md#def-random-variable), $\mathbb{p}(X=X)$.
>
> Use [Theorem 3](#thm-lotus) to write ${\mathbb{E}\mathopen{}\left[\mathbb{p}(X=X)\right]\mathclose{}}$ as an [integral](https://morrison-lab.github.io/mds/calculus-integration.html#def-riemann-integral) of the density.

> **NOTE:**
>
> *Solution 3*.
>
> Apply [Theorem 3](#thm-lotus) to a [continuous random variable](random-variables.llms.md#def-continuous-rv), with $g(x) = \mathbb{p}(X=x)$:
>
> $$\begin{aligned}
> &{\mathbb{E}\mathopen{}\left[\mathbb{p}(X=X)\right]\mathclose{}} \\
> &= \int_{x \in \mathcal{R}(X)} \mathbb{p}(X=x) \cdot\mathbb{p}(X=x)\,dx
> && \text{(LOTUS)}
> \\&= \int_{x \in \mathcal{R}(X)} \mathopen{}\left[\mathbb{p}(X=x)\right]\mathclose{}^2\,dx.
> && \text{(combine the two factors)}
> \end{aligned}
> \tag{26}$$
>
> The [expectation](#def-expectation) of the [density](random-variables.llms.md#def-pdf) is the [integral](https://morrison-lab.github.io/mds/calculus-integration.html#def-riemann-integral) of the squared density. It is large when the density is concentrated, because then $X$ lands more often where the density is high.

> **NOTE:**
>
> **Exercise 4 (Expected value of a uniform density)**
>
> By [Solution 3](#sol-expected-density), the [expectation of](#def-expectation) the [density](random-variables.llms.md#def-pdf) of a [continuous random variable](random-variables.llms.md#def-continuous-rv) $X$ is $\int_{x \in \mathcal{R}(X)} \mathopen{}\left[\mathbb{p}(X=x)\right]\mathclose{}^2\,dx$.
>
> Evaluate ${\mathbb{E}\mathopen{}\left[\mathbb{p}(X=X)\right]\mathclose{}}$ when $X \sim \text{Uniform}(a, b)$ ([uniform distribution](random-variables.llms.md#def-uniform)).

> **NOTE:**
>
> *Solution 4*.
>
> The [density](random-variables.llms.md#def-pdf) is $\mathbb{p}(X=x) = \tfrac{1}{b-a}$ on $[a, b]$ and $0$ elsewhere, so the [integral](https://morrison-lab.github.io/mds/calculus-integration.html#def-riemann-integral) of the squared density runs over $[a, b]$. The [integrand](https://morrison-lab.github.io/mds/calculus-integration.html#def-integrand) does not depend on $x$ there, so the integral is the integrand times the length $b-a$:
>
> $$\begin{aligned}
> {\mathbb{E}\mathopen{}\left[\mathbb{p}(X=X)\right]\mathclose{}}
> &= \int_a^b \mathopen{}\left(\frac{1}{b-a}\right)\mathclose{}^2\,dx
> && \text{(integral of the squared density)}
> \\&= \frac{1}{(b-a)^2} \cdot(b-a)
> && \text{(constant integrand)}
> \\&= \frac{1}{b-a}.
> && \text{(cancel one factor of } b-a \text{)}
> \end{aligned}
> \tag{27}$$
>
> The density takes the single value $\tfrac{1}{b-a}$ on $[a, b]$, so its [expectation](#def-expectation) is that same value.

> **NOTE:**
>
> **Exercise 5 (Expected value of a normal density)**
>
> By [Solution 3](#sol-expected-density), the [expectation of](#def-expectation) the [density](random-variables.llms.md#def-pdf) of a [continuous random variable](random-variables.llms.md#def-continuous-rv) $X$ is $\int_{x \in \mathcal{R}(X)} \mathopen{}\left[\mathbb{p}(X=x)\right]\mathclose{}^2\,dx$.
>
> Evaluate ${\mathbb{E}\mathopen{}\left[\mathbb{p}(X=X)\right]\mathclose{}}$ when $X \sim {\operatorname{N}\mathopen{}\left(\mu, \sigma^2\right)\mathclose{}}$ ([normal distribution](random-variables.llms.md#def-normal)), using the [integral](https://morrison-lab.github.io/mds/calculus-integration.html#def-riemann-integral) $\int_{-\infty}^{\infty} {\operatorname{exp}\mathopen{}\left\{-u^2\right\}\mathclose{}}\,du = \sqrt{\pi}$.

> **NOTE:**
>
> *Solution 5*.
>
> The [density](random-variables.llms.md#def-pdf) is $\mathbb{p}(X=x) = \frac{1}{\sqrt{2\pi\sigma^2}}{\operatorname{exp}\mathopen{}\left\{-\frac{(x-\mu)^2}{2\sigma^2}\right\}\mathclose{}}$. The calculation substitutes $u = (x-\mu)/\sigma$, so that $dx = \sigma\,du$:
>
> $$\begin{aligned}
> &{\mathbb{E}\mathopen{}\left[\mathbb{p}(X=X)\right]\mathclose{}} \\
> &= \int_{-\infty}^{\infty} \frac{1}{2\pi\sigma^2}{\operatorname{exp}\mathopen{}\left\{-\frac{(x-\mu)^2}{\sigma^2}\right\}\mathclose{}}\,dx
> && \text{(integral of the squared density)}
> \\&= \frac{1}{2\pi\sigma^2} \int_{-\infty}^{\infty} {\operatorname{exp}\mathopen{}\left\{-u^2\right\}\mathclose{}}\,\sigma\,du
> && \text{(substitute } u \text{)}
> \\&= \frac{\sigma\sqrt{\pi}}{2\pi\sigma^2}
> && \text{(the given integral)}
> \\&= \frac{1}{2\sigma\sqrt{\pi}}.
> && \text{(simplify)}
> \end{aligned}
> \tag{28}$$
>
> A larger [standard deviation](variance-covariance.llms.md#def-sd) $\sigma$ spreads the density out and lowers its [expected value](#def-expectation).

# 3 Linearity of expectation

> **NOTE:**
>
> **Theorem 4 (Linearity of expectation)**
>
> For [random variables](random-variables.llms.md#def-random-variable) $X$ and $Y$ with defined [expectations](#def-expectation), and [constants](https://morrison-lab.github.io/mcs/chapters/functions.html#def-constant) $a$, $b$, and $c$, the [expectation of](#def-expectation) $aX + bY + c$ is $a$ times the expectation of $X$, plus $b$ times the expectation of $Y$, plus $c$:
>
> $${\mathbb{E}\mathopen{}\left[aX + bY + c\right]\mathclose{}} = a{\mathbb{E}\mathopen{}\left[X\right]\mathclose{}} + b{\mathbb{E}\mathopen{}\left[Y\right]\mathclose{}} + c \tag{29}$$

> **NOTE:**
>
> *Proof*. We prove the [discrete](random-variables.llms.md#def-discrete-rv) case, applying [Theorem 3](#thm-lotus) to the [pair](https://morrison-lab.github.io/mcs/chapters/cartesian-products.html#def-ordered-pair) $(X, Y)$, which is a single discrete random object with values $(x, y)$, and $g(x, y) = ax + by + c$:
>
> $$\begin{aligned}
> &{\mathbb{E}\mathopen{}\left[aX + bY + c\right]\mathclose{}} \\
> &= \sum_{x \in \mathcal{R}(X)}\sum_{y \in \mathcal{R}(Y)} (ax + by + c) \cdot\mathbb{P}(X=x, Y=y)
> && \text{(LOTUS)}\\
> &= a\sum_{x \in \mathcal{R}(X)}\sum_{y \in \mathcal{R}(Y)} x \cdot\mathbb{P}(X=x, Y=y)
> && \text{(factor out } a \text{)}\\
> &\quad + b\sum_{x \in \mathcal{R}(X)}\sum_{y \in \mathcal{R}(Y)} y \cdot\mathbb{P}(X=x, Y=y)
> && \text{(factor out } b \text{)}\\
> &\quad + c\sum_{x \in \mathcal{R}(X)}\sum_{y \in \mathcal{R}(Y)} \mathbb{P}(X=x, Y=y)
> && \text{(factor out } c \text{)}\\
> &= a\sum_{x \in \mathcal{R}(X)}\sum_{y \in \mathcal{R}(Y)} x \cdot\mathbb{P}(X=x, Y=y)\\
> &\quad + b\sum_{y \in \mathcal{R}(Y)}\sum_{x \in \mathcal{R}(X)} y \cdot\mathbb{P}(X=x, Y=y)
> && \text{(exchange the sums)}\\
> &\quad + c\sum_{x \in \mathcal{R}(X)}\sum_{y \in \mathcal{R}(Y)} \mathbb{P}(X=x, Y=y)\\
> &= a\sum_{x \in \mathcal{R}(X)} x \sum_{y \in \mathcal{R}(Y)} \mathbb{P}(X=x, Y=y)
> && \text{(factor out } x \text{)}\\
> &\quad + b\sum_{y \in \mathcal{R}(Y)} y \sum_{x \in \mathcal{R}(X)} \mathbb{P}(X=x, Y=y)
> && \text{(factor out } y \text{)}\\
> &\quad + c \cdot 1
> && \text{(total probability is 1)}\\
> &= a\sum_{x \in \mathcal{R}(X)} x \cdot\mathbb{P}(X=x)
> && \text{(countable additivity)}\\
> &\quad + b\sum_{y \in \mathcal{R}(Y)} y \cdot\mathbb{P}(Y=y) + c\\
> &= a{\mathbb{E}\mathopen{}\left[X\right]\mathclose{}} + b{\mathbb{E}\mathopen{}\left[Y\right]\mathclose{}} + c
> && \text{(expected values)}
> \end{aligned}
> \tag{30}$$
>
> Splitting and exchanging the [sums](https://morrison-lab.github.io/mds/algebra-sums.html#def-summation) is valid because the sums [converge absolutely](https://morrison-lab.github.io/mds/measures-integrals.html#def-absolutely-integrable), since $\mathopen{}\left|ax + by + c\right|\mathclose{} \le \mathopen{}\left|a\right|\mathclose{}\mathopen{}\left|x\right|\mathclose{} + \mathopen{}\left|b\right|\mathclose{}\mathopen{}\left|y\right|\mathclose{} + \mathopen{}\left|c\right|\mathclose{}$ and ${\mathbb{E}\mathopen{}\left[X\right]\mathclose{}}$ and ${\mathbb{E}\mathopen{}\left[Y\right]\mathclose{}}$ are defined.
>
> Beyond the discrete case, this [proof](https://morrison-lab.github.io/mcs/chapters/direct-proof.html#def-proof) does not carry over by replacing sums with [integrals](https://morrison-lab.github.io/mds/measures-integrals.html#def-integral). That replacement would need a [joint density](joint-conditional.llms.md#def-joint-pdf) for $(X, Y)$, and some pairs have none: if $X$ is [continuous](random-variables.llms.md#def-continuous-rv), the pair $(X, X)$ has no joint density. In general, [expectation](#def-expectation) is an integral against the [probability measure](https://morrison-lab.github.io/mds/measures-measure-spaces.html#def-probability-measure), and the [theorem](https://morrison-lab.github.io/mcs/chapters/direct-proof.html#def-theorem) is the linearity of that (Lebesgue) integral [\[5\]](#ref-billingsley1995probability), which is beyond these notes’ scope.

> **NOTE:**
>
> **Example 12 (Expected total of two dice)**
>
> Let $X$ and $Y$ be the numbers that two rolls of a six-sided die show. Each has [expectation](#def-expectation)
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
> This calculation does not need the rolls to be [independent](independence.llms.md#def-indpt).

> **NOTE:**
>
> **Corollary 3 (Expectation of a linear function of one random variable)**
>
> For a [random variable](random-variables.llms.md#def-random-variable) $X$ with a defined [expectation](#def-expectation), and [constants](https://morrison-lab.github.io/mcs/chapters/functions.html#def-constant) $a$ and $c$, the [expectation of](#def-expectation) $aX + c$ is $a$ times the expectation of $X$, plus $c$:
>
> $${\mathbb{E}\mathopen{}\left[aX + c\right]\mathclose{}} = a{\mathbb{E}\mathopen{}\left[X\right]\mathclose{}} + c \tag{31}$$

> **NOTE:**
>
> *Proof*. For [discrete](random-variables.llms.md#def-discrete-rv) $X$, this [identity](https://morrison-lab.github.io/mds/algebra-basics.html#def-identity) is [Theorem 4](#thm-linearity-expectation) with $b = 0$. For [continuous](random-variables.llms.md#def-continuous-rv) $X$ with [density](random-variables.llms.md#def-pdf) $\mathbb{p}(X=x)$, apply [Theorem 3](#thm-lotus) with $g(x) = ax + c$:
>
> $$\begin{aligned}
> &{\mathbb{E}\mathopen{}\left[aX + c\right]\mathclose{}} \\
> &= \int_{x \in \mathcal{R}(X)} (ax + c) \cdot\mathbb{p}(X=x)\,dx
> && \text{(LOTUS, continuous case)} \\
> &= a\int_{x \in \mathcal{R}(X)} x \cdot\mathbb{p}(X=x)\,dx
> && \text{(linearity of the integral)} \\
> &\quad + c\int_{x \in \mathcal{R}(X)} \mathbb{p}(X=x)\,dx \\
> &= a{\mathbb{E}\mathopen{}\left[X\right]\mathclose{}} + c\int_{x \in \mathcal{R}(X)} \mathbb{p}(X=x)\,dx
> && \text{(expectation from a density)} \\
> &= a{\mathbb{E}\mathopen{}\left[X\right]\mathclose{}} + c \cdot 1
> && \text{(a density integrates to 1)} \\
> &= a{\mathbb{E}\mathopen{}\left[X\right]\mathclose{}} + c
> && \text{(simplify)}
> \end{aligned}
> \tag{32}$$
>
> Splitting the [integral](https://morrison-lab.github.io/mds/measures-integrals.html#def-integral) is valid because both pieces [converge absolutely](https://morrison-lab.github.io/mds/measures-integrals.html#def-absolutely-integrable): the first because ${\mathbb{E}\mathopen{}\left[X\right]\mathclose{}}$ is defined, and the second because its [integrand](https://morrison-lab.github.io/mds/calculus-integration.html#def-integrand) is a non-negative density.

> **NOTE:**
>
> **Example 13 (Expectation of a rescaled uniform variable)**
>
> Let $X \sim \text{Uniform}(0,1)$. Then:
>
> $$\begin{aligned}
> {\mathbb{E}\mathopen{}\left[X\right]\mathclose{}} &= \int_0^1 x\,dx \\
> &= \tfrac{1}{2}
> \end{aligned}
> \tag{33}$$
>
> By [Corollary 3](#cor-linearity-affine) with $a = 2$ and $c = 1$:
>
> $$\begin{aligned}
> {\mathbb{E}\mathopen{}\left[2X + 1\right]\mathclose{}}
> &= 2{\mathbb{E}\mathopen{}\left[X\right]\mathclose{}} + 1
> && \text{(expectation of a linear function)} \\
> &= 2 \cdot\tfrac{1}{2} + 1
> && \text{(substitute } {\mathbb{E}\mathopen{}\left[X\right]\mathclose{}} = \tfrac{1}{2} \text{)} \\
> &= 2
> && \text{(evaluate)}
> \end{aligned}
> \tag{34}$$

> **NOTE:**
>
> **Lemma 1 (Linearity of expectation for finite sums)**
>
> For [random variables](random-variables.llms.md#def-random-variable) $X_1, \ldots, X_n$ with defined [expectations](expectation.llms.md#def-expectation), and [constants](https://morrison-lab.github.io/mcs/chapters/functions.html#def-constant) $a_1, \ldots, a_n$, the [expectation of](#def-expectation) the [sum](https://morrison-lab.github.io/mds/algebra-sums.html#def-summation) of the terms $a_i X_i$ is the sum of their expectations $a_i {\mathbb{E}\mathopen{}\left[X_i\right]\mathclose{}}$:
>
> $${\mathbb{E}\mathopen{}\left[\sum_{i=1}^na_i X_i\right]\mathclose{}} = \sum_{i=1}^na_i {\mathbb{E}\mathopen{}\left[X_i\right]\mathclose{}} \tag{35}$$

> **NOTE:**
>
> *Proof*. Prove this by [induction](https://morrison-lab.github.io/mcs/chapters/induction.html#def-proof-by-induction) on $n$, applying [linearity of expectation](expectation.llms.md#thm-linearity-expectation) for two variables each time.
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
> && \text{(linearity of expectation)} \\
> &= a_1 {\mathbb{E}\mathopen{}\left[X_1\right]\mathclose{}} + 0
> && \text{(} 0 \cdot v = 0 \text{)} \\
> &= a_1 {\mathbb{E}\mathopen{}\left[X_1\right]\mathclose{}}
> && \text{(} v + 0 = v \text{)}
> \end{aligned}
> \tag{36}$$
>
> For the inductive step, assume the [lemma](https://morrison-lab.github.io/mcs/chapters/direct-proof.html#def-lemma) holds for $n - 1$ variables, and let $W \stackrel{\text{def}}{=}\sum_{i=1}^{n-1} a_i X_i$:
>
> $$\begin{aligned}
> &{\mathbb{E}\mathopen{}\left[\sum_{i=1}^na_i X_i\right]\mathclose{}} \\
> &= {\mathbb{E}\mathopen{}\left[W + a_n X_n\right]\mathclose{}}
> && \text{(split off the last term)} \\
> &= {\mathbb{E}\mathopen{}\left[1 \cdot W + a_n X_n\right]\mathclose{}}
> && \text{(} 1 \cdot W = W \text{)} \\
> &= {\mathbb{E}\mathopen{}\left[1 \cdot W + a_n X_n + 0\right]\mathclose{}}
> && \text{(} v + 0 = v \text{)} \\
> &= 1 \cdot{\mathbb{E}\mathopen{}\left[W\right]\mathclose{}} + a_n {\mathbb{E}\mathopen{}\left[X_n\right]\mathclose{}} + 0
> && \text{(linearity of expectation)} \\
> &= {\mathbb{E}\mathopen{}\left[W\right]\mathclose{}} + a_n {\mathbb{E}\mathopen{}\left[X_n\right]\mathclose{}} + 0
> && \text{(} 1 \cdot v = v \text{)} \\
> &= {\mathbb{E}\mathopen{}\left[W\right]\mathclose{}} + a_n {\mathbb{E}\mathopen{}\left[X_n\right]\mathclose{}}
> && \text{(} v + 0 = v \text{)} \\
> &= \sum_{i=1}^{n-1} a_i {\mathbb{E}\mathopen{}\left[X_i\right]\mathclose{}} + a_n {\mathbb{E}\mathopen{}\left[X_n\right]\mathclose{}}
> && \text{(inductive hypothesis)} \\
> &= \sum_{i=1}^na_i {\mathbb{E}\mathopen{}\left[X_i\right]\mathclose{}}
> && \text{(include the last term)}
> \end{aligned}
> \tag{37}$$

> **NOTE:**
>
> **Example 14 (Expected total of five dice)**
>
> Let $X_1, \ldots, X_5$ be the numbers that five rolls of a fair die show. Each roll has [expectation](expectation.llms.md#def-expectation) ${\mathbb{E}\mathopen{}\left[X_i\right]\mathclose{}} = 3.5$. Applying [Lemma 1](#lem-linearity-finite-sum) with every $a_i = 1$ gives the [expected](#def-expectation) total:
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
> **Exercise 6 (Why the sample mean is a random variable)** Let $X_1, \ldots, X_n$ be [independent](independence.llms.md#def-indpt) draws from the same [distribution](random-variables.llms.md#def-distribution), each with [population mean](#def-expectation) $\mu$ and variance $\sigma^2$, and let $\bar X = \frac{1}{n}\sum_{i=1}^nX_i$ be their [sample mean](https://morrison-lab.github.io/lads/linear-algebra-vectors.html#def-mean).
>
> Use [Theorem 4](#thm-linearity-expectation) to show that $\mathbb{E}[\bar X] = \mu$, and say in one sentence what that does *not* tell us.

> **NOTE:**
>
> *Solution 6*. Pull the constant $1/n$ out and distribute the [sum](https://morrison-lab.github.io/mds/algebra-sums.html#def-summation) over the terms, both by [Theorem 4](#thm-linearity-expectation):
>
> $$\begin{aligned}
> \mathbb{E}[\bar X]
> &= \mathbb{E}\mathopen{}\left[\frac{1}{n}\sum_{i=1}^nX_i\right]\mathclose{} \\
> &= \frac{1}{n}\sum_{i=1}^n\mathbb{E}[X_i] \\
> &= \frac{1}{n}\,(n\mu) \\
> &= \mu
> \end{aligned}$$
>
> So the [sample mean](https://morrison-lab.github.io/lads/linear-algebra-vectors.html#def-mean) is right *on average*. [Independence](independence.llms.md#def-indpt) was never used: [Theorem 4](#thm-linearity-expectation) holds regardless, so this much would be true even for draws that influence one another.
>
> What it does not tell us is how far any *particular* sample mean falls from $\mu$ — that is a statement about variance, not [expectation](#def-expectation), and it is where independence does the work. The distinction matters because an estimator or fitted model is a [function](https://morrison-lab.github.io/mcs/chapters/functions.html#def-function) of one particular sample. Knowing that the [procedure](probability-basics.llms.md#def-procedure) is right on average says nothing about the estimate actually in front of you, and separating those two statements is foundational to understanding bias and variance.

> **NOTE:**
>
> **Theorem 5 (The expectation of a sample mean)**
>
> For a [positive integer](https://morrison-lab.github.io/mcs/chapters/sets.html#def-positive-integer) $n$, let $X_1, \ldots, X_n$ be [random variables](random-variables.llms.md#def-random-variable) that each have [population mean](#def-expectation) $\mu$, a [real number](https://morrison-lab.github.io/mcs/chapters/sets.html#def-real-numbers), and let $\bar X \stackrel{\text{def}}{=}\frac{1}{n}\sum_{i=1}^nX_i$. The $X_i$ need not be [independent](independence.llms.md#def-indpt). Then
>
> $$\mathbb{E}[\bar X] = \mu$$

> **NOTE:**
>
> *Proof*. This is the solution to [Exercise 6](#exr-linearity-use), worked in [Solution 6](#sol-linearity-use). It follows from [Theorem 4](#thm-linearity-expectation), which needs no [independence](independence.llms.md#def-indpt) and applies because each $\mathbb{E}[X_i] = \mu$ is a [real number](https://morrison-lab.github.io/mcs/chapters/sets.html#def-real-numbers).

# 4 Comparing expectations

## 4.1 One random variable that is never larger than another

This section compares the [expectations](#def-expectation) of two [random variables](random-variables.llms.md#def-random-variable) when one is never larger than the other.

> **NOTE:**
>
> **Exercise 7 (The larger of two dice)**
>
> Roll two fair six-sided dice. Let $X$ be the number on the first die, and let $M$ be the larger of the two numbers. The [expectation of](#def-expectation) $X$ is $3.5$.
>
> Without finding the [distribution](random-variables.llms.md#def-distribution) of $M$, show that its [expectation](#def-expectation) is at least $3.5$.

> **NOTE:**
>
> *Solution 7*.
>
> Start from $M$, the larger of the two numbers. It is at least $X$, so the [random variable](random-variables.llms.md#def-random-variable) $M - X$ is never negative. Its [expectation](#def-expectation) weights its values by [probabilities](probability-basics.llms.md#def-probability), and no value and no weight is negative. So ${\mathbb{E}\mathopen{}\left[M - X\right]\mathclose{}}$ is not negative either:
>
> $$\begin{aligned}
> {\mathbb{E}\mathopen{}\left[M\right]\mathclose{}} - {\mathbb{E}\mathopen{}\left[X\right]\mathclose{}}
> &= {\mathbb{E}\mathopen{}\left[M - X\right]\mathclose{}}
> && \text{(}\href{#thm-linearity-expectation}{\text{Theorem~4}}\text{)} \\
> &\ge 0
> && \text{(} M - X \text{ is never negative)}
> \end{aligned}
> \tag{38}$$
>
> So ${\mathbb{E}\mathopen{}\left[M\right]\mathclose{}}$ is at least ${\mathbb{E}\mathopen{}\left[X\right]\mathclose{}} = 3.5$.

> **NOTE:**
>
> **Theorem 6 (The expectation of a random variable is at most the expectation of any variable that is never smaller)**
>
> Let $X$ and $Y$ be [random variables](random-variables.llms.md#def-random-variable) with defined [expectations](#def-expectation). Let $X$ be at most $Y$ with [probability](probability-basics.llms.md#def-probability) $1$. The [expectation](#def-expectation) ${\mathbb{E}\mathopen{}\left[X\right]\mathclose{}}$ is at most the expectation ${\mathbb{E}\mathopen{}\left[Y\right]\mathclose{}}$ [\[5, Theorem 16.1\]](#ref-billingsley1995probability):
>
> $${\mathbb{E}\mathopen{}\left[X\right]\mathclose{}} \le {\mathbb{E}\mathopen{}\left[Y\right]\mathclose{}}
> \tag{39}$$

> **NOTE:**
>
> *Proof*. Let $D = Y - X$. Its [expectation](#def-expectation) is defined, by [Theorem 4](#thm-linearity-expectation). $D$ is at least $0$ with [probability](probability-basics.llms.md#def-probability) $1$, so its [distribution](random-variables.llms.md#def-distribution) gives the negative numbers the probability $0$. They add nothing to the [integral](https://morrison-lab.github.io/mds/measures-integrals.html#def-integral) in [Equation 1](#eq-expectation):
>
> $$\begin{aligned}
> {\mathbb{E}\mathopen{}\left[D\right]\mathclose{}}
> &= \int_{\mathbb{R}} x \, \Pr(D \in dx)
> && \text{(}\href{#eq-expectation}{\text{Equation~1}}\text{)} \\
> &= \int_{[0, \infty)} x \, \Pr(D \in dx)
> && \text{(} \Pr(D < 0) = 0 \text{)} \\
> &\ge 0
> && \text{(} x \ge 0 \text{ on } [0, \infty) \text{)}
> \end{aligned}
> \tag{40}$$
>
> Linearity then compares the two [expectations](#def-expectation):
>
> $$\begin{aligned}
> {\mathbb{E}\mathopen{}\left[Y\right]\mathclose{}} - {\mathbb{E}\mathopen{}\left[X\right]\mathclose{}}
> &= {\mathbb{E}\mathopen{}\left[Y - X\right]\mathclose{}}
> && \text{(}\href{#thm-linearity-expectation}{\text{Theorem~4}}\text{)} \\
> &= {\mathbb{E}\mathopen{}\left[D\right]\mathclose{}}
> && \text{(} D = Y - X \text{)} \\
> &\ge 0
> && \text{(}\href{#eq-expectation-monotone-difference}{\text{Equation~40}}\text{)}
> \end{aligned}
> \tag{41}$$

> **NOTE:**
>
> **Example 15 (A parking garage that rounds up)**
>
> A parking garage rounds each stay up to a whole number of hours. Let $T$ be the number of hours that a car stays, and let $R$ be the number of hours that its driver pays for. Rounding up adds less than one hour, so $T \le R$ and $R \le T + 1$, as [Figure 1](#fig-expectation-monotone) shows.
>
> Let the mean stay be ${\mathbb{E}\mathopen{}\left[T\right]\mathclose{}} = 2.4$ hours. The paid time $R$ is never negative and is at most $T + 1$, so its [expectation](#def-expectation) is defined too. [Theorem 6](#thm-expectation-monotone) applies to $T$ and $R$, and then to $R$ and $T + 1$:
>
> $$\begin{aligned}
> 2.4
> &= {\mathbb{E}\mathopen{}\left[T\right]\mathclose{}}
> && \text{(given)} \\
> &\le {\mathbb{E}\mathopen{}\left[R\right]\mathclose{}}
> && \text{(} T \le R \text{)} \\
> &\le {\mathbb{E}\mathopen{}\left[T + 1\right]\mathclose{}}
> && \text{(} R \le T + 1 \text{)} \\
> &= {\mathbb{E}\mathopen{}\left[T\right]\mathclose{}} + 1
> && \text{(}\href{#thm-linearity-expectation}{\text{Theorem~4}}\text{)} \\
> &= 3.4
> && \text{(} {\mathbb{E}\mathopen{}\left[T\right]\mathclose{}} = 2.4 \text{)}
> \end{aligned}
> \tag{42}$$
>
> The mean number of paid hours is in $[2.4, 3.4]$. These two numbers use only the mean of $T$, and no other fact about its [distribution](random-variables.llms.md#def-distribution).
>
> > **NOTE:**
> >
> > Show code
> >
> > ``` downlit
> > whole_hours <- 1:4
> > stairs <- tibble::tibble(
> >   from = whole_hours - 1,
> >   to = whole_hours,
> >   paid = whole_hours
> > )
> > length_name <- "length of the stay"
> > paid_name <- "paid time"
> > longer_name <- "length of the stay plus one"
> > stay_range <- c(0, 4)
> > length_graph <- tibble::tibble(
> >   stay = stay_range,
> >   hours = stay_range,
> >   quantity = length_name
> > )
> > longer_graph <- tibble::tibble(
> >   stay = stay_range,
> >   hours = stay_range + 1,
> >   quantity = longer_name
> > )
> > outer_graphs <- dplyr::bind_rows(length_graph, longer_graph)
> > quantity_colors <- c("#0072B2", "#D55E00", "#000000")
> > stay_label <- "Length of the stay (hours)"
> > hours_label <- "Hours"
> >
> > outer_graphs |>
> >   ggplot2::ggplot() +
> >   ggplot2::geom_line(
> >     ggplot2::aes(
> >       x = stay,
> >       y = hours,
> >       color = quantity
> >     )
> >   ) +
> >   ggplot2::geom_segment(
> >     data = stairs,
> >     mapping = ggplot2::aes(
> >       x = from,
> >       xend = to,
> >       y = paid,
> >       yend = paid,
> >       color = paid_name
> >     ),
> >     linewidth = 1
> >   ) +
> >   ggplot2::geom_point(
> >     data = stairs,
> >     mapping = ggplot2::aes(
> >       x = to,
> >       y = paid,
> >       color = paid_name
> >     ),
> >     size = 2
> >   ) +
> >   ggplot2::geom_point(
> >     data = stairs,
> >     mapping = ggplot2::aes(
> >       x = from,
> >       y = paid,
> >       color = paid_name
> >     ),
> >     shape = 21,
> >     fill = "white",
> >     size = 2
> >   ) +
> >   ggplot2::scale_color_manual(
> >     name = NULL,
> >     values = quantity_colors
> >   ) +
> >   ggplot2::labs(
> >     x = stay_label,
> >     y = hours_label
> >   ) +
> >   ggplot2::theme_minimal() +
> >   ggplot2::theme(legend.position = "bottom")
> > ```
> >
> > [![Three graphs against the length of a stay from 0 to 4 hours. The paid time has flat pieces at heights 1, 2, 3 and 4. It jumps after stays of 1, 2 and 3 hours, and each piece holds its right end. It lies between the length of the stay and that length plus one.](expectation_files/figure-html/unnamed-chunk-4-1.png)](expectation_files/figure-html/unnamed-chunk-4-1.png "Figure 1: The paid time lies between the length of the stay and that length plus one hour. A filled dot marks an end that belongs to the flat piece, and an open dot marks an end that does not.")
> >
> > Figure 1: The paid time lies between the length of the stay and that length plus one hour. A filled dot marks an end that belongs to the flat piece, and an open dot marks an end that does not.

## 4.2 The absolute value of an expectation

> **NOTE:**
>
> **Exercise 8 (Absolute value of an expectation, and expectation of an absolute value)**
>
> A fair coin decides a bet: heads wins 3 dollars, and tails loses 1 dollar. Let $Z$ be the amount won, a [random variable](random-variables.llms.md#def-random-variable) that is 3 or $-1$.
>
> Compare the [absolute value](https://morrison-lab.github.io/mds/algebra-basics.html#def-absolute-value) of its [expectation](#def-expectation), $\mathopen{}\left|{\mathbb{E}\mathopen{}\left[Z\right]\mathclose{}}\right|\mathclose{}$, with the [expectation of](#def-expectation) its absolute value, ${\mathbb{E}\mathopen{}\left[\mathopen{}\left|Z\right|\mathclose{}\right]\mathclose{}}$.

> **NOTE:**
>
> *Solution 8*.
>
> A fair coin lands heads or tails, each with [probability](probability-basics.llms.md#def-probability) $\frac{1}{2}$. The [absolute value](https://morrison-lab.github.io/mds/algebra-basics.html#def-absolute-value) of the [expectation](#def-expectation) is:
>
> $$\begin{aligned}
> \mathopen{}\left|{\mathbb{E}\mathopen{}\left[Z\right]\mathclose{}}\right|\mathclose{}
> &= \mathopen{}\left|\tfrac{1}{2} \cdot 3 + \tfrac{1}{2} \cdot(-1)\right|\mathclose{}
> && \text{(weight each value by its probability)} \\
> &= \mathopen{}\left|1\right|\mathclose{}
> && \text{(add)} \\
> &= 1
> && \text{(1 is positive)}
> \end{aligned}
> \tag{43}$$
>
> The [expectation of](#def-expectation) the absolute value is:
>
> $$\begin{aligned}
> {\mathbb{E}\mathopen{}\left[\mathopen{}\left|Z\right|\mathclose{}\right]\mathclose{}}
> &= \tfrac{1}{2} \cdot\mathopen{}\left|3\right|\mathclose{} + \tfrac{1}{2} \cdot\mathopen{}\left|-1\right|\mathclose{}
> && \text{(}\href{#thm-lotus}{\text{Theorem~3}}\text{)} \\
> &= \tfrac{1}{2} \cdot 3 + \tfrac{1}{2} \cdot 1
> && \text{(absolute values)} \\
> &= 2
> && \text{(add)}
> \end{aligned}
> \tag{44}$$
>
> The second is larger, because the loss is subtracted from the win in ${\mathbb{E}\mathopen{}\left[Z\right]\mathclose{}}$ and added to it in ${\mathbb{E}\mathopen{}\left[\mathopen{}\left|Z\right|\mathclose{}\right]\mathclose{}}$.

> **NOTE:**
>
> **Theorem 7 (The absolute value of an expectation is at most the expectation of the absolute value)**
>
> Let $Z$ be a [random variable](random-variables.llms.md#def-random-variable) whose [absolute value](https://morrison-lab.github.io/mds/algebra-basics.html#def-absolute-value) has a mean ${\mathbb{E}\mathopen{}\left[\mathopen{}\left|Z\right|\mathclose{}\right]\mathclose{}}$ that is less than $\infty$. The absolute value of the [expectation of](#def-expectation) $Z$ is at most the expectation of its absolute value:
>
> $$\mathopen{}\left|{\mathbb{E}\mathopen{}\left[Z\right]\mathclose{}}\right|\mathclose{} \le {\mathbb{E}\mathopen{}\left[\mathopen{}\left|Z\right|\mathclose{}\right]\mathclose{}}
> \tag{45}$$

> **NOTE:**
>
> *Proof*. Every value of $Z$ satisfies $Z \le \mathopen{}\left|Z\right|\mathclose{}$ and $-Z \le \mathopen{}\left|Z\right|\mathclose{}$, so the [random variables](random-variables.llms.md#def-random-variable) $\mathopen{}\left|Z\right|\mathclose{} - Z$ and $\mathopen{}\left|Z\right|\mathclose{} + Z$ are never negative. A mean of values that are never negative [is never negative](#thm-expectation-monotone), so [Theorem 4](#thm-linearity-expectation) gives two [inequalities](https://morrison-lab.github.io/mcs/chapters/divisibility.html#def-inequality):
>
> $$\begin{aligned}
> {\mathbb{E}\mathopen{}\left[\mathopen{}\left|Z\right|\mathclose{}\right]\mathclose{}} - {\mathbb{E}\mathopen{}\left[Z\right]\mathclose{}} &= {\mathbb{E}\mathopen{}\left[\mathopen{}\left|Z\right|\mathclose{} - Z\right]\mathclose{}} \ge 0 \\
> {\mathbb{E}\mathopen{}\left[\mathopen{}\left|Z\right|\mathclose{}\right]\mathclose{}} + {\mathbb{E}\mathopen{}\left[Z\right]\mathclose{}} &= {\mathbb{E}\mathopen{}\left[\mathopen{}\left|Z\right|\mathclose{} + Z\right]\mathclose{}} \ge 0
> \end{aligned}
> \tag{46}$$
>
> The first says that ${\mathbb{E}\mathopen{}\left[Z\right]\mathclose{}}$ is at most ${\mathbb{E}\mathopen{}\left[\mathopen{}\left|Z\right|\mathclose{}\right]\mathclose{}}$. The second says that $-{\mathbb{E}\mathopen{}\left[Z\right]\mathclose{}}$ is at most ${\mathbb{E}\mathopen{}\left[\mathopen{}\left|Z\right|\mathclose{}\right]\mathclose{}}$. One of ${\mathbb{E}\mathopen{}\left[Z\right]\mathclose{}}$ and $-{\mathbb{E}\mathopen{}\left[Z\right]\mathclose{}}$ is $\mathopen{}\left|{\mathbb{E}\mathopen{}\left[Z\right]\mathclose{}}\right|\mathclose{}$, so $\mathopen{}\left|{\mathbb{E}\mathopen{}\left[Z\right]\mathclose{}}\right|\mathclose{}$ is at most ${\mathbb{E}\mathopen{}\left[\mathopen{}\left|Z\right|\mathclose{}\right]\mathclose{}}$ too.

> **NOTE:**
>
> **Example 16 (A 1-dollar bet on red)**
>
> An American roulette wheel has 38 pockets, and 18 of them are red [\[10\]](#ref-wikipedia_roulette). A 1-dollar bet on red wins 1 dollar if the ball lands in a red pocket, and loses 1 dollar otherwise. Let $Z$ be the amount won. Its [expectation](#def-expectation) is:
>
> $$\begin{aligned}
> {\mathbb{E}\mathopen{}\left[Z\right]\mathclose{}}
> &= \tfrac{18}{38} \cdot 1 + \tfrac{20}{38} \cdot(-1)
> && \text{(18 red pockets, 20 others)} \\
> &= -\tfrac{1}{19}
> && \text{(add)}
> \end{aligned}
> \tag{47}$$
>
> The bet loses about 5 cents on average, so $\mathopen{}\left|{\mathbb{E}\mathopen{}\left[Z\right]\mathclose{}}\right|\mathclose{} = \frac{1}{19}$. But every spin moves exactly 1 dollar, so ${\mathbb{E}\mathopen{}\left[\mathopen{}\left|Z\right|\mathclose{}\right]\mathclose{}} = 1$. The [absolute value](https://morrison-lab.github.io/mds/algebra-basics.html#def-absolute-value) of the mean is the smaller of the two, as [Theorem 7](#thm-abs-expectation) says. [Figure 2](#fig-abs-expectation) draws both.
>
> Show code
>
> ``` downlit
> red_mean <- 18 / 38 - 20 / 38
> red_curve <- tibble::tribble(
>   ~`amount won, z`, ~`absolute value of z`,
>   -1, 1,
>   0, 0,
>   1, 1
> )
> red_chord <- red_curve |>
>   dplyr::filter(`amount won, z` != 0)
> abs_red_mean <- abs(red_mean)
> red_dots <- tibble::tribble(
>   ~`amount won, z`, ~`absolute value of z`, ~quantity,
>   red_mean, 1, "mean of the absolute value",
>   red_mean, abs_red_mean, "absolute value of the mean"
> )
>
> red_curve |>
>   ggplot2::ggplot() +
>   ggplot2::aes(x = `amount won, z`, y = `absolute value of z`) +
>   ggplot2::geom_line() +
>   ggplot2::geom_line(data = red_chord, linetype = "dashed") +
>   ggplot2::geom_point(
>     ggplot2::aes(color = quantity, shape = quantity),
>     data = red_dots,
>     size = 3
>   ) +
>   ggplot2::labs(color = NULL, shape = NULL) +
>   ggplot2::theme(legend.position = "bottom")
> ```
>
> > **NOTE:**
> >
> > [![A V-shaped curve with its point at (0, 0), and a dashed horizontal line at height 1 between its ends at -1 and 1. Just left of 0, one dot is on the dashed line and one is near the bottom of the V.](expectation_files/figure-html/fig-abs-expectation-1.png)](expectation_files/figure-html/fig-abs-expectation-1.png "Figure 2: The V is the absolute value of the amount won, and the dashed line joins its two possible values. Above the mean amount, -1/19, the dashed line is at the mean absolute value, 1, and the V is at the absolute value of the mean, 1/19.")
> >
> > Figure 2: The V is the absolute value of the amount won, and the dashed line joins its two possible values. Above the mean amount, -1/19, the dashed line is at the mean absolute value, 1, and the V is at the absolute value of the mean, 1/19.

# 5 A mean of zero

> **NOTE:**
>
> **Exercise 9 (A raffle with a mean prize of 0 dollars)**
>
> Every ticket in a raffle wins a prize of 0 dollars or more. Let $X$ be the prize in dollars for a ticket [chosen at random](probability-basics.llms.md#def-random-choice), and let its [expectation](#def-expectation) be ${\mathbb{E}\mathopen{}\left[X\right]\mathclose{}} = 0$.
>
> What is the [probability](probability-basics.llms.md#def-probability) that the prize is at least 1 cent?

> **NOTE:**
>
> *Solution 9*.
>
> Replace each prize of at least 1 cent by exactly 1 cent, and every other prize by 0 dollars. The new prize is $0.01$ dollars with [probability](probability-basics.llms.md#def-probability) $\Pr(X \ge 0.01)$, so its mean is $0.01 \cdot\Pr(X \ge 0.01)$. No prize goes up, so the new mean prize is at most the old one:
>
> $$\begin{aligned}
> 0.01 \cdot\Pr(X \ge 0.01)
> &\le {\mathbb{E}\mathopen{}\left[X\right]\mathclose{}}
> && \text{(no prize goes up)} \\
> &= 0
> && \text{(given)}
> \end{aligned}
> \tag{48}$$
>
> A probability is never negative, so $\Pr(X \ge 0.01) = 0$.

> **NOTE:**
>
> **Theorem 8 (The mean of a nonnegative random variable is 0 exactly when the variable is 0 with probability 1)**
>
> Let $X$ be a [random variable](random-variables.llms.md#def-random-variable) that is never negative and has a defined [expectation](#def-expectation). Its expectation is $0$ [exactly when](https://morrison-lab.github.io/mcs/chapters/propositional-logic.html#def-biconditional) $X$ is $0$ with [probability](probability-basics.llms.md#def-probability) $1$ [\[5\]](#ref-billingsley1995probability):
>
> $$({\mathbb{E}\mathopen{}\left[X\right]\mathclose{}} = 0) \iff (\Pr(X = 0) = 1)
> \tag{49}$$

> **NOTE:**
>
> *Proof*. If $X = 0$ with [probability](probability-basics.llms.md#def-probability) $1$, then $X$ has the same [distribution](random-variables.llms.md#def-distribution) as the constant $0$. The mean depends only on the distribution, so the mean of $X$ is $0$.
>
> For the other direction, suppose that ${\mathbb{E}\mathopen{}\left[X\right]\mathclose{}} = 0$. Split the [event](probability-basics.llms.md#def-event) that $X$ is positive into these events:
>
> $$\begin{aligned}
> A_1 &= {\mathopen{}\left\{X \ge 1\right\}\mathclose{}} \\
> A_n &= {\mathopen{}\left\{X \in \left[\tfrac{1}{n}, \tfrac{1}{n - 1}\right)\right\}\mathclose{}}
> \quad \text{for } n = 2, 3, \ldots
> \end{aligned}
> \tag{50}$$
>
> Let $\mathbb{1}_{A_n}$ be the [indicator](https://morrison-lab.github.io/mds/indicator-functions.html#def-indicator-function) of $A_n$, which is $1$ if $A_n$ happens and $0$ if it does not. Its mean [is the probability](#thm-bernoulli-mean) of $A_n$.
>
> If $A_n$ happens, then $X$ is at least $\frac{1}{n}$. If it does not happen, then $X$ is at least $0$. So $X - \frac{1}{n} \mathbb{1}_{A_n}$ is never negative, and [neither is its mean](#thm-expectation-monotone):
>
> $$\begin{aligned}
> 0
> &\le {\mathbb{E}\mathopen{}\left[X - \tfrac{1}{n} \mathbb{1}_{A_n}\right]\mathclose{}}
> && \text{(never negative)} \\
> &= {\mathbb{E}\mathopen{}\left[X\right]\mathclose{}} - \tfrac{1}{n} {\mathbb{E}\mathopen{}\left[\mathbb{1}_{A_n}\right]\mathclose{}}
> && \text{(}\href{#thm-linearity-expectation}{\text{Theorem~4}}\text{)} \\
> &= - \tfrac{1}{n} \Pr(A_n)
> && \text{(} {\mathbb{E}\mathopen{}\left[X\right]\mathclose{}} = 0 \text{, mean of an indicator)}
> \end{aligned}
> \tag{51}$$
>
> So $\Pr(A_n)$ is at most $0$. A [probability](probability-basics.llms.md#def-probability) is never negative, so every $A_n$ has probability $0$.
>
> The [intervals](https://morrison-lab.github.io/mcs/chapters/subsets.html#def-interval) in [Equation 50](#eq-zero-mean-events) do not overlap, and together they hold every positive number. So the events are [mutually exclusive](probability-basics.llms.md#def-mutually-exclusive), and one of them happens whenever $X$ is positive:
>
> $$\begin{aligned}
> \Pr(X > 0)
> &= \sum_{n=1}^{\infty} \Pr(A_n)
> && \text{(countable additivity)} \\
> &= 0
> && \text{(every term is } 0 \text{)}
> \end{aligned}
> \tag{52}$$
>
> The first line is an [axiom of probability](probability-basics.llms.md#thm-kolmogorov-axioms). $X$ is never negative, so $X$ is $0$ whenever it is not positive, and the [complement of an event](probability-basics.llms.md#def-complement) with probability $0$ [has probability](probability-basics.llms.md#thm-total-prob-1) $1$.

> **NOTE:**
>
> **Example 17 (A scale with a mean error of 0 that is never right)**
>
> A bathroom scale reads 1 kilogram too high or 1 kilogram too low, each with [probability](probability-basics.llms.md#def-probability) $\frac{1}{2}$. Let $Z$ be its error. The mean error is $\frac{1}{2} \cdot 1 + \frac{1}{2} \cdot(-1) = 0$, but the scale is never right. [Theorem 8](#thm-zero-mean) does not apply to $Z$, because $Z$ can be negative.
>
> [Theorem 8](#thm-zero-mean) does apply to the [absolute value](https://morrison-lab.github.io/mds/algebra-basics.html#def-absolute-value) of the error, which is never negative. For this scale ${\mathbb{E}\mathopen{}\left[\mathopen{}\left|Z\right|\mathclose{}\right]\mathclose{}} = 1$. A scale with ${\mathbb{E}\mathopen{}\left[\mathopen{}\left|Z\right|\mathclose{}\right]\mathclose{}} = 0$ is right with probability $1$.

# 6 Values at or below the mean

A [random variable](random-variables.llms.md#def-random-variable) cannot always be larger than its mean. This section uses that fact to show that at least one [outcome](probability-basics.llms.md#def-experiment-outcome) gives a value at or below the mean, without finding the outcome.

> **NOTE:**
>
> **Exercise 10 (Four prizes above their mean)**
>
> A raffle has four tickets, and each ticket has a prize. The mean of the four prizes is 20 dollars.
>
> Can all four prizes be more than 20 dollars?

> **NOTE:**
>
> *Solution 10*. All four prizes cannot be more than 20 dollars. Four prizes with a mean of 20 dollars have a total of $4 \cdot 20 = 80$ dollars. Four prizes that are each more than 20 dollars have a total of more than 80 dollars. So at least one prize is 20 dollars or less. In the same way, at least one prize is 20 dollars or more.

> **NOTE:**
>
> **Theorem 9 (A random variable is at most its mean with a positive probability, and at least its mean with a positive probability)**
>
> Let $X$ be a [random variable](random-variables.llms.md#def-random-variable) with a defined [expectation](#def-expectation) $\mu= {\mathbb{E}\mathopen{}\left[X\right]\mathclose{}}$. The [probability](probability-basics.llms.md#def-probability) $\Pr(X \le \mu)$ that $X$ is at most $\mu$ is positive, and the probability $\Pr(X \ge \mu)$ that $X$ is at least $\mu$ is positive:
>
> $$\Pr(X \le \mu) > 0
> \quad \text{and} \quad
> \Pr(X \ge \mu) > 0
> \tag{53}$$

> **NOTE:**
>
> *Proof*. Suppose that $\Pr(X \le \mu) = 0$. Then $X$ is greater than $\mu$ with [probability](probability-basics.llms.md#def-probability) $1$, so $\mathopen{}\left|X - \mu\right|\mathclose{}$ equals $X - \mu$ with probability $1$. The two [random variables](random-variables.llms.md#def-random-variable) then have the same [distribution](random-variables.llms.md#def-distribution), and the same [expectation](#def-expectation):
>
> $$\begin{aligned}
> {\mathbb{E}\mathopen{}\left[\mathopen{}\left|X - \mu\right|\mathclose{}\right]\mathclose{}}
> &= {\mathbb{E}\mathopen{}\left[X - \mu\right]\mathclose{}}
> && \text{(same distribution)} \\
> &= {\mathbb{E}\mathopen{}\left[X\right]\mathclose{}} - \mu
> && \text{(}\href{#thm-linearity-expectation}{\text{Theorem~4}}\text{)} \\
> &= 0
> && \text{(} \mu= {\mathbb{E}\mathopen{}\left[X\right]\mathclose{}} \text{)}
> \end{aligned}
> \tag{54}$$
>
> The [absolute value](https://morrison-lab.github.io/mds/algebra-basics.html#def-absolute-value) is never negative, so [Theorem 8](#thm-zero-mean) says that $\mathopen{}\left|X - \mu\right|\mathclose{} = 0$ with probability $1$. Then $X = \mu$ with probability $1$, and $\Pr(X \le \mu) = 1$. This value contradicts $\Pr(X \le \mu) = 0$, so $\Pr(X \le \mu)$ is positive.
>
> For the other side, use the first part for the [random variable](random-variables.llms.md#def-random-variable) $-X$. Its [expectation](#def-expectation) is $-\mu$, by [Theorem 4](#thm-linearity-expectation). So $\Pr(-X \le -\mu)$ is positive. This [probability](probability-basics.llms.md#def-probability) equals $\Pr(X \ge \mu)$, because the two [events](probability-basics.llms.md#def-event) are the same.

> **NOTE:**
>
> **Example 18 (A lottery in which almost every ticket is below the mean)**
>
> One ticket of 1000 wins 500 dollars, and the others win nothing. Let $X$ be the prize in dollars of a ticket [chosen at random](probability-basics.llms.md#def-random-choice). Its mean is $\frac{1}{1000} \cdot 500 + \frac{999}{1000} \cdot 0 = 0.5$ dollars.
>
> The prize is at most the mean with [probability](probability-basics.llms.md#def-probability) $\frac{999}{1000}$, and at least the mean with probability $\frac{1}{1000}$. Both are positive, as [Theorem 9](#thm-both-sides-of-mean) says. It does not say how large they are: here one of them is very small.

> **NOTE:**
>
> **Theorem 10 (A random variable is at or below its mean for at least one outcome)**
>
> Let $X$ be a [random variable](random-variables.llms.md#def-random-variable) on the [sample space](probability-basics.llms.md#def-sample-space) $\Omega$, with a defined [expectation](#def-expectation) ${\mathbb{E}\mathopen{}\left[X\right]\mathclose{}}$. Let $c$ be a [real number](https://morrison-lab.github.io/mcs/chapters/sets.html#def-real-numbers) that is at least the expectation, ${\mathbb{E}\mathopen{}\left[X\right]\mathclose{}} \le c$. At least one [outcome](probability-basics.llms.md#def-experiment-outcome) $\omega$ gives $X$ a value of at most $c$:
>
> $$X(\omega) \le c \quad \text{for at least one } \omega\in \Omega
> \tag{55}$$

> **NOTE:**
>
> *Proof*. If a value of $X$ is at most ${\mathbb{E}\mathopen{}\left[X\right]\mathclose{}}$, then it is at most $c$ too. So the [event](probability-basics.llms.md#def-event) ${\mathopen{}\left\{X \le c\right\}\mathclose{}}$ has at least the [probability](probability-basics.llms.md#def-probability) of the event ${\mathopen{}\left\{X \le {\mathbb{E}\mathopen{}\left[X\right]\mathclose{}}\right\}\mathclose{}}$:
>
> $$\begin{aligned}
> \Pr(X \le c)
> &\ge \Pr(X \le {\mathbb{E}\mathopen{}\left[X\right]\mathclose{}})
> && \text{(}\href{probability-basics.html#thm-prob-monotone}{\text{Theorem on another page}}\text{)} \\
> &> 0
> && \text{(}\href{#thm-both-sides-of-mean}{\text{Theorem~9}}\text{)}
> \end{aligned}
> \tag{56}$$
>
> The [empty set](https://morrison-lab.github.io/mcs/chapters/sets.html#def-empty-set) has [probability](probability-basics.llms.md#def-probability) $0$, so the event ${\mathopen{}\left\{X \le c\right\}\mathclose{}}$ is not empty. It holds at least one [outcome](probability-basics.llms.md#def-experiment-outcome).

> **NOTE:**
>
> **Example 19 (Two teams that separate at least half of the friendships)**
>
> Five people are $A$, $B$, $C$, $D$, and $E$. They have six friendships: $AB$, $BC$, $CD$, $DE$, $EA$, and $AC$. A friendship is inside a team when both friends are on that team. A teacher wants two teams that leave at most three of these friendships inside a team. Is that possible?
>
> Flip a fair coin for each person to choose a team, with [independent](independence.llms.md#def-indpt) flips. Two friends are on the same team with [probability](probability-basics.llms.md#def-probability) $\frac{1}{2}$. Let $X$ be the number of friendships inside a team, and let $X_i$ be $1$ if friendship $i$ is inside a team and $0$ if it is not. Their [expectations](#def-expectation) give the mean of $X$:
>
> $$\begin{aligned}
> {\mathbb{E}\mathopen{}\left[X\right]\mathclose{}}
> &= {\mathbb{E}\mathopen{}\left[\sum_{i=1}^{6} X_i\right]\mathclose{}}
> && \text{(count the friendships)} \\
> &= \sum_{i=1}^{6} {\mathbb{E}\mathopen{}\left[X_i\right]\mathclose{}}
> && \text{(}\href{#lem-linearity-finite-sum}{\text{Lemma~1}}\text{)} \\
> &= \sum_{i=1}^{6} \frac{1}{2}
> && \text{(}\href{#thm-bernoulli-mean}{\text{Theorem~2}}\text{)} \\
> &= 3
> && \text{(six terms)}
> \end{aligned}
> \tag{57}$$
>
> [Theorem 10](#thm-outcome-at-most-mean) with $c = 3$ says that some [outcome](probability-basics.llms.md#def-experiment-outcome) of the flips leaves at most three friendships inside a team. So the teams exist, although the calculation does not name them. The same kind of calculation shows that many other objects are possible [\[11\]](#ref-wikipedia_probabilistic_method).
>
> [Figure 3](#fig-outcome-at-most-mean) counts these friendships for each of the $2^5 = 32$ outcomes of the flips. The best of them leave only one friendship inside a team.
>
> > **NOTE:**
> >
> > Show code
> >
> > ``` downlit
> > team <- 0:1
> > team_choices <- tidyr::expand_grid(
> >   A = team,
> >   B = team,
> >   C = team,
> >   D = team,
> >   E = team
> > )
> > friend_counts <- team_choices |>
> >   dplyr::mutate(
> >     together = (A == B) + (B == C) + (C == D) +
> >       (D == E) + (E == A) + (A == C)
> >   )
> > mean_together <- mean(friend_counts$together)
> > pair_breaks <- 0:6
> > pair_limits <- c(-0.5, 6.5)
> > together_label <- "Friendships inside a team"
> > outcomes_label <- "Number of outcomes"
> >
> > friend_counts |>
> >   ggplot2::ggplot() +
> >   ggplot2::aes(x = together) +
> >   ggplot2::geom_bar(
> >     fill = "#0072B2",
> >     width = 0.7
> >   ) +
> >   ggplot2::geom_vline(
> >     xintercept = mean_together,
> >     linetype = "dashed"
> >   ) +
> >   ggplot2::scale_x_continuous(
> >     breaks = pair_breaks,
> >     limits = pair_limits
> >   ) +
> >   ggplot2::labs(
> >     x = together_label,
> >     y = outcomes_label
> >   ) +
> >   ggplot2::theme_minimal()
> > ```
> >
> > [![Bar chart of the number of outcomes against the number of friendships inside a team. The bars are 4 outcomes at 1, 6 at 2, 12 at 3, 8 at 4, and 2 at 6. A dashed vertical line marks the mean, 3.](expectation_files/figure-html/unnamed-chunk-5-1.png)](expectation_files/figure-html/unnamed-chunk-5-1.png "Figure 3: Each of the outcomes has the same probability. The dashed vertical mark is the mean, 3. Some outcomes give a count at or below it, and some give a count at or above it.")
> >
> > Figure 3: Each of the [outcomes](probability-basics.llms.md#def-experiment-outcome) has the same [probability](probability-basics.llms.md#def-probability). The dashed vertical mark is the mean, $3$. Some outcomes give a count at or below it, and some give a count at or above it.

# 7 Further reading

> **TIP:**
>
> Lange’s textbook [\[12\]](#ref-lange2024applied) covers [conditioning](probability-basics.llms.md#def-conditional-prob) as a tool for computing [expectations](#def-expectation) in Section 2.3 and tail [probability](probability-basics.llms.md#def-probability) methods in Section 2.5. Evans and Rosenthal’s free textbook [\[13\]](#ref-evans2010probability) covers expectation in Chapter 3.

> **TIP:**
>
> [Mathlib](https://leanprover-community.github.io/), the library of formalized mathematics for the [proof](https://morrison-lab.github.io/mcs/chapters/direct-proof.html#def-proof) assistant [Lean](https://lean-lang.org), states and proves [results](https://morrison-lab.github.io/mcs/chapters/direct-proof.html#def-result) about [expectation](#def-expectation), [variance](variance-covariance.llms.md#def-variance) and [independence](independence.llms.md#def-indpt), and a computer checks each proof. Its documentation arranges them by topic, such as [variance](https://leanprover-community.github.io/mathlib4_docs/Mathlib/Probability/Moments/Variance.html) and [independence](https://leanprover-community.github.io/mathlib4_docs/Mathlib/Probability/Independence/Basic.html).

# Definitions on this page

- [Definition 1 (Expectation, expected value, population mean)](#def-expectation)
- [Definition 2 (Expectation of a random matrix)](#def-expectation-matrix)

# References

\[1\]

Wiktionary contributors, “Expectation — Wiktionary, the free dictionary.” 2026. Available: <https://en.wiktionary.org/wiki/expectation>

\[2\]

Wiktionary contributors, “Expected value — Wiktionary, the free dictionary.” 2026. Available: <https://en.wiktionary.org/wiki/expected_value>

\[3\]

Wiktionary contributors, “Population mean — Wiktionary, the free dictionary.” 2026. Available: <https://en.wiktionary.org/wiki/population_mean>

\[4\]

Wikipedia contributors, “Expected value — Wikipedia, the free encyclopedia.” 2026. Available: <https://en.wikipedia.org/wiki/Expected_value>

\[5\]

P. Billingsley, *Probability and measure*, 3rd ed. in Wiley series in probability and mathematical statistics. New York: Wiley, 1995.

\[6\]

Wikipedia contributors, “Law of the unconscious statistician — Wikipedia, the free encyclopedia.” 2026. Available: <https://en.wikipedia.org/wiki/Law_of_the_unconscious_statistician>

\[7\]

A. Gut, *Probability: A graduate course*, 2nd ed. in Springer texts in statistics. New York: Springer, 2013. doi: [10.1007/978-1-4614-4708-5](https://doi.org/10.1007/978-1-4614-4708-5).

\[8\]

G. Casella and R. Berger, *Statistical inference*, 2nd ed. Cengage Learning, 2002. Available: <https://www.cengage.com/c/statistical-inference-2e-casella-berger/9780534243128/>

\[9\]

Wikipedia contributors, “Law of the unconscious statistician — Wikipedia, the free encyclopedia.” 2026. Available: <https://en.wikipedia.org/wiki/Law_of_the_unconscious_statistician>

\[10\]

Wikipedia contributors, “Roulette — Wikipedia, the free encyclopedia.” 2026. Available: <https://en.wikipedia.org/wiki/Roulette>

\[11\]

Wikipedia contributors, “Probabilistic method — Wikipedia, the free encyclopedia.” 2027. Available: <https://en.wikipedia.org/wiki/Probabilistic_method>

\[12\]

K. Lange, *Applied probability*, 3rd ed. in Springer texts in statistics. Springer, 2024. doi: [10.1007/978-1-0716-4172-9](https://doi.org/10.1007/978-1-0716-4172-9).

\[13\]

M. J. Evans and J. S. Rosenthal, *Probability and statistics: The science of uncertainty*, 2nd ed. Freeman, 2010. Available: <https://utstat.utoronto.ca/mikevans/jeffrosenthal/>

Back to top
