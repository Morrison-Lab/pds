# Covariance and correlation

Code

Published

Last modified: 2026-12-27 20:14:33 (PST)

# 1 Covariance

> **NOTE:**
>
> **Definition 1 (Covariance)** The **covariance** of two [random variables](random-variables.llms.md#def-random-variable) $X$ and $Y$ with ${\mathbb{E}\mathopen{}\left[X^2\right]\mathclose{}} < \infty$ and ${\mathbb{E}\mathopen{}\left[Y^2\right]\mathclose{}} < \infty$ [\[1\]](#ref-wikipedia_covariance) is:
>
> $${\operatorname{Cov}\mathopen{}\left(X,Y\right)\mathclose{}} \stackrel{\text{def}}{=}{\mathbb{E}\mathopen{}\left[(X - {\mathbb{E}\mathopen{}\left[X\right]\mathclose{}})(Y - {\mathbb{E}\mathopen{}\left[Y\right]\mathclose{}})\right]\mathclose{}}$$

> **NOTE:**
>
> **Theorem 1 (Alternative formula for covariance)** $${\operatorname{Cov}\mathopen{}\left(X,Y\right)\mathclose{}}= {\mathbb{E}\mathopen{}\left[XY\right]\mathclose{}} - {\mathbb{E}\mathopen{}\left[X\right]\mathclose{}} {\mathbb{E}\mathopen{}\left[Y\right]\mathclose{}}$$

> **NOTE:**
>
> *Proof*. Let $\mu_X = {\mathbb{E}\mathopen{}\left[X\right]\mathclose{}}$ and $\mu_Y = {\mathbb{E}\mathopen{}\left[Y\right]\mathclose{}}$ be the [population means](expectation.llms.md#def-expectation) of $X$ and $Y$. They are constants, so [linearity of expectation](expectation.llms.md#thm-linearity-expectation) applies with them as coefficients, analogous to the proof of the [simplified expression for variance](variance-covariance.llms.md#thm-variance):
>
> $$\begin{aligned}
> {\operatorname{Cov}\mathopen{}\left(X,Y\right)\mathclose{}}
> &\stackrel{\text{def}}{=}{\mathbb{E}\mathopen{}\left[(X-\mu_X)(Y-\mu_Y)\right]\mathclose{}} && \text{(definition of covariance, with population means } \mu_X, \mu_Y \text{)} \\
> &= {\mathbb{E}\mathopen{}\left[XY - X\mu_Y - Y\mu_X + \mu_X\mu_Y\right]\mathclose{}} && \text{(expand the product)} \\
> &= {\mathbb{E}\mathopen{}\left[XY\right]\mathclose{}} - \mu_Y{\mathbb{E}\mathopen{}\left[X\right]\mathclose{}} - \mu_X{\mathbb{E}\mathopen{}\left[Y\right]\mathclose{}} + \mu_X\mu_Y && \text{(linearity of expectation; } \mu_X, \mu_Y \text{ are constants)} \\
> &= {\mathbb{E}\mathopen{}\left[XY\right]\mathclose{}} - \mu_Y\mu_X - \mu_X\mu_Y + \mu_X\mu_Y && \text{(} {\mathbb{E}\mathopen{}\left[X\right]\mathclose{}} = \mu_X \text{ and } {\mathbb{E}\mathopen{}\left[Y\right]\mathclose{}} = \mu_Y \text{)} \\
> &= {\mathbb{E}\mathopen{}\left[XY\right]\mathclose{}} - \mu_X\mu_Y && \text{(combine like terms)} \\
> &= {\mathbb{E}\mathopen{}\left[XY\right]\mathclose{}} - {\mathbb{E}\mathopen{}\left[X\right]\mathclose{}}{\mathbb{E}\mathopen{}\left[Y\right]\mathclose{}} && \text{(} \mu_X = {\mathbb{E}\mathopen{}\left[X\right]\mathclose{}} \text{ and } \mu_Y = {\mathbb{E}\mathopen{}\left[Y\right]\mathclose{}} \text{)}
> \end{aligned}$$

> **NOTE:**
>
> **Example 1 (Covariance of a binary exposure and outcome)** For the [joint PMF](joint-conditional.llms.md#def-joint-pmf) in [Example: Conditional variance of a binary outcome](variance-covariance.llms.md#exm-cond-variance),
>
> $$\begin{aligned}
> {\mathbb{E}\mathopen{}\left[XY\right]\mathclose{}} &= \mathbb{P}(X = 1, Y = 1) \\
> &= 0.4,
> \end{aligned}$$
>
> ${\mathbb{E}\mathopen{}\left[X\right]\mathclose{}} = 0.5$, and ${\mathbb{E}\mathopen{}\left[Y\right]\mathclose{}} = 0.7$, so:
>
> $$\begin{aligned}
> {\operatorname{Cov}\mathopen{}\left(X,Y\right)\mathclose{}}
> &= {\mathbb{E}\mathopen{}\left[XY\right]\mathclose{}} - {\mathbb{E}\mathopen{}\left[X\right]\mathclose{}}{\mathbb{E}\mathopen{}\left[Y\right]\mathclose{}}
> && \text{(alternative formula for covariance)} \\
> &= 0.4 - 0.5 \cdot 0.7
> && \text{(substitute)} \\
> &= 0.05
> && \text{(evaluate)}
> \end{aligned}$$

> **NOTE:**
>
> **Theorem 2 (Independent random variables have zero covariance)** If $X$ and $Y$ are [independent](independence.llms.md#def-indpt), each [discrete](random-variables.llms.md#def-discrete-rv) or [continuous](random-variables.llms.md#def-continuous-rv), with defined [expectations](expectation.llms.md#def-expectation), then:
>
> $${\mathbb{E}\mathopen{}\left[XY\right]\mathclose{}} = {\mathbb{E}\mathopen{}\left[X\right]\mathclose{}}{\mathbb{E}\mathopen{}\left[Y\right]\mathclose{}}$$
>
> If also ${\mathbb{E}\mathopen{}\left[X^2\right]\mathclose{}} < \infty$ and ${\mathbb{E}\mathopen{}\left[Y^2\right]\mathclose{}} < \infty$, then ${\operatorname{Cov}\mathopen{}\left(X,Y\right)\mathclose{}} = 0$.

> **NOTE:**
>
> *Proof*. Write $f_X$ and $f_Y$ for the PMFs or densities of $X$ and $Y$, with reference measures $\mu_X$ and $\mu_Y$ as in the [joint-distribution form of Fubini–Tonelli](fubini-tonelli.llms.md#cor-fubini-joint) ([counting measure](https://morrison-lab.github.io/mds/measures-measure-spaces.html#def-counting-measure) for a [discrete variable](random-variables.llms.md#def-discrete-rv), [Lebesgue measure](https://morrison-lab.github.io/mds/measures-measure-spaces.html#def-lebesgue-measure) for a [continuous](random-variables.llms.md#def-continuous-rv) one). Because $X$ and $Y$ are [independent](independence.llms.md#def-indpt), $f_{X,Y}(x, y) = f_X(x)\,f_Y(y)$ is their [joint PMF](joint-conditional.llms.md#def-joint-pmf), [density](random-variables.llms.md#def-pdf), or density-mass [function](https://morrison-lab.github.io/mcs/chapters/functions.html#def-function) (the factorization in the notes to the [definition of independence](independence.llms.md#def-indpt)). First, with $h(x, y) = \mathopen{}\left|x\right|\mathclose{}\mathopen{}\left|y\right|\mathclose{} \ge 0$ (condition (a)):
>
> $$\begin{aligned}
> {\mathbb{E}\mathopen{}\left[\mathopen{}\left|XY\right|\mathclose{}\right]\mathclose{}}
> &= \int_{\mathcal{R}(X)}\mathopen{}\left(\int_{\mathcal{R}(Y)} \mathopen{}\left|x\right|\mathclose{}\mathopen{}\left|y\right|\mathclose{}\,f_X(x)\,f_Y(y)\,d\mu_Y(y)\right)\mathclose{}\,d\mu_X(x)
> && \text{(joint-distribution form of Fubini--Tonelli, condition (a))} \\
> &= \int_{\mathcal{R}(X)} \mathopen{}\left|x\right|\mathclose{}\,f_X(x)\mathopen{}\left(\int_{\mathcal{R}(Y)} \mathopen{}\left|y\right|\mathclose{}\,f_Y(y)\,d\mu_Y(y)\right)\mathclose{}\,d\mu_X(x)
> && \text{(} \mathopen{}\left|x\right|\mathclose{}\,f_X(x) \text{ does not depend on } y \text{)} \\
> &= \int_{\mathcal{R}(X)} \mathopen{}\left|x\right|\mathclose{}\,f_X(x) \cdot{\mathbb{E}\mathopen{}\left[\mathopen{}\left|Y\right|\mathclose{}\right]\mathclose{}}\,d\mu_X(x)
> && \text{(LOTUS for } \mathopen{}\left|Y\right|\mathclose{} \text{)} \\
> &= {\mathbb{E}\mathopen{}\left[\mathopen{}\left|X\right|\mathclose{}\right]\mathclose{}} \cdot{\mathbb{E}\mathopen{}\left[\mathopen{}\left|Y\right|\mathclose{}\right]\mathclose{}}
> && \text{(LOTUS for } \mathopen{}\left|X\right|\mathclose{} \text{)}
> \end{aligned}$$
>
> which is finite, because $X$ and $Y$ have defined [expectations](expectation.llms.md#def-expectation). So condition (b) holds for $h(x, y) = xy$, and the same steps without the [absolute values](https://morrison-lab.github.io/mds/algebra-basics.html#def-absolute-value) give:
>
> $$\begin{aligned}
> {\mathbb{E}\mathopen{}\left[XY\right]\mathclose{}}
> &= \int_{\mathcal{R}(X)}\mathopen{}\left(\int_{\mathcal{R}(Y)} xy\,f_X(x)\,f_Y(y)\,d\mu_Y(y)\right)\mathclose{}\,d\mu_X(x)
> && \text{(joint-distribution form of Fubini--Tonelli, condition (b))} \\
> &= \int_{\mathcal{R}(X)} x\,f_X(x)\mathopen{}\left(\int_{\mathcal{R}(Y)} y\,f_Y(y)\,d\mu_Y(y)\right)\mathclose{}\,d\mu_X(x)
> && \text{(} x\,f_X(x) \text{ does not depend on } y \text{)} \\
> &= \int_{\mathcal{R}(X)} x\,f_X(x) \cdot{\mathbb{E}\mathopen{}\left[Y\right]\mathclose{}}\,d\mu_X(x)
> && \text{(expectation as the integral of } x \text{ times a density)} \\
> &= {\mathbb{E}\mathopen{}\left[X\right]\mathclose{}} \cdot{\mathbb{E}\mathopen{}\left[Y\right]\mathclose{}}
> && \text{(expectation as the integral of } x \text{ times a density)}
> \end{aligned}
> \tag{1}$$
>
> Finally, by the [alternative formula for covariance](#thm-alt-cov):
>
> $$\begin{aligned}
> {\operatorname{Cov}\mathopen{}\left(X,Y\right)\mathclose{}}
> &= {\mathbb{E}\mathopen{}\left[XY\right]\mathclose{}} - {\mathbb{E}\mathopen{}\left[X\right]\mathclose{}}{\mathbb{E}\mathopen{}\left[Y\right]\mathclose{}}
> && \text{(alternative formula for covariance)} \\
> &= {\mathbb{E}\mathopen{}\left[X\right]\mathclose{}}{\mathbb{E}\mathopen{}\left[Y\right]\mathclose{}} - {\mathbb{E}\mathopen{}\left[X\right]\mathclose{}}{\mathbb{E}\mathopen{}\left[Y\right]\mathclose{}}
> && \text{(} {\mathbb{E}\mathopen{}\left[XY\right]\mathclose{}} = {\mathbb{E}\mathopen{}\left[X\right]\mathclose{}}{\mathbb{E}\mathopen{}\left[Y\right]\mathclose{}} \text{)} \\
> &= 0
> && \text{(subtract)}
> \end{aligned}$$

> **NOTE:**
>
> **Example 2 (Two independent coin flips)** For the [independent](independence.llms.md#def-indpt) coin flips $X_1$ and $X_2$ of [the independence page’s example](independence.llms.md#exm-indpt), $X_1 X_2 = 1$ only when both flips are heads, so:
>
> $$\begin{aligned}
> {\mathbb{E}\mathopen{}\left[X_1 X_2\right]\mathclose{}}
> &= \mathbb{P}(X_1 = 1, X_2 = 1)
> && \text{(} X_1 X_2 \text{ is the indicator of two heads)} \\
> &= \tfrac{1}{4}
> && \text{(each outcome has probability } \tfrac{1}{4} \text{)} \\
> &= \tfrac{1}{2} \cdot\tfrac{1}{2}
> && \text{(factor)} \\
> &= {\mathbb{E}\mathopen{}\left[X_1\right]\mathclose{}}{\mathbb{E}\mathopen{}\left[X_2\right]\mathclose{}}
> && \text{(each flip is } \operatorname{Ber}(1/2) \text{)}
> \end{aligned}$$
>
> so ${\operatorname{Cov}\mathopen{}\left(X_1, X_2\right)\mathclose{}} = 0$, as [Theorem 2](#thm-indpt-uncorrelated) requires.

> **NOTE:**
>
> **Example 3 (Zero covariance without independence)** The [converse](https://morrison-lab.github.io/mcs/chapters/propositional-logic.html#def-converse) of [Theorem 2](#thm-indpt-uncorrelated) is false. Let $X$ take the values $-1$, $0$, and $1$ with [probability](probability-basics.llms.md#def-probability) $1/3$ each, and let $Y = X^2$. Then
>
> $$\begin{aligned}
> {\mathbb{E}\mathopen{}\left[X\right]\mathclose{}} &= (-1 + 0 + 1)/3 \\
> &= 0,
> \end{aligned}$$
>
> and
>
> $$\begin{aligned}
> XY &= X^3 \\
> &= X,
> \end{aligned}$$
>
> so:
>
> $$\begin{aligned}
> {\operatorname{Cov}\mathopen{}\left(X,Y\right)\mathclose{}}
> &= {\mathbb{E}\mathopen{}\left[XY\right]\mathclose{}} - {\mathbb{E}\mathopen{}\left[X\right]\mathclose{}}{\mathbb{E}\mathopen{}\left[Y\right]\mathclose{}}
> && \text{(alternative formula for covariance)} \\
> &= {\mathbb{E}\mathopen{}\left[X\right]\mathclose{}} - {\mathbb{E}\mathopen{}\left[X\right]\mathclose{}}{\mathbb{E}\mathopen{}\left[Y\right]\mathclose{}}
> && \text{(} XY = X^3 \text{ and } X^3 = X \text{ on } {\mathopen{}\left\{-1, 0, 1\right\}\mathclose{}} \text{)} \\
> &= 0 - 0 \cdot{\mathbb{E}\mathopen{}\left[Y\right]\mathclose{}}
> && \text{(} {\mathbb{E}\mathopen{}\left[X\right]\mathclose{}} = 0 \text{)} \\
> &= 0
> && \text{(multiply)}
> \end{aligned}$$
>
> But $X$ and $Y$ are not [independent](independence.llms.md#def-indpt): $Y$ is a [function](https://morrison-lab.github.io/mcs/chapters/functions.html#def-function) of $X$, and
>
> $$\begin{aligned}
> \mathbb{P}(X = 0, Y = 0) &= \mathbb{P}(X = 0) \\
> &= \tfrac{1}{3},
> \end{aligned}$$
>
> while
>
> $$\begin{aligned}
> \mathbb{P}(X = 0)\,\mathbb{P}(Y = 0) &= \tfrac{1}{3} \cdot\tfrac{1}{3} \\
> &= \tfrac{1}{9}.
> \end{aligned}$$

# 2 Correlation

> **NOTE:**
>
> **Definition 2 (Correlation)** The **correlation** of two [random variables](random-variables.llms.md#def-random-variable) $X$ and $Y$ with finite, positive [variances](variance-covariance.llms.md#def-variance) is their [covariance](#def-cov) divided by the product of their [standard deviations](variance-covariance.llms.md#def-sd):
>
> $${\operatorname{Cor}\mathopen{}\left(X,Y\right)\mathclose{}} \stackrel{\text{def}}{=}\frac{{\operatorname{Cov}\mathopen{}\left(X,Y\right)\mathclose{}}}{{\operatorname{SD}\mathopen{}\left(X\right)\mathclose{}}\,{\operatorname{SD}\mathopen{}\left(Y\right)\mathclose{}}}$$

> **NOTE:**
>
> *Remark*. Dividing by the [standard deviations](variance-covariance.llms.md#def-sd) removes the units of $X$ and $Y$. This [population correlation](#def-correlation) is a property of a [joint distribution](joint-conditional.llms.md#def-joint-distribution); the sample (Pearson) correlation coefficient computed from data estimates it.

> **NOTE:**
>
> **Example 4 (Correlation of a binary exposure and outcome)** In [Example 1](#exm-alt-cov), ${\operatorname{Cov}\mathopen{}\left(X,Y\right)\mathclose{}} = 0.05$, where $X \sim \operatorname{Ber}(0.5)$ has ${\operatorname{Var}\mathopen{}\left(X\right)\mathclose{}} = 0.25$ ([Example: Variance of a Bernoulli random variable](variance-covariance.llms.md#exm-variance-bernoulli)) and $Y$ has ${\operatorname{Var}\mathopen{}\left(Y\right)\mathclose{}} = 0.21$ ([Example: Decomposing the variance of a binary outcome](variance-covariance.llms.md#exm-total-variance)), so:
>
> $$\begin{aligned}
> {\operatorname{Cor}\mathopen{}\left(X,Y\right)\mathclose{}}
> &= \frac{{\operatorname{Cov}\mathopen{}\left(X,Y\right)\mathclose{}}}{{\operatorname{SD}\mathopen{}\left(X\right)\mathclose{}}\,{\operatorname{SD}\mathopen{}\left(Y\right)\mathclose{}}}
> && \text{(definition of correlation)} \\
> &= \frac{0.05}{\sqrt{0.25} \cdot\sqrt{0.21}}
> && \text{(substitute; } {\operatorname{SD}\mathopen{}\left(\cdot\right)\mathclose{}} = \sqrt{{\operatorname{Var}\mathopen{}\left(\cdot\right)\mathclose{}}} \text{)} \\
> &\approx \frac{0.05}{0.5 \cdot 0.458}
> && \text{(evaluate the square roots)} \\
> &\approx 0.218
> && \text{(divide)}
> \end{aligned}$$

> **NOTE:**
>
> **Definition 3 (Uncorrelated random variables)** [Random variables](random-variables.llms.md#def-random-variable) $X$ and $Y$ with ${\mathbb{E}\mathopen{}\left[X^2\right]\mathclose{}} < \infty$ and ${\mathbb{E}\mathopen{}\left[Y^2\right]\mathclose{}} < \infty$ are **uncorrelated** when their [covariance](#def-cov) is 0:
>
> $${\operatorname{Cov}\mathopen{}\left(X,Y\right)\mathclose{}} = 0$$

> **NOTE:**
>
> *Remark*. [Theorem 2](#thm-indpt-uncorrelated) says [independent](independence.llms.md#def-indpt) [random variables](random-variables.llms.md#def-random-variable) are [uncorrelated](#def-uncorrelated), and [Example 3](#exm-uncorrelated-not-indpt) shows the [converse](https://morrison-lab.github.io/mcs/chapters/propositional-logic.html#def-converse) fails.

> **NOTE:**
>
> **Example 5 (Correlated and uncorrelated pairs)** In [Example 3](#exm-uncorrelated-not-indpt), ${\operatorname{Cov}\mathopen{}\left(X,Y\right)\mathclose{}} = 0$, so $X$ and $Y = X^2$ are [uncorrelated](#def-uncorrelated). In [Example 1](#exm-alt-cov), ${\operatorname{Cov}\mathopen{}\left(X,Y\right)\mathclose{}} = 0.05 \neq 0$, so the binary exposure and outcome are not uncorrelated.

> **NOTE:**
>
> **Corollary 1 (Uncorrelated means zero correlation)** If $X$ and $Y$ have finite, positive [variances](variance-covariance.llms.md#def-variance), then $X$ and $Y$ are [uncorrelated](#def-uncorrelated) [if and only if](https://morrison-lab.github.io/mcs/chapters/propositional-logic.html#def-iff) ${\operatorname{Cor}\mathopen{}\left(X,Y\right)\mathclose{}} = 0$.

> **NOTE:**
>
> *Proof*. By [Definition 2](#def-correlation), ${\operatorname{Cor}\mathopen{}\left(X,Y\right)\mathclose{}} = {\operatorname{Cov}\mathopen{}\left(X,Y\right)\mathclose{}} / \mathopen{}\left({\operatorname{SD}\mathopen{}\left(X\right)\mathclose{}}\,{\operatorname{SD}\mathopen{}\left(Y\right)\mathclose{}}\right)\mathclose{}$, and ${\operatorname{SD}\mathopen{}\left(X\right)\mathclose{}}\,{\operatorname{SD}\mathopen{}\left(Y\right)\mathclose{}} > 0$ because both [variances](variance-covariance.llms.md#def-variance) are positive, so ${\operatorname{Cor}\mathopen{}\left(X,Y\right)\mathclose{}} = 0$ [if and only if](https://morrison-lab.github.io/mcs/chapters/propositional-logic.html#def-iff) ${\operatorname{Cov}\mathopen{}\left(X,Y\right)\mathclose{}} = 0$, which is [Definition 3](#def-uncorrelated).

# 3 Conditional covariance

> **NOTE:**
>
> **Definition 4 (Conditional covariance)** The **conditional covariance** of $Y$ and $Z$ given $X = x$ is their [covariance](#def-cov) under their conditional distribution given $X = x$:
>
> $${\operatorname{Cov}\mathopen{}\left(Y,Z \mid X = x\right)\mathclose{}} \stackrel{\text{def}}{=}{\mathbb{E}\mathopen{}\left[\mathopen{}\left(Y-{\mathbb{E}\mathopen{}\left[Y \mid X = x\right]\mathclose{}}\right)\mathclose{}\mathopen{}\left(Z-{\mathbb{E}\mathopen{}\left[Z \mid X = x\right]\mathclose{}}\right)\mathclose{} \mid X = x\right]\mathclose{}}$$
>
> Evaluating this [function](https://morrison-lab.github.io/mcs/chapters/functions.html#def-function) of $x$ at $X$ gives the [random variable](random-variables.llms.md#def-random-variable) ${\operatorname{Cov}\mathopen{}\left(Y,Z \mid X\right)\mathclose{}}$.

> **NOTE:**
>
> **Example 6 (Conditional covariance of a variable with itself)** Taking $Z = Y$ in [Definition 4](#def-cond-cov) gives the [conditional variance](variance-covariance.llms.md#def-cond-variance): ${\operatorname{Cov}\mathopen{}\left(Y,Y \mid X = x\right)\mathclose{}} = {\operatorname{Var}\mathopen{}\left(Y \mid X = x\right)\mathclose{}}$. In [Example: Conditional variance of a binary outcome](variance-covariance.llms.md#exm-cond-variance), for example, ${\operatorname{Cov}\mathopen{}\left(Y,Y \mid X = 0\right)\mathclose{}} = 0.24$.

> **NOTE:**
>
> **Theorem 3 (Law of total covariance (covariance decomposition formula, conditional covariance formula))** For [random variables](random-variables.llms.md#def-random-variable) $X$, $Y$, and $Z$ with ${\mathbb{E}\mathopen{}\left[Y^2\right]\mathclose{}} < \infty$ and ${\mathbb{E}\mathopen{}\left[Z^2\right]\mathclose{}} < \infty$:
>
> $${\operatorname{Cov}\mathopen{}\left(Y,Z\right)\mathclose{}} = {\mathbb{E}\mathopen{}\left[{\operatorname{Cov}\mathopen{}\left(Y,Z \mid X\right)\mathclose{}}\right]\mathclose{}} + {\operatorname{Cov}\mathopen{}\left({\mathbb{E}\mathopen{}\left[Y \mid X\right]\mathclose{}}, {\mathbb{E}\mathopen{}\left[Z \mid X\right]\mathclose{}}\right)\mathclose{}}$$

> **NOTE:**
>
> *Proof*. The proof follows the proof of the [law of total variance](variance-covariance.llms.md#thm-total-variance), which is the special case $Z = Y$. Write $m_Y(X) \stackrel{\text{def}}{=}{\mathbb{E}\mathopen{}\left[Y \mid X\right]\mathclose{}}$, $m_Z(X) \stackrel{\text{def}}{=}{\mathbb{E}\mathopen{}\left[Z \mid X\right]\mathclose{}}$, $\mu_Y \stackrel{\text{def}}{=}{\mathbb{E}\mathopen{}\left[Y\right]\mathclose{}}$, and $\mu_Z \stackrel{\text{def}}{=}{\mathbb{E}\mathopen{}\left[Z\right]\mathclose{}}$. Adding and subtracting $m_Y(X)$ and $m_Z(X)$ inside the deviations:
>
> $$\begin{aligned}
> {\operatorname{Cov}\mathopen{}\left(Y,Z\right)\mathclose{}}
> &= {\mathbb{E}\mathopen{}\left[\mathopen{}\left(Y - \mu_Y\right)\mathclose{}\mathopen{}\left(Z - \mu_Z\right)\mathclose{}\right]\mathclose{}}
> && \text{(definition of covariance)} \\
> &= {\mathbb{E}\mathopen{}\left[\mathopen{}\left(\mathopen{}\left[Y - m_Y(X)\right]\mathclose{} + \mathopen{}\left[m_Y(X) - \mu_Y\right]\mathclose{}\right)\mathclose{}\mathopen{}\left(\mathopen{}\left[Z - m_Z(X)\right]\mathclose{} + \mathopen{}\left[m_Z(X) - \mu_Z\right]\mathclose{}\right)\mathclose{}\right]\mathclose{}}
> && \text{(add and subtract)} \\
> &= {\mathbb{E}\mathopen{}\left[\mathopen{}\left[Y - m_Y(X)\right]\mathclose{}\mathopen{}\left[Z - m_Z(X)\right]\mathclose{}\right]\mathclose{}}
> + {\mathbb{E}\mathopen{}\left[\mathopen{}\left[Y - m_Y(X)\right]\mathclose{}\mathopen{}\left[m_Z(X) - \mu_Z\right]\mathclose{}\right]\mathclose{}}
> \\&\quad
> + {\mathbb{E}\mathopen{}\left[\mathopen{}\left[m_Y(X) - \mu_Y\right]\mathclose{}\mathopen{}\left[Z - m_Z(X)\right]\mathclose{}\right]\mathclose{}}
> + {\mathbb{E}\mathopen{}\left[\mathopen{}\left[m_Y(X) - \mu_Y\right]\mathclose{}\mathopen{}\left[m_Z(X) - \mu_Z\right]\mathclose{}\right]\mathclose{}}
> && \text{(expand the product; linearity of expectation)}
> \end{aligned}$$
>
> The two middle terms are 0, by the same steps as the cross term in the proof of [Theorem: Law of total variance (conditional variance formula, Eve’s law, variance decomposition formula)](variance-covariance.llms.md#thm-total-variance): condition on $X$ by the [law of iterated expectations](fubini-tonelli.llms.md#thm-lie), factor out the function of $X$ ([pull-out property](conditional-expectation.llms.md#thm-cond-pull-out)), and use ${\mathbb{E}\mathopen{}\left[Y - m_Y(X) \mid X\right]\mathclose{}} = 0$ (or ${\mathbb{E}\mathopen{}\left[Z - m_Z(X) \mid X\right]\mathclose{}} = 0$), which follows from [linearity of conditional expectation](conditional-expectation.llms.md#thm-cond-linearity). For the first term:
>
> $$\begin{aligned}
> {\mathbb{E}\mathopen{}\left[\mathopen{}\left[Y - m_Y(X)\right]\mathclose{}\mathopen{}\left[Z - m_Z(X)\right]\mathclose{}\right]\mathclose{}}
> &= {\mathbb{E}\mathopen{}\left[{\mathbb{E}\mathopen{}\left[\mathopen{}\left[Y - m_Y(X)\right]\mathclose{}\mathopen{}\left[Z - m_Z(X)\right]\mathclose{} \mid X\right]\mathclose{}}\right]\mathclose{}}
> && \text{(law of iterated expectations)} \\
> &= {\mathbb{E}\mathopen{}\left[{\operatorname{Cov}\mathopen{}\left(Y,Z \mid X\right)\mathclose{}}\right]\mathclose{}}
> && \text{(definition of conditional covariance)}
> \end{aligned}$$
>
> For the last term, the [law of iterated expectations](fubini-tonelli.llms.md#thm-lie) gives ${\mathbb{E}\mathopen{}\left[m_Y(X)\right]\mathclose{}} = \mu_Y$ and ${\mathbb{E}\mathopen{}\left[m_Z(X)\right]\mathclose{}} = \mu_Z$, so:
>
> $$\begin{aligned}
> {\mathbb{E}\mathopen{}\left[\mathopen{}\left[m_Y(X) - \mu_Y\right]\mathclose{}\mathopen{}\left[m_Z(X) - \mu_Z\right]\mathclose{}\right]\mathclose{}}
> &= {\mathbb{E}\mathopen{}\left[\mathopen{}\left[m_Y(X) - {\mathbb{E}\mathopen{}\left[m_Y(X)\right]\mathclose{}}\right]\mathclose{}\mathopen{}\left[m_Z(X) - {\mathbb{E}\mathopen{}\left[m_Z(X)\right]\mathclose{}}\right]\mathclose{}\right]\mathclose{}}
> && \text{(substitute the means)} \\
> &= {\operatorname{Cov}\mathopen{}\left(m_Y(X), m_Z(X)\right)\mathclose{}}
> && \text{(definition of covariance)} \\
> &= {\operatorname{Cov}\mathopen{}\left({\mathbb{E}\mathopen{}\left[Y \mid X\right]\mathclose{}}, {\mathbb{E}\mathopen{}\left[Z \mid X\right]\mathclose{}}\right)\mathclose{}}
> && \text{(definitions of } m_Y, m_Z \text{)}
> \end{aligned}$$
>
> Adding the four terms gives the result.

> **NOTE:**
>
> **Lemma 1 (The covariance of a variable with itself is its variance)** For any [random variable](random-variables.llms.md#def-random-variable) $X$ with ${\mathbb{E}\mathopen{}\left[X^2\right]\mathclose{}} < \infty$:
>
> $${\operatorname{Cov}\mathopen{}\left(X,X\right)\mathclose{}} = {\operatorname{Var}\mathopen{}\left(X\right)\mathclose{}}$$

> **NOTE:**
>
> *Proof*. By the [alternative formula for covariance](#thm-alt-cov):
>
> $$\begin{aligned}
> {\operatorname{Cov}\mathopen{}\left(X,X\right)\mathclose{}}
> &= {\mathbb{E}\mathopen{}\left[XX\right]\mathclose{}} - {\mathbb{E}\mathopen{}\left[X\right]\mathclose{}}{\mathbb{E}\mathopen{}\left[X\right]\mathclose{}}
> && \text{(alternative formula for covariance, with } Y = X \text{)}
> \\&= {\mathbb{E}\mathopen{}\left[X^2\right]\mathclose{}} - {\mathopen{}\left({\mathbb{E}\mathopen{}\left[X\right]\mathclose{}}\right)\mathclose{}}^{2}
> && \text{(} XX = X^2 \text{)}
> \\&= {\operatorname{Var}\mathopen{}\left(X\right)\mathclose{}}
> && \text{(simplified expression for variance)}
> \end{aligned}$$

> **NOTE:**
>
> 5MinuteAI explains [covariance and correlation](https://www.youtube.com/watch?v=hiim8HlI81Y) in five minutes, following the University of Washington’s CSE 312 [\[2\]](#ref-fiveminuteai_probstat).

# Definitions on this page

- [Definition 1 (Covariance)](#def-cov)
- [Definition 2 (Correlation)](#def-correlation)
- [Definition 3 (Uncorrelated random variables)](#def-uncorrelated)
- [Definition 4 (Conditional covariance)](#def-cond-cov)

# References

\[1\]

Wikipedia contributors, “Covariance — Wikipedia, the free encyclopedia.” 2026. Available: <https://en.wikipedia.org/wiki/Covariance>

\[2\]

5MinuteAI, “Probability & statistics.” Video playlist on YouTube. Accessed: Oct. 12, 2026. \[Online\]. Available: <https://www.youtube.com/playlist?list=PLeB45KifGiuHesi4PALNZSYZFhViVGQJK>

Back to top
