# Fubini–Tonelli for expectations

Code

- [Show All Code](javascript:void(0))

- [Hide All Code](javascript:void(0))

- 

  ------------------------------------------------------------------------

- [View Source](javascript:void(0))

Published

Last modified: 2027-01-02 03:57:47 (PST)

# 1 Exchanging the order of integration

> **NOTE:**
>
> **Exercise 1 (Expectation of a sum, given a joint PMF)**
>
> Let $(X, Y)$ be [discrete](random-variables.llms.md#def-discrete-rv) with [joint probability mass function (PMF)](joint-conditional.llms.md#def-joint-pmf):
>
> |         | $Y = 0$ | $Y = 1$ |
> |:-------:|:-------:|:-------:|
> | $X = 0$ |  $0.2$  |  $0.3$  |
> | $X = 1$ |  $0.1$  |  $0.4$  |
>
> Compute ${\mathbb{E}\mathopen{}\left[X + Y\right]\mathclose{}}$.

> **NOTE:**
>
> *Solution*. Treating $(X, Y)$ as a single [discrete](random-variables.llms.md#def-discrete-rv) [random](notation.llms.md#def-random) object taking one of the four values $(0,0)$, $(0,1)$, $(1,0)$, $(1,1)$, [LOTUS](expectation.llms.md#thm-lotus) applied to $g(x, y) = x + y$ gives directly:
>
> $$\begin{aligned}
> &{\mathbb{E}\mathopen{}\left[X + Y\right]\mathclose{}} \\
> &= \sum_{x \in \{0,1\}} \sum_{y \in \{0,1\}} (x + y)\,\mathbb{P}(X = x,\, Y = y) && \text{(LOTUS)} \\
> &= (0{+}0)(0.2) + (0{+}1)(0.3) + (1{+}0)(0.1) + (1{+}1)(0.4) && \text{(expand)} \\
> &= 0 + 0.3 + 0.1 + 0.8 && \text{(multiply)} \\
> &= 1.2 && \text{(add)}
> \end{aligned}
> \tag{1}$$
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
> by [linearity of expectation](expectation.llms.md#thm-linearity-expectation).
>
> > **NOTE:**
> >
> > Show code
> >
> > ``` downlit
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
> > Figure 1: [Joint probability mass function](joint-conditional.llms.md#def-joint-pmf) $\mathbb{P}(X = x, Y = y)$. [Marginal](joint-conditional.llms.md#def-marginal) totals: $\mathbb{P}(X = 0) = 0.5$, $\mathbb{P}(X = 1) = 0.5$, $\mathbb{P}(Y = 0) = 0.3$, $\mathbb{P}(Y = 1) = 0.7$.

> **NOTE:**
>
> *Remark*. Note that $X$ and $Y$ are **not** [independent](independence.llms.md#def-indpt) here:
>
> $$\begin{aligned}
> \mathbb{P}(X = 0, Y = 0) &= 0.2 \\
> &\neq 0.15 \\
> &= \mathbb{P}(X = 0)\,\mathbb{P}(Y = 0).
> \end{aligned}
> \tag{2}$$
>
> LOTUS applies regardless, since it requires only the *actual* [joint mass function](joint-conditional.llms.md#def-joint-pmf), not [independence](independence.llms.md#def-indpt).
>
> There are only four $(x,y)$ [pairs](https://morrison-lab.github.io/mcs/chapters/cartesian-products.html#def-ordered-pair) here, so summing them in any order — row by row, column by column, or any other listing — gives the same total by ordinary commutativity and associativity of addition. No further [theorem](https://morrison-lab.github.io/mcs/chapters/direct-proof.html#def-theorem) about interchanging summation order is needed. Once the [support](https://morrison-lab.github.io/mds/indicator-functions.html#def-support) is [countably infinite](https://morrison-lab.github.io/mcs/chapters/cardinality.html#def-countably-infinite), exchanging the order of summation needs a justification, which the Fubini–Tonelli theorem provides.

> **NOTE:**
>
> **Theorem 1 (Fubini–Tonelli theorem, measure-theoretic form)**
>
> Let $\mu_1$ and $\mu_2$ be $\sigma$-finite [measures](https://morrison-lab.github.io/mds/measures-measure-spaces.html#def-measure) on $\sigma$-algebras of [subsets](https://morrison-lab.github.io/mcs/chapters/subsets.html#def-subset) of [sets](https://morrison-lab.github.io/mcs/chapters/sets.html#def-set) $S_1$ and $S_2$, and let $f$ be a [measurable function](https://morrison-lab.github.io/mds/measures-integrals.html#def-measurable-function) on $S_1 \times S_2$. If either
>
> 1.  $f \ge 0$ (Tonelli), or
>
> 2.  $\int_{S_1 \times S_2} \mathopen{}\left|f\right|\mathclose{}\,d(\mu_1 \otimes \mu_2) < \infty$ (Fubini),
>
> then the [integral](https://morrison-lab.github.io/mds/measures-integrals.html#def-integral) of $f$ against the [product measure](https://morrison-lab.github.io/mds/measures-product.html#def-product-measure) $\mu_1 \otimes \mu_2$ equals both [iterated integrals](https://morrison-lab.github.io/mds/calculus-double-integrals.html#def-iterated-integral):
>
> $$\begin{aligned}
> \int_{S_1 \times S_2} f\,d(\mu_1 \otimes \mu_2)
> &= \int_{S_1}\mathopen{}\left(\int_{S_2} f(s_1, s_2)\,d\mu_2(s_2)\right)\mathclose{}\,d\mu_1(s_1)
> \\&= \int_{S_2}\mathopen{}\left(\int_{S_1} f(s_1, s_2)\,d\mu_1(s_1)\right)\mathclose{}\,d\mu_2(s_2)
> \end{aligned}
> \tag{3}$$
>
> In case (b), each inner integral is a [real number](https://morrison-lab.github.io/mcs/chapters/sets.html#def-real-numbers) except on a [set of measure](https://morrison-lab.github.io/mds/measures-measure-spaces.html#def-measure-zero) $0$, which does not affect the outer integral.

> **NOTE:**
>
> *Remark*. For [expectations](expectation.llms.md#def-expectation), we use this measure-theoretic form of the [Fubini–Tonelli theorem](https://morrison-lab.github.io/mds/calculus-double-integrals.html#thm-fubini-tonelli), which lets us exchange the order of [integration](https://morrison-lab.github.io/mds/measures-integrals.html#def-integral) (or summation) over a [product](https://morrison-lab.github.io/mcs/chapters/cartesian-products.html#def-cartesian-product) of $\sigma$-finite [measure spaces](https://morrison-lab.github.io/mds/measures-measure-spaces.html#def-measure-space), provided the [integrand](https://morrison-lab.github.io/mds/calculus-integration.html#def-integrand) is non-negative (Tonelli) or [absolutely integrable](https://morrison-lab.github.io/mds/measures-integrals.html#def-absolutely-integrable) (Fubini). Its [proof](https://morrison-lab.github.io/mcs/chapters/direct-proof.html#def-proof) is beyond these notes’ scope [\[1\]](#ref-billingsley1995probability), Theorem 18.3. [Lebesgue measure](https://morrison-lab.github.io/mds/measures-measure-spaces.html#def-lebesgue-measure) on the [real line](https://morrison-lab.github.io/mcs/chapters/sets.html#def-real-numbers) and [counting measure](https://morrison-lab.github.io/mds/measures-measure-spaces.html#def-counting-measure) on a [countable set](https://morrison-lab.github.io/mcs/chapters/cardinality.html#def-countable-set) are both $\sigma$-finite, which gives the theorem a form stated in terms of a [joint distribution](joint-conditional.llms.md#def-joint-distribution).

> **NOTE:**
>
> **Corollary 1 (Joint-distribution form (without independence; corollary of Fubini–Tonelli))**
>
> Let $(X, Y)$ be [jointly distributed random variables](joint-conditional.llms.md#def-jointly-distributed) whose [joint distribution](joint-conditional.llms.md#def-joint-distribution) has a [density](random-variables.llms.md#def-density-measure) $\mathbb{f}_{X,Y}$ with respect to a product of $\sigma$-finite reference [measures](https://morrison-lab.github.io/mds/measures-measure-spaces.html#def-measure) $\mu_X \otimes \mu_Y$ on $\mathcal{R}(X) \times \mathcal{R}(Y)$, and let $h : \mathcal{R}(X) \times \mathcal{R}(Y) \to \mathbb{R}$ be [measurable](https://morrison-lab.github.io/mds/measures-integrals.html#def-measurable-function). If either
>
> 1.  $h(X, Y) \ge 0$ with [probability](probability-basics.llms.md#def-probability) $1$, or
>
> 2.  ${\mathbb{E}\mathopen{}\left[\mathopen{}\left|h(X, Y)\right|\mathclose{}\right]\mathclose{}} < \infty$,
>
> then the [expectation of](expectation.llms.md#def-expectation) $h(X, Y)$ is an [iterated integral](https://morrison-lab.github.io/mds/calculus-double-integrals.html#def-iterated-integral) against $\mathbb{f}_{X,Y}$, in either order of [integration](https://morrison-lab.github.io/mds/measures-integrals.html#def-integral):
>
> $$\begin{aligned}
> {\mathbb{E}\mathopen{}\left[h(X, Y)\right]\mathclose{}}
> &= \int_{\mathcal{R}(X)}\mathopen{}\left(\int_{\mathcal{R}(Y)} h(x, y)\,\mathbb{f}_{X,Y}(x, y)\,d\mu_Y(y)\right)\mathclose{}\,d\mu_X(x) \\
> &= \int_{\mathcal{R}(Y)}\mathopen{}\left(\int_{\mathcal{R}(X)} h(x, y)\,\mathbb{f}_{X,Y}(x, y)\,d\mu_X(x)\right)\mathclose{}\,d\mu_Y(y)
> \end{aligned}
> \tag{4}$$
>
> The choice of reference measures covers three cases:
>
> - **Both [continuous](random-variables.llms.md#def-continuous-rv):** both measures are [Lebesgue measure](https://morrison-lab.github.io/mds/measures-measure-spaces.html#def-lebesgue-measure). Then $\mathbb{f}_{X,Y}$ is the [joint density](joint-conditional.llms.md#def-joint-pdf), and:
>
>   $$\int_{\mathcal{R}(X)} g(x)\,d\mu_X(x) = \int_{\mathcal{R}(X)} g(x)\,dx
>   \tag{5}$$
>
> - **Both [discrete](random-variables.llms.md#def-discrete-rv):** both measures are [counting measure](https://morrison-lab.github.io/mds/measures-measure-spaces.html#def-counting-measure). Then $\mathbb{f}_{X,Y}$ is the [joint probability mass function](joint-conditional.llms.md#def-joint-pmf), and:
>
>   $$\int_{\mathcal{R}(X)} g(x)\,d\mu_X(x) = \sum_{x \in \mathcal{R}(X)} g(x)
>   \tag{6}$$
>
> - **Mixed** (one continuous, one discrete): one measure is Lebesgue measure, and the other is counting measure. Then $\mathbb{f}_{X,Y}$ is the [joint density-mass function](joint-conditional.llms.md#def-joint-density-mass). If $X$ is continuous and $Y$ is discrete:
>
>   $$\mathbb{f}_{X,Y}(x,y) = {{\mathbb{p}\mathopen{}\left(X = x \mid Y = y\right)\mathclose{}}} \cdot{\mathbb{P}\mathopen{}\left(Y = y\right)\mathclose{}}
>   \tag{7}$$
>
>   If $X$ is discrete and $Y$ is continuous:
>
>   $$\mathbb{f}_{X,Y}(x,y) = {{\mathbb{P}\mathopen{}\left(X = x \mid Y = y\right)\mathclose{}}} \cdot{\mathbb{p}\mathopen{}\left(Y = y\right)\mathclose{}}
>   \tag{8}$$
>
>   The iterated integrals combine an ordinary [integral](https://morrison-lab.github.io/mds/measures-integrals.html#def-integral) with a [sum](https://morrison-lab.github.io/mds/algebra-sums.html#def-summation). The [conditional density](conditional-expectation.llms.md#def-cond-mixed) and the [conditional mass function](conditional-expectation.llms.md#def-cond-mixed-pmf) here are the mixed cases, with the roles of $X$ and $Y$ exchanged.

> **NOTE:**
>
> *Proof*. Apply [Theorem 1](#thm-fubini-tonelli-measure) with $\mu_1 = \mu_X$ and $\mu_2 = \mu_Y$ to the [integrand](https://morrison-lab.github.io/mds/calculus-integration.html#def-integrand) $h(x,y)\,\mathbb{f}_{X,Y}(x,y)$ on $\mathcal{R}(X) \times \mathcal{R}(Y)$. [Lebesgue measure](https://morrison-lab.github.io/mds/measures-measure-spaces.html#def-lebesgue-measure) is $\sigma$-finite, and so is [counting measure](https://morrison-lab.github.io/mds/measures-measure-spaces.html#def-counting-measure) on a [countable set](https://morrison-lab.github.io/mcs/chapters/cardinality.html#def-countable-set). So $\mu_X \otimes \mu_Y$ is $\sigma$-finite in all three cases. The relevant [condition](https://morrison-lab.github.io/mcs/chapters/propositional-logic.html#def-predicate) is (a) when $h \ge 0$ and (b) when ${\mathbb{E}\mathopen{}\left[\mathopen{}\left|h(X, Y)\right|\mathclose{}\right]\mathclose{}} < \infty$. [Independence](independence.llms.md#def-indpt) is not required. When $X$ and $Y$ are [independent](independence.llms.md#def-indpt), $\mathbb{f}_{X,Y}$ is the product of the [densities](random-variables.llms.md#def-density-measure) of the two [marginals](joint-conditional.llms.md#def-marginal):
>
> $$\mathbb{f}_{X,Y}(x,y) = \mathbb{f}_X(x)\,\mathbb{f}_Y(y)
> \tag{9}$$
>
> If also $h(x, y) = g_1(x)\,g_2(y)$, then the [iterated integrals](https://morrison-lab.github.io/mds/calculus-double-integrals.html#def-iterated-integral) factor into separate [integrals](https://morrison-lab.github.io/mds/measures-integrals.html#def-integral) over the marginals.

> **NOTE:**
>
> **Example 1 (Expectation of a product of independent variables)**
>
> Let $X \sim \mathrm{Uniform}(0, 1)$ and $Y \sim \mathrm{Uniform}(0, 2)$, [independently](independence.llms.md#def-indpt) distributed. Compute ${\mathbb{E}\mathopen{}\left[XY\right]\mathclose{}}$.
>
> Apply the both-continuous case of [Corollary 1](#cor-fubini-joint) with $h(x, y) = xy$. The [density](random-variables.llms.md#def-pdf) $\mathbb{f}_X$ is $1$ on $\mathopen{}\left[0, 1\right]\mathclose{}$, and $\mathbb{f}_Y$ is $\tfrac{1}{2}$ on $\mathopen{}\left[0, 2\right]\mathclose{}$. Since $X$ and $Y$ are [independent](independence.llms.md#def-indpt), the [joint density](joint-conditional.llms.md#def-joint-pdf) for $x \in \mathopen{}\left[0, 1\right]\mathclose{}$ and $y \in \mathopen{}\left[0, 2\right]\mathclose{}$ is the product:
>
> $$\begin{aligned}
> \mathbb{f}_{X,Y}(x,y)
> &= \mathbb{f}_X(x)\,\mathbb{f}_Y(y)
> && \text{(independent)} \\
> &= \tfrac{1}{2}
> && \text{(substitute)}
> \end{aligned}
> \tag{10}$$
>
> So the [expectation](expectation.llms.md#def-expectation) is an [iterated integral](https://morrison-lab.github.io/mds/calculus-double-integrals.html#def-iterated-integral):
>
> $$\begin{aligned}
> {\mathbb{E}\mathopen{}\left[XY\right]\mathclose{}}
> &= \int_0^1 \mathopen{}\left(\int_0^2 xy \cdot\tfrac{1}{2}\,dy\right)\mathclose{}\,dx
> && \text{(iterated integral)}
> \\&= \int_0^1 x\mathopen{}\left(\frac{1}{2}\int_0^2 y\,dy\right)\mathclose{}\,dx
> && \text{(factor out)}
> \\&= \int_0^1 x \cdot\frac{1}{2} \cdot\mathopen{}\left[\frac{y^2}{2}\right]\mathclose{}_0^2\,dx
> && \text{(antiderivative of } y \text{)}
> \\&= \int_0^1 x \cdot\frac{1}{2} \cdot 2\,dx
> && \text{(evaluate at the bounds)}
> \\&= \int_0^1 x\,dx
> && \text{(simplify)}
> \\&= \frac{1}{2}
> && \text{(integrate)}
> \end{aligned}
> \tag{11}$$
>
> As a check: ${\mathbb{E}\mathopen{}\left[X\right]\mathclose{}} = \tfrac{1}{2}$, ${\mathbb{E}\mathopen{}\left[Y\right]\mathclose{}} = 1$, and ${\mathbb{E}\mathopen{}\left[X\right]\mathclose{}}{\mathbb{E}\mathopen{}\left[Y\right]\mathclose{}} = \tfrac{1}{2}$.

> **NOTE:**
>
> **Example 2 (When independence fails: a counterexample)**
>
> Correctly applying [Corollary 1](#cor-fubini-joint) requires the *actual* [joint density](joint-conditional.llms.md#def-joint-pdf) $\mathbb{f}_{X,Y}$ — not the product of [marginals](joint-conditional.llms.md#def-marginal) $\mathbb{f}_X(x)\,\mathbb{f}_Y(y)$, which is valid only when $X$ and $Y$ are [independent](independence.llms.md#def-indpt). Using the wrong joint density gives the wrong answer.
>
> Let $X \sim \mathrm{Uniform}(0, 1)$ and let $Y = X$ (so $X$ and $Y$ are perfectly correlated and **not** independent).
>
> **True [expectation](expectation.llms.md#def-expectation):**
>
> $$\begin{aligned}
> {\mathbb{E}\mathopen{}\left[XY\right]\mathclose{}}
> &= {\mathbb{E}\mathopen{}\left[X \cdot X\right]\mathclose{}}
> && \text{(} Y = X \text{)}
> \\&= {\mathbb{E}\mathopen{}\left[X^2\right]\mathclose{}}
> && \text{(} X \cdot X = X^2 \text{)}
> \\&= \int_0^1 x^2\,dx
> && \text{(LOTUS)}
> \\&= \frac{1}{3}
> && \text{(integrate)}
> \end{aligned}
> \tag{12}$$
>
> **Erroneously applying the [product measure](https://morrison-lab.github.io/mds/measures-product.html#def-product-measure):**
>
> Note that Fubini–Tonelli’s own [conditions](https://morrison-lab.github.io/mcs/chapters/propositional-logic.html#def-predicate) still hold here ($h(x,y) = xy$ is nonnegative and [integrable](https://morrison-lab.github.io/mds/measures-integrals.html#def-absolutely-integrable)), so the error is not a failure of [Fubini–Tonelli](https://morrison-lab.github.io/mds/calculus-double-integrals.html#thm-fubini-tonelli) itself. Rather, the error is using the *wrong [measure](https://morrison-lab.github.io/mds/measures-measure-spaces.html#def-measure)*: the [joint distribution](joint-conditional.llms.md#def-joint-distribution) of $(X, X)$ is concentrated on the diagonal $\{(x, x) : x \in [0, 1]\} \subset [0, 1]^2$, which has [Lebesgue measure](https://morrison-lab.github.io/mds/measures-measure-spaces.html#def-lebesgue-measure) zero in $\mathbb{R}^2$. A joint density would give the diagonal a [probability](probability-basics.llms.md#def-probability) of $0$, but the diagonal has probability $1$ here. The [random vector](random-vectors.llms.md#def-random-vector) $(X, X)$ therefore has **no joint density** $\mathbb{f}_{X,Y}$ on $[0, 1]^2$, although [Corollary 1](#cor-fubini-joint) requires one.
>
> The following calculation is what someone would *erroneously* write if they assumed [independence](independence.llms.md#def-indpt) and used $\mathbb{f}_X(x)\,\mathbb{f}_Y(y)$ as a “joint density” — a [function](https://morrison-lab.github.io/mcs/chapters/functions.html#def-function) that does not in fact correspond to the joint distribution of $(X, X)$. The marginals $X \sim \mathrm{Uniform}(0,1)$ and $Y \sim \mathrm{Uniform}(0,1)$ do have [densities](random-variables.llms.md#def-pdf):
>
> $$\begin{aligned}
> \mathbb{f}_X(x) &= 1 \quad \forall x \in \mathopen{}\left[0, 1\right]\mathclose{} \\
> \mathbb{f}_Y(y) &= 1 \quad \forall y \in \mathopen{}\left[0, 1\right]\mathclose{}
> \end{aligned}
> \tag{13}$$
>
> But the *product* $\mathbb{f}_X(x)\,\mathbb{f}_Y(y) = 1$ on $[0, 1]^2$ is the density of an *independent* [pair](https://morrison-lab.github.io/mcs/chapters/cartesian-products.html#def-ordered-pair), not of $(X, X)$, as [Figure 2](#fig-fubini-prob-fail) shows. Integrating $xy$ against that product gives:
>
> $$\begin{aligned}
> &\int_0^1\!\int_0^1 xy \cdot\mathbb{f}_X(x) \cdot\mathbb{f}_Y(y)\,dy\,dx \\
> &= \int_0^1\!\int_0^1 xy\,dy\,dx
> && \text{(} \mathbb{f}_X(x)\,\mathbb{f}_Y(y) = 1 \text{ on } [0, 1]^2 \text{)}
> \\&= \int_0^1 x\mathopen{}\left(\int_0^1 y\,dy\right)\mathclose{}\,dx
> && \text{(factor out)}
> \\&= \int_0^1 x \cdot\frac{1}{2}\,dx
> && \text{(} \textstyle\int_0^1 y\,dy = \tfrac{1}{2} \text{)}
> \\&= \frac{1}{4}
> && \text{(integrate)}
> \end{aligned}
> \tag{14}$$
>
> This calculation recovers ${\mathbb{E}\mathopen{}\left[XY\right]\mathclose{}}$ for *independent* uniforms ($\tfrac{1}{4}$), not ${\mathbb{E}\mathopen{}\left[XX\right]\mathclose{}}$ for the perfectly correlated pair ($\tfrac{1}{3}$). The lesson is that [Corollary 1](#cor-fubini-joint) requires the *actual* joint density $\mathbb{f}_{X,Y}$. For independent $(X, Y)$, this density factors as $\mathbb{f}_X(x)\,\mathbb{f}_Y(y)$. For dependent $(X, Y)$, $\mathbb{f}_{X,Y}$ need not factor. For $(X, X)$, there is no joint density on $\mathbb{R}^2$ at all, so [Corollary 1](#cor-fubini-joint) does not apply.
>
> > **NOTE:**
> >
> > Show code
> >
> > ``` downlit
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
> > Figure 2: Samples from the [joint distribution](joint-conditional.llms.md#def-joint-distribution) of $(X, X)$ (red, on the diagonal) versus an [independent](independence.llms.md#def-indpt) [pair](https://morrison-lab.github.io/mcs/chapters/cartesian-products.html#def-ordered-pair) $(X_1, X_2)$ with the same [marginals](joint-conditional.llms.md#def-marginal) (gray, scattered over $[0, 1]^2$). The actual joint distribution of $(X, X)$ is concentrated on a 1-dimensional diagonal — a [set of Lebesgue measure zero](https://morrison-lab.github.io/mds/measures-measure-spaces.html#def-measure-zero) in $\mathbb{R}^2$ — so $(X, X)$ has no [joint density](joint-conditional.llms.md#def-joint-pdf) on $[0, 1]^2$, and the “$\mathbb{f}_X(x)\,\mathbb{f}_Y(y) = 1$” calculation integrates against the wrong [measure](https://morrison-lab.github.io/mds/measures-measure-spaces.html#def-measure) (the one that the gray dots show).

> **NOTE:**
>
> **Example 3 (Both-continuous case: joint PDF on a non-rectangular support)**
>
> Let $(X, Y)$ have the [joint density](joint-conditional.llms.md#def-joint-pdf) of [Example: A joint density on a triangle](joint-conditional.llms.md#exm-joint-pdf). It is $2$ on the triangle where $0 \le x \le y \le 1$, and $0$ elsewhere, so [Figure 3](#fig-fubini-joint) draws it as a flat roof over that triangle. Compute ${\mathbb{E}\mathopen{}\left[X + Y\right]\mathclose{}}$.
>
> Use [Corollary 1](#cor-fubini-joint), with $x$ from $0$ to $y$ in the inner [integral](https://morrison-lab.github.io/mds/measures-integrals.html#def-integral):
>
> $$\begin{aligned}
> {\mathbb{E}\mathopen{}\left[X + Y\right]\mathclose{}}
> &= \int_0^1\!\int_0^y (x + y) \cdot 2\,dx\,dy
> && \text{(iterated integral)}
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
> \end{aligned}
> \tag{15}$$
>
> > **NOTE:**
> >
> > Show code
> >
> > ``` downlit
> > n_grid <- 51
> > x_seq <- seq(0, 1, length.out = n_grid)
> > y_seq <- seq(0, 1, length.out = n_grid)
> >
> > above_diagonal <- outer(x_seq, y_seq, ">")
> > z_mat <- matrix(2, nrow = n_grid, ncol = n_grid)
> > z_mat[above_diagonal] <- NA
> > z_plot <- t(z_mat)
> > z_range <- c(0, 2.5)
> > x_title <- list(text = "Value of X")
> > y_title <- list(text = "Value of Y")
> > z_title <- list(text = "Joint density")
> > x_axis <- list(title = x_title)
> > y_axis <- list(title = y_title)
> > z_axis <- list(
> >   title = z_title,
> >   range = z_range
> > )
> > camera_eye <- list(
> >   x = 1.6,
> >   y = -1.6,
> >   z = 0.8
> > )
> > camera <- list(eye = camera_eye)
> > scene <- list(
> >   xaxis = x_axis,
> >   yaxis = y_axis,
> >   zaxis = z_axis,
> >   camera = camera,
> >   aspectmode = "cube"
> > )
> >
> > plotly::plot_ly(x = ~x_seq, y = ~y_seq, z = ~z_plot) |>
> >   plotly::add_surface(showscale = FALSE) |>
> >   plotly::layout(scene = scene)
> > ```
> >
> > Figure 3: [Joint density](joint-conditional.llms.md#def-joint-pdf) $\mathbb{f}_{X,Y}(x, y) = 2$ on its triangular [support](https://morrison-lab.github.io/mds/indicator-functions.html#def-support), and zero elsewhere. The total “volume” under the density is $2 \cdot \tfrac{1}{2} = 1$, as required.

> **NOTE:**
>
> **Theorem 2 (Law of iterated expectations: the mean of a conditional expectation is the mean)** Let $X$ and $Y$ be [jointly distributed random variables](joint-conditional.llms.md#def-jointly-distributed). Each is [discrete](random-variables.llms.md#def-discrete-rv) or [continuous](random-variables.llms.md#def-continuous-rv). Let ${\mathbb{p}\mathopen{}\left(X=x,\, Y=y\right)\mathclose{}}$ be their [joint PMF](joint-conditional.llms.md#def-joint-pmf), [joint density](joint-conditional.llms.md#def-joint-pdf), or [joint density-mass function](joint-conditional.llms.md#def-joint-density-mass). Let the [mean](expectation.llms.md#def-expectation) of $\mathopen{}\left|Y\right|\mathclose{}$ be less than infinity. Then the mean of the [conditional expectation of](conditional-expectation.llms.md#def-cond-expectation-rv) $Y$ given $X$ is the mean of $Y$:
>
> $${\mathbb{E}\mathopen{}\left[{{\mathbb{E}\mathopen{}\left[Y \mid X\right]\mathclose{}}}\right]\mathclose{}} = {\mathbb{E}\mathopen{}\left[Y\right]\mathclose{}}
> \tag{16}$$

> **NOTE:**
>
> *Proof*. In every case, ${\mathbb{p}\mathopen{}\left(X=x,\, Y=y\right)\mathclose{}}$ is a [density with respect to a measure](random-variables.llms.md#def-density-measure), the [product measure](https://morrison-lab.github.io/mds/measures-product.html#def-product-measure) $\mu\otimes \nu$. The [measure](https://morrison-lab.github.io/mds/measures-measure-spaces.html#def-measure) $\mu$ belongs to $X$. It is [counting measure](https://morrison-lab.github.io/mds/measures-measure-spaces.html#def-counting-measure) if $X$ is [discrete](random-variables.llms.md#def-discrete-rv), and it is [Lebesgue measure](https://morrison-lab.github.io/mds/measures-measure-spaces.html#def-lebesgue-measure) if $X$ is [continuous](random-variables.llms.md#def-continuous-rv). The measure $\nu$ belongs to $Y$ and follows the same rule. An [integral](https://morrison-lab.github.io/mds/measures-integrals.html#def-integral) against counting measure is a [sum](https://morrison-lab.github.io/mds/algebra-sums.html#def-summation).
>
> **Values of** $X$ that matter. Let $S$ be the [set](https://morrison-lab.github.io/mcs/chapters/sets.html#def-set) of values $x$ where ${\mathbb{p}\mathopen{}\left(X=x\right)\mathclose{}}$ is positive and less than infinity, which are the values where [Definition: Conditional density with respect to a measure](joint-conditional.llms.md#def-cond-density) defines the [conditional density](joint-conditional.llms.md#def-cond-density) of $Y$. The values outside $S$ add nothing to the integrals over $x$:
>
> - Where ${\mathbb{p}\mathopen{}\left(X=x\right)\mathclose{}} = 0$, the integral of ${\mathbb{p}\mathopen{}\left(X=x,\, Y=y\right)\mathclose{}}$ over $y$ is $0$, so ${\mathbb{p}\mathopen{}\left(X=x,\, Y=y\right)\mathclose{}} = 0$ for [almost every](https://morrison-lab.github.io/mds/measures-measure-spaces.html#def-almost-everywhere) $y$.
> - The values with ${\mathbb{p}\mathopen{}\left(X=x\right)\mathclose{}} = \infty$ have [measure](https://morrison-lab.github.io/mds/measures-measure-spaces.html#def-measure-zero) $0$, because the integral of ${\mathbb{p}\mathopen{}\left(X=x\right)\mathclose{}}$ is $1$.
>
> By [Corollary 1](#cor-fubini-joint) with $h(x, y) = \mathopen{}\left|y\right|\mathclose{}$, the integral of $\mathopen{}\left|y\right|\mathclose{} \cdot{\mathbb{p}\mathopen{}\left(X=x,\, Y=y\right)\mathclose{}}$ over $y$ is less than infinity for almost every $x$. So ${{\mathbb{E}\mathopen{}\left[Y \mid X=x\right]\mathclose{}}}$ is defined for almost every $x$ in $S$.
>
> **The mean of** ${{\mathbb{E}\mathopen{}\left[Y \mid X\right]\mathclose{}}}$. [Theorem: An integral against the conditional distribution is an integral against the conditional density](joint-conditional.llms.md#thm-cond-distribution-integral) writes ${{\mathbb{E}\mathopen{}\left[Y \mid X=x\right]\mathclose{}}}$ as an integral against the conditional density, and [Corollary 1](#cor-fubini-joint) with $h(x, y) = y$ gives the last line:
>
> $$\begin{aligned}
> &{\mathbb{E}\mathopen{}\left[{{\mathbb{E}\mathopen{}\left[Y \mid X\right]\mathclose{}}}\right]\mathclose{}}
> \\&= \int_{S} {{\mathbb{E}\mathopen{}\left[Y \mid X=x\right]\mathclose{}}} \cdot{\mathbb{p}\mathopen{}\left(X=x\right)\mathclose{}}\, d\mu(x)
> && \text{(LOTUS)}
> \\&= \int_{S} \mathopen{}\left(\int_{\mathcal{R}(Y)} y \cdot{{\mathbb{p}\mathopen{}\left(Y=y \mid X=x\right)\mathclose{}}}\, d\nu(y)\right)\mathclose{} \cdot{\mathbb{p}\mathopen{}\left(X=x\right)\mathclose{}}\, d\mu(x)
> && \text{(definition)}
> \\&= \int_{S} \int_{\mathcal{R}(Y)} y \cdot{\mathbb{p}\mathopen{}\left(X=x,\, Y=y\right)\mathclose{}}\, d\nu(y)\, d\mu(x)
> && \text{(multiply)}
> \\&= \int_{\mathcal{R}(X)} \int_{\mathcal{R}(Y)} y \cdot{\mathbb{p}\mathopen{}\left(X=x,\, Y=y\right)\mathclose{}}\, d\nu(y)\, d\mu(x)
> && \text{(0 outside } S \text{)}
> \\&= {\mathbb{E}\mathopen{}\left[Y\right]\mathclose{}}
> && \text{(Fubini)}
> \end{aligned}
> \tag{17}$$

> **NOTE:**
>
> *Remark*. Alternate names for this [identity](https://morrison-lab.github.io/mds/algebra-basics.html#def-identity) include: the **tower rule**, the **tower property**, the **law of total [expectation](expectation.llms.md#def-expectation)**, and the **smoothing [theorem](https://morrison-lab.github.io/mcs/chapters/direct-proof.html#def-theorem)**.

> **NOTE:**
>
> **Example 4 (Fuel economy by number of cylinders)**
>
> The Auto data record the number of engine cylinders and the fuel economy (miles per gallon) of 392 car models sold between 1970 and 1982. They come from the StatLib library at Carnegie Mellon University and ship with the book *An Introduction to Statistical Learning*, in the Python package [`ISLP`](https://islp.readthedocs.io/) (`ISLP.load_data("Auto")`) and the R package [`ISLR2`](https://cran.r-project.org/package=ISLR2) (`ISLR2::Auto`). This site has a copy at [`data/auto.csv`](data/auto.csv), and both code tabs below read that file.
>
> Choose one car [at random](probability-basics.llms.md#def-random-choice), each with the same [probability](probability-basics.llms.md#def-probability), and let $X$ be its number of cylinders and $Y$ its miles per gallon. Then $\mathbb{P}(X = x)$ is the [fraction](https://morrison-lab.github.io/mds/algebra-sums.html#def-fraction) of cars with $x$ cylinders, and ${{\mathbb{E}\mathopen{}\left[Y \mid X = x\right]\mathclose{}}}$ from [the definition of conditional expectation](conditional-expectation.llms.md#def-cond-expectation) is the average miles per gallon among those cars. The code below computes both for every $x$, then checks [Theorem 2](#thm-lie) by averaging the [conditional means](conditional-expectation.llms.md#def-cond-expectation) with weights $\mathbb{P}(X = x)$.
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
> ``` downlit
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
> The [conditional mean](conditional-expectation.llms.md#def-cond-expectation) ${{\mathbb{E}\mathopen{}\left[Y \mid X = x\right]\mathclose{}}}$ at each $x$ is a value of [the conditional expectation function](conditional-expectation.llms.md#def-cond-expectation-function). Four-cylinder cars average 29.3 miles per gallon, and eight-cylinder cars average 15.0. Weighting the 5 conditional means by $\mathbb{P}(X = x)$ gives 23.446, which equals the overall average miles per gallon, 23.446, as [Equation 16](#eq-lie) states.

> **NOTE:**
>
> **Theorem 3 (Conditional law of iterated expectations: conditioning on more variables first changes nothing)** Let $X$, $Y$, and $Z$ be [jointly distributed random variables](joint-conditional.llms.md#def-jointly-distributed). Each is [discrete](random-variables.llms.md#def-discrete-rv) or [continuous](random-variables.llms.md#def-continuous-rv). Let ${\mathbb{p}\mathopen{}\left(X=x,\, Y=y,\, Z=z\right)\mathclose{}}$ be a [density](random-variables.llms.md#def-density-measure) of their [joint distribution](joint-conditional.llms.md#def-joint-distribution) with respect to a [product measure](https://morrison-lab.github.io/mds/measures-product.html#def-product-measure), with one factor for each variable: [counting measure](https://morrison-lab.github.io/mds/measures-measure-spaces.html#def-counting-measure) if the variable is discrete, and [Lebesgue measure](https://morrison-lab.github.io/mds/measures-measure-spaces.html#def-lebesgue-measure) if it is continuous. Let the [mean](expectation.llms.md#def-expectation) of $\mathopen{}\left|Y\right|\mathclose{}$ be less than infinity. Then the [conditional expectation of](conditional-expectation.llms.md#def-cond-expectation-general) ${{\mathbb{E}\mathopen{}\left[Y \mid X, Z\right]\mathclose{}}}$ given $Z$ is the conditional expectation of $Y$ given $Z$, with [probability](probability-basics.llms.md#def-probability) 1:
>
> $${{\mathbb{E}\mathopen{}\left[{{\mathbb{E}\mathopen{}\left[Y \mid X, Z\right]\mathclose{}}} \mid Z\right]\mathclose{}}} = {{\mathbb{E}\mathopen{}\left[Y \mid Z\right]\mathclose{}}}
> \tag{18}$$

> **NOTE:**
>
> *Proof*. Choose a value $z$ where ${\mathbb{p}\mathopen{}\left(Z=z\right)\mathclose{}}$ is positive and less than infinity and ${{\mathbb{E}\mathopen{}\left[\mathopen{}\left|Y\right|\mathclose{} \mid Z=z\right]\mathclose{}}}$ is less than infinity. As in the [proof](https://morrison-lab.github.io/mcs/chapters/direct-proof.html#def-proof) of [Theorem 2](#thm-lie), ${\mathbb{p}\mathopen{}\left(Z=z\right)\mathclose{}}$ is positive and less than infinity with [probability](probability-basics.llms.md#def-probability) 1. [Theorem 2](#thm-lie) for $\mathopen{}\left|Y\right|\mathclose{}$ and $Z$ gives ${\mathbb{E}\mathopen{}\left[{{\mathbb{E}\mathopen{}\left[\mathopen{}\left|Y\right|\mathclose{} \mid Z\right]\mathclose{}}}\right]\mathclose{}} = {\mathbb{E}\mathopen{}\left[\mathopen{}\left|Y\right|\mathclose{}\right]\mathclose{}}$, which is less than infinity, so $Z$ takes such a value $z$ with probability 1.
>
> Let $X_z$ and $Y_z$ be two [random variables](random-variables.llms.md#def-random-variable) whose [joint distribution](joint-conditional.llms.md#def-joint-distribution) has the [conditional density](joint-conditional.llms.md#def-cond-density) ${{\mathbb{p}\mathopen{}\left(X=x,\, Y=y \mid Z=z\right)\mathclose{}}}$. Then $X_z$ has the [density](random-variables.llms.md#def-density-measure) ${{\mathbb{p}\mathopen{}\left(X=x \mid Z=z\right)\mathclose{}}}$. Where ${{\mathbb{p}\mathopen{}\left(X=x \mid Z=z\right)\mathclose{}}}$ is positive and less than infinity, the conditional density of $Y_z$ given $X_z = x$ is that of $Y$ given $X=x$ and $Z=z$:
>
> $$\begin{aligned}
> &\frac{{{\mathbb{p}\mathopen{}\left(X=x,\, Y=y \mid Z=z\right)\mathclose{}}}}{{{\mathbb{p}\mathopen{}\left(X=x \mid Z=z\right)\mathclose{}}}}
> \\&= \frac{{\mathbb{p}\mathopen{}\left(X=x,\, Y=y,\, Z=z\right)\mathclose{}} / {\mathbb{p}\mathopen{}\left(Z=z\right)\mathclose{}}}{{\mathbb{p}\mathopen{}\left(X=x,\, Z=z\right)\mathclose{}} / {\mathbb{p}\mathopen{}\left(Z=z\right)\mathclose{}}}
> && \text{(conditional density)}
> \\&= \frac{{\mathbb{p}\mathopen{}\left(X=x,\, Y=y,\, Z=z\right)\mathclose{}}}{{\mathbb{p}\mathopen{}\left(X=x,\, Z=z\right)\mathclose{}}}
> && \text{(cancel } {\mathbb{p}\mathopen{}\left(Z=z\right)\mathclose{}} \text{)}
> \\&= {{\mathbb{p}\mathopen{}\left(Y=y \mid X=x,\, Z=z\right)\mathclose{}}}
> && \text{(conditional density)}
> \end{aligned}
> \tag{19}$$
>
> So for these two variables, the [conditional expectation](conditional-expectation.llms.md#def-cond-expectation) ${{\mathbb{E}\mathopen{}\left[Y_z \mid X_z = x\right]\mathclose{}}}$ is ${{\mathbb{E}\mathopen{}\left[Y \mid X=x,\, Z=z\right]\mathclose{}}}$, and the [mean](expectation.llms.md#def-expectation) ${\mathbb{E}\mathopen{}\left[Y_z\right]\mathclose{}}$ is ${{\mathbb{E}\mathopen{}\left[Y \mid Z=z\right]\mathclose{}}}$. ${{\mathbb{E}\mathopen{}\left[Y \mid X, Z\right]\mathclose{}}}$ is a [function](https://morrison-lab.github.io/mcs/chapters/functions.html#def-function) of $X$ and $Z$, so [Definition: Conditional expectation of a function of](conditional-expectation.llms.md#def-cond-expectation-general) $X$ and $Y$ makes ${{\mathbb{E}\mathopen{}\left[{{\mathbb{E}\mathopen{}\left[Y \mid X, Z\right]\mathclose{}}} \mid Z=z\right]\mathclose{}}}$ the [integral](https://morrison-lab.github.io/mds/measures-integrals.html#def-integral) of ${{\mathbb{E}\mathopen{}\left[Y \mid X=x,\, Z=z\right]\mathclose{}}}$ against the density ${{\mathbb{p}\mathopen{}\left(X=x \mid Z=z\right)\mathclose{}}}$ of $X_z$. This integral is ${\mathbb{E}\mathopen{}\left[{{\mathbb{E}\mathopen{}\left[Y_z \mid X_z\right]\mathclose{}}}\right]\mathclose{}}$, and [Theorem 2](#thm-lie) says that it equals ${\mathbb{E}\mathopen{}\left[Y_z\right]\mathclose{}}$:
>
> $${{\mathbb{E}\mathopen{}\left[{{\mathbb{E}\mathopen{}\left[Y \mid X, Z\right]\mathclose{}}} \mid Z=z\right]\mathclose{}}} = {{\mathbb{E}\mathopen{}\left[Y \mid Z=z\right]\mathclose{}}}
> \tag{20}$$
>
> The two sides are equal at every such $z$, so they are equal as random variables with probability 1.

> **NOTE:**
>
> *Remark*. This [identity](https://morrison-lab.github.io/mds/algebra-basics.html#def-identity) is the tower rule applied conditionally on $Z$.

> **NOTE:**
>
> **Example 5 (The mean of an outcome from its means in two groups)**
>
> Let $X$ be $1$ for a treated person and $0$ for an untreated person, with ${\mathbb{P}\mathopen{}\left(X = 1\right)\mathclose{}} = 0.5$. The [random variable](random-variables.llms.md#def-random-variable) $Y$ has these [conditional expectations](conditional-expectation.llms.md#def-cond-expectation):
>
> $$\begin{aligned}
> {{\mathbb{E}\mathopen{}\left[Y \mid X=1\right]\mathclose{}}} &= 10 \\
> {{\mathbb{E}\mathopen{}\left[Y \mid X=0\right]\mathclose{}}} &= 6
> \end{aligned}
> \tag{21}$$
>
> The [law of iterated expectations](#thm-lie) gives the [mean](expectation.llms.md#def-expectation) of $Y$:
>
> $$\begin{aligned}
> &{\mathbb{E}\mathopen{}\left[Y\right]\mathclose{}}
> \\&= {\mathbb{E}\mathopen{}\left[{{\mathbb{E}\mathopen{}\left[Y \mid X\right]\mathclose{}}}\right]\mathclose{}}
> && \text{(}\href{#eq-lie}{\text{Equation~16}}\text{)}
> \\&= {{\mathbb{E}\mathopen{}\left[Y \mid X=1\right]\mathclose{}}} \cdot{\mathbb{P}\mathopen{}\left(X=1\right)\mathclose{}} + {{\mathbb{E}\mathopen{}\left[Y \mid X=0\right]\mathclose{}}} \cdot{\mathbb{P}\mathopen{}\left(X=0\right)\mathclose{}}
> && \text{(LOTUS)}
> \\&= 10 \cdot 0.5 + 6 \cdot 0.5
> && \text{(substitute)}
> \\&= 5 + 3
> && \text{(multiply)}
> \\&= 8
> && \text{(add)}
> \end{aligned}
> \tag{22}$$

> **NOTE:**
>
> **Corollary 2 (The law of iterated expectations holds for a function of** $X$ and $Y$) Let $X$ be a [random variable](random-variables.llms.md#def-random-variable), and let $Y$ be a random variable or a [random vector](random-vectors.llms.md#def-random-vector). Let $X$ and every coordinate of $Y$ be [discrete](random-variables.llms.md#def-discrete-rv) or [continuous](random-variables.llms.md#def-continuous-rv). Let ${\mathbb{p}\mathopen{}\left(X=x,\, Y=y\right)\mathclose{}}$ be a [density](random-variables.llms.md#def-density-measure) of the [joint distribution](joint-conditional.llms.md#def-joint-distribution) of $X$ and $Y$ with respect to a [product measure](https://morrison-lab.github.io/mds/measures-product.html#def-product-measure), with one factor for $X$ and one for each coordinate of $Y$: [counting measure](https://morrison-lab.github.io/mds/measures-measure-spaces.html#def-counting-measure) for a discrete one, and [Lebesgue measure](https://morrison-lab.github.io/mds/measures-measure-spaces.html#def-lebesgue-measure) for a continuous one. If $Y$ is a random variable, this density is the [joint PMF](joint-conditional.llms.md#def-joint-pmf), [joint density](joint-conditional.llms.md#def-joint-pdf), or [joint density-mass function](joint-conditional.llms.md#def-joint-density-mass). Let $h$ be a [measurable function](https://morrison-lab.github.io/mds/measures-integrals.html#def-measurable-function) of $X$ and $Y$, where the [mean](expectation.llms.md#def-expectation) of $\mathopen{}\left|h(X, Y)\right|\mathclose{}$ is less than infinity. Then the mean of the [conditional expectation of](conditional-expectation.llms.md#def-cond-expectation-general) $h(X, Y)$ given $X$ is the mean of $h(X, Y)$:
>
> $${\mathbb{E}\mathopen{}\left[{{\mathbb{E}\mathopen{}\left[h(X, Y) \mid X\right]\mathclose{}}}\right]\mathclose{}} = {\mathbb{E}\mathopen{}\left[h(X, Y)\right]\mathclose{}}
> \tag{23}$$

> **NOTE:**
>
> *Proof*. Let $\mu$ be the factor of the [product measure](https://morrison-lab.github.io/mds/measures-product.html#def-product-measure) for $X$, and let $\nu$ be the product of the factors for the coordinates of $Y$. Then ${\mathbb{p}\mathopen{}\left(X=x,\, Y=y\right)\mathclose{}}$ is a [density with respect to a measure](random-variables.llms.md#def-density-measure), the product $\mu\otimes \nu$. The rest of this [proof](https://morrison-lab.github.io/mcs/chapters/direct-proof.html#def-proof) uses only this [density](random-variables.llms.md#def-density-measure), the two [measures](https://morrison-lab.github.io/mds/measures-measure-spaces.html#def-measure), and the [ranges](random-variables.llms.md#def-range) of $X$ and $Y$. So it holds for a [random vector](random-vectors.llms.md#def-random-vector) $Y$ as it does for a [random variable](random-variables.llms.md#def-random-variable). Let $S$ be the [set](https://morrison-lab.github.io/mcs/chapters/sets.html#def-set) of values $x$ where ${\mathbb{p}\mathopen{}\left(X=x\right)\mathclose{}}$ is positive and less than infinity. The values outside $S$ add nothing to the [integrals](https://morrison-lab.github.io/mds/measures-integrals.html#def-integral) over $x$, as in the [proof](https://morrison-lab.github.io/mcs/chapters/direct-proof.html#def-proof) of [Theorem 2](#thm-lie). By [Corollary 1](#cor-fubini-joint) with $\mathopen{}\left|h\right|\mathclose{}$ in place of $h$, ${{\mathbb{E}\mathopen{}\left[h(X, Y) \mid X=x\right]\mathclose{}}}$ is defined for [almost every](https://morrison-lab.github.io/mds/measures-measure-spaces.html#def-almost-everywhere) $x$ in $S$. [Theorem: An integral against the conditional distribution is an integral against the conditional density](joint-conditional.llms.md#thm-cond-distribution-integral) writes it as an integral against the [conditional density](joint-conditional.llms.md#def-cond-density), and [Corollary 1](#cor-fubini-joint) gives the last line:
>
> $$\begin{aligned}
> &{\mathbb{E}\mathopen{}\left[{{\mathbb{E}\mathopen{}\left[h(X, Y) \mid X\right]\mathclose{}}}\right]\mathclose{}}
> \\&= \int_{S} {{\mathbb{E}\mathopen{}\left[h(X, Y) \mid X=x\right]\mathclose{}}} \cdot{\mathbb{p}\mathopen{}\left(X=x\right)\mathclose{}}\, d\mu(x)
> && \text{(LOTUS)}
> \\&= \int_{S} \int_{\mathcal{R}(Y)} h(x, y) \cdot{{\mathbb{p}\mathopen{}\left(Y=y \mid X=x\right)\mathclose{}}} \cdot{\mathbb{p}\mathopen{}\left(X=x\right)\mathclose{}}\, d\nu(y)\, d\mu(x)
> && \text{(expand)}
> \\&= \int_{S} \int_{\mathcal{R}(Y)} h(x, y) \cdot{\mathbb{p}\mathopen{}\left(X=x,\, Y=y\right)\mathclose{}}\, d\nu(y)\, d\mu(x)
> && \text{(multiply)}
> \\&= {\mathbb{E}\mathopen{}\left[h(X, Y)\right]\mathclose{}}
> && \text{(Fubini)}
> \end{aligned}
> \tag{24}$$

> **NOTE:**
>
> **Example 6 (The mean of a product from its means in two groups)**
>
> In [Example 5](#exm-lie), take the [function](https://morrison-lab.github.io/mcs/chapters/functions.html#def-function) $h(X, Y) = X \cdot Y$. The product $X \cdot Y$ is $Y$ for a treated person and $0$ for an untreated person. Its [conditional expectations](conditional-expectation.llms.md#def-cond-expectation-general) are:
>
> $$\begin{aligned}
> {{\mathbb{E}\mathopen{}\left[X \cdot Y \mid X=1\right]\mathclose{}}} &= 10 \\
> {{\mathbb{E}\mathopen{}\left[X \cdot Y \mid X=0\right]\mathclose{}}} &= 0
> \end{aligned}
> \tag{25}$$
>
> [Corollary 2](#cor-lie-function) gives the [mean](expectation.llms.md#def-expectation) of the product:
>
> $$\begin{aligned}
> &{\mathbb{E}\mathopen{}\left[X \cdot Y\right]\mathclose{}}
> \\&= {\mathbb{E}\mathopen{}\left[{{\mathbb{E}\mathopen{}\left[X \cdot Y \mid X\right]\mathclose{}}}\right]\mathclose{}}
> && \text{(}\href{#eq-lie-function}{\text{Equation~23}}\text{)}
> \\&= {{\mathbb{E}\mathopen{}\left[X \cdot Y \mid X=1\right]\mathclose{}}} \cdot{\mathbb{P}\mathopen{}\left(X=1\right)\mathclose{}}
> \\&\quad + {{\mathbb{E}\mathopen{}\left[X \cdot Y \mid X=0\right]\mathclose{}}} \cdot{\mathbb{P}\mathopen{}\left(X=0\right)\mathclose{}}
> && \text{(LOTUS)}
> \\&= 10 \cdot 0.5 + 0 \cdot 0.5
> && \text{(substitute)}
> \\&= 5
> && \text{(multiply and add)}
> \end{aligned}
> \tag{26}$$

> **NOTE:**
>
> **Exercise 2 (Both-discrete case, infinite support: joint PMF)**
>
> Let $X$ and $Y$ be [independent](independence.llms.md#def-indpt), each Geometric on
>
> $$\begin{aligned}
> \mathcal{R}(X) &= \mathcal{R}(Y) \\
> &= \{0, 1, 2, \dots\}
> \end{aligned}$$
>
> with $\mathbb{P}(X = x) = (1-p)\,p^x$ for a fixed $p \in (0, 1)$ ($X$ counts the number of failures before the first success in a [sequence](https://morrison-lab.github.io/mcs/chapters/functions.html#def-sequence) of independent trials with success [probability](probability-basics.llms.md#def-probability) $1-p$; likewise for $Y$). Unlike [Exercise 1](#exr-fubini-joint-disc), the [support](https://morrison-lab.github.io/mds/indicator-functions.html#def-support) here is [countably infinite](https://morrison-lab.github.io/mcs/chapters/cardinality.html#def-countably-infinite). The [joint PMF](joint-conditional.llms.md#def-joint-pmf) is $\mathbb{P}(X = x,\, Y = y) = (1-p)^2\,p^{x+y}$.
>
> Compute ${\mathbb{E}\mathopen{}\left[X + Y\right]\mathclose{}}$.

> **NOTE:**
>
> *Solution*. Compute ${\mathbb{E}\mathopen{}\left[X + Y\right]\mathclose{}}$ using [Corollary 1](#cor-fubini-joint) with
>
> $$\begin{aligned}
> \mu_X &= \mu_Y \\
> &= \text{counting measure}
> \end{aligned}$$
>
> and $h(x, y) = x + y$. Since $h(x,y) = x + y \ge 0$ for every $(x,y)$ in this [support](https://morrison-lab.github.io/mds/indicator-functions.html#def-support), [condition](https://morrison-lab.github.io/mcs/chapters/propositional-logic.html#def-predicate) (a) holds, so [Corollary 1](#cor-fubini-joint) (via Tonelli’s [theorem](https://morrison-lab.github.io/mcs/chapters/direct-proof.html#def-theorem)) guarantees the order of this now-infinite double [sum](https://morrison-lab.github.io/mds/algebra-sums.html#def-summation) is exchangeable — unlike for a sum of [finitely many](https://morrison-lab.github.io/mcs/chapters/cardinality.html#def-finite-set) terms, elementary algebra alone could not establish this.
>
> The [derivation](https://morrison-lab.github.io/mcs/chapters/direct-proof.html#def-derivation) uses the standard geometric-series facts $\sum_{y=0}^{\infty} p^y = \frac{1}{1-p}$ and $\sum_{y=0}^{\infty} y\,p^y = \frac{p}{(1-p)^2}$ (e.g. Casella and Berger [\[2\]](#ref-CaseBerg01)). By [Corollary 1](#cor-fubini-joint) (both-discrete case), summing over $y$ first for each fixed $x$:
>
> $$\begin{aligned}
> &{\mathbb{E}\mathopen{}\left[X + Y\right]\mathclose{}}
> \\&= \sum_{x=0}^{\infty} \sum_{y=0}^{\infty} (x + y)\,\mathbb{P}(X = x,\, Y = y)
> && \text{(}\href{#cor-fubini-joint}{\text{Corollary~1}}\text{)}
> \\&= \sum_{x=0}^{\infty} \sum_{y=0}^{\infty} (x + y)(1-p)^2 p^{x+y}
> && \text{(substitute the joint PMF)}
> \\&= \sum_{x=0}^{\infty} (1-p)^2 p^x \sum_{y=0}^{\infty} (x + y)\,p^y
> && \text{(factor out } (1-p)^2 p^x \text{)}
> \\&= \sum_{x=0}^{\infty} (1-p)^2 p^x
>   \mathopen{}\left(x \sum_{y=0}^{\infty} p^y + \sum_{y=0}^{\infty} y\,p^y\right)\mathclose{}
> && \text{(split the inner sum)}
> \\&= \sum_{x=0}^{\infty} (1-p)^2 p^x
>   \mathopen{}\left(\frac{x}{1-p} + \frac{p}{(1-p)^2}\right)\mathclose{}
> && \text{(geometric-series facts)}
> \\&= \sum_{x=0}^{\infty} p^x \mathopen{}\left[x(1-p) + p\right]\mathclose{}
> && \text{(multiply by } (1-p)^2 \text{)}
> \\&= (1-p) \sum_{x=0}^{\infty} x\,p^x + p \sum_{x=0}^{\infty} p^x
> && \text{(split the sum)}
> \\&= (1-p) \cdot\frac{p}{(1-p)^2} + p \cdot\frac{1}{1-p}
> && \text{(geometric-series facts)}
> \\&= \frac{p}{1-p} + \frac{p}{1-p}
> && \text{(cancel } 1 - p \text{)}
> \\&= \frac{2p}{1-p}
> && \text{(add)}
> \end{aligned}
> \tag{27}$$
>
> As a check,
>
> $$\begin{aligned}
> {\mathbb{E}\mathopen{}\left[X\right]\mathclose{}} &= {\mathbb{E}\mathopen{}\left[Y\right]\mathclose{}} \\
> &= \frac{p}{1-p}
> \end{aligned}$$
>
> (the mean of this Geometric [distribution](random-variables.llms.md#def-distribution); Casella and Berger [\[2\]](#ref-CaseBerg01)), so
>
> $$\begin{aligned}
> {\mathbb{E}\mathopen{}\left[X + Y\right]\mathclose{}} &= {\mathbb{E}\mathopen{}\left[X\right]\mathclose{}} + {\mathbb{E}\mathopen{}\left[Y\right]\mathclose{}} \\
> &= \frac{2p}{1-p}
> \end{aligned}$$
>
> by [linearity of expectation](expectation.llms.md#thm-linearity-expectation), matching.
>
> Show code
>
> ``` downlit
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
> With $p = 0.4$, the truncated sums agree with the [closed form](https://morrison-lab.github.io/mcs/chapters/recurrences-growth.html#def-closed-form) $\frac{2p}{1-p} = 1.3333$ up to truncation error, which confirms the closed form. They cannot illustrate Tonelli’s guarantee, though: each truncation is a finite sum, and a finite sum gives the same total in either order, whether or not the [infinite sums](https://morrison-lab.github.io/mds/algebra-polynomials.html#def-infinite-sum) would agree. That the infinite sums agree is what Tonelli’s theorem supplies.

> **NOTE:**
>
> The calculation in [Exercise 2](#exr-fubini-joint-disc-infinite) only needed [condition](https://morrison-lab.github.io/mcs/chapters/propositional-logic.html#def-predicate) (a), $h(X,Y) \ge 0$, because $h(x,y) = x+y$ is nonnegative on this [support](https://morrison-lab.github.io/mds/indicator-functions.html#def-support). For a **signed** $h$, interchanging an infinite double [sum](https://morrison-lab.github.io/mds/algebra-sums.html#def-summation) is not automatically valid — [Corollary 1](#cor-fubini-joint)’s condition (b), ${\mathbb{E}\mathopen{}\left[\mathopen{}\left|h(X,Y)\right|\mathclose{}\right]\mathclose{}} < \infty$, is what licenses it in that case. Without either condition, the two orders can genuinely disagree. A standard example (a signed array, not a [probability distribution](random-variables.llms.md#def-distribution); see e.g. [\[3\]](#ref-rudin1976principles), Theorem 3.54, p. 76 for the general theory of rearranging [series](https://morrison-lab.github.io/mds/algebra-polynomials.html#def-infinite-sum)): let $a_{m,n} = 1$ if $m = n$, $a_{m,n} = -1$ if $m = n+1$, and $a_{m,n} = 0$ otherwise, for $m, n = 0, 1, 2, \dots$. Summing each [row](https://morrison-lab.github.io/lads/linear-algebra-matrices.html#def-matrix-row) $m$ first: row $0$ has only the term $a_{0,0}=1$ (there is no valid $n = -1$), so its row sum is $1$. Every row $m \ge 1$ has $a_{m,m} = 1$ and $a_{m,m-1} = -1$, so its row sum is $0$. Summing the rows then gives $1 + 0 + 0 + \cdots = 1$. Summing each [column](https://morrison-lab.github.io/lads/linear-algebra-matrices.html#def-matrix-column) $n$ first: every column $n \ge 0$ has $a_{n,n} = 1$ and $a_{n+1,n} = -1$, so its column sum is always $0$, and summing the columns then gives $0 + 0 + \cdots = 0$. The two orders give different answers, confirming that a condition like (a) or (b) really is needed once the terms are no longer all nonnegative.

> **NOTE:**
>
> **Exercise 3 (The mean of a continuous variable whose interval depends on a binary variable)**
>
> Let $Y$ be a [Bernoulli](random-variables.llms.md#def-bernoulli) variable with ${\mathbb{P}\mathopen{}\left(Y = 1\right)\mathclose{}} = 0.6$. Given $Y = y$, let $X$ be [uniform](random-variables.llms.md#def-uniform) on the [interval](https://morrison-lab.github.io/mcs/chapters/subsets.html#def-interval) $\mathopen{}\left[0, y + 1\right]\mathclose{}$.
>
> Find ${\mathbb{E}\mathopen{}\left[X\right]\mathclose{}}$.

> **NOTE:**
>
> *Solution 1*.
>
> The [joint density-mass function](joint-conditional.llms.md#def-joint-density-mass) is the [conditional density](conditional-expectation.llms.md#def-cond-mixed) times the [mass](random-variables.llms.md#def-pmf). For $y = 0$ and $x \in \mathopen{}\left[0, 1\right]\mathclose{}$:
>
> $$\begin{aligned}
> {\mathbb{p}\mathopen{}\left(X = x,\, Y = 0\right)\mathclose{}}
> &= {{\mathbb{p}\mathopen{}\left(X = x \mid Y = 0\right)\mathclose{}}} \cdot{\mathbb{P}\mathopen{}\left(Y = 0\right)\mathclose{}}
> && \text{(conditional density)}
> \\&= 1 \cdot 0.4
> && \text{(uniform on } \mathopen{}\left[0, 1\right]\mathclose{} \text{)}
> \\&= 0.4
> && \text{(multiply)}
> \end{aligned}
> \tag{28}$$
>
> For $y = 1$ and $x \in \mathopen{}\left[0, 2\right]\mathclose{}$:
>
> $$\begin{aligned}
> {\mathbb{p}\mathopen{}\left(X = x,\, Y = 1\right)\mathclose{}}
> &= {{\mathbb{p}\mathopen{}\left(X = x \mid Y = 1\right)\mathclose{}}} \cdot{\mathbb{P}\mathopen{}\left(Y = 1\right)\mathclose{}}
> && \text{(conditional density)}
> \\&= \frac{1}{2} \cdot 0.6
> && \text{(uniform on } \mathopen{}\left[0, 2\right]\mathclose{} \text{)}
> \\&= 0.3
> && \text{(multiply)}
> \end{aligned}
> \tag{29}$$
>
> [Corollary 1](#cor-fubini-joint), in its mixed case with $h(x, y) = x$, gives the [mean](expectation.llms.md#def-expectation):
>
> $$\begin{aligned}
> {\mathbb{E}\mathopen{}\left[X\right]\mathclose{}}
> &= \sum_{y = 0}^{1} \int_0^{y + 1} x \cdot{\mathbb{p}\mathopen{}\left(X = x,\, Y = y\right)\mathclose{}}\,dx
> && \text{(iterated integral)}
> \\&= \int_0^1 x \cdot 0.4\,dx + \int_0^2 x \cdot 0.3\,dx
> && \text{(}\href{#eq-fubini-joint-mixed-zero}{\text{Equation~28}}\text{, }\href{#eq-fubini-joint-mixed-one}{\text{Equation~29}}\text{)}
> \\&= 0.4 \cdot\frac{1}{2} + 0.3 \cdot 2
> && \text{(integrate } x \text{)}
> \\&= 0.8
> && \text{(add)}
> \end{aligned}
> \tag{30}$$
>
> [The law of iterated expectations](#thm-lie) gives the same number. It applies, because $X$ is never negative and is at most $2$. Given $Y = y$, the mean of $X$ is the midpoint of its [interval](https://morrison-lab.github.io/mcs/chapters/subsets.html#def-interval), as [Example: Expectation of a uniform random variable](expectation.llms.md#exm-expectation-uniform) shows:
>
> $$\begin{aligned}
> {\mathbb{E}\mathopen{}\left[X\right]\mathclose{}}
> &= \sum_{y = 0}^{1} {{\mathbb{E}\mathopen{}\left[X \mid Y = y\right]\mathclose{}}} \cdot{\mathbb{P}\mathopen{}\left(Y = y\right)\mathclose{}}
> && \text{(iterated expectations)}
> \\&= \frac{1}{2} \cdot 0.4 + 1 \cdot 0.6
> && \text{(midpoints of the intervals)}
> \\&= 0.8
> && \text{(add)}
> \end{aligned}
> \tag{31}$$
>
> In [Figure 4](#fig-fubini-joint-mixed), the area under each line is a [probability](probability-basics.llms.md#def-probability) of $Y$:
>
> $$\begin{aligned}
> 0.4 \cdot 1 &= {\mathbb{P}\mathopen{}\left(Y = 0\right)\mathclose{}}
> \\ 0.3 \cdot 2 &= {\mathbb{P}\mathopen{}\left(Y = 1\right)\mathclose{}}
> \end{aligned}
> \tag{32}$$
>
> > **NOTE:**
> >
> > Show code
> >
> > ``` downlit
> > joint_lines <- tibble::tribble(
> >   ~`Value (x)`, ~`Joint density-mass`, ~`Value of Y`,
> >   0, 0.4, "0",
> >   1, 0.4, "0",
> >   0, 0.3, "1",
> >   2, 0.3, "1"
> > )
> > joint_lines |>
> >   ggplot2::ggplot() +
> >   ggplot2::aes(
> >     x = `Value (x)`,
> >     y = `Joint density-mass`,
> >     linetype = `Value of Y`
> >   ) +
> >   ggplot2::geom_line() +
> >   ggplot2::expand_limits(y = 0) +
> >   ggplot2::theme_bw() +
> >   ggplot2::theme(legend.position = "bottom")
> > ```
> >
> > [![Two flat lines of the joint density-mass function against x. The solid line for Y = 0 is at 0.4 from 0 to 1. The dashed line for Y = 1 is at 0.3 from 0 to 2.](fubini-tonelli_files/figure-html/unnamed-chunk-11-1.png)](fubini-tonelli_files/figure-html/unnamed-chunk-11-1.png "Figure 4: The joint density-mass function for each value of Y.")
> >
> > Figure 4: The [joint density-mass function](joint-conditional.llms.md#def-joint-density-mass) for each value of $Y$.

> **NOTE:**
>
> *Remark*.
>
> [Solution 1](#sol-fubini-joint-mixed) integrates over $x$ first, and then adds over the two values of $Y$. The other order adds first, and then integrates over $x$. Here the two orders give the same number without [Corollary 1](#cor-fubini-joint). The [joint density-mass function](joint-conditional.llms.md#def-joint-density-mass) is $0$ outside each [interval](https://morrison-lab.github.io/mcs/chapters/subsets.html#def-interval), so both [integrals](https://morrison-lab.github.io/mds/measures-integrals.html#def-integral) can run over $\mathopen{}\left[0, 2\right]\mathclose{}$. Then the integral of a [sum](https://morrison-lab.github.io/mds/algebra-sums.html#def-summation) of two [functions](https://morrison-lab.github.io/mcs/chapters/functions.html#def-function) is the sum of their integrals. If $Y$ had infinitely many values, the sum would have infinitely many terms, and the change of order would need [Corollary 1](#cor-fubini-joint).

> **NOTE:**
>
> **Exercise 4 (The mean of a continuous variable whose interval depends on a count)**
>
> Let $q$ be a number in the [open interval](https://morrison-lab.github.io/mcs/chapters/subsets.html#def-open-interval) $(0, 1)$. Let $Y$ be a [random variable](random-variables.llms.md#def-random-variable) with the [mass function](random-variables.llms.md#def-pmf):
>
> $${\mathbb{P}\mathopen{}\left(Y = y\right)\mathclose{}} = (1 - q) \cdot q^y, \quad y \in {\mathbb{Z}_{\geq 0}}
> \tag{33}$$
>
> [Equation 33](#eq-fubini-joint-mixed-infinite-mass) is the mass function of a geometric variable that starts at $0$.
>
> Given $Y = y$, let $X$ be [uniform](random-variables.llms.md#def-uniform) on the [interval](https://morrison-lab.github.io/mcs/chapters/subsets.html#def-interval) $\mathopen{}\left[0, y + 1\right]\mathclose{}$.
>
> Find ${\mathbb{E}\mathopen{}\left[X\right]\mathclose{}}$.

> **NOTE:**
>
> *Solution 2*.
>
> For $x \in \mathopen{}\left[0, y + 1\right]\mathclose{}$, the [joint density-mass function](joint-conditional.llms.md#def-joint-density-mass) is:
>
> $$\begin{aligned}
> {\mathbb{p}\mathopen{}\left(X = x,\, Y = y\right)\mathclose{}}
> &= {{\mathbb{p}\mathopen{}\left(X = x \mid Y = y\right)\mathclose{}}} \cdot{\mathbb{P}\mathopen{}\left(Y = y\right)\mathclose{}}
> && \text{(conditional density)}
> \\&= \frac{1}{y + 1} \cdot(1 - q) \cdot q^y
> && \text{(uniform, }\href{#eq-fubini-joint-mixed-infinite-mass}{\text{Equation~33}}\text{)}
> \end{aligned}
> \tag{34}$$
>
> $Y$ has infinitely many values, so the [mean](expectation.llms.md#def-expectation) of $X$ is an [infinite sum](https://morrison-lab.github.io/mds/algebra-polynomials.html#def-infinite-sum) of [integrals](https://morrison-lab.github.io/mds/measures-integrals.html#def-integral). [Corollary 1](#cor-fubini-joint) with $h(x, y) = x$ allows this form, because $X$ is never negative:
>
> $$\begin{aligned}
> {\mathbb{E}\mathopen{}\left[X\right]\mathclose{}}
> &= \sum_{y = 0}^{\infty} \int_0^{y + 1} x \cdot{\mathbb{p}\mathopen{}\left(X = x,\, Y = y\right)\mathclose{}}\,dx
> && \text{(iterated integral)}
> \\&= \sum_{y = 0}^{\infty} \frac{(1 - q) \cdot q^y}{y + 1} \int_0^{y + 1} x\,dx
> && \text{(}\href{#eq-fubini-joint-mixed-infinite-joint}{\text{Equation~34}}\text{)}
> \\&= \sum_{y = 0}^{\infty} \frac{(1 - q) \cdot q^y}{y + 1} \cdot\frac{(y + 1)^2}{2}
> && \text{(integrate } x \text{)}
> \\&= \frac{1 - q}{2} \sum_{y = 0}^{\infty} (y + 1) \cdot q^y
> && \text{(cancel } y + 1 \text{)}
> \\&= \frac{1 - q}{2} \cdot\frac{1}{(1 - q)^2}
> && \text{(}\href{#eq-fubini-joint-mixed-infinite-series}{\text{Equation~36}}\text{)}
> \\&= \frac{1}{2(1 - q)}
> && \text{(cancel } 1 - q \text{)}
> \end{aligned}
> \tag{35}$$
>
> The infinite sum in the fourth line follows from a change of order. All its terms are positive, so [Theorem 1](#thm-fubini-tonelli-measure) allows the change. Then two geometric [series](https://morrison-lab.github.io/mds/algebra-polynomials.html#def-infinite-sum) give the value [\[2\]](#ref-CaseBerg01):
>
> $$\begin{aligned}
> \sum_{y = 0}^{\infty} (y + 1) \cdot q^y
> &= \sum_{y = 0}^{\infty} \sum_{k = 0}^{y} q^y
> && \text{(} y + 1 \text{ equal terms)}
> \\&= \sum_{k = 0}^{\infty} \sum_{y = k}^{\infty} q^y
> && \text{(change the order)}
> \\&= \sum_{k = 0}^{\infty} \frac{q^k}{1 - q}
> && \text{(geometric series from } q^k \text{)}
> \\&= \frac{1}{(1 - q)^2}
> && \text{(geometric series)}
> \end{aligned}
> \tag{36}$$
>
> [The law of iterated expectations](#thm-lie) gives the same mean. It applies, because $X$ is never negative and its mean is less than infinity. The calculation uses the mean of $Y$:
>
> $$\begin{aligned}
> {\mathbb{E}\mathopen{}\left[Y\right]\mathclose{}}
> &= \sum_{y = 0}^{\infty} y \cdot(1 - q) \cdot q^y
> && \text{(mean of a discrete variable)}
> \\&= \sum_{y=1}^{\infty} y \cdot(1 - q) \cdot q^y
> && \text{(the term at } 0 \text{ is } 0 \text{)}
> \\&= \sum_{y = 0}^{\infty} (y + 1) \cdot(1 - q) \cdot q^{y + 1}
> && \text{(count from } 0 \text{)}
> \\&= (1 - q) \cdot q \sum_{y = 0}^{\infty} (y + 1) \cdot q^y
> && \text{(constant factor)}
> \\&= (1 - q) \cdot q \cdot\frac{1}{(1 - q)^2}
> && \text{(}\href{#eq-fubini-joint-mixed-infinite-series}{\text{Equation~36}}\text{)}
> \\&= \frac{q}{1 - q}
> && \text{(cancel } 1 - q \text{)}
> \end{aligned}
> \tag{37}$$
>
> Given $Y = y$, the mean of $X$ is the midpoint of its [interval](https://morrison-lab.github.io/mcs/chapters/subsets.html#def-interval), as [Example: Expectation of a uniform random variable](expectation.llms.md#exm-expectation-uniform) shows. Then [linearity of expectation](expectation.llms.md#cor-linearity-affine) gives:
>
> $$\begin{aligned}
> {\mathbb{E}\mathopen{}\left[X\right]\mathclose{}}
> &= {\mathbb{E}\mathopen{}\left[{{\mathbb{E}\mathopen{}\left[X \mid Y\right]\mathclose{}}}\right]\mathclose{}}
> && \text{(iterated expectations)}
> \\&= {\mathbb{E}\mathopen{}\left[\frac{Y + 1}{2}\right]\mathclose{}}
> && \text{(midpoint of the interval)}
> \\&= \frac{{\mathbb{E}\mathopen{}\left[Y\right]\mathclose{}} + 1}{2}
> && \text{(linearity)}
> \\&= \frac{1}{2} \cdot\mathopen{}\left(\frac{q}{1 - q} + 1\right)\mathclose{}
> && \text{(}\href{#eq-fubini-joint-mixed-infinite-count}{\text{Equation~37}}\text{)}
> \\&= \frac{1}{2(1 - q)}
> && \text{(common denominator)}
> \end{aligned}
> \tag{38}$$
>
> [Table 1](#tbl-fubini-joint-mixed-infinite) compares [Equation 35](#eq-fubini-joint-mixed-infinite-mean) for $q = 1/2$ with the first 2001 terms of the infinite sum in its third line:
>
> Show code
>
> ``` downlit
> q <- 0.5
> formula_mean <- 1 / (2 * (1 - q))
>
> counts <- 0:2000
> masses <- (1 - q) * q^counts
> conditional_means <- (counts + 1) / 2
> partial_sum <- sum(conditional_means * masses)
>
> tibble::tribble(
>   ~Calculation, ~Mean,
>   "Formula", formula_mean,
>   "Sum of 2001 terms", partial_sum
> ) |>
>   pander::pander()
> ```
>
> > **NOTE:**
> >
> > |    Calculation    | Mean |
> > |:-----------------:|:----:|
> > |      Formula      |  1   |
> > | Sum of 2001 terms |  1   |
> >
> > Table 1: The mean of X for q = 1/2, from two calculations.

# 2 The expectation of an infinite sum

> **NOTE:**
>
> **Exercise 5 (Payments that halve with every flip)**
>
> Flip a fair coin again and again, without end. Flip $i$ pays $2^{-i}$ dollars if it is heads, and nothing if it is tails.
>
> What is the [expectation of](expectation.llms.md#def-expectation) the total payment?

> **NOTE:**
>
> *Solution 3*.
>
> Let $X_i$ be the payment of flip $i$ in dollars. It is $2^{-i}$ with [probability](probability-basics.llms.md#def-probability) $\tfrac{1}{2}$, and $0$ if not, so its [expectation](expectation.llms.md#def-expectation) ${\mathbb{E}\mathopen{}\left[X_i\right]\mathclose{}}$ is $2^{-i} / 2$. [Lemma: Linearity of expectation for finite sums](expectation.llms.md#lem-linearity-finite-sum) adds the expectations of the first $n$ payments:
>
> $$\begin{aligned}
> {\mathbb{E}\mathopen{}\left[\sum_{i= 1}^{n} X_i\right]\mathclose{}}
> &= \sum_{i= 1}^{n} \frac{2^{-i}}{2}
> && \text{(linearity)} \\
> &= \frac{1}{2} \cdot\sum_{i= 1}^{n} 2^{-i}
> && \text{(factor out)} \\
> &= \frac{1}{2} \cdot\mathopen{}\left(1 - 2^{-n}\right)\mathclose{}
> && \text{(geometric sum)}
> \end{aligned}
> \tag{39}$$
>
> The later flips together pay at least $0$. They pay at most $2^{-n}$, which is what they pay if every one of them is heads. Let $Y$ be the total payment. It is never less than $0$ or more than $1$, so ${\mathbb{E}\mathopen{}\left[Y\right]\mathclose{}}$ is defined. [Theorem: The expectation of a random variable is at most the expectation of any variable that is never smaller](expectation.llms.md#thm-expectation-monotone) says that ${\mathbb{E}\mathopen{}\left[Y\right]\mathclose{}}$ is at least the [expected](expectation.llms.md#def-expectation) payment of the first $n$ flips, and at most $2^{-n}$ dollars more:
>
> $${\mathbb{E}\mathopen{}\left[Y\right]\mathclose{}} \in \mathopen{}\left[\frac{1}{2} \cdot\mathopen{}\left(1 - 2^{-n}\right)\mathclose{},\; \frac{1}{2} \cdot\mathopen{}\left(1 - 2^{-n}\right)\mathclose{} + 2^{-n}\right]\mathclose{}
> \tag{40}$$
>
> Both ends [converge to](https://morrison-lab.github.io/mds/algebra-polynomials.html#def-sequence-limit) $\tfrac{1}{2}$ as $n$ grows, so the expected total payment is half a dollar. Half a dollar is also the [infinite sum](https://morrison-lab.github.io/mds/algebra-polynomials.html#def-infinite-sum) of the expected payments $2^{-i} / 2$. Here the [expectation of](expectation.llms.md#def-expectation) an infinite sum is the infinite sum of the expectations.

> **NOTE:**
>
> **Theorem 4 (The expectation of an infinite sum is the sum of the expectations when the expected absolute values have a finite sum)**
>
> Let $X_1, X_2, \ldots$ be [random variables](random-variables.llms.md#def-random-variable) on one [sample space](probability-basics.llms.md#def-sample-space). They can depend on each other in any way. Suppose that the [expectations](expectation.llms.md#def-expectation) of their [absolute values](https://morrison-lab.github.io/mds/algebra-basics.html#def-absolute-value) have a [sum](https://morrison-lab.github.io/mds/algebra-polynomials.html#def-infinite-sum) less than infinity:
>
> $$\sum_{i= 1}^{\infty} {\mathbb{E}\mathopen{}\left[\mathopen{}\left|X_i\right|\mathclose{}\right]\mathclose{}} < \infty
> \tag{41}$$
>
> Then the sum $Y \stackrel{\text{def}}{=}\sum_{i= 1}^{\infty} X_i$ of the variables [converges absolutely](https://morrison-lab.github.io/mds/algebra-series.html#def-absolutely-convergent) with [probability](probability-basics.llms.md#def-probability) $1$. Its [expectation](expectation.llms.md#def-expectation) ${\mathbb{E}\mathopen{}\left[Y\right]\mathclose{}}$ is the sum of the expectations ${\mathbb{E}\mathopen{}\left[X_i\right]\mathclose{}}$ [\[1, Theorem 16.7, Corollary\]](#ref-billingsley1995probability):
>
> $${\mathbb{E}\mathopen{}\left[Y\right]\mathclose{}} = \sum_{i= 1}^{\infty} {\mathbb{E}\mathopen{}\left[X_i\right]\mathclose{}}
> \tag{42}$$

> **NOTE:**
>
> *Proof*. Let $f(i, \omega) \stackrel{\text{def}}{=}X_i(\omega)$ for each [positive integer](https://morrison-lab.github.io/mcs/chapters/sets.html#def-positive-integer) $i$ and each [outcome](probability-basics.llms.md#def-experiment-outcome) $\omega$ in the [sample space](probability-basics.llms.md#def-sample-space) $\Omega$. This [function](https://morrison-lab.github.io/mcs/chapters/functions.html#def-function) is [measurable](https://morrison-lab.github.io/mds/measures-integrals.html#def-measurable-function), because each $X_i$ is.
>
> Two [integrals](https://morrison-lab.github.io/mds/measures-integrals.html#def-integral) of $f$ have a meaning here:
>
> - The integral over $i$ against [counting measure](https://morrison-lab.github.io/mds/measures-measure-spaces.html#def-counting-measure) is a [sum](https://morrison-lab.github.io/mds/algebra-polynomials.html#def-infinite-sum) over $i$.
> - The integral over $\omega$ against the [probability measure](https://morrison-lab.github.io/mds/measures-measure-spaces.html#def-probability-measure) is an [expectation](expectation.llms.md#def-expectation) [\[1, Sec. 21\]](#ref-billingsley1995probability).
>
> Both [measures](https://morrison-lab.github.io/mds/measures-measure-spaces.html#def-measure) are $\sigma$-finite, because the positive integers are [countable](https://morrison-lab.github.io/mcs/chapters/cardinality.html#def-countable-set) and $\Omega$ has [probability](probability-basics.llms.md#def-probability) $1$. So [Theorem 1](#thm-fubini-tonelli-measure) applies. Case (a), for the function $\mathopen{}\left|f\right|\mathclose{}$, gives its integral over both variables:
>
> $$\begin{aligned}
> &\int \mathopen{}\left|f(i, \omega)\right|\mathclose{}\, d(\text{counting measure} \otimes \Pr)
> \\&= \sum_{i= 1}^{\infty} {\mathbb{E}\mathopen{}\left[\mathopen{}\left|X_i\right|\mathclose{}\right]\mathclose{}}
> && \text{(Tonelli)}
> \\&< \infty
> && \text{(}\href{#eq-expectation-infinite-sum-condition}{\text{Equation~41}}\text{)}
> \end{aligned}
> \tag{43}$$
>
> This integral is the same in the other order. So the sum of all $\mathopen{}\left|X_i\right|\mathclose{}$ has an expectation less than infinity. The sum itself is then less than infinity with probability $1$. The sum $Y$ therefore [converges absolutely](https://morrison-lab.github.io/mds/algebra-series.html#def-absolutely-convergent) with probability $1$. Its [absolute value](https://morrison-lab.github.io/mds/algebra-basics.html#def-absolute-value) $\mathopen{}\left|Y\right|\mathclose{}$ is at most the sum of all $\mathopen{}\left|X_i\right|\mathclose{}$, so ${\mathbb{E}\mathopen{}\left[Y\right]\mathclose{}}$ is defined.
>
> Case (b) of [Theorem 1](#thm-fubini-tonelli-measure) holds for $f$ itself. It says that the two orders of [integration](https://morrison-lab.github.io/mds/measures-integrals.html#def-integral) agree, which is [Equation 42](#eq-expectation-infinite-sum).

> **NOTE:**
>
> **Example 7 (The expected number of weeks in which a password is forgotten)**
>
> In each week $i= 1, 2, \ldots$, without end, a person forgets a password with [probability](probability-basics.llms.md#def-probability) $2^{-i}$. The weeks can depend on each other: a person who forgets in one week may write the password down for the next. Let $X_i$ be $1$ if the person forgets in week $i$, and $0$ if not. The [sum](https://morrison-lab.github.io/mds/algebra-polynomials.html#def-infinite-sum) of all $X_i$ is the number of weeks in which the person forgets.
>
> No $X_i$ is negative, so each one is its own [absolute value](https://morrison-lab.github.io/mds/algebra-basics.html#def-absolute-value). [Theorem: Expectation of the Bernoulli distribution](expectation.llms.md#thm-bernoulli-mean) says that its [expectation](expectation.llms.md#def-expectation) is $2^{-i}$. These numbers add up to $1$, so [Theorem 4](#thm-expectation-infinite-sum) applies:
>
> $$\begin{aligned}
> {\mathbb{E}\mathopen{}\left[\sum_{i= 1}^{\infty} X_i\right]\mathclose{}}
> &= \sum_{i= 1}^{\infty} {\mathbb{E}\mathopen{}\left[X_i\right]\mathclose{}}
> && \text{(}\href{#thm-expectation-infinite-sum}{\text{Theorem~4}}\text{)} \\
> &= \sum_{i= 1}^{\infty} 2^{-i}
> && \text{(Bernoulli variables)} \\
> &= 1
> && \text{(geometric series)}
> \end{aligned}
> \tag{44}$$
>
> The person is [expected](expectation.llms.md#def-expectation) to forget the password in one week in total. The calculation did not need to say how the weeks depend on each other.

> **NOTE:**
>
> **Example 8 (The two sides can differ when the expected absolute values have an infinite sum)**
>
> A player bets on [independent](independence.llms.md#def-indpt) flips of a fair coin. The first stake is $1$ dollar. After each loss the player doubles the stake, and after the first win the player stops. Let $X_i$ be the amount won in round $i$, which is negative for a loss, and $0$ if the player stopped before round $i$.
>
> The player reaches round $i$ only by losing all $i- 1$ earlier rounds, with [probability](probability-basics.llms.md#def-probability) $2^{-(i- 1)}$. The stake is then $2^{i- 1}$ dollars. A win and a loss of this stake have the same probability, so ${\mathbb{E}\mathopen{}\left[X_i\right]\mathclose{}} = 0$. The [expectation of](expectation.llms.md#def-expectation) the [absolute value](https://morrison-lab.github.io/mds/algebra-basics.html#def-absolute-value) is $1$ in every round:
>
> $$\begin{aligned}
> {\mathbb{E}\mathopen{}\left[\mathopen{}\left|X_i\right|\mathclose{}\right]\mathclose{}}
> &= 2^{-(i- 1)} \cdot 2^{i- 1}
> && \text{(probability times stake)} \\
> &= 1
> && \text{(multiply)}
> \end{aligned}
> \tag{45}$$
>
> These [expectations](expectation.llms.md#def-expectation) have the [infinite sum](https://morrison-lab.github.io/mds/algebra-polynomials.html#def-infinite-sum) $\infty$, so [Theorem 4](#thm-expectation-infinite-sum) does not apply.
>
> The probability that no win ever comes is at most the probability $2^{-n}$ of $n$ losses, [for every](https://morrison-lab.github.io/mcs/chapters/predicates-quantifiers.html#def-universal-quantifier) $n$, so it is $0$. A win therefore comes at some time with probability $1$. If it comes in round $i$, the player has lost $1 + 2 + \cdots + 2^{i- 2} = 2^{i- 1} - 1$ dollars before it, and wins $2^{i- 1}$ dollars. So the total is $1$ dollar with probability $1$, and its expectation is $1$. The [sum](https://morrison-lab.github.io/mds/algebra-sums.html#def-summation) of the expectations is $0$:
>
> $${\mathbb{E}\mathopen{}\left[\sum_{i= 1}^{\infty} X_i\right]\mathclose{}}
> \ne \sum_{i= 1}^{\infty} {\mathbb{E}\mathopen{}\left[X_i\right]\mathclose{}}
> \tag{46}$$

# 3 Expectation of time-to-event variables

> **NOTE:**
>
> **Theorem 5 (Expectation of time-to-event variables)**
>
> If $T$ is a non-negative [random variable](random-variables.llms.md#def-random-variable) with [survival function](survival-hazard.llms.md#def-surv-fn) $\mathbb{S}(t)$ and a defined [expectation](expectation.llms.md#def-expectation), then the [expectation of](expectation.llms.md#def-expectation) $T$ is the [integral](https://morrison-lab.github.io/mds/measures-integrals.html#def-integral) of its survival function over the positive times:
>
> $${\mathbb{E}\mathopen{}\left[T\right]\mathclose{}} = \int_{t=0}^{\infty} \mathbb{S}(t)\,dt
> \tag{47}$$

> **NOTE:**
>
> *Proof*. We prove the [continuous](random-variables.llms.md#def-continuous-rv) case, in which $T$ has a [density](random-variables.llms.md#def-pdf) $\mathbb{f}$. The [integrand](https://morrison-lab.github.io/mds/calculus-integration.html#def-integrand) $\mathbb{f}(u) \cdot{\mathbb{1}\mathopen{}\left(0 \le t \le u\right)\mathclose{}}$ is non-negative on $[0, \infty) \times [0, \infty)$, so Tonelli’s [theorem](https://morrison-lab.github.io/mcs/chapters/direct-proof.html#def-theorem) (the non-negative case of the [Fubini–Tonelli theorem](https://morrison-lab.github.io/mds/calculus-double-integrals.html#thm-fubini-tonelli); Billingsley [\[1\]](#ref-billingsley1995probability), Theorem 18.3) lets us exchange the order of [integration](https://morrison-lab.github.io/mds/measures-integrals.html#def-integral):
>
> $$\begin{aligned}
> {\mathbb{E}\mathopen{}\left[T\right]\mathclose{}}
> &= \int_{u=0}^{\infty} u\,\mathbb{f}(u)\,du
> && \text{(expectation, with } T \ge 0 \text{)}\\
> &= \int_{u=0}^{\infty}\mathopen{}\left(\int_{t=0}^{u} 1\,dt\right)\mathclose{}\mathbb{f}(u)\,du
> && \text{(} u = \textstyle\int_0^u 1\,dt \text{)}\\
> &= \int_{u=0}^{\infty}\int_{t=0}^{u} \mathbb{f}(u)\,dt\,du
> && \text{(move } \mathbb{f}(u) \text{ inside)}\\
> &= \int_{t=0}^{\infty}\int_{u=t}^{\infty} \mathbb{f}(u)\,du\,dt
> && \text{(exchange the order)}\\
> &= \int_{t=0}^{\infty}\Pr(T>t)\,dt
> && \text{(integral over } (t, \infty) \text{)}\\
> &= \int_{t=0}^{\infty}\mathbb{S}(t)\,dt
> && \text{(survival function)}
> \end{aligned}
> \tag{48}$$
>
> Every equality also holds when $\int_{u=0}^{\infty} u\,\mathbb{f}(u)\,du$ is infinite, because Tonelli’s theorem needs only a non-negative integrand. Therefore $\int_{t=0}^{\infty} \mathbb{S}(t)\,dt$ is a [real number](https://morrison-lab.github.io/mcs/chapters/sets.html#def-real-numbers) [exactly when](https://morrison-lab.github.io/mcs/chapters/propositional-logic.html#def-iff) ${\mathbb{E}\mathopen{}\left[T\right]\mathclose{}}$ is defined.
>
> See [\[4\]](#ref-statproofbook:mean-nnrvar) for an alternative presentation of this [proof](https://morrison-lab.github.io/mcs/chapters/direct-proof.html#def-proof).

> **NOTE:**
>
> **Example 9 (Mean of an exponential random variable via survival function)**
>
> Let $T$ be [exponential with rate](random-variables.llms.md#def-exponential) ${\lambda}> 0$, so $\mathbb{S}(t) = \text{e}^{-{\lambda}t}$ for $t \ge 0$, as computed on the [random variables page](survival-hazard.llms.md#exm-exp-survfn). By [Theorem 5](#thm-surv-mean):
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
> \end{aligned}
> \tag{49}$$

# 4 The expectation of a count

> **NOTE:**
>
> **Exercise 6 (Adding the probabilities of at least one and at least two heads)**
>
> Flip a fair coin twice, where the flips are [independent](independence.llms.md#def-indpt). Let $N$ be the number of heads.
>
> What is ${\Pr\mathopen{}\left(N \ge 1\right)\mathclose{}} + {\Pr\mathopen{}\left(N \ge 2\right)\mathclose{}}$?

> **NOTE:**
>
> *Solution 4*.
>
> Both flips are tails with [probability](probability-basics.llms.md#def-probability) $\tfrac{1}{4}$, and both are heads with probability $\tfrac{1}{4}$:
>
> $$\begin{aligned}
> {\Pr\mathopen{}\left(N \ge 1\right)\mathclose{}} + {\Pr\mathopen{}\left(N \ge 2\right)\mathclose{}}
> &= \mathopen{}\left(1 - \tfrac{1}{4}\right)\mathclose{} + \tfrac{1}{4}
> && \text{(complement rule)} \\
> &= 1
> && \text{(add)}
> \end{aligned}
> \tag{50}$$
>
> The [expected](expectation.llms.md#def-expectation) number of heads is $\tfrac{1}{2} + \tfrac{1}{2} = 1$ too. An [outcome](probability-basics.llms.md#def-experiment-outcome) with two heads is in both [events](probability-basics.llms.md#def-event), so the two probabilities count it twice. An outcome with one head is only in the first event, so they count it once.

> **NOTE:**
>
> **Theorem 6 (The expectation of a count is the sum of the probabilities that it is at least 1, at least 2, and so on)**
>
> Let $N$ be a [random variable](random-variables.llms.md#def-random-variable) whose values are [nonnegative integers](https://morrison-lab.github.io/mcs/chapters/sets.html#def-nonnegative-integers). $N$ has a defined [expectation](expectation.llms.md#def-expectation) [exactly when](https://morrison-lab.github.io/mcs/chapters/propositional-logic.html#def-iff) the [probabilities](probability-basics.llms.md#def-probability) ${\Pr\mathopen{}\left(N \ge k\right)\mathclose{}}$ for $k = 1, 2, \ldots$ have a [sum](https://morrison-lab.github.io/mds/algebra-polynomials.html#def-infinite-sum) less than infinity. The expectation ${\mathbb{E}\mathopen{}\left[N\right]\mathclose{}}$ is then the sum of the probabilities ${\Pr\mathopen{}\left(N \ge k\right)\mathclose{}}$:
>
> $${\mathbb{E}\mathopen{}\left[N\right]\mathclose{}} = \sum_{k = 1}^{\infty} {\Pr\mathopen{}\left(N \ge k\right)\mathclose{}}
> \tag{51}$$

> **NOTE:**
>
> *Proof*. The number $N$ is how many [positive integers](https://morrison-lab.github.io/mcs/chapters/sets.html#def-positive-integer) $k$ are at most $N$:
>
> $$N = \sum_{k = 1}^{\infty} {\mathbb{1}\mathopen{}\left(N \ge k\right)\mathclose{}}
> \tag{52}$$
>
> [Theorem: Expectation of the Bernoulli distribution](expectation.llms.md#thm-bernoulli-mean) says that the [expectation of](expectation.llms.md#def-expectation) ${\mathbb{1}\mathopen{}\left(N \ge k\right)\mathclose{}}$ is ${\Pr\mathopen{}\left(N \ge k\right)\mathclose{}}$.
>
> **Suppose that the [sum](https://morrison-lab.github.io/mds/algebra-polynomials.html#def-infinite-sum) of the [probabilities](probability-basics.llms.md#def-probability) is less than infinity.** The [indicators](https://morrison-lab.github.io/mds/indicator-functions.html#def-predicate-indicator) are never negative, so each is its own [absolute value](https://morrison-lab.github.io/mds/algebra-basics.html#def-absolute-value). Their [expectations](expectation.llms.md#def-expectation) are the probabilities ${\Pr\mathopen{}\left(N \ge k\right)\mathclose{}}$, so [Theorem 4](#thm-expectation-infinite-sum) applies:
>
> $$\begin{aligned}
> {\mathbb{E}\mathopen{}\left[N\right]\mathclose{}}
> &= {\mathbb{E}\mathopen{}\left[\sum_{k = 1}^{\infty} {\mathbb{1}\mathopen{}\left(N \ge k\right)\mathclose{}}\right]\mathclose{}}
> && \text{(}\href{#eq-mean-tail-sum-count}{\text{Equation~52}}\text{)} \\
> &= \sum_{k = 1}^{\infty} {\mathbb{E}\mathopen{}\left[{\mathbb{1}\mathopen{}\left(N \ge k\right)\mathclose{}}\right]\mathclose{}}
> && \text{(}\href{#thm-expectation-infinite-sum}{\text{Theorem~4}}\text{)} \\
> &= \sum_{k = 1}^{\infty} {\Pr\mathopen{}\left(N \ge k\right)\mathclose{}}
> && \text{(mean of an indicator)}
> \end{aligned}
> \tag{53}$$
>
> **Suppose that** $N$ has a defined [expectation](expectation.llms.md#def-expectation). Let $n$ be a positive integer. The first $n$ terms of the sum in [Equation 52](#eq-mean-tail-sum-count) add up to at most $N$. So [Theorem: The expectation of a random variable is at most the expectation of any variable that is never smaller](expectation.llms.md#thm-expectation-monotone) compares their expectations:
>
> $$\begin{aligned}
> \sum_{k = 1}^{n} {\Pr\mathopen{}\left(N \ge k\right)\mathclose{}}
> &= {\mathbb{E}\mathopen{}\left[\sum_{k = 1}^{n} {\mathbb{1}\mathopen{}\left(N \ge k\right)\mathclose{}}\right]\mathclose{}}
> && \text{(linearity)} \\
> &\le {\mathbb{E}\mathopen{}\left[N\right]\mathclose{}}
> && \text{(compare the expectations)}
> \end{aligned}
> \tag{54}$$
>
> The right side is the same [for every](https://morrison-lab.github.io/mcs/chapters/predicates-quantifiers.html#def-universal-quantifier) $n$, so the sum of all the probabilities is at most ${\mathbb{E}\mathopen{}\left[N\right]\mathclose{}}$, and the first case gives [Equation 51](#eq-mean-tail-sum).

> **NOTE:**
>
> **Example 10 (The expectation of the smaller of two dice)**
>
> Roll two fair dice, where the rolls are [independent](independence.llms.md#def-indpt). Let $N$ be the smaller of the two numbers, or the number that both dice show if they agree. $N$ is at least $k$ [exactly when](https://morrison-lab.github.io/mcs/chapters/propositional-logic.html#def-iff) both dice show at least $k$. Each die does so with [probability](probability-basics.llms.md#def-probability) $\tfrac{7 - k}{6}$, because $7 - k$ of its six faces show at least $k$. The rolls are independent, so the two probabilities multiply:
>
> $${\Pr\mathopen{}\left(N \ge k\right)\mathclose{}} = \mathopen{}\left(\frac{7 - k}{6}\right)\mathclose{}^2, \quad k \in {\mathopen{}\left\{1, \ldots, 6\right\}\mathclose{}}
> \tag{55}$$
>
> $N$ is never more than $6$, so the other probabilities are $0$. [Theorem 6](#thm-mean-tail-sum) gives the [expectation](expectation.llms.md#def-expectation) with no need for the [PMF](random-variables.llms.md#def-pmf) of $N$:
>
> $$\begin{aligned}
> {\mathbb{E}\mathopen{}\left[N\right]\mathclose{}}
> &= \sum_{k = 1}^{6} \mathopen{}\left(\frac{7 - k}{6}\right)\mathclose{}^2
> && \text{(}\href{#thm-mean-tail-sum}{\text{Theorem~6}}\text{)} \\
> &= \frac{36 + 25 + 16 + 9 + 4 + 1}{36}
> && \text{(square)} \\
> &= \frac{91}{36}
> && \text{(add)} \\
> &\approx 2.53
> && \text{(divide)}
> \end{aligned}
> \tag{56}$$
>
> In [Figure 5](#fig-smaller-die) the heights of the bars add up to ${\mathbb{E}\mathopen{}\left[N\right]\mathclose{}}$.
>
> > **NOTE:**
> >
> > Show code
> >
> > ``` downlit
> > faces <- 1:6
> > both_at_least <- ((7 - faces) / 6)^2
> > face_names <- as.character(faces)
> > smaller_die <- tibble::tibble(
> >   face = face_names,
> >   at_least = both_at_least
> > )
> > face_label <- "Value"
> > tail_label <- "Probability of at least this value"
> >
> > smaller_die |>
> >   ggplot2::ggplot() +
> >   ggplot2::aes(
> >     x = face,
> >     y = at_least
> >   ) +
> >   ggplot2::geom_col(
> >     width = 1,
> >     fill = "#56B4E9",
> >     color = "white"
> >   ) +
> >   ggplot2::labs(
> >     x = face_label,
> >     y = tail_label
> >   ) +
> >   ggplot2::theme_minimal()
> > ```
> >
> > [![Six touching bars for the values 1 to 6. The height of each bar is the probability that the smaller of two dice is at least that value. The heights fall from 1 through 0.69, 0.44, 0.25, and 0.11 to 0.03.](fubini-tonelli_files/figure-html/unnamed-chunk-12-1.png)](fubini-tonelli_files/figure-html/unnamed-chunk-12-1.png "Figure 5: The probability that the smaller of two dice is at least each value. The heights of the bars add up to the expectation, \tfrac{91}{36}.")
> >
> > Figure 5: The [probability](probability-basics.llms.md#def-probability) that the smaller of two dice is at least each value. The heights of the bars add up to the [expectation](expectation.llms.md#def-expectation), $\tfrac{91}{36}$.

# References

\[1\]

P. Billingsley, *Probability and measure*, 3rd ed. in Wiley series in probability and mathematical statistics. New York: Wiley, 1995.

\[2\]

G. Casella and R. Berger, *Statistical inference*, 2nd ed. Cengage Learning, 2002. Available: <https://www.cengage.com/c/statistical-inference-2e-casella-berger/9780534243128/>

\[3\]

W. Rudin, *Principles of mathematical analysis*, 3rd ed. in International series in pure and applied mathematics. New York: McGraw-Hill, 1976.

\[4\]

J. Soch, “Proof: Expected value of a non-negative random variable.” The Book of Statistical Proofs, 2020. doi: [10.5281/zenodo.4305949](https://doi.org/10.5281/zenodo.4305949).

Back to top
