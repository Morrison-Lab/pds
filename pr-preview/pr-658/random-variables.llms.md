# Random variables

Code

- [Show All Code](javascript:void(0))

- [Hide All Code](javascript:void(0))

- 

  ------------------------------------------------------------------------

- [View Source](javascript:void(0))

Published

Last modified: 2026-12-23 11:42:59 (PST)

# 1 Defining random variables

> **NOTE:**
>
> **Definition 1 (Random variable)** A **random variable** is a [function](https://morrison-lab.github.io/mcs/chapters/functions.html#def-function) from a [sample space](probability-basics.llms.md#def-sample-space) $\Omega$ to the real numbers $\mathbb{R}$ [\[1\]](#ref-wikipedia_random_variable): it assigns a number to each possible [outcome](probability-basics.llms.md#def-experiment-outcome) of a [random experiment](probability-basics.llms.md#def-random-experiment).

> **NOTE:**
>
> *Remark*. We use uppercase letters ($X$, $Y$, $Z$, …) for random variables, and lowercase letters ($x$, $y$, $z$, …) for their realized (observed) values. We write $\{X = x\}$ for the event $\{\omega\in \Omega: X(\omega) = x\}$, and similarly for $\{X \le x\}$ and other conditions on $X$. A fully rigorous definition also requires the function to be *measurable*, so that every such set is an event with a probability; that requirement never binds in these notes.

> **NOTE:**
>
> *Remark 1* (A random variable as an uncertain quantity). In practice, a [random variable](#def-random-variable) is a quantity whose value we cannot deduce precisely from the information available to us at a given time. The number of heads in two coin flips is a random variable before the flips, because nothing we know fixes it. Once we see the flips, we know its value, and for us it is no longer uncertain.

> **NOTE:**
>
> **Example 1 (Number of heads in two coin flips)**
>
> Flip a fair coin twice. The sample space is $\Omega= {\mathopen{}\left\{HH, HT, TH, TT\right\}\mathclose{}}$, each outcome with probability $1/4$. Let $X_1$ equal $1$ if the first flip lands heads and $0$ otherwise, and let $X_2$ be the same for the second flip. Let $S= X_1 + X_2$ be the number of heads:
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
> The **[range](https://morrison-lab.github.io/mcs/chapters/functions.html#def-range)** of a [random variable](#def-random-variable) $X$, denoted $\mathcal{R}(X)$, is the set of values $X$ can take:
>
> $$\mathcal{R}(X) \stackrel{\text{def}}{=}{\mathopen{}\left\{X(\omega) : \omega\in \Omega\right\}\mathclose{}}$$

> **NOTE:**
>
> *Remark*. The [range](#def-range) of $X$ is the [image](https://morrison-lab.github.io/mcs/chapters/functions.html#def-image) of $X$ as a [function](https://morrison-lab.github.io/mcs/chapters/functions.html#def-function) on $\Omega$. For a general function, these notes say “image”, because some sources use “range” for the codomain instead; for a random variable, “range” is the standard term.

> **NOTE:**
>
> **Example 2 (Range of the number of heads)** In [Example 1](#exm-random-variable), $\mathcal{R}(X) = {\mathopen{}\left\{0, 1, 2\right\}\mathclose{}}$.

> **NOTE:**
>
> **Definition 3 (Discrete random variable)** A random variable $X$ is **discrete** if its [range](#def-range) $\mathcal{R}(X)$ is [countable](https://morrison-lab.github.io/mcs/chapters/cardinality.html#def-countable-set).

> **NOTE:**
>
> **Example 3 (Discrete random variables)** The number of heads in [Example 1](#exm-random-variable) is discrete, with a finite range. A count with no upper bound, such as the number of emergency-department visits in a day, is discrete with a countably infinite range, ${\mathopen{}\left\{0, 1, 2, \dots\right\}\mathclose{}}$.

> **NOTE:**
>
> **Definition 4 (Continuous random variable)** A random variable $X$ is **continuous** if $\Pr(X = x) = 0$ for every $x \in \mathbb{R}$.

> **NOTE:**
>
> *Remark*. Every continuous random variable in these notes also has a [probability density function](#def-pdf). Continuous random variables without a density exist, but they do not arise in applications.

> **NOTE:**
>
> **Example 4 (A continuous random variable)** Let $X$ satisfy $\Pr(a \le X \le b) = b - a$ for all $0 \le a \le b \le 1$. Taking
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
> for every $x \in [0,1]$. Taking $a = 0$ and $b = 1$ gives $\Pr(0 \le X \le 1) = 1$, so by the [complement rule](probability-basics.llms.md#cor-p-neg0) $X$ falls outside $[0, 1]$ with probability 0, and $\Pr(X = x) = 0$ for every $x$ outside $[0, 1]$ as well. So $X$ is continuous. Its range, $[0, 1]$, is uncountable.

> **NOTE:**
>
> **Example 5 (A random variable that is neither discrete nor continuous)** Some random variables are neither discrete nor continuous: a time to event that equals exactly $0$ with positive probability, and otherwise spreads over $(0, \infty)$, is one. For instance, let $U$ be the continuous random variable of [Example 4](#exm-continuous-rv), and let $T = 1/(1 - U) - 2$ when $U \in (1/2, 1)$, and $T = 0$ otherwise. On ${\mathopen{}\left\{U \in (1/2, 1)\right\}\mathclose{}}$, $T$ is increasing in $U$ and takes values in $(0, \infty)$, and solving $t = 1/(1 - u) - 2$ for $u$ gives $u = 1 - 1/(t + 2)$. So ${\mathopen{}\left\{T > 0\right\}\mathclose{}} = {\mathopen{}\left\{U \in (1/2, 1)\right\}\mathclose{}}$, and ${\mathopen{}\left\{T = t\right\}\mathclose{}} = {\mathopen{}\left\{U = 1 - 1/(t + 2)\right\}\mathclose{}}$ for each $t > 0$. Since $U$ is continuous ([Example 4](#exm-continuous-rv)), single points have probability zero:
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
> $T$ is not discrete either. If it were, its range would be countable, so ${\mathopen{}\left\{T > 0\right\}\mathclose{}}$ would be the disjoint union of the countably many events ${\mathopen{}\left\{T = t\right\}\mathclose{}}$ with $t \in \mathcal{R}(T)$ and $t > 0$, and:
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
> **Definition 5 (Realization (observed value))** A **realization** of a [random variable](#def-random-variable) $X$ is the value $x = X(\omega)$ it takes at the point $\omega$ of the [sample space](probability-basics.llms.md#def-sample-space) that the [random experiment](probability-basics.llms.md#def-random-experiment) produced.

> **NOTE:**
>
> *Remark*. The [random variable](#def-random-variable) $X$ is the rule, before the experiment is run; the realization $x$ is one number, after it is run. Probabilities such as $\Pr(X = x)$ describe the rule, and a realization is a fixed number.

> **NOTE:**
>
> **Example 6 (Realizations of the number of heads)** In [Example 1](#exm-random-variable), let $X$ be the number of heads in two fair coin flips. Run the experiment once and suppose it produces $\omega= HT$. Then the [realization](#def-realization) of $X$ is $x = X(HT) = 1$. Running the experiment again might produce $TT$, with realization $x = 0$. The variable $X$ is the same both times; only its realization changes.

# 2 Characteristics of probability distributions

> **NOTE:**
>
> **Definition 6 (Distribution, probability distribution)** The **distribution**, or **probability distribution**, of a [random variable](#def-random-variable) $X$ is the [function](https://morrison-lab.github.io/mcs/chapters/functions.html#def-function) that assigns to each [set](https://morrison-lab.github.io/mcs/chapters/sets.html#def-set) $A \subseteq \mathbb{R}$ for which $\{X \in A\}$ is an [event](probability-basics.llms.md#def-event) the [probability](probability-basics.llms.md#def-probability) $\Pr(X \in A)$ [\[2\]](#ref-wikipedia_probability_distribution).

> **NOTE:**
>
> **Example 7 (Distribution of the number of heads)** For the number of heads $X$ in two fair coin flips ([Example 1](#exm-random-variable)), the [distribution](#def-distribution) of $X$ assigns to the [set](https://morrison-lab.github.io/mcs/chapters/sets.html#def-set) $A = {\mathopen{}\left\{1, 2\right\}\mathclose{}}$ the [probability](probability-basics.llms.md#def-probability)
>
> $$\begin{aligned}
> \Pr(X \in A)
> &= \Pr({\mathopen{}\left\{HH, HT, TH\right\}\mathclose{}}) \\
> &= \tfrac{3}{4}
> \end{aligned}
> \tag{1}$$
>
> since exactly the [outcomes](probability-basics.llms.md#def-experiment-outcome) $HH$, $HT$ and $TH$ have at least one head.

> **NOTE:**
>
> **Definition 7 (Integral against a distribution)**
>
> Let $X$ be a [random variable](#def-random-variable), and let $g$ be a [measurable function](https://morrison-lab.github.io/mds/measures-integrals.html#def-measurable-function) on $\mathbb{R}$. The [distribution](#def-distribution) of $X$ is a [measure](https://morrison-lab.github.io/mds/measures-measure-spaces.html#def-measure) on $\mathbb{R}$. The **integral of** $g$ against the distribution of $X$ is the [integral](https://morrison-lab.github.io/mds/measures-integrals.html#def-integral) of $g$ with respect to that measure, and is denoted by:
>
> $$\int_{\mathbb{R}} g(x) \, \Pr(X \in dx) \tag{2}$$
>
> In this notation, $dx$ stands for a small [set](https://morrison-lab.github.io/mcs/chapters/sets.html#def-set) around $x$, so $\Pr(X \in dx)$ [denotes](https://morrison-lab.github.io/mcs/chapters/expressions-algorithms.html#def-denotes) the [probability](probability-basics.llms.md#def-probability) that $X$ lands in that set, and the integral adds up $g(x)$ times these probabilities.

> **NOTE:**
>
> **Example 8 (Integrating an indicator against the distribution of the number of heads)**
>
> For the number of heads $X$ in two fair coin flips, let $A = {\mathopen{}\left\{1, 2\right\}\mathclose{}}$, as in [Example 7](#exm-distribution), and let $g(x) = {\mathbb{1}\mathopen{}\left(x \in A\right)\mathclose{}}$, the [indicator function](https://morrison-lab.github.io/mds/indicator-functions.html#def-indicator-function) of $A$. The [function](https://morrison-lab.github.io/mcs/chapters/functions.html#def-function) $g$ is non-negative, so its [integral against the distribution](#def-distribution-integral) of $X$ is the [supremum](https://morrison-lab.github.io/mds/algebra-convexity.html#def-supremum) in the [integral of a non-negative function](https://morrison-lab.github.io/mds/measures-integrals.html#def-integral-nonneg), over ways of splitting $\mathbb{R}$ into [finitely many](https://morrison-lab.github.io/mcs/chapters/cardinality.html#def-finite-set) [disjoint](https://morrison-lab.github.io/mcs/chapters/set-operations.html#def-disjoint-sets) pieces $A_1, \ldots, A_n$.
>
> The [infimum](https://morrison-lab.github.io/mds/algebra-convexity.html#def-infimum) of $g$ on a piece is $1$ when the piece lies inside $A$, and $0$ otherwise, so each [sum](https://morrison-lab.github.io/mds/algebra-sums.html#def-summation) in that supremum is the total [probability](probability-basics.llms.md#def-probability) of the pieces inside $A$, which is at most $\Pr(X \in A)$. The split into $A$ and the rest of $\mathbb{R}$ reaches that [bound](https://morrison-lab.github.io/mcs/chapters/subsets.html#def-bound), so:
>
> $$\begin{aligned}
> \int_{\mathbb{R}} {\mathbb{1}\mathopen{}\left(x \in A\right)\mathclose{}} \, \Pr(X \in dx)
> &= \Pr(X \in A)
> && \text{(supremum over splits of } \mathbb{R}\text{, reached by the split into } A \text{ and the rest)} \\
> &= \tfrac{3}{4}
> && \text{(the probability computed in the distribution example)}
> \end{aligned}
> \tag{3}$$

> **NOTE:**
>
> **Definition 8 (Probability mass function (PMF))** If $X$ is a [discrete random variable](#def-discrete-rv), the **probability mass function** of $X$ at value $x$, denoted $f(x)$, $f_X(x)$, $\mathbb{P}(x)$, $\mathbb{P}_X(x)$, or $\mathbb{P}(X=x)$, is the probability that $X$ takes exactly the value $x$ [\[3\]](#ref-wikipedia_probability_mass_function):
>
> $$\mathbb{P}(X=x) \stackrel{\text{def}}{=}\Pr(\{X=x\})$$

> **NOTE:**
>
> **Example 9 (PMF of the number of heads)** For the number of heads $X$ in two fair coin flips ([Example 1](#exm-random-variable)):
>
> $$\mathbb{P}(X = 0) = \tfrac{1}{4}, \quad \mathbb{P}(X = 1) = \tfrac{1}{2}, \quad \mathbb{P}(X = 2) = \tfrac{1}{4}$$

> **NOTE:**
>
> **Definition 9 (Bernoulli distribution)**
>
> A [discrete random variable](#def-discrete-rv) $X$ has the **Bernoulli [distribution](#def-distribution)** with parameter $\pi\in [0, 1]$, written $X \sim \operatorname{Ber}(\pi)$ [\[4\]](#ref-wikipedia_bernoulli_distribution), if:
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
> **Example 10 (The first of two coin flips)** In [Example 1](#exm-random-variable), let $X_1$ indicate heads on the first flip, so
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

> **NOTE:**
>
> **Definition 10 (Probability density function (PDF))**
>
> If $X$ is a [continuous random variable](#def-continuous-rv), a **probability density function** of $X$, denoted $f(x)$, $f_X(x)$, $\mathbb{p}(x)$, $\mathbb{p}_X(x)$, or $\mathbb{p}(X=x)$, is a function $f$ that satisfies [\[5\]](#ref-wikipedia_probability_density_function):
>
> - $f(x) \ge 0$ for every $x$.
> - The integral of $f$ over any interval is the [probability](probability-basics.llms.md#def-probability) that $X$ falls in that interval: $${\Pr\mathopen{}\left(X \in \mathopen{}\left[a, b\right]\mathclose{}\right)\mathclose{}} = \int_a^b f(x)\,dx \quad \text{for all } a \le b \tag{4}$$

> **NOTE:**
>
> **Definition 11 (Uniform distribution on a set)** Let $S$ be a set with a [measure](https://morrison-lab.github.io/mds/measures-measure-spaces.html#def-measure) $\mu$ such that $\mu(S) \in (0, \infty)$. The **uniform [distribution](#def-distribution)** on $S$ is the [probability measure](probability-basics.llms.md#def-probability)
>
> $$\Pr(A) \stackrel{\text{def}}{=}\frac{\mu(A)}{\mu(S)}, \quad A \subseteq S.$$

> **NOTE:**
>
> **Definition 12 (Uniform distribution on an interval)** The **uniform [distribution](#def-distribution)** on an [interval](https://morrison-lab.github.io/mcs/chapters/subsets.html#def-interval) $[\alpha, \beta]$ ([Definition 11](#def-uniform-set) with $\mu$ the length), with $\alpha< \beta$, is the distribution of a [random variable](#def-random-variable) $X$, written $X \sim \text{Uniform}(\alpha, \beta)$, that is continuous with [density](#def-pdf) [\[6\]](#ref-wikipedia_continuous_uniform_distribution):
>
> $$f(x) \stackrel{\text{def}}{=}\begin{cases}
> \frac{1}{\beta- \alpha}, & \alpha\le x \le \beta\\
> 0, & \text{otherwise}
> \end{cases}$$

> **NOTE:**
>
> **Example 11 (Subinterval probabilities of a uniform random variable)** For $X \sim \text{Uniform}(\alpha, \beta)$ ([Definition 12](#def-uniform)) and any subinterval $[a, b] \subseteq [\alpha, \beta]$ (so $a, b \in [\alpha, \beta]$ and $a \le b$):
>
> $$\begin{aligned}
> \Pr(a \le X \le b)
> &= \int_a^b f(x)\,dx
> && \text{(definition of a probability density function)} \\
> &= \int_a^b \frac{1}{\beta- \alpha}\,dx
> && \text{(} f(x) = \tfrac{1}{\beta- \alpha} \text{ on } [\alpha, \beta] \text{)} \\
> &= \frac{b - a}{\beta- \alpha}
> && \text{(integrate)}
> \end{aligned}$$
>
> In particular, the probability that $X$ falls in any subinterval is proportional to that subinterval’s length. For the standard uniform distribution on $[0, 1]$, $f(x) = 1$ for $x \in [0, 1]$ and $f(x) = 0$ otherwise, giving $\Pr(a \le X \le b) = b - a$ [for all](https://morrison-lab.github.io/mcs/chapters/predicates-quantifiers.html#def-universal-quantifier) $a, b \in [0, 1]$ with $a \le b$. An interval reaching outside $[\alpha, \beta]$ adds nothing to the probability, because $f = 0$ there.

> **NOTE:**
>
> **Definition 13 (Density with respect to a measure, Radon–Nikodym derivative)**
>
> Let $\mu$ be a [measure](https://morrison-lab.github.io/mds/measures-measure-spaces.html#def-measure) on the [range of a random variable](#def-range) $X$, written $\mathcal{R}(X)$. A **density with respect to a measure** $\mu$, or **Radon–Nikodym derivative**, of the [distribution](#def-cdf) of $X$ is a non-negative [measurable function](https://morrison-lab.github.io/mds/measures-integrals.html#def-measurable-function) $f$ on $\mathcal{R}(X)$ whose [Lebesgue integral](https://morrison-lab.github.io/mds/measures-integrals.html#def-integral) against $\mu$, not its [Riemann integral](https://morrison-lab.github.io/mds/calculus-integration.html#def-riemann-integral), over each [measurable set](https://morrison-lab.github.io/mds/measures-measure-spaces.html#def-measurable-set) $A \subseteq \mathcal{R}(X)$ is the [probability](probability-basics.llms.md#def-probability) that $X$ falls in $A$ [\[7, pp. 213, 423\]](#ref-billingsley1995probability):
>
> $$\Pr(X \in A) = \int_A f(x)\,d\mu(x)$$

> **NOTE:**
>
> **Example 12 (A fair die roll and counting measure)**
>
> Let $X$ be the roll of a fair six-sided die, so $\mathcal{R}(X) = D = {\mathopen{}\left\{1, 2, 3, 4, 5, 6\right\}\mathclose{}}$, and let $\mu$ be the [counting measure](https://morrison-lab.github.io/mds/measures-measure-spaces.html#def-counting-measure) on $D$. The [constant function](https://morrison-lab.github.io/mds/algebra-polynomials.html#def-constant-function) $f(x) = \tfrac{1}{6}$ on $D$ is a [density with respect to](#def-density-measure) $\mu$ of the [distribution](#def-cdf) of $X$. For each [subset](https://morrison-lab.github.io/mcs/chapters/subsets.html#def-subset) $A \subseteq D$:
>
> $$\begin{aligned}
> \int_A f(x)\,d\mu(x)
> &= \sum_{x \in A} \tfrac{1}{6}
> && \text{(an integral with respect to counting measure is a sum)} \\
> &= \tfrac{\mathopen{}\left|A\right|\mathclose{}}{6}
> && \text{(} A \text{ has } \mathopen{}\left|A\right|\mathclose{} \text{ terms)} \\
> &= \Pr(X \in A)
> && \text{(the six faces are equally likely)}
> \end{aligned}$$
>
> The first step is the [integral with respect to counting measure](https://morrison-lab.github.io/mds/measures-integrals.html#exm-integral-nonneg). For example, $A = {\mathopen{}\left\{5, 6\right\}\mathclose{}}$ gives $\Pr(X \in A) = \tfrac{2}{6} = \tfrac{1}{3}$.

> **NOTE:**
>
> **Proposition 1 (A PMF is a density with respect to counting measure)** If $X$ is a [discrete random variable](#def-discrete-rv) with [PMF](#def-pmf) $f_X$, and $\mu$ is the [counting measure](https://morrison-lab.github.io/mds/measures-measure-spaces.html#def-counting-measure) on $\mathcal{R}(X)$, then $f_X$ is a [density with respect to](#def-density-measure) $\mu$ of the [distribution](#def-cdf) of $X$: for every [subset](https://morrison-lab.github.io/mcs/chapters/subsets.html#def-subset) $A \subseteq \mathcal{R}(X)$,
>
> $$\Pr(X \in A) = \int_A f_X(x)\,d\mu(x)$$

> **NOTE:**
>
> *Proof*. The [counting measure](https://morrison-lab.github.io/mds/measures-measure-spaces.html#def-counting-measure) is defined on every [subset](https://morrison-lab.github.io/mcs/chapters/subsets.html#def-subset) of $\mathcal{R}(X)$, so every function on $\mathcal{R}(X)$ is [measurable](https://morrison-lab.github.io/mds/measures-integrals.html#def-measurable-function), and $f_X \ge 0$, because each of its values is a [probability](probability-basics.llms.md#def-probability). The [range](#def-range) $\mathcal{R}(X)$ is [countable](https://morrison-lab.github.io/mcs/chapters/cardinality.html#def-countable-set), because $X$ is [discrete](#def-discrete-rv), so each $A \subseteq \mathcal{R}(X)$ is countable too, and the [event](probability-basics.llms.md#def-event) ${\mathopen{}\left\{X \in A\right\}\mathclose{}}$ is the [union](https://morrison-lab.github.io/mcs/chapters/set-operations.html#def-union) of the disjoint events ${\mathopen{}\left\{X = x\right\}\mathclose{}}$ for $x \in A$:
>
> $$\begin{aligned}
> \Pr(X \in A)
> &= \sum_{x \in A} \Pr(X = x)
> && \text{(countable additivity)} \\
> &= \sum_{x \in A} f_X(x)
> && \text{(definition of the PMF)} \\
> &= \int_A f_X(x)\,d\mu(x)
> && \text{(an integral with respect to counting measure is a sum)}
> \end{aligned}$$
>
> The first step is [countable additivity](https://morrison-lab.github.io/mds/measures-additivity.html#def-countable-additivity), and the last is the [integral with respect to counting measure](https://morrison-lab.github.io/mds/measures-integrals.html#exm-integral-nonneg).

> **NOTE:**
>
> **Example 13 (The number of heads, integrated against counting measure)**
>
> For the number of heads $X$ in two fair coin flips, with the [PMF](#def-pmf) $f_X$ of [Example 9](#exm-pmf), let $\mu$ be the [counting measure](https://morrison-lab.github.io/mds/measures-measure-spaces.html#def-counting-measure) on $\mathcal{R}(X) = {\mathopen{}\left\{0, 1, 2\right\}\mathclose{}}$. For $A = {\mathopen{}\left\{1, 2\right\}\mathclose{}}$:
>
> $$\begin{aligned}
> \Pr(X \in {\mathopen{}\left\{1, 2\right\}\mathclose{}})
> &= \int_{{\mathopen{}\left\{1, 2\right\}\mathclose{}}} f_X(x)\,d\mu(x)
> && \text{(a PMF is a density with respect to counting measure)} \\
> &= f_X(1) + f_X(2)
> && \text{(an integral with respect to counting measure is a sum)} \\
> &= \tfrac{1}{2} + \tfrac{1}{4}
> && \text{(the PMF of the number of heads)} \\
> &= \tfrac{3}{4}
> && \text{(add)}
> \end{aligned}$$
>
> The first step is [Proposition 1](#prp-pmf-density-counting), and the third uses the PMF values in [Example 9](#exm-pmf).

> **NOTE:**
>
> *Remark 3* (PMFs and PDFs differ in the reference measure). A [PDF](#def-pdf) plays the role of a [PMF](#def-pmf) with [Lebesgue measure](https://morrison-lab.github.io/mds/measures-measure-spaces.html#def-lebesgue-measure) in place of [counting measure](https://morrison-lab.github.io/mds/measures-measure-spaces.html#def-counting-measure): [Definition 10](#def-pdf) integrates it with $dx$. [Definition 13](#def-density-measure) uses the [Lebesgue integral](https://morrison-lab.github.io/mds/measures-integrals.html#def-integral), because the [Riemann integral](https://morrison-lab.github.io/mds/calculus-integration.html#def-riemann-integral) has no version against counting measure. Against counting measure, the Lebesgue integral of a non-negative $f$ over $A$ adds up the values of $f$ on $A$, which is how a PMF gives $\Pr(X \in A)$. Against Lebesgue measure, the Lebesgue integral of a non-negative $f$ over $[a, b]$ agrees with its Riemann integral whenever $f$ has one ([mds](https://morrison-lab.github.io/mds/measures-integrals.html#rem-integral-nonneg-lower-sums)), so [Definition 10](#def-pdf) gives the same values with either one. If the [CDF](#def-cdf) $F$ of a [random variable](#def-random-variable) is [absolutely continuous](https://en.wikipedia.org/wiki/Absolute_continuity), then $F'$ is a [Radon–Nikodym derivative](#def-density-measure) of its [distribution](#def-cdf) against Lebesgue measure [\[7, p. 423\]](#ref-billingsley1995probability). So a PMF and a PDF are both [densities with respect to a measure](#def-density-measure), for different reference measures. Because the two share that role, these notes let $f_X$ denote either one, and the [joint-distribution form of Fubini–Tonelli](fubini-tonelli.llms.md#cor-fubini-joint) covers PMFs, PDFs, and density-mass [functions](https://morrison-lab.github.io/mcs/chapters/functions.html#def-function) in one statement.

> **NOTE:**
>
> **Theorem 1 (A density is not unique)** If $f$ is a [density](#def-pdf) of a continuous random variable $X$, and $g \ge 0$ differs from $f$ at only finitely many points, then $g$ is also a density of $X$.

> **NOTE:**
>
> *Proof*. For $a \le b$, the difference $g - f$ is $0$ at all but finitely many points, so:
>
> $$\begin{aligned}
> \int_a^b g(x)\,dx
> &= \int_a^b f(x)\,dx + \int_a^b \mathopen{}\left(g(x) - f(x)\right)\mathclose{}\,dx
> && \text{(linearity of the integral)} \\
> &= \int_a^b f(x)\,dx + 0
> && \text{(a function that is 0 at all but finitely many points integrates to 0)} \\
> &= \Pr(a \le X \le b)
> && \text{(} f \text{ is a density of } X \text{)}
> \end{aligned}$$
>
> Together with $g \ge 0$, this is [Definition 10](#def-pdf) for $g$.

> **NOTE:**
>
> *Remark*. So the value of a density at a single point carries no probability by itself. These notes use the version that is continuous wherever possible.

> **NOTE:**
>
> **Theorem 2 (Some continuous random variables have no density)** There exist continuous random variables that have no [probability density function](#def-pdf).

> **NOTE:**
>
> *Remark*. The proof needs measure theory beyond these notes. The standard example is the [Cantor distribution](https://en.wikipedia.org/wiki/Cantor_distribution), which puts no probability on any single point, but puts all of its probability on a set of total length 0, so any candidate density would integrate to 0 over a set of probability 1.
>
> Every continuous random variable in these notes also has a [probability density function](#def-pdf). Continuous random variables without a density do not arise in applications.

> **NOTE:**
>
> **Definition 14 (Normal distribution (Gaussian distribution))** A [random variable](#def-random-variable) $X$ has the **normal [distribution](#def-distribution)** (or **Gaussian distribution**) with mean parameter $\mu\in \mathbb{R}$ and variance parameter $\sigma^2> 0$, written $X \sim {\operatorname{N}\mathopen{}\left(\mu, \sigma^2\right)\mathclose{}}$ [\[8\]](#ref-wikipedia_normal_distribution), if $X$ is continuous with [density](#def-pdf):
>
> $$\mathbb{p}(X=x) \stackrel{\text{def}}{=}\frac{1}{\sigma\sqrt{2\pi}} \text{e}^{-\frac{(x-\mu)^2}{2\sigma^2}}, \quad x \in \mathbb{R}$$

> **NOTE:**
>
> **Example 14 (Normal densities at their centers)** For $X \sim {\operatorname{N}\mathopen{}\left(0, 1\right)\mathclose{}}$, the density at $x = 0$ is:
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
> For $X \sim {\operatorname{N}\mathopen{}\left(0, 0.1^2\right)\mathclose{}}$, the same steps give $\mathbb{p}(X=0) = 1 / (0.1\sqrt{2\pi}) \approx 3.99$, a density greater than 1.

> **NOTE:**
>
> *Remark*. A density is not a probability: it can exceed 1, as the second density in [Example 14](#exm-normal) does.

> **NOTE:**
>
> **Theorem 3 (The normal density integrates to 1)** If $X \sim {\operatorname{N}\mathopen{}\left(\mu, \sigma^2\right)\mathclose{}}$ ([Definition 14](#def-normal)), then:
>
> $$\int_{-\infty}^{\infty} \frac{1}{\sigma\sqrt{2\pi}} \text{e}^{-\frac{(x-\mu)^2}{2\sigma^2}}\,dx = 1$$

> **NOTE:**
>
> **Theorem 4 (The mean and variance of the normal distribution)** If $X \sim {\operatorname{N}\mathopen{}\left(\mu, \sigma^2\right)\mathclose{}}$ ([Definition 14](#def-normal)), then $X$ has [mean](expectation.llms.md#def-expectation) ${\mathbb{E}\mathopen{}\left[X\right]\mathclose{}} = \mu$ and [variance](variance-covariance.llms.md#def-variance) ${\operatorname{Var}\mathopen{}\left(X\right)\mathclose{}} = \sigma^2$.

> **NOTE:**
>
> *Remark*. The proofs of these two theorems evaluate three integrals by calculus: the total of the density, the mean integral and the variance integral. The total is the Gaussian integral. This page omits the proofs [\[9\]](#ref-CaseBerg01). These facts are where the parameters’ names come from.

> **NOTE:**
>
> **Theorem 5 (The maximum of the Gaussian density)** If $X \sim {\operatorname{N}\mathopen{}\left(\mu, \sigma^2\right)\mathclose{}}$ ([Gaussian distribution](random-variables.llms.md#def-normal)), then its [density](random-variables.llms.md#def-pdf) is largest at $x = \mu$, where it equals:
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
> **Example 15 (The peak of the Gaussian density grows as the standard deviation shrinks)** By [Theorem 5](#thm-normal-density-max), the peak of the [density](random-variables.llms.md#def-pdf) of ${\operatorname{N}\mathopen{}\left(0, \sigma^2\right)\mathclose{}}$ is $1 / (\sigma\sqrt{2\pi})$. [Figure 1](#fig-normal-density-max) marks each peak for [standard deviations](variance-covariance.llms.md#def-sd) $0.5$, $1$ and $2$.
>
> Show code
>
> ``` downlit
> sds <- c(0.5, 1, 2)
> x_grid <- seq(-6, 6, length.out = 400)
> sd_label <- latex2exp::TeX("$\\sigma$")
> density_label <- latex2exp::TeX("$f(x)$")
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
> > [![Three Gaussian curves; narrower ones peak higher.](random-variables_files/figure-html/fig-normal-density-max-1.png)](random-variables_files/figure-html/fig-normal-density-max-1.png "Figure 1: Gaussian densities, with each peak marked")
> >
> > Figure 1: Gaussian densities, with each peak marked
>
> As $\sigma \to 0$, the peak $1 / (\sigma\sqrt{2\pi})$ grows indefinitely, so a density can exceed $1$.

> **NOTE:**
>
> **Definition 15 (Standard normal distribution)** The **standard normal distribution** is the [normal distribution](#def-normal) with mean parameter 0 and variance parameter 1, ${\operatorname{N}\mathopen{}\left(0, 1\right)\mathclose{}}$.

> **NOTE:**
>
> **Example 16 (Half of a standard normal lies below 0)** If $Z$ has the standard normal distribution, its density $\mathbb{p}(Z=z) = \frac{1}{\sqrt{2\pi}} \text{e}^{-z^2/2}$ takes the same value at $z$ and $-z$, so $\Pr(Z \le 0) = \Pr(Z \ge 0)$. Those two probabilities sum to 1, because $\Pr(Z = 0) = 0$ for a continuous $Z$, so each is $\tfrac{1}{2}$.

> **NOTE:**
>
> **Definition 16 (Exponential distribution)** A [random variable](#def-random-variable) $T$ has the **exponential [distribution](#def-distribution)** with [rate](distributions.llms.md#def-event-rate) ${\lambda}> 0$ [\[10\]](#ref-wikipedia_exponential_distribution) if $T$ is continuous with [density](#def-pdf):
>
> $$f(t) \stackrel{\text{def}}{=}\begin{cases}
> {\lambda}\text{e}^{-{\lambda}t}, & t \ge 0 \\
> 0, & t < 0
> \end{cases}$$

> **NOTE:**
>
> **Example 17 (Probability of an event within one time unit)** Let $T$ be exponential with rate ${\lambda}$. The probability that $T$ falls in $[0, 1]$ is:
>
> $$\begin{aligned}
> \Pr(0 \le T \le 1)
> &= \int_0^1 {\lambda}\text{e}^{-{\lambda}t}\,dt
> && \text{(definition of a density)} \\
> &= \mathopen{}\left[-\text{e}^{-{\lambda}t}\right]\mathclose{}_{t=0}^{1}
> && \text{(antiderivative of } {\lambda}\text{e}^{-{\lambda}t} \text{)} \\
> &= 1 - \text{e}^{-{\lambda}}
> && \text{(evaluate at the bounds)}
> \end{aligned}$$
>
> With ${\lambda}= 0.5$, for example, $\Pr(0 \le T \le 1) = 1 - \text{e}^{-0.5} \approx 0.393$.

> **NOTE:**
>
> **Definition 17 (Cumulative distribution function (CDF))** For a random variable $X$ (discrete or continuous), its **cumulative distribution function** [\[11\]](#ref-wikipedia_cumulative_distribution_function) is:
>
> $${\mathbb{F}\mathopen{}\left(t\right)\mathclose{}} \stackrel{\text{def}}{=}\Pr(X\le t), \quad t\in\mathbb{R}.$$

> **NOTE:**
>
> *Remark*. The CDF is always defined, whether $X$ is discrete or continuous.

> **NOTE:**
>
> **Example 18 (CDF of the number of heads)** Summing the PMF in [Example 9](#exm-pmf) over values at or below $t$:
>
> $${\mathbb{F}\mathopen{}\left(t\right)\mathclose{}} = \begin{cases}
> 0, & t < 0 \\
> \tfrac{1}{4}, & 0 \le t < 1 \\
> \tfrac{3}{4}, & 1 \le t < 2 \\
> 1, & t \ge 2
> \end{cases}$$

> **NOTE:**
>
> **Theorem 6 (Properties of a CDF)** The [CDF](#def-cdf) $\mathbb{F}$ of any random variable $X$ is non-decreasing, and:
>
> $$\lim_{t \to -\infty} {\mathbb{F}\mathopen{}\left(t\right)\mathclose{}} = 0, \qquad \lim_{t \to \infty} {\mathbb{F}\mathopen{}\left(t\right)\mathclose{}} = 1$$

> **NOTE:**
>
> *Proof*. *Non-decreasing.* For $s < t$, $\{X \le t\}$ is the disjoint union of $\{X \le s\}$ and $\{s < X \le t\}$, so [finite additivity](probability-basics.llms.md#cor-probability-finitely-additive) gives:
>
> $$\begin{aligned}
> {\mathbb{F}\mathopen{}\left(t\right)\mathclose{}}
> &= \Pr(X \le s) + \Pr(s < X \le t)
> && \text{(additivity, and the definition of the CDF)} \\
> &\ge \Pr(X \le s)
> && \text{(probabilities are non-negative)} \\
> &= {\mathbb{F}\mathopen{}\left(s\right)\mathclose{}}
> && \text{(definition of the CDF)}
> \end{aligned}$$
>
> *Limit at* $-\infty$. The events $A_n = \{X \le -n\}$, $n = 1, 2, \ldots$, are decreasing, and their intersection is empty, because every outcome $\omega$ has $X(\omega) > -n$ once $n > -X(\omega)$. By [continuity of probability](probability-basics.llms.md#thm-continuity-probability), ${\mathbb{F}\mathopen{}\left(-n\right)\mathclose{}} = \Pr(A_n) \to 0$. For $t \le -n$, $0 \le {\mathbb{F}\mathopen{}\left(t\right)\mathclose{}} \le {\mathbb{F}\mathopen{}\left(-n\right)\mathclose{}}$, because $\mathbb{F}$ is non-decreasing, so ${\mathbb{F}\mathopen{}\left(t\right)\mathclose{}} \to 0$ as $t \to -\infty$.
>
> *Limit at* $\infty$. The events $B_n = \{X > n\}$ are decreasing, and their intersection is empty, because every outcome $\omega$ has $X(\omega) \le n$ once $n \ge X(\omega)$. By continuity of probability, $\Pr(B_n) \to 0$, so, by the [complement rule](probability-basics.llms.md#cor-p-neg0):
>
> $$\begin{aligned}
> {\mathbb{F}\mathopen{}\left(n\right)\mathclose{}}
> &= 1 - \Pr(X > n)
> && \text{(complement rule)} \\
> &\to 1 - 0
> && \text{(} \Pr(B_n) \to 0 \text{)}
> \end{aligned}$$
>
> For $t \ge n$, ${\mathbb{F}\mathopen{}\left(n\right)\mathclose{}} \le {\mathbb{F}\mathopen{}\left(t\right)\mathclose{}} \le 1$, because $\mathbb{F}$ is non-decreasing, so ${\mathbb{F}\mathopen{}\left(t\right)\mathclose{}} \to 1$ as $t \to \infty$.

> **NOTE:**
>
> **Theorem 7 (The CDF determines the distribution)** If random variables $X$ and $Y$ have the same [CDF](#def-cdf), then $\Pr(X \in B) = \Pr(Y \in B)$ for every [Borel set](https://en.wikipedia.org/wiki/Borel_set) $B \subseteq \mathbb{R}$, which includes every interval, and every set built from intervals by countably many unions, intersections, and complements.

> **NOTE:**
>
> *Remark*. The proof needs measure theory beyond these notes [\[7\]](#ref-billingsley1995probability), [\[11\]](#ref-wikipedia_cumulative_distribution_function).

> **NOTE:**
>
> **Definition 18 (Quantile function (population inverse CDF))** For a random variable $X$ with [cumulative distribution function (CDF)](#def-cdf) $\mathbb{F}$, its population **quantile function** (generalized inverse of $\mathbb{F}$) is [\[12\]](#ref-wikipedia_quantile_function):
>
> $${\mathbb{Q}\mathopen{}\left(p\right)\mathclose{}} \stackrel{\text{def}}{=}\inf {\mathopen{}\left\{t : {\mathbb{F}\mathopen{}\left(t\right)\mathclose{}} \ge p\right\}\mathclose{}}, \quad p \in (0, 1).$$

> **NOTE:**
>
> *Remark*. The restriction to $p \in (0, 1)$ keeps ${\mathbb{Q}\mathopen{}\left(p\right)\mathclose{}}$ finite: for $p = 1$, the set ${\mathopen{}\left\{t : {\mathbb{F}\mathopen{}\left(t\right)\mathclose{}} \ge 1\right\}\mathclose{}}$ is empty whenever ${\mathbb{F}\mathopen{}\left(t\right)\mathclose{}} < 1$ for every $t$, as for a [normal distribution](#def-normal), and the infimum of the empty set is $+\infty$.

> **NOTE:**
>
> **Example 19 (Median of the number of heads)** From [Example 18](#exm-cdf), ${\mathbb{F}\mathopen{}\left(t\right)\mathclose{}} \ge 0.5$ first holds at $t = 1$, so the median of the number of heads is ${\mathbb{Q}\mathopen{}\left(0.5\right)\mathclose{}} = 1$.

> **NOTE:**
>
> *Remark*. [Figure 2](#fig-pmf-cdf-quantile) shows the mass function, CDF and quantile function of the number of heads in two fair coin flips (top row), beside the density, CDF and quantile function of a standard normal variable (bottom row).

> **NOTE:**
>
> Show code
>
> ``` downlit
> # One ggplot2 figure serves every format:
> # qnp::interactive_plot() turns it into an interactive plotly widget
> # in HTML formats,
> # with the alt text as the aria-label,
> # and the handout and other formats draw it as it is.
> # Top row: X = number of heads in two fair coin flips,
> # so the pmf is 1/4, 1/2, 1/4 on 0, 1, 2, as in the examples above.
> # Bottom row: the standard normal distribution;
> # the density is shaded up to t = 1
> # to show that the CDF at t is the area to its left.
> local({
>   library(ggplot2)
>
>   heads <- 0:2
>   pmf <- c(1, 2, 1) / 4
>   cdf_steps <- cumsum(pmf)
>   shade_at <- 1
>   z <- seq(-3.5, 3.5, length.out = 300)
>   p_grid <- seq(0.005, 0.995, length.out = 300)
>   z_shade <- z[z <= shade_at]
>   blue <- "#1f77b4"
>
>   panel_names <- c(
>     "Coin flips: mass function",
>     "Coin flips: CDF",
>     "Coin flips: quantile function",
>     "Normal: density",
>     "Normal: CDF",
>     "Normal: quantile function"
>   )
>   panel_data <- function(panel, x, y) {
>     data.frame(
>       panel = factor(panel, levels = panel_names),
>       x = x,
>       y = y
>     )
>   }
>
>   # A discrete CDF is a right-continuous step function:
>   # it takes the upper value at each jump,
>   # so the closed dot is at the top of the jump.
>   # A discrete quantile function is left-continuous:
>   # it takes the lower value at each jump,
>   # so the closed dot is at the bottom.
>   # Each flat piece is a segment, with no vertical connector.
>   cdf_levels <- c(0, cdf_steps)
>   cdf_below <- head(cdf_levels, -1)
>   jump_probs <- head(cdf_steps, -1)
>   heads_below <- head(heads, -1)
>   heads_above <- tail(heads, -1)
>   cdf_left <- min(heads) - 1
>   cdf_right <- max(heads) + 1
>   cdf_starts <- c(cdf_left, heads)
>   cdf_ends <- c(heads, cdf_right)
>   quantile_starts <- c(0, jump_probs)
>   quantile_ends <- c(jump_probs, 1)
>   cdf_panel <- factor(panel_names[2], levels = panel_names)
>   quantile_panel <- factor(panel_names[3], levels = panel_names)
>
>   bars <- panel_data(panel_names[1], heads, pmf)
>   cdf_segments <- tibble::tibble(
>     panel = cdf_panel,
>     x = cdf_starts,
>     xend = cdf_ends,
>     y = cdf_levels,
>     yend = cdf_levels
>   )
>   quantile_segments <- tibble::tibble(
>     panel = quantile_panel,
>     x = quantile_starts,
>     xend = quantile_ends,
>     y = heads,
>     yend = heads
>   )
>   segments <- dplyr::bind_rows(cdf_segments, quantile_segments)
>   closed_cdf <- panel_data(panel_names[2], heads, cdf_steps)
>   closed_quantile <- panel_data(panel_names[3], jump_probs, heads_below)
>   closed_dots <- dplyr::bind_rows(closed_cdf, closed_quantile)
>   open_cdf <- panel_data(panel_names[2], heads, cdf_below)
>   open_quantile <- panel_data(panel_names[3], jump_probs, heads_above)
>   open_dots <- dplyr::bind_rows(open_cdf, open_quantile)
>   curves <- rbind(
>     panel_data(panel_names[4], z, dnorm(z)),
>     panel_data(panel_names[5], z, pnorm(z)),
>     panel_data(panel_names[6], p_grid, qnorm(p_grid))
>   )
>   shaded <- panel_data(
>     panel_names[4],
>     c(z_shade, shade_at),
>     c(dnorm(z_shade), 0)
>   )
>   marked <- panel_data(panel_names[5], shade_at, pnorm(shade_at))
>
>   pmf_cdf_quantile <- ggplot(mapping = aes(x = x, y = y)) +
>     geom_col(
>       data = bars,
>       fill = blue,
>       width = 0.6
>     ) +
>     geom_segment(
>       data = segments,
>       mapping = aes(xend = xend, yend = yend),
>       colour = blue
>     ) +
>     geom_point(
>       data = open_dots,
>       shape = 21,
>       fill = "white",
>       colour = blue
>     ) +
>     geom_point(
>       data = closed_dots,
>       colour = blue
>     ) +
>     geom_line(
>       data = curves,
>       colour = blue
>     ) +
>     geom_ribbon(
>       data = shaded,
>       mapping = aes(ymin = 0, ymax = y),
>       fill = blue,
>       alpha = 0.3
>     ) +
>     geom_point(
>       data = marked,
>       colour = blue
>     ) +
>     facet_wrap(
>       ~panel,
>       nrow = 2,
>       scales = "free"
>     ) +
>     labs(
>       x = NULL,
>       y = NULL
>     ) +
>     theme_minimal() +
>     theme(panel.spacing = unit(2, "lines"))
>
>   qnp::interactive_plot(
>     plot = pmf_cdf_quantile,
>     alt = fig_alt
>   )
> })
> ```
>
> Figure 2: A probability mass function, cumulative distribution function and quantile function for a discrete random variable (top row: the number of heads in two fair coin flips) and a continuous one (bottom row: the standard normal distribution). The shaded area under the normal density up to a point equals the CDF at that point. The quantile function reverses the CDF: its axes are the CDF’s, swapped. At each jump of a [discrete](random-variables.llms.md#def-discrete-rv) CDF, a closed dot marks the value the CDF takes at that point and an open dot marks the value it does not take there. The CDF takes the value at the top of each jump. The discrete quantile function jumps at the same [probabilities](probability-basics.llms.md#def-probability), with the closed dot at the bottom of each jump and the open dot at the top.

> **NOTE:**
>
> **Theorem 8 (A density integrates to the CDF)** If $X$ is a continuous random variable with density $f$ and CDF $\mathbb{F}$, then for every $t$:
>
> $${\mathbb{F}\mathopen{}\left(t\right)\mathclose{}} = \int_{-\infty}^{t} f(x)\,dx$$

> **NOTE:**
>
> *Proof*. For any $a < t$, $\{X \le t\}$ is the disjoint union of $\{X \le a\}$ and $\{a < X \le t\}$, and $\Pr(X = a) = 0$ because $X$ is continuous. So:
>
> $$\begin{aligned}
> {\mathbb{F}\mathopen{}\left(t\right)\mathclose{}}
> &= \Pr(X \le a) + \Pr(a < X \le t)
> && \text{(additivity, and the definition of the CDF)} \\
> &= {\mathbb{F}\mathopen{}\left(a\right)\mathclose{}} + \Pr(a \le X \le t)
> && \text{(definition of the CDF; } \Pr(X = a) = 0 \text{)} \\
> &= {\mathbb{F}\mathopen{}\left(a\right)\mathclose{}} + \int_a^t f(x)\,dx
> && \text{(definition of the density)}
> \end{aligned}$$
>
> Letting $a \to -\infty$, ${\mathbb{F}\mathopen{}\left(a\right)\mathclose{}} \to 0$ ([Theorem 6](#thm-cdf-properties)), which gives ${\mathbb{F}\mathopen{}\left(t\right)\mathclose{}} = \int_{-\infty}^{t} f(x)\,dx$.

> **NOTE:**
>
> **Theorem 9 (The derivative of the CDF is the density where the density is continuous)** If $X$ is a continuous random variable with density $f$ and CDF $\mathbb{F}$, then at every $t$ where $f$ is continuous:
>
> $$f(t) = \frac{\partial}{\partial t} {\mathbb{F}\mathopen{}\left(t\right)\mathclose{}}$$

> **NOTE:**
>
> *Proof*. By [Theorem 8](#thm-density-vs-CDF), ${\mathbb{F}\mathopen{}\left(t\right)\mathclose{}} = \int_{-\infty}^{t} f(x)\,dx$. The fundamental theorem of calculus then gives $\frac{\partial}{\partial t} \int_{-\infty}^{t} f(x)\,dx = f(t)$ at every $t$ where $f$ is continuous.

> **NOTE:**
>
> **Corollary 1 (A CDF has its density as derivative at all but finitely many points)** If $X$ is a continuous random variable with CDF $\mathbb{F}$ and a density $f$ that is continuous at all but finitely many points, then $\mathbb{F}$ is differentiable with $\mathbb{F}' = f$ at all but finitely many points.

> **NOTE:**
>
> *Proof*. At every point $t$ where $f$ is continuous, [Theorem 9](#thm-cdf-derivative-is-density) gives $\mathbb{F}'(t) = f(t)$, and by assumption those are all but finitely many points.

> **NOTE:**
>
> *Remark*. Every density in these notes is continuous at all but finitely many points, so [Corollary 1](#cor-cdf-derivative-density-ae) applies to each of them.

> **NOTE:**
>
> **Example 20 (CDF and density of a uniform random variable)** For $X \sim \text{Uniform}(0, 1)$ with the density $f$ of [Definition 12](#def-uniform), and $t \in [0, 1]$:
>
> $$\begin{aligned}
> {\mathbb{F}\mathopen{}\left(t\right)\mathclose{}}
> &= \int_{-\infty}^{t} f(x)\,dx
> && \text{(the CDF is the integral of the density)} \\
> &= \int_{-\infty}^{0} 0\,dx + \int_{0}^{t} 1\,dx
> && \text{(split at 0, and substitute } f \text{)} \\
> &= t
> && \text{(integrate)}
> \end{aligned}$$
>
> For $t \in (0, 1)$, where $f$ is continuous,
>
> $$\begin{aligned}
> \frac{\partial}{\partial t} {\mathbb{F}\mathopen{}\left(t\right)\mathclose{}} &= 1 \\
> &= f(t).
> \end{aligned}$$
>
> At $t = 1$, $f$ jumps from 1 to 0, and $\mathbb{F}$ has no derivative: its slope is 1 on the left and 0 on the right.

> **NOTE:**
>
> **Theorem 10 (A piecewise-smooth CDF has its derivative as a density)** If the CDF $\mathbb{F}$ of a random variable $X$ is continuous everywhere, and has a continuous derivative at all but finitely many points, then $X$ is continuous, and $\mathbb{F}'$ (given any values at the finitely many exceptional points) is a density of $X$.

> **NOTE:**
>
> *Proof*. For events $A \subseteq B$, $B$ is the disjoint union of $A$ and $B \setminus A$, so additivity gives $\Pr(A) \le \Pr(B)$. For any $x$ and $\Delta> 0$, $\{X = x\} \subseteq \{x - \Delta< X \le x\}$, so:
>
> $$\begin{aligned}
> 0
> &\le \Pr(X = x)
> && \text{(probabilities are non-negative)} \\
> &\le \Pr(x - \Delta< X \le x)
> && \text{(} \{X = x\} \subseteq \{x - \Delta< X \le x\} \text{)} \\
> &= {\mathbb{F}\mathopen{}\left(x\right)\mathclose{}} - {\mathbb{F}\mathopen{}\left(x - \Delta\right)\mathclose{}}
> && \text{(additivity, and the definition of the CDF)}
> \end{aligned}$$
>
> and ${\mathbb{F}\mathopen{}\left(x\right)\mathclose{}} - {\mathbb{F}\mathopen{}\left(x - \Delta\right)\mathclose{}} \to 0$ as $\Delta\downarrow 0$, because $\mathbb{F}$ is continuous. So $\Pr(X = x) = 0$ for every $x$, and $X$ is continuous. Then, for $a \le b$:
>
> $$\begin{aligned}
> \Pr(a \le X \le b)
> &= \Pr(a < X \le b)
> && \text{(} \Pr(X = a) = 0 \text{)} \\
> &= {\mathbb{F}\mathopen{}\left(b\right)\mathclose{}} - {\mathbb{F}\mathopen{}\left(a\right)\mathclose{}}
> && \text{(additivity, and the definition of the CDF)} \\
> &= \int_a^b \mathbb{F}'(x)\,dx
> && \text{(fundamental theorem of calculus)}
> \end{aligned}$$
>
> The last step applies the fundamental theorem of calculus on each piece of $[a, b]$ between exceptional points, where $\mathbb{F}'$ is continuous, and joins the pieces using the continuity of $\mathbb{F}$ at the exceptional points. Finally, $\mathbb{F}' \ge 0$ wherever it exists, because $\mathbb{F}$ is non-decreasing ([Theorem 6](#thm-cdf-properties)).

> **NOTE:**
>
> **Example 21 (A density from a CDF with a corner)** Let $X$ have CDF ${\mathbb{F}\mathopen{}\left(t\right)\mathclose{}} = 0$ for $t < 0$, ${\mathbb{F}\mathopen{}\left(t\right)\mathclose{}} = t^2$ for $0 \le t \le 1$, and ${\mathbb{F}\mathopen{}\left(t\right)\mathclose{}} = 1$ for $t > 1$. This $\mathbb{F}$ is continuous everywhere, and has a continuous derivative everywhere except $t = 1$, where its slope drops from 2 to 0. By [Theorem 10](#thm-cdf-derivative-density), $X$ is continuous with density $f(t) = 2t$ for $0 \le t < 1$ and $f(t) = 0$ otherwise. As a check, $\int_0^1 2t\,dt = 1$.

> **NOTE:**
>
> **Theorem 11 (A density as a limit of interval probabilities)** If $X$ is a continuous random variable with density $f$, and $f$ is continuous at $x$, then $f(x)$ is the limit of the probability that $X$ falls in an interval starting at $x$, divided by the width of that interval, as that width shrinks to 0:
>
> $$f(x) = \lim_{\Delta\downarrow 0} \frac{\Pr(x \le X < x + \Delta)}{\Delta}$$

> **NOTE:**
>
> *Proof*. For $\Delta> 0$:
>
> $$\begin{aligned}
> \frac{\Pr(x \le X < x + \Delta)}{\Delta}
> &= \frac{\Pr(x < X \le x + \Delta)}{\Delta}
> && \text{(} \Pr(X = x) = 0 \text{ and } \Pr(X = x + \Delta) = 0 \text{)} \\
> &= \frac{{\mathbb{F}\mathopen{}\left(x + \Delta\right)\mathclose{}} - {\mathbb{F}\mathopen{}\left(x\right)\mathclose{}}}{\Delta}
> && \text{(additivity, and the definition of the CDF)}
> \end{aligned}$$
>
> By [Theorem 9](#thm-cdf-derivative-is-density), $\mathbb{F}$ is differentiable at $x$ with $\mathbb{F}'(x) = f(x)$, so this difference quotient converges to $f(x)$ as $\Delta\downarrow 0$.

> **NOTE:**
>
> *Remark*. For small $\Delta> 0$, $f(x) \cdot\Delta\approx \Pr(x \le X < x + \Delta)$. Although a density is not unique ([Theorem 1](#thm-density-not-unique)), this limit pins down its value at every point where it is continuous.
>
> See also Rothman et al. [\[13\]](#ref-me4) (Chapter 22, p. 535).

> **NOTE:**
>
> **Example 22 (The uniform density as a limit)** For $X \sim \text{Uniform}(0, 1)$ and $x \in [0, 1)$, $\Pr(x \le X < x + \Delta) = \Delta$ once $\Delta\le 1 - x$, so:
>
> $$\begin{aligned}
> f(x)
> &= \lim_{\Delta\downarrow 0} \frac{\Delta}{\Delta} \\
> &= 1
> \end{aligned}$$
>
> For $x < 0$ or $x > 1$, the interval eventually misses $[0, 1]$, so the limit is $0$. Both agree with the density of [Definition 12](#def-uniform).

> **NOTE:**
>
> **Proposition 2 (The density limit is the right derivative of the CDF)** If $X$ is a continuous random variable with CDF $\mathbb{F}$, then for every $x$:
>
> $$\lim_{\Delta\downarrow 0} \frac{\Pr(x \le X < x + \Delta)}{\Delta}
> = \lim_{\Delta\downarrow 0} \frac{{\mathbb{F}\mathopen{}\left(x + \Delta\right)\mathclose{}} - {\mathbb{F}\mathopen{}\left(x\right)\mathclose{}}}{\Delta}$$
>
> whenever either limit exists; the right-hand side is the right derivative of $\mathbb{F}$ at $x$.

> **NOTE:**
>
> *Proof*. The first two lines of the proof of [Theorem 11](#thm-density-limit) use only that $X$ is continuous, so for every $\Delta> 0$ the two quotients are equal. Equal functions of $\Delta$ have the same limit as $\Delta\downarrow 0$, or both have none.

> **NOTE:**
>
> **Example 23 (The density limit at a jump)** At a point where $f$ is not continuous, the limit can differ from the chosen value $f(x)$. For $X \sim \text{Uniform}(0, 1)$ with the density $f$ of [Definition 12](#def-uniform), which sets $f(1) = 1$ and $f(x) = 0$ for $x > 1$, and for $\Delta> 0$:
>
> $$\begin{aligned}
> \Pr(1 \le X < 1 + \Delta)
> &= \Pr(1 \le X \le 1 + \Delta)
> && \text{(} \Pr(X = 1 + \Delta) = 0 \text{)} \\
> &= \int_1^{1 + \Delta} f(x)\,dx
> && \text{(definition of the density)} \\
> &= 0
> && \text{(} f = 0 \text{ on } (1, 1 + \Delta] \text{; one point does not change an integral)}
> \end{aligned}$$
>
> So the limit of $\Pr(1 \le X < 1 + \Delta) / \Delta$ at $x = 1$ is 0, although $f(1) = 1$. By [Proposition 2](#prp-density-limit-right-derivative), 0 is also the right derivative of $\mathbb{F}$ at 1, matching the slope of 0 on the right in [Example 20](#exm-density-vs-CDF).

> **NOTE:**
>
> **Theorem 12 (Density functions integrate to 1)** If $X$ is a continuous random variable with density $f$:
>
> $$\int_{-\infty}^{\infty} f(x)\, dx = 1$$

> **NOTE:**
>
> *Proof*. $$\begin{aligned}
> \int_{-\infty}^{\infty} f(x)\, dx
> &= \lim_{b \to \infty} \int_{-\infty}^{b} f(x)\, dx
> && \text{(definition of an improper integral)} \\
> &= \lim_{b \to \infty} {\mathbb{F}\mathopen{}\left(b\right)\mathclose{}}
> && \text{(the CDF is the integral of the density)} \\
> &= 1
> && \text{(limit of a CDF)}
> \end{aligned}$$
>
> The last step is [Theorem 6](#thm-cdf-properties).

> **NOTE:**
>
> **Example 24 (The uniform density integrates to 1)** For $X \sim \text{Uniform}(0, 1)$ ([Definition 12](#def-uniform)),
>
> $$\begin{aligned}
> \int_{-\infty}^{\infty} f(x)\,dx &= \int_0^1 1\,dx \\
> &= 1.
> \end{aligned}$$

> **NOTE:**
>
> **Theorem 13 (Gaussian distributions are closed under affine transformations)** If $X \sim {\operatorname{N}\mathopen{}\left(\mu, \sigma^2\right)\mathclose{}}$ and $a \ne 0$, then $aX + b \sim {\operatorname{N}\mathopen{}\left(a\mu+ b, a^2\sigma^2\right)\mathclose{}}$.

> **NOTE:**
>
> *Proof*. Let $Y = aX + b$. Let $f$ be the [density](random-variables.llms.md#def-pdf) of $X$. The [CDF](random-variables.llms.md#def-cdf) of $Y$ is $\mathbb{F}_Y\mathopen{}\left(y\right)\mathclose{} = \Pr(aX + b \le y)$. The density $f$ is [continuous](https://morrison-lab.github.io/mds/calculus-integration.html#def-continuous) everywhere. So at every $y$, the [derivative](https://morrison-lab.github.io/mds/calculus-derivatives.html#def-derivative) of $\mathbb{F}_Y\mathopen{}\left(y\right)\mathclose{}$ is the density of $Y$, by [the derivative of the CDF is the density](random-variables.llms.md#thm-cdf-derivative-is-density). To differentiate $\mathbb{F}_Y\mathopen{}\left(y\right)\mathclose{}$, write it through the CDF $\mathbb{F}_X$ of $X$. There are two cases, by the sign of $a$.
>
> - **Case** $a > 0$. Dividing by $a > 0$ leaves $\le$ as $\le$, so:
>
>   $$\begin{aligned}
>   \mathbb{F}_Y\mathopen{}\left(y\right)\mathclose{}
>   &= {\Pr\mathopen{}\left(X \le \frac{y-b}{a}\right)\mathclose{}}
>   && \text{(} aX + b \le y \iff X \le (y-b)/a \text{)} \\
>   &= \mathbb{F}_X\mathopen{}\left(\frac{y-b}{a}\right)\mathclose{}
>   && \text{(definition of the CDF)}
>   \end{aligned}$$
>
>   The [chain rule](https://morrison-lab.github.io/mds/calculus-derivatives.html#thm-chain-rule) gives the derivative:
>
>   $$\frac{\partial}{\partial y} \mathbb{F}_Y\mathopen{}\left(y\right)\mathclose{}
>   = \frac{1}{a} f\mathopen{}\left(\frac{y-b}{a}\right)\mathclose{}
>   = \frac{1}{\mathopen{}\left|a\right|\mathclose{}} f\mathopen{}\left(\frac{y-b}{a}\right)\mathclose{}
>   \quad \text{(} \mathopen{}\left|a\right|\mathclose{} = a \text{)}$$
>
> - **Case** $a < 0$. Dividing by $a < 0$ turns $\le$ into $\ge$, and $\Pr(X = x) = 0$ for a [continuous random variable](random-variables.llms.md#def-continuous-rv) $X$, so:
>
>   $$\begin{aligned}
>   \mathbb{F}_Y\mathopen{}\left(y\right)\mathclose{}
>   &= {\Pr\mathopen{}\left(X \ge \frac{y-b}{a}\right)\mathclose{}}
>   && \text{(} aX + b \le y \iff X \ge (y-b)/a \text{)} \\
>   &= 1 - \mathbb{F}_X\mathopen{}\left(\frac{y-b}{a}\right)\mathclose{}
>   && \text{(complement, and } \Pr(X = (y-b)/a) = 0 \text{)}
>   \end{aligned}$$
>
>   The chain rule gives the derivative:
>
>   $$\frac{\partial}{\partial y} \mathbb{F}_Y\mathopen{}\left(y\right)\mathclose{}
>   = -\frac{1}{a} f\mathopen{}\left(\frac{y-b}{a}\right)\mathclose{}
>   = \frac{1}{\mathopen{}\left|a\right|\mathclose{}} f\mathopen{}\left(\frac{y-b}{a}\right)\mathclose{}
>   \quad \text{(} \mathopen{}\left|a\right|\mathclose{} = -a \text{)}$$
>
> In both cases, $Y$ has density $\mathbb{p}(Y=y) = f\mathopen{}\left((y-b)/a\right)\mathclose{} / \mathopen{}\left|a\right|\mathclose{}$. Substitute the [Gaussian](random-variables.llms.md#def-normal) density of $X$:
>
> $$\begin{aligned}
> \mathbb{p}(Y=y)
> &= \frac{1}{\mathopen{}\left|a\right|\mathclose{}} \cdot\frac{1}{\sigma\sqrt{2\pi}} \text{e}^{-\frac{\mathopen{}\left((y-b)/a - \mu\right)\mathclose{}^2}{2\sigma^2}}
> && \text{(Gaussian density of } X \text{)} \\
> &= \frac{1}{\mathopen{}\left|a\right|\mathclose{}\sigma\sqrt{2\pi}} \text{e}^{-\frac{\mathopen{}\left((y-b-a\mu)/a\right)\mathclose{}^2}{2\sigma^2}}
> && \text{(common denominator } a \text{)} \\
> &= \frac{1}{\mathopen{}\left|a\right|\mathclose{}\sigma\sqrt{2\pi}} \text{e}^{-\frac{(y-(a\mu+b))^2}{2a^2\sigma^2}}
> && \text{(} (u/a)^2 = u^2/a^2 \text{)} \\
> &= \frac{1}{\sqrt{a^2\sigma^2}\sqrt{2\pi}} \text{e}^{-\frac{(y-(a\mu+b))^2}{2a^2\sigma^2}}
> && \text{(} \mathopen{}\left|a\right|\mathclose{}\sigma= \sqrt{a^2\sigma^2} \text{)}
> \end{aligned}$$
>
> The last line is the density of ${\operatorname{N}\mathopen{}\left(a\mu+ b, a^2\sigma^2\right)\mathclose{}}$ because $a^2\sigma^2> 0$.

> **NOTE:**
>
> **Example 25 (Standardizing a Gaussian random variable)**
>
> Let $X \sim {\operatorname{N}\mathopen{}\left(\mu, \sigma^2\right)\mathclose{}}$ with $\sigma> 0$, and let $Z = (X - \mu) / \sigma$. Then $Z = aX + b$ with $a = 1 / \sigma$ and $b = -\mu/ \sigma$, and $a \ne 0$. By [Theorem 13](#thm-normal-affine), $Z$ is [Gaussian](random-variables.llms.md#def-normal) with parameters:
>
> $$\begin{aligned}
> a\mu+ b
> &= \frac{\mu}{\sigma} - \frac{\mu}{\sigma}
> && \text{(substitute } a \text{ and } b \text{)} \\
> &= 0
> && \text{(} u - u = 0 \text{)}
> \\
> a^2\sigma^2
> &= \frac{\sigma^2}{\sigma^2}
> && \text{(} a^2 = 1/\sigma^2\text{)} \\
> &= 1
> && \text{(} u/u = 1 \text{)}
> \end{aligned}$$
>
> So $Z \sim {\operatorname{N}\mathopen{}\left(0, 1\right)\mathclose{}}$.

> **NOTE:**
>
> **Definition 19 (Jointly distributed random variables)** Random variables $X_1, \ldots, X_n$ are **jointly distributed** when they are defined on the same [sample space](probability-basics.llms.md#def-sample-space) $\Omega$, so that an event about several of them at once, such as $\{X_1 \le x_1\} \cap \{X_2 \le x_2\}$, has a probability.

> **NOTE:**
>
> *Remark*. We write $\Pr(X \in A, Y \in B)$ for $\Pr(\{X \in A\} \cap \{Y \in B\})$, and similarly for more variables.

> **NOTE:**
>
> **Example 26 (The first flip and the total)** In [Example 1](#exm-random-variable), let $X_1$ indicate heads on the first flip (as in [Example 10](#exm-bernoulli-pmf)), and let $X$ be the total number of heads. Both are functions on the same sample space, ${\mathopen{}\left\{HH, HT, TH, TT\right\}\mathclose{}}$, so they are jointly distributed, and, for example:
>
> $$\begin{aligned}
> \Pr(X_1 = 1, X = 1)
> &= \Pr({\mathopen{}\left\{HH, HT\right\}\mathclose{}} \cap {\mathopen{}\left\{HT, TH\right\}\mathclose{}}) \\
> &= \Pr({\mathopen{}\left\{HT\right\}\mathclose{}}) \\
> &= \tfrac{1}{4}
> \end{aligned}$$

> **NOTE:**
>
> **Definition 20 (Joint distribution)** The **joint distribution** of [jointly distributed](#def-jointly-distributed) random variables $X_1, \ldots, X_n$ is the function that assigns to each set $A \subseteq \mathbb{R}^n$ for which $\{(X_1, \ldots, X_n) \in A\}$ is an [event](probability-basics.llms.md#def-event) the probability $\Pr((X_1, \ldots, X_n) \in A)$ [\[14\]](#ref-wikipedia_joint_probability_distribution).

> **NOTE:**
>
> **Example 27 (Joint distribution of the first flip and the total)** In [Example 26](#exm-jointly-distributed), the joint distribution of $X_1$ and $X$ assigns to the set $A = {\mathopen{}\left\{(x_1, x) : x_1 = 1,\, x \ge 1\right\}\mathclose{}}$ the probability
>
> $$\begin{aligned}
> \Pr((X_1, X) \in A)
> &= \Pr({\mathopen{}\left\{HH, HT\right\}\mathclose{}}) \\
> &= \tfrac{1}{2}
> \end{aligned}$$
>
> since the first flip is heads exactly on $HH$ and $HT$, and each of those outcomes has at least one head.

> **NOTE:**
>
> **Theorem 14 (A joint distribution is determined by its rectangle probabilities)** If [jointly distributed](#def-jointly-distributed) random variables $X_1, \ldots, X_n$, and jointly distributed random variables $Y_1, \ldots, Y_n$, satisfy
>
> $$\Pr(X_1 \in A_1, \ldots, X_n \in A_n) = \Pr(Y_1 \in A_1, \ldots, Y_n \in A_n)$$
>
> for all sets $A_1, \ldots, A_n$ of real numbers for which these are events, then $(X_1, \ldots, X_n)$ and $(Y_1, \ldots, Y_n)$ have the same [joint distribution](#def-joint-distribution).

> **NOTE:**
>
> *Remark*. The proof needs measure theory beyond these notes: the sets $A_1 \times \cdots \times A_n$ form a $\pi$-system, and two probability measures that agree on a $\pi$-system agree on the $\sigma$-algebra it generates [\[7\]](#ref-billingsley1995probability).

> **NOTE:**
>
> **Definition 21 (Joint probability mass function (joint PMF))** For [jointly distributed](#def-jointly-distributed) discrete random variables $X$ and $Y$, the **joint probability mass function** (**joint PMF**) of $X$ and $Y$ is the probability that $X$ takes the value $x$ and $Y$ takes the value $y$:
>
> $$\mathbb{P}(X = x,\, Y = y) \stackrel{\text{def}}{=}\Pr(\{X = x\} \cap \{Y = y\})$$

> **NOTE:**
>
> **Example 28 (Joint PMF of the first flip and the total)** Continuing [Example 26](#exm-jointly-distributed), each outcome of the two flips fixes both $X_1$ and $X$, so the joint PMF puts probability $1/4$ on each outcome’s pair of values:
>
> |           |   $X = 0$    |   $X = 1$    |   $X = 2$    |
> |:---------:|:------------:|:------------:|:------------:|
> | $X_1 = 0$ | $1/4$ ($TT$) | $1/4$ ($TH$) |     $0$      |
> | $X_1 = 1$ |     $0$      | $1/4$ ($HT$) | $1/4$ ($HH$) |

> **NOTE:**
>
> **Definition 22 (Marginal distribution)** When a random variable $X$ is one of several [jointly distributed](#def-jointly-distributed) random variables, the distribution of $X$ by itself (its CDF, and its PMF or density) is called the **marginal distribution** of $X$ [\[15\]](#ref-wikipedia_marginal_distribution).

> **NOTE:**
>
> *Remark*. The word “marginal” only says that the other variables are being set aside; the marginal distribution of $X$ is the same object as the distribution of $X$.

> **NOTE:**
>
> **Example 29 (Marginal distribution of the total)** In [Example 28](#exm-joint-pmf), the marginal distribution of the total $X$ is the PMF of [Example 9](#exm-pmf): $\mathbb{P}(X = 0) = 1/4$, $\mathbb{P}(X = 1) = 1/2$, $\mathbb{P}(X = 2) = 1/4$.

> **NOTE:**
>
> **Theorem 15 (Marginal PMF from a joint PMF)** If $X$ and $Y$ are jointly distributed discrete random variables, then for every $x$:
>
> $$\mathbb{P}(X = x) = \sum_{y \in \mathcal{R}(Y)} \mathbb{P}(X = x,\, Y = y)$$

> **NOTE:**
>
> *Proof*. The event $\{X = x\}$ is the disjoint union of the events $\{X = x\} \cap \{Y = y\}$ over the countably many values $y \in \mathcal{R}(Y)$, so:
>
> $$\begin{aligned}
> \mathbb{P}(X = x)
> &= {\Pr\mathopen{}\left(\bigcup_{y \in \mathcal{R}(Y)} \mathopen{}\left(\{X = x\} \cap \{Y = y\}\right)\mathclose{}\right)\mathclose{}}
> && \text{(the events partition } \{X = x\} \text{)} \\
> &= \sum_{y \in \mathcal{R}(Y)} \Pr(\{X = x\} \cap \{Y = y\})
> && \text{(countable additivity)} \\
> &= \sum_{y \in \mathcal{R}(Y)} \mathbb{P}(X = x,\, Y = y)
> && \text{(definition of the joint PMF)}
> \end{aligned}$$

> **NOTE:**
>
> **Example 30 (Summing a row of the joint PMF)** In [Example 28](#exm-joint-pmf), summing the $X_1 = 1$ row:
>
> $$\begin{aligned}
> \mathbb{P}(X_1 = 1)
> &= \mathbb{P}(X_1 = 1, X = 0) + \mathbb{P}(X_1 = 1, X = 1) + \mathbb{P}(X_1 = 1, X = 2)
> && \text{(marginal PMF from the joint PMF)} \\
> &= 0 + \tfrac{1}{4} + \tfrac{1}{4}
> && \text{(read the table)} \\
> &= \tfrac{1}{2}
> && \text{(add)}
> \end{aligned}$$
>
> which matches $X_1 \sim \operatorname{Ber}(1/2)$ from [Example 10](#exm-bernoulli-pmf).

> **NOTE:**
>
> **Definition 23 (Joint probability density function (joint density))** For [jointly distributed](#def-jointly-distributed) continuous random variables $X$ and $Y$, a **joint probability density function** (**joint density**) of $X$ and $Y$, denoted $f_{X,Y}(x, y)$ or $\mathbb{p}(X = x,\, Y = y)$, is a function $f_{X,Y}$ on $\mathbb{R}^2$ that satisfies:
>
> - $f_{X,Y}(x, y) \ge 0$ for every $(x, y)$.
> - The integral of $f_{X,Y}$ over any region $A \subseteq \mathbb{R}^2$ is the probability that the pair $(X, Y)$ falls in $A$: $$\Pr((X, Y) \in A) = \iint_A f_{X,Y}(x, y)\,dx\,dy$$

> **NOTE:**
>
> *Remark*. As with [events](probability-basics.llms.md#def-event), a fully rigorous version restricts $A$ to a designated collection of regions; every region that arises in these notes is in it.

> **NOTE:**
>
> **Example 31 (A joint density on a triangle)** Let $f_{X,Y}(x, y) = 2$ for $0 \le x \le y \le 1$, and $0$ otherwise. The triangle $\{(x, y) : 0 \le x \le y \le 1\}$ has area $1/2$, so $f_{X,Y}$ gives the whole plane probability $2 \cdot\tfrac{1}{2} = 1$, and it is the joint density of a pair $(X, Y)$ with $X \le Y$ always. For example, the probability that both are at most $1/2$ is $2$ times the area of the smaller triangle $\{0 \le x \le y \le 1/2\}$:
>
> $$\begin{aligned}
> \Pr(X \le \tfrac{1}{2}, Y \le \tfrac{1}{2})
> &= 2 \cdot\tfrac{1}{8} \\
> &= \tfrac{1}{4}
> \end{aligned}$$

> **NOTE:**
>
> **Theorem 16 (Not every pair of continuous random variables has a joint density)** If $X$ is a continuous random variable, then the pair $(X, X)$ has no [joint density](#def-joint-pdf).

> **NOTE:**
>
> *Proof*. Suppose $f$ were a joint density of $(X, X)$, and let $L = {\mathopen{}\left\{(x, y) : y = x\right\}\mathclose{}}$ be the diagonal line. Every outcome $\omega$ has $X(\omega) = X(\omega)$, so ${\mathopen{}\left\{(X, X) \in L\right\}\mathclose{}} = \Omega$. For each $x$, the function $y \mapsto \text{1}_{y = x} f(x, y)$ is $0$ except at the single point $y = x$, so its integral over $y$ is $0$. Then:
>
> $$\begin{aligned}
> 1
> &= \Pr((X, X) \in L)
> && \text{(} {\mathopen{}\left\{(X, X) \in L\right\}\mathclose{}} = \Omega\text{, and } \Pr(\Omega) = 1 \text{)} \\
> &= \iint_L f(x, y)\,dx\,dy
> && \text{(definition of a joint density)} \\
> &= \int_{-\infty}^{\infty} \mathopen{}\left(\int_{-\infty}^{\infty} \text{1}_{y = x} f(x, y)\,dy\right)\mathclose{}\,dx
> && \text{(iterate the integral; Tonelli's theorem)} \\
> &= \int_{-\infty}^{\infty} 0\,dx
> && \text{(the inner integrand is 0 except at } y = x \text{)} \\
> &= 0
> && \text{(integrate)}
> \end{aligned}$$
>
> which is a contradiction. Tonelli’s theorem allows the iterated integral because $f \ge 0$ ([Fubini–Tonelli theorem](https://morrison-lab.github.io/mds/calculus-double-integrals.html#thm-fubini-tonelli); Billingsley [\[7\]](#ref-billingsley1995probability), Theorem 18.3).

> **NOTE:**
>
> **Theorem 17 (Marginal density from a joint density)** If $X$ and $Y$ have joint density $f_{X,Y}$, then $X$ has the density:
>
> $$f_X(x) = \int_{-\infty}^{\infty} f_{X,Y}(x, y)\,dy$$

> **NOTE:**
>
> *Proof*. For $a \le b$, the event $\{a \le X \le b\}$ is the event that $(X, Y)$ falls in the strip $[a, b] \times \mathbb{R}$, so:
>
> $$\begin{aligned}
> \Pr(a \le X \le b)
> &= \Pr((X, Y) \in [a, b] \times \mathbb{R})
> && \text{(same event)} \\
> &= \iint_{[a, b] \times \mathbb{R}} f_{X,Y}(x, y)\,dx\,dy
> && \text{(definition of a joint density)} \\
> &= \int_a^b \mathopen{}\left(\int_{-\infty}^{\infty} f_{X,Y}(x, y)\,dy\right)\mathclose{}\,dx
> && \text{(iterate the integral; Tonelli's theorem)} \\
> &= \int_a^b f_X(x)\,dx
> && \text{(definition of } f_X \text{)}
> \end{aligned}$$
>
> Tonelli’s theorem allows the iterated integral because $f_{X,Y} \ge 0$ ([Fubini–Tonelli theorem](https://morrison-lab.github.io/mds/calculus-double-integrals.html#thm-fubini-tonelli); Billingsley [\[7\]](#ref-billingsley1995probability), Theorem 18.3). So $f_X$ satisfies [Definition 10](#def-pdf).

> **NOTE:**
>
> **Example 32 (Marginal densities on the triangle)** For the joint density of [Example 31](#exm-joint-pdf) and $x \in [0, 1]$, $f_{X,Y}(x, y) = 2$ exactly when $x \le y \le 1$, so:
>
> $$\begin{aligned}
> f_X(x)
> &= \int_{-\infty}^{\infty} f_{X,Y}(x, y)\,dy
> && \text{(marginal density from a joint density)} \\
> &= \int_x^1 2\,dy
> && \text{(} f_{X,Y}(x, y) = 2 \text{ for } x \le y \le 1 \text{, else } 0 \text{)} \\
> &= 2(1 - x)
> && \text{(integrate)}
> \end{aligned}$$
>
> The same steps with the roles swapped give
>
> $$\begin{aligned}
> f_Y(y) &= \int_0^y 2\,dx \\
> &= 2y
> \end{aligned}$$
>
> for $y \in [0, 1]$.

> **NOTE:**
>
> **Definition 24 (Joint density-mass function)** Let $X$ be a discrete random variable and $Y$ a continuous random variable, [jointly distributed](#def-jointly-distributed). A **joint density-mass function** of $X$ and $Y$, denoted $\mathbb{p}(X = x,\, Y = y)$, is a function $\mathbb{p}(X = x,\, Y = y) \ge 0$ that is a probability mass in $x$ and a probability density in $y$: for every $x$ and every set $B \subseteq \mathbb{R}$,
>
> $$\Pr(X = x,\, Y \in B) = \int_{B} \mathbb{p}(X = x,\, Y = y)\,dy$$

> **NOTE:**
>
> *Remark*. When $X$ is continuous and $Y$ is discrete, the roles swap: $\Pr(X \in B,\, Y = y) = \int_B \mathbb{p}(X = x,\, Y = y)\,dx$.

> **NOTE:**
>
> **Corollary 2 (Marginal PMF from a joint density-mass function)** If $X$ and $Y$ have joint density-mass function $\mathbb{p}(X = x,\, Y = y)$, then for every $x$:
>
> $$\mathbb{P}(X = x) = \int_{-\infty}^{\infty} \mathbb{p}(X = x,\, Y = y)\,dy$$

> **NOTE:**
>
> *Proof*. Every outcome has $Y(\omega) \in \mathbb{R}$, so ${\mathopen{}\left\{Y \in \mathbb{R}\right\}\mathclose{}} = \Omega$, and:
>
> $$\begin{aligned}
> \mathbb{P}(X = x)
> &= \Pr({\mathopen{}\left\{X = x\right\}\mathclose{}} \cap \Omega)
> && \text{(} {\mathopen{}\left\{X = x\right\}\mathclose{}} \subseteq \Omega\text{)} \\
> &= \Pr(X = x,\, Y \in \mathbb{R})
> && \text{(} {\mathopen{}\left\{Y \in \mathbb{R}\right\}\mathclose{}} = \Omega\text{)} \\
> &= \int_{-\infty}^{\infty} \mathbb{p}(X = x,\, Y = y)\,dy
> && \text{(definition of a joint density-mass function, with } B = \mathbb{R}\text{)}
> \end{aligned}$$

> **NOTE:**
>
> **Example 33 (A coin flip and a waiting time)** Let $\mathbb{p}(X = 0,\, Y = y) = 1/2$ for $y \in [0, 1]$, $\mathbb{p}(X = 1,\, Y = y) = 1/4$ for $y \in [0, 2]$, and $0$ otherwise. Integrating over $y$ gives $\mathbb{P}(X = 0) = 1/2$ and $\mathbb{P}(X = 1) = 1/2$, which add to 1. For example, the probability that $X = 1$ and $Y \le 1$ is:
>
> $$\begin{aligned}
> \Pr(X = 1,\, Y \le 1)
> &= \int_0^1 \tfrac{1}{4}\,dy \\
> &= \tfrac{1}{4}
> \end{aligned}$$

### 2.0.1 Joint distributions and marginalization

For a discrete random variable $X$ taking values in $\mathbb{X}$, a **probability mass function** (PMF) $\mathbb{P}(x) : \mathbb{X} \to [0, 1]$ gives the probability that $X$ takes the value $x$:

$$\sum_{x \in \mathbb{X}} \mathbb{P}(x) = 1$$

The **support** of the distribution is the subset of values where the probability is strictly positive: $\{x \in \mathbb{X} : \mathbb{P}(x) > 0\}$. When $\mathbb{X}$ is finite, $\mathbb{P}(x)$ can be written as a probability vector.

For two discrete variables $X \in \mathbb{X}$ and $Y \in \mathbb{Y}$, their **joint probability distribution** $\mathbb{P}(x, y) : \mathbb{X} \times \mathbb{Y} \to [0, 1]$ satisfies:

$$\sum_{x \in \mathbb{X}} \sum_{y \in \mathbb{Y}} \mathbb{P}(x, y) = 1$$

For two variables, the joint probabilities can be laid out in a matrix or table. Summing across a row or column collapses that variable away, a process called **marginalization**:

$$\mathbb{P}(x) = \sum_{y \in \mathbb{Y}} \mathbb{P}(x, y), \qquad \mathbb{P}(y) = \sum_{x \in \mathbb{X}} \mathbb{P}(x, y)$$

The resulting distributions $\mathbb{P}(x)$ and $\mathbb{P}(y)$ are the **marginal distributions** of $X$ and $Y$.

> **NOTE:**
>
> **Example 34 (Joint probabilities and marginalization)** Consider an example adapted from Brian Hutchinson’s notes [\[16\]](#ref-hutchinson2024data471). Let $m \in \{0, 1\}$ indicate whether a meteorite hits your house on a given day ($m = 1$), and let $d \in \{0, 1\}$ indicate whether you have a good day ($d = 1$). In this distribution, 9 out of 10 days are good days ($\mathbb{P}(d=1) = 0.9$), and the probability of a meteorite strike is 1 in a million ($\mathbb{P}(m=1) = 10^{-6}$):
>
> > **NOTE:**
> >
> > |  | $d=0$ (bad day) | $d=1$ (good day) | Marginal $\mathbb{P}(m)$ |
> > |:---|---:|---:|---:|
> > | $m=0$ (no meteorite) | $0.09999902$ | $0.89999998$ | $0.999999$ |
> > | $m=1$ (meteorite hit) | $0.00000098$ | $0.00000002$ | $0.000001$ |
> > | **Marginal** $\mathbb{P}(d)$ | $0.10000000$ | $0.90000000$ | $1.000000$ |
> >
> > Table 1: Joint distribution of a meteorite strike ($m$) and day quality ($d$), with marginals.
>
> Summing each row yields the marginal distribution of $m$; summing each column yields the marginal distribution of $d$. Conditioning inverts the perspective:
>
> $$\begin{aligned}
> \mathbb{P}(d=0 \mid m=1)
> &= \frac{\mathbb{P}(m=1, d=0)}{\mathbb{P}(m=1)} \\
> &= \frac{0.00000098}{0.000001} \\
> &= 0.98
> \end{aligned}$$
>
> Given that a meteorite struck your house, you have a 98% chance of having a bad day. In reverse:
>
> $$\begin{aligned}
> \mathbb{P}(m=1 \mid d=0)
> &= \frac{\mathbb{P}(m=1, d=0)}{\mathbb{P}(d=0)} \\
> &= \frac{0.00000098}{0.1} \\
> &= 0.0000098
> \end{aligned}$$
>
> Given that you are having a bad day, the probability of a meteorite hit is roughly 1 in 100,000. Bad days are common ($\mathbb{P}(d=0) = 0.1$), so having one is very weak evidence that an astronomical rarity occurred.

### 2.0.2 Continuous distributions and densities

When a random variable $X$ takes values in a continuous space $\mathcal{R}(X) \subseteq \mathbb{R}$, its behavior is described by a **probability density function** (PDF) $\mathbb{p}(x) : \mathcal{R}(X) \to \mathbb{R}_+$ satisfying:

$$\int_{\mathcal{R}(X)} \mathbb{p}(x)\,\mathrm{d}x = 1$$

Probabilities are assigned to subsets $A \subseteq \mathcal{R}(X)$ by integrating the density over that set:

$$\Pr(X \in A) = \int_{A} \mathbb{p}(x)\,\mathrm{d}x$$

> **NOTE:**
>
> **Theorem 18 (Points have zero probability in continuous distributions)** For any continuous random variable and any specific value $a \in \mathbb{R}$:
>
> $$\Pr(X = a) = 0$$

Why? As Brian Hutchinson notes [\[16\]](#ref-hutchinson2024data471), what is the probability that someone’s height is *exactly* $6.0000000000\dots$ feet? Zero. A single real point has width zero, so the integral over a single point is zero.

Non-zero probabilities attach to intervals or regions of non-zero width:

$$\Pr(6 - \varepsilon\le X \le 6 + \varepsilon) = \int_{6-\varepsilon}^{6+\varepsilon} \mathbb{p}(x)\,\mathrm{d}x > 0 \qquad (\text{for } \varepsilon> 0)$$

Every rule developed for discrete variables carries over to continuous variables by replacing sums $\sum_{x \in \mathcal{R}(X)}$ with integrals $\int_{\mathcal{R}(X)} \mathrm{d}x$. For example, marginalizing out $X$ from a joint density $\mathbb{p}(x, y)$ to find the marginal density $\mathbb{p}(y)$ becomes:

$$\mathbb{p}(y) = \int_{\mathcal{R}(X)} \mathbb{p}(x, y)\,\mathrm{d}x$$

> **NOTE:**
>
> **Definition 25 (Kernel of a density)** A **kernel** of a [density](#def-pdf) $f$ is a [function](https://morrison-lab.github.io/mcs/chapters/functions.html#def-function) $g \ge 0$ such that $f(x) = c\, g(x)$ for every $x$, for some constant $c > 0$ that does not depend on $x$.

> **NOTE:**
>
> **Definition 26 (Normalizing constant of a density)** Let $g$ be a [kernel of a density](#def-kernel) $f$. The **normalizing constant** of $g$ is the constant $c > 0$ with
>
> $$f(x) = c\, g(x) \quad \text{for every } x.$$

> **NOTE:**
>
> **Theorem 19 (The normalizing constant makes the density integrate to 1)** If $g$ is a [kernel of a density](#def-kernel) $f$, its [normalizing constant](#def-normalizing-constant) is
>
> $$c = \frac{1}{\int_{-\infty}^{\infty} g(x)\,dx}.$$

> **NOTE:**
>
> *Proof*. A [density](#def-pdf) integrates to 1 over the whole line, so
>
> $$\begin{aligned}
> 1
> &= \int_{-\infty}^{\infty} f(x)\,dx
> && \text{(a density integrates to 1)} \\
> &= \int_{-\infty}^{\infty} c\, g(x)\,dx
> && \text{(@def-normalizing-constant)} \\
> &= c \int_{-\infty}^{\infty} g(x)\,dx.
> && \text{(constant factor out of the integral)}
> \end{aligned}$$
>
> Dividing by $\int g(x)\,dx$ gives the formula.

> **NOTE:**
>
> **Definition 27 (Mode of a density or mass function)** Let $X$ be a [random variable](#def-random-variable) with [density](#def-pdf) or [mass function](#def-pmf) $f$. The **modes** of $f$ are the elements of the [argmax](https://morrison-lab.github.io/mds/algebra-basics.html#def-argmax) of $f$ over the [range](#def-range) of $X$:
>
> $${\operatorname{mode}\mathopen{}\left(f\right)\mathclose{}} = \arg \max_{x \in \mathcal{R}(X)} f(x).$$
>
> A **mode** of $f$ is an element of ${\operatorname{mode}\mathopen{}\left(f\right)\mathclose{}}$.

> **NOTE:**
>
> *Remark 4* (A mode belongs to a density, not to a random variable). A [mode](#def-mode) is a property of a [density](#def-pdf) or [mass function](#def-pmf), so “the mode of $X$” is shorthand for the mode of a chosen density of $X$.
>
> Two [densities](#def-pdf) of the same [random variable](#def-random-variable) can differ on a [set](https://morrison-lab.github.io/mcs/chapters/sets.html#def-set) of [probability](probability-basics.llms.md#def-probability) zero, and then they can have different [modes](#def-mode). A change of variables also moves the mode, because the density of a transformed variable includes a Jacobian factor.
>
> The [expectation](expectation.llms.md#def-expectation) of $X$ is different: it depends only on the [distribution](#def-cdf) of $X$, so every density of $X$ gives the same value.

> **NOTE:**
>
> **Theorem 20 (A density and its kernel have the same modes)** If $g$ is a [kernel of the density](#def-kernel) $f$ of a [random variable](#def-random-variable) $X$, then the [modes](#def-mode) of $f$ are the elements of the [argmax](https://morrison-lab.github.io/mds/algebra-basics.html#def-argmax) of $g$ over the [range](#def-range) of $X$:
>
> $${\operatorname{mode}\mathopen{}\left(f\right)\mathclose{}} = \arg \max_{x \in \mathcal{R}(X)} g(x).$$

> **NOTE:**
>
> *Proof*. Write $f(x) = c\, g(x)$ with $c > 0$ ([Definition 25](#def-kernel)). By [the theorem that a positive multiple has the same argmax](https://morrison-lab.github.io/mds/algebra-basics.html#thm-argmax-positive-multiple), $\arg \max_{x \in \mathcal{R}(X)} f(x) = \arg \max_{x \in \mathcal{R}(X)} g(x)$. The left side is ${\operatorname{mode}\mathopen{}\left(f\right)\mathclose{}}$ by [Definition 27](#def-mode).

> **NOTE:**
>
> **Example 35 (The kernel, normalizing constant, and mode of an exponential density)** The [exponential density](#def-exponential) with rate ${\lambda}$ is $f(t) = {\lambda}\text{e}^{-{\lambda}t}$ for $t \ge 0$, and $f(t) = 0$ for $t < 0$. Its [kernel](#def-kernel) is $g(t) = \text{e}^{-{\lambda}t}$ for $t \ge 0$, and $g(t) = 0$ for $t < 0$, and the [normalizing constant](#def-normalizing-constant) is
>
> $$\begin{aligned}
> c
> &= \frac{1}{\int_0^{\infty} \text{e}^{-{\lambda}t}\,dt}
> && \text{(@thm-normalizing-constant-formula)} \\
> &= \frac{1}{\mathopen{}\left[-\text{e}^{-{\lambda}t}/{\lambda}\right]\mathclose{}_0^{\infty}}
> && \text{(antiderivative of } \text{e}^{-{\lambda}t} \text{)} \\
> &= \frac{1}{1/{\lambda}}
> && \text{(evaluate at } \infty \text{ and } 0 \text{)} \\
> &= {\lambda}.
> && \text{(simplify)}
> \end{aligned}$$
>
> The kernel is largest at $t = 0$, so by [Theorem 20](#thm-kernel-same-mode) the [mode](#def-mode) of $f$ is $0$.

> **TIP:**
>
> Hutchinson’s [Probability Refresher](https://facultyweb.cs.wwu.edu/~hutchib2/video_lectures/data371/#probability_refresher) (27 min) covers probability mass functions and probability density functions [\[17\]](#ref-hutchinson_wwu_ml_videos). The login for the video site is posted [on Canvas](https://wwu.instructure.com/courses/1906010/modules#module_3922392).

> **NOTE:**
>
> 5MinuteAI explains [discrete random variables](https://www.youtube.com/watch?v=STcqHZyPRI8) and [continuous random variables](https://www.youtube.com/watch?v=xP6uYaU-E0Y) in five minutes each, following the University of Washington’s CSE 312 [\[18\]](#ref-fiveminuteai_probstat).

# 3 Conditional distributions

> **NOTE:**
>
> **Definition 28 (Conditional probability mass function)** Let $X$ and $Y$ be [jointly distributed](random-variables.llms.md#def-jointly-distributed) discrete random variables. The **conditional probability mass function** of $Y$ given $X = x$ (for values of $x$ with $\mathbb{P}(X = x) > 0$) is:
>
> $$\mathbb{P}(Y = y \mid X = x) \stackrel{\text{def}}{=}\frac{\mathbb{P}(X = x,\, Y = y)}{\mathbb{P}(X = x)}$$

> **NOTE:**
>
> **Example 36 (Conditional PMF from a vaccine trial)** The `vaccine` dataset in the `dobson` package (Dobson and Barnett [\[19\]](#ref-dobson4e), Table 9.6) records the responses in a flu vaccine trial: $X$ is treatment group (placebo or vaccine) and $Y$ is the level of response to treatment (small, moderate, or large).
>
> Show code
>
> ``` downlit
> response_levels <- c("small", "moderate", "large")
> vaccine_tab <-
>   dobson::vaccine |>
>   dplyr::mutate(response = factor(response, levels = response_levels)) |>
>   xtabs(frequency ~ treatment + response, data = _)
> vaccine_tab |>
>   as.data.frame.matrix() |>
>   pander::pander()
> ```
>
> |             | small | moderate | large |
> |:-----------:|:-----:|:--------:|:-----:|
> | **placebo** |  25   |    8     |   5   |
> | **vaccine** |   6   |    18    |  11   |
>
> Show code
>
> ``` downlit
> n_vaccine <- sum(vaccine_tab)
> n_placebo <- vaccine_tab["placebo", ] # nolint: base_subset_linter. A matrix.
> ```
>
> Choose one of the $n = 73$ trial participants at random (a [random choice](probability-basics.llms.md#def-random-choice)), and let $(X, Y)$ be that participant’s treatment and response. The [joint PMF](random-variables.llms.md#def-joint-pmf) of $(X, Y)$ is then the table of frequencies divided by the total $n$ trial participants. By the [marginal PMF theorem](random-variables.llms.md#thm-marginal-pmf), the [marginal](random-variables.llms.md#def-marginal) probability $\mathbb{P}(X = \text{placebo})$ is:
>
> $$\begin{aligned}
> \mathbb{P}(X = \text{placebo})
> &= \mathbb{P}(X = \text{placebo},\, Y = \text{small})
> + \mathbb{P}(X = \text{placebo},\, Y = \text{moderate})
> + \mathbb{P}(X = \text{placebo},\, Y = \text{large})
> && \text{(marginal PMF from the joint PMF)}
> \\&= \tfrac{25}{73}
> + \tfrac{8}{73}
> + \tfrac{5}{73}
> && \text{(read the table)}
> \\&= \tfrac{38}{73}
> && \text{(add)}
> \end{aligned}$$
>
> By [Definition 28](#def-cond-pmf), the conditional PMF of $Y$ given $X = \text{placebo}$ is:
>
> $$\begin{aligned}
> \mathbb{P}(Y = \text{small} \mid X = \text{placebo})
> &= \frac{\mathbb{P}(X = \text{placebo},\, Y = \text{small})}{\mathbb{P}(X = \text{placebo})}
> && \text{(definition of conditional PMF)}
> \\&= \frac{25/73}{38/73}
> && \text{(substitute)}
> \\&= \frac{25}{38}
> && \text{(cancel } 73 \text{)}
> \end{aligned}$$
>
> [Figure 3](#fig-cond-pmf-vaccine) shows this conditional PMF next to the one for the vaccine group.
>
> > **NOTE:**
> >
> > Show code
> >
> > ``` downlit
> > cond_pmf_table <- prop.table(vaccine_tab, margin = 1)
> > cond_pmf <-
> >   cond_pmf_table |>
> >   as.data.frame() |>
> >   dplyr::rename(
> >     `response level y` = response,
> >     `Conditional probability, P(Y = y | treatment)` = Freq
> >   )
> >
> > cond_pmf |>
> >   ggplot2::ggplot() +
> >   ggplot2::aes(
> >     x = `response level y`,
> >     y = `Conditional probability, P(Y = y | treatment)`
> >   ) +
> >   ggplot2::geom_col() +
> >   ggplot2::facet_wrap(~treatment, labeller = ggplot2::label_both)
> > ```
> >
> > [![Two bar charts of response level. Small responses are most common under placebo, and moderate responses are most common under the vaccine.](random-variables_files/figure-html/cond-pmf-vaccine-plot-1.png)](random-variables_files/figure-html/cond-pmf-vaccine-plot-1.png "Figure 3: Conditional PMF of response level given treatment group")
> >
> > Figure 3: [Conditional PMF](random-variables.llms.md#def-cond-pmf) of response level given treatment group

> **NOTE:**
>
> **Definition 29 (Conditional probability density function)** Let $X$ and $Y$ be jointly distributed continuous random variables with [joint density](random-variables.llms.md#def-joint-pdf) $\mathbb{p}(X = x,\, Y = y)$ and [marginal density](random-variables.llms.md#thm-marginal-density) $\mathbb{p}(X = x)$. The **conditional probability density function** of $Y$ given $X = x$ (for values of $x$ with $\mathbb{p}(X = x) > 0$) is:
>
> $$\mathbb{p}(Y = y \mid X = x) \stackrel{\text{def}}{=}\frac{\mathbb{p}(X = x,\, Y = y)}{\mathbb{p}(X = x)}$$

> **NOTE:**
>
> **Example 37 (Conditional PDF from a bivariate normal model of birthweight data)** The `birthweight` dataset in the `dobson` package (Dobson and Barnett [\[19\]](#ref-dobson4e), Table 2.3) records gestational age (weeks) and birthweight (grams) for 12 boys and 12 girls. Let $X$ be gestational age and $Y$ be birthweight, pooling both sexes into $n = 24$ observations.
>
> Show code
>
> ``` downlit
> birthweight <- dobson::birthweight
> ga <- c(
>   birthweight[["boys gestational age"]],
>   birthweight[["girls gestational age"]]
> )
> wt <- c(birthweight[["boys weight"]], birthweight[["girls weight"]])
> mu_x <- mean(ga)
> sigma_x <- sd(ga)
> mu_y <- mean(wt)
> sigma_y <- sd(wt)
> rho <- cor(ga, wt)
> beta <- cov(ga, wt) / var(ga)
> intercept <- mu_y - beta * mu_x
> x0 <- 40
> marg_dens_x0 <- dnorm(x0, mean = mu_x, sd = sigma_x)
> cond_mean <- intercept + beta * x0
> cond_sd <- sigma_y * sqrt(1 - rho^2)
> parameter_names <- c("mu_x", "sigma_x", "mu_y", "sigma_y", "rho")
> parameter_values <- c(mu_x, sigma_x, mu_y, sigma_y, rho)
> parameter_values |>
>   round(4) |>
>   tibble::tibble(parameter = parameter_names, value = _) |>
>   pander::pander()
> ```
>
> | parameter | value  |
> |:---------:|:------:|
> |   mu_x    | 38.54  |
> |  sigma_x  | 1.817  |
> |   mu_y    |  2968  |
> |  sigma_y  | 282.1  |
> |    rho    | 0.7443 |
>
> Modeling $(X, Y)$ as bivariate normal with parameters set equal to these values computed from the data (they stand in for the parameters here): $\mu_X$ and $\mu_Y$ are the means of $X$ and $Y$, $\sigma^2_X$ and $\sigma^2_Y$ their [variances](variance-covariance.llms.md#def-variance), and $\rho$ their [correlation](variance-covariance.llms.md#def-correlation) (the next page defines the last two). The joint density is (a standard result; e.g. Casella and Berger [\[9\]](#ref-CaseBerg01)):
>
> $$\mathbb{p}(X=x,\,Y=y) = \frac{1}{2\pi\sigma_X\sigma_Y\sqrt{1-\rho^2}}
> \text{e}^{-\frac{1}{2(1-\rho^2)}
> \mathopen{}\left[\frac{(x-\mu_X)^2}{\sigma^2_X}
> - \frac{2\rho(x-\mu_X)(y-\mu_Y)}{\sigma_X\sigma_Y}
> + \frac{(y-\mu_Y)^2}{\sigma^2_Y}\right]\mathclose{}}$$
>
> A further standard fact about the bivariate normal (Casella and Berger [\[9\]](#ref-CaseBerg01)) is that the marginal distribution of $X$ is [normal](random-variables.llms.md#def-normal), $X \sim {\operatorname{N}\mathopen{}\left(\mu_X, \sigma^2_X\right)\mathclose{}}$. At $x = 40$ weeks (a full-term pregnancy), $\mu_X = 38.5417$ and $\sigma_X = 1.8173$, so:
>
> $$\begin{aligned}
> \mathbb{p}(X=40) &= \frac{1}{\sigma_X\sqrt{2\pi}}
>   \text{e}^{-\frac{(40-\mu_X)^2}{2\sigma^2_X}}
> && \text{(normal density at } x = 40 \text{)}
> \\&= \frac{1}{1.8173\sqrt{2\pi}}
>   \text{e}^{-\frac{(40-38.5417)^2}{2(1.8173)^2}}
> && \text{(substitute } \mu_X \text{ and } \sigma_X \text{)}
> \\&\approx 0.1591
> && \text{(evaluate)}
> \end{aligned}$$
>
> By [Definition 29](#def-cond-pdf), dividing the joint density by this marginal density and simplifying the exponent (completing the square in $y$; Casella and Berger [\[9\]](#ref-CaseBerg01)) gives the conditional PDF of $Y$ given $X = 40$, which is itself normal with mean shifted along the regression line and variance reduced by a factor of $1-\rho^2$:
>
> $$\begin{aligned}
> \mathbb{p}(Y=y \mid X=40) &= \frac{\mathbb{p}(X=40,\,Y=y)}{\mathbb{p}(X=40)}
> && \text{(definition of the conditional PDF)}
> \\&= \frac{1}{\sigma_Y\sqrt{2\pi(1-\rho^2)}}
>   \text{e}^{-\frac{1}{2(1-\rho^2)}\mathopen{}\left[\frac{(40-\mu_X)^2}{\sigma^2_X}
>   - \frac{2\rho(40-\mu_X)(y-\mu_Y)}{\sigma_X\sigma_Y}
>   + \frac{(y-\mu_Y)^2}{\sigma^2_Y}\right]\mathclose{} + \frac{(40-\mu_X)^2}{2\sigma^2_X}}
> && \text{(substitute both densities; combine prefactors and exponents)}
> \\&= \frac{1}{\sigma_Y\sqrt{2\pi(1-\rho^2)}}
>   \text{e}^{-\frac{\rho^2(40-\mu_X)^2}{2\sigma^2_X(1-\rho^2)}
>   + \frac{\rho(40-\mu_X)(y-\mu_Y)}{\sigma_X\sigma_Y(1-\rho^2)}
>   - \frac{(y-\mu_Y)^2}{2\sigma^2_Y(1-\rho^2)}}
> && \text{(combine the } (40-\mu_X)^2 \text{ terms: } 1 - \tfrac{1}{1-\rho^2} = \tfrac{-\rho^2}{1-\rho^2} \text{)}
> \\&= \frac{1}{\sigma_Y\sqrt{2\pi(1-\rho^2)}}
>   \text{e}^{-\frac{1}{2\sigma^2_Y(1-\rho^2)}
>   \mathopen{}\left[\rho^2\frac{\sigma^2_Y}{\sigma^2_X}(40-\mu_X)^2
>   - 2\rho\frac{\sigma_Y}{\sigma_X}(40-\mu_X)(y-\mu_Y)
>   + (y-\mu_Y)^2\right]\mathclose{}}
> && \text{(factor } -\tfrac{1}{2\sigma^2_Y(1-\rho^2)} \text{ out of the exponent)}
> \\&= \frac{1}{\sigma_Y\sqrt{2\pi(1-\rho^2)}}
>   \text{e}^{-\frac{\mathopen{}\left(y - \mathopen{}\left[\mu_Y + \rho\frac{\sigma_Y}{\sigma_X}(40-\mu_X)\right]\mathclose{}\right)\mathclose{}^2}{2\sigma_Y^2(1-\rho^2)}}
> && \text{(the bracket is a perfect square in } y \text{)}
> \end{aligned}$$
>
> Multiplying out each of the last two exponents reproduces the one before it.
>
> So $Y \mid X = 40 \sim {\operatorname{N}\mathopen{}\left(3136.15,\, 188.37^2\right)\mathclose{}}$: the conditional mean, 3136.15 g, is exactly the fitted regression line’s prediction at $x=40$ ($-1484.9846 + 115.5283 \times 40 = 3136.15$), matching `R`’s `lm(wt ~ ga)` fit directly:
>
> Show code
>
> ``` downlit
> pander::pander(coef(lm(wt ~ ga)))
> ```
>
> | (Intercept) |  ga   |
> |:-----------:|:-----:|
> |    -1485    | 115.5 |
>
> [Figure 4](#fig-cond-pdf-birthweight) draws this [conditional PDF](random-variables.llms.md#def-cond-pdf) on its side at $x = 40$, over the data.
>
> > **NOTE:**
> >
> > Show code
> >
> > ``` downlit
> > # the curve's height is rescaled to span 1.5 weeks, so that it can be seen
> > wt_min <- cond_mean - 4 * cond_sd
> > wt_max <- cond_mean + 4 * cond_sd
> > wt_grid <- seq(wt_min, wt_max, length.out = 200)
> > cond_density <- dnorm(wt_grid, mean = cond_mean, sd = cond_sd)
> > peak_density <- max(cond_density)
> > cond_curve <- tibble::tibble(
> >   `gestational age (weeks)` = x0 + 1.5 * cond_density / peak_density,
> >   `birthweight (g)` = wt_grid
> > )
> > observed <- tibble::tibble(
> >   `gestational age (weeks)` = ga,
> >   `birthweight (g)` = wt
> > )
> >
> > observed |>
> >   ggplot2::ggplot() +
> >   ggplot2::aes(x = `gestational age (weeks)`, y = `birthweight (g)`) +
> >   ggplot2::geom_point() +
> >   ggplot2::geom_abline(
> >     intercept = intercept, slope = beta, linetype = "dashed"
> >   ) +
> >   ggplot2::geom_vline(xintercept = x0, color = "grey60") +
> >   ggplot2::geom_path(data = cond_curve, color = "#0072B2", linewidth = 1)
> > ```
> >
> > [![Scatter plot of birthweight against gestational age with a rising line. A bell curve drawn sideways from the 40-week line reaches farthest at the height where the rising line crosses 40 weeks.](random-variables_files/figure-html/cond-pdf-birthweight-plot-1.png)](random-variables_files/figure-html/cond-pdf-birthweight-plot-1.png "Figure 4: Conditional PDF of birthweight at 40 weeks, over the data")
> >
> > Figure 4: [Conditional PDF](random-variables.llms.md#def-cond-pdf) of birthweight at 40 weeks, over the data

> **NOTE:**
>
> **Definition 30 (Conditional density with respect to a measure)**
>
> Let $X$ and $Y$ be [jointly distributed random variables](random-variables.llms.md#def-jointly-distributed), let $\mu$ and $\nu$ be $\sigma$-finite [measures](https://morrison-lab.github.io/mds/measures-measure-spaces.html#def-measure) on the [ranges](random-variables.llms.md#def-range) $\mathcal{R}(X)$ and $\mathcal{R}(Y)$, and let $\mathbb{p}(X = x,\, Y = y)$ be a [density](random-variables.llms.md#def-density-measure) of the [joint distribution](random-variables.llms.md#def-joint-distribution) of $X$ and $Y$ with respect to the [product measure](https://morrison-lab.github.io/mds/measures-product.html#def-product-measure) $\mu\otimes \nu$. Let $\mathbb{p}(X = x)$ [denote](https://morrison-lab.github.io/mcs/chapters/expressions-algorithms.html#def-denotes) the [integral](https://morrison-lab.github.io/mds/measures-integrals.html#def-integral) of $\mathbb{p}(X = x,\, Y = v)$ over $v$, $\int_{\mathcal{R}(Y)} \mathbb{p}(X = x,\, Y = v)\,d\nu(v)$. For each $x$ at which $\mathbb{p}(X = x)$ is positive and less than $\infty$, the **conditional density** of $Y$ given $X = x$ with respect to $\nu$ is the density of the joint distribution divided by $\mathbb{p}(X = x)$:
>
> $$\mathbb{p}(Y = y \mid X = x) \stackrel{\text{def}}{=}\frac{\mathbb{p}(X = x,\, Y = y)}{\mathbb{p}(X = x)} \tag{5}$$

> **NOTE:**
>
> **Example 38 (The waiting time, given the coin flip)**
>
> In the [coin flip and waiting time example](random-variables.llms.md#exm-joint-density-mass), $X$ is [discrete](random-variables.llms.md#def-discrete-rv) and $Y$ is [continuous](random-variables.llms.md#def-continuous-rv), so take [counting measure](https://morrison-lab.github.io/mds/measures-measure-spaces.html#def-counting-measure) for $\mu$ and [Lebesgue measure](https://morrison-lab.github.io/mds/measures-measure-spaces.html#def-lebesgue-measure) for $\nu$. The [joint density-mass function](random-variables.llms.md#def-joint-density-mass) is then a [density with respect to](random-variables.llms.md#def-density-measure) $\mu\otimes \nu$, and its [integral](https://morrison-lab.github.io/mds/measures-integrals.html#def-integral) over $y$ at $x = 1$ is:
>
> $$\begin{aligned}
> \mathbb{p}(X = 1)
> &= \int_{0}^{2} \tfrac{1}{4}\,dv
> && \text{(the joint density is } \tfrac{1}{4} \text{ on } [0, 2] \text{ and } 0 \text{ elsewhere)} \\
> &= \tfrac{1}{4} \cdot 2
> && \text{(integral of a constant over an interval)} \\
> &= \tfrac{1}{2}
> && \text{(multiply)}
> \end{aligned}
> \tag{6}$$
>
> So, by [Definition 30](#def-cond-density), the [conditional density](#def-cond-density) of $Y$ given $X = 1$ is:
>
> $$\begin{aligned}
> \mathbb{p}(Y = y \mid X = 1)
> &= \frac{1/4}{1/2}
> && \text{(divide the joint density by } \mathbb{p}(X = 1) \text{, for } y \in [0, 2] \text{)} \\
> &= \tfrac{1}{2}
> && \text{(divide)}
> \end{aligned}
> \tag{7}$$
>
> for $y \in [0, 2]$, and $0$ elsewhere: given $X = 1$, $Y$ is uniform on $[0, 2]$. The same steps at $x = 0$ give the [density](random-variables.llms.md#def-density-measure) $1$ on $[0, 1]$.

> **NOTE:**
>
> **Definition 31 (Conditional distribution)** Let $X$, $Y$, $\nu$ and $x$ be as in [Definition 30](#def-cond-density). The **conditional distribution** of $Y$ given $X = x$ is the [measure](https://morrison-lab.github.io/mds/measures-measure-spaces.html#def-measure) that gives each [measurable set](https://morrison-lab.github.io/mds/measures-measure-spaces.html#def-measurable-set) $A \subseteq \mathcal{R}(Y)$ the [integral](https://morrison-lab.github.io/mds/measures-integrals.html#def-integral) of the [conditional density](#def-cond-density) over $A$:
>
> $$\Pr(Y \in A \mid X = x) \stackrel{\text{def}}{=}\int_{A} \mathbb{p}(Y = y \mid X = x)\,d\nu(y) \tag{8}$$

> **NOTE:**
>
> **Example 39 (The chance of a short wait, given the coin flip)**
>
> In [Example 38](#exm-cond-density), given $X = 1$ the [conditional density](#def-cond-density) of $Y$ is $\tfrac{1}{2}$ on $[0, 2]$. So, by [Definition 31](#def-cond-distribution), the [probability](probability-basics.llms.md#def-probability) that $Y$ is at most $1$, given $X = 1$, is:
>
> $$\begin{aligned}
> \Pr(Y \in [0, 1] \mid X = 1)
> &= \int_{0}^{1} \tfrac{1}{2}\,dy
> && \text{(conditional distribution; the conditional density is } \tfrac{1}{2} \text{ on } [0, 1] \text{)} \\
> &= \tfrac{1}{2}
> && \text{(integral of a constant over an interval)}
> \end{aligned}
> \tag{9}$$

> **NOTE:**
>
> **Definition 32 (Integral against a conditional distribution)**
>
> Let $X$, $Y$, $\nu$ and $x$ be as in [Definition 30](#def-cond-density), and let $g$ be a [measurable function](https://morrison-lab.github.io/mds/measures-integrals.html#def-measurable-function) on $\mathcal{R}(Y)$. The **integral of** $g$ against the [conditional distribution](#def-cond-distribution) of $Y$ given $X = x$ is the [integral](https://morrison-lab.github.io/mds/measures-integrals.html#def-integral) of $g$ with respect to the [conditional distribution](#def-cond-distribution) of $Y$ given $X = x$, and is denoted by:
>
> $$\int_{\mathcal{R}(Y)} g(y) \, \Pr(Y \in dy \mid X = x) \tag{10}$$
>
> As in the [integral against a distribution](#def-distribution-integral), $dy$ stands for a small [set](https://morrison-lab.github.io/mcs/chapters/sets.html#def-set) around $y$, and $\Pr(Y \in dy \mid X = x)$ [denotes](https://morrison-lab.github.io/mcs/chapters/expressions-algorithms.html#def-denotes) the [probability](probability-basics.llms.md#def-probability) that $Y$ lands in that set, given $X = x$.

> **NOTE:**
>
> **Example 40 (Integrating an indicator against the conditional distribution of the waiting time)**
>
> In [Example 39](#exm-cond-distribution), given $X = 1$, the [probability](probability-basics.llms.md#def-probability) that $Y$ is in $[0, 1]$ is $\tfrac{1}{2}$. Let $g(y) = {\mathbb{1}\mathopen{}\left(y \in [0, 1]\right)\mathclose{}}$, the [indicator function](https://morrison-lab.github.io/mds/indicator-functions.html#def-indicator-function) of $[0, 1]$. As in [Example 8](#exm-distribution-integral), the [integral](#def-cond-distribution-integral) of an [indicator](https://morrison-lab.github.io/mds/indicator-functions.html#def-indicator-function) against the [conditional distribution](#def-cond-distribution) is the probability of its [set](https://morrison-lab.github.io/mcs/chapters/sets.html#def-set), here under the conditional distribution:
>
> $$\begin{aligned}
> \int_{\mathcal{R}(Y)} {\mathbb{1}\mathopen{}\left(y \in [0, 1]\right)\mathclose{}} \, \Pr(Y \in dy \mid X = 1)
> &= \Pr(Y \in [0, 1] \mid X = 1)
> && \text{(integral of an indicator against a measure)} \\
> &= \tfrac{1}{2}
> && \text{(the probability computed in the conditional distribution example)}
> \end{aligned}
> \tag{11}$$

> **NOTE:**
>
> **Theorem 21 (An integral against the conditional distribution is an integral against the conditional density)** Let $X$, $Y$, $\nu$ and $x$ be as in [Definition 30](#def-cond-density), and let $g$ be a [measurable function](https://morrison-lab.github.io/mds/measures-integrals.html#def-measurable-function) on $\mathcal{R}(Y)$. Then the [integral](https://morrison-lab.github.io/mds/measures-integrals.html#def-integral) of $g$ against the [conditional distribution](#def-cond-distribution) of $Y$ given $X = x$ is the integral of $g$ times the [conditional density](#def-cond-density), against $\nu$, and one integral [converges absolutely](https://morrison-lab.github.io/mds/measures-integrals.html#def-absolutely-integrable) exactly when the other does:
>
> $$\int_{\mathcal{R}(Y)} g(y) \, \Pr(Y \in dy \mid X = x)
> = \int_{\mathcal{R}(Y)} g(y) \, \mathbb{p}(Y = y \mid X = x) \, d\nu(y)
> \tag{12}$$

> **NOTE:**
>
> *Proof*. Let $A \subseteq \mathcal{R}(Y)$ be a [measurable set](https://morrison-lab.github.io/mds/measures-measure-spaces.html#def-measurable-set). The [integral](https://morrison-lab.github.io/mds/measures-integrals.html#def-integral) of its [indicator function](https://morrison-lab.github.io/mds/indicator-functions.html#def-indicator-function) against the [conditional distribution](#def-cond-distribution) is $\Pr(Y \in A \mid X = x)$, and so is its integral against $\mathbb{p}(Y = y \mid X = x) \, d\nu(y)$, by [Definition 31](#def-cond-distribution):
>
> $$\begin{aligned}
> \int_{\mathcal{R}(Y)} {\mathbb{1}\mathopen{}\left(y \in A\right)\mathclose{}} \, \Pr(Y \in dy \mid X = x)
> &= \Pr(Y \in A \mid X = x)
> && \text{(integral of an indicator against a measure)} \\
> &= \int_{\mathcal{R}(Y)} {\mathbb{1}\mathopen{}\left(y \in A\right)\mathclose{}} \, \mathbb{p}(Y = y \mid X = x) \, d\nu(y)
> && \text{(conditional distribution)}
> \end{aligned}
> \tag{13}$$
>
> Integrals are linear and pass to increasing [limits](https://morrison-lab.github.io/mds/algebra-polynomials.html#def-sequence-limit), so they agree for every non-negative [measurable function](https://morrison-lab.github.io/mds/measures-integrals.html#def-measurable-function), and in particular for $g^{+}$ and $g^{-}$, the [positive part](https://morrison-lab.github.io/mds/algebra-basics.html#def-positive-negative-parts) and [negative part](https://morrison-lab.github.io/mds/algebra-basics.html#def-negative-part) of $g$. Taking $\mathopen{}\left|g\right|\mathclose{} = g^{+} + g^{-}$ shows that one integral [converges absolutely](https://morrison-lab.github.io/mds/measures-integrals.html#def-absolutely-integrable) exactly when the other does, and taking $g = g^{+} - g^{-}$ gives [Equation 12](#eq-cond-distribution-integral). This proof follows the proof of [the density form of the expectation](expectation.llms.md#thm-expectation-density).

> **NOTE:**
>
> **Example 41 (Integrating the waiting time against its conditional distribution)**
>
> In [Example 38](#exm-cond-density), given $X = 1$ the [conditional density](#def-cond-density) of $Y$ is $\tfrac{1}{2}$ on $[0, 2]$ and $0$ elsewhere, with respect to [Lebesgue measure](https://morrison-lab.github.io/mds/measures-measure-spaces.html#def-lebesgue-measure). With $g(y) = y$, [Theorem 21](#thm-cond-distribution-integral) gives:
>
> $$\begin{aligned}
> \int_{\mathcal{R}(Y)} y \, \Pr(Y \in dy \mid X = 1)
> &= \int_{0}^{2} y \cdot\tfrac{1}{2} \, dy
> && \text{(integral against the conditional density; it is } 0 \text{ outside } [0, 2] \text{)} \\
> &= \tfrac{1}{2} \cdot\frac{2^2 - 0^2}{2}
> && \text{(antiderivative } y^2/2 \text{)} \\
> &= \tfrac{1}{2} \cdot 2
> && \text{(arithmetic)} \\
> &= 1
> && \text{(multiply)}
> \end{aligned}
> \tag{14}$$

# 4 Survival, hazard, and cumulative hazard functions

> **NOTE:**
>
> **Definition 33 (Survival function (survivor function))** The **survival function** (or **survivor function**) of a random variable $T$, denoted $\mathbb{S}(t)$, is the probability that $T$ exceeds $t$ [\[20\]](#ref-wikipedia_survival_function):
>
> $$\mathbb{S}(t) \stackrel{\text{def}}{=}\Pr(T > t)$$

> **NOTE:**
>
> *Remark*. The name comes from time-to-event analysis: if $T$ is the time at which a participant dies, then $\mathbb{S}(t)$ is the probability that the participant is still alive at time $t$. The definition itself applies to any random variable.

> **NOTE:**
>
> **Theorem 22 (Survival function and CDF)** For any random variable $T$ with [CDF](#def-cdf) $F(t)$:
>
> $$\mathbb{S}(t) = 1 - F(t)$$
>
> If $T$ is continuous with [density](#def-pdf) $f(t)$, then also:
>
> $$\mathbb{S}(t) = \int_{u=t}^{\infty} f(u)\,du$$

> **NOTE:**
>
> *Proof*. The event $\{T > t\}$ is the complement of the event $\{T \le t\}$, so the [complement rule](probability-basics.llms.md#cor-p-neg0) gives:
>
> $$\begin{aligned}
> \mathbb{S}(t)
> &\stackrel{\text{def}}{=}\Pr(T > t)
> && \text{(definition of the survival function)} \\
> &= 1 - \Pr(T \le t)
> && \text{(complement rule)} \\
> &= 1 - F(t)
> && \text{(definition of the CDF)}
> \end{aligned}$$
>
> For continuous $T$, the density integrates to 1 over the real line ([Theorem 12](#thm-density-sums-to-one)), and $F$ is the integral of the density up to $t$ ([Theorem 8](#thm-density-vs-CDF)), so:
>
> $$\begin{aligned}
> 1 - F(t)
> &= \int_{u=-\infty}^{\infty} f(u)\,du - \int_{u=-\infty}^{t} f(u)\,du
> && \text{(total integral is 1; } F \text{ is the integral of } f \text{)} \\
> &= \int_{u=t}^{\infty} f(u)\,du
> && \text{(split the first integral at } t \text{ and cancel)}
> \end{aligned}$$

> **NOTE:**
>
> **Example 42 (Survival function of an exponential distribution)** Let $T$ be exponential with rate ${\lambda}> 0$ ([Definition 16](#def-exponential)), so $T$ has density $f(t) = {\lambda}\text{e}^{-{\lambda}t}$ for $t \ge 0$. For $t \ge 0$, by [Theorem 22](#thm-survival-expressions-1):
>
> $$\begin{aligned}
> \mathbb{S}(t)
> &= \int_{u=t}^{\infty} {\lambda}\text{e}^{-{\lambda}u}\,du
> && \text{(integral form of the survival function)} \\
> &= \mathopen{}\left[-\text{e}^{-{\lambda}u}\right]\mathclose{}_{u=t}^{\infty}
> && \text{(antiderivative of } {\lambda}\text{e}^{-{\lambda}u} \text{)} \\
> &= 0 - \mathopen{}\left(-\text{e}^{-{\lambda}t}\right)\mathclose{}
> && \text{(evaluate at the bounds; } \text{e}^{-{\lambda}u} \to 0 \text{ as } u \to \infty \text{)} \\
> &= \text{e}^{-{\lambda}t}
> && \text{(simplify)}
> \end{aligned}$$
>
> For $t < 0$,
>
> $$\begin{aligned}
> \mathbb{S}(t) &= \Pr(T > t) \\
> &= 1,
> \end{aligned}$$
>
> since $T \ge 0$. With ${\lambda}= 0.5$, for example, $\mathbb{S}(2) = \text{e}^{-1} \approx 0.368$.

> **NOTE:**
>
> **Definition 34 (Hazard function (hazard rate, hazard rate function))** The **hazard function** (also called the **hazard rate** or **hazard rate function**) of a continuous random variable $T$ at a value $t$ with $\Pr(T \ge t) > 0$, typically denoted ${\lambda}(t)$ or $\mathbb{h}(t)$, is the limit of the [conditional probability](probability-basics.llms.md#def-conditional-prob) that $T$ falls in an interval starting at $t$, given $T \ge t$, divided by the width of that interval, as that width shrinks to 0 [\[21\]](#ref-wikipedia_failure_rate):
>
> $${\lambda}(t) \stackrel{\text{def}}{=}\lim_{\Delta\downarrow 0} \frac{\Pr(t \le T < t + \Delta\mid T \ge t)}{\Delta}$$

> **NOTE:**
>
> *Remark*. Sources differ on the symbol: $\mathbb{h}(t)$ appears in Dobson and Barnett [\[19\]](#ref-dobson4e), Vittinghoff et al. [\[22\]](#ref-vittinghoff2e), Klein and Moeschberger [\[23\]](#ref-klein2003survival), and Kleinbaum and Klein [\[24\]](#ref-kleinbaum2012survival), while $\lambda(t)$ appears in Rothman et al. [\[13\]](#ref-me4) and Kalbfleisch and Prentice [\[25\]](#ref-kalbfleisch2011statistical).
>
> If $T$ is the time at which an event occurs, then ${\lambda}(t)$ is a rate, not a probability: for a small interval width $\Delta> 0$, ${\lambda}(t) \cdot\Delta$ is approximately the probability that the event occurs in $[t, t + \Delta)$, given that it has not occurred before $t$. Many sources write the hazard as ${\lambda}(t) = \mathbb{p}(T = t \mid T \ge t)$, reading it as the density of $T$ at $t$, conditional on the event $T \ge t$; that notation abbreviates the limit in [Definition 34](#def-hazard). For a discrete $T$, the analogous quantity is the [discrete-time hazard](#def-discrete-hazard).
>
> The name “hazard” carries a connotation that the event is undesirable — death, relapse, equipment failure, and so on. When the event in question is neutral or desirable (recovery, conception, graduation, response to treatment), the same quantity ${\lambda}(t)$ is often called the **event incidence rate** instead. This terminology parallels the convention that conditional probabilities of undesirable events are called **risks**, while the same conditional probabilities for neutral or desirable events are simply called **probabilities**. The math is identical; only the name changes with the valence of the event.

> **NOTE:**
>
> **Example 43 (A hazard greater than 1)** A hazard can exceed 1, just as a density can ([Example 14](#exm-normal)). Let $T$ be [exponential](#def-exponential) with rate ${\lambda}= 2$, so $\mathbb{S}(t) = \text{e}^{-2t}$ for $t \ge 0$ ([Example 42](#exm-exp-survfn)). Since $T$ is continuous, $\Pr(T = s) = 0$ for every $s$, so
>
> $$\begin{aligned}
> \Pr(T \ge s) &= \Pr(T > s) \\
> &= \mathbb{S}(s).
> \end{aligned}$$
>
> For $t \ge 0$ and $\Delta> 0$, $\{T \ge t\}$ is the disjoint union of $\{t \le T < t + \Delta\}$ and $\{T \ge t + \Delta\}$, so:
>
> $$\begin{aligned}
> \Pr(t \le T < t + \Delta\mid T \ge t)
> &= \frac{\Pr(\{t \le T < t + \Delta\} \cap \{T \ge t\})}{\Pr(T \ge t)}
> && \text{(definition of conditional probability)} \\
> &= \frac{\Pr(t \le T < t + \Delta)}{\Pr(T \ge t)}
> && \text{(subset property)} \\
> &= \frac{\Pr(T \ge t) - \Pr(T \ge t + \Delta)}{\Pr(T \ge t)}
> && \text{(additivity)} \\
> &= \frac{\mathbb{S}(t) - \mathbb{S}(t + \Delta)}{\mathbb{S}(t)}
> && \text{(} \Pr(T \ge s) = \mathbb{S}(s) \text{)} \\
> &= \frac{\text{e}^{-2t} - \text{e}^{-2(t + \Delta)}}{\text{e}^{-2t}}
> && \text{(exponential survival function)} \\
> &= 1 - \text{e}^{-2\Delta}
> && \text{(divide by } \text{e}^{-2t} \text{)}
> \end{aligned}$$
>
> The [subset property](probability-basics.llms.md#thm-prob-subset) applies because $\{t \le T < t + \Delta\} \subseteq \{T \ge t\}$. Then:
>
> $$\begin{aligned}
> {\lambda}(t)
> &= \lim_{\Delta\downarrow 0} \frac{1 - \text{e}^{-2\Delta}}{\Delta}
> && \text{(definition of the hazard function)} \\
> &= \left.{\frac{\partial}{\partial \Delta} \mathopen{}\left(1 - \text{e}^{-2\Delta}\right)\mathclose{}}\right|_{\Delta= 0}
> && \text{(definition of the derivative; } 1 - \text{e}^{0} = 0 \text{)} \\
> &= 2\text{e}^{0}
> && \text{(chain rule)} \\
> &= 2
> && \text{(} \text{e}^{0} = 1 \text{)}
> \end{aligned}$$
>
> So ${\lambda}(t) = 2 > 1$ at every $t \ge 0$: a hazard is a rate, not a probability.

> **NOTE:**
>
> **Definition 35 (Discrete-time hazard)** The **discrete-time hazard** of a [discrete](#def-discrete-rv) random variable $T$ at a value $t$ with $\Pr(T \ge t) > 0$ is the [conditional probability](probability-basics.llms.md#def-conditional-prob) that $T$ equals $t$, given $T \ge t$:
>
> $$\Pr(T = t \mid T \ge t)$$

> **NOTE:**
>
> **Example 44 (Rolling until the first six)** Roll a fair die repeatedly, and let $T$ be the number of the roll that first shows a six. Then $T \ge t$ exactly when the first $t - 1$ rolls are not sixes, which has probability $(5/6)^{t-1}$, and $T = t$ when, in addition, roll $t$ is a six. So, for each $t = 1, 2, \ldots$:
>
> $$\begin{aligned}
> \Pr(T = t \mid T \ge t)
> &= \frac{\Pr(T = t,\, T \ge t)}{\Pr(T \ge t)}
> && \text{(definition of conditional probability)} \\
> &= \frac{\Pr(T = t)}{\Pr(T \ge t)}
> && \text{(} T = t \text{ implies } T \ge t \text{)} \\
> &= \frac{(5/6)^{t-1} \cdot(1/6)}{(5/6)^{t-1}}
> && \text{(rolls are independent)} \\
> &= \frac{1}{6}
> && \text{(cancel)}
> \end{aligned}$$
>
> The discrete-time hazard is the same at every roll: having gone without a six so far does not change the chance of a six on the next roll.

> **NOTE:**
>
> **Corollary 3 (A discrete-time hazard lies in** ${[0, 1]}$) The [discrete-time hazard](#def-discrete-hazard) of a discrete random variable $T$ at a value $t$ with $\Pr(T \ge t) > 0$ satisfies:
>
> $$0 \le \Pr(T = t \mid T \ge t) \le 1$$

> **NOTE:**
>
> *Proof*. $\{T \ge t\}$ is the disjoint union of $\{T = t\}$ and $\{T > t\}$, so, by additivity, $\Pr(T \ge t) = \Pr(T = t) + \Pr(T > t) \ge \Pr(T = t)$. Since $\{T = t\} \subseteq \{T \ge t\}$:
>
> $$\begin{aligned}
> \Pr(T = t \mid T \ge t)
> &= \frac{\Pr(\{T = t\} \cap \{T \ge t\})}{\Pr(T \ge t)}
> && \text{(definition of conditional probability)} \\
> &= \frac{\Pr(T = t)}{\Pr(T \ge t)}
> && \text{(subset property)}
> \end{aligned}$$
>
> The numerator is non-negative and at most the positive denominator, so the ratio lies in $[0, 1]$.

> **NOTE:**
>
> *Remark*. Unlike the continuous-time [hazard function](#def-hazard), which is a rate and can exceed 1 ([Example 43](#exm-hazard-exceeds-one)), the discrete-time hazard is a probability.

> **NOTE:**
>
> **Theorem 23 (A hazard is non-negative)** If ${\lambda}(t)$ is the [hazard function](#def-hazard) of a [continuous random variable](#def-continuous-rv) $T$ at a value $t$ with $\Pr(T \ge t) > 0$, then:
>
> $${\lambda}(t) \ge 0$$

> **NOTE:**
>
> *Proof*. For each $\Delta> 0$, the quantity that defines the hazard is non-negative:
>
> $$\begin{aligned}
> \frac{\Pr(t \le T < t + \Delta\mid T \ge t)}{\Delta}
> &\ge 0
> && \text{(a conditional probability is non-negative, and } \Delta> 0 \text{)}
> \end{aligned}$$
>
> A [limit](https://morrison-lab.github.io/mds/calculus-derivatives.html#def-limit) of non-negative values is non-negative, so ${\lambda}(t) \ge 0$.

> **NOTE:**
>
> *Remark 5* (The range of a hazard). A hazard can exceed $1$: [Example 43](#exm-hazard-exceeds-one) has ${\lambda}(t) = 2$. Together with [Theorem 23](#thm-hazard-nonnegative), the hazards of a [continuous random variable](#def-continuous-rv) take values in $[0, \infty)$. The [discrete-time hazard](#def-discrete-hazard) differs: it lies in $[0, 1]$ by [Corollary 3](#cor-discrete-hazard-unit-interval).

> **NOTE:**
>
> **Theorem 24 (Hazard equals density over survival)** If $T$ is a continuous random variable with [density](#def-pdf) $f(t)$ and [survival function](#def-surv-fn) $\mathbb{S}(t)$, then for every $t$ with $\mathbb{S}(t) > 0$ at which $f$ is continuous:
>
> $${\lambda}(t) = \frac{f(t)}{\mathbb{S}(t)}$$

> **NOTE:**
>
> *Proof*. The proof uses three facts. First, for $\Delta> 0$ the event $\{t \le T < t + \Delta\}$ is a subset of the event $\{T \ge t\}$, so intersecting them leaves $\{t \le T < t + \Delta\}$ (the [subset property](probability-basics.llms.md#thm-prob-subset)). Second, $\Pr(T = t) = 0$ for a continuous $T$, so
>
> $$\begin{aligned}
> \Pr(T \ge t) &= \Pr(T > t) \\
> &= \mathbb{S}(t),
> \end{aligned}$$
>
> which is positive. Third, because $f$ is continuous at $t$, [Theorem 11](#thm-density-limit) gives $f(t)$ as the limit of $\Pr(t \le T < t + \Delta) / \Delta$.
>
> $$\begin{aligned}
> {\lambda}(t)
> &\stackrel{\text{def}}{=}\lim_{\Delta\downarrow 0} \frac{\Pr(t \le T < t + \Delta\mid T \ge t)}{\Delta}
> && \text{(definition of the hazard function)} \\
> &= \lim_{\Delta\downarrow 0} \frac{1}{\Delta} \cdot\frac{\Pr(\{t \le T < t + \Delta\} \cap \{T \ge t\})}{\Pr(T \ge t)}
> && \text{(definition of conditional probability)} \\
> &= \lim_{\Delta\downarrow 0} \frac{1}{\Delta} \cdot\frac{\Pr(t \le T < t + \Delta)}{\Pr(T \ge t)}
> && \text{(subset property)} \\
> &= \frac{1}{\Pr(T \ge t)} \cdot\lim_{\Delta\downarrow 0} \frac{\Pr(t \le T < t + \Delta)}{\Delta}
> && \text{(} \Pr(T \ge t) \text{ does not depend on } \Delta\text{)} \\
> &= \frac{f(t)}{\Pr(T \ge t)}
> && \text{(density as a limit; } f \text{ is continuous at } t \text{)} \\
> &= \frac{f(t)}{\mathbb{S}(t)}
> && \text{(} \Pr(T = t) = 0 \text{ for continuous } T \text{)}
> \end{aligned}$$

> **NOTE:**
>
> **Example 45 (Hazard function of an exponential distribution)** Continuing [Example 42](#exm-exp-survfn), for $t > 0$, where $f$ is continuous:
>
> $$\begin{aligned}
> {\lambda}(t)
> &= \frac{f(t)}{\mathbb{S}(t)}
> && \text{(hazard equals density over survival)} \\
> &= \frac{{\lambda}\text{e}^{-{\lambda}t}}{\text{e}^{-{\lambda}t}}
> && \text{(substitute the exponential density and survival function)} \\
> &= {\lambda}
> && \text{(cancel } \text{e}^{-{\lambda}t} \text{)}
> \end{aligned}$$
>
> At $t = 0$, where $f$ jumps from $0$ to ${\lambda}$, [Definition 34](#def-hazard) gives the same value directly: $\Pr(0 \le T < \Delta\mid T \ge 0) / \Delta= \mathopen{}\left(1 - \text{e}^{-{\lambda}\Delta}\right)\mathclose{} / \Delta\to {\lambda}$ as $\Delta\downarrow 0$. So the exponential distribution has a constant hazard for $t \ge 0$, equal to its rate parameter; for $t < 0$, $f(t) = 0$, so ${\lambda}(t) = 0$.

> **NOTE:**
>
> **Definition 36 (Cumulative hazard function)** The **cumulative hazard function** of a continuous random variable $T$, often denoted ${\Lambda}(t)$ or $\mathbb{H}(t)$, is the integral of its [hazard function](#def-hazard) up to $t$:
>
> $${\Lambda}(t) \stackrel{\text{def}}{=}\int_{u=-\infty}^{t} {\lambda}(u)\,du$$

> **NOTE:**
>
> **Example 46 (Cumulative hazard function of an exponential distribution)** Continuing [Example 45](#exm-exp-haz), the hazard is ${\lambda}(u) = {\lambda}$ for $u \ge 0$ and $0$ for $u < 0$, so for $t \ge 0$:
>
> $$\begin{aligned}
> {\Lambda}(t)
> &= \int_{u=-\infty}^{0} 0\,du + \int_{u=0}^{t} {\lambda}\,du
> && \text{(split the integral at } 0 \text{)} \\
> &= 0 + {\lambda}t
> && \text{(integrate each piece)} \\
> &= {\lambda}t
> && \text{(simplify)}
> \end{aligned}$$
>
> and ${\Lambda}(t) = 0$ for $t < 0$.

> **NOTE:**
>
> **Corollary 4 (Cumulative hazard of a non-negative random variable)** If $T$ is a continuous random variable with $T \ge 0$, such as a time to event, then ${\lambda}(u) = 0$ for every $u < 0$, and for every $t \ge 0$:
>
> $${\Lambda}(t) = \int_{u=0}^{t} {\lambda}(u)\,du$$

> **NOTE:**
>
> *Proof*. Let $u < 0$. Every outcome has $T(\omega) \ge 0 > u$, so $\{T \ge u\} = \Omega$, which has probability $1 > 0$, and ${\lambda}(u)$ is defined. For $0 < \Delta\le -u$, the event $\{u \le T < u + \Delta\}$ is empty, because $u + \Delta\le 0$, so:
>
> $$\begin{aligned}
> {\lambda}(u)
> &= \lim_{\Delta\downarrow 0} \frac{\Pr(u \le T < u + \Delta\mid T \ge u)}{\Delta}
> && \text{(definition of the hazard function)} \\
> &= \lim_{\Delta\downarrow 0} \frac{\Pr(\{u \le T < u + \Delta\} \cap \{T \ge u\})}{\Delta\cdot\Pr(T \ge u)}
> && \text{(definition of conditional probability)} \\
> &= \lim_{\Delta\downarrow 0} \frac{\Pr(\emptyset \cap \Omega)}{\Delta\cdot\Pr(\Omega)}
> && \text{(the two events found above)} \\
> &= \lim_{\Delta\downarrow 0} \frac{0}{\Delta\cdot 1}
> && \text{(} \emptyset \cap \Omega= \emptyset \text{; } \Pr(\emptyset) = 0 \text{; } \Pr(\Omega) = 1 \text{)} \\
> &= 0
> && \text{(simplify)}
> \end{aligned}$$
>
> Then, for $t \ge 0$:
>
> $$\begin{aligned}
> {\Lambda}(t)
> &= \int_{u=-\infty}^{t} {\lambda}(u)\,du
> && \text{(definition of the cumulative hazard)} \\
> &= \int_{u=-\infty}^{0} {\lambda}(u)\,du + \int_{u=0}^{t} {\lambda}(u)\,du
> && \text{(split the integral at } 0 \text{)} \\
> &= \int_{u=-\infty}^{0} 0\,du + \int_{u=0}^{t} {\lambda}(u)\,du
> && \text{(} {\lambda}(u) = 0 \text{ for } u < 0 \text{)} \\
> &= \int_{u=0}^{t} {\lambda}(u)\,du
> && \text{(integrate)}
> \end{aligned}$$

> **NOTE:**
>
> *Remark*. The form in [Corollary 4](#cor-cuhaz-nonneg), with lower limit $0$, is the form most survival-analysis texts use.

> **NOTE:**
>
> **Corollary 5 (Survival function from the cumulative hazard)** If $T$ is a continuous random variable whose density $f$ is continuous at all but finitely many points, then for every $t$ with $\mathbb{S}(t) > 0$:
>
> $${\Lambda}(t) = -{\operatorname{log}\mathopen{}\left\{\mathbb{S}(t)\right\}\mathclose{}}$$
>
> and therefore:
>
> $$\mathbb{S}(t) = {\operatorname{exp}\mathopen{}\left\{-{\Lambda}(t)\right\}\mathclose{}} \tag{15}$$

> **NOTE:**
>
> *Proof*. Since $\mathbb{S}(t) = 1 - F(t)$ ([Theorem 22](#thm-survival-expressions-1)) and $F$ has derivative $f$ wherever $f$ is continuous ([Theorem 9](#thm-cdf-derivative-is-density)), $\mathbb{S}$ has derivative $-f$ at those points. At each such $u$ with $\mathbb{S}(u) > 0$:
>
> $$\begin{aligned}
> \frac{d}{du}\mathopen{}\left(-{\operatorname{log}\mathopen{}\left\{\mathbb{S}(u)\right\}\mathclose{}}\right)\mathclose{}
> &= -\frac{1}{\mathbb{S}(u)} \cdot\frac{d}{du}\mathbb{S}(u)
> && \text{(chain rule)} \\
> &= -\frac{1}{\mathbb{S}(u)} \cdot\mathopen{}\left(-f(u)\right)\mathclose{}
> && \text{(} \mathbb{S}' = -f \text{)} \\
> &= \frac{f(u)}{\mathbb{S}(u)}
> && \text{(simplify)} \\
> &= {\lambda}(u)
> && \text{(hazard equals density over survival)}
> \end{aligned}$$
>
> The function $-{\operatorname{log}\mathopen{}\left\{\mathbb{S}(u)\right\}\mathclose{}}$ is continuous, because $\mathbb{S}$ is continuous for a continuous $T$, and it has derivative ${\lambda}(u)$ at all but finitely many points, so it is an antiderivative of ${\lambda}$ for the fundamental theorem of calculus. As $u \to -\infty$, $\mathbb{S}(u) \to 1$, so $-{\operatorname{log}\mathopen{}\left\{\mathbb{S}(u)\right\}\mathclose{}} \to 0$. Therefore:
>
> $$\begin{aligned}
> {\Lambda}(t)
> &\stackrel{\text{def}}{=}\int_{u=-\infty}^{t} {\lambda}(u)\,du
> && \text{(definition of the cumulative hazard)} \\
> &= \mathopen{}\left[-{\operatorname{log}\mathopen{}\left\{\mathbb{S}(u)\right\}\mathclose{}}\right]\mathclose{}_{u=-\infty}^{t}
> && \text{(} -\log \mathbb{S}\text{ is an antiderivative of } {\lambda}\text{)} \\
> &= -{\operatorname{log}\mathopen{}\left\{\mathbb{S}(t)\right\}\mathclose{}} - 0
> && \text{(evaluate at the bounds)} \\
> &= -{\operatorname{log}\mathopen{}\left\{\mathbb{S}(t)\right\}\mathclose{}}
> && \text{(simplify)}
> \end{aligned}$$
>
> Exponentiating both sides of $-{\Lambda}(t) = {\operatorname{log}\mathopen{}\left\{\mathbb{S}(t)\right\}\mathclose{}}$ gives [Equation 15](#eq-surv-int-haz).

> **NOTE:**
>
> **Example 47 (Recovering the exponential survival function from its cumulative hazard)** Continuing [Example 46](#exm-exp-cumhaz), for $t \ge 0$:
>
> $$\begin{aligned}
> \mathbb{S}(t)
> &= {\operatorname{exp}\mathopen{}\left\{-{\Lambda}(t)\right\}\mathclose{}}
> && \text{(survival function from the cumulative hazard)} \\
> &= {\operatorname{exp}\mathopen{}\left\{-{\lambda}t\right\}\mathclose{}}
> && \text{(substitute } {\Lambda}(t) = {\lambda}t \text{)}
> \end{aligned}$$
>
> which matches the survival function computed directly in [Example 42](#exm-exp-survfn).

> **NOTE:**
>
> | Name | Symbols | Definition |
> |:---|----|----|
> | [Probability density function (PDF)](#def-pdf) | $f(t), \mathbb{p}(t)$ | $f \ge 0$ with $\int_a^b f(u)\,du = \Pr(a \le T \le b)$ |
> | [Cumulative distribution function (CDF)](#def-cdf) | $F(t)$ | $\Pr(T\leq t)$ |
> | [Survival function](#def-surv-fn) | $\mathbb{S}(t), \bar{F}(t)$ | $\Pr(T > t)$ |
> | [Hazard function](#def-hazard) | ${\lambda}(t), \mathbb{h}(t)$ | $\lim_{\Delta\downarrow 0} \Pr(t \le T < t + \Delta\mid T \ge t) / \Delta$ |
> | [Cumulative hazard function](#def-cuhaz) | ${\Lambda}(t), \mathbb{H}(t)$ | $\int_{u=-\infty}^t {\lambda}(u)\,du$ |
> | Log-hazard function | $\eta(t)$ | ${\operatorname{log}\mathopen{}\left\{{\lambda}(t)\right\}\mathclose{}}$ |
>
> Table 2: Probability distribution functions of a continuous random variable $T$

> **NOTE:**
>
> *Remark*. For a continuous random variable $T \ge 0$ whose density is continuous at all but finitely many points, the following results connect the functions in [Table 2](#tbl-prob-dist-fns):
>
> - [Theorem 22](#thm-survival-expressions-1)
> - [Theorem 24](#thm-hazard-dens-surv)
> - [Corollary 4](#cor-cuhaz-nonneg)
> - [Corollary 5](#cor-surv-int-haz)
>
> Each arrow in the following diagram converts one function into the next:
>
> $$f(t)
> \xleftarrow[\mathbb{S}(t){\lambda}(t)]{-\mathbb{S}'(t)}
> \mathbb{S}(t)
> \xleftarrow[]{{\operatorname{exp}\mathopen{}\left\{-{\Lambda}(t)\right\}\mathclose{}}}
> {\Lambda}(t)
> \xleftarrow[]{\int_{u=0}^t {\lambda}(u)\,du}
> {\lambda}(t)
> \xleftarrow[]{{\operatorname{exp}\mathopen{}\left\{\eta(t)\right\}\mathclose{}}}
> \eta(t)$$
>
> $$f(t)
> \xrightarrow[\int_{u=t}^\infty f(u)\,du]{f(t)/{\lambda}(t)}
> \mathbb{S}(t)
> \xrightarrow[-{\operatorname{log}\mathopen{}\left\{\mathbb{S}(t)\right\}\mathclose{}}]{}
> {\Lambda}(t)
> \xrightarrow[{\Lambda}'(t)]{}
> {\lambda}(t)
> \xrightarrow[{\operatorname{log}\mathopen{}\left\{{\lambda}(t)\right\}\mathclose{}}]{}
> \eta(t)$$

# 5 Further reading

> **TIP:**
>
> Evans and Rosenthal’s free textbook [\[26\]](#ref-evans2010probability) covers [random variables](#def-random-variable) in Chapter 2.

> **TIP:**
>
> - [MATH 441, Probability](https://catalog.wwu.edu/preview_course_nopop.php?catoid=23&coid=164374) covers [discrete](#def-discrete-rv) and [continuous random variables](#def-continuous-rv), [moment generating functions](variance-covariance.llms.md#def-mgf), [joint distributions](#def-joint-distribution), and the [normal](#def-normal), chi-square, [gamma](distributions.llms.md#def-gamma), t, and F [distributions](#def-distribution), with an emphasis on theory.

# Definitions on this page

- [Definition 1 (Random variable)](#def-random-variable)
- [Definition 2 (Range of a random variable)](#def-range)
- [Definition 3 (Discrete random variable)](#def-discrete-rv)
- [Definition 4 (Continuous random variable)](#def-continuous-rv)
- [Definition 5 (Realization (observed value))](#def-realization)
- [Definition 6 (Distribution, probability distribution)](#def-distribution)
- [Definition 7 (Integral against a distribution)](#def-distribution-integral)
- [Definition 8 (Probability mass function (PMF))](#def-pmf)
- [Definition 9 (Bernoulli distribution)](#def-bernoulli)
- [Definition 10 (Probability density function (PDF))](#def-pdf)
- [Definition 11 (Uniform distribution on a set)](#def-uniform-set)
- [Definition 12 (Uniform distribution on an interval)](#def-uniform)
- [Definition 13 (Density with respect to a measure, Radon–Nikodym derivative)](#def-density-measure)
- [Definition 14 (Normal distribution (Gaussian distribution))](#def-normal)
- [Definition 15 (Standard normal distribution)](#def-std-normal)
- [Definition 16 (Exponential distribution)](#def-exponential)
- [Definition 17 (Cumulative distribution function (CDF))](#def-cdf)
- [Definition 18 (Quantile function (population inverse CDF))](#def-quantile-function)
- [Definition 19 (Jointly distributed random variables)](#def-jointly-distributed)
- [Definition 20 (Joint distribution)](#def-joint-distribution)
- [Definition 21 (Joint probability mass function (joint PMF))](#def-joint-pmf)
- [Definition 22 (Marginal distribution)](#def-marginal)
- [Definition 23 (Joint probability density function (joint density))](#def-joint-pdf)
- [Definition 24 (Joint density-mass function)](#def-joint-density-mass)
- [Definition 25 (Kernel of a density)](#def-kernel)
- [Definition 26 (Normalizing constant of a density)](#def-normalizing-constant)
- [Definition 27 (Mode of a density or mass function)](#def-mode)
- [Definition 28 (Conditional probability mass function)](#def-cond-pmf)
- [Definition 29 (Conditional probability density function)](#def-cond-pdf)
- [Definition 30 (Conditional density with respect to a measure)](#def-cond-density)
- [Definition 31 (Conditional distribution)](#def-cond-distribution)
- [Definition 32 (Integral against a conditional distribution)](#def-cond-distribution-integral)
- [Definition 33 (Survival function (survivor function))](#def-surv-fn)
- [Definition 34 (Hazard function (hazard rate, hazard rate function))](#def-hazard)
- [Definition 35 (Discrete-time hazard)](#def-discrete-hazard)
- [Definition 36 (Cumulative hazard function)](#def-cuhaz)

# References

\[1\]

Wikipedia contributors, “Random variable — Wikipedia, the free encyclopedia.” 2026. Available: <https://en.wikipedia.org/wiki/Random_variable>

\[2\]

Wikipedia contributors, “Probability distribution — Wikipedia, the free encyclopedia.” 2026. Available: <https://en.wikipedia.org/wiki/Probability_distribution>

\[3\]

Wikipedia contributors, “Probability mass function — Wikipedia, the free encyclopedia.” 2026. Available: <https://en.wikipedia.org/wiki/Probability_mass_function>

\[4\]

Wikipedia contributors, “Bernoulli distribution — Wikipedia, the free encyclopedia.” 2026. Available: <https://en.wikipedia.org/wiki/Bernoulli_distribution>

\[5\]

Wikipedia contributors, “Probability density function — Wikipedia, the free encyclopedia.” 2026. Available: <https://en.wikipedia.org/wiki/Probability_density_function>

\[6\]

Wikipedia contributors, “Continuous uniform distribution — Wikipedia, the free encyclopedia.” 2026. Available: <https://en.wikipedia.org/wiki/Continuous_uniform_distribution>

\[7\]

P. Billingsley, *Probability and measure*, 3rd ed. in Wiley series in probability and mathematical statistics. New York: Wiley, 1995.

\[8\]

Wikipedia contributors, “Normal distribution — Wikipedia, the free encyclopedia.” 2026. Available: <https://en.wikipedia.org/wiki/Normal_distribution>

\[9\]

G. Casella and R. Berger, *Statistical inference*, 2nd ed. Cengage Learning, 2002. Available: <https://www.cengage.com/c/statistical-inference-2e-casella-berger/9780534243128/>

\[10\]

Wikipedia contributors, “Exponential distribution — Wikipedia, the free encyclopedia.” 2026. Available: <https://en.wikipedia.org/wiki/Exponential_distribution>

\[11\]

Wikipedia contributors, “Cumulative distribution function — Wikipedia, the free encyclopedia.” 2026. Available: <https://en.wikipedia.org/wiki/Cumulative_distribution_function>

\[12\]

Wikipedia contributors, “Quantile function — Wikipedia, the free encyclopedia.” 2026. Available: <https://en.wikipedia.org/wiki/Quantile_function>

\[13\]

K. J. Rothman, T. L. Lash, T. J. VanderWeele, and S. Haneuse, *Modern epidemiology*, Fourth edition. Philadelphia: Wolters Kluwer, 2021.

\[14\]

Wikipedia contributors, “Joint probability distribution — Wikipedia, the free encyclopedia.” 2026. Available: <https://en.wikipedia.org/wiki/Joint_probability_distribution>

\[15\]

Wikipedia contributors, “Marginal distribution — Wikipedia, the free encyclopedia.” 2026. Available: <https://en.wikipedia.org/wiki/Marginal_distribution>

\[16\]

B. Hutchinson, “DATA 471/571: Machine learning.” Western Washington University, 2024.

\[17\]

B. Hutchinson, “DATA 471/571 (machine learning) and CSCI 481/581 (deep learning) video lectures.” Western Washington University. Accessed: Sep. 28, 2026. \[Online\]. Available: <https://facultyweb.cs.wwu.edu/~hutchib2/video_lectures/data371/>

\[18\]

5MinuteAI, “Probability & statistics.” Video playlist on YouTube. Accessed: Oct. 12, 2026. \[Online\]. Available: <https://www.youtube.com/playlist?list=PLeB45KifGiuHesi4PALNZSYZFhViVGQJK>

\[19\]

A. J. Dobson and A. G. Barnett, *An introduction to generalized linear models*, 4th ed. CRC press, 2018. doi: [10.1201/9781315182780](https://doi.org/10.1201/9781315182780).

\[20\]

Wikipedia contributors, “Survival function — Wikipedia, the free encyclopedia.” 2026. Available: <https://en.wikipedia.org/wiki/Survival_function>

\[21\]

Wikipedia contributors, “Failure rate — Wikipedia, the free encyclopedia.” 2026. Available: <https://en.wikipedia.org/wiki/Failure_rate>

\[22\]

E. Vittinghoff, D. V. Glidden, S. C. Shiboski, and C. E. McCulloch, *Regression methods in biostatistics: Linear, logistic, survival, and repeated measures models*, 2nd ed. Springer, 2012. doi: [10.1007/978-1-4614-1353-0](https://doi.org/10.1007/978-1-4614-1353-0).

\[23\]

J. P. Klein and M. L. Moeschberger, *Survival analysis: Techniques for censored and truncated data*, 2nd ed. Springer, 2003. Available: <https://link.springer.com/book/10.1007/b97377>

\[24\]

D. G. Kleinbaum and M. Klein, *Survival analysis: A self-learning text*, 3rd ed. Springer, 2012. Available: <https://link.springer.com/book/10.1007/978-1-4419-6646-9>

\[25\]

J. D. Kalbfleisch and R. L. Prentice, *The statistical analysis of failure time data*. John Wiley & Sons, 2011.

\[26\]

M. J. Evans and J. S. Rosenthal, *Probability and statistics: The science of uncertainty*, 2nd ed. Freeman, 2010. Available: <https://utstat.utoronto.ca/mikevans/jeffrosenthal/>

Back to top
