# Entropy and divergences

Code

- [Show All Code](javascript:void(0))

- [Hide All Code](javascript:void(0))

- 

  ------------------------------------------------------------------------

- [View Source](javascript:void(0))

Published

Last modified: 2026-12-24 16:53:11 (PST)

# 1 Entropy and cross-entropy

> **NOTE:**
>
> **Definition 1 (Surprisal (**self-information**, **information content**, **Shannon information content**))**
>
> The **surprisal** of a possible value $x$ of a [discrete random variable](random-variables.llms.md#def-discrete-rv) $X$ with $\mathbb{P}(X=x) > 0$ is
>
> $${\mathbb{s}\mathopen{}\left(x\right)\mathclose{}} \stackrel{\text{def}}{=}-\log \mathbb{P}(X=x). \tag{1}$$
>
> The surprisal is also called the **self-information** [\[1, p. 73\]](#ref-goodfellow2016deep) or the **information content** [\[2, p. 49\]](#ref-bishop2006prml) of $x$. With base-2 [logarithms](https://morrison-lab.github.io/mds/algebra-exponentials.html#def-logarithm), it is also called the **Shannon information content** of $x$ [\[3, Sec. 2.4\]](#ref-mackay2003information). With the [natural logarithm](https://morrison-lab.github.io/mds/algebra-exponentials.html#def-natural-log), the surprisal is measured in [nats](https://morrison-lab.github.io/itds/entropy.html#def-nat), and with [base](https://morrison-lab.github.io/mds/algebra-exponentials.html#def-logarithm) 2 in [bits](https://morrison-lab.github.io/itds/entropy.html#def-bit). Evaluating ${\mathbb{s}\mathopen{}\left(\cdot\right)\mathclose{}}$ at the [random variable](random-variables.llms.md#def-random-variable) $X$ itself gives the random variable ${\mathbb{s}\mathopen{}\left(X\right)\mathclose{}}$, whose value is ${\mathbb{s}\mathopen{}\left(x\right)\mathclose{}}$ when $X = x$. The notation leaves the [probability mass function](random-variables.llms.md#def-pmf) of $X$ implicit.

> **NOTE:**
>
> **Example 1 (Surprisal of the values of a biased coin flip)**
>
> Let $X$ be $1$ if one flip of a coin lands heads and $0$ if it lands tails, with $\mathbb{P}(X=1) = \tfrac{1}{4}$ and $\mathbb{P}(X=0) = \tfrac{3}{4}$. Using [logarithms](https://morrison-lab.github.io/mds/algebra-exponentials.html#def-logarithm) to [base](https://morrison-lab.github.io/mds/algebra-basics.html#def-power-base) 2, so that [surprisal](#def-surprisal) is measured in [bits](https://morrison-lab.github.io/itds/entropy.html#def-bit), the surprisal of the value $1$ (heads) is ${\mathbb{s}\mathopen{}\left(1\right)\mathclose{}} = -\log_2 \tfrac{1}{4} = 2$ bits, and the surprisal of the value $0$ (tails) is ${\mathbb{s}\mathopen{}\left(0\right)\mathclose{}} = -\log_2 \tfrac{3}{4} = \log_2 \tfrac{4}{3} \approx 0.415$ bits. For a fair coin, each value of $X$ has surprisal $-\log_2 \tfrac{1}{2} = 1$ bit.

> **NOTE:**
>
> *Remark 1* (Rarer values are more surprising). A possible value $x$ with [probability](probability-basics.llms.md#def-probability) $\mathbb{P}(X=x) = 1$ has [surprisal](#def-surprisal) $0$, and the surprisal grows without bound as $\mathbb{P}(X=x) \to 0$.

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
> **Example 2 (Surprisal of a value of a uniform random variable)** Let $X$ be [uniformly distributed](random-variables.llms.md#def-uniform) on the interval from $0$ to $a > 0$, so that its [density](random-variables.llms.md#def-pdf) is $\mathbb{p}(X=x) = 1/a$ for $x \in (0, a)$. Every value in the interval has [surprisal](#def-surprisal-continuous)
>
> $${\mathbb{s}\mathopen{}\left(x\right)\mathclose{}} = -\log \tfrac{1}{a} = \log a.$$
>
> With $a = \tfrac{1}{2}$ and logarithms to base 2, the surprisal of every value is $\log_2 \tfrac{1}{2} = -1$ bit. A density value can exceed $1$, so unlike the surprisal of a [discrete](random-variables.llms.md#def-discrete-rv) value, it can be negative.

> **NOTE:**
>
> **Definition 3 (Entropy (differential entropy, for continuous random variables))** The **entropy** of a [discrete](random-variables.llms.md#def-discrete-rv) or [continuous random variable](random-variables.llms.md#def-continuous-rv) $X$ is the [expectation of](expectation.llms.md#def-expectation) its [surprisal](#def-surprisal) ([discrete](random-variables.llms.md#def-discrete-rv) or [continuous](#def-surprisal-continuous)) [\[4\]](#ref-wikipedia_entropy_information_theory), [\[5, Sec. 8.1\]](#ref-cover2006elements), when that expectation exists:
>
> $${\mathbb{H}\mathopen{}\left(X\right)\mathclose{}} \stackrel{\text{def}}{=}{\mathbb{E}\mathopen{}\left[{\mathbb{s}\mathopen{}\left(X\right)\mathclose{}}\right]\mathclose{}}. \tag{2}$$
>
> For a [continuous random variable](random-variables.llms.md#def-continuous-rv), the entropy is also called the **differential entropy**.

> **NOTE:**
>
> **Theorem 1 (Entropy of a discrete random variable)** Let $X$ be a [discrete random variable](random-variables.llms.md#def-discrete-rv) with [probability mass function](random-variables.llms.md#def-pmf) $\mathbb{P}(X=x)$. Then
>
> $${\mathbb{H}\mathopen{}\left(X\right)\mathclose{}} = -\sum_{x \in \mathcal{R}(X)} \mathbb{P}(X=x) \log \mathbb{P}(X=x).$$
>
> A term with $\mathbb{P}(X=x) = 0$ is taken to be $0$, because $p \log p \to 0$ as $p \to 0$.

> **NOTE:**
>
> *Proof*. Let $g(x) \stackrel{\text{def}}{=}{\mathbb{s}\mathopen{}\left(x\right)\mathclose{}} = -\log \mathbb{P}(X=x)$, which is finite for each value $x$ with $\mathbb{P}(X=x) > 0$. Then [LOTUS](expectation.llms.md#thm-lotus) gives
>
> $$\begin{aligned}
> {\mathbb{H}\mathopen{}\left(X\right)\mathclose{}}
> &= {\mathbb{E}\mathopen{}\left[{\mathbb{s}\mathopen{}\left(X\right)\mathclose{}}\right]\mathclose{}} && \text{(definition of entropy)} \\
> &= {\mathbb{E}\mathopen{}\left[g(X)\right]\mathclose{}} && \text{(definition of } g \text{)} \\
> &= \sum_{x \in \mathcal{R}(X)} g(x) \cdot\mathbb{P}(X=x) && \text{(LOTUS)} \\
> &= -\sum_{x \in \mathcal{R}(X)} \mathbb{P}(X=x) \log \mathbb{P}(X=x). && \text{(definition of } g \text{)}
> \end{aligned}
> \tag{3}$$

> **NOTE:**
>
> **Theorem 2 (Entropy of a continuous random variable)** Let $X$ be a [continuous random variable](random-variables.llms.md#def-continuous-rv) with [probability density function](random-variables.llms.md#def-pdf) $\mathbb{p}(X=x)$. Then
>
> $${\mathbb{H}\mathopen{}\left(X\right)\mathclose{}} = -\int_{x \in \mathcal{R}(X)} \mathbb{p}(X=x) \log \mathbb{p}(X=x) \, dx.$$
>
> The integrand is taken to be $0$ where $\mathbb{p}(X=x) = 0$, because $p \log p \to 0$ as $p \to 0$.

> **NOTE:**
>
> *Proof*. Let $g(x) \stackrel{\text{def}}{=}{\mathbb{s}\mathopen{}\left(x\right)\mathclose{}} = -\log \mathbb{p}(X=x)$. Then [LOTUS](expectation.llms.md#thm-lotus) gives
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
> **Example 3 (Entropy of a uniform random variable)** Let $X$ be [uniformly distributed](random-variables.llms.md#def-uniform) on the interval from $0$ to $a > 0$, as in [Example 2](#exm-surprisal-uniform). By [Theorem 2](#thm-entropy-continuous),
>
> $$\begin{aligned}
> {\mathbb{H}\mathopen{}\left(X\right)\mathclose{}}
> &= -\int_0^a \tfrac{1}{a} \log \tfrac{1}{a} \, dx \\
> &= \log a.
> \end{aligned}$$
>
> Every value has the same [surprisal](#def-surprisal-continuous) $\log a$, so its [expectation](expectation.llms.md#def-expectation) is also $\log a$. With $a = \tfrac{1}{2}$ and logarithms to base 2, the [entropy](#def-entropy) is $-1$ bit. The entropy of a [continuous random variable](random-variables.llms.md#def-continuous-rv) can be negative [\[5\]](#ref-cover2006elements), Example 8.1.1.

> **NOTE:**
>
> *Remark 2* (The base of the logarithm is a unit). With the [natural logarithm](https://morrison-lab.github.io/mds/algebra-exponentials.html#def-natural-log), [entropy](#def-entropy) is measured in [*nats*](https://morrison-lab.github.io/itds/entropy.html#def-nat). With [base](https://morrison-lab.github.io/mds/algebra-exponentials.html#def-logarithm) 2, it is measured in [*bits*](https://morrison-lab.github.io/itds/entropy.html#def-bit). Changing the base multiplies every entropy by the same positive constant. It does not change which distribution has the larger entropy.

> **NOTE:**
>
> **Example 4 (Entropy of a coin flip)** Let $X$ be the result of one flip of a coin with $\mathbb{P}(X=1) = \pi$ and $\mathbb{P}(X=0) = 1 - \pi$ ([Bernoulli distribution](random-variables.llms.md#def-bernoulli)). By [Theorem 1](#thm-entropy-discrete), using logarithms to base 2,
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
> **Theorem 3 (Entropy of a discrete random variable is nonnegative)** Let $X$ be a [discrete random variable](random-variables.llms.md#def-discrete-rv). Then
>
> $${\mathbb{H}\mathopen{}\left(X\right)\mathclose{}} \ge 0.$$

> **NOTE:**
>
> *Proof*. For each value $x$ with $\mathbb{P}(X=x) > 0$, the [probability](probability-basics.llms.md#def-probability) satisfies $\mathbb{P}(X=x) \le 1$, so $\log \mathbb{P}(X=x) \le 0$. Hence the [surprisal](#def-surprisal) ${\mathbb{s}\mathopen{}\left(x\right)\mathclose{}} = -\log \mathbb{P}(X=x)$ is nonnegative. The [expectation of](expectation.llms.md#def-expectation) a nonnegative [random variable](random-variables.llms.md#def-random-variable) is nonnegative, so ${\mathbb{H}\mathopen{}\left(X\right)\mathclose{}} = {\mathbb{E}\mathopen{}\left[{\mathbb{s}\mathopen{}\left(X\right)\mathclose{}}\right]\mathclose{}} \ge 0$.

> **NOTE:**
>
> **Example 5 (Entropy of a random variable that is not random)** Let $X$ be a [discrete random variable](random-variables.llms.md#def-discrete-rv) that takes one value $x_0$ with [probability](probability-basics.llms.md#def-probability) $1$. By [Theorem 1](#thm-entropy-discrete), the [entropy](#def-entropy) of $X$ is
>
> $${\mathbb{H}\mathopen{}\left(X\right)\mathclose{}} = -1 \cdot \log 1 = 0.$$
>
> The value $0$ is the smallest that [Theorem 3](#thm-entropy-discrete-nonnegative) allows, and the fair coin in [Example 4](#exm-entropy-coin) has a larger entropy.

> **NOTE:**
>
> **Theorem 4 (Rescaling changes entropy by the log of the scale)** Let $X$ be a [continuous random variable](random-variables.llms.md#def-continuous-rv) with [entropy](#def-entropy) ${\mathbb{H}\mathopen{}\left(X\right)\mathclose{}}$, and let $a \ne 0$ be a [real number](https://morrison-lab.github.io/mcs/chapters/sets.html#def-real-numbers). Then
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
> **Theorem 5 (Shifting does not change entropy)** Let $X$ be a [continuous random variable](random-variables.llms.md#def-continuous-rv) with [entropy](#def-entropy) ${\mathbb{H}\mathopen{}\left(X\right)\mathclose{}}$, and let $c$ be a [real number](https://morrison-lab.github.io/mcs/chapters/sets.html#def-real-numbers). Then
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
> **Example 6 (Rescaling and shifting a uniform random variable)** Let $X$ be [uniformly distributed](random-variables.llms.md#def-uniform) between $0$ and $1$. By [Example 3](#exm-entropy-uniform) with $a = 1$, the [entropy](#def-entropy) of $X$ is ${\mathbb{H}\mathopen{}\left(X\right)\mathclose{}} = \log 1 = 0$.
>
> For a number $a > 0$, the [random variable](random-variables.llms.md#def-random-variable) $aX$ is uniformly distributed between $0$ and $a$, so [Example 3](#exm-entropy-uniform) gives ${\mathbb{H}\mathopen{}\left(aX\right)\mathclose{}} = \log a$. That value matches [Theorem 4](#thm-entropy-scaling), which gives ${\mathbb{H}\mathopen{}\left(aX\right)\mathclose{}} = {\mathbb{H}\mathopen{}\left(X\right)\mathclose{}} + \log a = 0 + \log a$.
>
> For a number $c$, the random variable $X + c$ is uniformly distributed between $c$ and $c + 1$. Its [density](random-variables.llms.md#def-pdf) is $1$ between $c$ and $c + 1$, so by [Theorem 2](#thm-entropy-continuous), its entropy is $-\int_c^{c+1} 1 \cdot \log 1 \, dx = 0 = {\mathbb{H}\mathopen{}\left(X\right)\mathclose{}}$, as [Theorem 5](#thm-entropy-shift) states.

> **NOTE:**
>
> **Theorem 6 (Entropy of a quantized random variable)** Let $X$ be a [continuous random variable](random-variables.llms.md#def-continuous-rv) whose [density](random-variables.llms.md#def-pdf) is [continuous](https://morrison-lab.github.io/mds/calculus-integration.html#def-continuous) and is $0$ outside a [bounded](https://morrison-lab.github.io/mds/algebra-convexity.html#def-bounded) [interval](https://morrison-lab.github.io/mcs/chapters/subsets.html#def-interval). For a bin width $\Delta > 0$, let $X^\Delta$ be the [discrete random variable](random-variables.llms.md#def-discrete-rv) that equals $i$ when $i\Delta \le X < (i+1)\Delta$. Then
>
> $${\mathbb{H}\mathopen{}\left(X^\Delta\right)\mathclose{}} + \log \Delta \to {\mathbb{H}\mathopen{}\left(X\right)\mathclose{}} \quad \text{as } \Delta \to 0.$$
>
> [\[5\]](#ref-cover2006elements), Theorem 8.3.1

> **NOTE:**
>
> *Proof*. Only [finitely many](https://morrison-lab.github.io/mcs/chapters/cardinality.html#def-finite-set) bins meet the [bounded](https://morrison-lab.github.io/mds/algebra-convexity.html#def-bounded) [interval](https://morrison-lab.github.io/mcs/chapters/subsets.html#def-interval), so ${\mathbb{H}\mathopen{}\left(X^\Delta\right)\mathclose{}}$ is a [finite](https://morrison-lab.github.io/mcs/chapters/cardinality.html#def-finite-set) [sum](https://morrison-lab.github.io/mds/algebra-sums.html#def-summation) over those bins. Because the [density](random-variables.llms.md#def-pdf) is [continuous](https://morrison-lab.github.io/mds/calculus-integration.html#def-continuous), in every bin it takes the value $\mathbb{P}(i\Delta \le X < (i+1)\Delta)/\Delta$ at some point $x_i$ of that bin. If the density is [constant](https://morrison-lab.github.io/mds/algebra-polynomials.html#def-constant-function) on the bin, any point of the bin takes that value. Otherwise $\mathbb{P}(i\Delta \le X < (i+1)\Delta)/\Delta$ equals $\frac{1}{\Delta}\int_{i\Delta}^{(i+1)\Delta} \mathbb{p}(X=x)\,dx$, the density’s [integral](https://morrison-lab.github.io/mds/calculus-integration.html#def-riemann-integral) over the bin divided by the bin’s width, so the value lies strictly between the [minimum](https://morrison-lab.github.io/mds/algebra-basics.html#def-minimum) and the [maximum](https://morrison-lab.github.io/mds/algebra-basics.html#def-maximum) of the density on the closed bin, so by [continuity](https://morrison-lab.github.io/mds/calculus-integration.html#def-continuous) the density takes it at a point strictly between the two, which is inside the bin. By the choice of $x_i$, the [probability mass](random-variables.llms.md#def-pmf) of $X^\Delta$ at $i$ is $\mathbb{P}(X^\Delta = i) = \mathbb{p}(X=x_i)\,\Delta$. By [Theorem 1](#thm-entropy-discrete), with each sum over the bins of positive [probability](probability-basics.llms.md#def-probability) (a bin of probability $0$ adds nothing to the [entropy](#def-entropy)),
>
> $$\begin{aligned}
> {\mathbb{H}\mathopen{}\left(X^\Delta\right)\mathclose{}}
> &= -\sum_i \mathbb{p}(X=x_i)\,\Delta \log \mathopen{}\left(\mathbb{p}(X=x_i)\,\Delta\right)\mathclose{} \\
> &= -\sum_i \Delta\, \mathbb{p}(X=x_i) \log \mathbb{p}(X=x_i) - \sum_i \mathbb{p}(X=x_i)\,\Delta \log \Delta && \text{(log of a product)} \\
> &= -\sum_i \Delta\, \mathbb{p}(X=x_i) \log \mathbb{p}(X=x_i) - \log \Delta. && \text{(the masses sum to } 1 \text{)}
> \end{aligned}$$
>
> Adding $\log \Delta$ to both sides leaves the first sum. A bin of probability $0$ has density $0$ throughout, because a continuous density is never negative, so that bin adds $0$ to this sum too, by the convention $0 \log 0 = 0$ of [Theorem 2](#thm-entropy-continuous). The sum is therefore a [Riemann sum](https://morrison-lab.github.io/mds/calculus-integration.html#def-riemann-sum) for $-\int \mathbb{p}(X=x) \log \mathbb{p}(X=x)\, dx$ over the bounded interval, with mesh $\Delta$ (the bin grid need not line up with where the interval starts and ends, because the density is $0$ outside it), whose [integrand](https://morrison-lab.github.io/mds/calculus-integration.html#def-integrand) is [continuous](https://morrison-lab.github.io/mds/calculus-integration.html#def-continuous). By [Theorem 2](#thm-entropy-continuous), the value of that integral is ${\mathbb{H}\mathopen{}\left(X\right)\mathclose{}}$, and a Riemann sum [converges](https://morrison-lab.github.io/mds/calculus-integration.html#thm-riemann-general) to its [Riemann integral](https://morrison-lab.github.io/mds/calculus-integration.html#def-riemann-integral) as $\Delta \to 0$.

> **NOTE:**
>
> **Corollary 1 (Entropy of a quantized random variable grows without bound)** In the setting of [Theorem 6](#thm-entropy-quantization), the [entropy](#def-entropy) of the quantized variable tends to $\infty$ as the bin width shrinks:
>
> $${\mathbb{H}\mathopen{}\left(X^\Delta\right)\mathclose{}} \to \infty \quad \text{as } \Delta \to 0.$$

> **NOTE:**
>
> *Proof*. By [Theorem 6](#thm-entropy-quantization), ${\mathbb{H}\mathopen{}\left(X^\Delta\right)\mathclose{}} + \log \Delta \to {\mathbb{H}\mathopen{}\left(X\right)\mathclose{}}$ as $\Delta \to 0$. Moving $\log \Delta$ to the other side,
>
> $${\mathbb{H}\mathopen{}\left(X^\Delta\right)\mathclose{}} = \mathopen{}\left({\mathbb{H}\mathopen{}\left(X^\Delta\right)\mathclose{}} + \log \Delta\right)\mathclose{} - \log \Delta.$$
>
> The first quantity on the right tends to ${\mathbb{H}\mathopen{}\left(X\right)\mathclose{}}$, not $\pm\infty$: the [density](random-variables.llms.md#def-pdf) is [continuous](https://morrison-lab.github.io/mds/calculus-integration.html#def-continuous) and $0$ outside a [bounded](https://morrison-lab.github.io/mds/algebra-convexity.html#def-bounded) [interval](https://morrison-lab.github.io/mcs/chapters/subsets.html#def-interval), so $-\mathbb{p}(X=x) \log \mathbb{p}(X=x)$ is continuous there, with the convention $0 \log 0 = 0$, and a [continuous function](https://morrison-lab.github.io/mds/calculus-integration.html#def-continuous) has an [integral](https://morrison-lab.github.io/mds/calculus-integration.html#def-riemann-integral) over a bounded interval. Also, $-\log \Delta \to \infty$ as $\Delta \to 0$, so ${\mathbb{H}\mathopen{}\left(X^\Delta\right)\mathclose{}} \to \infty$.

> **NOTE:**
>
> **Example 7 (Quantizing a uniform random variable)** Let $X$ be [uniformly distributed](random-variables.llms.md#def-uniform) between $0$ and $1$, and let the bin width be $\Delta = 1/n$ for a positive whole number $n$. Then $X^\Delta$ takes each of $n$ values with [probability](probability-basics.llms.md#def-probability) $1/n$, so by [Theorem 1](#thm-entropy-discrete), its [entropy](#def-entropy) is
>
> $${\mathbb{H}\mathopen{}\left(X^\Delta\right)\mathclose{}} = -n \cdot \tfrac{1}{n} \log \tfrac{1}{n} = \log n = -\log \Delta.$$
>
> Hence ${\mathbb{H}\mathopen{}\left(X^\Delta\right)\mathclose{}} + \log \Delta = 0$, which equals ${\mathbb{H}\mathopen{}\left(X\right)\mathclose{}} = 0$. The [density](random-variables.llms.md#def-pdf) of $X$ jumps at $0$ and $1$, so it is not [continuous](https://morrison-lab.github.io/mds/calculus-integration.html#def-continuous), and [Theorem 6](#thm-entropy-quantization) does not apply as stated. Its conclusion still holds here, because the density takes one value on every bin. Measured in [bits](https://morrison-lab.github.io/itds/entropy.html#def-bit), with $n = 2^k$, the entropy is $k$. It tends to $\infty$ as $k$ grows [\[5\]](#ref-cover2006elements), Example 8.3.1, which agrees with [Corollary 1](#cor-entropy-quantization-diverges).

> **NOTE:**
>
> *Remark 3* (Where the discrete formula comes from). Murphy [\[6, Sec. 2.8.1\]](#ref-murphy2012mlpp), p. 56 gives the [discrete](random-variables.llms.md#def-discrete-rv) formula of [Theorem 1](#thm-entropy-discrete) as the definition, and notes that among distributions on $K$ outcomes it is largest, $\log K$, for the uniform distribution.

> **NOTE:**
>
> **Definition 4 (Surprisal under a mass function or density)** Let $X$ be a [random variable](random-variables.llms.md#def-random-variable), and let $q$ be a [probability mass function](random-variables.llms.md#def-pmf) or [density](random-variables.llms.md#def-pdf) on the possible values of $X$. The **surprisal under** $q$ of a possible value $x$ of $X$ is
>
> $${\mathbb{s}_{q}\mathopen{}\left(x\right)\mathclose{}} \stackrel{\text{def}}{=}-\log q(x),$$
>
> with $-\log 0 \stackrel{\text{def}}{=}\infty$. It is the [surprisal](#def-surprisal) (or its [continuous](#def-surprisal-continuous) form) that $x$ would have if $q$ were the [mass function](random-variables.llms.md#def-pmf) or density of $X$, whether or not it is. Evaluating ${\mathbb{s}_{q}\mathopen{}\left(\cdot\right)\mathclose{}}$ at $X$ itself gives the [random variable](random-variables.llms.md#def-random-variable) ${\mathbb{s}_{q}\mathopen{}\left(X\right)\mathclose{}}$, whose value is ${\mathbb{s}_{q}\mathopen{}\left(x\right)\mathclose{}}$ when $X = x$.

> **NOTE:**
>
> **Example 8 (Surprisal of a fair coin’s values under a biased coin’s mass function)**
>
> Let $X$ be a fair coin flip, with $X = 1$ for heads and $X = 0$ for tails, so $X$ has [mass function](random-variables.llms.md#def-pmf) $p$ with $p(1) = p(0) = \tfrac{1}{2}$. Let $q$ be the mass function of the biased coin in [Example 1](#exm-surprisal-coin), with $q(1) = \tfrac{1}{4}$ and $q(0) = \tfrac{3}{4}$. Using [logarithms](https://morrison-lab.github.io/mds/algebra-exponentials.html#def-logarithm) to [base](https://morrison-lab.github.io/mds/algebra-basics.html#def-power-base) 2, so that [surprisal](#def-surprisal) is measured in [bits](https://morrison-lab.github.io/itds/entropy.html#def-bit), the [surprisal under](#def-surprisal-under) $q$ of the two values is
>
> $$\begin{aligned}
> {\mathbb{s}_{q}\mathopen{}\left(1\right)\mathclose{}} &= -\log_2 \tfrac{1}{4} = 2 \text{ bits}, \\
> {\mathbb{s}_{q}\mathopen{}\left(0\right)\mathclose{}} &= -\log_2 \tfrac{3}{4} \approx 0.415 \text{ bits},
> \end{aligned}$$
>
> while their surprisal under $p$ is ${\mathbb{s}_{p}\mathopen{}\left(1\right)\mathclose{}} = {\mathbb{s}_{p}\mathopen{}\left(0\right)\mathclose{}} = -\log_2 \tfrac{1}{2} = 1$ bit. The surprisal under $q$ of each value depends only on $q$. The mass function $p$ of $X$ enters only through how often ${\mathbb{s}_{q}\mathopen{}\left(X\right)\mathclose{}}$ takes each of its two values, $2$ bits and about $0.415$ bits, which here is with [probability](probability-basics.llms.md#def-probability) $\tfrac{1}{2}$ each.

> **NOTE:**
>
> **Definition 5 (Cross-entropy)** Let $X$ be a [random variable](random-variables.llms.md#def-random-variable) with [probability mass function](random-variables.llms.md#def-pmf) or [density](random-variables.llms.md#def-pdf) $p$, and let $q$ be a [mass function](random-variables.llms.md#def-pmf) or density on the same values. The **cross-entropy** of $q$ relative to $p$ [\[7\]](#ref-wikipedia_cross_entropy) is the [expectation](expectation.llms.md#def-expectation), when $X$ has [distribution](random-variables.llms.md#def-distribution) $p$, of the [surprisal under](#def-surprisal-under) $q$ of $X$:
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
> Compute the [cross-entropy](#def-cross-entropy) ${\mathbb{H}\mathopen{}\left(p, q\right)\mathclose{}}$ in bits from its definition.

> **NOTE:**
>
> *Solution 3*. From the definition,
>
> $$\begin{aligned}
> {\mathbb{H}\mathopen{}\left(p, q\right)\mathclose{}}
> &= -\tfrac{1}{2} \log_2 \tfrac{1}{4} - \tfrac{1}{4} \log_2 \tfrac{1}{2} - \tfrac{1}{4} \log_2 \tfrac{1}{4} \\
> &= \tfrac{1}{2} \cdot 2 + \tfrac{1}{4} \cdot 1 + \tfrac{1}{4} \cdot 2 \\
> &= \tfrac{7}{4}.
> \end{aligned}$$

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
> Let $g(k) \stackrel{\text{def}}{=}-\log q_k$, so that $-\log q_X = g(X)$. Since $q_k > 0$ whenever $p_k > 0$, $g(k)$ is finite for every value $k$ that $X$ takes with positive [probability](probability-basics.llms.md#def-probability). By [LOTUS](expectation.llms.md#thm-lotus),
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
> The last line adds the terms with $p_k = 0$, which are $0$ by the convention in [Theorem 7](#thm-cross-entropy-discrete).

> **NOTE:**
>
> **Exercise 6 (Cross-entropy when** $q$ gives zero probability to a possible outcome) Let $p$ and $q$ be [probability mass functions](random-variables.llms.md#def-pmf) on ${\mathopen{}\left\{1, \ldots, K\right\}\mathclose{}}$ with $q_k = 0$ for some $k$ with $p_k > 0$. Let $X$ have [mass function](random-variables.llms.md#def-pmf) $p$, and write $q_X$ for the [random variable](random-variables.llms.md#def-random-variable) that equals $q_k$ when $X = k$.
>
> Find the [cross-entropy](#def-cross-entropy) ${\mathbb{H}\mathopen{}\left(p, q\right)\mathclose{}}$.

> **NOTE:**
>
> *Solution 6*. By [Definition 5](#def-cross-entropy), ${\mathbb{H}\mathopen{}\left(p, q\right)\mathclose{}} = \infty$.

> **NOTE:**
>
> **Exercise 7 (Expected negative log probability when** $q$ gives zero probability to a possible outcome) In the setting of [Exercise 6](#exr-cross-entropy-infinite-expectation), find the [expectation](expectation.llms.md#def-expectation) ${\mathbb{E}\mathopen{}\left[-\log q_X\right]\mathclose{}}$.

> **NOTE:**
>
> *Solution 7*. Here $-\log q_X \ge 0$ always, and $-\log q_X = \infty$ with [probability](probability-basics.llms.md#def-probability) at least $p_k > 0$, so ${\mathbb{E}\mathopen{}\left[-\log q_X\right]\mathclose{}} = \infty$.

> **NOTE:**
>
> **Theorem 7 (Cross-entropy of two mass functions)** Let $p$ and $q$ be [probability mass functions](random-variables.llms.md#def-pmf) on ${\mathopen{}\left\{1, \ldots, K\right\}\mathclose{}}$, with $p_k$ and $q_k$ the probabilities of outcome $k$. Then the [cross-entropy](#def-cross-entropy) is
>
> $${\mathbb{H}\mathopen{}\left(p, q\right)\mathclose{}} = -\sum_{k=1}^{K} p_k \log q_k.$$
>
> A term with $p_k = 0$ is taken to be $0$ whatever $q_k$ is, as for [entropy](#thm-entropy-discrete).

> **NOTE:**
>
> *Proof*. Let $X$ have [mass function](random-variables.llms.md#def-pmf) $p$, and let $g(k) \stackrel{\text{def}}{=}-\log q_k$, so that $-\log q(X) = g(X)$. First suppose $q_k > 0$ whenever $p_k > 0$. Then $g(k)$ is finite for every value $k$ that $X$ takes with positive [probability](probability-basics.llms.md#def-probability), and [LOTUS](expectation.llms.md#thm-lotus) gives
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
> **Theorem 8 (Cross-entropy of two densities)** Let $X$ be a [continuous random variable](random-variables.llms.md#def-continuous-rv) with [density](random-variables.llms.md#def-pdf) $p$ on its [range](random-variables.llms.md#def-range) $\mathcal{R}(X)$, and let $q$ be a density on $\mathcal{R}(X)$. Then the [cross-entropy](#def-cross-entropy) is
>
> $${\mathbb{H}\mathopen{}\left(p, q\right)\mathclose{}} = -\int_{x \in \mathcal{R}(X)} p(x) \log q(x) \, dx.$$
>
> The integrand is taken to be $0$ where $p(x) = 0$. If $\mathbb{P}(q(X) = 0) > 0$, both sides are $\infty$.

> **NOTE:**
>
> *Proof*. Let $g(x) \stackrel{\text{def}}{=}-\log q(x)$, so that $-\log q(X) = g(X)$. Then [LOTUS](expectation.llms.md#thm-lotus) gives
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
> **Example 9 (Cross-entropy of two densities on the unit interval)** Let $p(x) = 1$ and $q(x) = 2x$ for $x \in (0, 1)$ be [densities](random-variables.llms.md#def-pdf). By [Theorem 8](#thm-cross-entropy-continuous), using the natural logarithm,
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
> **Theorem 9 (Cross-entropy of two mass functions is nonnegative)** Let $X$ be a [discrete random variable](random-variables.llms.md#def-discrete-rv) with [probability mass function](random-variables.llms.md#def-pmf) $p$, and let $q$ be a [mass function](random-variables.llms.md#def-pmf) on the same values. Then the [cross-entropy](#def-cross-entropy) of $q$ relative to $p$ is nonnegative:
>
> $${\mathbb{H}\mathopen{}\left(p, q\right)\mathclose{}} \ge 0. \tag{4}$$

> **NOTE:**
>
> *Proof*. For each value $x$ of $X$, the [mass function](random-variables.llms.md#def-pmf) $q$ satisfies $q(x) \le 1$, so $\log q(x) \le 0$. Hence the [surprisal under](#def-surprisal-under) $q$ of $x$, ${\mathbb{s}_{q}\mathopen{}\left(x\right)\mathclose{}} = -\log q(x)$, is nonnegative, and it is $\infty$ when $q(x) = 0$. A nonnegative [random variable](random-variables.llms.md#def-random-variable) has a nonnegative [expectation](expectation.llms.md#def-expectation), so ${\mathbb{H}\mathopen{}\left(p, q\right)\mathclose{}} = {\mathbb{E}_{X \sim p}\mathopen{}\left[{\mathbb{s}_{q}\mathopen{}\left(X\right)\mathclose{}}\right]\mathclose{}} \ge 0$.

> **NOTE:**
>
> **Example 10 (Cross-entropy of two densities can be negative)** The proof of [Theorem 9](#thm-cross-entropy-discrete-nonnegative) uses $q(x) \le 1$, which holds for a [mass function](random-variables.llms.md#def-pmf) but not for a [density](random-variables.llms.md#def-pdf). For a [counterexample](https://morrison-lab.github.io/mcs/chapters/predicates-quantifiers.html#def-counterexample), halve the [interval](https://morrison-lab.github.io/mcs/chapters/subsets.html#def-interval) in [Example 9](#exm-cross-entropy-continuous): let $p(x) = 2$ and $q(x) = 8x$ for $x \in (0, \tfrac{1}{2})$. Both $p$ and $q$ are densities, since $\int_0^{1/2} 2 \, dx = 1$ and $\int_0^{1/2} 8x \, dx = 4 \cdot\mathopen{}\left(\tfrac{1}{2}\right)\mathclose{}^2 = 1$. An [antiderivative](https://morrison-lab.github.io/mds/calculus-integration.html#def-antiderivative) of $\log x$ is $x \log x - x$, so $\int_0^{1/2} \log x \, dx = \tfrac{1}{2} \log \tfrac{1}{2} - \tfrac{1}{2} = -\tfrac{1}{2} \log 2 - \tfrac{1}{2}$. By [Theorem 8](#thm-cross-entropy-continuous), using the [natural logarithm](https://morrison-lab.github.io/mds/algebra-exponentials.html#def-natural-log),
>
> $$\begin{aligned}
> {\mathbb{H}\mathopen{}\left(p, q\right)\mathclose{}}
> &= -\int_0^{1/2} 2 \log (8x) \, dx \\
> &= -\log 8 - 2 \int_0^{1/2} \log x \, dx \\
> &= -3 \log 2 + \mathopen{}\left(\log 2 + 1\right)\mathclose{} \\
> &= 1 - 2 \log 2 \\
> &\approx -0.386 \text{ nats}.
> \end{aligned}
> \tag{5}$$
>
> This [cross-entropy](#def-cross-entropy) is negative because $q(x) > 1$ for $x > \tfrac{1}{8}$, where the [surprisal under](#def-surprisal-under) $q$ of $x$ is negative. The value $1 - 2 \log 2$ is $\log 2$ less than the value $1 - \log 2$ in [Example 9](#exm-cross-entropy-continuous). Halving the interval lowers the [entropy](#def-entropy) of $p$ by the same amount $\log 2$, as [Example 6](#exm-entropy-rescaled-uniform) shows for a rescaled uniform [random variable](random-variables.llms.md#def-random-variable).

> **NOTE:**
>
> **Exercise 8 (Cross-entropy of a mass function with itself)** Let $p = (\tfrac{1}{2}, \tfrac{1}{4}, \tfrac{1}{4})$ be a [probability mass function](random-variables.llms.md#def-pmf) on ${\mathopen{}\left\{1, 2, 3\right\}\mathclose{}}$. Compute the [cross-entropy](#def-cross-entropy) ${\mathbb{H}\mathopen{}\left(p, p\right)\mathclose{}}$ in bits.

> **NOTE:**
>
> *Solution 8*. $$\begin{aligned}
> {\mathbb{H}\mathopen{}\left(p, p\right)\mathclose{}}
> &= -\tfrac{1}{2} \log_2 \tfrac{1}{2} - \tfrac{1}{4} \log_2 \tfrac{1}{4} - \tfrac{1}{4} \log_2 \tfrac{1}{4} \\
> &= \tfrac{1}{2} \cdot 1 + \tfrac{1}{4} \cdot 2 + \tfrac{1}{4} \cdot 2 \\
> &= \tfrac{3}{2} \text{ bits}.
> \end{aligned}$$

> **NOTE:**
>
> **Exercise 9 (Entropy of a random variable with a given mass function)** Let $X$ be a [discrete random variable](random-variables.llms.md#def-discrete-rv) with [probability mass function](random-variables.llms.md#def-pmf) $p = (\tfrac{1}{2}, \tfrac{1}{4}, \tfrac{1}{4})$ on ${\mathopen{}\left\{1, 2, 3\right\}\mathclose{}}$.
>
> Compute the [entropy](#def-entropy) ${\mathbb{H}\mathopen{}\left(X\right)\mathclose{}}$ in bits from its definition.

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
> *Solution 10*. The [entropy](#def-entropy) equals ${\mathbb{H}\mathopen{}\left(p, p\right)\mathclose{}}$, because the two [sums](https://morrison-lab.github.io/mds/algebra-sums.html#def-summation) have the same terms.

> **NOTE:**
>
> **Exercise 11 (Entropy as a cross-entropy, for any mass function)** Let $X$ be a [discrete random variable](random-variables.llms.md#def-discrete-rv) with [probability mass function](random-variables.llms.md#def-pmf) $p$ on ${\mathopen{}\left\{1, \ldots, K\right\}\mathclose{}}$. Show that ${\mathbb{H}\mathopen{}\left(p, p\right)\mathclose{}} = {\mathbb{H}\mathopen{}\left(X\right)\mathclose{}}$.

> **NOTE:**
>
> *Solution 11*. By definition, ${\mathbb{H}\mathopen{}\left(p, p\right)\mathclose{}} = {\mathbb{E}\mathopen{}\left[-\log p(X)\right]\mathclose{}}$. Since $\mathbb{P}(X = k) = p_k$, we have $-\log p(X) = {\mathbb{s}\mathopen{}\left(X\right)\mathclose{}}$, the [surprisal](#def-surprisal) of $X$. So ${\mathbb{H}\mathopen{}\left(p, p\right)\mathclose{}} = {\mathbb{E}\mathopen{}\left[{\mathbb{s}\mathopen{}\left(X\right)\mathclose{}}\right]\mathclose{}} = {\mathbb{H}\mathopen{}\left(X\right)\mathclose{}}$ by the definition of [entropy](#def-entropy).

> **NOTE:**
>
> **Corollary 2 (Entropy is the cross-entropy of a distribution with itself)** Let $X$ be a [random variable](random-variables.llms.md#def-random-variable) with [probability mass function](random-variables.llms.md#def-pmf) or [density](random-variables.llms.md#def-pdf) $p$. Then
>
> $${\mathbb{H}\mathopen{}\left(p, p\right)\mathclose{}} = {\mathbb{H}\mathopen{}\left(X\right)\mathclose{}}.$$

> **NOTE:**
>
> *Proof*. By the definition of [cross-entropy](#def-cross-entropy) with $q = p$, ${\mathbb{H}\mathopen{}\left(p, p\right)\mathclose{}} = {\mathbb{E}\mathopen{}\left[-\log p(X)\right]\mathclose{}}$. The [random variable](random-variables.llms.md#def-random-variable) $-\log p(X)$ is the [surprisal](#def-surprisal) ${\mathbb{s}\mathopen{}\left(X\right)\mathclose{}}$ when $X$ is [discrete](random-variables.llms.md#def-discrete-rv), and its [continuous](#def-surprisal-continuous) form when $X$ is continuous. So ${\mathbb{H}\mathopen{}\left(p, p\right)\mathclose{}}$ is the [expectation of](expectation.llms.md#def-expectation) that surprisal, which is ${\mathbb{H}\mathopen{}\left(X\right)\mathclose{}}$ by the definition of [entropy](#def-entropy).

> **NOTE:**
>
> *Remark 4* (Cross-entropy is an expected surprisal). By definition, the [cross-entropy](#def-cross-entropy) ${\mathbb{H}\mathopen{}\left(p, q\right)\mathclose{}}$ is the [average](expectation.llms.md#def-expectation) [surprisal under](#def-surprisal-under) $q$ of the values drawn from $p$. By [Corollary 2](#cor-cross-entropy-entropy), the average surprisal under $p$ itself is the [entropy](#def-entropy).

> **NOTE:**
>
> **Definition 6 (Log-likelihood ratio)**
>
> Let $X$, $p$, and $q$ be as in [Definition 5](#def-cross-entropy), and let $x$ be a possible value of $X$ with $p(x) > 0$. The **log-likelihood ratio** of $p$ to $q$ at $x$ is $\log \frac{p(x)}{q(x)}$, with $\log \frac{p(x)}{0} \stackrel{\text{def}}{=}\infty$ [\[8\]](#ref-wikipedia_log_likelihood_ratio). Its sign compares how probable $x$ is under the two [distributions](random-variables.llms.md#def-distribution):
>
> - **Positive:** $x$ is more probable under $p$ than under $q$.
> - **Negative:** $x$ is less probable under $p$ than under $q$.
> - **Zero:** $p(x) = q(x)$.
>
> The name comes from deciding whether $p$ or $q$ is the distribution that produced an [observed value](random-variables.llms.md#def-realization) $x$. In that setting, $p(x)$ and $q(x)$ are the [likelihoods](https://morrison-lab.github.io/sds/intro-MLEs.html#def-lik) of the two candidates, and the log-likelihood ratio measures how strongly $x$ favors $p$ over $q$.

> **NOTE:**
>
> **Example 11 (Log-likelihood ratios of a fair coin to a biased coin)**
>
> Let $X$ be the fair coin flip of [Example 8](#exm-surprisal-under-coin), with [mass function](random-variables.llms.md#def-pmf) $p$, and let $q$ be the biased coin’s mass function from the same example. Their values are
>
> $$\begin{aligned}
> p(1) &= p(0) = \tfrac{1}{2}, \\
> q(1) &= \tfrac{1}{4}, \\
> q(0) &= \tfrac{3}{4}.
> \end{aligned}
> \tag{6}$$
>
> Using [logarithms](https://morrison-lab.github.io/mds/algebra-exponentials.html#def-logarithm) to [base](https://morrison-lab.github.io/mds/algebra-basics.html#def-power-base) 2, the [log-likelihood ratios](#def-log-likelihood-ratio) of $p$ to $q$ at the two values are
>
> $$\begin{aligned}
> \log_2 \frac{p(1)}{q(1)} &= \log_2 \frac{1/2}{1/4} = \log_2 2 = 1 \text{ bit}, \\
> \log_2 \frac{p(0)}{q(0)} &= \log_2 \frac{1/2}{3/4} = \log_2 \tfrac{2}{3} \approx -0.585 \text{ bits}.
> \end{aligned}
> \tag{7}$$
>
> Heads is twice as probable under the fair coin as under the biased coin, so its log-likelihood ratio is positive. Tails is less probable under the fair coin, so its log-likelihood ratio is negative.

> **NOTE:**
>
> **Proposition 1 (The log-likelihood ratio is the surprisal under** $q$ minus the surprisal under $p$)
>
> Let $X$, $p$, and $q$ be as in [Definition 5](#def-cross-entropy), and let $x$ be a possible value of $X$ that has positive [probability](probability-basics.llms.md#def-probability) or [density](random-variables.llms.md#def-pdf) under $p$: $p(x) > 0$. Then the [log-likelihood ratio](#def-log-likelihood-ratio) of $p$ to $q$ at $x$ is the amount by which the [surprisal under](#def-surprisal-under) $q$ of $x$ exceeds its surprisal under $p$:
>
> $$\log \frac{p(x)}{q(x)} = {\mathbb{s}_{q}\mathopen{}\left(x\right)\mathclose{}} - {\mathbb{s}_{p}\mathopen{}\left(x\right)\mathclose{}}. \tag{8}$$

> **NOTE:**
>
> *Proof*. Since $p(x) > 0$, ${\mathbb{s}_{p}\mathopen{}\left(x\right)\mathclose{}} = -\log p(x)$ is a [real number](https://morrison-lab.github.io/mcs/chapters/sets.html#def-real-numbers). If $q(x) = 0$, both sides are $\infty$, by the convention $\log \frac{p(x)}{0} \stackrel{\text{def}}{=}\infty$ on the left and $-\log 0 \stackrel{\text{def}}{=}\infty$ on the right. If $q(x) > 0$, then
>
> $$\begin{aligned}
> {\mathbb{s}_{q}\mathopen{}\left(x\right)\mathclose{}} - {\mathbb{s}_{p}\mathopen{}\left(x\right)\mathclose{}}
> &= -\log q(x) + \log p(x) && \text{(surprisal under } q \text{ and under } p \text{)} \\
> &= \log \frac{p(x)}{q(x)}. && \text{(difference of logarithms)}
> \end{aligned}
> \tag{9}$$

> **NOTE:**
>
> **Example 12 (Log-likelihood ratios of two coins from their surprisals)**
>
> For the coins of [Example 11](#exm-log-likelihood-ratio-coins), [Example 8](#exm-surprisal-under-coin) gives the [surprisal under](#def-surprisal-under) $q$ of heads as $2$ [bits](https://morrison-lab.github.io/itds/entropy.html#def-bit) and of tails as about $0.415$ bits, and the surprisal under $p$ of each as $1$ bit. By [Proposition 1](#prp-log-likelihood-ratio-surprisal), the [log-likelihood ratios](#def-log-likelihood-ratio) are
>
> $$\begin{aligned}
> {\mathbb{s}_{q}\mathopen{}\left(1\right)\mathclose{}} - {\mathbb{s}_{p}\mathopen{}\left(1\right)\mathclose{}} &= 2 - 1 = 1 \text{ bit}, \\
> {\mathbb{s}_{q}\mathopen{}\left(0\right)\mathclose{}} - {\mathbb{s}_{p}\mathopen{}\left(0\right)\mathclose{}} &\approx 0.415 - 1 = -0.585 \text{ bits},
> \end{aligned}
> \tag{10}$$
>
> the same values that [Example 11](#exm-log-likelihood-ratio-coins) finds from the [mass functions](random-variables.llms.md#def-pmf).

> **NOTE:**
>
> **Definition 7 (Kullback–Leibler divergence (KL divergence, relative entropy))**
>
> For $X$, $p$ and $q$ as in [Definition 5](#def-cross-entropy), the **Kullback–Leibler divergence** (**KL divergence**, or **relative entropy**) of $q$ from $p$ is the [expectation](expectation.llms.md#def-expectation), when $X$ has [distribution](random-variables.llms.md#def-distribution) $p$, of the [log-likelihood ratio](#def-log-likelihood-ratio) of $p$ to $q$ at $X$, which, as [Proposition 1](#prp-log-likelihood-ratio-surprisal) shows, is the amount by which the [surprisal under](#def-surprisal-under) $q$ of $X$ exceeds its surprisal under $p$:
>
> $${{D_{\mathrm{KL}}}\mathopen{}\left(p \,\Vert\, q\right)\mathclose{}} \stackrel{\text{def}}{=}{\mathbb{E}_{X \sim p}\mathopen{}\left[{\mathbb{s}_{q}\mathopen{}\left(X\right)\mathclose{}} - {\mathbb{s}_{p}\mathopen{}\left(X\right)\mathclose{}}\right]\mathclose{}}.$$
>
> By [Equation 8](#eq-log-likelihood-ratio), the same expectation is ${\mathbb{E}_{X \sim p}\mathopen{}\left[\log \frac{p(X)}{q(X)}\right]\mathclose{}}$, the [expected](expectation.llms.md#def-expectation) log-likelihood ratio [\[9\]](#ref-wikipedia_kl_divergence).
>
> As for [cross-entropy](#def-cross-entropy), the divergence is infinite when $\mathbb{P}(q(X) = 0) > 0$, because ${\mathbb{s}_{q}\mathopen{}\left(x\right)\mathclose{}} = \infty$ when $q(x) = 0$.

> **NOTE:**
>
> **Theorem 10 (KL divergence is cross-entropy minus entropy)** For $X$, $p$ and $q$ as in [Definition 5](#def-cross-entropy), suppose the [cross-entropy](#def-cross-entropy) ${\mathbb{H}\mathopen{}\left(p, q\right)\mathclose{}}$ and the [entropy](#def-entropy) ${\mathbb{H}\mathopen{}\left(X\right)\mathclose{}}$ are [real numbers](https://morrison-lab.github.io/mcs/chapters/sets.html#def-real-numbers). Then the [KL divergence](#def-kl-divergence) is
>
> $${{D_{\mathrm{KL}}}\mathopen{}\left(p \,\Vert\, q\right)\mathclose{}} = {\mathbb{H}\mathopen{}\left(p, q\right)\mathclose{}} - {\mathbb{H}\mathopen{}\left(X\right)\mathclose{}}.$$
>
> This result does not cover the case $\mathbb{P}(q(X) = 0) > 0$, in which the cross-entropy is $\infty$.

> **NOTE:**
>
> *Proof*. By the definition of [cross-entropy](#def-cross-entropy), ${\mathbb{H}\mathopen{}\left(p, q\right)\mathclose{}} = {\mathbb{E}\mathopen{}\left[{\mathbb{s}_{q}\mathopen{}\left(X\right)\mathclose{}}\right]\mathclose{}}$. By [Corollary 2](#cor-cross-entropy-entropy), ${\mathbb{H}\mathopen{}\left(p, p\right)\mathclose{}} = {\mathbb{H}\mathopen{}\left(X\right)\mathclose{}} = {\mathbb{E}\mathopen{}\left[{\mathbb{s}_{p}\mathopen{}\left(X\right)\mathclose{}}\right]\mathclose{}}$. By assumption, both of these [expectations](expectation.llms.md#def-expectation) exist, so [linearity of expectation](expectation.llms.md#thm-linearity-expectation) applies:
>
> $$\begin{aligned}
> {{D_{\mathrm{KL}}}\mathopen{}\left(p \,\Vert\, q\right)\mathclose{}}
> &= {\mathbb{E}\mathopen{}\left[{\mathbb{s}_{q}\mathopen{}\left(X\right)\mathclose{}} - {\mathbb{s}_{p}\mathopen{}\left(X\right)\mathclose{}}\right]\mathclose{}} && \text{(definition)} \\
> &= {\mathbb{E}\mathopen{}\left[{\mathbb{s}_{q}\mathopen{}\left(X\right)\mathclose{}}\right]\mathclose{}} - {\mathbb{E}\mathopen{}\left[{\mathbb{s}_{p}\mathopen{}\left(X\right)\mathclose{}}\right]\mathclose{}} && \text{(linearity of expectation)} \\
> &= {\mathbb{H}\mathopen{}\left(p, q\right)\mathclose{}} - {\mathbb{H}\mathopen{}\left(X\right)\mathclose{}}. && \text{(the two expectations above)}
> \end{aligned}$$

> **NOTE:**
>
> **Theorem 11 (KL divergence of two mass functions)** Let $p$ and $q$ be [probability mass functions](random-variables.llms.md#def-pmf) on ${\mathopen{}\left\{1, \ldots, K\right\}\mathclose{}}$, with $p_k$ and $q_k$ the [probabilities](probability-basics.llms.md#def-probability) of [outcome](probability-basics.llms.md#def-experiment-outcome) $k$, and suppose $q_k > 0$ whenever $p_k > 0$. Then the [KL divergence](#def-kl-divergence) is
>
> $${{D_{\mathrm{KL}}}\mathopen{}\left(p \,\Vert\, q\right)\mathclose{}} = \sum_{k=1}^{K} p_k \log \frac{p_k}{q_k}.$$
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
> **Theorem 12 (Gibbs’ inequality: the divergence is nonnegative)** For $p$ and $q$ as in [Theorem 11](#thm-kl-divergence-discrete), the [KL divergence](#def-kl-divergence) satisfies
>
> $${{D_{\mathrm{KL}}}\mathopen{}\left(p \,\Vert\, q\right)\mathclose{}} \ge 0,$$
>
> with ${{D_{\mathrm{KL}}}\mathopen{}\left(p \,\Vert\, q\right)\mathclose{}} = 0$ exactly when $p_k = q_k$ for every $k$. The [logarithm](https://morrison-lab.github.io/mds/algebra-exponentials.html#def-logarithm) is natural here. Any other logarithm multiplies the divergence by a positive number.

> **NOTE:**
>
> *Proof*. Every [sum](https://morrison-lab.github.io/mds/algebra-sums.html#def-summation) below runs over the $k$ with $p_k > 0$. By [Theorem 11](#thm-kl-divergence-discrete), ${{D_{\mathrm{KL}}}\mathopen{}\left(p \,\Vert\, q\right)\mathclose{}} = \sum_k p_k \log \frac{p_k}{q_k}
> = -\sum_k p_k \log \frac{q_k}{p_k}$.
>
> By [the bound on the logarithm](https://morrison-lab.github.io/vcods/optimization-convexity.html#cor-log-below-tangent), $\log t \le t - 1$ for every $t > 0$, with equality exactly when $t = 1$. Take $t = q_k / p_k$, and multiply by $p_k > 0$:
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
> *Remark 5* (The divergence is not symmetric). In general, ${{D_{\mathrm{KL}}}\mathopen{}\left(p \,\Vert\, q\right)\mathclose{}} \ne {{D_{\mathrm{KL}}}\mathopen{}\left(q \,\Vert\, p\right)\mathclose{}}$, so [KL divergence](#def-kl-divergence) is not a [distance](https://morrison-lab.github.io/lads/linear-algebra-vectors.html#def-distance-metric) between $p$ and $q$.

> **NOTE:**
>
> **Example 13 (Cross-entropy and divergence for two coins)**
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
> Here the cross-entropy is larger than the entropy of $p$, and by [Theorem 10](#thm-kl-divergence-cross-entropy) the divergence is the difference. It is positive, as [Theorem 12](#thm-kl-divergence-nonnegative) requires for $p \ne q$.

> **NOTE:**
>
> **Theorem 13 (Cross-entropy is not symmetric)** Let $p$ be the [mass function](random-variables.llms.md#def-pmf) with $p_k = \tfrac{1}{K}$ for every $k \in {\mathopen{}\left\{1, \ldots, K\right\}\mathclose{}}$, and let $q$ be a mass function on ${\mathopen{}\left\{1, \ldots, K\right\}\mathclose{}}$ that differs from $p$ ($q \ne p$). Then the [cross-entropy](#def-cross-entropy) of $q$ relative to $p$ is larger than the cross-entropy of $p$ relative to $q$:
>
> $${\mathbb{H}\mathopen{}\left(p, q\right)\mathclose{}} > {\mathbb{H}\mathopen{}\left(q, p\right)\mathclose{}}. \tag{11}$$

> **NOTE:**
>
> *Proof*. Let $X$ have [mass function](random-variables.llms.md#def-pmf) $p$. By [Theorem 7](#thm-cross-entropy-discrete),
>
> $$\begin{aligned}
> {\mathbb{H}\mathopen{}\left(q, p\right)\mathclose{}}
> &= -\sum_{k=1}^{K} q_k \log \tfrac{1}{K} && \text{(cross-entropy of two mass functions)} \\
> &= \log K \cdot\sum_{k=1}^{K} q_k && \text{(} -\log \tfrac{1}{K} = \log K \text{)} \\
> &= \log K. && \text{(} q \text{ sums to one)}
> \end{aligned}
> \tag{12}$$
>
> The same steps with $q = p$ give ${\mathbb{H}\mathopen{}\left(p, p\right)\mathclose{}} = \log K$, so the [entropy](#def-entropy) of $X$ is ${\mathbb{H}\mathopen{}\left(X\right)\mathclose{}} = \log K$ by [Corollary 2](#cor-cross-entropy-entropy).
>
> Suppose first that $q_k > 0$ for every $k$. Then each term $-p_k \log q_k$ in [Theorem 7](#thm-cross-entropy-discrete) is a [real number](https://morrison-lab.github.io/mcs/chapters/sets.html#def-real-numbers), so their [sum](https://morrison-lab.github.io/mds/algebra-sums.html#def-summation) ${\mathbb{H}\mathopen{}\left(p, q\right)\mathclose{}}$ is a real number too, and [Theorem 10](#thm-kl-divergence-cross-entropy) applies:
>
> $$\begin{aligned}
> {\mathbb{H}\mathopen{}\left(p, q\right)\mathclose{}}
> &= {\mathbb{H}\mathopen{}\left(X\right)\mathclose{}} + {{D_{\mathrm{KL}}}\mathopen{}\left(p \,\Vert\, q\right)\mathclose{}} && \text{(KL divergence is cross-entropy minus entropy)} \\
> &= \log K + {{D_{\mathrm{KL}}}\mathopen{}\left(p \,\Vert\, q\right)\mathclose{}} && \text{(}{\mathbb{H}\mathopen{}\left(X\right)\mathclose{}} = \log K\text{)} \\
> &> \log K. && \text{(Gibbs' inequality, with } q \ne p \text{)}
> \end{aligned}
> \tag{13}$$
>
> The last step uses [Theorem 12](#thm-kl-divergence-nonnegative), which gives ${{D_{\mathrm{KL}}}\mathopen{}\left(p \,\Vert\, q\right)\mathclose{}} > 0$ because $q \ne p$.
>
> Now suppose that $q_k = 0$ for some $k$. Then $p_k = \tfrac{1}{K} > 0$, so ${\mathbb{H}\mathopen{}\left(p, q\right)\mathclose{}} = \infty > \log K$ by [Theorem 7](#thm-cross-entropy-discrete).
>
> Whether or not $q$ has a zero entry, ${\mathbb{H}\mathopen{}\left(p, q\right)\mathclose{}} > \log K = {\mathbb{H}\mathopen{}\left(q, p\right)\mathclose{}}$. So swapping the two [arguments](https://morrison-lab.github.io/mcs/chapters/functions.html#def-argument) of a [cross-entropy](#def-cross-entropy) can change its value.

> **NOTE:**
>
> **Example 14 (Swapping the two coins)**
>
> Take the fair coin $p = (\tfrac{1}{2}, \tfrac{1}{2})$ and the biased coin $q = (\tfrac{1}{4}, \tfrac{3}{4})$ from [Example 13](#exm-cross-entropy), which found the [cross-entropy](#def-cross-entropy) ${\mathbb{H}\mathopen{}\left(p, q\right)\mathclose{}} = 2 - \tfrac{1}{2} \log_2 3 \approx 1.208$ [bits](https://morrison-lab.github.io/itds/entropy.html#def-bit). Swapping the coins, with [logarithms](https://morrison-lab.github.io/mds/algebra-exponentials.html#def-logarithm) to [base](https://morrison-lab.github.io/mds/algebra-basics.html#def-power-base) 2,
>
> $$\begin{aligned}
> {\mathbb{H}\mathopen{}\left(q, p\right)\mathclose{}} &= -\tfrac{1}{4} \log_2 \tfrac{1}{2} - \tfrac{3}{4} \log_2 \tfrac{1}{2} \\
> &= \tfrac{1}{4} + \tfrac{3}{4} \\
> &= 1 \text{ bit}.
> \end{aligned}
> \tag{14}$$
>
> So ${\mathbb{H}\mathopen{}\left(p, q\right)\mathclose{}} > {\mathbb{H}\mathopen{}\left(q, p\right)\mathclose{}}$, as [Theorem 13](#thm-cross-entropy-asymmetric) requires with $K = 2$.
>
> Swapping can also turn a [real number](https://morrison-lab.github.io/mcs/chapters/sets.html#def-real-numbers) into $\infty$. Let $p = (1, 0)$ be a coin that always shows its first side, and keep the fair coin, now called $q = (\tfrac{1}{2}, \tfrac{1}{2})$. By [Theorem 7](#thm-cross-entropy-discrete),
>
> $$\begin{aligned}
> {\mathbb{H}\mathopen{}\left(p, q\right)\mathclose{}} &= -1 \cdot\log_2 \tfrac{1}{2} - 0 \cdot\log_2 \tfrac{1}{2} = 1 \text{ bit}, \\
> {\mathbb{H}\mathopen{}\left(q, p\right)\mathclose{}} &= -\tfrac{1}{2} \log_2 1 - \tfrac{1}{2} \log_2 0 = \infty.
> \end{aligned}
> \tag{15}$$
>
> The value ${\mathbb{H}\mathopen{}\left(q, p\right)\mathclose{}}$ is $\infty$ because $q$ gives the second side [probability](probability-basics.llms.md#def-probability) $\tfrac{1}{2}$, while $p$ gives that side probability $0$.

> **NOTE:**
>
> *Remark 6* (Where the definitions come from). Murphy [\[6, Sec. 2.8.2\]](#ref-murphy2012mlpp), pp. 57–58 defines the KL divergence and the cross-entropy as above, and gives the coding interpretation: the cross-entropy is the average number of bits needed to encode data from a source with distribution $p$ using a code designed for $q$.

# 2 Divergences

> **NOTE:**
>
> **Definition 8 (Divergence)**
>
> Let ${\mathcal{P}_{K}}$ be the [set](https://morrison-lab.github.io/mcs/chapters/sets.html#def-set) of [probability mass functions](random-variables.llms.md#def-pmf) on ${\mathopen{}\left\{1, \ldots, K\right\}\mathclose{}}$. A **[divergence](https://en.wiktionary.org/wiki/divergence)** on ${\mathcal{P}_{K}}$ [\[10\]](#ref-wikipedia_divergence_statistics) is a [function](https://morrison-lab.github.io/mcs/chapters/functions.html#def-function) $D: {\mathcal{P}_{K}} \times {\mathcal{P}_{K}} \to [0, \infty]$ that is zero exactly when its two [arguments](https://morrison-lab.github.io/mcs/chapters/functions.html#def-argument) are the same [PMF](random-variables.llms.md#def-pmf): [for all](https://morrison-lab.github.io/mcs/chapters/predicates-quantifiers.html#def-universal-quantifier) $p$ and $q$ in ${\mathcal{P}_{K}}$,
>
> $${D\mathopen{}\left(p \,\Vert\, q\right)\mathclose{}} = 0 \iff p = q.
> \tag{16}$$
>
> The value ${D\mathopen{}\left(p \,\Vert\, q\right)\mathclose{}}$ is the divergence of $q$ from $p$.

> **NOTE:**
>
> **Example 15 (The KL divergence is a divergence)**
>
> The [KL divergence](#def-kl-divergence) is a [divergence](#def-divergence) on ${\mathcal{P}_{K}}$. Its values are in $[0, \infty]$, and it is zero exactly when $p = q$:
>
> - **When** $q_k > 0$ whenever $p_k > 0$: [Theorem 12](#thm-kl-divergence-nonnegative) gives ${{D_{\mathrm{KL}}}\mathopen{}\left(p \,\Vert\, q\right)\mathclose{}} \ge 0$, with equality exactly when $p = q$.
> - **Otherwise:** some $k$ has $p_k > 0 = q_k$, so $p \ne q$, and ${{D_{\mathrm{KL}}}\mathopen{}\left(p \,\Vert\, q\right)\mathclose{}} = \infty$ by [Definition 7](#def-kl-divergence).
>
> A divergence need not be [symmetric](https://morrison-lab.github.io/mds/algebra-sums.html#def-commutative), and the KL divergence is not. Let $p = (\tfrac{1}{2}, \tfrac{1}{2})$ and $q = (\tfrac{9}{10}, \tfrac{1}{10})$ be the [mass functions](random-variables.llms.md#def-pmf) of a fair coin and of a coin that lands heads with [probability](probability-basics.llms.md#def-probability) $\tfrac{9}{10}$, with heads as [outcome](probability-basics.llms.md#def-experiment-outcome) 1 and tails as outcome 2. By [Theorem 11](#thm-kl-divergence-discrete), with [logarithms](https://morrison-lab.github.io/mds/algebra-exponentials.html#def-logarithm) to [base](https://morrison-lab.github.io/mds/algebra-basics.html#def-power-base) 2,
>
> $$\begin{aligned}
> {{D_{\mathrm{KL}}}\mathopen{}\left(p \,\Vert\, q\right)\mathclose{}} &= \tfrac{1}{2} \log_2 \tfrac{5}{9} + \tfrac{1}{2} \log_2 5 = \log_2 \tfrac{5}{3} \approx 0.737, \\
> {{D_{\mathrm{KL}}}\mathopen{}\left(q \,\Vert\, p\right)\mathclose{}} &= \tfrac{9}{10} \log_2 \tfrac{9}{5} + \tfrac{1}{10} \log_2 \tfrac{1}{5} \approx 0.531.
> \end{aligned}
> \tag{17}$$

> **NOTE:**
>
> **Example 16 (The KL divergence fails the triangle inequality)**
>
> Take the fair coin $p = (\tfrac{1}{2}, \tfrac{1}{2})$ and the biased coin $q = (\tfrac{9}{10}, \tfrac{1}{10})$ of [Example 15](#exm-divergence-kl), and a third coin $r = (\tfrac{7}{10}, \tfrac{3}{10})$ that lands heads with [probability](probability-basics.llms.md#def-probability) $\tfrac{7}{10}$. By [Theorem 11](#thm-kl-divergence-discrete), with [logarithms](https://morrison-lab.github.io/mds/algebra-exponentials.html#def-logarithm) to [base](https://morrison-lab.github.io/mds/algebra-basics.html#def-power-base) 2,
>
> $$\begin{aligned}
> {{D_{\mathrm{KL}}}\mathopen{}\left(p \,\Vert\, r\right)\mathclose{}} &= \tfrac{1}{2} \log_2 \tfrac{5}{7} + \tfrac{1}{2} \log_2 \tfrac{5}{3} \approx 0.126, \\
> {{D_{\mathrm{KL}}}\mathopen{}\left(r \,\Vert\, q\right)\mathclose{}} &= \tfrac{7}{10} \log_2 \tfrac{7}{9} + \tfrac{3}{10} \log_2 3 \approx 0.222.
> \end{aligned}
> \tag{18}$$
>
> Their [sum](https://morrison-lab.github.io/mds/algebra-sums.html#def-summation), about $0.348$, is less than ${{D_{\mathrm{KL}}}\mathopen{}\left(p \,\Vert\, q\right)\mathclose{}} \approx 0.737$, so going from $p$ to $q$ by way of $r$ costs less, in [KL divergence](#def-kl-divergence), than going directly. A [metric](https://morrison-lab.github.io/lads/linear-algebra-vectors.html#def-distance-metric) can never give a shortcut like this one.

> **NOTE:**
>
> *Remark 7* (Divergences and metrics). A [divergence](#def-divergence) and a [metric](https://morrison-lab.github.io/lads/linear-algebra-vectors.html#def-distance-metric) are both zero exactly when their two [arguments](https://morrison-lab.github.io/mcs/chapters/functions.html#def-argument) coincide. A metric must also be [symmetric](https://morrison-lab.github.io/mds/algebra-sums.html#def-commutative) and satisfy the [triangle inequality](https://morrison-lab.github.io/lads/linear-algebra-vectors.html#def-distance-metric), and a divergence need not do either. [Example 15](#exm-divergence-kl) and [Example 16](#exm-kl-triangle) show that the [KL divergence](#def-kl-divergence) does neither, so a divergence gauges how far one [distribution](random-variables.llms.md#def-distribution) is from another without being a distance between them.

> **NOTE:**
>
> *Remark 8* (Stricter definitions of a divergence). In information geometry, a [divergence](#def-divergence) must also be twice [differentiable](https://morrison-lab.github.io/mds/calculus-derivatives.html#def-differentiable), and its [second derivatives](https://morrison-lab.github.io/mds/calculus-derivatives.html#def-second-derivative) where its two [arguments](https://morrison-lab.github.io/mcs/chapters/functions.html#def-argument) coincide must form a [matrix](https://morrison-lab.github.io/lads/linear-algebra-matrices.html#def-matrix) that [is positive definite](https://morrison-lab.github.io/lads/linear-algebra-definite-matrices.html#def-positive-definite) [\[10\]](#ref-wikipedia_divergence_statistics). The definition here asks only for the zero condition in [Equation 16](#eq-divergence-zero), which is all that the results on this page use.

> **NOTE:**
>
> **Definition 9 (Jensen–Shannon divergence)** Let $p$ and $q$ be in ${\mathcal{P}_{K}}$, the [set](https://morrison-lab.github.io/mcs/chapters/sets.html#def-set) of [probability mass functions](random-variables.llms.md#def-pmf) on ${\mathopen{}\left\{1, \ldots, K\right\}\mathclose{}}$, and let $m \in {\mathcal{P}_{K}}$ be their [average](https://morrison-lab.github.io/lads/linear-algebra-vectors.html#def-mean), with $m_k = \tfrac{1}{2} \mathopen{}\left(p_k + q_k\right)\mathclose{}$ for each $k$. The **Jensen–Shannon divergence** of $p$ and $q$ [\[11\]](#ref-lin1991divergence), [\[12\]](#ref-wikipedia_jensen_shannon) is the average of the [KL divergences](#def-kl-divergence) of $m$ from $p$ and from $q$:
>
> $${{D_{\mathrm{JS}}}\mathopen{}\left(p \,\Vert\, q\right)\mathclose{}} \stackrel{\text{def}}{=}\tfrac{1}{2} {{D_{\mathrm{KL}}}\mathopen{}\left(p \,\Vert\, m\right)\mathclose{}} + \tfrac{1}{2} {{D_{\mathrm{KL}}}\mathopen{}\left(q \,\Vert\, m\right)\mathclose{}}.
> \tag{19}$$

> **NOTE:**
>
> **Example 17 (Jensen–Shannon divergence of two coins)**
>
> Take the fair coin $p = (\tfrac{1}{2}, \tfrac{1}{2})$ and the biased coin $q = (\tfrac{9}{10}, \tfrac{1}{10})$ of [Example 15](#exm-divergence-kl). Their [average](https://morrison-lab.github.io/lads/linear-algebra-vectors.html#def-mean) is $m = (\tfrac{7}{10}, \tfrac{3}{10})$. By [Theorem 11](#thm-kl-divergence-discrete), with [logarithms](https://morrison-lab.github.io/mds/algebra-exponentials.html#def-logarithm) to [base](https://morrison-lab.github.io/mds/algebra-basics.html#def-power-base) 2,
>
> $$\begin{aligned}
> {{D_{\mathrm{KL}}}\mathopen{}\left(p \,\Vert\, m\right)\mathclose{}} &= \tfrac{1}{2} \log_2 \tfrac{5}{7} + \tfrac{1}{2} \log_2 \tfrac{5}{3} \approx 0.126, \\
> {{D_{\mathrm{KL}}}\mathopen{}\left(q \,\Vert\, m\right)\mathclose{}} &= \tfrac{9}{10} \log_2 \tfrac{9}{7} + \tfrac{1}{10} \log_2 \tfrac{1}{3} \approx 0.168, \\
> {{D_{\mathrm{JS}}}\mathopen{}\left(p \,\Vert\, q\right)\mathclose{}} &= \tfrac{1}{2} \mathopen{}\left(0.126 + 0.168\right)\mathclose{} \approx 0.147.
> \end{aligned}
> \tag{20}$$
>
> Swapping $p$ and $q$ leaves $m$ unchanged and swaps the two terms of [Equation 19](#eq-js-divergence), so ${{D_{\mathrm{JS}}}\mathopen{}\left(q \,\Vert\, p\right)\mathclose{}} \approx 0.147$ too. The [KL divergence](#def-kl-divergence) of the same two coins has ${{D_{\mathrm{KL}}}\mathopen{}\left(p \,\Vert\, q\right)\mathclose{}} \approx 0.737$ but ${{D_{\mathrm{KL}}}\mathopen{}\left(q \,\Vert\, p\right)\mathclose{}} \approx 0.531$.

> **NOTE:**
>
> **Exercise 12 (Jensen–Shannon divergence from a coin that never lands tails)** Let $p = (\tfrac{1}{2}, \tfrac{1}{2})$ be the fair coin of [Example 17](#exm-js-divergence-coins), and let $q = (1, 0)$ be a coin that always lands heads. The [KL divergence](#def-kl-divergence) ${{D_{\mathrm{KL}}}\mathopen{}\left(p \,\Vert\, q\right)\mathclose{}}$ is infinite by [Definition 7](#def-kl-divergence), because $p$ gives tails positive [probability](probability-basics.llms.md#def-probability) and $q$ gives it none.
>
> > **TIP:**
> >
> > Find the [average](https://morrison-lab.github.io/lads/linear-algebra-vectors.html#def-mean) $m$ of $p$ and $q$ first, as in [Definition 9](#def-js-divergence), then use [Theorem 11](#thm-kl-divergence-discrete) for each of the two [KL divergences](#def-kl-divergence) from $m$.
>
> Compute the [Jensen–Shannon divergence](#def-js-divergence) ${{D_{\mathrm{JS}}}\mathopen{}\left(p \,\Vert\, q\right)\mathclose{}}$ in [bits](https://morrison-lab.github.io/itds/entropy.html#def-bit).

> **NOTE:**
>
> *Solution 12*. This solution uses $m = (\tfrac{3}{4}, \tfrac{1}{4})$, the [average](https://morrison-lab.github.io/lads/linear-algebra-vectors.html#def-mean) of $p$ and $q$. By [Theorem 11](#thm-kl-divergence-discrete), with [logarithms](https://morrison-lab.github.io/mds/algebra-exponentials.html#def-logarithm) to [base](https://morrison-lab.github.io/mds/algebra-basics.html#def-power-base) 2, and dropping the term of ${{D_{\mathrm{KL}}}\mathopen{}\left(q \,\Vert\, m\right)\mathclose{}}$ with $q_2 = 0$,
>
> $$\begin{aligned}
> {{D_{\mathrm{KL}}}\mathopen{}\left(p \,\Vert\, m\right)\mathclose{}} &= \tfrac{1}{2} \log_2 \tfrac{2}{3} + \tfrac{1}{2} \log_2 2 \approx 0.208, \\
> {{D_{\mathrm{KL}}}\mathopen{}\left(q \,\Vert\, m\right)\mathclose{}} &= 1 \cdot\log_2 \tfrac{4}{3} \approx 0.415, \\
> {{D_{\mathrm{JS}}}\mathopen{}\left(p \,\Vert\, q\right)\mathclose{}} &= \tfrac{1}{2} \mathopen{}\left(0.208 + 0.415\right)\mathclose{} \approx 0.311 \text{ bits}.
> \end{aligned}
> \tag{21}$$
>
> The [Jensen–Shannon divergence](#def-js-divergence) is a [real number](https://morrison-lab.github.io/mcs/chapters/sets.html#def-real-numbers), although ${{D_{\mathrm{KL}}}\mathopen{}\left(p \,\Vert\, q\right)\mathclose{}} = \infty$.

> **NOTE:**
>
> **Exercise 13 (The Jensen–Shannon divergence as a divergence)** The [KL divergence](#def-kl-divergence) is a [divergence](#def-divergence) that can be infinite. The [Jensen–Shannon divergence](#def-js-divergence) [averages](https://morrison-lab.github.io/lads/linear-algebra-vectors.html#def-mean) two KL divergences from the average $m$ of $p$ and $q$.
>
> > **TIP:**
> >
> > Use [Theorem 11](#thm-kl-divergence-discrete) and [Theorem 12](#thm-kl-divergence-nonnegative), after checking that $m_k > 0$ wherever $p_k > 0$ or $q_k > 0$.
>
> Show that ${{D_{\mathrm{JS}}}\mathopen{}\left(p \,\Vert\, q\right)\mathclose{}}$ is a [real number](https://morrison-lab.github.io/mcs/chapters/sets.html#def-real-numbers) in $[0, \infty)$ [for all](https://morrison-lab.github.io/mcs/chapters/predicates-quantifiers.html#def-universal-quantifier) $p$ and $q$ in ${\mathcal{P}_{K}}$, and that ${{D_{\mathrm{JS}}}\mathopen{}\left(p \,\Vert\, q\right)\mathclose{}} = 0$ exactly when $p = q$.

> **NOTE:**
>
> *Solution 13*. Let $m$ be the [average](https://morrison-lab.github.io/lads/linear-algebra-vectors.html#def-mean) of $p$ and $q$, as in [Definition 9](#def-js-divergence). For each $k$ with $p_k > 0$, $m_k = \tfrac{1}{2} \mathopen{}\left(p_k + q_k\right)\mathclose{} \ge \tfrac{1}{2} p_k > 0$. Likewise $m_k > 0$ for each $k$ with $q_k > 0$. So [Theorem 11](#thm-kl-divergence-discrete) applies to ${{D_{\mathrm{KL}}}\mathopen{}\left(p \,\Vert\, m\right)\mathclose{}}$ and to ${{D_{\mathrm{KL}}}\mathopen{}\left(q \,\Vert\, m\right)\mathclose{}}$, and writes each as a [sum](https://morrison-lab.github.io/mds/algebra-sums.html#def-summation) of $K$ [real numbers](https://morrison-lab.github.io/mcs/chapters/sets.html#def-real-numbers). By [Theorem 12](#thm-kl-divergence-nonnegative), each is also at least $0$. So their average, ${{D_{\mathrm{JS}}}\mathopen{}\left(p \,\Vert\, q\right)\mathclose{}}$, is a real number in $[0, \infty)$.
>
> The average of two nonnegative numbers is $0$ exactly when both are $0$. By [Theorem 12](#thm-kl-divergence-nonnegative), ${{D_{\mathrm{KL}}}\mathopen{}\left(p \,\Vert\, m\right)\mathclose{}} = 0$ exactly when $p = m$, and ${{D_{\mathrm{KL}}}\mathopen{}\left(q \,\Vert\, m\right)\mathclose{}} = 0$ exactly when $q = m$. If $p = q$, then $m = p = q$, so both [KL divergences](#def-kl-divergence) are $0$. Conversely, if $p = m$, then $p_k = \tfrac{1}{2} \mathopen{}\left(p_k + q_k\right)\mathclose{}$ for each $k$, which gives $p_k = q_k$, so $p = q$. Hence ${{D_{\mathrm{JS}}}\mathopen{}\left(p \,\Vert\, q\right)\mathclose{}} = 0$ exactly when $p = q$.

> **NOTE:**
>
> **Theorem 14 (The Jensen–Shannon divergence is a divergence with real values)** The [Jensen–Shannon divergence](#def-js-divergence) is a [divergence](#def-divergence) on ${\mathcal{P}_{K}}$ whose values are [real numbers](https://morrison-lab.github.io/mcs/chapters/sets.html#def-real-numbers): [for all](https://morrison-lab.github.io/mcs/chapters/predicates-quantifiers.html#def-universal-quantifier) $p$ and $q$ in ${\mathcal{P}_{K}}$,
>
> $${{D_{\mathrm{JS}}}\mathopen{}\left(p \,\Vert\, q\right)\mathclose{}} \in [0, \infty),
> \tag{22}$$
>
> with ${{D_{\mathrm{JS}}}\mathopen{}\left(p \,\Vert\, q\right)\mathclose{}} = 0$ exactly when $p = q$.

> **NOTE:**
>
> *Proof*. Let $m$ be the [average](https://morrison-lab.github.io/lads/linear-algebra-vectors.html#def-mean) of $p$ and $q$. Wherever $p_k > 0$, $m_k \ge \tfrac{1}{2} p_k$, so $m_k > 0$, and wherever $q_k > 0$, $m_k \ge \tfrac{1}{2} q_k$, so $m_k > 0$ there too. So [Theorem 11](#thm-kl-divergence-discrete) writes ${{D_{\mathrm{KL}}}\mathopen{}\left(p \,\Vert\, m\right)\mathclose{}}$ and ${{D_{\mathrm{KL}}}\mathopen{}\left(q \,\Vert\, m\right)\mathclose{}}$ as [sums](https://morrison-lab.github.io/mds/algebra-sums.html#def-summation) of $K$ [real numbers](https://morrison-lab.github.io/mcs/chapters/sets.html#def-real-numbers) each, and [Theorem 12](#thm-kl-divergence-nonnegative) gives ${{D_{\mathrm{KL}}}\mathopen{}\left(p \,\Vert\, m\right)\mathclose{}} \ge 0$ and ${{D_{\mathrm{KL}}}\mathopen{}\left(q \,\Vert\, m\right)\mathclose{}} \ge 0$. Their average ${{D_{\mathrm{JS}}}\mathopen{}\left(p \,\Vert\, q\right)\mathclose{}}$ is then in $[0, \infty)$.
>
> The average is $0$ exactly when ${{D_{\mathrm{KL}}}\mathopen{}\left(p \,\Vert\, m\right)\mathclose{}} = 0$ and ${{D_{\mathrm{KL}}}\mathopen{}\left(q \,\Vert\, m\right)\mathclose{}} = 0$, which by [Theorem 12](#thm-kl-divergence-nonnegative) holds exactly when $p = m$ and $q = m$. Since $p_k = m_k$ holds exactly when $p_k = q_k$, both hold exactly when $p = q$.

> **NOTE:**
>
> **Example 18 (A coin has Jensen–Shannon divergence zero from itself)**
>
> For the fair coin $p = (\tfrac{1}{2}, \tfrac{1}{2})$, the [average](https://morrison-lab.github.io/lads/linear-algebra-vectors.html#def-mean) of $p$ with itself is $m = p$, so both terms of [Equation 19](#eq-js-divergence) are ${{D_{\mathrm{KL}}}\mathopen{}\left(p \,\Vert\, p\right)\mathclose{}} = 0$, and the [Jensen–Shannon divergence](#def-js-divergence) ${{D_{\mathrm{JS}}}\mathopen{}\left(p \,\Vert\, p\right)\mathclose{}}$ is $0$. For the two different coins of [Example 17](#exm-js-divergence-coins), ${{D_{\mathrm{JS}}}\mathopen{}\left(p \,\Vert\, q\right)\mathclose{}} \approx 0.147 > 0$, as [Theorem 14](#thm-js-divergence-is-divergence) requires.

> **NOTE:**
>
> **Exercise 14 (An upper bound on the Jensen–Shannon divergence)** The [Jensen–Shannon divergence](#def-js-divergence) is less than $\infty$ by [Theorem 14](#thm-js-divergence-is-divergence), and in fact it never exceeds a fixed number that depends on neither $p$ nor $q$.
>
> > **TIP:**
> >
> > Use [Theorem 11](#thm-kl-divergence-discrete) to write ${{D_{\mathrm{KL}}}\mathopen{}\left(p \,\Vert\, m\right)\mathclose{}}$ as a [sum](https://morrison-lab.github.io/mds/algebra-sums.html#def-summation) over the $k$ with $p_k > 0$, and [bound](https://morrison-lab.github.io/mcs/chapters/subsets.html#def-bound) each [ratio](https://morrison-lab.github.io/mds/algebra-sums.html#def-ratio) $p_k / m_k$, where $m$ is the [average](https://morrison-lab.github.io/lads/linear-algebra-vectors.html#def-mean) of $p$ and $q$.
>
> Show that ${{D_{\mathrm{JS}}}\mathopen{}\left(p \,\Vert\, q\right)\mathclose{}} \le \log 2$ [for all](https://morrison-lab.github.io/mcs/chapters/predicates-quantifiers.html#def-universal-quantifier) $p$ and $q$ in ${\mathcal{P}_{K}}$, with equality exactly when no $k$ has both $p_k > 0$ and $q_k > 0$.

> **NOTE:**
>
> *Solution 14*. Let $m$ be the [average](https://morrison-lab.github.io/lads/linear-algebra-vectors.html#def-mean) of $p$ and $q$. For each $k$ with $p_k > 0$, $m_k = \tfrac{1}{2} \mathopen{}\left(p_k + q_k\right)\mathclose{} \ge \tfrac{1}{2} p_k$, so $p_k / m_k \le 2$, with equality exactly when $q_k = 0$. The [logarithm](https://morrison-lab.github.io/mds/algebra-exponentials.html#def-logarithm) is increasing, so by [Theorem 11](#thm-kl-divergence-discrete), with every [sum](https://morrison-lab.github.io/mds/algebra-sums.html#def-summation) over the $k$ with $p_k > 0$,
>
> $$\begin{aligned}
> {{D_{\mathrm{KL}}}\mathopen{}\left(p \,\Vert\, m\right)\mathclose{}}
> &= \sum_k p_k \log \frac{p_k}{m_k} \\
> &\le \sum_k p_k \log 2 \\
> &= \log 2,
> \end{aligned}
> \tag{23}$$
>
> with equality exactly when $q_k = 0$ for every $k$ with $p_k > 0$. In the same way, ${{D_{\mathrm{KL}}}\mathopen{}\left(q \,\Vert\, m\right)\mathclose{}} \le \log 2$, with equality exactly when $p_k = 0$ for every $k$ with $q_k > 0$. So ${{D_{\mathrm{JS}}}\mathopen{}\left(p \,\Vert\, q\right)\mathclose{}}$, the average of the two, is at most $\log 2$. The average is $\log 2$ exactly when both [bounds](https://morrison-lab.github.io/mcs/chapters/subsets.html#def-bound) hold with equality, which is exactly when no $k$ has both $p_k > 0$ and $q_k > 0$.

> **NOTE:**
>
> **Theorem 15 (The Jensen–Shannon divergence is at most one bit)** [For all](https://morrison-lab.github.io/mcs/chapters/predicates-quantifiers.html#def-universal-quantifier) $p$ and $q$ in ${\mathcal{P}_{K}}$, the [Jensen–Shannon divergence](#def-js-divergence) satisfies
>
> $${{D_{\mathrm{JS}}}\mathopen{}\left(p \,\Vert\, q\right)\mathclose{}} \le \log 2,
> \tag{24}$$
>
> which is $1$ bit with [logarithms](https://morrison-lab.github.io/mds/algebra-exponentials.html#def-logarithm) to [base](https://morrison-lab.github.io/mds/algebra-basics.html#def-power-base) 2. Equality holds exactly when no $k$ has both $p_k > 0$ and $q_k > 0$.

> **NOTE:**
>
> *Proof*. Let $m$ be the [average](https://morrison-lab.github.io/lads/linear-algebra-vectors.html#def-mean) of $p$ and $q$. Every [sum](https://morrison-lab.github.io/mds/algebra-sums.html#def-summation) below runs over the $k$ with $p_k > 0$. For each such $k$, $m_k \ge \tfrac{1}{2} p_k$, so $\log \mathopen{}\left(p_k / m_k\right)\mathclose{} \le \log 2$, with equality exactly when $q_k = 0$. By [Theorem 11](#thm-kl-divergence-discrete),
>
> $$\begin{aligned}
> {{D_{\mathrm{KL}}}\mathopen{}\left(p \,\Vert\, m\right)\mathclose{}}
> &= \sum_k p_k \log \frac{p_k}{m_k} && \text{(KL divergence of two mass functions)} \\
> &\le \sum_k p_k \log 2 && \text{(bound each term)} \\
> &= \log 2, && \text{(} p \text{ sums to one)}
> \end{aligned}
> \tag{25}$$
>
> with equality exactly when $q_k = 0$ for every $k$ with $p_k > 0$. Swapping $p$ and $q$ gives ${{D_{\mathrm{KL}}}\mathopen{}\left(q \,\Vert\, m\right)\mathclose{}} \le \log 2$, with equality exactly when $p_k = 0$ for every $k$ with $q_k > 0$. Averaging the two [bounds](https://morrison-lab.github.io/mcs/chapters/subsets.html#def-bound) gives [Equation 24](#eq-js-divergence-bound), with equality exactly when both bounds are equalities.

> **NOTE:**
>
> **Example 19 (Two coins that never agree have Jensen–Shannon divergence one bit)**
>
> Let $p = (1, 0)$ be a coin that always lands heads and $q = (0, 1)$ a coin that always lands tails. No [outcome](probability-basics.llms.md#def-experiment-outcome) has positive [probability](probability-basics.llms.md#def-probability) under both, so [Theorem 15](#thm-js-divergence-bound) says that ${{D_{\mathrm{JS}}}\mathopen{}\left(p \,\Vert\, q\right)\mathclose{}} = \log 2$. Directly, the [average](https://morrison-lab.github.io/lads/linear-algebra-vectors.html#def-mean) of $p$ and $q$ is $m = (\tfrac{1}{2}, \tfrac{1}{2})$, and with [logarithms](https://morrison-lab.github.io/mds/algebra-exponentials.html#def-logarithm) to [base](https://morrison-lab.github.io/mds/algebra-basics.html#def-power-base) 2,
>
> $$\begin{aligned}
> {{D_{\mathrm{KL}}}\mathopen{}\left(p \,\Vert\, m\right)\mathclose{}} &= 1 \cdot\log_2 \frac{1}{1/2} = 1, \\
> {{D_{\mathrm{KL}}}\mathopen{}\left(q \,\Vert\, m\right)\mathclose{}} &= 1 \cdot\log_2 \frac{1}{1/2} = 1, \\
> {{D_{\mathrm{JS}}}\mathopen{}\left(p \,\Vert\, q\right)\mathclose{}} &= \tfrac{1}{2} \mathopen{}\left(1 + 1\right)\mathclose{} = 1 \text{ bit}.
> \end{aligned}
> \tag{26}$$
>
> The two coins of [Example 17](#exm-js-divergence-coins) share both outcomes, and their [Jensen–Shannon divergence](#def-js-divergence), about $0.147$ [bits](https://morrison-lab.github.io/itds/entropy.html#def-bit), is well below the $1$-bit ceiling in [Theorem 15](#thm-js-divergence-bound).

> **NOTE:**
>
> **Definition 10 (Total variation distance, statistical distance, variational distance)** Let $p$ and $q$ be in ${\mathcal{P}_{K}}$, the [set](https://morrison-lab.github.io/mcs/chapters/sets.html#def-set) of [probability mass functions](random-variables.llms.md#def-pmf) on ${\mathopen{}\left\{1, \ldots, K\right\}\mathclose{}}$. The **total variation distance**, **statistical distance**, or **variational distance** between $p$ and $q$ [\[13\]](#ref-wikipedia_total_variation) is the largest difference between the [probabilities](probability-basics.llms.md#def-probability) that $p$ and $q$ give to the same [event](probability-basics.llms.md#def-event):
>
> $${{d_{\mathrm{TV}}}\mathopen{}\left(p, q\right)\mathclose{}} \stackrel{\text{def}}{=}\max_{A \subseteq {\mathopen{}\left\{1, \ldots, K\right\}\mathclose{}}} \mathopen{}\left|\sum_{k \in A} p_k - \sum_{k \in A} q_k\right|\mathclose{}.
> \tag{27}$$

> **NOTE:**
>
> **Example 20 (Total variation distance between two coins)** Take the fair coin $p = (\tfrac{1}{2}, \tfrac{1}{2})$ and the biased coin $q = (\tfrac{9}{10}, \tfrac{1}{10})$ of [Example 15](#exm-divergence-kl). The [events](probability-basics.llms.md#def-event) are the four [subsets](https://morrison-lab.github.io/mcs/chapters/subsets.html#def-subset) of ${\mathopen{}\left\{1, 2\right\}\mathclose{}}$, and the difference between their [probabilities](probability-basics.llms.md#def-probability) under $p$ and under $q$ is:
>
> - **No [outcome](probability-basics.llms.md#def-experiment-outcome),** $A = \emptyset$: $\mathopen{}\left|0 - 0\right|\mathclose{} = 0$.
> - **Heads,** $A = {\mathopen{}\left\{1\right\}\mathclose{}}$: $\mathopen{}\left|\tfrac{1}{2} - \tfrac{9}{10}\right|\mathclose{} = \tfrac{2}{5}$.
> - **Tails,** $A = {\mathopen{}\left\{2\right\}\mathclose{}}$: $\mathopen{}\left|\tfrac{1}{2} - \tfrac{1}{10}\right|\mathclose{} = \tfrac{2}{5}$.
> - **Either outcome,** $A = {\mathopen{}\left\{1, 2\right\}\mathclose{}}$: $\mathopen{}\left|1 - 1\right|\mathclose{} = 0$.
>
> The largest difference is $\tfrac{2}{5}$, so the [total variation distance](#def-tv-distance) is ${{d_{\mathrm{TV}}}\mathopen{}\left(p, q\right)\mathclose{}} = \tfrac{2}{5}$. [Figure 1](#fig-tv-distance-coins) shows the two [mass functions](random-variables.llms.md#def-pmf): $q$ moves $\tfrac{2}{5}$ of the probability of tails onto heads, and that shifted amount is the distance.
>
> Show code
>
> ``` downlit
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
> > [![Side-by-side bars for heads and tails. The fair coin has 0.5 on each outcome. The biased coin has 0.9 on heads and 0.1 on tails, so its heads bar is 0.4 taller and its tails bar is 0.4 shorter than the fair coin's. ](entropy_files/figure-html/fig-tv-distance-coins-1.png)](entropy_files/figure-html/fig-tv-distance-coins-1.png "Figure 1: Mass functions of a fair coin and a coin biased toward heads")
> >
> > Figure 1: Mass functions of a fair coin and a coin biased toward heads

> **NOTE:**
>
> **Exercise 15 (Total variation distance from the outcome probabilities)** The [total variation distance](#def-tv-distance) is a [maximum](https://morrison-lab.github.io/mds/algebra-basics.html#def-maximum) over all $2^K$ [events](probability-basics.llms.md#def-event), so computing it from its definition requires checking every event, as [Example 20](#exm-tv-distance-coins) does for $K = 2$. Writing the distance in terms of the [outcome](probability-basics.llms.md#def-experiment-outcome) [probabilities](probability-basics.llms.md#def-probability) alone avoids that search.
>
> > **TIP:**
> >
> > Let $B$ be the [set](https://morrison-lab.github.io/mcs/chapters/sets.html#def-set) of $k$ with $p_k > q_k$, and compare the difference for any [event](probability-basics.llms.md#def-event) $A$ with the differences for $B$ and for its [complement](probability-basics.llms.md#def-complement).
>
> Show that ${{d_{\mathrm{TV}}}\mathopen{}\left(p, q\right)\mathclose{}} = \tfrac{1}{2} \sum_{k=1}^{K} \mathopen{}\left|p_k - q_k\right|\mathclose{}$ [for all](https://morrison-lab.github.io/mcs/chapters/predicates-quantifiers.html#def-universal-quantifier) $p$ and $q$ in ${\mathcal{P}_{K}}$.

> **NOTE:**
>
> *Solution 15*. For each $k$, let $d_k \stackrel{\text{def}}{=}p_k - q_k$ denote the difference of the two [probabilities](probability-basics.llms.md#def-probability). Both $p$ and $q$ [sum](https://morrison-lab.github.io/mds/algebra-sums.html#def-summation) to one, so $\sum_{k=1}^{K} d_k = 0$. Let $B$ be the [set](https://morrison-lab.github.io/mcs/chapters/sets.html#def-set) of $k$ with $d_k > 0$, and let $s \stackrel{\text{def}}{=}\sum_{k \in B} d_k$. The terms outside $B$ then sum to $-s$, and each of them is at most $0$, so
>
> $$\sum_{k=1}^{K} \mathopen{}\left|d_k\right|\mathclose{} = \sum_{k \in B} d_k - \sum_{k \notin B} d_k = s + s = 2s.
> \tag{28}$$
>
> For any [event](probability-basics.llms.md#def-event) $A \subseteq {\mathopen{}\left\{1, \ldots, K\right\}\mathclose{}}$, the difference $\sum_{k \in A} d_k$ is at most $s$, because dropping the terms of $A$ outside $B$, which are at most $0$, and adding the terms of $B$ outside $A$, which are positive, can only increase it. In the same way, $\sum_{k \in A} d_k$ is at least $\sum_{k \notin B} d_k = -s$. So $\mathopen{}\left|\sum_{k \in A} d_k\right|\mathclose{} \le s$ for every $A$, and $A = B$ attains $s$. The [maximum](https://morrison-lab.github.io/mds/algebra-basics.html#def-maximum) in [Definition 10](#def-tv-distance) is therefore $s = \tfrac{1}{2} \sum_{k=1}^{K} \mathopen{}\left|p_k - q_k\right|\mathclose{}$.

> **NOTE:**
>
> **Theorem 16 (Total variation distance is half the sum of absolute differences)** [For all](https://morrison-lab.github.io/mcs/chapters/predicates-quantifiers.html#def-universal-quantifier) $p$ and $q$ in ${\mathcal{P}_{K}}$, the [total variation distance](#def-tv-distance) is half the [sum](https://morrison-lab.github.io/mds/algebra-sums.html#def-summation) of the [absolute differences](https://morrison-lab.github.io/mds/algebra-basics.html#def-absolute-value) between their [outcome](probability-basics.llms.md#def-experiment-outcome) [probabilities](probability-basics.llms.md#def-probability):
>
> $${{d_{\mathrm{TV}}}\mathopen{}\left(p, q\right)\mathclose{}} = \tfrac{1}{2} \sum_{k=1}^{K} \mathopen{}\left|p_k - q_k\right|\mathclose{}.
> \tag{29}$$
>
> The largest difference in [Equation 27](#eq-tv-distance) is attained by the [event](probability-basics.llms.md#def-event) $B = {{\mathopen{}\left\{k : p_k > q_k\right\}\mathclose{}}}$.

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
> \tag{30}$$
>
> In the same way, $\sum_{k \in A} d_k \ge \sum_{k \notin B} d_k = -s$. So $\mathopen{}\left|\sum_{k \in A} d_k\right|\mathclose{} \le s$ for every event $A$, with equality for $A = B$, and the [maximum](https://morrison-lab.github.io/mds/algebra-basics.html#def-maximum) in [Equation 27](#eq-tv-distance) is $s = \tfrac{1}{2} \sum_{k=1}^{K} \mathopen{}\left|d_k\right|\mathclose{}$.

> **NOTE:**
>
> **Example 21 (Total variation distance between two mass functions on three outcomes)**
>
> Let $p = (\tfrac{1}{2}, \tfrac{1}{4}, \tfrac{1}{4})$ and $q = (\tfrac{1}{4}, \tfrac{1}{2}, \tfrac{1}{4})$, the [mass functions](random-variables.llms.md#def-pmf) of [Exercise 3](#exr-cross-entropy-numeric-definition). By [Theorem 16](#thm-tv-distance-half-sum),
>
> $$\begin{aligned}
> {{d_{\mathrm{TV}}}\mathopen{}\left(p, q\right)\mathclose{}}
> &= \tfrac{1}{2} \mathopen{}\left(\mathopen{}\left|\tfrac{1}{2} - \tfrac{1}{4}\right|\mathclose{} + \mathopen{}\left|\tfrac{1}{4} - \tfrac{1}{2}\right|\mathclose{} + \mathopen{}\left|\tfrac{1}{4} - \tfrac{1}{4}\right|\mathclose{}\right)\mathclose{} \\
> &= \tfrac{1}{2} \mathopen{}\left(\tfrac{1}{4} + \tfrac{1}{4} + 0\right)\mathclose{} \\
> &= \tfrac{1}{4}.
> \end{aligned}
> \tag{31}$$
>
> The [event](probability-basics.llms.md#def-event) that attains it is $B = {\mathopen{}\left\{1\right\}\mathclose{}}$, whose [probability](probability-basics.llms.md#def-probability) is $\tfrac{1}{2}$ under $p$ and $\tfrac{1}{4}$ under $q$. Checking all eight events from the [definition](#def-tv-distance) gives the same answer.

> **NOTE:**
>
> **Exercise 16 (Is the total variation distance a metric?)** [Example 16](#exm-kl-triangle) shows that the [KL divergence](#def-kl-divergence) is not a [metric](https://morrison-lab.github.io/lads/linear-algebra-vectors.html#def-distance-metric). The [total variation distance](#def-tv-distance), as its name suggests, behaves like a distance.
>
> > **TIP:**
> >
> > Start from [Theorem 16](#thm-tv-distance-half-sum), and apply the [inequality](https://morrison-lab.github.io/mcs/chapters/divisibility.html#def-inequality) $\mathopen{}\left|a + b\right|\mathclose{} \le \mathopen{}\left|a\right|\mathclose{} + \mathopen{}\left|b\right|\mathclose{}$ for [absolute values](https://morrison-lab.github.io/mds/algebra-basics.html#def-absolute-value) of [real numbers](https://morrison-lab.github.io/mcs/chapters/sets.html#def-real-numbers) to each [outcome](probability-basics.llms.md#def-experiment-outcome).
>
> Show that ${d_{\mathrm{TV}}}$ is a [metric](https://morrison-lab.github.io/lads/linear-algebra-vectors.html#def-distance-metric) on ${\mathcal{P}_{K}}$.

> **NOTE:**
>
> *Solution 16*. Let $p$, $q$ and $r$ be in ${\mathcal{P}_{K}}$. By [Theorem 16](#thm-tv-distance-half-sum), ${{d_{\mathrm{TV}}}\mathopen{}\left(p, q\right)\mathclose{}} = \tfrac{1}{2} \sum_{k=1}^{K} \mathopen{}\left|p_k - q_k\right|\mathclose{}$, which is a [real number](https://morrison-lab.github.io/mcs/chapters/sets.html#def-real-numbers). The three conditions of a [metric](https://morrison-lab.github.io/lads/linear-algebra-vectors.html#def-distance-metric) hold:
>
> - **Zero exactly at equality:** a [sum](https://morrison-lab.github.io/mds/algebra-sums.html#def-summation) of nonnegative terms is $0$ exactly when every term is $0$, so ${{d_{\mathrm{TV}}}\mathopen{}\left(p, q\right)\mathclose{}} = 0$ exactly when $p_k = q_k$ for every $k$.
> - **Symmetry:** $\mathopen{}\left|p_k - q_k\right|\mathclose{} = \mathopen{}\left|q_k - p_k\right|\mathclose{}$ for every $k$, so ${{d_{\mathrm{TV}}}\mathopen{}\left(p, q\right)\mathclose{}} = {{d_{\mathrm{TV}}}\mathopen{}\left(q, p\right)\mathclose{}}$.
> - **[Triangle inequality](https://morrison-lab.github.io/lads/linear-algebra-vectors.html#def-distance-metric):** for every $k$, $\mathopen{}\left|p_k - r_k\right|\mathclose{} = \mathopen{}\left|{\mathopen{}\left(p_k - q_k\right)\mathclose{}} + {\mathopen{}\left(q_k - r_k\right)\mathclose{}}\right|\mathclose{} \le \mathopen{}\left|p_k - q_k\right|\mathclose{} + \mathopen{}\left|q_k - r_k\right|\mathclose{}$. Summing over $k$ and halving gives ${{d_{\mathrm{TV}}}\mathopen{}\left(p, r\right)\mathclose{}} \le {{d_{\mathrm{TV}}}\mathopen{}\left(p, q\right)\mathclose{}} + {{d_{\mathrm{TV}}}\mathopen{}\left(q, r\right)\mathclose{}}$.
>
> So ${d_{\mathrm{TV}}}$ is a metric on ${\mathcal{P}_{K}}$.

> **NOTE:**
>
> **Theorem 17 (Total variation distance is a metric)** The [total variation distance](#def-tv-distance) ${d_{\mathrm{TV}}}$ is a [metric](https://morrison-lab.github.io/lads/linear-algebra-vectors.html#def-distance-metric) on ${\mathcal{P}_{K}}$: [for all](https://morrison-lab.github.io/mcs/chapters/predicates-quantifiers.html#def-universal-quantifier) $p$, $q$ and $r$ in ${\mathcal{P}_{K}}$, ${{d_{\mathrm{TV}}}\mathopen{}\left(p, q\right)\mathclose{}} = 0$ exactly when $p = q$, ${{d_{\mathrm{TV}}}\mathopen{}\left(p, q\right)\mathclose{}} = {{d_{\mathrm{TV}}}\mathopen{}\left(q, p\right)\mathclose{}}$, and
>
> $${{d_{\mathrm{TV}}}\mathopen{}\left(p, r\right)\mathclose{}} \le {{d_{\mathrm{TV}}}\mathopen{}\left(p, q\right)\mathclose{}} + {{d_{\mathrm{TV}}}\mathopen{}\left(q, r\right)\mathclose{}}.
> \tag{32}$$

> **NOTE:**
>
> *Proof*. By [Theorem 16](#thm-tv-distance-half-sum), ${{d_{\mathrm{TV}}}\mathopen{}\left(p, q\right)\mathclose{}} = \tfrac{1}{2} \sum_{k=1}^{K} \mathopen{}\left|p_k - q_k\right|\mathclose{}$. This [sum](https://morrison-lab.github.io/mds/algebra-sums.html#def-summation) of nonnegative terms is $0$ exactly when every term is $0$, that is, exactly when $p = q$. Each term is unchanged when $p$ and $q$ swap, so ${{d_{\mathrm{TV}}}\mathopen{}\left(p, q\right)\mathclose{}} = {{d_{\mathrm{TV}}}\mathopen{}\left(q, p\right)\mathclose{}}$. For each $k$,
>
> $$\begin{aligned}
> \mathopen{}\left|p_k - r_k\right|\mathclose{}
> &= \mathopen{}\left|{\mathopen{}\left(p_k - q_k\right)\mathclose{}} + {\mathopen{}\left(q_k - r_k\right)\mathclose{}}\right|\mathclose{} && \text{(add and subtract } q_k \text{)} \\
> &\le \mathopen{}\left|p_k - q_k\right|\mathclose{} + \mathopen{}\left|q_k - r_k\right|\mathclose{}. && \text{(triangle inequality for real numbers)}
> \end{aligned}
> \tag{33}$$
>
> Summing over $k$ and halving gives [Equation 32](#eq-tv-distance-triangle).

> **NOTE:**
>
> **Example 22 (Total variation distance satisfies the triangle inequality where the KL divergence fails it)**
>
> Take the three coins of [Example 16](#exm-kl-triangle): $p = (\tfrac{1}{2}, \tfrac{1}{2})$, $r = (\tfrac{7}{10}, \tfrac{3}{10})$ and $q = (\tfrac{9}{10}, \tfrac{1}{10})$. By [Theorem 16](#thm-tv-distance-half-sum),
>
> $$\begin{aligned}
> {{d_{\mathrm{TV}}}\mathopen{}\left(p, r\right)\mathclose{}} &= \tfrac{1}{2} \mathopen{}\left(\tfrac{1}{5} + \tfrac{1}{5}\right)\mathclose{} = \tfrac{1}{5}, \\
> {{d_{\mathrm{TV}}}\mathopen{}\left(r, q\right)\mathclose{}} &= \tfrac{1}{2} \mathopen{}\left(\tfrac{1}{5} + \tfrac{1}{5}\right)\mathclose{} = \tfrac{1}{5}, \\
> {{d_{\mathrm{TV}}}\mathopen{}\left(p, q\right)\mathclose{}} &= \tfrac{1}{2} \mathopen{}\left(\tfrac{2}{5} + \tfrac{2}{5}\right)\mathclose{} = \tfrac{2}{5}.
> \end{aligned}
> \tag{34}$$
>
> So ${{d_{\mathrm{TV}}}\mathopen{}\left(p, q\right)\mathclose{}} \le {{d_{\mathrm{TV}}}\mathopen{}\left(p, r\right)\mathclose{}} + {{d_{\mathrm{TV}}}\mathopen{}\left(r, q\right)\mathclose{}}$, with equality, as [Theorem 17](#thm-tv-distance-metric) requires. For the same three coins, the [KL divergence](#def-kl-divergence) from $p$ to $q$ is more than twice the [sum](https://morrison-lab.github.io/mds/algebra-sums.html#def-summation) of the [divergences](#def-divergence) through $r$.

> **NOTE:**
>
> *Remark 9* (Families of divergences). The [KL divergence](#def-kl-divergence), the [Jensen–Shannon divergence](#def-js-divergence), and the [total variation distance](#def-tv-distance) all belong to one family, the $f$-divergences [\[14\]](#ref-wikipedia_f_divergence). Each $f$-divergence [averages](https://morrison-lab.github.io/lads/linear-algebra-vectors.html#def-mean), under $q$, a [convex function](https://morrison-lab.github.io/mds/algebra-convexity.html#def-convex-function) $f$ of the [ratio](https://morrison-lab.github.io/mds/algebra-sums.html#def-ratio) $p_k / q_k$, with $f(1) = 0$, and each choice of $f$ gives a different member. Other members include the squared Hellinger distance and the chi-squared [divergence](#def-divergence). The [square root](https://morrison-lab.github.io/mds/algebra-basics.html#def-square-root) of the Jensen–Shannon divergence is a [metric](https://morrison-lab.github.io/lads/linear-algebra-vectors.html#def-distance-metric) [\[15\]](#ref-endres2003metric), although the Jensen–Shannon divergence itself is not.
>
> Other families of divergences that machine learning uses include the Rényi divergences, which contain the KL divergence as a [limit](https://morrison-lab.github.io/mds/algebra-polynomials.html#def-sequence-limit), and the Bregman divergences, which contain the squared [Euclidean distance](https://morrison-lab.github.io/lads/linear-algebra-vectors.html#def-euclidean-distance). The Wasserstein distance, a metric used to train some generative models, is not an $f$-divergence.

# Definitions on this page

- [Definition 1 (Surprisal (**self-information**, **information content**, **Shannon information content**))](#def-surprisal)
- [Definition 2 (Surprisal of a value of a continuous random variable)](#def-surprisal-continuous)
- [Definition 3 (Entropy (differential entropy, for continuous random variables))](#def-entropy)
- [Definition 4 (Surprisal under a mass function or density)](#def-surprisal-under)
- [Definition 5 (Cross-entropy)](#def-cross-entropy)
- [Definition 6 (Log-likelihood ratio)](#def-log-likelihood-ratio)
- [Definition 7 (Kullback–Leibler divergence (KL divergence, relative entropy))](#def-kl-divergence)
- [Definition 8 (Divergence)](#def-divergence)
- [Definition 9 (Jensen–Shannon divergence)](#def-js-divergence)
- [Definition 10 (Total variation distance, statistical distance, variational distance)](#def-tv-distance)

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

\[7\]

Wikipedia contributors, “Cross-entropy — Wikipedia, the free encyclopedia.” 2026. Available: <https://en.wikipedia.org/wiki/Cross-entropy>

\[8\]

Wikipedia contributors, “Likelihood-ratio test — Wikipedia, the free encyclopedia.” 2026. Available: <https://en.wikipedia.org/wiki/Log-likelihood_ratio>

\[9\]

Wikipedia contributors, “Kullback–leibler divergence — Wikipedia, the free encyclopedia.” 2026. Available: <https://en.wikipedia.org/wiki/Kullback%E2%80%93Leibler_divergence>

\[10\]

Wikipedia contributors, “Divergence (statistics) — Wikipedia, the free encyclopedia.” 2026. Available: <https://en.wikipedia.org/wiki/Divergence_(statistics)>

\[11\]

J. Lin, “Divergence measures based on the Shannon entropy,” *IEEE Transactions on Information Theory*, vol. 37, no. 1, pp. 145–151, 1991, doi: [10.1109/18.61115](https://doi.org/10.1109/18.61115).

\[12\]

Wikipedia contributors, “Jensen–shannon divergence — Wikipedia, the free encyclopedia.” 2026. Available: <https://en.wikipedia.org/wiki/Jensen%E2%80%93Shannon_divergence>

\[13\]

Wikipedia contributors, “Total variation distance of probability measures — Wikipedia, the free encyclopedia.” 2026. Available: <https://en.wikipedia.org/wiki/Total_variation_distance_of_probability_measures>

\[14\]

Wikipedia contributors, “F-divergence — Wikipedia, the free encyclopedia.” 2026. Available: <https://en.wikipedia.org/wiki/F-divergence>

\[15\]

D. M. Endres and J. E. Schindelin, “A new metric for probability distributions,” *IEEE Transactions on Information Theory*, vol. 49, no. 7, pp. 1858–1860, 2003, doi: [10.1109/TIT.2003.813506](https://doi.org/10.1109/TIT.2003.813506).

Back to top
