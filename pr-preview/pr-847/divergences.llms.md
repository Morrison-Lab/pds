# Divergences

Code

- [Show All Code](javascript:void(0))

- [Hide All Code](javascript:void(0))

- 

  ------------------------------------------------------------------------

- [View Source](javascript:void(0))

Published

Last modified: 2027-01-01 07:05:39 (PST)

# 1 Divergences in general

> **NOTE:**
>
> **Definition 1 (Divergence)**
>
> Let ${\mathcal{P}_{K}}$ be the [set](https://morrison-lab.github.io/mcs/chapters/sets.html#def-set) of [probability mass functions](random-variables.llms.md#def-pmf) on ${\mathopen{}\left\{1, \ldots, K\right\}\mathclose{}}$. A **[divergence](https://en.wiktionary.org/wiki/divergence)** on ${\mathcal{P}_{K}}$ [\[1\]](#ref-wikipedia_divergence_statistics) is a [function](https://morrison-lab.github.io/mcs/chapters/functions.html#def-function) $D: {\mathcal{P}_{K}} \times {\mathcal{P}_{K}} \to [0, \infty]$ that is zero [exactly when](https://morrison-lab.github.io/mcs/chapters/propositional-logic.html#def-iff) its two [arguments](https://morrison-lab.github.io/mcs/chapters/functions.html#def-argument) are the same [PMF](random-variables.llms.md#def-pmf): [for all](https://morrison-lab.github.io/mcs/chapters/predicates-quantifiers.html#def-universal-quantifier) $p$ and $q$ in ${\mathcal{P}_{K}}$,
>
> $${D\mathopen{}\left(p \,\Vert\, q\right)\mathclose{}} = 0 \iff p = q.
> \tag{1}$$
>
> The value ${D\mathopen{}\left(p \,\Vert\, q\right)\mathclose{}}$ is the divergence of $q$ from $p$.

> **NOTE:**
>
> **Example 1 (The KL divergence is a divergence)**
>
> The [KL divergence](cross-entropy.llms.md#def-kl-divergence) is a [divergence](#def-divergence) on ${\mathcal{P}_{K}}$. Its values are in $[0, \infty]$, and it is zero [exactly when](https://morrison-lab.github.io/mcs/chapters/propositional-logic.html#def-iff) $p = q$:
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
> *Remark 1* (Divergences and metrics). A [divergence](#def-divergence) and a [metric](https://morrison-lab.github.io/lads/linear-algebra-orthogonality.html#def-distance-metric) are both zero [exactly when](https://morrison-lab.github.io/mcs/chapters/propositional-logic.html#def-iff) their two [arguments](https://morrison-lab.github.io/mcs/chapters/functions.html#def-argument) coincide. A metric must also be [symmetric](https://morrison-lab.github.io/mds/algebra-sums.html#def-commutative) and satisfy the [triangle inequality](https://morrison-lab.github.io/lads/linear-algebra-vectors.html#def-distance-metric), and a divergence need not do either. [Example 1](#exm-divergence-kl) and [Example 2](#exm-kl-triangle) show that the [KL divergence](cross-entropy.llms.md#def-kl-divergence) does neither, so a divergence gauges how far one [distribution](random-variables.llms.md#def-distribution) is from another without being a distance between them.

> **NOTE:**
>
> *Remark 2* (Stricter definitions of a divergence). In information geometry, a [divergence](#def-divergence) must also be twice [differentiable](https://morrison-lab.github.io/mds/calculus-derivatives.html#def-differentiable), and its [second derivatives](https://morrison-lab.github.io/mds/calculus-derivatives.html#def-second-derivative) where its two [arguments](https://morrison-lab.github.io/mcs/chapters/functions.html#def-argument) coincide must form a [matrix](https://morrison-lab.github.io/lads/linear-algebra-matrices.html#def-matrix) that [is positive definite](https://morrison-lab.github.io/lads/linear-algebra-definite-matrices.html#def-positive-definite) [\[1\]](#ref-wikipedia_divergence_statistics). The [definition](https://morrison-lab.github.io/mcs/chapters/direct-proof.html#def-definition) here asks only for the zero [condition](https://morrison-lab.github.io/mcs/chapters/propositional-logic.html#def-predicate) in [Equation 1](#eq-divergence-zero), which is all that the [results](https://morrison-lab.github.io/mcs/chapters/direct-proof.html#def-result) on this page use.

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
> Show that ${{D_{\mathrm{JS}}}\mathopen{}\left(p \,\Vert\, q\right)\mathclose{}}$ is a [real number](https://morrison-lab.github.io/mcs/chapters/sets.html#def-real-numbers) in $[0, \infty)$ [for all](https://morrison-lab.github.io/mcs/chapters/predicates-quantifiers.html#def-universal-quantifier) $p$ and $q$ in ${\mathcal{P}_{K}}$, and that ${{D_{\mathrm{JS}}}\mathopen{}\left(p \,\Vert\, q\right)\mathclose{}} = 0$ [exactly when](https://morrison-lab.github.io/mcs/chapters/propositional-logic.html#def-iff) $p = q$.

> **NOTE:**
>
> *Solution 2*. Let $m$ be the [average](https://morrison-lab.github.io/lads/linear-algebra-vectors.html#def-mean) of $p$ and $q$, as in [Definition 2](#def-js-divergence). For each $k$ with $p_k > 0$, $m_k = \tfrac{1}{2} \mathopen{}\left(p_k + q_k\right)\mathclose{} \ge \tfrac{1}{2} p_k > 0$. Likewise $m_k > 0$ for each $k$ with $q_k > 0$. So [Theorem: KL divergence of two mass functions](cross-entropy.llms.md#thm-kl-divergence-discrete) applies to ${{D_{\mathrm{KL}}}\mathopen{}\left(p \,\Vert\, m\right)\mathclose{}}$ and to ${{D_{\mathrm{KL}}}\mathopen{}\left(q \,\Vert\, m\right)\mathclose{}}$, and writes each as a [sum](https://morrison-lab.github.io/mds/algebra-sums.html#def-summation) of $K$ [real numbers](https://morrison-lab.github.io/mcs/chapters/sets.html#def-real-numbers). By [Theorem: Gibbs’ inequality: the divergence is nonnegative](cross-entropy.llms.md#thm-kl-divergence-nonnegative), each is also at least $0$. So their average, ${{D_{\mathrm{JS}}}\mathopen{}\left(p \,\Vert\, q\right)\mathclose{}}$, is a real number in $[0, \infty)$.
>
> The average of two nonnegative numbers is $0$ [exactly when](https://morrison-lab.github.io/mcs/chapters/propositional-logic.html#def-iff) both are $0$. By [Theorem: Gibbs’ inequality: the divergence is nonnegative](cross-entropy.llms.md#thm-kl-divergence-nonnegative), ${{D_{\mathrm{KL}}}\mathopen{}\left(p \,\Vert\, m\right)\mathclose{}} = 0$ exactly when $p = m$, and ${{D_{\mathrm{KL}}}\mathopen{}\left(q \,\Vert\, m\right)\mathclose{}} = 0$ exactly when $q = m$. If $p = q$, then $m = p = q$, so both [KL divergences](cross-entropy.llms.md#def-kl-divergence) are $0$. Conversely, if $p = m$, then $p_k = \tfrac{1}{2} \mathopen{}\left(p_k + q_k\right)\mathclose{}$ for each $k$, which gives $p_k = q_k$, so $p = q$. Hence ${{D_{\mathrm{JS}}}\mathopen{}\left(p \,\Vert\, q\right)\mathclose{}} = 0$ exactly when $p = q$.

> **NOTE:**
>
> **Theorem 1 (The Jensen–Shannon divergence is a divergence with real values)** The [Jensen–Shannon divergence](#def-js-divergence) is a [divergence](#def-divergence) on ${\mathcal{P}_{K}}$ whose values are [real numbers](https://morrison-lab.github.io/mcs/chapters/sets.html#def-real-numbers): [for all](https://morrison-lab.github.io/mcs/chapters/predicates-quantifiers.html#def-universal-quantifier) $p$ and $q$ in ${\mathcal{P}_{K}}$,
>
> $${{D_{\mathrm{JS}}}\mathopen{}\left(p \,\Vert\, q\right)\mathclose{}} \in [0, \infty),
> \tag{7}$$
>
> with ${{D_{\mathrm{JS}}}\mathopen{}\left(p \,\Vert\, q\right)\mathclose{}} = 0$ [exactly when](https://morrison-lab.github.io/mcs/chapters/propositional-logic.html#def-iff) $p = q$.

> **NOTE:**
>
> *Proof*. Let $m$ be the [average](https://morrison-lab.github.io/lads/linear-algebra-vectors.html#def-mean) of $p$ and $q$. Wherever $p_k > 0$, $m_k \ge \tfrac{1}{2} p_k$, so $m_k > 0$, and wherever $q_k > 0$, $m_k \ge \tfrac{1}{2} q_k$, so $m_k > 0$ there too. So [Theorem: KL divergence of two mass functions](cross-entropy.llms.md#thm-kl-divergence-discrete) writes ${{D_{\mathrm{KL}}}\mathopen{}\left(p \,\Vert\, m\right)\mathclose{}}$ and ${{D_{\mathrm{KL}}}\mathopen{}\left(q \,\Vert\, m\right)\mathclose{}}$ as [sums](https://morrison-lab.github.io/mds/algebra-sums.html#def-summation) of $K$ [real numbers](https://morrison-lab.github.io/mcs/chapters/sets.html#def-real-numbers) each, and [Theorem: Gibbs’ inequality: the divergence is nonnegative](cross-entropy.llms.md#thm-kl-divergence-nonnegative) gives ${{D_{\mathrm{KL}}}\mathopen{}\left(p \,\Vert\, m\right)\mathclose{}} \ge 0$ and ${{D_{\mathrm{KL}}}\mathopen{}\left(q \,\Vert\, m\right)\mathclose{}} \ge 0$. Their average ${{D_{\mathrm{JS}}}\mathopen{}\left(p \,\Vert\, q\right)\mathclose{}}$ is then in $[0, \infty)$.
>
> The average is $0$ [exactly when](https://morrison-lab.github.io/mcs/chapters/propositional-logic.html#def-iff) ${{D_{\mathrm{KL}}}\mathopen{}\left(p \,\Vert\, m\right)\mathclose{}} = 0$ and ${{D_{\mathrm{KL}}}\mathopen{}\left(q \,\Vert\, m\right)\mathclose{}} = 0$, which by [Theorem: Gibbs’ inequality: the divergence is nonnegative](cross-entropy.llms.md#thm-kl-divergence-nonnegative) holds exactly when $p = m$ and $q = m$. Since $p_k = m_k$ holds exactly when $p_k = q_k$, both hold exactly when $p = q$.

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
> Show that ${{D_{\mathrm{JS}}}\mathopen{}\left(p \,\Vert\, q\right)\mathclose{}} \le \log 2$ [for all](https://morrison-lab.github.io/mcs/chapters/predicates-quantifiers.html#def-universal-quantifier) $p$ and $q$ in ${\mathcal{P}_{K}}$, with equality [exactly when](https://morrison-lab.github.io/mcs/chapters/propositional-logic.html#def-iff) no $k$ has both $p_k > 0$ and $q_k > 0$.

> **NOTE:**
>
> *Solution 3*. Let $m$ be the [average](https://morrison-lab.github.io/lads/linear-algebra-vectors.html#def-mean) of $p$ and $q$. For each $k$ with $p_k > 0$, $m_k = \tfrac{1}{2} \mathopen{}\left(p_k + q_k\right)\mathclose{} \ge \tfrac{1}{2} p_k$, so $p_k / m_k \le 2$, with equality [exactly when](https://morrison-lab.github.io/mcs/chapters/propositional-logic.html#def-iff) $q_k = 0$. The [logarithm](https://morrison-lab.github.io/mds/algebra-exponentials.html#def-logarithm) is increasing, so by [Theorem: KL divergence of two mass functions](cross-entropy.llms.md#thm-kl-divergence-discrete), with every [sum](https://morrison-lab.github.io/mds/algebra-sums.html#def-summation) over the $k$ with $p_k > 0$,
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
> which is $1$ [bit](https://morrison-lab.github.io/itds/entropy.html#def-bit) with [logarithms](https://morrison-lab.github.io/mds/algebra-exponentials.html#def-logarithm) to [base](https://morrison-lab.github.io/mds/algebra-basics.html#def-power-base) 2. Equality holds [exactly when](https://morrison-lab.github.io/mcs/chapters/propositional-logic.html#def-iff) no $k$ has both $p_k > 0$ and $q_k > 0$.

> **NOTE:**
>
> *Proof*. Let $m$ be the [average](https://morrison-lab.github.io/lads/linear-algebra-vectors.html#def-mean) of $p$ and $q$. Every [sum](https://morrison-lab.github.io/mds/algebra-sums.html#def-summation) below runs over the $k$ with $p_k > 0$. For each such $k$, $m_k \ge \tfrac{1}{2} p_k$, so $\log \mathopen{}\left(p_k / m_k\right)\mathclose{} \le \log 2$, with equality [exactly when](https://morrison-lab.github.io/mcs/chapters/propositional-logic.html#def-iff) $q_k = 0$. By [Theorem: KL divergence of two mass functions](cross-entropy.llms.md#thm-kl-divergence-discrete),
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
> **Definition 3 (Total variation distance, statistical distance, variational distance)** Let $p$ and $q$ be in ${\mathcal{P}_{K}}$, the [set](https://morrison-lab.github.io/mcs/chapters/sets.html#def-set) of [probability mass functions](random-variables.llms.md#def-pmf) on ${\mathopen{}\left\{1, \ldots, K\right\}\mathclose{}}$. The **total variation distance**, **statistical distance**, or **variational distance** between $p$ and $q$ [\[4\]](#ref-wikipedia_total_variation) is the largest [difference](https://morrison-lab.github.io/mds/algebra-basics.html#def-signed-difference) between the [probabilities](probability-basics.llms.md#def-probability) that $p$ and $q$ give to the same [event](probability-basics.llms.md#def-event):
>
> $${{d_{\mathrm{TV}}}\mathopen{}\left(p, q\right)\mathclose{}} \stackrel{\text{def}}{=}\max_{A \subseteq {\mathopen{}\left\{1, \ldots, K\right\}\mathclose{}}} \mathopen{}\left|\sum_{k \in A} p_k - \sum_{k \in A} q_k\right|\mathclose{}.
> \tag{12}$$

> **NOTE:**
>
> **Example 6 (Total variation distance between two coins)** Take the fair coin $p = (\tfrac{1}{2}, \tfrac{1}{2})$ and the biased coin $q = (\tfrac{9}{10}, \tfrac{1}{10})$ of [Example 1](#exm-divergence-kl). The [events](probability-basics.llms.md#def-event) are the four [subsets](https://morrison-lab.github.io/mcs/chapters/subsets.html#def-subset) of ${\mathopen{}\left\{1, 2\right\}\mathclose{}}$, and the [difference](https://morrison-lab.github.io/mds/algebra-basics.html#def-signed-difference) between their [probabilities](probability-basics.llms.md#def-probability) under $p$ and under $q$ is:
>
> - **No [outcome](probability-basics.llms.md#def-experiment-outcome),** $A = \emptyset$: $\mathopen{}\left|0 - 0\right|\mathclose{} = 0$.
> - **Heads,** $A = {\mathopen{}\left\{1\right\}\mathclose{}}$: $\mathopen{}\left|\tfrac{1}{2} - \tfrac{9}{10}\right|\mathclose{} = \tfrac{2}{5}$.
> - **Tails,** $A = {\mathopen{}\left\{2\right\}\mathclose{}}$: $\mathopen{}\left|\tfrac{1}{2} - \tfrac{1}{10}\right|\mathclose{} = \tfrac{2}{5}$.
> - **Either outcome,** $A = {\mathopen{}\left\{1, 2\right\}\mathclose{}}$: $\mathopen{}\left|1 - 1\right|\mathclose{} = 0$.
>
> The largest difference is $\tfrac{2}{5}$, so the [total variation distance](#def-tv-distance) is ${{d_{\mathrm{TV}}}\mathopen{}\left(p, q\right)\mathclose{}} = \tfrac{2}{5}$. [Figure 1](#fig-tv-distance-coins) shows the two [mass functions](random-variables.llms.md#def-pmf): $q$ moves $\tfrac{2}{5}$ of the probability of tails onto heads, and that shifted amount is the [distance](#def-tv-distance).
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
> **Exercise 4 (Total variation distance from the outcome probabilities)** The [total variation distance](#def-tv-distance) is a [maximum](https://morrison-lab.github.io/mds/algebra-basics.html#def-maximum) over all $2^K$ [events](probability-basics.llms.md#def-event), so computing it from its [definition](https://morrison-lab.github.io/mcs/chapters/direct-proof.html#def-definition) requires checking every event, as [Example 6](#exm-tv-distance-coins) does for $K = 2$. Writing the [distance](#def-tv-distance) in terms of the [outcome](probability-basics.llms.md#def-experiment-outcome) [probabilities](probability-basics.llms.md#def-probability) alone avoids that search.
>
> > **TIP:**
> >
> > Let $B$ be the [set](https://morrison-lab.github.io/mcs/chapters/sets.html#def-set) of $k$ with $p_k > q_k$, and compare the [difference](https://morrison-lab.github.io/mds/algebra-basics.html#def-signed-difference) for any [event](probability-basics.llms.md#def-event) $A$ with the differences for $B$ and for its [complement](probability-basics.llms.md#def-complement).
>
> Show that ${{d_{\mathrm{TV}}}\mathopen{}\left(p, q\right)\mathclose{}} = \tfrac{1}{2} \sum_{k=1}^{K} \mathopen{}\left|p_k - q_k\right|\mathclose{}$ [for all](https://morrison-lab.github.io/mcs/chapters/predicates-quantifiers.html#def-universal-quantifier) $p$ and $q$ in ${\mathcal{P}_{K}}$.

> **NOTE:**
>
> *Solution 4*. For each $k$, let $d_k \stackrel{\text{def}}{=}p_k - q_k$ [denote](https://morrison-lab.github.io/mcs/chapters/expressions-algorithms.html#def-denotes) the [difference](https://morrison-lab.github.io/mds/algebra-basics.html#def-signed-difference) of the two [probabilities](probability-basics.llms.md#def-probability). Both $p$ and $q$ [sum](https://morrison-lab.github.io/mds/algebra-sums.html#def-summation) to one, so $\sum_{k=1}^{K} d_k = 0$. Let $B$ be the [set](https://morrison-lab.github.io/mcs/chapters/sets.html#def-set) of $k$ with $d_k > 0$, and let $s \stackrel{\text{def}}{=}\sum_{k \in B} d_k$. The terms outside $B$ then sum to $-s$, and each of them is at most $0$, so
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
> The largest [difference](https://morrison-lab.github.io/mds/algebra-basics.html#def-signed-difference) in [Equation 12](#eq-tv-distance) is attained by the [event](probability-basics.llms.md#def-event) $B = {{\mathopen{}\left\{k : p_k > q_k\right\}\mathclose{}}}$.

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
> **Example 8 (Total variation distance between the numbers of cylinders of American and Japanese car models)** Take the models of the Auto data from the [car model](probability-basics.llms.md#exm-random-experiment) example. Let $p$ be the [probability mass function](random-variables.llms.md#def-pmf) of the number of cylinders of an American model picked [at random](probability-basics.llms.md#def-random-choice), and let $q$ be the same for a Japanese model. [Figure 2](#fig-tv-distance-cylinders) shows both. [Theorem 3](#thm-tv-distance-half-sum) gives the [total variation distance](#def-tv-distance) ${{d_{\mathrm{TV}}}\mathopen{}\left(p, q\right)\mathclose{}}$ as half the [sum](https://morrison-lab.github.io/mds/algebra-sums.html#def-summation) of the [differences](https://morrison-lab.github.io/mds/algebra-basics.html#def-signed-difference) in height:
>
> ## Python
>
> Show code
>
> ``` python
> import pandas as pd
>
> origin_names = {1: "American", 2: "European", 3: "Japanese"}
> auto = pd.read_csv("data/auto.csv")
> auto["origin"] = auto["origin"].map(origin_names)
>
> pmfs = pd.crosstab(
>     auto["cylinders"], auto["origin"], normalize="columns"
> )
> differences = pmfs["American"] - pmfs["Japanese"]
> tv_distance = differences.abs().sum() / 2
> print(f"{tv_distance:.3f}")
> #> 0.642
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
> pmfs <- auto |>
>   dplyr::mutate(origin = origin_names[origin]) |>
>   dplyr::filter(origin != "European") |>
>   dplyr::count(origin, cylinders) |>
>   dplyr::mutate(probability = n / sum(n), .by = origin) |>
>   dplyr::select(!n)
> differences <- pmfs |>
>   tidyr::pivot_wider(
>     names_from = origin, values_from = probability, values_fill = 0
>   ) |>
>   dplyr::mutate(difference = American - Japanese)
> height_gaps <- abs(differences$difference)
> tv_distance <- sum(height_gaps) / 2
> round(tv_distance, 3)
> #> [1] 0.642
> ```
>
> > **NOTE:**
> >
> > Show code
> >
> > ``` python
> > import matplotlib.pyplot as plt
> >
> > fig, ax = plt.subplots(figsize=(6, 3.5), layout="constrained")
> > american_bars = ax.bar(
> >     pmfs.index - 0.2, pmfs["American"], 0.4,
> >     color="#0072B2", label="American",
> > )
> > japanese_bars = ax.bar(
> >     pmfs.index + 0.2, pmfs["Japanese"], 0.4,
> >     color="#E69F00", label="Japanese",
> > )
> > ax.set_xlabel("number of cylinders")
> > ax.set_ylabel("probability")
> > legend = ax.legend(title="origin")
> > plt.show()
> > ```
> >
> > Show code
> >
> > ``` downlit
> > origin_colors <- c(American = "#0072B2", Japanese = "#E69F00")
> > no_bar <- list(probability = 0)
> > side_by_side <- ggplot2::position_dodge2(preserve = "single")
> > pmfs |>
> >   tidyr::complete(origin, cylinders, fill = no_bar) |>
> >   dplyr::rename(`number of cylinders` = cylinders) |>
> >   ggplot2::ggplot() +
> >   ggplot2::aes(
> >     x = `number of cylinders`, y = probability, fill = origin
> >   ) +
> >   ggplot2::geom_col(position = side_by_side) +
> >   ggplot2::scale_fill_manual(values = origin_colors) +
> >   ggplot2::theme_minimal()
> > ```
> >
> > ## Python
> >
> > [![Bar chart of the probability of each number of cylinders, with one bar for American and one for Japanese models. The Japanese bar is taller at 3 and at 4 cylinders, and the American bar is taller at 6 and at 8.](divergences_files/figure-html/tv-distance-cylinders-py-1.png)](divergences_files/figure-html/tv-distance-cylinders-py-1.png "Figure 2: Probability mass functions of the number of cylinders of American models, p, and of Japanese models, q.")
> >
> > ## R
> >
> > [![Bar chart of the probability of each number of cylinders, with one bar for American and one for Japanese models. The Japanese bar is taller at 3 and at 4 cylinders, and the American bar is taller at 6 and at 8.](divergences_files/figure-html/tv-distance-cylinders-r-3.png)](divergences_files/figure-html/tv-distance-cylinders-r-3.png "Figure 2: Probability mass functions of the number of cylinders of American models, p, and of Japanese models, q.")
> >
> > Figure 2: [Probability mass functions](random-variables.llms.md#def-pmf) of the number of cylinders of American models, $p$, and of Japanese models, $q$.
>
> The [event](probability-basics.llms.md#def-event) that attains the [maximum](https://morrison-lab.github.io/mds/algebra-basics.html#def-maximum) in [Equation 12](#eq-tv-distance) is $B = {\mathopen{}\left\{6, 8\right\}\mathclose{}}$. It says that the model has six or eight cylinders. Its [probability](probability-basics.llms.md#def-probability) is 0.718 for an American model and 0.076 for a Japanese one. The difference is the total variation distance.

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
> *Solution 5*. Let $p$, $q$ and $r$ be in ${\mathcal{P}_{K}}$. By [Theorem 3](#thm-tv-distance-half-sum), ${{d_{\mathrm{TV}}}\mathopen{}\left(p, q\right)\mathclose{}} = \tfrac{1}{2} \sum_{k=1}^{K} \mathopen{}\left|p_k - q_k\right|\mathclose{}$, which is a [real number](https://morrison-lab.github.io/mcs/chapters/sets.html#def-real-numbers). The three [conditions](https://morrison-lab.github.io/mcs/chapters/propositional-logic.html#def-predicate) of a [metric](https://morrison-lab.github.io/lads/linear-algebra-orthogonality.html#def-distance-metric) hold:
>
> - **Zero exactly at equality:** a [sum](https://morrison-lab.github.io/mds/algebra-sums.html#def-summation) of nonnegative terms is $0$ [exactly when](https://morrison-lab.github.io/mcs/chapters/propositional-logic.html#def-iff) every term is $0$, so ${{d_{\mathrm{TV}}}\mathopen{}\left(p, q\right)\mathclose{}} = 0$ exactly when $p_k = q_k$ for every $k$.
> - **Symmetry:** $\mathopen{}\left|p_k - q_k\right|\mathclose{} = \mathopen{}\left|q_k - p_k\right|\mathclose{}$ for every $k$, so ${{d_{\mathrm{TV}}}\mathopen{}\left(p, q\right)\mathclose{}} = {{d_{\mathrm{TV}}}\mathopen{}\left(q, p\right)\mathclose{}}$.
> - **[Triangle inequality](https://morrison-lab.github.io/lads/linear-algebra-vectors.html#def-distance-metric):** for every $k$, $\mathopen{}\left|p_k - r_k\right|\mathclose{} = \mathopen{}\left|{\mathopen{}\left(p_k - q_k\right)\mathclose{}} + {\mathopen{}\left(q_k - r_k\right)\mathclose{}}\right|\mathclose{} \le \mathopen{}\left|p_k - q_k\right|\mathclose{} + \mathopen{}\left|q_k - r_k\right|\mathclose{}$. Summing over $k$ and halving gives ${{d_{\mathrm{TV}}}\mathopen{}\left(p, r\right)\mathclose{}} \le {{d_{\mathrm{TV}}}\mathopen{}\left(p, q\right)\mathclose{}} + {{d_{\mathrm{TV}}}\mathopen{}\left(q, r\right)\mathclose{}}$.
>
> So ${d_{\mathrm{TV}}}$ is a metric on ${\mathcal{P}_{K}}$.

> **NOTE:**
>
> **Theorem 4 (Total variation distance is a metric)** The [total variation distance](#def-tv-distance) ${d_{\mathrm{TV}}}$ is a [metric](https://morrison-lab.github.io/lads/linear-algebra-vectors.html#def-distance-metric) on ${\mathcal{P}_{K}}$: [for all](https://morrison-lab.github.io/mcs/chapters/predicates-quantifiers.html#def-universal-quantifier) $p$, $q$ and $r$ in ${\mathcal{P}_{K}}$, ${{d_{\mathrm{TV}}}\mathopen{}\left(p, q\right)\mathclose{}} = 0$ [exactly when](https://morrison-lab.github.io/mcs/chapters/propositional-logic.html#def-iff) $p = q$, ${{d_{\mathrm{TV}}}\mathopen{}\left(p, q\right)\mathclose{}} = {{d_{\mathrm{TV}}}\mathopen{}\left(q, p\right)\mathclose{}}$, and
>
> $${{d_{\mathrm{TV}}}\mathopen{}\left(p, r\right)\mathclose{}} \le {{d_{\mathrm{TV}}}\mathopen{}\left(p, q\right)\mathclose{}} + {{d_{\mathrm{TV}}}\mathopen{}\left(q, r\right)\mathclose{}}.
> \tag{17}$$

> **NOTE:**
>
> *Proof*. By [Theorem 3](#thm-tv-distance-half-sum), ${{d_{\mathrm{TV}}}\mathopen{}\left(p, q\right)\mathclose{}} = \tfrac{1}{2} \sum_{k=1}^{K} \mathopen{}\left|p_k - q_k\right|\mathclose{}$. This [sum](https://morrison-lab.github.io/mds/algebra-sums.html#def-summation) of nonnegative terms is $0$ [exactly when](https://morrison-lab.github.io/mcs/chapters/propositional-logic.html#def-iff) every term is $0$, that is, exactly when $p = q$. Each term is unchanged when $p$ and $q$ swap, so ${{d_{\mathrm{TV}}}\mathopen{}\left(p, q\right)\mathclose{}} = {{d_{\mathrm{TV}}}\mathopen{}\left(q, p\right)\mathclose{}}$. For each $k$,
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
> **Example 9 (Total variation distance satisfies the triangle inequality where the KL divergence fails it)**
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

# 4 Rényi divergence

> **NOTE:**
>
> **Definition 4 (Rényi divergence)**
>
> Let $\alpha$ be a positive number other than $1$. Let $p$ and $q$ be [probability mass functions](random-variables.llms.md#def-pmf) on ${\mathopen{}\left\{1, \ldots, K\right\}\mathclose{}}$, all of whose values are positive, and let $X$ be a [random variable](random-variables.llms.md#def-random-variable) with [mass function](random-variables.llms.md#def-pmf) $p$. The **Rényi divergence** of order $\alpha$ of $q$ from $p$ is $1 / (\alpha - 1)$ times the [logarithm](https://morrison-lab.github.io/mds/algebra-exponentials.html#def-logarithm) of the [expected value](expectation.llms.md#def-expectation) of a [power](https://morrison-lab.github.io/mds/algebra-basics.html#def-power) of the [ratio](https://morrison-lab.github.io/mds/algebra-sums.html#def-ratio) $p(X) / q(X)$ [\[5\]](#ref-vanerven2014renyi), [\[6\]](#ref-wikipedia_r_nyi_divergence):
>
> $${D_{\alpha}\mathopen{}\left(p \,\Vert\, q\right)\mathclose{}} \stackrel{\text{def}}{=}\frac{1}{\alpha - 1} \log {\mathbb{E}_{X \sim p}\mathopen{}\left[\mathopen{}\left(\frac{p(X)}{q(X)}\right)\mathclose{}^{\alpha - 1}\right]\mathclose{}}
> \tag{20}$$

> **NOTE:**
>
> **Example 10 (Rényi divergences of two coins)**
>
> Take the fair coin $p = (\tfrac{1}{2}, \tfrac{1}{2})$ and the biased coin $q = (\tfrac{9}{10}, \tfrac{1}{10})$ of [Example 1](#exm-divergence-kl). With [logarithms](https://morrison-lab.github.io/mds/algebra-exponentials.html#def-logarithm) to [base](https://morrison-lab.github.io/mds/algebra-basics.html#def-power-base) 2, the [Rényi divergence](#def-renyi-divergence) of order $2$ is:
>
> $$\begin{aligned}
> {D_{2}\mathopen{}\left(p \,\Vert\, q\right)\mathclose{}}
> &= \frac{1}{2 - 1} \log_2 {\mathbb{E}_{X \sim p}\mathopen{}\left[\frac{p(X)}{q(X)}\right]\mathclose{}}
> && \text{(}\href{#def-renyi-divergence}{\text{Definition~4}}\text{)} \\
> &= \log_2 {\mathbb{E}_{X \sim p}\mathopen{}\left[\frac{p(X)}{q(X)}\right]\mathclose{}}
> && \text{(} 2 - 1 = 1 \text{)} \\
> &= \log_2 \mathopen{}\left(\frac{1}{2} \cdot\frac{1/2}{9/10} + \frac{1}{2} \cdot\frac{1/2}{1/10}\right)\mathclose{}
> && \text{(} p \text{ gives each side } 1/2 \text{)} \\
> &= \log_2 \frac{25}{9}
> && \text{(add the fractions)} \\
> &\approx 1.474
> && \text{(evaluate)}
> \end{aligned}
> \tag{21}$$
>
> The Rényi divergence of order $\tfrac{1}{2}$ is:
>
> $$\begin{aligned}
> {D_{1/2}\mathopen{}\left(p \,\Vert\, q\right)\mathclose{}}
> &= \frac{1}{1/2 - 1} \log_2 {\mathbb{E}_{X \sim p}\mathopen{}\left[\mathopen{}\left(\frac{p(X)}{q(X)}\right)\mathclose{}^{-1/2}\right]\mathclose{}}
> && \text{(}\href{#def-renyi-divergence}{\text{Definition~4}}\text{)} \\
> &= -2 \log_2 {\mathbb{E}_{X \sim p}\mathopen{}\left[\mathopen{}\left(\frac{p(X)}{q(X)}\right)\mathclose{}^{-1/2}\right]\mathclose{}}
> && \text{(} 1/2 - 1 = -1/2 \text{)} \\
> &= -2 \log_2 {\mathbb{E}_{X \sim p}\mathopen{}\left[\sqrt{\frac{q(X)}{p(X)}}\right]\mathclose{}}
> && \text{(} u^{-1/2} = \sqrt{1/u} \text{)} \\
> &= -2 \log_2 \mathopen{}\left(\frac{1}{2} \sqrt{\frac{9/10}{1/2}} + \frac{1}{2} \sqrt{\frac{1/10}{1/2}}\right)\mathclose{}
> && \text{(} p \text{ gives each side } 1/2 \text{)} \\
> &\approx 0.322
> && \text{(evaluate)}
> \end{aligned}
> \tag{22}$$
>
> [Figure 3](#fig-renyi-divergence-coins) shows the Rényi divergence of the two coins at every order from $0.05$ to $4$. Near order $1$, where the [denominator](https://morrison-lab.github.io/mds/algebra-sums.html#def-denominator) in the [definition](https://morrison-lab.github.io/mcs/chapters/direct-proof.html#def-definition) is near zero, the curve passes close to $0.737$, the [KL divergence](cross-entropy.llms.md#def-kl-divergence) ${{D_{\mathrm{KL}}}\mathopen{}\left(p \,\Vert\, q\right)\mathclose{}}$ of the same coins.
>
> Show code
>
> ``` downlit
> rd_orders <- seq(0.05, 4, by = 0.01)
> rd_curve <- tibble::tibble(Order = rd_orders) |>
>   dplyr::filter(abs(Order - 1) > 0.001) |>
>   dplyr::mutate(
>     heads_term = 0.5^Order * 0.9^(1 - Order),
>     tails_term = 0.5^Order * 0.1^(1 - Order),
>     `Divergence (bits)` = log2(heads_term + tails_term) / (Order - 1)
>   )
> rd_examples <- rd_curve |>
>   dplyr::filter(abs(Order - 0.5) < 0.001 | abs(Order - 2) < 0.001)
> rd_kl_value <- 0.5 * log2(0.5 / 0.9) + 0.5 * log2(0.5 / 0.1)
> rd_kl <- tibble::tribble(
>   ~Order, ~`Divergence (bits)`,
>   1, rd_kl_value
> )
>
> rd_curve |>
>   ggplot2::ggplot() +
>   ggplot2::aes(x = Order, y = `Divergence (bits)`) +
>   ggplot2::geom_line(color = "steelblue", linewidth = 1) +
>   ggplot2::geom_point(data = rd_examples, color = "firebrick", size = 3) +
>   ggplot2::geom_point(
>     data = rd_kl,
>     shape = "circle filled",
>     fill = "white",
>     color = "firebrick",
>     size = 3
>   )
> ```
>
> > **NOTE:**
> >
> > [![A curve that rises from near 0 at order 0.05 to about 2 at order 4, steeply at first and then more slowly. Filled points mark 0.32 at order one half and 1.47 at order 2, and an open circle on the curve marks 0.74 at order 1.](divergences_files/figure-html/fig-renyi-divergence-coins-1.png)](divergences_files/figure-html/fig-renyi-divergence-coins-1.png "Figure 3: The Rényi divergence of a coin that lands heads with probability 0.9 from a fair coin, at each order. The two filled points are orders 1/2 and 2. The open circle at order 1 is the KL divergence, 0.737.")
> >
> > Figure 3: The Rényi divergence of a coin that lands heads with probability 0.9 from a fair coin, at each order. The two filled points are orders 1/2 and 2. The open circle at order 1 is the KL divergence, 0.737.

> **NOTE:**
>
> **Theorem 5 (The Rényi divergence of two mass functions is a multiple of the logarithm of a sum of products of powers)**
>
> Let $\alpha$ be a positive number other than $1$. Let $p$ and $q$ be [probability mass functions](random-variables.llms.md#def-pmf) on ${\mathopen{}\left\{1, \ldots, K\right\}\mathclose{}}$, whose values $p_k = p(k)$ and $q_k = q(k)$ are all positive. The [Rényi divergence](#def-renyi-divergence) of order $\alpha$ of $q$ from $p$ is $1 / (\alpha - 1)$ times the [logarithm](https://morrison-lab.github.io/mds/algebra-exponentials.html#def-logarithm) of a [sum](https://morrison-lab.github.io/mds/algebra-sums.html#def-summation), and each term of the sum is $p_k$ to the [power](https://morrison-lab.github.io/mds/algebra-basics.html#def-power) $\alpha$ times $q_k$ to the power $1 - \alpha$:
>
> $${D_{\alpha}\mathopen{}\left(p \,\Vert\, q\right)\mathclose{}} = \frac{1}{\alpha - 1} \log \sum_{k=1}^{K} p_k^{\alpha} \, q_k^{1 - \alpha}
> \tag{23}$$

> **NOTE:**
>
> *Proof*. Let $X$ be a [random variable](random-variables.llms.md#def-random-variable) with [mass function](random-variables.llms.md#def-pmf) $p$. The [law of the unconscious statistician](expectation.llms.md#thm-lotus) (LOTUS) gives the [expectation](expectation.llms.md#def-expectation) in the [definition of the Rényi divergence](#def-renyi-divergence):
>
> $$\begin{aligned}
> {\mathbb{E}_{X \sim p}\mathopen{}\left[\mathopen{}\left(\frac{p(X)}{q(X)}\right)\mathclose{}^{\alpha - 1}\right]\mathclose{}}
> &= \sum_{k=1}^{K} p_k \mathopen{}\left(\frac{p_k}{q_k}\right)\mathclose{}^{\alpha - 1}
> && \text{(LOTUS)} \\
> &= \sum_{k=1}^{K} p_k \, p_k^{\alpha - 1} \, q_k^{-(\alpha - 1)}
> && \text{(power of a ratio)} \\
> &= \sum_{k=1}^{K} p_k^{\alpha} \, q_k^{-(\alpha - 1)}
> && \text{(add the exponents of } p_k \text{)} \\
> &= \sum_{k=1}^{K} p_k^{\alpha} \, q_k^{1 - \alpha}
> && \text{(} -(\alpha - 1) = 1 - \alpha \text{)}
> \end{aligned}
> \tag{24}$$
>
> Writing this [sum](https://morrison-lab.github.io/mds/algebra-sums.html#def-summation) in place of the expectation in [Equation 20](#eq-renyi-divergence) gives [Equation 23](#eq-renyi-divergence-discrete).

> **NOTE:**
>
> **Example 11 (Rényi divergence of two mass functions on three outcomes)**
>
> Let $p = (\tfrac{1}{2}, \tfrac{1}{4}, \tfrac{1}{4})$ and $q = (\tfrac{1}{4}, \tfrac{1}{2}, \tfrac{1}{4})$, the [mass functions](random-variables.llms.md#def-pmf) of [Exercise: Cross-entropy of two mass functions from the definition](cross-entropy.llms.md#exr-cross-entropy-numeric-definition). With [logarithms](https://morrison-lab.github.io/mds/algebra-exponentials.html#def-logarithm) to [base](https://morrison-lab.github.io/mds/algebra-basics.html#def-power-base) 2, the [Rényi divergence](#def-renyi-divergence) of order $2$ is:
>
> $$\begin{aligned}
> &{D_{2}\mathopen{}\left(p \,\Vert\, q\right)\mathclose{}} \\
> &= \frac{1}{2 - 1} \log_2 \mathopen{}\left(\frac{(1/2)^2}{1/4} + \frac{(1/4)^2}{1/2} + \frac{(1/4)^2}{1/4}\right)\mathclose{}
> && \text{(}\href{#thm-renyi-divergence-discrete}{\text{Theorem~5}}\text{)} \\
> &= \log_2 \mathopen{}\left(1 + \frac{1}{8} + \frac{1}{4}\right)\mathclose{}
> && \text{(simplify each fraction)} \\
> &= \log_2 \frac{11}{8}
> && \text{(add)} \\
> &\approx 0.459
> && \text{(evaluate)}
> \end{aligned}
> \tag{25}$$

> **NOTE:**
>
> **Exercise 6 (Rényi divergence of two coins as its order approaches one)**
>
> The [denominator](https://morrison-lab.github.io/mds/algebra-sums.html#def-denominator) of the [Rényi divergence](#def-renyi-divergence) is $\alpha - 1$, so it has no value at order $1$. Take the two coins of [Example 10](#exm-renyi-divergence-coins), and use the [natural logarithm](https://morrison-lab.github.io/mds/algebra-exponentials.html#def-natural-log).
>
> Find the [limit](https://morrison-lab.github.io/mds/calculus-derivatives.html#def-limit) of their Rényi divergence as the order $\alpha$ approaches $1$.
>
> > **TIP:**
> >
> > Show that the [limit](https://morrison-lab.github.io/mds/calculus-derivatives.html#def-limit) is the [derivative](https://morrison-lab.github.io/mds/calculus-derivatives.html#def-derivative), at $\alpha = 1$, of the [logarithm](https://morrison-lab.github.io/mds/algebra-exponentials.html#def-natural-log) in the [definition](https://morrison-lab.github.io/mcs/chapters/direct-proof.html#def-definition).

> **NOTE:**
>
> *Solution 6*.
>
> Let $s(\alpha)$ be the [sum](https://morrison-lab.github.io/mds/algebra-sums.html#def-summation) inside the [logarithm](https://morrison-lab.github.io/mds/algebra-exponentials.html#def-natural-log) in [Theorem 5](#thm-renyi-divergence-discrete), for the two coins, and let $g(\alpha) = \log s(\alpha)$:
>
> $$s(\alpha) = \mathopen{}\left(\tfrac{1}{2}\right)\mathclose{}^{\alpha} \mathopen{}\left(\tfrac{9}{10}\right)\mathclose{}^{1 - \alpha} + \mathopen{}\left(\tfrac{1}{2}\right)\mathclose{}^{\alpha} \mathopen{}\left(\tfrac{1}{10}\right)\mathclose{}^{1 - \alpha}
> \tag{26}$$
>
> At $\alpha = 1$, the [exponents](https://morrison-lab.github.io/mds/algebra-basics.html#def-power-exponent) $1 - \alpha$ are $0$, so:
>
> $$\begin{aligned}
> g(1)
> &= \log \mathopen{}\left(\tfrac{1}{2} + \tfrac{1}{2}\right)\mathclose{}
> && \text{(substitute } \alpha = 1 \text{)} \\
> &= 0
> && \text{(logarithm of one)}
> \end{aligned}
> \tag{27}$$
>
> A product $u^{\alpha} v^{1 - \alpha}$ of [powers](https://morrison-lab.github.io/mds/algebra-basics.html#def-power) of two positive numbers has the [derivative](https://morrison-lab.github.io/mds/calculus-derivatives.html#def-derivative) $u^{\alpha} v^{1 - \alpha} \log \frac{u}{v}$, so:
>
> $$s'(\alpha) = \mathopen{}\left(\tfrac{1}{2}\right)\mathclose{}^{\alpha} \mathopen{}\left(\tfrac{9}{10}\right)\mathclose{}^{1 - \alpha} \log \tfrac{5}{9} + \mathopen{}\left(\tfrac{1}{2}\right)\mathclose{}^{\alpha} \mathopen{}\left(\tfrac{1}{10}\right)\mathclose{}^{1 - \alpha} \log 5
> \tag{28}$$
>
> Then:
>
> $$\begin{aligned}
> \lim_{\alpha \to 1} {D_{\alpha}\mathopen{}\left(p \,\Vert\, q\right)\mathclose{}}
> &= \lim_{\alpha \to 1} \frac{g(\alpha)}{\alpha - 1}
> && \text{(}\href{#thm-renyi-divergence-discrete}{\text{Theorem~5}}\text{)} \\
> &= \lim_{\alpha \to 1} \frac{g(\alpha) - g(1)}{\alpha - 1}
> && \text{(}\href{#eq-renyi-divergence-order-one-zero}{\text{Equation~27}}\text{)} \\
> &= g'(1)
> && \text{(definition of the derivative)} \\
> &= \frac{s'(1)}{s(1)}
> && \text{(chain rule)} \\
> &= \frac{\frac{1}{2} \log \frac{5}{9} + \frac{1}{2} \log 5}{1}
> && \text{(}\href{#eq-renyi-divergence-order-one-derivative}{\text{Equation~28}}\text{)} \\
> &\approx 0.511
> && \text{(evaluate)}
> \end{aligned}
> \tag{29}$$
>
> Dividing by $\log 2$ changes $0.511$ [nats](https://morrison-lab.github.io/itds/entropy.html#def-nat) to $0.737$ [bits](https://morrison-lab.github.io/itds/entropy.html#def-bit), the height of the open [circle](https://morrison-lab.github.io/lads/linear-algebra-orthogonality.html#def-circle) in [Figure 3](#fig-renyi-divergence-coins).

> **NOTE:**
>
> **Theorem 6 (The Rényi divergence approaches the KL divergence as its order approaches one)**
>
> Let $p$ and $q$ be [probability mass functions](random-variables.llms.md#def-pmf) on ${\mathopen{}\left\{1, \ldots, K\right\}\mathclose{}}$, all of whose values $p_k$ and $q_k$ are positive. The [limit](https://morrison-lab.github.io/mds/calculus-derivatives.html#def-limit) of the [Rényi divergence](#def-renyi-divergence) of $q$ from $p$, as its order approaches $1$, is the [KL divergence](cross-entropy.llms.md#def-kl-divergence):
>
> $$\lim_{\alpha \to 1} {D_{\alpha}\mathopen{}\left(p \,\Vert\, q\right)\mathclose{}} = {{D_{\mathrm{KL}}}\mathopen{}\left(p \,\Vert\, q\right)\mathclose{}}
> \tag{30}$$

> **NOTE:**
>
> *Proof*. Changing the [base](https://morrison-lab.github.io/mds/algebra-basics.html#def-power-base) of the [logarithm](https://morrison-lab.github.io/mds/algebra-exponentials.html#def-logarithm) multiplies both sides of [Equation 30](#eq-renyi-divergence-limit) by the same number, so take [natural logarithms](https://morrison-lab.github.io/mds/algebra-exponentials.html#def-natural-log). Let $t_k(\alpha) = p_k^{\alpha} \, q_k^{1 - \alpha}$ be the term of [outcome](probability-basics.llms.md#def-experiment-outcome) $k$, let $s(\alpha) = \sum_{k=1}^{K} t_k(\alpha)$ be the [sum](https://morrison-lab.github.io/mds/algebra-sums.html#def-summation) of the terms, and let $g(\alpha) = \log s(\alpha)$. At $\alpha = 1$, each factor $q_k^{1 - \alpha}$ is $1$, so:
>
> $$\begin{aligned}
> s(1)
> &= \sum_{k=1}^{K} p_k
> && \text{(substitute } \alpha = 1 \text{)} \\
> &= 1
> && \text{(} p \text{ sums to one)}
> \end{aligned}
> \tag{31}$$
>
> Therefore:
>
> $$g(1) = \log 1 = 0
> \tag{32}$$
>
> The [derivative](https://morrison-lab.github.io/mds/calculus-derivatives.html#def-derivative) of $g$ is:
>
> $$\begin{aligned}
> g'(\alpha)
> &= \frac{s'(\alpha)}{s(\alpha)}
> && \text{(chain rule)} \\
> &= \frac{1}{s(\alpha)} \sum_{k=1}^{K} t_k'(\alpha)
> && \text{(derivative of a sum)} \\
> &= \frac{1}{s(\alpha)} \sum_{k=1}^{K} p_k^{\alpha} \, q_k^{1 - \alpha} \mathopen{}\left(\log p_k - \log q_k\right)\mathclose{}
> && \text{(product rule)} \\
> &= \frac{1}{s(\alpha)} \sum_{k=1}^{K} p_k^{\alpha} \, q_k^{1 - \alpha} \log \frac{p_k}{q_k}
> && \text{(difference of logarithms)}
> \end{aligned}
> \tag{33}$$
>
> So:
>
> $$\begin{aligned}
> \lim_{\alpha \to 1} {D_{\alpha}\mathopen{}\left(p \,\Vert\, q\right)\mathclose{}}
> &= \lim_{\alpha \to 1} \frac{g(\alpha)}{\alpha - 1}
> && \text{(}\href{#thm-renyi-divergence-discrete}{\text{Theorem~5}}\text{)} \\
> &= \lim_{\alpha \to 1} \frac{g(\alpha) - g(1)}{\alpha - 1}
> && \text{(}\href{#eq-renyi-divergence-limit-zero}{\text{Equation~32}}\text{)} \\
> &= g'(1)
> && \text{(definition of the derivative)} \\
> &= \sum_{k=1}^{K} p_k \log \frac{p_k}{q_k}
> && \text{(}\href{#eq-renyi-divergence-limit-derivative}{\text{Equation~33}}\text{, with } s(1) = 1 \text{)} \\
> &= {{D_{\mathrm{KL}}}\mathopen{}\left(p \,\Vert\, q\right)\mathclose{}}
> && \text{(KL divergence of two mass functions)}
> \end{aligned}
> \tag{34}$$
>
> The last equality is [Theorem: KL divergence of two mass functions](cross-entropy.llms.md#thm-kl-divergence-discrete).

> **NOTE:**
>
> **Example 12 (Rényi divergences of two coins at orders near one)**
>
> For the two coins of [Example 10](#exm-renyi-divergence-coins), in [bits](https://morrison-lab.github.io/itds/entropy.html#def-bit), the [Rényi divergences](#def-renyi-divergence) at two orders near $1$ are:
>
> $$\begin{aligned}
> {D_{0.99}\mathopen{}\left(p \,\Vert\, q\right)\mathclose{}} &\approx 0.728
> \\
> {D_{1.01}\mathopen{}\left(p \,\Vert\, q\right)\mathclose{}} &\approx 0.746
> \end{aligned}
> \tag{35}$$
>
> The [KL divergence](cross-entropy.llms.md#def-kl-divergence) of the same coins, ${{D_{\mathrm{KL}}}\mathopen{}\left(p \,\Vert\, q\right)\mathclose{}} \approx 0.737$, is between them, as [Theorem 6](#thm-renyi-divergence-limit) leads us to expect. In [Figure 3](#fig-renyi-divergence-coins), it is the open [circle](https://morrison-lab.github.io/lads/linear-algebra-orthogonality.html#def-circle) on the curve.

# 5 Bregman divergence

> **NOTE:**
>
> **Definition 5 (Bregman divergence)**
>
> Let $g$ be a [differentiable](https://morrison-lab.github.io/mds/calculus-derivatives.html#def-differentiable), [strictly convex function](https://morrison-lab.github.io/mds/algebra-convexity.html#def-strictly-convex) on a [convex set](https://morrison-lab.github.io/vcods/optimization-convex-sets.html#def-convex-set) of [vectors](https://morrison-lab.github.io/lads/linear-algebra-vectors.html#def-real-coordinate-space), and let $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}$ and $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{y}}\vphantom{y}}$ be two vectors in that [set](https://morrison-lab.github.io/mcs/chapters/sets.html#def-set). The **Bregman divergence** of $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{y}}\vphantom{y}}$ from $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}$ that $g$ generates is the height of $g$ at $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}$ above its [linear approximation](https://morrison-lab.github.io/vcods/vector-calculus-gradients.html#def-linear-approximation-vector) around $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{y}}\vphantom{y}}$ [\[7\]](#ref-banerjee2005clustering), [\[8\]](#ref-wikipedia_bregman_divergence):
>
> $${D_{g}\mathopen{}\left(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}, \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{y}}\vphantom{y}}\right)\mathclose{}} \stackrel{\text{def}}{=}{g\mathopen{}\left(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}\right)\mathclose{}} - {g\mathopen{}\left(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{y}}\vphantom{y}}\right)\mathclose{}} - {(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}- \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{y}}\vphantom{y}})}^{\top} \nabla g\mathopen{}\left(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{y}}\vphantom{y}}\right)\mathclose{}
> \tag{36}$$
>
> where $\nabla g\mathopen{}\left(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{y}}\vphantom{y}}\right)\mathclose{}$ is the [gradient](https://morrison-lab.github.io/vcods/vector-calculus-gradients.html#def-vector-derivative) of $g$ at $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{y}}\vphantom{y}}$.

> **NOTE:**
>
> **Example 13 (Bregman divergence generated by the square of a number)**
>
> Let ${g\mathopen{}\left(x\right)\mathclose{}} = x^2$, a [function](https://morrison-lab.github.io/mcs/chapters/functions.html#def-function) of one number. Its [derivative](https://morrison-lab.github.io/mds/calculus-derivatives.html#def-derivative) at $y$ is $2y$. The [Bregman divergence](#def-bregman-divergence) of $y = 1$ from $x = 3$ is:
>
> $$\begin{aligned}
> {D_{g}\mathopen{}\left(3, 1\right)\mathclose{}}
> &= 3^2 - 1^2 - (3 - 1) \cdot 2 \cdot 1
> && \text{(}\href{#def-bregman-divergence}{\text{Definition~5}}\text{)} \\
> &= 9 - 1 - 4
> && \text{(multiply)} \\
> &= 4
> && \text{(subtract)}
> \end{aligned}
> \tag{37}$$
>
> [Figure 4](#fig-bregman-divergence-square) draws it as the gap between the curve and its [tangent line](https://morrison-lab.github.io/mds/calculus-derivatives.html#def-tangent-line).
>
> Show code
>
> ``` downlit
> bs_inputs <- seq(-1, 3.5, length.out = 200)
> bs_curves <- tibble::tibble(Input = bs_inputs) |>
>   dplyr::mutate(
>     `square function` = Input^2,
>     `tangent line at 1` = 1 + 2 * (Input - 1)
>   ) |>
>   tidyr::pivot_longer(-Input, names_to = "Curve", values_to = "Height")
> bs_points <- tibble::tribble(
>   ~Input, ~Height,
>   1, 1,
>   3, 5,
>   3, 9
> )
> bs_curve_aes <- ggplot2::aes(color = Curve)
>
> bs_curves |>
>   ggplot2::ggplot() +
>   ggplot2::aes(x = Input, y = Height) +
>   ggplot2::geom_line(bs_curve_aes, linewidth = 1) +
>   ggplot2::geom_point(data = bs_points, size = 2.5) +
>   ggplot2::annotate(
>     "segment",
>     x = 3,
>     xend = 3,
>     y = 5,
>     yend = 9,
>     linetype = "dashed"
>   ) +
>   ggplot2::annotate("text", x = 3.15, y = 7, label = "4") +
>   ggplot2::labs(color = NULL) +
>   ggplot2::theme(legend.position = "bottom")
> ```
>
> > **NOTE:**
> >
> > [![A parabola with a straight line that touches it at the point (1, 1). Farther right, where the input is 3, a dashed vertical segment runs from the line, at height 5, up to the parabola, at height 9.](divergences_files/figure-html/fig-bregman-divergence-square-1.png)](divergences_files/figure-html/fig-bregman-divergence-square-1.png "Figure 4: The square function and its tangent line at 1. The dashed segment at 3 has length 4, the Bregman divergence of 1 from 3.")
> >
> > Figure 4: The square function and its tangent line at 1. The dashed segment at 3 has length 4, the Bregman divergence of 1 from 3.

> **NOTE:**
>
> **Exercise 7 (Bregman divergence generated by the square, between any two numbers)**
>
> Let ${g\mathopen{}\left(x\right)\mathclose{}} = x^2$, as in [Example 13](#exm-bregman-divergence-square), and let $x$ and $y$ be any two numbers.
>
> Express the [Bregman divergence](#def-bregman-divergence) ${D_{g}\mathopen{}\left(x, y\right)\mathclose{}}$ in terms of $x - y$.

> **NOTE:**
>
> *Solution 7*.
>
> $$\begin{aligned}
> {D_{g}\mathopen{}\left(x, y\right)\mathclose{}}
> &= x^2 - y^2 - (x - y) \cdot 2y
> && \text{(}\href{#def-bregman-divergence}{\text{Definition~5}}\text{)} \\
> &= x^2 - y^2 - 2xy + 2y^2
> && \text{(multiply out)} \\
> &= x^2 - 2xy + y^2
> && \text{(add the } y^2 \text{ terms)} \\
> &= (x - y)^2
> && \text{(factor)}
> \end{aligned}
> \tag{38}$$
>
> In [Example 13](#exm-bregman-divergence-square), $x - y$ is $2$, and its [square](https://morrison-lab.github.io/mds/algebra-basics.html#def-square) is the $4$ found there.

> **NOTE:**
>
> **Theorem 7 (The squared Euclidean distance is a Bregman divergence)**
>
> Let ${g\mathopen{}\left(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}\right)\mathclose{}} = {\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}}^{\top} \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}$ for every [vector](https://morrison-lab.github.io/lads/linear-algebra-vectors.html#def-real-coordinate-space) $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}$ in $\mathbb{R}^d$. The [Bregman divergence](#def-bregman-divergence) that $g$ generates is the squared [Euclidean distance](https://morrison-lab.github.io/lads/linear-algebra-orthogonality.html#def-euclidean-distance):
>
> $${D_{g}\mathopen{}\left(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}, \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{y}}\vphantom{y}}\right)\mathclose{}} = {(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}- \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{y}}\vphantom{y}})}^{\top} (\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}- \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{y}}\vphantom{y}})
> \tag{39}$$

> **NOTE:**
>
> *Proof*. First, $g$ is [strictly convex](https://morrison-lab.github.io/mds/algebra-convexity.html#def-strictly-convex). For two different [vectors](https://morrison-lab.github.io/lads/linear-algebra-vectors.html#def-real-coordinate-space) $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}$ and $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{y}}\vphantom{y}}$ and a number $t$ [strictly](https://morrison-lab.github.io/mds/algebra-basics.html#def-strict-inequality) between $0$ and $1$, let $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{z}}\vphantom{z}}= t \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}+ (1 - t) \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{y}}\vphantom{y}}$. Then:
>
> $$\begin{aligned}
> &t \, {g\mathopen{}\left(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}\right)\mathclose{}} + (1 - t) \, {g\mathopen{}\left(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{y}}\vphantom{y}}\right)\mathclose{}} - {g\mathopen{}\left(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{z}}\vphantom{z}}\right)\mathclose{}}
> && \\
> &= t \, {\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}}^{\top} \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}} + (1 - t) \, {\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{y}}\vphantom{y}}}^{\top} \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{y}}\vphantom{y}} - {\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{z}}\vphantom{z}}}^{\top} \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{z}}\vphantom{z}}
> && \text{(definition of } g\text{)} \\
> &= (t - t^2) \, {\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}}^{\top} \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}} - 2t(1 - t) \, {\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}}^{\top} \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{y}}\vphantom{y}}
> && \text{(multiply out } {\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{z}}\vphantom{z}}}^{\top} \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{z}}\vphantom{z}} \text{)} \\
> &\quad + (1 - t - (1 - t)^2) \, {\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{y}}\vphantom{y}}}^{\top} \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{y}}\vphantom{y}} \\
> &= t(1 - t) \mathopen{}\left({\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}}^{\top} \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}} - 2 {\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}}^{\top} \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{y}}\vphantom{y}} + {\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{y}}\vphantom{y}}}^{\top} \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{y}}\vphantom{y}}\right)\mathclose{}
> && \text{(factor out } t(1 - t) \text{)} \\
> &= t(1 - t) \, {(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}- \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{y}}\vphantom{y}})}^{\top} (\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}- \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{y}}\vphantom{y}})
> && \text{(factor)} \\
> &> 0
> && \text{(} \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}\ne \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{y}}\vphantom{y}}\text{)}
> \end{aligned}
> \tag{40}$$
>
> Second, the [gradient](https://morrison-lab.github.io/vcods/vector-calculus-gradients.html#def-vector-derivative) of $g$ at $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{y}}\vphantom{y}}$ is $2\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{y}}\vphantom{y}}$, so:
>
> $$\begin{aligned}
> {D_{g}\mathopen{}\left(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}, \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{y}}\vphantom{y}}\right)\mathclose{}}
> &= {\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}}^{\top} \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}} - {\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{y}}\vphantom{y}}}^{\top} \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{y}}\vphantom{y}} - {(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}- \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{y}}\vphantom{y}})}^{\top} (2\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{y}}\vphantom{y}})
> && \text{(}\href{#def-bregman-divergence}{\text{Definition~5}}\text{)} \\
> &= {\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}}^{\top} \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}} - {\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{y}}\vphantom{y}}}^{\top} \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{y}}\vphantom{y}} - 2 {\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}}^{\top} \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{y}}\vphantom{y}} + 2 {\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{y}}\vphantom{y}}}^{\top} \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{y}}\vphantom{y}}
> && \text{(multiply out)} \\
> &= {\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}}^{\top} \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}} - 2 {\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}}^{\top} \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{y}}\vphantom{y}} + {\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{y}}\vphantom{y}}}^{\top} \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{y}}\vphantom{y}}
> && \text{(add the } {\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{y}}\vphantom{y}}}^{\top} \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{y}}\vphantom{y}} \text{ terms)} \\
> &= {(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}- \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{y}}\vphantom{y}})}^{\top} (\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}- \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{y}}\vphantom{y}})
> && \text{(factor)}
> \end{aligned}
> \tag{41}$$

