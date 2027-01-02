# Cross-entropy and Kullback-Leibler divergence

Code

- [Show All Code](javascript:void(0))

- [Hide All Code](javascript:void(0))

- 

  ------------------------------------------------------------------------

- [View Source](javascript:void(0))

Published

Last modified: 2027-01-01 17:08:53 (PST)

# 1 Surprisal under another distribution

> **NOTE:**
>
> **Definition 1 (Surprisal under a mass function or density)** Let $X$ be a [random variable](random-variables.llms.md#def-random-variable), and let $q$ be a [probability mass function](random-variables.llms.md#def-pmf) or [density](random-variables.llms.md#def-pdf) on the possible values of $X$. The **surprisal under** $q$ of a possible value $x$ of $X$ is
>
> $${\mathbb{s}_{q}\mathopen{}\left(x\right)\mathclose{}} \stackrel{\text{def}}{=}-\log q(x),$$
>
> with $-\log 0 \stackrel{\text{def}}{=}\infty$. It is the [surprisal](entropy.llms.md#def-surprisal) (or its [continuous](entropy.llms.md#def-surprisal-continuous) form) that $x$ would have if $q$ were the [mass function](random-variables.llms.md#def-pmf) or density of $X$, whether or not it is. Evaluating ${\mathbb{s}_{q}\mathopen{}\left(\cdot\right)\mathclose{}}$ at $X$ itself gives the [random variable](random-variables.llms.md#def-random-variable) ${\mathbb{s}_{q}\mathopen{}\left(X\right)\mathclose{}}$, whose value is ${\mathbb{s}_{q}\mathopen{}\left(x\right)\mathclose{}}$ when $X = x$.

> **NOTE:**
>
> **Example 1 (Surprisal of a fair coin’s values under a biased coin’s mass function)**
>
> Let $X$ be a fair coin flip, with $X = 1$ for heads and $X = 0$ for tails, so $X$ has [mass function](random-variables.llms.md#def-pmf) $p$ with $p(1) = p(0) = \tfrac{1}{2}$. Let $q$ be the mass function of the biased coin in [Example: Surprisal of the values of a biased coin flip](entropy.llms.md#exm-surprisal-coin), with $q(1) = \tfrac{1}{4}$ and $q(0) = \tfrac{3}{4}$. Using [logarithms](https://morrison-lab.github.io/mds/algebra-exponentials.html#def-logarithm) to [base](https://morrison-lab.github.io/mds/algebra-basics.html#def-power-base) 2, so that [surprisal](entropy.llms.md#def-surprisal) is measured in [bits](https://morrison-lab.github.io/itds/entropy.html#def-bit), the [surprisal under](#def-surprisal-under) $q$ of the two values is
>
> $$\begin{aligned}
> {\mathbb{s}_{q}\mathopen{}\left(1\right)\mathclose{}} &= -\log_2 \tfrac{1}{4} = 2 \text{ bits}, \\
> {\mathbb{s}_{q}\mathopen{}\left(0\right)\mathclose{}} &= -\log_2 \tfrac{3}{4} \approx 0.415 \text{ bits},
> \end{aligned}$$
>
> while their surprisal under $p$ is ${\mathbb{s}_{p}\mathopen{}\left(1\right)\mathclose{}} = {\mathbb{s}_{p}\mathopen{}\left(0\right)\mathclose{}} = -\log_2 \tfrac{1}{2} = 1$ bit. The surprisal under $q$ of each value depends only on $q$. The mass function $p$ of $X$ enters only through how often ${\mathbb{s}_{q}\mathopen{}\left(X\right)\mathclose{}}$ takes each of its two values, $2$ bits and about $0.415$ bits, which here is with [probability](probability-basics.llms.md#def-probability) $\tfrac{1}{2}$ each.

# 2 Cross-entropy

> **NOTE:**
>
> **Definition 2 (Cross-entropy)** Let $X$ be a [random variable](random-variables.llms.md#def-random-variable) with [probability mass function](random-variables.llms.md#def-pmf) or [density](random-variables.llms.md#def-pdf) $p$, and let $q$ be a [mass function](random-variables.llms.md#def-pmf) or density on the same values. The **cross-entropy** of $q$ relative to $p$ [\[1\]](#ref-wikipedia_cross_entropy) is the [expectation](expectation.llms.md#def-expectation), when $X$ has [distribution](random-variables.llms.md#def-distribution) $p$, of the [surprisal under](#def-surprisal-under) $q$ of $X$:
>
> $${\mathbb{H}\mathopen{}\left(p, q\right)\mathclose{}} \stackrel{\text{def}}{=}{\mathbb{E}_{X \sim p}\mathopen{}\left[{\mathbb{s}_{q}\mathopen{}\left(X\right)\mathclose{}}\right]\mathclose{}}.$$
>
> The subscript $X \sim p$ records that $p$ is the distribution of $X$ in the expectation. Since ${\mathbb{s}_{q}\mathopen{}\left(x\right)\mathclose{}} = \infty$ when $q(x) = 0$, the cross-entropy is infinite when $\mathbb{P}(q(X) = 0) > 0$.

> **NOTE:**
>
> **Exercise 1 (Mass function of the negative log probability for two mass functions)** Let $X$ have [probability mass function](random-variables.llms.md#def-pmf) $p = (\tfrac{1}{2}, \tfrac{1}{4}, \tfrac{1}{4})$ on ${\mathopen{}\left\{1, 2, 3\right\}\mathclose{}}$, and let $q = (\tfrac{1}{4}, \tfrac{1}{2}, \tfrac{1}{4})$ be another probability mass function on ${\mathopen{}\left\{1, 2, 3\right\}\mathclose{}}$. Write $q_X$ for the [random variable](random-variables.llms.md#def-random-variable) that equals $q_k$ when $X = k$.
>
> Find the probability mass function of $Y = -\log_2 q_X$.

> **NOTE:**
>
> *Solution 1*. The variable $Y$ equals $-\log_2 \tfrac{1}{4} = 2$ when $X \in {\mathopen{}\left\{1, 3\right\}\mathclose{}}$, and $-\log_2 \tfrac{1}{2} = 1$ when $X = 2$. So $\mathbb{P}(Y = 2) = p_1 + p_3 = \tfrac{3}{4}$ and $\mathbb{P}(Y = 1) = p_2 = \tfrac{1}{4}$.

> **NOTE:**
>
> **Exercise 2 (Expected negative log probability for two mass functions)** Using the [mass function](random-variables.llms.md#def-pmf) of $Y = -\log_2 q_X$ from [Exercise 1](#exr-cross-entropy-numeric-pmf), compute ${\mathbb{E}\mathopen{}\left[Y\right]\mathclose{}}$.

> **NOTE:**
>
> *Solution 2*. From the [mass function](random-variables.llms.md#def-pmf) in [Solution 1](#sol-cross-entropy-numeric-pmf),
>
> $$\begin{aligned}
> {\mathbb{E}\mathopen{}\left[Y\right]\mathclose{}}
> &= 2 \cdot\tfrac{3}{4} + 1 \cdot\tfrac{1}{4} \\
> &= \tfrac{7}{4}.
> \end{aligned}$$

> **NOTE:**
>
> **Exercise 3 (Cross-entropy of two mass functions from the definition)** Let $p = (\tfrac{1}{2}, \tfrac{1}{4}, \tfrac{1}{4})$ and $q = (\tfrac{1}{4}, \tfrac{1}{2}, \tfrac{1}{4})$ be [probability mass functions](random-variables.llms.md#def-pmf) on ${\mathopen{}\left\{1, 2, 3\right\}\mathclose{}}$.
>
> Compute the [cross-entropy](#def-cross-entropy) ${\mathbb{H}\mathopen{}\left(p, q\right)\mathclose{}}$ in [bits](https://morrison-lab.github.io/itds/entropy.html#def-bit) from its [definition](https://morrison-lab.github.io/mcs/chapters/direct-proof.html#def-definition).

> **NOTE:**
>
> *Solution 3*. Let $X$ have [mass function](random-variables.llms.md#def-pmf) $p$. The [definition](https://morrison-lab.github.io/mcs/chapters/direct-proof.html#def-definition) gives the [cross-entropy](#def-cross-entropy) as an [expectation](expectation.llms.md#def-expectation), and [LOTUS](expectation.llms.md#thm-lotus) turns that expectation into a [sum](https://morrison-lab.github.io/mds/algebra-sums.html#def-summation) over the three [outcomes](probability-basics.llms.md#def-experiment-outcome):
>
> $$\begin{aligned}
> {\mathbb{H}\mathopen{}\left(p, q\right)\mathclose{}}
> &= {\mathbb{E}_{X \sim p}\mathopen{}\left[{\mathbb{s}_{q}\mathopen{}\left(X\right)\mathclose{}}\right]\mathclose{}} && \text{(definition of cross-entropy)} \\
> &= {\mathbb{E}_{X \sim p}\mathopen{}\left[-\log_2 q(X)\right]\mathclose{}} && \text{(definition of surprisal, in bits)} \\
> &= \sum_{k=1}^{3} p_k \cdot\mathopen{}\left(-\log_2 q_k\right)\mathclose{} && \text{(LOTUS)} \\
> &= -\tfrac{1}{2} \log_2 \tfrac{1}{4} - \tfrac{1}{4} \log_2 \tfrac{1}{2} - \tfrac{1}{4} \log_2 \tfrac{1}{4} && \text{(values of } p \text{ and } q \text{)} \\
> &= \tfrac{1}{2} \cdot 2 + \tfrac{1}{4} \cdot 1 + \tfrac{1}{4} \cdot 2 && \text{(logarithms to base 2)} \\
> &= \tfrac{7}{4} \text{ bits}. && \text{(arithmetic)}
> \end{aligned}
> \tag{1}$$

> **NOTE:**
>
> **Exercise 4 (Cross-entropy and the expected negative log probability)** Compare your value of ${\mathbb{H}\mathopen{}\left(p, q\right)\mathclose{}}$ from [Exercise 3](#exr-cross-entropy-numeric-definition) with your value of ${\mathbb{E}\mathopen{}\left[-\log_2 q_X\right]\mathclose{}}$ from [Exercise 2](#exr-cross-entropy-numeric-expectation), where $X$ has [probability mass function](random-variables.llms.md#def-pmf) $p$.

> **NOTE:**
>
> *Solution 4*. The [cross-entropy](#def-cross-entropy) equals ${\mathbb{E}\mathopen{}\left[-\log_2 q_X\right]\mathclose{}}$. The two calculations group the same three terms differently: the [expectation](expectation.llms.md#def-expectation) first combines [outcomes](probability-basics.llms.md#def-experiment-outcome) 1 and 3, which have the same value of $-\log_2 q_X$.

> **NOTE:**
>
> **Exercise 5 (Cross-entropy as a sum when** $q$ is positive where $p$ is) Let $p$ and $q$ be [probability mass functions](random-variables.llms.md#def-pmf) on ${\mathopen{}\left\{1, \ldots, K\right\}\mathclose{}}$ with $q_k > 0$ whenever $p_k > 0$. Let $X$ have [mass function](random-variables.llms.md#def-pmf) $p$, and write $q_X$ for the [random variable](random-variables.llms.md#def-random-variable) that equals $q_k$ when $X = k$. Show that the [cross-entropy](#def-cross-entropy), the [expectation](expectation.llms.md#def-expectation) ${\mathbb{E}\mathopen{}\left[-\log q_X\right]\mathclose{}}$, equals $-\sum_{k=1}^{K} p_k \log q_k$.

> **NOTE:**
>
> *Solution 5*.
>
> Let $g(k) \stackrel{\text{def}}{=}-\log q_k$, so that $-\log q_X = g(X)$. Since $q_k > 0$ whenever $p_k > 0$, $g(k)$ is a [real number](https://morrison-lab.github.io/mcs/chapters/sets.html#def-real-numbers) for every value $k$ that $X$ takes with positive [probability](probability-basics.llms.md#def-probability). By [LOTUS](expectation.llms.md#thm-lotus),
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
> The last line adds the terms with $p_k = 0$, which are $0$ by the convention in [Theorem 1](#thm-cross-entropy-discrete).

> **NOTE:**
>
> **Exercise 6 (Cross-entropy when** $q$ gives zero probability to a possible outcome) Let $p$ and $q$ be [probability mass functions](random-variables.llms.md#def-pmf) on ${\mathopen{}\left\{1, \ldots, K\right\}\mathclose{}}$ with $q_k = 0$ for some $k$ with $p_k > 0$. Let $X$ have [mass function](random-variables.llms.md#def-pmf) $p$, and write $q_X$ for the [random variable](random-variables.llms.md#def-random-variable) that equals $q_k$ when $X = k$.
>
> Find the [cross-entropy](#def-cross-entropy) ${\mathbb{H}\mathopen{}\left(p, q\right)\mathclose{}}$.

> **NOTE:**
>
> *Solution 6*. By [Definition 2](#def-cross-entropy), ${\mathbb{H}\mathopen{}\left(p, q\right)\mathclose{}} = \infty$.

> **NOTE:**
>
> **Exercise 7 (Expected negative log probability when** $q$ gives zero probability to a possible outcome) In the setting of [Exercise 6](#exr-cross-entropy-infinite-expectation), find the [expectation](expectation.llms.md#def-expectation) ${\mathbb{E}\mathopen{}\left[-\log q_X\right]\mathclose{}}$.

> **NOTE:**
>
> *Solution 7*. Here $-\log q_X \ge 0$ always, and $-\log q_X = \infty$ with [probability](probability-basics.llms.md#def-probability) at least $p_k > 0$, so ${\mathbb{E}\mathopen{}\left[-\log q_X\right]\mathclose{}} = \infty$.

> **NOTE:**
>
> **Theorem 1 (Cross-entropy of two mass functions)**
>
> Let $p$ and $q$ be [probability mass functions](random-variables.llms.md#def-pmf) on ${\mathopen{}\left\{1, \ldots, K\right\}\mathclose{}}$, with $p_k$ and $q_k$ the [probabilities](probability-basics.llms.md#def-probability) of [outcome](probability-basics.llms.md#def-experiment-outcome) $k$. Then the [cross-entropy](#def-cross-entropy) is
>
> $${\mathbb{H}\mathopen{}\left(p, q\right)\mathclose{}} = -\sum_{k=1}^{K} p_k \log q_k.$$
>
> A term with $p_k = 0$ is taken to be $0$ whatever $q_k$ is, as for [entropy](entropy.llms.md#thm-entropy-discrete).

> **NOTE:**
>
> *Proof*. Let $X$ have [mass function](random-variables.llms.md#def-pmf) $p$, and let $g(k) \stackrel{\text{def}}{=}-\log q_k$, so that $-\log q(X) = g(X)$. First suppose $q_k > 0$ whenever $p_k > 0$. Then $g(k)$ is a [real number](https://morrison-lab.github.io/mcs/chapters/sets.html#def-real-numbers) for every value $k$ that $X$ takes with positive [probability](probability-basics.llms.md#def-probability), and [LOTUS](expectation.llms.md#thm-lotus) gives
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
> **Theorem 2 (Cross-entropy of two densities)**
>
> Let $X$ be a [continuous random variable](random-variables.llms.md#def-continuous-rv) with [density](random-variables.llms.md#def-pdf) $p$ on its [range](random-variables.llms.md#def-range) $\mathcal{R}(X)$, and let $q$ be a density on $\mathcal{R}(X)$. Then the [cross-entropy](#def-cross-entropy) is
>
> $${\mathbb{H}\mathopen{}\left(p, q\right)\mathclose{}} = -\int_{x \in \mathcal{R}(X)} p(x) \log q(x) \, dx
> \tag{2}$$
>
> The [integrand](https://morrison-lab.github.io/mds/calculus-integration.html#def-integrand) is taken to be $0$ where $p(x) = 0$. If the [event](probability-basics.llms.md#def-event) ${\mathopen{}\left\{q(X) = 0\right\}\mathclose{}}$ has a positive [probability](probability-basics.llms.md#def-probability) ${\Pr\mathopen{}\left(q(X) = 0\right)\mathclose{}}$, both sides are $\infty$.

> **NOTE:**
>
> *Proof*. Let $g(x) \stackrel{\text{def}}{=}-\log q(x)$, so that $-\log q(X) = g(X)$. Then [LOTUS](expectation.llms.md#thm-lotus) gives
>
> $$\begin{aligned}
> {\mathbb{H}\mathopen{}\left(p, q\right)\mathclose{}}
> &= {\mathbb{E}\mathopen{}\left[g(X)\right]\mathclose{}} && \text{(definition)} \\
> &= \int_{x \in \mathcal{R}(X)} g(x) \cdot p(x) \, dx && \text{(LOTUS)} \\
> &= -\int_{x \in \mathcal{R}(X)} p(x) \log q(x) \, dx && \text{(definition of } g \text{)}
> \end{aligned}
> \tag{3}$$
>
> Now suppose $\mathbb{P}(q(X) = 0) > 0$. Then $-\log q(X) \ge 0$, and $-\log q(X) = \infty$ with positive [probability](probability-basics.llms.md#def-probability), so ${\mathbb{H}\mathopen{}\left(p, q\right)\mathclose{}} = \infty$. The [integrand](https://morrison-lab.github.io/mds/calculus-integration.html#def-integrand) $-p(x) \log q(x)$ is $\infty$ wherever $q(x) = 0$ and $p(x) > 0$, which is a region of positive probability under $p$, and it is never $-\infty$, so the right side is also $\infty$.

> **NOTE:**
>
> **Example 2 (Cross-entropy of two densities on the unit interval)**
>
> Let $p(x) = 1$ and $q(x) = 2x$ for $x \in (0, 1)$ be [densities](random-variables.llms.md#def-pdf). By [Theorem 2](#thm-cross-entropy-continuous), using the [natural logarithm](https://morrison-lab.github.io/mds/algebra-exponentials.html#def-natural-log),
>
> $$\begin{aligned}
> {\mathbb{H}\mathopen{}\left(p, q\right)\mathclose{}}
> &= -\int_0^1 \log (2x) \, dx
> && \text{(cross-entropy of two densities)} \\
> &= -\log 2 - \int_0^1 \log x \, dx
> && \text{(logarithm of a product)} \\
> &= -\log 2 + 1
> && \text{(antiderivative } x \log x - x \text{)} \\
> &\approx 0.307 \text{ nats}
> && \text{(evaluate)}
> \end{aligned}
> \tag{4}$$

> **NOTE:**
>
> **Theorem 3 (Cross-entropy of two mass functions is nonnegative)** Let $X$ be a [discrete random variable](random-variables.llms.md#def-discrete-rv) with [probability mass function](random-variables.llms.md#def-pmf) $p$, and let $q$ be a [mass function](random-variables.llms.md#def-pmf) on the same values. Then the [cross-entropy](#def-cross-entropy) of $q$ relative to $p$ is nonnegative:
>
> $${\mathbb{H}\mathopen{}\left(p, q\right)\mathclose{}} \ge 0. \tag{5}$$

> **NOTE:**
>
> *Proof*. For each value $x$ of $X$, the [mass function](random-variables.llms.md#def-pmf) $q$ satisfies $q(x) \le 1$, so $\log q(x) \le 0$. Hence the [surprisal under](#def-surprisal-under) $q$ of $x$, ${\mathbb{s}_{q}\mathopen{}\left(x\right)\mathclose{}} = -\log q(x)$, is nonnegative, and it is $\infty$ when $q(x) = 0$. A nonnegative [random variable](random-variables.llms.md#def-random-variable) has a nonnegative [expectation](expectation.llms.md#def-expectation), so ${\mathbb{H}\mathopen{}\left(p, q\right)\mathclose{}} = {\mathbb{E}_{X \sim p}\mathopen{}\left[{\mathbb{s}_{q}\mathopen{}\left(X\right)\mathclose{}}\right]\mathclose{}} \ge 0$.

> **NOTE:**
>
> **Example 3 (Cross-entropy of two densities can be negative)**
>
> The [proof](https://morrison-lab.github.io/mcs/chapters/direct-proof.html#def-proof) of [Theorem 3](#thm-cross-entropy-discrete-nonnegative) uses $q(x) \le 1$, which holds for a [mass function](random-variables.llms.md#def-pmf) but not for a [density](random-variables.llms.md#def-pdf). For a [counterexample](https://morrison-lab.github.io/mcs/chapters/predicates-quantifiers.html#def-counterexample), halve the [interval](https://morrison-lab.github.io/mcs/chapters/subsets.html#def-interval) in [Example 2](#exm-cross-entropy-continuous): let $p(x) = 2$ and $q(x) = 8x$ for $x \in (0, \tfrac{1}{2})$. Both $p$ and $q$ are densities, because neither is ever negative, and the [integral](https://morrison-lab.github.io/mds/measures-integrals.html#def-integral) of each one is $1$:
>
> $$\begin{aligned}
> \int_0^{1/2} 2 \, dx
> &= 1
> && \text{(integral of a constant)} \\
> \int_0^{1/2} 8x \, dx
> &= 4 \cdot\mathopen{}\left(\tfrac{1}{2}\right)\mathclose{}^2
> && \text{(antiderivative } 4x^2 \text{)} \\
> &= 1
> && \text{(evaluate)}
> \end{aligned}
> \tag{6}$$
>
> An [antiderivative](https://morrison-lab.github.io/mds/calculus-integration.html#def-antiderivative) of $\log x$ is $x \log x - x$, which [tends to](https://morrison-lab.github.io/mds/calculus-derivatives.html#def-limit) $0$ as $x$ decreases to $0$. So:
>
> $$\begin{aligned}
> \int_0^{1/2} \log x \, dx
> &= \tfrac{1}{2} \log \tfrac{1}{2} - \tfrac{1}{2}
> && \text{(antiderivative)} \\
> &= -\tfrac{1}{2} \log 2 - \tfrac{1}{2}
> && \text{(} \log \tfrac{1}{2} = -\log 2 \text{)}
> \end{aligned}
> \tag{7}$$
>
> By [Theorem 2](#thm-cross-entropy-continuous), using the [natural logarithm](https://morrison-lab.github.io/mds/algebra-exponentials.html#def-natural-log),
>
> $$\begin{aligned}
> {\mathbb{H}\mathopen{}\left(p, q\right)\mathclose{}}
> &= -\int_0^{1/2} 2 \log (8x) \, dx
> && \text{(cross-entropy of two densities)} \\
> &= -\log 8 - 2 \int_0^{1/2} \log x \, dx
> && \text{(logarithm of a product)} \\
> &= -3 \log 2 + \mathopen{}\left(\log 2 + 1\right)\mathclose{}
> && \text{(integral of } \log x \text{)} \\
> &= 1 - 2 \log 2
> && \text{(add)} \\
> &\approx -0.386 \text{ nats}
> && \text{(evaluate)}
> \end{aligned}
> \tag{8}$$
>
> This [cross-entropy](#def-cross-entropy) is negative because $q(x) > 1$ for $x > \tfrac{1}{8}$, where the [surprisal under](#def-surprisal-under) $q$ of $x$ is negative. The value $1 - 2 \log 2$ is $\log 2$ less than the value $1 - \log 2$ in [Example 2](#exm-cross-entropy-continuous). Halving the interval reduces the [entropy](entropy.llms.md#def-entropy) of $p$ by the same amount $\log 2$, as [Example: Rescaling and shifting a uniform random variable](entropy.llms.md#exm-entropy-rescaled-uniform) shows for a rescaled uniform [random variable](random-variables.llms.md#def-random-variable).

> **NOTE:**
>
> **Exercise 8 (Cross-entropy of a mass function with itself)** Let $p = (\tfrac{1}{2}, \tfrac{1}{4}, \tfrac{1}{4})$ be a [probability mass function](random-variables.llms.md#def-pmf) on ${\mathopen{}\left\{1, 2, 3\right\}\mathclose{}}$. Compute the [cross-entropy](#def-cross-entropy) ${\mathbb{H}\mathopen{}\left(p, p\right)\mathclose{}}$ in [bits](https://morrison-lab.github.io/itds/entropy.html#def-bit).

> **NOTE:**
>
> *Solution 8*. By [Theorem 1](#thm-cross-entropy-discrete) with $q = p$,
>
> $$\begin{aligned}
> {\mathbb{H}\mathopen{}\left(p, p\right)\mathclose{}}
> &= -\tfrac{1}{2} \log_2 \tfrac{1}{2} - \tfrac{1}{4} \log_2 \tfrac{1}{4} - \tfrac{1}{4} \log_2 \tfrac{1}{4} \\
> &= \tfrac{1}{2} \cdot 1 + \tfrac{1}{4} \cdot 2 + \tfrac{1}{4} \cdot 2 \\
> &= \tfrac{3}{2} \text{ bits}.
> \end{aligned}
> \tag{9}$$

> **NOTE:**
>
> **Exercise 9 (Entropy of a random variable with a given mass function)** Let $X$ be a [discrete random variable](random-variables.llms.md#def-discrete-rv) with [probability mass function](random-variables.llms.md#def-pmf) $p = (\tfrac{1}{2}, \tfrac{1}{4}, \tfrac{1}{4})$ on ${\mathopen{}\left\{1, 2, 3\right\}\mathclose{}}$.
>
> Compute the [entropy](entropy.llms.md#def-entropy) ${\mathbb{H}\mathopen{}\left(X\right)\mathclose{}}$ in [bits](https://morrison-lab.github.io/itds/entropy.html#def-bit) from its [definition](https://morrison-lab.github.io/mcs/chapters/direct-proof.html#def-definition).

> **NOTE:**
>
> *Solution 9*. The [range](random-variables.llms.md#def-range) of $X$ is ${\mathopen{}\left\{1, 2, 3\right\}\mathclose{}}$, and $\mathbb{P}(X = k) = p_k$, so
>
> $$\begin{aligned}
> {\mathbb{H}\mathopen{}\left(X\right)\mathclose{}}
> &= -\sum_{k \in \mathcal{R}(X)} \mathbb{P}(X = k) \log_2 \mathbb{P}(X = k) \\
> &= -\tfrac{1}{2} \log_2 \tfrac{1}{2} - \tfrac{1}{4} \log_2 \tfrac{1}{4} - \tfrac{1}{4} \log_2 \tfrac{1}{4} \\
> &= \tfrac{3}{2} \text{ bits}.
> \end{aligned}$$

> **NOTE:**
>
> **Exercise 10 (Entropy and the cross-entropy of a mass function with itself)** Compare your value of ${\mathbb{H}\mathopen{}\left(X\right)\mathclose{}}$ from [Exercise 9](#exr-cross-entropy-numeric-entropy) with your value of ${\mathbb{H}\mathopen{}\left(p, p\right)\mathclose{}}$ from [Exercise 8](#exr-cross-entropy-numeric-self).

> **NOTE:**
>
> *Solution 10*. The [entropy](entropy.llms.md#def-entropy) equals ${\mathbb{H}\mathopen{}\left(p, p\right)\mathclose{}}$, because the two [sums](https://morrison-lab.github.io/mds/algebra-sums.html#def-summation) have the same terms.

> **NOTE:**
>
> **Exercise 11 (Entropy as a cross-entropy, for any mass function)** Let $X$ be a [discrete random variable](random-variables.llms.md#def-discrete-rv) with [probability mass function](random-variables.llms.md#def-pmf) $p$ on ${\mathopen{}\left\{1, \ldots, K\right\}\mathclose{}}$. Show that ${\mathbb{H}\mathopen{}\left(p, p\right)\mathclose{}} = {\mathbb{H}\mathopen{}\left(X\right)\mathclose{}}$.

> **NOTE:**
>
> *Solution 11*. By [definition](https://morrison-lab.github.io/mcs/chapters/direct-proof.html#def-definition), ${\mathbb{H}\mathopen{}\left(p, p\right)\mathclose{}} = {\mathbb{E}\mathopen{}\left[-\log p(X)\right]\mathclose{}}$. Since $\mathbb{P}(X = k) = p_k$, we have $-\log p(X) = {\mathbb{s}\mathopen{}\left(X\right)\mathclose{}}$, the [surprisal](entropy.llms.md#def-surprisal) of $X$. So ${\mathbb{H}\mathopen{}\left(p, p\right)\mathclose{}} = {\mathbb{E}\mathopen{}\left[{\mathbb{s}\mathopen{}\left(X\right)\mathclose{}}\right]\mathclose{}} = {\mathbb{H}\mathopen{}\left(X\right)\mathclose{}}$ by the definition of [entropy](entropy.llms.md#def-entropy).

> **NOTE:**
>
> **Corollary 1 (Entropy is the cross-entropy of a distribution with itself)**
>
> Let $X$ be a [random variable](random-variables.llms.md#def-random-variable) with [probability mass function](random-variables.llms.md#def-pmf) or [density](random-variables.llms.md#def-pdf) $p$. Then the [cross-entropy](#def-cross-entropy) of $p$ with itself is the [entropy](entropy.llms.md#def-entropy) of $X$:
>
> $${\mathbb{H}\mathopen{}\left(p, p\right)\mathclose{}} = {\mathbb{H}\mathopen{}\left(X\right)\mathclose{}}
> \tag{10}$$

> **NOTE:**
>
> *Proof*. By the [definition](https://morrison-lab.github.io/mcs/chapters/direct-proof.html#def-definition) of [cross-entropy](#def-cross-entropy) with $q = p$, ${\mathbb{H}\mathopen{}\left(p, p\right)\mathclose{}} = {\mathbb{E}\mathopen{}\left[-\log p(X)\right]\mathclose{}}$. The [random variable](random-variables.llms.md#def-random-variable) $-\log p(X)$ is the [surprisal](entropy.llms.md#def-surprisal) ${\mathbb{s}\mathopen{}\left(X\right)\mathclose{}}$ when $X$ is [discrete](random-variables.llms.md#def-discrete-rv), and its [continuous](entropy.llms.md#def-surprisal-continuous) form when $X$ is continuous. So ${\mathbb{H}\mathopen{}\left(p, p\right)\mathclose{}}$ is the [expectation of](expectation.llms.md#def-expectation) that surprisal, which is ${\mathbb{H}\mathopen{}\left(X\right)\mathclose{}}$ by the definition of [entropy](entropy.llms.md#def-entropy).

> **NOTE:**
>
> *Remark 1* (Cross-entropy is an expected surprisal). By [definition](https://morrison-lab.github.io/mcs/chapters/direct-proof.html#def-definition), the [cross-entropy](#def-cross-entropy) ${\mathbb{H}\mathopen{}\left(p, q\right)\mathclose{}}$ is the [average](expectation.llms.md#def-expectation) [surprisal under](#def-surprisal-under) $q$ of the values drawn from $p$. By [Corollary 1](#cor-cross-entropy-entropy), the average surprisal under $p$ itself is the [entropy](entropy.llms.md#def-entropy).

> **NOTE:**
>
> **Definition 3 (Log-likelihood ratio)**
>
> Let $X$, $p$, and $q$ be as in [Definition 2](#def-cross-entropy), and let $x$ be a possible value of $X$ with $p(x) > 0$. The **log-likelihood ratio** of $p$ to $q$ at $x$ is the [logarithm](https://morrison-lab.github.io/mds/algebra-exponentials.html#def-logarithm) of the [ratio](https://morrison-lab.github.io/mds/algebra-sums.html#def-ratio) $p(x) / q(x)$ [\[2\]](#ref-wikipedia_likelihood_ratio_test):
>
> $$\log \frac{p(x)}{q(x)},
> \tag{11}$$
>
> with $\log \frac{p(x)}{0} \stackrel{\text{def}}{=}\infty$. The sign of the log-likelihood ratio compares how probable $x$ is under the two [distributions](random-variables.llms.md#def-distribution):
>
> - **Positive:** $x$ is more probable under $p$ than under $q$.
> - **Negative:** $x$ is less probable under $p$ than under $q$.
> - **Zero:** $p(x) = q(x)$.
>
> The name comes from deciding whether $p$ or $q$ is the distribution that produced an [observed value](random-variables.llms.md#def-realization) $x$. In that setting, $p(x)$ and $q(x)$ are the [likelihoods](https://morrison-lab.github.io/sds/intro-MLEs.html#def-lik) of the two candidates, and the log-likelihood ratio measures how strongly $x$ favors $p$ over $q$.

> **NOTE:**
>
> **Example 4 (Log-likelihood ratios of a fair coin to a biased coin)**
>
> Let $X$ be the fair coin flip of [Example 1](#exm-surprisal-under-coin), with [mass function](random-variables.llms.md#def-pmf) $p$, and let $q$ be the biased coin’s mass function from the same example. Their values are
>
> $$\begin{aligned}
> p(1) &= p(0) = \tfrac{1}{2}, \\
> q(1) &= \tfrac{1}{4}, \\
> q(0) &= \tfrac{3}{4}.
> \end{aligned}
> \tag{12}$$
>
> Using [logarithms](https://morrison-lab.github.io/mds/algebra-exponentials.html#def-logarithm) to [base](https://morrison-lab.github.io/mds/algebra-basics.html#def-power-base) 2, the [log-likelihood ratios](#def-log-likelihood-ratio) of $p$ to $q$ at the two values are
>
> $$\begin{aligned}
> \log_2 \frac{p(1)}{q(1)} &= \log_2 \frac{1/2}{1/4} = \log_2 2 = 1 \text{ bit}, \\
> \log_2 \frac{p(0)}{q(0)} &= \log_2 \frac{1/2}{3/4} = \log_2 \tfrac{2}{3} \approx -0.585 \text{ bits}.
> \end{aligned}
> \tag{13}$$
>
> Heads is twice as probable under the fair coin as under the biased coin, so its log-likelihood ratio is positive. Tails is less probable under the fair coin, so its log-likelihood ratio is negative.

> **NOTE:**
>
> **Proposition 1 (The log-likelihood ratio is the surprisal under** $q$ minus the surprisal under $p$)
>
> Let $X$, $p$, and $q$ be as in [Definition 2](#def-cross-entropy), and let $x$ be a possible value of $X$ that has positive [probability](probability-basics.llms.md#def-probability) or [density](random-variables.llms.md#def-pdf) under $p$: $p(x) > 0$. Then the [log-likelihood ratio](#def-log-likelihood-ratio) of $p$ to $q$ at $x$ is the amount by which the [surprisal under](#def-surprisal-under) $q$ of $x$ exceeds its surprisal under $p$:
>
> $$\log \frac{p(x)}{q(x)} = {\mathbb{s}_{q}\mathopen{}\left(x\right)\mathclose{}} - {\mathbb{s}_{p}\mathopen{}\left(x\right)\mathclose{}}. \tag{14}$$

> **NOTE:**
>
> *Proof*. Since $p(x) > 0$, ${\mathbb{s}_{p}\mathopen{}\left(x\right)\mathclose{}} = -\log p(x)$ is a [real number](https://morrison-lab.github.io/mcs/chapters/sets.html#def-real-numbers). If $q(x) = 0$, both sides are $\infty$, by the convention $\log \frac{p(x)}{0} \stackrel{\text{def}}{=}\infty$ on the left and $-\log 0 \stackrel{\text{def}}{=}\infty$ on the right. If $q(x) > 0$, then
>
> $$\begin{aligned}
> {\mathbb{s}_{q}\mathopen{}\left(x\right)\mathclose{}} - {\mathbb{s}_{p}\mathopen{}\left(x\right)\mathclose{}}
> &= -\log q(x) + \log p(x) && \text{(surprisal under } q \text{ and under } p \text{)} \\
> &= \log \frac{p(x)}{q(x)}. && \text{(difference of logarithms)}
> \end{aligned}
> \tag{15}$$

> **NOTE:**
>
> **Example 5 (Log-likelihood ratios of two coins from their surprisals)**
>
> For the coins of [Example 4](#exm-log-likelihood-ratio-coins), [Example 1](#exm-surprisal-under-coin) gives the [surprisal under](#def-surprisal-under) $q$ of heads as $2$ [bits](https://morrison-lab.github.io/itds/entropy.html#def-bit) and of tails as about $0.415$ bits, and the surprisal under $p$ of each as $1$ bit. By [Proposition 1](#prp-log-likelihood-ratio-surprisal), the [log-likelihood ratios](#def-log-likelihood-ratio) are
>
> $$\begin{aligned}
> {\mathbb{s}_{q}\mathopen{}\left(1\right)\mathclose{}} - {\mathbb{s}_{p}\mathopen{}\left(1\right)\mathclose{}} &= 2 - 1 = 1 \text{ bit}, \\
> {\mathbb{s}_{q}\mathopen{}\left(0\right)\mathclose{}} - {\mathbb{s}_{p}\mathopen{}\left(0\right)\mathclose{}} &\approx 0.415 - 1 = -0.585 \text{ bits},
> \end{aligned}
> \tag{16}$$
>
> the same values that [Example 4](#exm-log-likelihood-ratio-coins) finds from the [mass functions](random-variables.llms.md#def-pmf).

> **NOTE:**
>
> **Definition 4 (Kullback–Leibler divergence (KL divergence, relative entropy))**
>
> For $X$, $p$ and $q$ as in [Definition 2](#def-cross-entropy), the **Kullback–Leibler divergence** (**KL divergence**, or **relative entropy**) of $q$ from $p$ is the [expectation](expectation.llms.md#def-expectation), when $X$ has [distribution](random-variables.llms.md#def-distribution) $p$, of the [log-likelihood ratio](#def-log-likelihood-ratio) of $p$ to $q$ at $X$, which, as [Proposition 1](#prp-log-likelihood-ratio-surprisal) shows, is the amount by which the [surprisal under](#def-surprisal-under) $q$ of $X$ exceeds its surprisal under $p$:
>
> $${{D_{\mathrm{KL}}}\mathopen{}\left(p \,\Vert\, q\right)\mathclose{}} \stackrel{\text{def}}{=}{\mathbb{E}_{X \sim p}\mathopen{}\left[{\mathbb{s}_{q}\mathopen{}\left(X\right)\mathclose{}} - {\mathbb{s}_{p}\mathopen{}\left(X\right)\mathclose{}}\right]\mathclose{}}.$$
>
> By [Equation 14](#eq-log-likelihood-ratio), the same expectation is ${\mathbb{E}_{X \sim p}\mathopen{}\left[\log \frac{p(X)}{q(X)}\right]\mathclose{}}$, the [expected](expectation.llms.md#def-expectation) log-likelihood ratio [\[3\]](#ref-wikipedia_kl_divergence).
>
> As for [cross-entropy](#def-cross-entropy), the divergence is infinite when $\mathbb{P}(q(X) = 0) > 0$, because ${\mathbb{s}_{q}\mathopen{}\left(x\right)\mathclose{}} = \infty$ when $q(x) = 0$.

> **NOTE:**
>
> **Theorem 4 (KL divergence is cross-entropy minus entropy)** For $X$, $p$ and $q$ as in [Definition 2](#def-cross-entropy), suppose the [cross-entropy](#def-cross-entropy) ${\mathbb{H}\mathopen{}\left(p, q\right)\mathclose{}}$ and the [entropy](entropy.llms.md#def-entropy) ${\mathbb{H}\mathopen{}\left(X\right)\mathclose{}}$ are [real numbers](https://morrison-lab.github.io/mcs/chapters/sets.html#def-real-numbers). Then the [KL divergence](#def-kl-divergence) is
>
> $${{D_{\mathrm{KL}}}\mathopen{}\left(p \,\Vert\, q\right)\mathclose{}} = {\mathbb{H}\mathopen{}\left(p, q\right)\mathclose{}} - {\mathbb{H}\mathopen{}\left(X\right)\mathclose{}}.$$
>
> This [result](https://morrison-lab.github.io/mcs/chapters/direct-proof.html#def-result) does not cover the case $\mathbb{P}(q(X) = 0) > 0$, in which the cross-entropy is $\infty$.

> **NOTE:**
>
> *Proof*. By the [definition](https://morrison-lab.github.io/mcs/chapters/direct-proof.html#def-definition) of [cross-entropy](#def-cross-entropy), ${\mathbb{H}\mathopen{}\left(p, q\right)\mathclose{}} = {\mathbb{E}\mathopen{}\left[{\mathbb{s}_{q}\mathopen{}\left(X\right)\mathclose{}}\right]\mathclose{}}$. By [Corollary 1](#cor-cross-entropy-entropy), ${\mathbb{H}\mathopen{}\left(p, p\right)\mathclose{}} = {\mathbb{H}\mathopen{}\left(X\right)\mathclose{}} = {\mathbb{E}\mathopen{}\left[{\mathbb{s}_{p}\mathopen{}\left(X\right)\mathclose{}}\right]\mathclose{}}$. By assumption, both of these [expectations](expectation.llms.md#def-expectation) exist, so [linearity of expectation](expectation.llms.md#thm-linearity-expectation) applies:
>
> $$\begin{aligned}
> {{D_{\mathrm{KL}}}\mathopen{}\left(p \,\Vert\, q\right)\mathclose{}}
> &= {\mathbb{E}\mathopen{}\left[{\mathbb{s}_{q}\mathopen{}\left(X\right)\mathclose{}} - {\mathbb{s}_{p}\mathopen{}\left(X\right)\mathclose{}}\right]\mathclose{}} && \text{(definition)} \\
> &= {\mathbb{E}\mathopen{}\left[{\mathbb{s}_{q}\mathopen{}\left(X\right)\mathclose{}}\right]\mathclose{}} - {\mathbb{E}\mathopen{}\left[{\mathbb{s}_{p}\mathopen{}\left(X\right)\mathclose{}}\right]\mathclose{}} && \text{(linearity of expectation)} \\
> &= {\mathbb{H}\mathopen{}\left(p, q\right)\mathclose{}} - {\mathbb{H}\mathopen{}\left(X\right)\mathclose{}}. && \text{(the two expectations above)}
> \end{aligned}$$

> **NOTE:**
>
> **Theorem 5 (KL divergence of two mass functions)**
>
> Let $p$ and $q$ be [probability mass functions](random-variables.llms.md#def-pmf) on ${\mathopen{}\left\{1, \ldots, K\right\}\mathclose{}}$, with $p_k$ and $q_k$ the [probabilities](probability-basics.llms.md#def-probability) of [outcome](probability-basics.llms.md#def-experiment-outcome) $k$, and suppose that $q_k$ is positive whenever $p_k$ is positive. Then the [KL divergence](#def-kl-divergence) is
>
> $${{D_{\mathrm{KL}}}\mathopen{}\left(p \,\Vert\, q\right)\mathclose{}} = \sum_{k=1}^{K} p_k \log \frac{p_k}{q_k}
> \tag{17}$$
>
> A term with $p_k = 0$ is taken to be $0$.

> **NOTE:**
>
> *Proof*. Let $X$ have [mass function](random-variables.llms.md#def-pmf) $p$, and let $g(k) \stackrel{\text{def}}{=}-\log q_k + \log p_k$ for each $k$ with $p_k > 0$, so that ${\mathbb{s}_{q}\mathopen{}\left(X\right)\mathclose{}} - {\mathbb{s}_{p}\mathopen{}\left(X\right)\mathclose{}} = g(X)$. Since $q_k > 0$ whenever $p_k > 0$, $g(k)$ is a [real number](https://morrison-lab.github.io/mcs/chapters/sets.html#def-real-numbers) for every value $k$ that $X$ takes with positive [probability](probability-basics.llms.md#def-probability). By [LOTUS](expectation.llms.md#thm-lotus),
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
> **Example 6 (KL divergence between numbers of cylinders in the Auto data)** Take the models of the Auto data from the [car model](probability-basics.llms.md#exm-random-experiment) example. Let $q$ be the [probability mass function](random-variables.llms.md#def-pmf) of the number of cylinders of a model picked [at random](probability-basics.llms.md#def-random-choice) from all of them. For each origin (American, European, or Japanese), let $p$ be the [mass function](random-variables.llms.md#def-pmf) of the number of cylinders of a model picked at random from that origin. Every number of cylinders that an origin has is also in the full data. Therefore $q$ is positive wherever $p$ is. [Theorem 5](#thm-kl-divergence-discrete) gives the [KL divergence](#def-kl-divergence) ${{D_{\mathrm{KL}}}\mathopen{}\left(p \,\Vert\, q\right)\mathclose{}}$ of each origin, here with the [logarithm to base 2](https://morrison-lab.github.io/mds/algebra-exponentials.html#def-logarithm):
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
> all_models = auto["cylinders"].value_counts(normalize=True).rename("q")
> by_origin = (
>     auto.groupby("origin")["cylinders"]
>     .value_counts(normalize=True)
>     .rename("p")
>     .reset_index()
> )
> pmfs = by_origin.join(all_models, on="cylinders")
> pmfs["term"] = pmfs["p"] * np.log2(pmfs["p"] / pmfs["q"])
> divergences = pmfs.groupby("origin")["term"].sum()
> divergences.round(2)
> #> origin
> #> American    0.19
> #> European    0.74
> #> Japanese    0.69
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
> all_models <- auto |>
>   dplyr::count(cylinders) |>
>   dplyr::mutate(q = n / sum(n)) |>
>   dplyr::select(cylinders, q)
> pmfs <- auto |>
>   dplyr::mutate(origin = origin_names[origin]) |>
>   dplyr::count(origin, cylinders) |>
>   dplyr::mutate(p = n / sum(n), .by = origin) |>
>   dplyr::left_join(
>     all_models,
>     by = "cylinders", relationship = "many-to-one"
>   )
> divergences <- pmfs |>
>   dplyr::mutate(term = p * log2(p / q)) |>
>   dplyr::summarise(divergence = sum(term), .by = origin)
> divergences
> ```
>
> [Figure 1](#fig-kl-divergence-cylinders) compares each origin with all the models.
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
> > groups = pmfs.groupby("origin")
> > for ax, (origin, group) in zip(axes, groups, strict=True):
> >     origin_bars = ax.bar(
> >         group["cylinders"] - 0.2, group["p"], 0.4, color="#0072B2",
> >         label="one origin",
> >     )
> >     all_bars = ax.bar(
> >         all_models.index + 0.2, all_models, 0.4, color="#E69F00",
> >         label="all models",
> >     )
> >     title = ax.set_title(origin)
> > axes[1].set_xlabel("number of cylinders")
> > axes[0].set_ylabel("probability")
> > handles, labels = axes[0].get_legend_handles_labels()
> > legend = fig.legend(handles, labels, loc="outside lower center", ncols=2)
> > plt.show()
> > ```
> >
> > Show code
> >
> > ``` downlit
> > bar_order <- c("one origin", "all models")
> > bar_colors <- c(`one origin` = "#0072B2", `all models` = "#E69F00")
> > side_by_side <- ggplot2::position_dodge2(preserve = "single")
> > one_origin <- pmfs |>
> >   dplyr::mutate(probability = p, models = "one origin")
> > every_model <- one_origin |>
> >   dplyr::distinct(origin) |>
> >   dplyr::cross_join(all_models) |>
> >   dplyr::mutate(probability = q, models = "all models")
> > one_origin |>
> >   dplyr::bind_rows(every_model) |>
> >   dplyr::mutate(models = factor(models, levels = bar_order)) |>
> >   dplyr::rename(`number of cylinders` = cylinders) |>
> >   ggplot2::ggplot() +
> >   ggplot2::aes(x = `number of cylinders`, y = probability, fill = models) +
> >   ggplot2::geom_col(position = side_by_side) +
> >   ggplot2::facet_wrap(ggplot2::vars(origin)) +
> >   ggplot2::scale_fill_manual(values = bar_colors) +
> >   ggplot2::theme_minimal() +
> >   ggplot2::theme(legend.position = "bottom")
> > ```
> >
> > ## Python
> >
> > [![Three bar charts of the number of cylinders, one for each origin, each beside the bars for all models. The American bars are lower than the bars for all models at 4 cylinders, and higher at 6 and 8. The European and Japanese bars at 4 cylinders are much taller than the bar for all models, and they have no bar at 8.](cross-entropy_files/figure-html/kl-divergence-cylinders-py-1.png)](cross-entropy_files/figure-html/kl-divergence-cylinders-py-1.png "Figure 1: Probability mass functions of the number of cylinders: p for one origin at a time, and q for the full data.")
> >
> > ## R
> >
> > [![Three bar charts of the number of cylinders, one for each origin, each beside the bars for all models. The American bars are lower than the bars for all models at 4 cylinders, and higher at 6 and 8. The European and Japanese bars at 4 cylinders are much taller than the bar for all models, and they have no bar at 8.](cross-entropy_files/figure-html/kl-divergence-cylinders-r-3.png)](cross-entropy_files/figure-html/kl-divergence-cylinders-r-3.png "Figure 1: Probability mass functions of the number of cylinders: p for one origin at a time, and q for the full data.")
> >
> > Figure 1: [Probability mass functions](random-variables.llms.md#def-pmf) of the number of cylinders: $p$ for one origin at a time, and $q$ for the full data.
>
> American models have the smallest [divergence](#def-kl-divergence): their numbers of cylinders are distributed most like those of all models.
>
> In the other order, the divergence ${{D_{\mathrm{KL}}}\mathopen{}\left(q \,\Vert\, p\right)\mathclose{}}$ is infinite for every origin, because each origin lacks some number of cylinders that $q$ gives positive [probability](probability-basics.llms.md#def-probability).

> **NOTE:**
>
> **Theorem 6 (Gibbs’ inequality: the divergence is nonnegative)** For $p$ and $q$ as in [Theorem 5](#thm-kl-divergence-discrete), the [KL divergence](#def-kl-divergence) satisfies
>
> $${{D_{\mathrm{KL}}}\mathopen{}\left(p \,\Vert\, q\right)\mathclose{}} \ge 0,$$
>
> with ${{D_{\mathrm{KL}}}\mathopen{}\left(p \,\Vert\, q\right)\mathclose{}} = 0$ [exactly when](https://morrison-lab.github.io/mcs/chapters/propositional-logic.html#def-iff) $p_k = q_k$ for every $k$. The [logarithm](https://morrison-lab.github.io/mds/algebra-exponentials.html#def-logarithm) is natural here. Any other logarithm multiplies the [KL divergence](#def-kl-divergence) by a positive number.

> **NOTE:**
>
> *Proof*. Every [sum](https://morrison-lab.github.io/mds/algebra-sums.html#def-summation) below runs over the $k$ with $p_k > 0$. By [Theorem 5](#thm-kl-divergence-discrete), ${{D_{\mathrm{KL}}}\mathopen{}\left(p \,\Vert\, q\right)\mathclose{}} = \sum_k p_k \log \frac{p_k}{q_k}
> = -\sum_k p_k \log \frac{q_k}{p_k}$.
>
> By [the bound on the logarithm](https://morrison-lab.github.io/vcods/optimization-convexity.html#cor-log-below-tangent), $\log t \le t - 1$ for every $t > 0$, with equality [exactly when](https://morrison-lab.github.io/mcs/chapters/propositional-logic.html#def-iff) $t = 1$. Take $t = q_k / p_k$, and multiply by $p_k > 0$:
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
> Suppose ${{D_{\mathrm{KL}}}\mathopen{}\left(p \,\Vert\, q\right)\mathclose{}} = 0$. Then both [inequalities](https://morrison-lab.github.io/mcs/chapters/divisibility.html#def-inequality) above hold with equality. Equality in the first forces $q_k = p_k$ whenever $p_k > 0$. Equality in the second then gives $\sum_k q_k = 1$, so $q_k = 0$ whenever $p_k = 0$. Hence $q_k = p_k$ for every $k$. Conversely, if $q_k = p_k$ for every $k$, every [term](https://morrison-lab.github.io/mds/algebra-sums.html#def-term) $p_k \log \frac{p_k}{q_k}$ is $0$.

> **NOTE:**
>
> *Remark 2* (The divergence is not symmetric). In general, ${{D_{\mathrm{KL}}}\mathopen{}\left(p \,\Vert\, q\right)\mathclose{}} \ne {{D_{\mathrm{KL}}}\mathopen{}\left(q \,\Vert\, p\right)\mathclose{}}$, so [KL divergence](#def-kl-divergence) is not a [distance](https://morrison-lab.github.io/lads/linear-algebra-vectors.html#def-distance-metric) between $p$ and $q$.

> **NOTE:**
>
> **Example 7 (Cross-entropy and divergence for two coins)** Let $p = (\tfrac{1}{2}, \tfrac{1}{2})$ be a fair coin and $q = (\tfrac{1}{4}, \tfrac{3}{4})$ a coin biased toward the second [outcome](probability-basics.llms.md#def-experiment-outcome). Using [logarithms to base](https://morrison-lab.github.io/mds/algebra-exponentials.html#def-logarithm) 2, $\log_2 \tfrac{1}{4} = -2$ and $\log_2 \tfrac{3}{4} = \log_2 3 - 2$, so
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
> Here the [cross-entropy](#def-cross-entropy) is larger than the [entropy](entropy.llms.md#def-entropy) of $p$, and by [Theorem 4](#thm-kl-divergence-cross-entropy) the [KL divergence](#def-kl-divergence) is the [difference](https://morrison-lab.github.io/mds/algebra-basics.html#def-signed-difference). It is positive, as [Theorem 6](#thm-kl-divergence-nonnegative) requires for $p \ne q$.
>
> [Figure 2](#fig-cross-entropy-coins) lets the second coin vary: it plots ${\mathbb{H}\mathopen{}\left(p, q\right)\mathclose{}}$ against the [probability](probability-basics.llms.md#def-probability) $q_1$ that $q$ puts on the first outcome. The curve reaches its lowest value, ${\mathbb{H}\mathopen{}\left(p, p\right)\mathclose{}} = 1$ [bit](https://morrison-lab.github.io/itds/entropy.html#def-bit), at $q_1 = \tfrac{1}{2}$. At each $q_1$, the curve’s height above that value is ${{D_{\mathrm{KL}}}\mathopen{}\left(p \,\Vert\, q\right)\mathclose{}}$.
>
> Show code
>
> ``` downlit
> # cross-entropy of the fair coin against coins q = (q1, 1 - q1)
> first_probabilities <- seq(0.02, 0.98, by = 0.005)
>
> fair_cross_entropy <-
>   tibble::tibble(q1 = first_probabilities) |>
>   dplyr::mutate(
>     first_log = log2(q1),
>     second_log = log2(1 - q1),
>     cross_entropy = -0.5 * first_log - 0.5 * second_log
>   ) |>
>   dplyr::select(
>     `probability that q puts on the first outcome` = q1,
>     `cross-entropy (bits)` = cross_entropy
>   )
>
> # the biased coin q = (1/4, 3/4) of this example
> example_coin <-
>   fair_cross_entropy |>
>   dplyr::filter(
>     abs(`probability that q puts on the first outcome` - 0.25) < 1e-9
>   )
>
> fair_cross_entropy_plot <-
>   fair_cross_entropy |>
>   ggplot2::ggplot() +
>   ggplot2::aes(
>     x = `probability that q puts on the first outcome`,
>     y = `cross-entropy (bits)`
>   ) +
>   ggplot2::geom_line() +
>   ggplot2::geom_hline(yintercept = 1, linetype = "dashed") +
>   ggplot2::geom_point(data = example_coin, size = 3)
>
> fair_cross_entropy_plot
> ```
>
> > **NOTE:**
> >
> > [![A U-shaped curve over probabilities from 0.02 to 0.98, high near both ends, with its lowest value of 1 bit at probability 0.5, shown by a dashed horizontal line at 1. A point marks the biased coin of this example, at probability 0.25 and about 1.21 bits. ](cross-entropy_files/figure-html/fig-cross-entropy-coins-1.png)](cross-entropy_files/figure-html/fig-cross-entropy-coins-1.png "Figure 2: Cross-entropy, in bits, of a fair coin p against a coin q, by the probability that q puts on the first outcome")
> >
> > Figure 2: Cross-entropy, in bits, of a fair coin p against a coin q, by the probability that q puts on the first outcome

> **NOTE:**
>
> **Theorem 7 (Cross-entropy is not symmetric)**
>
> Let $p$ be the [mass function](random-variables.llms.md#def-pmf) with $p_k = \tfrac{1}{K}$ for every $k \in {\mathopen{}\left\{1, \ldots, K\right\}\mathclose{}}$, and let $q$ be a mass function on ${\mathopen{}\left\{1, \ldots, K\right\}\mathclose{}}$ that differs from $p$ ($q \ne p$). Then the [cross-entropy](#def-cross-entropy) of $q$ relative to $p$ is larger than the cross-entropy of $p$ relative to $q$:
>
> $${\mathbb{H}\mathopen{}\left(p, q\right)\mathclose{}} > {\mathbb{H}\mathopen{}\left(q, p\right)\mathclose{}}. \tag{18}$$

> **NOTE:**
>
> *Proof*. Let $X$ have [mass function](random-variables.llms.md#def-pmf) $p$. By [Theorem 1](#thm-cross-entropy-discrete),
>
> $$\begin{aligned}
> {\mathbb{H}\mathopen{}\left(q, p\right)\mathclose{}}
> &= -\sum_{k=1}^{K} q_k \log \tfrac{1}{K} && \text{(cross-entropy of two mass functions)} \\
> &= \log K \cdot\sum_{k=1}^{K} q_k && \text{(} -\log \tfrac{1}{K} = \log K \text{)} \\
> &= \log K. && \text{(} q \text{ sums to one)}
> \end{aligned}
> \tag{19}$$
>
> The same calculation with $q = p$ gives ${\mathbb{H}\mathopen{}\left(p, p\right)\mathclose{}} = \log K$, so the [entropy](entropy.llms.md#def-entropy) of $X$ is ${\mathbb{H}\mathopen{}\left(X\right)\mathclose{}} = \log K$ by [Corollary 1](#cor-cross-entropy-entropy).
>
> Suppose first that $q_k > 0$ for every $k$. Then each term $-p_k \log q_k$ in [Theorem 1](#thm-cross-entropy-discrete) is a [real number](https://morrison-lab.github.io/mcs/chapters/sets.html#def-real-numbers), so their [sum](https://morrison-lab.github.io/mds/algebra-sums.html#def-summation) ${\mathbb{H}\mathopen{}\left(p, q\right)\mathclose{}}$ is a real number too, and [Theorem 4](#thm-kl-divergence-cross-entropy) applies:
>
> $$\begin{aligned}
> {\mathbb{H}\mathopen{}\left(p, q\right)\mathclose{}}
> &= {\mathbb{H}\mathopen{}\left(X\right)\mathclose{}} + {{D_{\mathrm{KL}}}\mathopen{}\left(p \,\Vert\, q\right)\mathclose{}} && \text{(entropy plus KL divergence)} \\
> &= \log K + {{D_{\mathrm{KL}}}\mathopen{}\left(p \,\Vert\, q\right)\mathclose{}} && \text{(}{\mathbb{H}\mathopen{}\left(X\right)\mathclose{}} = \log K\text{)} \\
> &> \log K. && \text{(Gibbs' inequality, with } q \ne p \text{)}
> \end{aligned}
> \tag{20}$$
>
> The last step uses [Theorem 6](#thm-kl-divergence-nonnegative), which gives ${{D_{\mathrm{KL}}}\mathopen{}\left(p \,\Vert\, q\right)\mathclose{}} > 0$ because $q \ne p$.
>
> Now suppose that $q_k = 0$ for some $k$. Then $p_k = \tfrac{1}{K} > 0$, so ${\mathbb{H}\mathopen{}\left(p, q\right)\mathclose{}} = \infty > \log K$ by [Theorem 1](#thm-cross-entropy-discrete).
>
> Whether or not $q$ has a zero entry, ${\mathbb{H}\mathopen{}\left(p, q\right)\mathclose{}} > \log K = {\mathbb{H}\mathopen{}\left(q, p\right)\mathclose{}}$. So swapping the two [arguments](https://morrison-lab.github.io/mcs/chapters/functions.html#def-argument) of a [cross-entropy](#def-cross-entropy) can change its value.

> **NOTE:**
>
> **Example 8 (Swapping the two coins)**
>
> Take the fair coin $p = (\tfrac{1}{2}, \tfrac{1}{2})$ and the biased coin $q = (\tfrac{1}{4}, \tfrac{3}{4})$ from [Example 7](#exm-cross-entropy), which found the [cross-entropy](#def-cross-entropy) ${\mathbb{H}\mathopen{}\left(p, q\right)\mathclose{}} = 2 - \tfrac{1}{2} \log_2 3 \approx 1.208$ [bits](https://morrison-lab.github.io/itds/entropy.html#def-bit). Swapping the coins, with [logarithms](https://morrison-lab.github.io/mds/algebra-exponentials.html#def-logarithm) to [base](https://morrison-lab.github.io/mds/algebra-basics.html#def-power-base) 2,
>
> $$\begin{aligned}
> {\mathbb{H}\mathopen{}\left(q, p\right)\mathclose{}} &= -\tfrac{1}{4} \log_2 \tfrac{1}{2} - \tfrac{3}{4} \log_2 \tfrac{1}{2} \\
> &= \tfrac{1}{4} + \tfrac{3}{4} \\
> &= 1 \text{ bit}.
> \end{aligned}
> \tag{21}$$
>
> So ${\mathbb{H}\mathopen{}\left(p, q\right)\mathclose{}} > {\mathbb{H}\mathopen{}\left(q, p\right)\mathclose{}}$, as [Theorem 7](#thm-cross-entropy-asymmetric) requires with $K = 2$.
>
> Swapping can also turn a [real number](https://morrison-lab.github.io/mcs/chapters/sets.html#def-real-numbers) into $\infty$. Let $p = (1, 0)$ be a coin that always shows its first side, and keep the fair coin, now called $q = (\tfrac{1}{2}, \tfrac{1}{2})$. By [Theorem 1](#thm-cross-entropy-discrete),
>
> $$\begin{aligned}
> {\mathbb{H}\mathopen{}\left(p, q\right)\mathclose{}} &= -1 \cdot\log_2 \tfrac{1}{2} - 0 \cdot\log_2 \tfrac{1}{2} = 1 \text{ bit}, \\
> {\mathbb{H}\mathopen{}\left(q, p\right)\mathclose{}} &= -\tfrac{1}{2} \log_2 1 - \tfrac{1}{2} \log_2 0 = \infty.
> \end{aligned}
> \tag{22}$$
>
> The value ${\mathbb{H}\mathopen{}\left(q, p\right)\mathclose{}}$ is $\infty$ because $q$ gives the second side [probability](probability-basics.llms.md#def-probability) $\tfrac{1}{2}$, while $p$ gives that side probability $0$.

> **NOTE:**
>
> *Remark 3* (Where the definitions come from).
>
> Murphy [\[4, Sec. 2.8.2\]](#ref-murphy2012mlpp), pp. 57–58 defines the [KL divergence](#def-kl-divergence) and the [cross-entropy](#def-cross-entropy) as above, and gives the coding interpretation: the cross-entropy is the average number of [bits](https://morrison-lab.github.io/itds/entropy.html#def-bit) needed to encode data with [distribution](random-variables.llms.md#def-distribution) $p$ using a code designed for $q$.

# Definitions on this page

- [Definition 1 (Surprisal under a mass function or density)](#def-surprisal-under)
- [Definition 2 (Cross-entropy)](#def-cross-entropy)
- [Definition 3 (Log-likelihood ratio)](#def-log-likelihood-ratio)
- [Definition 4 (Kullback–Leibler divergence (KL divergence, relative entropy))](#def-kl-divergence)

# References

\[1\]

Wikipedia contributors, “Cross-entropy — Wikipedia, the free encyclopedia.” 2026. Available: <https://en.wikipedia.org/wiki/Cross-entropy>

\[2\]

Wikipedia contributors, “Likelihood-ratio test — Wikipedia, the free encyclopedia.” 2026. Available: <https://en.wikipedia.org/wiki/Likelihood-ratio_test>

\[3\]

Wikipedia contributors, “Kullback–leibler divergence — Wikipedia, the free encyclopedia.” 2026. Available: <https://en.wikipedia.org/wiki/Kullback%E2%80%93Leibler_divergence>

\[4\]

K. P. Murphy, *Machine learning: A probabilistic perspective*. in Adaptive computation and machine learning. MIT Press, 2012.

Back to top
