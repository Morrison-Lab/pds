# The delta method

Code

- [Show All Code](javascript:void(0))

- [Hide All Code](javascript:void(0))

- 

  ------------------------------------------------------------------------

- [View Source](javascript:void(0))

Published

Last modified: 2027-01-01 19:53:40 (PST)

The [central limit theorem](limit-theorems.llms.md#thm-clt) describes the error of a [sample mean](https://morrison-lab.github.io/lads/linear-algebra-vectors.html#def-mean). The delta method describes the error of a [function](https://morrison-lab.github.io/mcs/chapters/functions.html#def-function) of that mean, such as the [log-odds](probability-basics.llms.md#def-log-odds) of an estimated [probability](probability-basics.llms.md#def-probability).

# 1 Small terms and factors

> **NOTE:**
>
> **Lemma 1 (A sum has the same limit in distribution when the added term converges in probability to zero)**
>
> Let the [random variables](random-variables.llms.md#def-random-variable) $X_1, X_2, \ldots$ [converge in distribution](limit-theorems.llms.md#def-convergence-in-distribution) to a [continuous random variable](random-variables.llms.md#def-continuous-rv) $X$. Let the random variables $R_1, R_2, \ldots$ [converge in probability](limit-theorems.llms.md#def-convergence-in-probability) to $0$, where $R_n$ comes from the same [random experiment](probability-basics.llms.md#def-random-experiment) as $X_n$. Then the [sums](https://morrison-lab.github.io/mds/algebra-sums.html#def-summation) converge in distribution to the same random variable $X$:
>
> $$X_n + R_n \overset{\scriptstyle d}{\longrightarrow}X
> \tag{1}$$

> **NOTE:**
>
> *Proof*. Each single value of the [continuous random variable](random-variables.llms.md#def-continuous-rv) $X$ has [probability](probability-basics.llms.md#def-probability) $0$, so the [CDF](cumulative-distributions.llms.md#def-cdf) of $X$ has no jump: it is a [continuous function](https://morrison-lab.github.io/mds/calculus-integration.html#def-continuous). Therefore the CDF of $X_n$ approaches the CDF of $X$ at every number.
>
> Take any [real number](https://morrison-lab.github.io/mcs/chapters/sets.html#def-real-numbers) $x$ and any $\varepsilon> 0$. A [sum](https://morrison-lab.github.io/mds/algebra-sums.html#def-summation) of at most $x$ requires a first term of at most $x+ \varepsilon$ or a second term of at most $-\varepsilon$. Therefore:
>
> $$\begin{aligned}
> {\Pr\mathopen{}\left(X_n + R_n \le x\right)\mathclose{}}
> &\le {\Pr\mathopen{}\left(X_n \le x+ \varepsilon\right)\mathclose{}} + {\Pr\mathopen{}\left(\mathopen{}\left|R_n\right|\mathclose{} \ge \varepsilon\right)\mathclose{}}
> && \text{(union bound)} \\
> &\to {\Pr\mathopen{}\left(X\le x+ \varepsilon\right)\mathclose{}}
> && \text{(convergence)}
> \end{aligned}
> \tag{2}$$
>
> A first term of at most $x- \varepsilon$ gives a sum of at most $x$, unless the second term is more than $\varepsilon$. Therefore:
>
> $$\begin{aligned}
> {\Pr\mathopen{}\left(X_n + R_n \le x\right)\mathclose{}}
> &\ge {\Pr\mathopen{}\left(X_n \le x- \varepsilon\right)\mathclose{}} - {\Pr\mathopen{}\left(\mathopen{}\left|R_n\right|\mathclose{} \ge \varepsilon\right)\mathclose{}}
> && \text{(union bound)} \\
> &\to {\Pr\mathopen{}\left(X\le x- \varepsilon\right)\mathclose{}}
> && \text{(convergence)}
> \end{aligned}
> \tag{3}$$
>
> Because the CDF of $X$ has no jump, both [limits](https://morrison-lab.github.io/mds/algebra-polynomials.html#def-sequence-limit) are as close to ${\Pr\mathopen{}\left(X\le x\right)\mathclose{}}$ as we like, once $\varepsilon$ is small enough. Hence ${\Pr\mathopen{}\left(X_n + R_n \le x\right)\mathclose{}}$ approaches ${\Pr\mathopen{}\left(X\le x\right)\mathclose{}}$.

> **NOTE:**
>
> **Example 1 (Adding one half to a count does not change its limit in distribution)**
>
> Let $S_n$ be the number of eight-cylinder cars among the $n$ [random](probability-basics.llms.md#def-random-choice) draws of [Example: The standardized count of eight-cylinder cars converges in distribution to a standard Gaussian random variable](limit-theorems.llms.md#exm-clt-in-distribution), and let $\pi$ be their share in the data. The standardized count $\frac{S_n - n\pi}{\sqrt{n\pi(1 - \pi)}}$ [converges in distribution](limit-theorems.llms.md#def-convergence-in-distribution) to a [standard Gaussian](random-variables.llms.md#def-std-normal) [random variable](random-variables.llms.md#def-random-variable). Add $\frac{1}{2}$ to the count before standardizing it:
>
> $$\frac{S_n + \frac{1}{2} - n\pi}{\sqrt{n\pi(1 - \pi)}}
> = \frac{S_n - n\pi}{\sqrt{n\pi(1 - \pi)}} + R_n,
> \quad \text{where } R_n \stackrel{\text{def}}{=}\frac{1}{2\sqrt{n\pi(1 - \pi)}}
> \tag{4}$$
>
> The number $R_n$ is a constant for each $n$, and it approaches $0$. So $R_n$ [converges in probability](limit-theorems.llms.md#def-convergence-in-probability) to $0$. As [Lemma 1](#lem-indist-plus-small) says, the left side of [Equation 4](#eq-indist-plus-small-correction) has the same [limit in distribution](limit-theorems.llms.md#def-convergence-in-distribution) as the standardized count.

> **NOTE:**
>
> **Lemma 2 (A product converges in probability to zero when one factor does and the other converges in distribution)**
>
> Let the [random variables](random-variables.llms.md#def-random-variable) $X_1, X_2, \ldots$ [converge in distribution](limit-theorems.llms.md#def-convergence-in-distribution) to a [continuous random variable](random-variables.llms.md#def-continuous-rv) $X$. Let the random variables $R_1, R_2, \ldots$ [converge in probability](limit-theorems.llms.md#def-convergence-in-probability) to $0$, where $R_n$ comes from the same [random experiment](probability-basics.llms.md#def-random-experiment) as $X_n$. Then the products converge in probability to $0$:
>
> $$R_n X_n \overset{\scriptstyle p}{\longrightarrow}0
> \tag{5}$$

> **NOTE:**
>
> *Proof*. Each single value of the [continuous random variable](random-variables.llms.md#def-continuous-rv) $X$ has [probability](probability-basics.llms.md#def-probability) $0$, so the [CDF](cumulative-distributions.llms.md#def-cdf) of $X$ has no jump: it is a [continuous function](https://morrison-lab.github.io/mds/calculus-integration.html#def-continuous). Therefore the CDF of $X_n$ approaches the CDF of $X$ at every number.
>
> Take any $\varepsilon> 0$ and any cutoff $b > 0$. A product with an [absolute value](https://morrison-lab.github.io/mds/algebra-basics.html#def-absolute-value) of at least $\varepsilon$ requires a $X_n$ outside $\mathopen{}\left[-b, b\right]\mathclose{}$ or a factor $R_n$ of at least $\frac{\varepsilon}{b}$ in absolute value. Therefore:
>
> $$\begin{aligned}
> {\Pr\mathopen{}\left(\mathopen{}\left|R_n X_n\right|\mathclose{} \ge \varepsilon\right)\mathclose{}}
> &\le {\Pr\mathopen{}\left(\mathopen{}\left|X_n\right|\mathclose{} > b\right)\mathclose{}} + {\Pr\mathopen{}\left(\mathopen{}\left|R_n\right|\mathclose{} \ge \tfrac{\varepsilon}{b}\right)\mathclose{}}
> && \text{(union bound)}
> \end{aligned}
> \tag{6}$$
>
> The last probability approaches $0$ as $n$ grows, because $R_n$ [converges in probability](limit-theorems.llms.md#def-convergence-in-probability) to $0$. The one before it satisfies:
>
> $$\begin{aligned}
> {\Pr\mathopen{}\left(\mathopen{}\left|X_n\right|\mathclose{} > b\right)\mathclose{}}
> &\le 1 - {\Pr\mathopen{}\left(X_n \le b\right)\mathclose{}} + {\Pr\mathopen{}\left(X_n \le -b\right)\mathclose{}}
> && \text{(complement rule)} \\
> &\to 1 - {\Pr\mathopen{}\left(X\le b\right)\mathclose{}} + {\Pr\mathopen{}\left(X\le -b\right)\mathclose{}}
> && \text{(convergence)}
> \end{aligned}
> \tag{7}$$
>
> As [Theorem: Properties of a CDF](cumulative-distributions.llms.md#thm-cdf-properties) shows, ${\Pr\mathopen{}\left(X\le b\right)\mathclose{}}$ approaches $1$ as $b$ grows, and ${\Pr\mathopen{}\left(X\le -b\right)\mathclose{}}$ approaches $0$. So a large enough $b$ makes the last line of [Equation 7](#eq-indist-times-small-tails) as small as we like. Hence ${\Pr\mathopen{}\left(\mathopen{}\left|R_n X_n\right|\mathclose{} \ge \varepsilon\right)\mathclose{}}$ approaches $0$.

> **NOTE:**
>
> **Example 2 (The share of eight-cylinder cars in a sample converges in probability to the share in the data)**
>
> Let ${{\bar{X}}_{n}}$ be the share of eight-cylinder cars among the $n$ [random](probability-basics.llms.md#def-random-choice) draws of [Example: The standardized count of eight-cylinder cars converges in distribution to a standard Gaussian random variable](limit-theorems.llms.md#exm-clt-in-distribution), and let $\pi$ be their share in the data. The error of the sample’s share is a product:
>
> $${{\bar{X}}_{n}} - \pi
> = \sqrt{\frac{\pi(1 - \pi)}{n}} \cdot \frac{\sqrt{n}\,{\mathopen{}\left({{\bar{X}}_{n}} - \pi\right)\mathclose{}}}{\sqrt{\pi(1 - \pi)}}
> \tag{8}$$
>
> The first factor is a constant that approaches $0$ as $n$ grows. The second factor [converges in distribution](limit-theorems.llms.md#def-convergence-in-distribution) to a [standard Gaussian](random-variables.llms.md#def-std-normal) [random variable](random-variables.llms.md#def-random-variable). As [Lemma 2](#lem-indist-times-small) says, the product [converges in probability](limit-theorems.llms.md#def-convergence-in-probability) to $0$. So ${{\bar{X}}_{n}}$ converges in probability to $\pi$, as [Theorem: Weak law of large numbers](limit-theorems.llms.md#thm-wlln) also shows.

> **NOTE:**
>
> **Lemma 3 (Multiplying by a nonzero constant multiplies the limit in distribution by that constant)**
>
> Let the [random variables](random-variables.llms.md#def-random-variable) $X_1, X_2, \ldots$ [converge in distribution](limit-theorems.llms.md#def-convergence-in-distribution) to a [continuous random variable](random-variables.llms.md#def-continuous-rv) $X$, and let $a$ be a nonzero constant. Then the products converge in distribution to $aX$:
>
> $$aX_n \overset{\scriptstyle d}{\longrightarrow}aX
> \tag{9}$$

> **NOTE:**
>
> *Proof*. Each single value of the [continuous random variable](random-variables.llms.md#def-continuous-rv) $X$ has [probability](probability-basics.llms.md#def-probability) $0$, so the [CDF](cumulative-distributions.llms.md#def-cdf) of $X$ has no jump: it is a [continuous function](https://morrison-lab.github.io/mds/calculus-integration.html#def-continuous). Therefore the CDF of $X_n$ approaches the CDF of $X$ at every number.
>
> Take any [real number](https://morrison-lab.github.io/mcs/chapters/sets.html#def-real-numbers) $x$.
>
> *A positive constant.* If $a > 0$, then dividing by $a$ keeps the direction of the [inequality](https://morrison-lab.github.io/mcs/chapters/divisibility.html#def-inequality):
>
> $$\begin{aligned}
> {\Pr\mathopen{}\left(aX_n \le x\right)\mathclose{}}
> &= {\Pr\mathopen{}\left(X_n \le \tfrac{x}{a}\right)\mathclose{}}
> && \text{(divide by } a \text{)} \\
> &\to {\Pr\mathopen{}\left(X\le \tfrac{x}{a}\right)\mathclose{}}
> && \text{(convergence in distribution)} \\
> &= {\Pr\mathopen{}\left(aX\le x\right)\mathclose{}}
> && \text{(multiply by } a \text{)}
> \end{aligned}
> \tag{10}$$
>
> *A negative constant.* If $a < 0$, then dividing by $a$ turns the inequality around:
>
> $$\begin{aligned}
> {\Pr\mathopen{}\left(aX_n \le x\right)\mathclose{}}
> &= {\Pr\mathopen{}\left(X_n \ge \tfrac{x}{a}\right)\mathclose{}}
> && \text{(divide by } a \text{)} \\
> &= 1 - {\Pr\mathopen{}\left(X_n < \tfrac{x}{a}\right)\mathclose{}}
> && \text{(complement rule)}
> \end{aligned}
> \tag{11}$$
>
> For any $\varepsilon> 0$, the last probability is between two values of the CDF of $X_n$:
>
> $${\Pr\mathopen{}\left(X_n < \tfrac{x}{a}\right)\mathclose{}}
> \in \mathopen{}\left[{\Pr\mathopen{}\left(X_n \le \tfrac{x}{a} - \varepsilon\right)\mathclose{}}, {\Pr\mathopen{}\left(X_n \le \tfrac{x}{a}\right)\mathclose{}}\right]\mathclose{}
> \tag{12}$$
>
> The two ends approach ${\Pr\mathopen{}\left(X\le \frac{x}{a} - \varepsilon\right)\mathclose{}}$ and ${\Pr\mathopen{}\left(X\le \frac{x}{a}\right)\mathclose{}}$ as $n$ grows. The CDF of $X$ has no jump, so these two [limits](https://morrison-lab.github.io/mds/algebra-polynomials.html#def-sequence-limit) are as close together as we like once $\varepsilon$ is small enough. Hence ${\Pr\mathopen{}\left(X_n < \frac{x}{a}\right)\mathclose{}}$ approaches ${\Pr\mathopen{}\left(X\le \frac{x}{a}\right)\mathclose{}}$, and:
>
> $$\begin{aligned}
> {\Pr\mathopen{}\left(aX_n \le x\right)\mathclose{}}
> &\to 1 - {\Pr\mathopen{}\left(X\le \tfrac{x}{a}\right)\mathclose{}}
> && \text{(the limit that we found)} \\
> &= {\Pr\mathopen{}\left(X> \tfrac{x}{a}\right)\mathclose{}}
> && \text{(complement rule)} \\
> &= {\Pr\mathopen{}\left(X\ge \tfrac{x}{a}\right)\mathclose{}}
> && \text{(} X\text{ is continuous)} \\
> &= {\Pr\mathopen{}\left(aX\le x\right)\mathclose{}}
> && \text{(multiply by } a \text{)}
> \end{aligned}
> \tag{13}$$

> **NOTE:**
>
> **Example 3 (The scaled error of a sample mean converges in distribution to a Gaussian random variable)**
>
> Let ${{\bar{X}}_{n}}$ be the [sample mean](https://morrison-lab.github.io/lads/linear-algebra-vectors.html#def-mean) of $n$ [IID](independence.llms.md#def-iid) [random variables](random-variables.llms.md#def-random-variable) with [population mean](expectation.llms.md#def-expectation) $\mu$ and [standard deviation](variance-covariance.llms.md#def-sd) $\sigma\in (0, \infty)$. [Corollary: The standardized sample mean converges in distribution to a standard Gaussian random variable](limit-theorems.llms.md#cor-clt-in-distribution) gives the [limit in distribution](limit-theorems.llms.md#def-convergence-in-distribution) of the standardized sample mean. Multiply the standardized sample mean by the constant $\sigma$. If $X\sim {\operatorname{N}\mathopen{}\left(0, 1\right)\mathclose{}}$, then $\sigma X\sim {\operatorname{N}\mathopen{}\left(0, \sigma^2\right)\mathclose{}}$, as [Theorem: Gaussian distributions are closed under affine transformations](cumulative-distributions.llms.md#thm-normal-affine) shows. So [Lemma 3](#lem-indist-scale) gives:
>
> $$\sqrt{n}\,{\mathopen{}\left({{\bar{X}}_{n}} - \mu\right)\mathclose{}} \overset{\scriptstyle d}{\longrightarrow}{\operatorname{N}\mathopen{}\left(0, \sigma^2\right)\mathclose{}}
> \tag{14}$$

# 2 A function of an estimate

> **NOTE:**
>
> **Lemma 4 (The scaled change in a differentiable function is close to its derivative times the scaled error)**
>
> Let $X_1, X_2, \ldots$ be [random variables](random-variables.llms.md#def-random-variable), and let $\theta$ be a constant. Suppose that the scaled error $Z_n \stackrel{\text{def}}{=}\sqrt{n}\,(X_n - \theta)$ [converges in distribution](limit-theorems.llms.md#def-convergence-in-distribution) to a [continuous random variable](random-variables.llms.md#def-continuous-rv). Let $g$ be a [function](https://morrison-lab.github.io/mcs/chapters/functions.html#def-function) from the [real numbers](https://morrison-lab.github.io/mcs/chapters/sets.html#def-real-numbers) to the real numbers that is [differentiable at](https://morrison-lab.github.io/mds/calculus-derivatives.html#def-differentiable) $\theta$. Then the gap between the scaled change in $g$ and its [derivative](https://morrison-lab.github.io/mds/calculus-derivatives.html#def-derivative) $g'(\theta)$ times the scaled error $Z_n$ [converges in probability](limit-theorems.llms.md#def-convergence-in-probability) to $0$:
>
> $$\sqrt{n}\,(g(X_n) - g(\theta)) - g'(\theta) \, Z_n \overset{\scriptstyle p}{\longrightarrow}0
> \tag{15}$$

> **NOTE:**
>
> *Proof*. Let $h(t)$ be the [difference quotient](https://morrison-lab.github.io/mds/calculus-derivatives.html#def-difference-quotient) of $g$ between $\theta$ and $t$, minus the [derivative](https://morrison-lab.github.io/mds/calculus-derivatives.html#def-derivative) $g'(\theta)$:
>
> $$h(t) \stackrel{\text{def}}{=}
> \begin{cases}
> \dfrac{g(t) - g(\theta)}{t - \theta} - g'(\theta) & \text{if } t \ne \theta\\
> 0 & \text{if } t = \theta
> \end{cases}
> \tag{16}$$
>
> Then $g(t) - g(\theta) = \mathopen{}\left(g'(\theta) + h(t)\right)\mathclose{} (t - \theta)$ for every $t$. Put $X_n$ in place of $t$, and multiply by $\sqrt{n}$:
>
> $$\sqrt{n}\,(g(X_n) - g(\theta)) - g'(\theta) \, Z_n
> = h(X_n) \, Z_n
> \tag{17}$$
>
> It is enough to show that $h(X_n)$ [converges in probability](limit-theorems.llms.md#def-convergence-in-probability) to $0$. Then [Lemma 2](#lem-indist-times-small) shows that the right side of [Equation 17](#eq-delta-method-exact) does too.
>
> *The error approaches zero.* The error $X_n - \theta$ is $\frac{1}{\sqrt{n}}$ times $Z_n$. The first factor approaches $0$, so $X_n - \theta$ converges in probability to $0$, as [Lemma 2](#lem-indist-times-small) says.
>
> *The difference quotient approaches the derivative.* Take any $\varepsilon> 0$. The derivative is the [limit](https://morrison-lab.github.io/mds/calculus-derivatives.html#def-limit) of the difference quotient, so there is a number $\delta > 0$ with:
>
> $$\mathopen{}\left|h(t)\right|\mathclose{} < \varepsilon
> \quad \text{for every } t \in (\theta- \delta, \theta+ \delta)
> \tag{18}$$
>
> If $h(X_n)$ is at least $\varepsilon$ away from $0$, then $X_n$ is therefore outside that [interval](https://morrison-lab.github.io/mcs/chapters/subsets.html#def-interval), so [Theorem: An event has at least the probability of every event inside it](probability-basics.llms.md#thm-prob-monotone) gives:
>
> $$\begin{aligned}
> {\Pr\mathopen{}\left(\mathopen{}\left|h(X_n)\right|\mathclose{} \ge \varepsilon\right)\mathclose{}}
> &\le {\Pr\mathopen{}\left(\mathopen{}\left|X_n - \theta\right|\mathclose{} \ge \delta\right)\mathclose{}}
> && \text{(larger event)} \\
> &\to 0
> && \text{(convergence)}
> \end{aligned}
> \tag{19}$$

> **NOTE:**
>
> **Example 4 (For a square, the gap is the scaled error times the error)**
>
> Take $X_n$, $\theta$, and the scaled error $Z_n$ from [Lemma 4](#lem-delta-method-linear). Let $g(t) \stackrel{\text{def}}{=}t^2$, whose [derivative](https://morrison-lab.github.io/mds/calculus-derivatives.html#def-derivative) at $\theta$ is $2\theta$. The gap in [Equation 15](#eq-delta-method-linear) is:
>
> $$\begin{aligned}
> \sqrt{n}\,(X_n^2 - \theta^2) - 2\theta Z_n
> &= Z_n (X_n + \theta) - 2\theta Z_n
> && \text{(difference of squares)} \\
> &= (X_n - \theta) \, Z_n
> && \text{(collect terms)}
> \end{aligned}
> \tag{20}$$
>
> The scaled error $Z_n$ [converges in distribution](limit-theorems.llms.md#def-convergence-in-distribution) to a [continuous random variable](random-variables.llms.md#def-continuous-rv). The error $X_n - \theta$ is $\frac{1}{\sqrt{n}} Z_n$, which [converges in probability](limit-theorems.llms.md#def-convergence-in-probability) to $0$, as [Lemma 2](#lem-indist-times-small) says. As [Lemma 2](#lem-indist-times-small) also says, the product $(X_n - \theta) \, Z_n$ then converges in probability to $0$.

> **NOTE:**
>
> **Theorem 1 (Delta method: a function with a nonzero derivative turns a Gaussian limit into another Gaussian limit)**
>
> Let $X_1, X_2, \ldots$ be [random variables](random-variables.llms.md#def-random-variable), let $\theta$ be a [real number](https://morrison-lab.github.io/mcs/chapters/sets.html#def-real-numbers), and let $\sigma$ be a positive real number. Suppose that $\sqrt{n}\,(X_n - \theta) \overset{\scriptstyle d}{\longrightarrow}{\operatorname{N}\mathopen{}\left(0, \sigma^2\right)\mathclose{}}$. Let $g$ be a [function](https://morrison-lab.github.io/mcs/chapters/functions.html#def-function) from the real numbers to the real numbers that is [differentiable at](https://morrison-lab.github.io/mds/calculus-derivatives.html#def-differentiable) $\theta$ with a nonzero [derivative](https://morrison-lab.github.io/mds/calculus-derivatives.html#def-derivative) $g'(\theta)$. Then the scaled change in $g$ [converges in distribution](limit-theorems.llms.md#def-convergence-in-distribution) to a [Gaussian](random-variables.llms.md#def-normal) random variable, whose [variance](variance-covariance.llms.md#def-variance) is $\sigma^2$ times the [square](https://morrison-lab.github.io/mds/algebra-basics.html#def-square) of $g'(\theta)$ [\[1, Theorem 5.5.24\]](#ref-CaseBerg01), [\[2\]](#ref-wikipedia_delta_method):
>
> $$\sqrt{n}\,(g(X_n) - g(\theta)) \overset{\scriptstyle d}{\longrightarrow}{\operatorname{N}\mathopen{}\left(0, g'(\theta)^2 \, \sigma^2\right)\mathclose{}}
> \tag{21}$$

> **NOTE:**
>
> *Proof*. Split the scaled change in $g$ into two terms:
>
> $$\sqrt{n}\,(g(X_n) - g(\theta))
> = g'(\theta) \cdot \sqrt{n}\,(X_n - \theta) + R_n
> \tag{22}$$
>
> Here $R_n$ is the gap in [Lemma 4](#lem-delta-method-linear), which [converges in probability](limit-theorems.llms.md#def-convergence-in-probability) to $0$. Let $X\sim {\operatorname{N}\mathopen{}\left(0, \sigma^2\right)\mathclose{}}$. Since $g'(\theta)$ is not $0$, the first term [converges in distribution](limit-theorems.llms.md#def-convergence-in-distribution) to $g'(\theta) X$, as [Lemma 3](#lem-indist-scale) says. The [distribution](random-variables.llms.md#def-distribution) of $g'(\theta) X$ is ${\operatorname{N}\mathopen{}\left(0, g'(\theta)^2 \, \sigma^2\right)\mathclose{}}$, as [Theorem: Gaussian distributions are closed under affine transformations](cumulative-distributions.llms.md#thm-normal-affine) shows. Adding $R_n$ does not change the [limit in distribution](limit-theorems.llms.md#def-convergence-in-distribution), as [Lemma 1](#lem-indist-plus-small) says.

> **NOTE:**
>
> **Example 5 (The error of the estimated log-odds of an eight-cylinder car)**
>
> Draw $n$ cars from the [Auto data](limit-theorems.llms.md#exm-clt-auto) [at random](probability-basics.llms.md#def-random-choice), with replacement. Let ${{\bar{X}}_{n}}$ be the share of eight-cylinder cars among the draws, and let $\pi$ be their share in the data. The [log-odds](probability-basics.llms.md#def-log-odds) of a [probability](probability-basics.llms.md#def-probability) $t \in (0, 1)$ are $g(t) \stackrel{\text{def}}{=}{\operatorname{log}\mathopen{}\left\{\frac{t}{1 - t}\right\}\mathclose{}}$. A sample can have a share of $0$ or $1$, where the log-odds do not exist. Let $g(t) \stackrel{\text{def}}{=}0$ for those and every other [real number](https://morrison-lab.github.io/mcs/chapters/sets.html#def-real-numbers) $t$. Any other value gives the same [limit in distribution](limit-theorems.llms.md#def-convergence-in-distribution), because the [distribution](random-variables.llms.md#def-distribution) in [Equation 21](#eq-delta-method) depends on $g$ only through its [derivative](https://morrison-lab.github.io/mds/calculus-derivatives.html#def-derivative) at $\pi$. The calculations in the code use the value $0$.
>
> *The derivative.* For $t \in (0, 1)$:
>
> $$\begin{aligned}
> g'(t)
> &= \frac{\partial }{\partial t} \mathopen{}\left(\log t - {\operatorname{log}\mathopen{}\left\{1 - t\right\}\mathclose{}}\right)\mathclose{}
> && \text{(log of a quotient)} \\
> &= \frac{1}{t} + \frac{1}{1 - t}
> && \text{(derivatives of logs)} \\
> &= \frac{1}{t(1 - t)}
> && \text{(add)}
> \end{aligned}
> \tag{23}$$
>
> *The limit in distribution.* Each draw has a [Bernoulli distribution](random-variables.llms.md#def-bernoulli) with [variance](variance-covariance.llms.md#def-variance) $\pi(1 - \pi)$, so $\sqrt{n}\,{\mathopen{}\left({{\bar{X}}_{n}} - \pi\right)\mathclose{}} \overset{\scriptstyle d}{\longrightarrow}{\operatorname{N}\mathopen{}\left(0, \pi(1 - \pi)\right)\mathclose{}}$, as [Example 3](#exm-indist-scale) shows. The derivative at $\pi$ is not $0$, so [Theorem 1](#thm-delta-method) applies. The variance in [Equation 21](#eq-delta-method) is:
>
> $$\begin{aligned}
> g'(\pi)^2 \, \pi(1 - \pi)
> &= \frac{\pi(1 - \pi)}{\mathopen{}\left(\pi(1 - \pi)\right)\mathclose{}^2}
> && \text{(substitute)} \\
> &= \frac{1}{\pi(1 - \pi)}
> && \text{(cancel)}
> \end{aligned}
> \tag{24}$$
>
> Therefore:
>
> $$\sqrt{n}\,(g({{\bar{X}}_{n}}) - g(\pi))
> \overset{\scriptstyle d}{\longrightarrow}{\operatorname{N}\mathopen{}\left(0, \frac{1}{\pi(1 - \pi)}\right)\mathclose{}}
> \tag{25}$$
>
> *How good is the [Gaussian](random-variables.llms.md#def-normal) approximation?* The number of eight-cylinder cars among the draws has a [binomial distribution](distributions.llms.md#def-binomial), so the code can calculate the [CDF](cumulative-distributions.llms.md#def-cdf) of the standardized estimate $\sqrt{n\pi(1 - \pi)}\,(g({{\bar{X}}_{n}}) - g(\pi))$ without simulation. [Figure 1](#fig-delta-method-log-odds) compares it with the [standard Gaussian](random-variables.llms.md#def-std-normal) CDF.
>
> Show code
>
> ``` downlit
> auto <- readr::read_csv("data/auto.csv", show_col_types = FALSE)
> eight_share <- mean(auto$cylinders == 8)
> true_log_odds <- log(eight_share / (1 - eight_share))
>
> sizes <- c(20, 100, 500)
> # the possible values of the standardized estimate, and their probabilities
> log_odds_values <-
>   tibble::tibble(n = sizes) |>
>   dplyr::reframe(
>     .by = n,
>     count = 0:n,
>     probability = dbinom(count, n, eight_share),
>     share = count / n,
>     is_between = share > 0 & share < 1,
>     share_log_odds = log(share / (1 - share)),
>     estimate = dplyr::if_else(is_between, share_log_odds, 0),
>     scale = sqrt(n * eight_share * (1 - eight_share)),
>     z = scale * (estimate - true_log_odds)
>   )
> # one flat piece of the staircase per value; before the first value it is 0
> log_odds_pieces <-
>   log_odds_values |>
>   dplyr::arrange(n, z) |>
>   dplyr::mutate(
>     .by = n,
>     running_sum = cumsum(probability)
>   ) |>
>   dplyr::reframe(
>     .by = n,
>     cdf = c(0, running_sum),
>     from = c(-Inf, z),
>     to = c(z, Inf)
>   ) |>
>   dplyr::filter(from < to) |>
>   dplyr::mutate(dot_size = dplyr::if_else(n == 20, 1.5, 0.6))
> closed_ends <- dplyr::filter(log_odds_pieces, n < 500, from > -Inf)
> open_ends <- dplyr::filter(log_odds_pieces, n < 500, to < Inf)
> z_grid <- seq(-300, 300) / 100
> gaussian_cdf <-
>   tibble::tibble(z = z_grid) |>
>   dplyr::mutate(cdf = pnorm(z))
> z_limits <- c(-3, 3)
> z_label <- "Standardized log-odds (z)"
> cdf_label <- "Cumulative probability"
>
> log_odds_plot <-
>   log_odds_pieces |>
>   ggplot2::ggplot() +
>   ggplot2::aes(y = cdf) +
>   ggplot2::geom_line(
>     data = gaussian_cdf,
>     ggplot2::aes(x = z),
>     linetype = "dashed"
>   ) +
>   ggplot2::geom_segment(
>     ggplot2::aes(
>       x = from,
>       xend = to,
>       yend = cdf
>     )
>   ) +
>   ggplot2::geom_point(
>     data = closed_ends,
>     ggplot2::aes(
>       x = from,
>       size = dot_size
>     )
>   ) +
>   ggplot2::geom_point(
>     data = open_ends,
>     ggplot2::aes(
>       x = to,
>       size = dot_size
>     ),
>     shape = 21,
>     stroke = 0.3,
>     fill = "white"
>   ) +
>   ggplot2::facet_wrap(~n, labeller = ggplot2::label_both) +
>   ggplot2::scale_size_identity() +
>   ggplot2::coord_cartesian(xlim = z_limits) +
>   ggplot2::labs(
>     x = z_label,
>     y = cdf_label
>   )
>
> print(log_odds_plot)
> ```
>
> > **NOTE:**
> >
> > [![Three panels for 20, 100, and 500 draws. In each, flat steps follow a dashed S-shaped curve from 0 to 1. The steps are large for 20 draws, smaller for 100, and close to the curve for 500.](delta-method_files/figure-html/fig-delta-method-log-odds-1.png)](delta-method_files/figure-html/fig-delta-method-log-odds-1.png "Figure 1: CDFs of the standardized log-odds of eight-cylinder cars in n draws (solid), and the standard Gaussian CDF (dashed). At each jump, the closed dot is the value of the CDF; the dots are left out for n = 500")
> >
> > Figure 1: CDFs of the standardized log-odds of eight-cylinder cars in n draws (solid), and the standard Gaussian CDF (dashed). At each jump, the closed dot is the value of the CDF; the dots are left out for n = 500
>
> The share is $\pi\approx$ 0.26. The [standard deviation](variance-covariance.llms.md#def-sd) in [Equation 25](#eq-delta-method-log-odds), divided by $\sqrt{n}$, is $\frac{1}{\sqrt{n\pi(1 - \pi)}}$. At $n = 100$ it is 0.227, and the standard deviation of the estimate is 0.232. At $n = 500$ the two are 0.102 and 0.102.

> **NOTE:**
>
> **Exercise 1 (Find the limit in distribution of the estimated entropy of a coin)**
>
> A coin lands heads with [probability](probability-basics.llms.md#def-probability) $\pi\in (0, 1)$. The [entropy](entropy.llms.md#def-entropy) of one toss, with [natural logarithms](https://morrison-lab.github.io/mds/algebra-exponentials.html#def-natural-log), is $g(\pi)$, where:
>
> $$g(t) \stackrel{\text{def}}{=}-t \log t - (1 - t) {\operatorname{log}\mathopen{}\left\{1 - t\right\}\mathclose{}}
> \quad \text{for } t \in (0, 1)
> \tag{26}$$
>
> Let $g(t) \stackrel{\text{def}}{=}0$ for every other $t$. Toss the coin $n$ times, [independently](independence.llms.md#def-indpt), and let ${{\bar{X}}_{n}}$ be the share of heads. Suppose that $\pi\ne \frac{1}{2}$.
>
> Find the [limit in distribution](limit-theorems.llms.md#def-convergence-in-distribution) of $\sqrt{n}\,(g({{\bar{X}}_{n}}) - g(\pi))$.

> **NOTE:**
>
> *Solution 1*.
>
> *The [derivative](https://morrison-lab.github.io/mds/calculus-derivatives.html#def-derivative).* For $t \in (0, 1)$, the [product rule](https://morrison-lab.github.io/mds/calculus-derivatives.html#thm-product-rule) gives:
>
> $$\begin{aligned}
> g'(t)
> &= -\log t - 1 + {\operatorname{log}\mathopen{}\left\{1 - t\right\}\mathclose{}} + 1
> && \text{(product rule)} \\
> &= {\operatorname{log}\mathopen{}\left\{1 - t\right\}\mathclose{}} - \log t
> && \text{(cancel)} \\
> &= -{\operatorname{log}\mathopen{}\left\{\frac{t}{1 - t}\right\}\mathclose{}}
> && \text{(log of a quotient)}
> \end{aligned}
> \tag{27}$$
>
> The derivative is minus the [log-odds](probability-basics.llms.md#def-log-odds) of $t$. The log-odds are $0$ only at $t = \frac{1}{2}$, so $g'(\pi) \ne 0$.
>
> *The [limit in distribution](limit-theorems.llms.md#def-convergence-in-distribution).* Each toss has a [Bernoulli distribution](random-variables.llms.md#def-bernoulli) with [variance](variance-covariance.llms.md#def-variance) $\pi(1 - \pi)$, so $\sqrt{n}\,{\mathopen{}\left({{\bar{X}}_{n}} - \pi\right)\mathclose{}} \overset{\scriptstyle d}{\longrightarrow}{\operatorname{N}\mathopen{}\left(0, \pi(1 - \pi)\right)\mathclose{}}$, as [Example 3](#exm-indist-scale) shows. [Theorem 1](#thm-delta-method) then gives:
>
> $$\sqrt{n}\,(g({{\bar{X}}_{n}}) - g(\pi))
> \overset{\scriptstyle d}{\longrightarrow}{\operatorname{N}\mathopen{}\left(0, \pi(1 - \pi) \mathopen{}\left({\operatorname{log}\mathopen{}\left\{\frac{\pi}{1 - \pi}\right\}\mathclose{}}\right)\mathclose{}^2\right)\mathclose{}}
> \tag{28}$$
>
> [Figure 2](#fig-delta-method-entropy) shows what the delta method does: near $\pi$, it replaces the curve $g$ by its [tangent line](https://morrison-lab.github.io/mds/calculus-derivatives.html#def-tangent-line).
>
> Show code
>
> ``` downlit
> p_grid <- seq(1, 999) / 1000
> arch <-
>   tibble::tibble(p = p_grid) |>
>   dplyr::mutate(entropy = -p * log(p) - (1 - p) * log(1 - p))
> touching_points <- c(0.1, 0.5)
> touching <-
>   tibble::tibble(p = touching_points) |>
>   dplyr::mutate(
>     entropy = -p * log(p) - (1 - p) * log(1 - p),
>     slope = -log(p / (1 - p)),
>     from = p - 0.09,
>     to = p + 0.2,
>     entropy_from = entropy + slope * (from - p),
>     entropy_to = entropy + slope * (to - p)
>   )
> p_label <- "Probability of heads"
> entropy_label <- "Entropy"
>
> arch_plot <-
>   arch |>
>   ggplot2::ggplot() +
>   ggplot2::aes(
>     x = p,
>     y = entropy
>   ) +
>   ggplot2::geom_line() +
>   ggplot2::geom_segment(
>     data = touching,
>     ggplot2::aes(
>       x = from,
>       xend = to,
>       y = entropy_from,
>       yend = entropy_to
>     ),
>     linetype = "dashed"
>   ) +
>   ggplot2::geom_point(
>     data = touching,
>     size = 2
>   ) +
>   ggplot2::labs(
>     x = p_label,
>     y = entropy_label
>   )
>
> print(arch_plot)
> ```
>
> > **NOTE:**
> >
> > [![An arch that is 0 at both ends and highest at 0.5, where it is about 0.69. A dashed line touches the arch at 0.1 and rises steeply. A level dashed line touches the top of the arch at 0.5.](delta-method_files/figure-html/fig-delta-method-entropy-1.png)](delta-method_files/figure-html/fig-delta-method-entropy-1.png "Figure 2: The entropy of a coin (solid) for each probability of heads, with its tangent lines (dashed) at the probabilities 0.1 and 0.5")
> >
> > Figure 2: The entropy of a coin (solid) for each probability of heads, with its tangent lines (dashed) at the probabilities 0.1 and 0.5

> **NOTE:**
>
> **Corollary 1 (The scaled error of the estimated entropy of an unfair coin converges in distribution to a Gaussian random variable)**
>
> Let an unfair coin land heads with [probability](probability-basics.llms.md#def-probability) $\pi\in (0, 1)$, so that $\pi\ne \frac{1}{2}$. Toss the coin $n$ times, [independently](independence.llms.md#def-indpt), and let ${{\bar{X}}_{n}}$ be the share of heads. Let $g(t)$ be the [entropy](entropy.llms.md#def-entropy) in [Equation 26](#eq-delta-method-entropy-function) for $t \in (0, 1)$, and let $g(t) \stackrel{\text{def}}{=}0$ for every other [real number](https://morrison-lab.github.io/mcs/chapters/sets.html#def-real-numbers) $t$. Then $\sqrt{n}\,(g({{\bar{X}}_{n}}) - g(\pi))$ [converges in distribution](limit-theorems.llms.md#def-convergence-in-distribution) to a [Gaussian](random-variables.llms.md#def-normal) [random variable](random-variables.llms.md#def-random-variable):
>
> $$\sqrt{n}\,(g({{\bar{X}}_{n}}) - g(\pi))
> \overset{\scriptstyle d}{\longrightarrow}{\operatorname{N}\mathopen{}\left(0, \pi(1 - \pi) \mathopen{}\left({\operatorname{log}\mathopen{}\left\{\frac{\pi}{1 - \pi}\right\}\mathclose{}}\right)\mathclose{}^2\right)\mathclose{}}
> \tag{29}$$

> **NOTE:**
>
> *Proof*. Each toss has a [Bernoulli distribution](random-variables.llms.md#def-bernoulli) with [variance](variance-covariance.llms.md#def-variance) $\pi(1 - \pi)$. Hence $\sqrt{n}\,{\mathopen{}\left({{\bar{X}}_{n}} - \pi\right)\mathclose{}} \overset{\scriptstyle d}{\longrightarrow}{\operatorname{N}\mathopen{}\left(0, \pi(1 - \pi)\right)\mathclose{}}$, as [Example 3](#exm-indist-scale) shows. The [product rule](https://morrison-lab.github.io/mds/calculus-derivatives.html#thm-product-rule), applied to each term of [Equation 26](#eq-delta-method-entropy-function), gives the [derivative](https://morrison-lab.github.io/mds/calculus-derivatives.html#def-derivative) at $\pi$:
>
> $$\begin{aligned}
> g'(\pi)
> &= -(\log \pi+ 1) + ({\operatorname{log}\mathopen{}\left\{1 - \pi\right\}\mathclose{}} + 1)
> && \text{(product rule)} \\
> &= -{\operatorname{log}\mathopen{}\left\{\frac{\pi}{1 - \pi}\right\}\mathclose{}}
> && \text{(log of a quotient)}
> \end{aligned}
> \tag{30}$$
>
> Since $\pi\ne \frac{1}{2}$, the [ratio](https://morrison-lab.github.io/mds/algebra-sums.html#def-ratio) $\frac{\pi}{1 - \pi}$ is not $1$, so $g'(\pi) \ne 0$. The claim follows from [Theorem 1](#thm-delta-method) with $\theta= \pi$ and $\sigma^2= \pi(1 - \pi)$.

> **NOTE:**
>
> **Example 6 (The estimated entropy of a coin that lands heads one time in ten)**
>
> Let the [probability](probability-basics.llms.md#def-probability) of heads be $\pi= 0.1$. The [variance](variance-covariance.llms.md#def-variance) in [Equation 29](#eq-estimated-entropy-limit) is $0.1 \cdot 0.9 \cdot \mathopen{}\left(\log 9\right)\mathclose{}^2$, because ${\operatorname{log}\mathopen{}\left\{\frac{0.1}{0.9}\right\}\mathclose{}} = -\log 9$. Its [square root](https://morrison-lab.github.io/mds/algebra-basics.html#def-square-root) times $\frac{1}{\sqrt{n}}$ approximates the [standard deviation](variance-covariance.llms.md#def-sd) of the estimated [entropy](entropy.llms.md#def-entropy). The code compares this approximation with the exact standard deviation, which it calculates from the [binomial distribution](distributions.llms.md#def-binomial) of the number of heads:
>
> Show code
>
> ``` downlit
> heads_probability <- 0.1
> toss_counts <- c(10, 100, 1000)
> entropy_errors <-
>   tibble::tibble(n = toss_counts) |>
>   dplyr::reframe(
>     .by = n,
>     heads = 0:n,
>     share = heads / n,
>     entropy = dplyr::if_else(
>       share > 0 & share < 1,
>       -share * log(share) - (1 - share) * log(1 - share),
>       0
>     ),
>     probability = dbinom(heads, n, heads_probability)
>   ) |>
>   dplyr::summarize(
>     .by = n,
>     center = sum(probability * entropy),
>     variance = sum(probability * (entropy - center)^2)
>   ) |>
>   dplyr::mutate(
>     exact = sqrt(variance),
>     approximate = sqrt(0.1 * 0.9 / n) * log(9)
>   ) |>
>   dplyr::select(n, exact, approximate)
> entropy_errors
> ```

# 3 A derivative of zero

> **NOTE:**
>
> **Example 7 (For a fair coin, the scaled error of the estimated entropy converges in probability to zero)**
>
> [Exercise 1](#exr-delta-method-entropy) leaves out the fair coin, where $\pi= \frac{1}{2}$. Take that case here, with the same $g$ and ${{\bar{X}}_{n}}$. The [derivative](https://morrison-lab.github.io/mds/calculus-derivatives.html#def-derivative) $g'(\pi)$ is then $0$. So [Theorem 1](#thm-delta-method) does not apply. The scaled error $\sqrt{n}\,{\mathopen{}\left({{\bar{X}}_{n}} - \pi\right)\mathclose{}}$ still [converges in distribution](limit-theorems.llms.md#def-convergence-in-distribution) to a [Gaussian](random-variables.llms.md#def-normal) [random variable](random-variables.llms.md#def-random-variable), as [Example 3](#exm-indist-scale) shows, so [Lemma 4](#lem-delta-method-linear) applies. The second term in [Equation 15](#eq-delta-method-linear) is $0$, so $\sqrt{n}\,(g({{\bar{X}}_{n}}) - g(\pi))$ [converges in probability](limit-theorems.llms.md#def-convergence-in-probability) to $0$. The code calculates the [probability](probability-basics.llms.md#def-probability) that $\sqrt{n}\,(g({{\bar{X}}_{n}}) - g(\pi))$ is at least $0.1$ away from $0$:
>
> Show code
>
> ``` downlit
> tosses <- c(10, 100, 1000)
> fair_coin <-
>   tibble::tibble(n = tosses) |>
>   dplyr::reframe(
>     .by = n,
>     heads = 0:n,
>     share = heads / n,
>     entropy = dplyr::if_else(
>       share > 0 & share < 1,
>       -share * log(share) - (1 - share) * log(1 - share),
>       0
>     ),
>     scaled_error = sqrt(n) * (entropy - log(2)),
>     is_far = abs(scaled_error) >= 0.1,
>     probability = dbinom(heads, n, 0.5)
>   ) |>
>   dplyr::summarize(
>     .by = n,
>     far_from_zero = sum(probability[is_far])
>   )
> fair_coin
> ```
>
> The probability falls from 0.34 at 10 tosses to 0.01 at 1000 tosses.

# References

\[1\]

G. Casella and R. Berger, *Statistical inference*, 2nd ed. Cengage Learning, 2002. Available: <https://www.cengage.com/c/statistical-inference-2e-casella-berger/9780534243128/>

\[2\]

Wikipedia contributors, “Delta method — Wikipedia, the free encyclopedia.” 2026. Available: <https://en.wikipedia.org/wiki/Delta_method>

Back to top