> **NOTE:**
>
> **Example 14 (Squared distance between two coins)**
>
> Take the fair coin $p = (\tfrac{1}{2}, \tfrac{1}{2})$ and the biased coin $q = (\tfrac{9}{10}, \tfrac{1}{10})$ of [Example 1](#exm-divergence-kl) as [vectors](https://morrison-lab.github.io/lads/linear-algebra-vectors.html#def-real-coordinate-space). With ${g\mathopen{}\left(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}\right)\mathclose{}} = {\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}}^{\top} \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}$, their [Bregman divergence](#def-bregman-divergence) is:
>
> $$\begin{aligned}
> {D_{g}\mathopen{}\left(p, q\right)\mathclose{}}
> &= \mathopen{}\left(\tfrac{1}{2} - \tfrac{9}{10}\right)\mathclose{}^2 + \mathopen{}\left(\tfrac{1}{2} - \tfrac{1}{10}\right)\mathclose{}^2
> && \text{(}\href{#thm-bregman-divergence-norm}{\text{Theorem~7}}\text{)} \\
> &= 0.16 + 0.16
> && \text{(square each difference)} \\
> &= 0.32
> && \text{(add)}
> \end{aligned}
> \tag{42}$$
>
> [Figure 5](#fig-bregman-divergence-norm-coins) draws the two coins as [points](https://morrison-lab.github.io/lads/linear-algebra-vectors.html#def-real-coordinate-space).
>
> Show code
>
> ``` downlit
> bn_coins <- tibble::tribble(
>   ~`Probability of heads`, ~`Probability of tails`, ~Coin,
>   0.5, 0.5, "fair coin p",
>   0.9, 0.1, "biased coin q"
> )
> bn_corner <- tibble::tribble(
>   ~`Probability of heads`, ~`Probability of tails`,
>   0.5, 0.5,
>   0.5, 0.1,
>   0.9, 0.1
> )
> bn_label_aes <- ggplot2::aes(label = Coin)
>
> bn_coins |>
>   ggplot2::ggplot() +
>   ggplot2::aes(x = `Probability of heads`, y = `Probability of tails`) +
>   ggplot2::geom_path(data = bn_corner, linetype = "dashed") +
>   ggplot2::geom_line(linewidth = 1, color = "steelblue") +
>   ggplot2::geom_point(size = 3, color = "firebrick") +
>   ggplot2::geom_text(bn_label_aes, vjust = -1, hjust = 0) +
>   ggplot2::annotate("text", x = 0.42, y = 0.3, label = "0.4") +
>   ggplot2::annotate("text", x = 0.7, y = 0.06, label = "0.4") +
>   ggplot2::expand_limits(x = 0, y = 0) +
>   ggplot2::expand_limits(x = 1.2, y = 1) +
>   ggplot2::coord_equal()
> ```
>
> > **NOTE:**
> >
> > [![A right triangle. Its long side joins the fair coin, at (0.5, 0.5), to the biased coin, at (0.9, 0.1), below and to the right. One leg is vertical and the other horizontal, both labeled 0.4.](divergences_files/figure-html/fig-bregman-divergence-norm-coins-1.png)](divergences_files/figure-html/fig-bregman-divergence-norm-coins-1.png "Figure 5: Two coins as points, with each coin’s two probabilities as coordinates. Each dashed leg has length 0.4, so the squared length of the solid segment is 0.16 + 0.16 = 0.32.")
> >
> > Figure 5: Two coins as points, with each coin’s two probabilities as coordinates. Each dashed leg has length 0.4, so the squared length of the solid segment is 0.16 + 0.16 = 0.32.

> **NOTE:**
>
> **Exercise 8 (Bregman divergence of two coins, generated by the negative entropy)**
>
> For a [mass function](random-variables.llms.md#def-pmf) $p$ with two positive values, let ${g\mathopen{}\left(p\right)\mathclose{}} = p_1 \log p_1 + p_2 \log p_2$, the negative [entropy](entropy.llms.md#def-entropy) of $p$, with the [natural logarithm](https://morrison-lab.github.io/mds/algebra-exponentials.html#def-natural-log). Its [partial derivative](https://morrison-lab.github.io/vcods/vector-calculus-gradients.html#def-partial-derivative) with respect to $p_k$ is $\log p_k + 1$. Take the two coins of [Example 14](#exm-bregman-divergence-norm-coins).
>
> Calculate the [Bregman divergence](#def-bregman-divergence) ${D_{g}\mathopen{}\left(p, q\right)\mathclose{}}$ from its [definition](https://morrison-lab.github.io/mcs/chapters/direct-proof.html#def-definition).

> **NOTE:**
>
> *Solution 8*.
>
> By the [definition](https://morrison-lab.github.io/mcs/chapters/direct-proof.html#def-definition) of the [Bregman divergence](#def-bregman-divergence), we need $g$ and its [gradient](https://morrison-lab.github.io/vcods/vector-calculus-gradients.html#def-vector-derivative) at the coins. At the two coins, $g$ is:
>
> $$\begin{aligned}
> {g\mathopen{}\left(p\right)\mathclose{}}
> &= \tfrac{1}{2} \log \tfrac{1}{2} + \tfrac{1}{2} \log \tfrac{1}{2}
> \approx -0.6931
> \\
> {g\mathopen{}\left(q\right)\mathclose{}}
> &= \tfrac{9}{10} \log \tfrac{9}{10} + \tfrac{1}{10} \log \tfrac{1}{10}
> \approx -0.3251
> \end{aligned}
> \tag{43}$$
>
> The term with the gradient is:
>
> $$\begin{aligned}
> &{(p - q)}^{\top} \nabla g\mathopen{}\left(q\right)\mathclose{} \\
> &= -\tfrac{4}{10} \mathopen{}\left(\log \tfrac{9}{10} + 1\right)\mathclose{} + \tfrac{4}{10} \mathopen{}\left(\log \tfrac{1}{10} + 1\right)\mathclose{}
> && \text{(substitute)} \\
> &= -\tfrac{4}{10} \log 9
> && \text{(difference of logarithms)} \\
> &\approx -0.8789
> && \text{(evaluate)}
> \end{aligned}
> \tag{44}$$
>
> So:
>
> $$\begin{aligned}
> {D_{g}\mathopen{}\left(p, q\right)\mathclose{}}
> &\approx -0.6931 - (-0.3251) - (-0.8789)
> && \text{(}\href{#def-bregman-divergence}{\text{Definition~5}}\text{)} \\
> &\approx 0.511
> && \text{(add)}
> \end{aligned}
> \tag{45}$$
>
> This number is the [KL divergence](cross-entropy.llms.md#def-kl-divergence) of the two coins in [nats](https://morrison-lab.github.io/itds/entropy.html#def-nat), from [Solution 6](#sol-renyi-divergence-order-one).

> **NOTE:**
>
> **Theorem 8 (The KL divergence is the Bregman divergence that the negative entropy generates)**
>
> For [vectors](https://morrison-lab.github.io/lads/linear-algebra-vectors.html#def-real-coordinate-space) $p$ with $K$ positive entries, let ${g\mathopen{}\left(p\right)\mathclose{}} = \sum_{k=1}^{K} p_k \log p_k$, with the [natural logarithm](https://morrison-lab.github.io/mds/algebra-exponentials.html#def-natural-log). When $p$ is a [probability mass function](random-variables.llms.md#def-pmf), ${g\mathopen{}\left(p\right)\mathclose{}}$ is its negative [entropy](entropy.llms.md#def-entropy). For two such [mass functions](random-variables.llms.md#def-pmf) $p$ and $q$, the [Bregman divergence](#def-bregman-divergence) that $g$ generates is the [KL divergence](cross-entropy.llms.md#def-kl-divergence):
>
> $${D_{g}\mathopen{}\left(p, q\right)\mathclose{}} = {{D_{\mathrm{KL}}}\mathopen{}\left(p \,\Vert\, q\right)\mathclose{}}
> \tag{46}$$

> **NOTE:**
>
> *Proof*. First, $g$ is [strictly convex](https://morrison-lab.github.io/mds/algebra-convexity.html#def-strictly-convex). The [function](https://morrison-lab.github.io/mcs/chapters/functions.html#def-function) $u \log u$ of a positive number $u$ has the [second derivative](https://morrison-lab.github.io/mds/calculus-derivatives.html#def-second-derivative) $1 / u$, which is positive, so it is strictly convex. Two different [vectors](https://morrison-lab.github.io/lads/linear-algebra-vectors.html#def-real-coordinate-space) differ in some entry $k$, where the [inequality that defines convexity](https://morrison-lab.github.io/mds/algebra-convexity.html#def-strictly-convex) is [strict](https://morrison-lab.github.io/mds/algebra-basics.html#def-strict-inequality) for $p_k \log p_k$, so the [inequality](https://morrison-lab.github.io/mcs/chapters/divisibility.html#def-inequality) for the [sum](https://morrison-lab.github.io/mds/algebra-sums.html#def-summation) is strict too.
>
> Second, by the [product rule](https://morrison-lab.github.io/mds/calculus-derivatives.html#thm-product-rule), the [partial derivative](https://morrison-lab.github.io/vcods/vector-calculus-gradients.html#def-partial-derivative) of $g$ at $q$ with respect to entry $k$ is $\log q_k + 1$. So:
>
> $$\begin{aligned}
> &{D_{g}\mathopen{}\left(p, q\right)\mathclose{}} \\
> &= \sum_{k=1}^{K} p_k \log p_k - \sum_{k=1}^{K} q_k \log q_k
> && \text{(}\href{#def-bregman-divergence}{\text{Definition~5}}\text{)} \\
> &\quad - \sum_{k=1}^{K} (p_k - q_k) (\log q_k + 1) \\
> &= {\sum_{k=1}^{K} \mathopen{}\left(p_k \log p_k - q_k \log q_k - (p_k - q_k) (\log q_k + 1)\right)\mathclose{}}
> && \text{(sum of sums)} \\
> &= {\sum_{k=1}^{K} \mathopen{}\left(p_k \log p_k - p_k \log q_k - p_k + q_k\right)\mathclose{}}
> && \text{(multiply out)} \\
> &= {\sum_{k=1}^{K} \mathopen{}\left(p_k \log p_k - p_k \log q_k\right)\mathclose{}} - \sum_{k=1}^{K} p_k + \sum_{k=1}^{K} q_k
> && \text{(split the sum)} \\
> &= {\sum_{k=1}^{K} \mathopen{}\left(p_k \log p_k - p_k \log q_k\right)\mathclose{}} - 1 + 1
> && \text{(} p \text{ and } q \text{ sum to one)} \\
> &= {\sum_{k=1}^{K} \mathopen{}\left(p_k \log p_k - p_k \log q_k\right)\mathclose{}}
> && \text{(add)} \\
> &= \sum_{k=1}^{K} p_k \log \frac{p_k}{q_k}
> && \text{(log of a ratio)} \\
> &= {{D_{\mathrm{KL}}}\mathopen{}\left(p \,\Vert\, q\right)\mathclose{}}
> && \text{(KL divergence)}
> \end{aligned}
> \tag{47}$$
>
> The last equality is [Theorem: KL divergence of two mass functions](cross-entropy.llms.md#thm-kl-divergence-discrete).

> **NOTE:**
>
> **Example 15 (KL divergence of two coins as a gap below a curve)**
>
> A coin that lands heads with [probability](probability-basics.llms.md#def-probability) $u$ has the negative [entropy](entropy.llms.md#def-entropy) $u \log u + (1 - u) \log (1 - u)$. [Figure 6](#fig-bregman-divergence-kl-coins) draws this [function](https://morrison-lab.github.io/mcs/chapters/functions.html#def-function) of $u$, with its [tangent line](https://morrison-lab.github.io/mds/calculus-derivatives.html#def-tangent-line) at the biased coin of [Example 1](#exm-divergence-kl), $u = 0.9$. At the fair coin, $u = 0.5$, the curve is about $0.511$ above the line. By [Theorem 8](#thm-bregman-divergence-kl), this gap is ${{D_{\mathrm{KL}}}\mathopen{}\left(p \,\Vert\, q\right)\mathclose{}}$, the [KL divergence](cross-entropy.llms.md#def-kl-divergence) of the biased coin $q$ from the fair coin $p$, in [nats](https://morrison-lab.github.io/itds/entropy.html#def-nat).
>
> Show code
>
> ``` downlit
> bk_height <- 0.9 * log(0.9) + 0.1 * log(0.1)
> bk_slope <- log(0.9 / 0.1)
> bk_heads <- seq(0.005, 0.995, by = 0.005)
> bk_curves <- tibble::tibble(`Probability of heads` = bk_heads) |>
>   dplyr::mutate(
>     `negative entropy` = `Probability of heads` * log(`Probability of heads`) +
>       (1 - `Probability of heads`) * log(1 - `Probability of heads`),
>     `tangent line at 0.9` = bk_height +
>       bk_slope * (`Probability of heads` - 0.9)
>   ) |>
>   tidyr::pivot_longer(
>     -`Probability of heads`,
>     names_to = "Curve",
>     values_to = "Negative entropy (nats)"
>   ) |>
>   dplyr::filter(`Negative entropy (nats)` > -1.4)
> bk_top <- log(0.5)
> bk_bottom <- bk_height - 0.4 * bk_slope
> bk_points <- tibble::tribble(
>   ~`Probability of heads`, ~`Negative entropy (nats)`,
>   0.9, bk_height,
>   0.5, bk_top,
>   0.5, bk_bottom
> )
> bk_curve_aes <- ggplot2::aes(color = Curve)
>
> bk_curves |>
>   ggplot2::ggplot() +
>   ggplot2::aes(x = `Probability of heads`, y = `Negative entropy (nats)`) +
>   ggplot2::geom_line(bk_curve_aes, linewidth = 1) +
>   ggplot2::geom_point(data = bk_points, size = 2.5) +
>   ggplot2::annotate(
>     "segment",
>     x = 0.5,
>     xend = 0.5,
>     y = bk_bottom,
>     yend = bk_top,
>     linetype = "dashed"
>   ) +
>   ggplot2::annotate("text", x = 0.44, y = -0.95, label = "0.511") +
>   ggplot2::labs(color = NULL) +
>   ggplot2::theme(legend.position = "bottom")
> ```
>
> > **NOTE:**
> >
> > [![A U-shaped curve, lowest at 0.5, with a rising straight line that touches it at 0.9. A dashed vertical segment joins the lowest point of the curve to the line far below it.](divergences_files/figure-html/fig-bregman-divergence-kl-coins-1.png)](divergences_files/figure-html/fig-bregman-divergence-kl-coins-1.png "Figure 6: The negative entropy of a coin and its tangent line at the biased coin. The dashed segment at the fair coin has length 0.511, the KL divergence of the biased coin from the fair coin.")
> >
> > Figure 6: The negative entropy of a coin and its tangent line at the biased coin. The dashed segment at the fair coin has length 0.511, the KL divergence of the biased coin from the fair coin.

# 6 Families of divergences

> **NOTE:**
>
> *Remark 3* (Families of divergences).
>
> The [KL divergence](cross-entropy.llms.md#def-kl-divergence), the [Jensen–Shannon divergence](#def-js-divergence), and the [total variation distance](#def-tv-distance) all belong to one [family](https://morrison-lab.github.io/mcs/chapters/subsets.html#def-indexed-family), the $f$-divergences [\[9\]](#ref-wikipedia_f_divergence). Each $f$-divergence [averages](https://morrison-lab.github.io/lads/linear-algebra-vectors.html#def-mean), under $q$, a [convex function](https://morrison-lab.github.io/mds/algebra-convexity.html#def-convex-function) $f$ of the [ratio](https://morrison-lab.github.io/mds/algebra-sums.html#def-ratio) $p_k / q_k$, with $f(1) = 0$, and each choice of $f$ gives a different member. Other members include the squared Hellinger distance and the chi-squared [divergence](#def-divergence). The [square root](https://morrison-lab.github.io/mds/algebra-basics.html#def-square-root) of the Jensen–Shannon divergence is a [metric](https://morrison-lab.github.io/lads/linear-algebra-orthogonality.html#def-distance-metric) [\[10\]](#ref-endres2003metric), although the Jensen–Shannon divergence itself is not.
>
> Other families of divergences that machine learning uses include the [Rényi divergences](#def-renyi-divergence), which contain the KL divergence as a [limit](#thm-renyi-divergence-limit), and the [Bregman divergences](#def-bregman-divergence), which contain the squared [Euclidean distance](https://morrison-lab.github.io/lads/linear-algebra-orthogonality.html#def-euclidean-distance). The [Wasserstein distance](wasserstein-distance.llms.md#def-wasserstein-distance), which the next page defines, is a metric that belongs to none of these families.

# Definitions on this page

- [Definition 1 (Divergence)](#def-divergence)
- [Definition 2 (Jensen–Shannon divergence)](#def-js-divergence)
- [Definition 3 (Total variation distance, statistical distance, variational distance)](#def-tv-distance)
- [Definition 4 (Rényi divergence)](#def-renyi-divergence)
- [Definition 5 (Bregman divergence)](#def-bregman-divergence)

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

T. van Erven and P. Harremoës, “Rényi divergence and Kullback–Leibler divergence,” *IEEE Transactions on Information Theory*, vol. 60, no. 7, pp. 3797–3820, 2014, doi: [10.1109/TIT.2014.2320500](https://doi.org/10.1109/TIT.2014.2320500).

\[6\]

Wikipedia contributors, “Rényi entropy — Wikipedia, the free encyclopedia.” 2026. Available: <https://en.wikipedia.org/wiki/R%C3%A9nyi_entropy#R%C3%A9nyi_divergence>

\[7\]

A. Banerjee, S. Merugu, I. S. Dhillon, and J. Ghosh, “Clustering with Bregman divergences,” *Journal of Machine Learning Research*, vol. 6, pp. 1705–1749, 2005, Available: <https://www.jmlr.org/papers/v6/banerjee05b.html>

\[8\]

Wikipedia contributors, “Bregman divergence — Wikipedia, the free encyclopedia.” 2026. Available: <https://en.wikipedia.org/wiki/Bregman_divergence>

\[9\]

Wikipedia contributors, “F-divergence — Wikipedia, the free encyclopedia.” 2026. Available: <https://en.wikipedia.org/wiki/F-divergence>

\[10\]

D. M. Endres and J. E. Schindelin, “A new metric for probability distributions,” *IEEE Transactions on Information Theory*, vol. 49, no. 7, pp. 1858–1860, 2003, doi: [10.1109/TIT.2003.813506](https://doi.org/10.1109/TIT.2003.813506).

Back to top
