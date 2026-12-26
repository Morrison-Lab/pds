# Divergences

Code

- [Show All Code](javascript:void(0))

- [Hide All Code](javascript:void(0))

- 

  ------------------------------------------------------------------------

- [View Source](javascript:void(0))

Published

Last modified: 2026-12-25 18:21:55 (PST)

# 1 Divergences in general

> **NOTE:**
>
> **Definition 1 (Divergence)**
>
> Let ${\mathcal{P}_{K}}$ be the [set](https://morrison-lab.github.io/mcs/chapters/sets.html#def-set) of [probability mass functions](random-variables.llms.md#def-pmf) on ${\mathopen{}\left\{1, \ldots, K\right\}\mathclose{}}$. A **[divergence](https://en.wiktionary.org/wiki/divergence)** on ${\mathcal{P}_{K}}$ [\[1\]](#ref-wikipedia_divergence_statistics) is a [function](https://morrison-lab.github.io/mcs/chapters/functions.html#def-function) $D: {\mathcal{P}_{K}} \times {\mathcal{P}_{K}} \to [0, \infty]$ that is zero exactly when its two [arguments](https://morrison-lab.github.io/mcs/chapters/functions.html#def-argument) are the same [PMF](random-variables.llms.md#def-pmf): [for all](https://morrison-lab.github.io/mcs/chapters/predicates-quantifiers.html#def-universal-quantifier) $p$ and $q$ in ${\mathcal{P}_{K}}$,
>
> $${D\mathopen{}\left(p \,\Vert\, q\right)\mathclose{}} = 0 \iff p = q.
> \tag{1}$$
>
> The value ${D\mathopen{}\left(p \,\Vert\, q\right)\mathclose{}}$ is the divergence of $q$ from $p$.

> **NOTE:**
>
> **Example 1 (The KL divergence is a divergence)**
>
> The [KL divergence](cross-entropy.llms.md#def-kl-divergence) is a [divergence](#def-divergence) on ${\mathcal{P}_{K}}$. Its values are in $[0, \infty]$, and it is zero exactly when $p = q$:
>
> - **When** $q_k > 0$ whenever $p_k > 0$: [Theorem: Gibbs’ inequality: the divergence is nonnegative](cross-entropy.llms.md#thm-kl-divergence-nonnegative) gives ${{D_{\mathrm{KL}}}\mathopen{}\left(p \,\Vert\, q\right)\mathclose{}} \ge 0$, with equality exactly when $p = q$.
> - **Otherwise:** some $k$ has $p_k > 0 = q_k$, so $p \ne q$, and ${{D_{\mathrm{KL}}}\mathopen{}\left(p \,\Vert\, q\right)\mathclose{}} = \infty$ by [Definition: Kullback–Leibler divergence (KL divergence, relative entropy)](cross-entropy.llms.md#def-kl-divergence).
>
> A divergence need not be [symmetric](https://morrison-lab.github.io/mds/algebra-sums.html#def-commutative), and the KL divergence is not. Let $p = (\tfrac{1}{2}, \tfrac{1}{2})$ and $q = (\tfrac{9}{10}, \tfrac{1}{10})$ be the [mass functions](random-variables.llms.md#def-pmf) of a fair coin and of a coin that lands heads with [probability](probability-basics.llms.md#def-probability) $\tfrac{9}{10}$, with heads as [outcome](probability-basics.llms.md#def-experiment-outcome) 1 and tails as outcome 2. By [Theorem: KL divergence of two mass functions](cross-entropy.llms.md#thm-kl-divergence-discrete), with [logarithms](https://morrison-lab.github.io/mds/algebra-exponentials.html#def-logarithm) to [base](https://morrison-lab.github.io/mds/algebra-basics.html#def-power-base) 2,
>
> $$\begin{aligned}
> {{D_{\mathrm{KL}}}\mathopen{}\left(p \,\Vert\, q\right)\mathclose{}} &= \tfrac{1}{2} \log_2 \tfrac{5}{9} + \tfrac{1}{2} \log_2 5 = \log_2 \tfrac{5}{3} \approx 0.737, \\
> {{D_{\mathrm{KL}}}\mathopen{}\left(q \,\Vert\, p\right)\mathclose{}} &= \tfrac{9}{10} \log_2 \tfrac{9}{5} + \tfrac{1}{10} \log_2 \tfrac{1}{5} \approx 0.531.
> \end{aligned}
> \tag{2}$$

> **NOTE:**
>
> **Example 2 (The KL divergence fails the triangle inequality)**
>
> Take the fair coin $p = (\tfrac{1}{2}, \tfrac{1}{2})$ and the biased coin $q = (\tfrac{9}{10}, \tfrac{1}{10})$ of [Example 1](#exm-divergence-kl), and a third coin $r = (\tfrac{7}{10}, \tfrac{3}{10})$ that lands heads with [probability](probability-basics.llms.md#def-probability) $\tfrac{7}{10}$. By [Theorem: KL divergence of two mass functions](cross-entropy.llms.md#thm-kl-divergence-discrete), with [logarithms](https://morrison-lab.github.io/mds/algebra-exponentials.html#def-logarithm) to [base](https://morrison-lab.github.io/mds/algebra-basics.html#def-power-base) 2,
>
> $$\begin{aligned}
> {{D_{\mathrm{KL}}}\mathopen{}\left(p \,\Vert\, r\right)\mathclose{}} &= \tfrac{1}{2} \log_2 \tfrac{5}{7} + \tfrac{1}{2} \log_2 \tfrac{5}{3} \approx 0.126, \\
> {{D_{\mathrm{KL}}}\mathopen{}\left(r \,\Vert\, q\right)\mathclose{}} &= \tfrac{7}{10} \log_2 \tfrac{7}{9} + \tfrac{3}{10} \log_2 3 \approx 0.222.
> \end{aligned}
> \tag{3}$$
>
> Their [sum](https://morrison-lab.github.io/mds/algebra-sums.html#def-summation), about $0.348$, is less than ${{D_{\mathrm{KL}}}\mathopen{}\left(p \,\Vert\, q\right)\mathclose{}} \approx 0.737$, so going from $p$ to $q$ by way of $r$ costs less, in [KL divergence](cross-entropy.llms.md#def-kl-divergence), than going directly. A [metric](https://morrison-lab.github.io/lads/linear-algebra-vectors.html#def-distance-metric) can never give a shortcut like this one.

> **NOTE:**
>
> *Remark 1* (Divergences and metrics). A [divergence](#def-divergence) and a [metric](https://morrison-lab.github.io/lads/linear-algebra-vectors.html#def-distance-metric) are both zero exactly when their two [arguments](https://morrison-lab.github.io/mcs/chapters/functions.html#def-argument) coincide. A metric must also be [symmetric](https://morrison-lab.github.io/mds/algebra-sums.html#def-commutative) and satisfy the [triangle inequality](https://morrison-lab.github.io/lads/linear-algebra-vectors.html#def-distance-metric), and a divergence need not do either. [Example 1](#exm-divergence-kl) and [Example 2](#exm-kl-triangle) show that the [KL divergence](cross-entropy.llms.md#def-kl-divergence) does neither, so a divergence gauges how far one [distribution](random-variables.llms.md#def-distribution) is from another without being a distance between them.

> **NOTE:**
>
> *Remark 2* (Stricter definitions of a divergence). In information geometry, a [divergence](#def-divergence) must also be twice [differentiable](https://morrison-lab.github.io/mds/calculus-derivatives.html#def-differentiable), and its [second derivatives](https://morrison-lab.github.io/mds/calculus-derivatives.html#def-second-derivative) where its two [arguments](https://morrison-lab.github.io/mcs/chapters/functions.html#def-argument) coincide must form a [matrix](https://morrison-lab.github.io/lads/linear-algebra-matrices.html#def-matrix) that [is positive definite](https://morrison-lab.github.io/lads/linear-algebra-definite-matrices.html#def-positive-definite) [\[1\]](#ref-wikipedia_divergence_statistics). The definition here asks only for the zero condition in [Equation 1](#eq-divergence-zero), which is all that the results on this page use.

# 2 Jensen-Shannon divergence

> **NOTE:**
>
> **Definition 2 (Jensen–Shannon divergence)** Let $p$ and $q$ be in ${\mathcal{P}_{K}}$, the [set](https://morrison-lab.github.io/mcs/chapters/sets.html#def-set) of [probability mass functions](random-variables.llms.md#def-pmf) on ${\mathopen{}\left\{1, \ldots, K\right\}\mathclose{}}$, and let $m \in {\mathcal{P}_{K}}$ be their [average](https://morrison-lab.github.io/lads/linear-algebra-vectors.html#def-mean), with $m_k = \tfrac{1}{2} \mathopen{}\left(p_k + q_k\right)\mathclose{}$ for each $k$. The **Jensen–Shannon divergence** of $p$ and $q$ [\[2\]](#ref-lin1991divergence), [\[3\]](#ref-wikipedia_jensen_shannon) is the average of the [KL divergences](cross-entropy.llms.md#def-kl-divergence) of $m$ from $p$ and from $q$:
>
> $${{D_{\mathrm{JS}}}\mathopen{}\left(p \,\Vert\, q\right)\mathclose{}} \stackrel{\text{def}}{=}\tfrac{1}{2} {{D_{\mathrm{KL}}}\mathopen{}\left(p \,\Vert\, m\right)\mathclose{}} + \tfrac{1}{2} {{D_{\mathrm{KL}}}\mathopen{}\left(q \,\Vert\, m\right)\mathclose{}}.
> \tag{4}$$

> **NOTE:**
>
> **Example 3 (Jensen–Shannon divergence of two coins)**
>
> Take the fair coin $p = (\tfrac{1}{2}, \tfrac{1}{2})$ and the biased coin $q = (\tfrac{9}{10}, \tfrac{1}{10})$ of [Example 1](#exm-divergence-kl). Their [average](https://morrison-lab.github.io/lads/linear-algebra-vectors.html#def-mean) is $m = (\tfrac{7}{10}, \tfrac{3}{10})$. By [Theorem: KL divergence of two mass functions](cross-entropy.llms.md#thm-kl-divergence-discrete), with [logarithms](https://morrison-lab.github.io/mds/algebra-exponentials.html#def-logarithm) to [base](https://morrison-lab.github.io/mds/algebra-basics.html#def-power-base) 2,
>
> $$\begin{aligned}
> {{D_{\mathrm{KL}}}\mathopen{}\left(p \,\Vert\, m\right)\mathclose{}} &= \tfrac{1}{2} \log_2 \tfrac{5}{7} + \tfrac{1}{2} \log_2 \tfrac{5}{3} \approx 0.126, \\
> {{D_{\mathrm{KL}}}\mathopen{}\left(q \,\Vert\, m\right)\mathclose{}} &= \tfrac{9}{10} \log_2 \tfrac{9}{7} + \tfrac{1}{10} \log_2 \tfrac{1}{3} \approx 0.168, \\
> {{D_{\mathrm{JS}}}\mathopen{}\left(p \,\Vert\, q\right)\mathclose{}} &= \tfrac{1}{2} \mathopen{}\left(0.126 + 0.168\right)\mathclose{} \approx 0.147.
> \end{aligned}
> \tag{5}$$
>
> Swapping $p$ and $q$ leaves $m$ unchanged and swaps the two terms of [Equation 4](#eq-js-divergence), so ${{D_{\mathrm{JS}}}\mathopen{}\left(q \,\Vert\, p\right)\mathclose{}} \approx 0.147$ too. The [KL divergence](cross-entropy.llms.md#def-kl-divergence) of the same two coins has ${{D_{\mathrm{KL}}}\mathopen{}\left(p \,\Vert\, q\right)\mathclose{}} \approx 0.737$ but ${{D_{\mathrm{KL}}}\mathopen{}\left(q \,\Vert\, p\right)\mathclose{}} \approx 0.531$.

> **NOTE:**
>
> **Exercise 1 (Jensen–Shannon divergence from a coin that never lands tails)** Let $p = (\tfrac{1}{2}, \tfrac{1}{2})$ be the fair coin of [Example 3](#exm-js-divergence-coins), and let $q = (1, 0)$ be a coin that always lands heads. The [KL divergence](cross-entropy.llms.md#def-kl-divergence) ${{D_{\mathrm{KL}}}\mathopen{}\left(p \,\Vert\, q\right)\mathclose{}}$ is infinite by [Definition: Kullback–Leibler divergence (KL divergence, relative entropy)](cross-entropy.llms.md#def-kl-divergence), because $p$ gives tails positive [probability](probability-basics.llms.md#def-probability) and $q$ gives it none.
>
> > **TIP:**
> >
> > Find the [average](https://morrison-lab.github.io/lads/linear-algebra-vectors.html#def-mean) $m$ of $p$ and $q$ first, as in [Definition 2](#def-js-divergence), then use [Theorem: KL divergence of two mass functions](cross-entropy.llms.md#thm-kl-divergence-discrete) for each of the two [KL divergences](cross-entropy.llms.md#def-kl-divergence) from $m$.
>
> Compute the [Jensen–Shannon divergence](#def-js-divergence) ${{D_{\mathrm{JS}}}\mathopen{}\left(p \,\Vert\, q\right)\mathclose{}}$ in [bits](https://morrison-lab.github.io/itds/entropy.html#def-bit).

> **NOTE:**
>
> *Solution 1*. This solution uses $m = (\tfrac{3}{4}, \tfrac{1}{4})$, the [average](https://morrison-lab.github.io/lads/linear-algebra-vectors.html#def-mean) of $p$ and $q$. By [Theorem: KL divergence of two mass functions](cross-entropy.llms.md#thm-kl-divergence-discrete), with [logarithms](https://morrison-lab.github.io/mds/algebra-exponentials.html#def-logarithm) to [base](https://morrison-lab.github.io/mds/algebra-basics.html#def-power-base) 2, and dropping the term of ${{D_{\mathrm{KL}}}\mathopen{}\left(q \,\Vert\, m\right)\mathclose{}}$ with $q_2 = 0$,
>
> $$\begin{aligned}
> {{D_{\mathrm{KL}}}\mathopen{}\left(p \,\Vert\, m\right)\mathclose{}} &= \tfrac{1}{2} \log_2 \tfrac{2}{3} + \tfrac{1}{2} \log_2 2 \approx 0.208, \\
> {{D_{\mathrm{KL}}}\mathopen{}\left(q \,\Vert\, m\right)\mathclose{}} &= 1 \cdot\log_2 \tfrac{4}{3} \approx 0.415, \\
> {{D_{\mathrm{JS}}}\mathopen{}\left(p \,\Vert\, q\right)\mathclose{}} &= \tfrac{1}{2} \mathopen{}\left(0.208 + 0.415\right)\mathclose{} \approx 0.311 \text{ bits}.
> \end{aligned}
> \tag{6}$$
>
> The [Jensen–Shannon divergence](#def-js-divergence) is a [real number](https://morrison-lab.github.io/mcs/chapters/sets.html#def-real-numbers), although ${{D_{\mathrm{KL}}}\mathopen{}\left(p \,\Vert\, q\right)\mathclose{}} = \infty$.

> **NOTE:**
>
> **Exercise 2 (The Jensen–Shannon divergence as a divergence)** The [KL divergence](cross-entropy.llms.md#def-kl-divergence) is a [divergence](#def-divergence) that can be infinite. The [Jensen–Shannon divergence](#def-js-divergence) [averages](https://morrison-lab.github.io/lads/linear-algebra-vectors.html#def-mean) two KL divergences from the average $m$ of $p$ and $q$.
>
> > **TIP:**
> >
> > Use [Theorem: KL divergence of two mass functions](cross-entropy.llms.md#thm-kl-divergence-discrete) and [Theorem: Gibbs’ inequality: the divergence is nonnegative](cross-entropy.llms.md#thm-kl-divergence-nonnegative), after checking that $m_k > 0$ wherever $p_k > 0$ or $q_k > 0$.
>
> Show that ${{D_{\mathrm{JS}}}\mathopen{}\left(p \,\Vert\, q\right)\mathclose{}}$ is a [real number](https://morrison-lab.github.io/mcs/chapters/sets.html#def-real-numbers) in $[0, \infty)$ [for all](https://morrison-lab.github.io/mcs/chapters/predicates-quantifiers.html#def-universal-quantifier) $p$ and $q$ in ${\mathcal{P}_{K}}$, and that ${{D_{\mathrm{JS}}}\mathopen{}\left(p \,\Vert\, q\right)\mathclose{}} = 0$ exactly when $p = q$.

> **NOTE:**
>
> *Solution 2*. Let $m$ be the [average](https://morrison-lab.github.io/lads/linear-algebra-vectors.html#def-mean) of $p$ and $q$, as in [Definition 2](#def-js-divergence). For each $k$ with $p_k > 0$, $m_k = \tfrac{1}{2} \mathopen{}\left(p_k + q_k\right)\mathclose{} \ge \tfrac{1}{2} p_k > 0$. Likewise $m_k > 0$ for each $k$ with $q_k > 0$. So [Theorem: KL divergence of two mass functions](cross-entropy.llms.md#thm-kl-divergence-discrete) applies to ${{D_{\mathrm{KL}}}\mathopen{}\left(p \,\Vert\, m\right)\mathclose{}}$ and to ${{D_{\mathrm{KL}}}\mathopen{}\left(q \,\Vert\, m\right)\mathclose{}}$, and writes each as a [sum](https://morrison-lab.github.io/mds/algebra-sums.html#def-summation) of $K$ [real numbers](https://morrison-lab.github.io/mcs/chapters/sets.html#def-real-numbers). By [Theorem: Gibbs’ inequality: the divergence is nonnegative](cross-entropy.llms.md#thm-kl-divergence-nonnegative), each is also at least $0$. So their average, ${{D_{\mathrm{JS}}}\mathopen{}\left(p \,\Vert\, q\right)\mathclose{}}$, is a real number in $[0, \infty)$.
>
> The average of two nonnegative numbers is $0$ exactly when both are $0$. By [Theorem: Gibbs’ inequality: the divergence is nonnegative](cross-entropy.llms.md#thm-kl-divergence-nonnegative), ${{D_{\mathrm{KL}}}\mathopen{}\left(p \,\Vert\, m\right)\mathclose{}} = 0$ exactly when $p = m$, and ${{D_{\mathrm{KL}}}\mathopen{}\left(q \,\Vert\, m\right)\mathclose{}} = 0$ exactly when $q = m$. If $p = q$, then $m = p = q$, so both [KL divergences](cross-entropy.llms.md#def-kl-divergence) are $0$. Conversely, if $p = m$, then $p_k = \tfrac{1}{2} \mathopen{}\left(p_k + q_k\right)\mathclose{}$ for each $k$, which gives $p_k = q_k$, so $p = q$. Hence ${{D_{\mathrm{JS}}}\mathopen{}\left(p \,\Vert\, q\right)\mathclose{}} = 0$ exactly when $p = q$.

> **NOTE:**
>
> **Theorem 1 (The Jensen–Shannon divergence is a divergence with real values)** The [Jensen–Shannon divergence](#def-js-divergence) is a [divergence](#def-divergence) on ${\mathcal{P}_{K}}$ whose values are [real numbers](https://morrison-lab.github.io/mcs/chapters/sets.html#def-real-numbers): [for all](https://morrison-lab.github.io/mcs/chapters/predicates-quantifiers.html#def-universal-quantifier) $p$ and $q$ in ${\mathcal{P}_{K}}$,
>
> $${{D_{\mathrm{JS}}}\mathopen{}\left(p \,\Vert\, q\right)\mathclose{}} \in [0, \infty),
> \tag{7}$$
>
> with ${{D_{\mathrm{JS}}}\mathopen{}\left(p \,\Vert\, q\right)\mathclose{}} = 0$ exactly when $p = q$.

> **NOTE:**
>
> *Proof*. Let $m$ be the [average](https://morrison-lab.github.io/lads/linear-algebra-vectors.html#def-mean) of $p$ and $q$. Wherever $p_k > 0$, $m_k \ge \tfrac{1}{2} p_k$, so $m_k > 0$, and wherever $q_k > 0$, $m_k \ge \tfrac{1}{2} q_k$, so $m_k > 0$ there too. So [Theorem: KL divergence of two mass functions](cross-entropy.llms.md#thm-kl-divergence-discrete) writes ${{D_{\mathrm{KL}}}\mathopen{}\left(p \,\Vert\, m\right)\mathclose{}}$ and ${{D_{\mathrm{KL}}}\mathopen{}\left(q \,\Vert\, m\right)\mathclose{}}$ as [sums](https://morrison-lab.github.io/mds/algebra-sums.html#def-summation) of $K$ [real numbers](https://morrison-lab.github.io/mcs/chapters/sets.html#def-real-numbers) each, and [Theorem: Gibbs’ inequality: the divergence is nonnegative](cross-entropy.llms.md#thm-kl-divergence-nonnegative) gives ${{D_{\mathrm{KL}}}\mathopen{}\left(p \,\Vert\, m\right)\mathclose{}} \ge 0$ and ${{D_{\mathrm{KL}}}\mathopen{}\left(q \,\Vert\, m\right)\mathclose{}} \ge 0$. Their average ${{D_{\mathrm{JS}}}\mathopen{}\left(p \,\Vert\, q\right)\mathclose{}}$ is then in $[0, \infty)$.
>
> The average is $0$ exactly when ${{D_{\mathrm{KL}}}\mathopen{}\left(p \,\Vert\, m\right)\mathclose{}} = 0$ and ${{D_{\mathrm{KL}}}\mathopen{}\left(q \,\Vert\, m\right)\mathclose{}} = 0$, which by [Theorem: Gibbs’ inequality: the divergence is nonnegative](cross-entropy.llms.md#thm-kl-divergence-nonnegative) holds exactly when $p = m$ and $q = m$. Since $p_k = m_k$ holds exactly when $p_k = q_k$, both hold exactly when $p = q$.

> **NOTE:**
>
> **Example 4 (A coin has Jensen–Shannon divergence zero from itself)**
>
> For the fair coin $p = (\tfrac{1}{2}, \tfrac{1}{2})$, the [average](https://morrison-lab.github.io/lads/linear-algebra-vectors.html#def-mean) of $p$ with itself is $m = p$, so both terms of [Equation 4](#eq-js-divergence) are ${{D_{\mathrm{KL}}}\mathopen{}\left(p \,\Vert\, p\right)\mathclose{}} = 0$, and the [Jensen–Shannon divergence](#def-js-divergence) ${{D_{\mathrm{JS}}}\mathopen{}\left(p \,\Vert\, p\right)\mathclose{}}$ is $0$. For the two different coins of [Example 3](#exm-js-divergence-coins), ${{D_{\mathrm{JS}}}\mathopen{}\left(p \,\Vert\, q\right)\mathclose{}} \approx 0.147 > 0$, as [Theorem 1](#thm-js-divergence-is-divergence) requires.

> **NOTE:**
>
> **Exercise 3 (An upper bound on the Jensen–Shannon divergence)** The [Jensen–Shannon divergence](#def-js-divergence) is less than $\infty$ by [Theorem 1](#thm-js-divergence-is-divergence), and in fact it never exceeds a fixed number that depends on neither $p$ nor $q$.
>
> > **TIP:**
> >
> > Use [Theorem: KL divergence of two mass functions](cross-entropy.llms.md#thm-kl-divergence-discrete) to write ${{D_{\mathrm{KL}}}\mathopen{}\left(p \,\Vert\, m\right)\mathclose{}}$ as a [sum](https://morrison-lab.github.io/mds/algebra-sums.html#def-summation) over the $k$ with $p_k > 0$, and [bound](https://morrison-lab.github.io/mcs/chapters/subsets.html#def-bound) each [ratio](https://morrison-lab.github.io/mds/algebra-sums.html#def-ratio) $p_k / m_k$, where $m$ is the [average](https://morrison-lab.github.io/lads/linear-algebra-vectors.html#def-mean) of $p$ and $q$.
>
> Show that ${{D_{\mathrm{JS}}}\mathopen{}\left(p \,\Vert\, q\right)\mathclose{}} \le \log 2$ [for all](https://morrison-lab.github.io/mcs/chapters/predicates-quantifiers.html#def-universal-quantifier) $p$ and $q$ in ${\mathcal{P}_{K}}$, with equality exactly when no $k$ has both $p_k > 0$ and $q_k > 0$.

> **NOTE:**
>
> *Solution 3*. Let $m$ be the [average](https://morrison-lab.github.io/lads/linear-algebra-vectors.html#def-mean) of $p$ and $q$. For each $k$ with $p_k > 0$, $m_k = \tfrac{1}{2} \mathopen{}\left(p_k + q_k\right)\mathclose{} \ge \tfrac{1}{2} p_k$, so $p_k / m_k \le 2$, with equality exactly when $q_k = 0$. The [logarithm](https://morrison-lab.github.io/mds/algebra-exponentials.html#def-logarithm) is increasing, so by [Theorem: KL divergence of two mass functions](cross-entropy.llms.md#thm-kl-divergence-discrete), with every [sum](https://morrison-lab.github.io/mds/algebra-sums.html#def-summation) over the $k$ with $p_k > 0$,
>
> $$\begin{aligned}
> {{D_{\mathrm{KL}}}\mathopen{}\left(p \,\Vert\, m\right)\mathclose{}}
> &= \sum_k p_k \log \frac{p_k}{m_k} \\
> &\le \sum_k p_k \log 2 \\
> &= \log 2,
> \end{aligned}
> \tag{8}$$
>
> with equality exactly when $q_k = 0$ for every $k$ with $p_k > 0$. In the same way, ${{D_{\mathrm{KL}}}\mathopen{}\left(q \,\Vert\, m\right)\mathclose{}} \le \log 2$, with equality exactly when $p_k = 0$ for every $k$ with $q_k > 0$. So ${{D_{\mathrm{JS}}}\mathopen{}\left(p \,\Vert\, q\right)\mathclose{}}$, the average of the two, is at most $\log 2$. The average is $\log 2$ exactly when both [bounds](https://morrison-lab.github.io/mcs/chapters/subsets.html#def-bound) hold with equality, which is exactly when no $k$ has both $p_k > 0$ and $q_k > 0$.

> **NOTE:**
>
> **Theorem 2 (The Jensen–Shannon divergence is at most one bit)** [For all](https://morrison-lab.github.io/mcs/chapters/predicates-quantifiers.html#def-universal-quantifier) $p$ and $q$ in ${\mathcal{P}_{K}}$, the [Jensen–Shannon divergence](#def-js-divergence) satisfies
>
> $${{D_{\mathrm{JS}}}\mathopen{}\left(p \,\Vert\, q\right)\mathclose{}} \le \log 2,
> \tag{9}$$
>
> which is $1$ bit with [logarithms](https://morrison-lab.github.io/mds/algebra-exponentials.html#def-logarithm) to [base](https://morrison-lab.github.io/mds/algebra-basics.html#def-power-base) 2. Equality holds exactly when no $k$ has both $p_k > 0$ and $q_k > 0$.

> **NOTE:**
>
> *Proof*. Let $m$ be the [average](https://morrison-lab.github.io/lads/linear-algebra-vectors.html#def-mean) of $p$ and $q$. Every [sum](https://morrison-lab.github.io/mds/algebra-sums.html#def-summation) below runs over the $k$ with $p_k > 0$. For each such $k$, $m_k \ge \tfrac{1}{2} p_k$, so $\log \mathopen{}\left(p_k / m_k\right)\mathclose{} \le \log 2$, with equality exactly when $q_k = 0$. By [Theorem: KL divergence of two mass functions](cross-entropy.llms.md#thm-kl-divergence-discrete),
>
> $$\begin{aligned}
> {{D_{\mathrm{KL}}}\mathopen{}\left(p \,\Vert\, m\right)\mathclose{}}
> &= \sum_k p_k \log \frac{p_k}{m_k} && \text{(KL divergence of two mass functions)} \\
> &\le \sum_k p_k \log 2 && \text{(bound each term)} \\
> &= \log 2, && \text{(} p \text{ sums to one)}
> \end{aligned}
> \tag{10}$$
>
> with equality exactly when $q_k = 0$ for every $k$ with $p_k > 0$. Swapping $p$ and $q$ gives ${{D_{\mathrm{KL}}}\mathopen{}\left(q \,\Vert\, m\right)\mathclose{}} \le \log 2$, with equality exactly when $p_k = 0$ for every $k$ with $q_k > 0$. Averaging the two [bounds](https://morrison-lab.github.io/mcs/chapters/subsets.html#def-bound) gives [Equation 9](#eq-js-divergence-bound), with equality exactly when both bounds are equalities.

> **NOTE:**
>
> **Example 5 (Two coins that never agree have Jensen–Shannon divergence one bit)**
>
> Let $p = (1, 0)$ be a coin that always lands heads and $q = (0, 1)$ a coin that always lands tails. No [outcome](probability-basics.llms.md#def-experiment-outcome) has positive [probability](probability-basics.llms.md#def-probability) under both, so [Theorem 2](#thm-js-divergence-bound) says that ${{D_{\mathrm{JS}}}\mathopen{}\left(p \,\Vert\, q\right)\mathclose{}} = \log 2$. Directly, the [average](https://morrison-lab.github.io/lads/linear-algebra-vectors.html#def-mean) of $p$ and $q$ is $m = (\tfrac{1}{2}, \tfrac{1}{2})$, and with [logarithms](https://morrison-lab.github.io/mds/algebra-exponentials.html#def-logarithm) to [base](https://morrison-lab.github.io/mds/algebra-basics.html#def-power-base) 2,
>
> $$\begin{aligned}
> {{D_{\mathrm{KL}}}\mathopen{}\left(p \,\Vert\, m\right)\mathclose{}} &= 1 \cdot\log_2 \frac{1}{1/2} = 1, \\
> {{D_{\mathrm{KL}}}\mathopen{}\left(q \,\Vert\, m\right)\mathclose{}} &= 1 \cdot\log_2 \frac{1}{1/2} = 1, \\
> {{D_{\mathrm{JS}}}\mathopen{}\left(p \,\Vert\, q\right)\mathclose{}} &= \tfrac{1}{2} \mathopen{}\left(1 + 1\right)\mathclose{} = 1 \text{ bit}.
> \end{aligned}
> \tag{11}$$
>
> The two coins of [Example 3](#exm-js-divergence-coins) share both outcomes, and their [Jensen–Shannon divergence](#def-js-divergence), about $0.147$ [bits](https://morrison-lab.github.io/itds/entropy.html#def-bit), is well below the $1$-bit ceiling in [Theorem 2](#thm-js-divergence-bound).

# 3 Total variation distance

> **NOTE:**
>
> **Definition 3 (Total variation distance, statistical distance, variational distance)** Let $p$ and $q$ be in ${\mathcal{P}_{K}}$, the [set](https://morrison-lab.github.io/mcs/chapters/sets.html#def-set) of [probability mass functions](random-variables.llms.md#def-pmf) on ${\mathopen{}\left\{1, \ldots, K\right\}\mathclose{}}$. The **total variation distance**, **statistical distance**, or **variational distance** between $p$ and $q$ [\[4\]](#ref-wikipedia_total_variation) is the largest difference between the [probabilities](probability-basics.llms.md#def-probability) that $p$ and $q$ give to the same [event](probability-basics.llms.md#def-event):
>
> $${{d_{\mathrm{TV}}}\mathopen{}\left(p, q\right)\mathclose{}} \stackrel{\text{def}}{=}\max_{A \subseteq {\mathopen{}\left\{1, \ldots, K\right\}\mathclose{}}} \mathopen{}\left|\sum_{k \in A} p_k - \sum_{k \in A} q_k\right|\mathclose{}.
> \tag{12}$$

> **NOTE:**
>
> **Example 6 (Total variation distance between two coins)** Take the fair coin $p = (\tfrac{1}{2}, \tfrac{1}{2})$ and the biased coin $q = (\tfrac{9}{10}, \tfrac{1}{10})$ of [Example 1](#exm-divergence-kl). The [events](probability-basics.llms.md#def-event) are the four [subsets](https://morrison-lab.github.io/mcs/chapters/subsets.html#def-subset) of ${\mathopen{}\left\{1, 2\right\}\mathclose{}}$, and the difference between their [probabilities](probability-basics.llms.md#def-probability) under $p$ and under $q$ is:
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
> > [![Side-by-side bars for heads and tails. The fair coin has 0.5 on each outcome. The biased coin has 0.9 on heads and 0.1 on tails, so its heads bar is 0.4 taller and its tails bar is 0.4 shorter than the fair coin's. ](divergences_files/figure-html/fig-tv-distance-coins-1.png)](divergences_files/figure-html/fig-tv-distance-coins-1.png "Figure 1: Mass functions of a fair coin and a coin biased toward heads")
> >
> > Figure 1: Mass functions of a fair coin and a coin biased toward heads

> **NOTE:**
>
> **Exercise 4 (Total variation distance from the outcome probabilities)** The [total variation distance](#def-tv-distance) is a [maximum](https://morrison-lab.github.io/mds/algebra-basics.html#def-maximum) over all $2^K$ [events](probability-basics.llms.md#def-event), so computing it from its definition requires checking every event, as [Example 6](#exm-tv-distance-coins) does for $K = 2$. Writing the distance in terms of the [outcome](probability-basics.llms.md#def-experiment-outcome) [probabilities](probability-basics.llms.md#def-probability) alone avoids that search.
>
> > **TIP:**
> >
> > Let $B$ be the [set](https://morrison-lab.github.io/mcs/chapters/sets.html#def-set) of $k$ with $p_k > q_k$, and compare the difference for any [event](probability-basics.llms.md#def-event) $A$ with the differences for $B$ and for its [complement](probability-basics.llms.md#def-complement).
>
> Show that ${{d_{\mathrm{TV}}}\mathopen{}\left(p, q\right)\mathclose{}} = \tfrac{1}{2} \sum_{k=1}^{K} \mathopen{}\left|p_k - q_k\right|\mathclose{}$ [for all](https://morrison-lab.github.io/mcs/chapters/predicates-quantifiers.html#def-universal-quantifier) $p$ and $q$ in ${\mathcal{P}_{K}}$.

> **NOTE:**
>
> *Solution 4*. For each $k$, let $d_k \stackrel{\text{def}}{=}p_k - q_k$ denote the difference of the two [probabilities](probability-basics.llms.md#def-probability). Both $p$ and $q$ [sum](https://morrison-lab.github.io/mds/algebra-sums.html#def-summation) to one, so $\sum_{k=1}^{K} d_k = 0$. Let $B$ be the [set](https://morrison-lab.github.io/mcs/chapters/sets.html#def-set) of $k$ with $d_k > 0$, and let $s \stackrel{\text{def}}{=}\sum_{k \in B} d_k$. The terms outside $B$ then sum to $-s$, and each of them is at most $0$, so
>
> $$\sum_{k=1}^{K} \mathopen{}\left|d_k\right|\mathclose{} = \sum_{k \in B} d_k - \sum_{k \notin B} d_k = s + s = 2s.
> \tag{13}$$
>
> For any [event](probability-basics.llms.md#def-event) $A \subseteq {\mathopen{}\left\{1, \ldots, K\right\}\mathclose{}}$, the difference $\sum_{k \in A} d_k$ is at most $s$, because dropping the terms of $A$ outside $B$, which are at most $0$, and adding the terms of $B$ outside $A$, which are positive, can only increase it. In the same way, $\sum_{k \in A} d_k$ is at least $\sum_{k \notin B} d_k = -s$. So $\mathopen{}\left|\sum_{k \in A} d_k\right|\mathclose{} \le s$ for every $A$, and $A = B$ attains $s$. The [maximum](https://morrison-lab.github.io/mds/algebra-basics.html#def-maximum) in [Definition 3](#def-tv-distance) is therefore $s = \tfrac{1}{2} \sum_{k=1}^{K} \mathopen{}\left|p_k - q_k\right|\mathclose{}$.

> **NOTE:**
>
> **Theorem 3 (Total variation distance is half the sum of absolute differences)** [For all](https://morrison-lab.github.io/mcs/chapters/predicates-quantifiers.html#def-universal-quantifier) $p$ and $q$ in ${\mathcal{P}_{K}}$, the [total variation distance](#def-tv-distance) is half the [sum](https://morrison-lab.github.io/mds/algebra-sums.html#def-summation) of the [absolute differences](https://morrison-lab.github.io/mds/algebra-basics.html#def-absolute-value) between their [outcome](probability-basics.llms.md#def-experiment-outcome) [probabilities](probability-basics.llms.md#def-probability):
>
> $${{d_{\mathrm{TV}}}\mathopen{}\left(p, q\right)\mathclose{}} = \tfrac{1}{2} \sum_{k=1}^{K} \mathopen{}\left|p_k - q_k\right|\mathclose{}.
> \tag{14}$$
>
> The largest difference in [Equation 12](#eq-tv-distance) is attained by the [event](probability-basics.llms.md#def-event) $B = {{\mathopen{}\left\{k : p_k > q_k\right\}\mathclose{}}}$.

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
> \tag{15}$$
>
> In the same way, $\sum_{k \in A} d_k \ge \sum_{k \notin B} d_k = -s$. So $\mathopen{}\left|\sum_{k \in A} d_k\right|\mathclose{} \le s$ for every event $A$, with equality for $A = B$, and the [maximum](https://morrison-lab.github.io/mds/algebra-basics.html#def-maximum) in [Equation 12](#eq-tv-distance) is $s = \tfrac{1}{2} \sum_{k=1}^{K} \mathopen{}\left|d_k\right|\mathclose{}$.

> **NOTE:**
>
> **Example 7 (Total variation distance between two mass functions on three outcomes)**
>
> Let $p = (\tfrac{1}{2}, \tfrac{1}{4}, \tfrac{1}{4})$ and $q = (\tfrac{1}{4}, \tfrac{1}{2}, \tfrac{1}{4})$, the [mass functions](random-variables.llms.md#def-pmf) of [Exercise: Cross-entropy of two mass functions from the definition](cross-entropy.llms.md#exr-cross-entropy-numeric-definition). By [Theorem 3](#thm-tv-distance-half-sum),
>
> $$\begin{aligned}
> {{d_{\mathrm{TV}}}\mathopen{}\left(p, q\right)\mathclose{}}
> &= \tfrac{1}{2} \mathopen{}\left(\mathopen{}\left|\tfrac{1}{2} - \tfrac{1}{4}\right|\mathclose{} + \mathopen{}\left|\tfrac{1}{4} - \tfrac{1}{2}\right|\mathclose{} + \mathopen{}\left|\tfrac{1}{4} - \tfrac{1}{4}\right|\mathclose{}\right)\mathclose{} \\
> &= \tfrac{1}{2} \mathopen{}\left(\tfrac{1}{4} + \tfrac{1}{4} + 0\right)\mathclose{} \\
> &= \tfrac{1}{4}.
> \end{aligned}
> \tag{16}$$
>
> The [event](probability-basics.llms.md#def-event) that attains it is $B = {\mathopen{}\left\{1\right\}\mathclose{}}$, whose [probability](probability-basics.llms.md#def-probability) is $\tfrac{1}{2}$ under $p$ and $\tfrac{1}{4}$ under $q$. Checking all eight events from the [definition](#def-tv-distance) gives the same answer.

> **NOTE:**
>
> **Exercise 5 (Is the total variation distance a metric?)** [Example 2](#exm-kl-triangle) shows that the [KL divergence](cross-entropy.llms.md#def-kl-divergence) is not a [metric](https://morrison-lab.github.io/lads/linear-algebra-vectors.html#def-distance-metric). The [total variation distance](#def-tv-distance), as its name suggests, behaves like a distance.
>
> > **TIP:**
> >
> > Start from [Theorem 3](#thm-tv-distance-half-sum), and apply the [inequality](https://morrison-lab.github.io/mcs/chapters/divisibility.html#def-inequality) $\mathopen{}\left|a + b\right|\mathclose{} \le \mathopen{}\left|a\right|\mathclose{} + \mathopen{}\left|b\right|\mathclose{}$ for [absolute values](https://morrison-lab.github.io/mds/algebra-basics.html#def-absolute-value) of [real numbers](https://morrison-lab.github.io/mcs/chapters/sets.html#def-real-numbers) to each [outcome](probability-basics.llms.md#def-experiment-outcome).
>
> Show that ${d_{\mathrm{TV}}}$ is a [metric](https://morrison-lab.github.io/lads/linear-algebra-vectors.html#def-distance-metric) on ${\mathcal{P}_{K}}$.

> **NOTE:**
>
> *Solution 5*. Let $p$, $q$ and $r$ be in ${\mathcal{P}_{K}}$. By [Theorem 3](#thm-tv-distance-half-sum), ${{d_{\mathrm{TV}}}\mathopen{}\left(p, q\right)\mathclose{}} = \tfrac{1}{2} \sum_{k=1}^{K} \mathopen{}\left|p_k - q_k\right|\mathclose{}$, which is a [real number](https://morrison-lab.github.io/mcs/chapters/sets.html#def-real-numbers). The three conditions of a [metric](https://morrison-lab.github.io/lads/linear-algebra-vectors.html#def-distance-metric) hold:
>
> - **Zero exactly at equality:** a [sum](https://morrison-lab.github.io/mds/algebra-sums.html#def-summation) of nonnegative terms is $0$ exactly when every term is $0$, so ${{d_{\mathrm{TV}}}\mathopen{}\left(p, q\right)\mathclose{}} = 0$ exactly when $p_k = q_k$ for every $k$.
> - **Symmetry:** $\mathopen{}\left|p_k - q_k\right|\mathclose{} = \mathopen{}\left|q_k - p_k\right|\mathclose{}$ for every $k$, so ${{d_{\mathrm{TV}}}\mathopen{}\left(p, q\right)\mathclose{}} = {{d_{\mathrm{TV}}}\mathopen{}\left(q, p\right)\mathclose{}}$.
> - **[Triangle inequality](https://morrison-lab.github.io/lads/linear-algebra-vectors.html#def-distance-metric):** for every $k$, $\mathopen{}\left|p_k - r_k\right|\mathclose{} = \mathopen{}\left|{\mathopen{}\left(p_k - q_k\right)\mathclose{}} + {\mathopen{}\left(q_k - r_k\right)\mathclose{}}\right|\mathclose{} \le \mathopen{}\left|p_k - q_k\right|\mathclose{} + \mathopen{}\left|q_k - r_k\right|\mathclose{}$. Summing over $k$ and halving gives ${{d_{\mathrm{TV}}}\mathopen{}\left(p, r\right)\mathclose{}} \le {{d_{\mathrm{TV}}}\mathopen{}\left(p, q\right)\mathclose{}} + {{d_{\mathrm{TV}}}\mathopen{}\left(q, r\right)\mathclose{}}$.
>
> So ${d_{\mathrm{TV}}}$ is a metric on ${\mathcal{P}_{K}}$.

> **NOTE:**
>
> **Theorem 4 (Total variation distance is a metric)** The [total variation distance](#def-tv-distance) ${d_{\mathrm{TV}}}$ is a [metric](https://morrison-lab.github.io/lads/linear-algebra-vectors.html#def-distance-metric) on ${\mathcal{P}_{K}}$: [for all](https://morrison-lab.github.io/mcs/chapters/predicates-quantifiers.html#def-universal-quantifier) $p$, $q$ and $r$ in ${\mathcal{P}_{K}}$, ${{d_{\mathrm{TV}}}\mathopen{}\left(p, q\right)\mathclose{}} = 0$ exactly when $p = q$, ${{d_{\mathrm{TV}}}\mathopen{}\left(p, q\right)\mathclose{}} = {{d_{\mathrm{TV}}}\mathopen{}\left(q, p\right)\mathclose{}}$, and
>
> $${{d_{\mathrm{TV}}}\mathopen{}\left(p, r\right)\mathclose{}} \le {{d_{\mathrm{TV}}}\mathopen{}\left(p, q\right)\mathclose{}} + {{d_{\mathrm{TV}}}\mathopen{}\left(q, r\right)\mathclose{}}.
> \tag{17}$$

> **NOTE:**
>
> *Proof*. By [Theorem 3](#thm-tv-distance-half-sum), ${{d_{\mathrm{TV}}}\mathopen{}\left(p, q\right)\mathclose{}} = \tfrac{1}{2} \sum_{k=1}^{K} \mathopen{}\left|p_k - q_k\right|\mathclose{}$. This [sum](https://morrison-lab.github.io/mds/algebra-sums.html#def-summation) of nonnegative terms is $0$ exactly when every term is $0$, that is, exactly when $p = q$. Each term is unchanged when $p$ and $q$ swap, so ${{d_{\mathrm{TV}}}\mathopen{}\left(p, q\right)\mathclose{}} = {{d_{\mathrm{TV}}}\mathopen{}\left(q, p\right)\mathclose{}}$. For each $k$,
>
> $$\begin{aligned}
> \mathopen{}\left|p_k - r_k\right|\mathclose{}
> &= \mathopen{}\left|{\mathopen{}\left(p_k - q_k\right)\mathclose{}} + {\mathopen{}\left(q_k - r_k\right)\mathclose{}}\right|\mathclose{} && \text{(add and subtract } q_k \text{)} \\
> &\le \mathopen{}\left|p_k - q_k\right|\mathclose{} + \mathopen{}\left|q_k - r_k\right|\mathclose{}. && \text{(triangle inequality for real numbers)}
> \end{aligned}
> \tag{18}$$
>
> Summing over $k$ and halving gives [Equation 17](#eq-tv-distance-triangle).

> **NOTE:**
>
> **Example 8 (Total variation distance satisfies the triangle inequality where the KL divergence fails it)**
>
> Take the three coins of [Example 2](#exm-kl-triangle): $p = (\tfrac{1}{2}, \tfrac{1}{2})$, $r = (\tfrac{7}{10}, \tfrac{3}{10})$ and $q = (\tfrac{9}{10}, \tfrac{1}{10})$. By [Theorem 3](#thm-tv-distance-half-sum),
>
> $$\begin{aligned}
> {{d_{\mathrm{TV}}}\mathopen{}\left(p, r\right)\mathclose{}} &= \tfrac{1}{2} \mathopen{}\left(\tfrac{1}{5} + \tfrac{1}{5}\right)\mathclose{} = \tfrac{1}{5}, \\
> {{d_{\mathrm{TV}}}\mathopen{}\left(r, q\right)\mathclose{}} &= \tfrac{1}{2} \mathopen{}\left(\tfrac{1}{5} + \tfrac{1}{5}\right)\mathclose{} = \tfrac{1}{5}, \\
> {{d_{\mathrm{TV}}}\mathopen{}\left(p, q\right)\mathclose{}} &= \tfrac{1}{2} \mathopen{}\left(\tfrac{2}{5} + \tfrac{2}{5}\right)\mathclose{} = \tfrac{2}{5}.
> \end{aligned}
> \tag{19}$$
>
> So ${{d_{\mathrm{TV}}}\mathopen{}\left(p, q\right)\mathclose{}} \le {{d_{\mathrm{TV}}}\mathopen{}\left(p, r\right)\mathclose{}} + {{d_{\mathrm{TV}}}\mathopen{}\left(r, q\right)\mathclose{}}$, with equality, as [Theorem 4](#thm-tv-distance-metric) requires. For the same three coins, the [KL divergence](cross-entropy.llms.md#def-kl-divergence) from $p$ to $q$ is more than twice the [sum](https://morrison-lab.github.io/mds/algebra-sums.html#def-summation) of the [divergences](#def-divergence) through $r$.

> **NOTE:**
>
> *Remark 3* (Families of divergences). The [KL divergence](cross-entropy.llms.md#def-kl-divergence), the [Jensen–Shannon divergence](#def-js-divergence), and the [total variation distance](#def-tv-distance) all belong to one family, the $f$-divergences [\[5\]](#ref-wikipedia_f_divergence). Each $f$-divergence [averages](https://morrison-lab.github.io/lads/linear-algebra-vectors.html#def-mean), under $q$, a [convex function](https://morrison-lab.github.io/mds/algebra-convexity.html#def-convex-function) $f$ of the [ratio](https://morrison-lab.github.io/mds/algebra-sums.html#def-ratio) $p_k / q_k$, with $f(1) = 0$, and each choice of $f$ gives a different member. Other members include the squared Hellinger distance and the chi-squared [divergence](#def-divergence). The [square root](https://morrison-lab.github.io/mds/algebra-basics.html#def-square-root) of the Jensen–Shannon divergence is a [metric](https://morrison-lab.github.io/lads/linear-algebra-vectors.html#def-distance-metric) [\[6\]](#ref-endres2003metric), although the Jensen–Shannon divergence itself is not.
>
> Other families of divergences that machine learning uses include the Rényi divergences, which contain the KL divergence as a [limit](https://morrison-lab.github.io/mds/algebra-polynomials.html#def-sequence-limit), and the Bregman divergences, which contain the squared [Euclidean distance](https://morrison-lab.github.io/lads/linear-algebra-vectors.html#def-euclidean-distance). The Wasserstein distance, a metric used to train some generative models, is not an $f$-divergence.

# Definitions on this page

- [Definition 1 (Divergence)](#def-divergence)
- [Definition 2 (Jensen–Shannon divergence)](#def-js-divergence)
- [Definition 3 (Total variation distance, statistical distance, variational distance)](#def-tv-distance)

# References

\[1\]

Wikipedia contributors, “Divergence (statistics) — Wikipedia, the free encyclopedia.” 2026. Available: <https://en.wikipedia.org/wiki/Divergence_(statistics)>

\[2\]

J. Lin, “Divergence measures based on the Shannon entropy,” *IEEE Transactions on Information Theory*, vol. 37, no. 1, pp. 145–151, 1991, doi: [10.1109/18.61115](https://doi.org/10.1109/18.61115).

\[3\]

Wikipedia contributors, “Jensen–shannon divergence — Wikipedia, the free encyclopedia.” 2026. Available: <https://en.wikipedia.org/wiki/Jensen%E2%80%93Shannon_divergence>

\[4\]

Wikipedia contributors, “Total variation distance of probability measures — Wikipedia, the free encyclopedia.” 2026. Available: <https://en.wikipedia.org/wiki/Total_variation_distance_of_probability_measures>

\[5\]

Wikipedia contributors, “F-divergence — Wikipedia, the free encyclopedia.” 2026. Available: <https://en.wikipedia.org/wiki/F-divergence>

\[6\]

D. M. Endres and J. E. Schindelin, “A new metric for probability distributions,” *IEEE Transactions on Information Theory*, vol. 49, no. 7, pp. 1858–1860, 2003, doi: [10.1109/TIT.2003.813506](https://doi.org/10.1109/TIT.2003.813506).

Back to top
