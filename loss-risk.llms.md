# Loss and risk

Code

- [Show All Code](javascript:void(0))

- [Hide All Code](javascript:void(0))

- 

  ------------------------------------------------------------------------

- [View Source](javascript:void(0))

Published

Last modified: 2027-01-01 08:35:41 (PST)

# 1 Loss, risk, and the best predictor

> **NOTE:**
>
> **Definition 1 (Prediction)** A **prediction** of a [random variable](random-variables.llms.md#def-random-variable) $Y$ is a constant $\hat y$, or a [function](https://morrison-lab.github.io/mcs/chapters/functions.html#def-function) $\hat{Y} \stackrel{\text{def}}{=}g(X)$ of another observable random variable $X$, used as a guess for the value $Y$ takes:
>
> $$\hat y\quad \text{or} \quad \hat{Y} \stackrel{\text{def}}{=}g(X)$$

> **NOTE:**
>
> **Example 1 (Predictions of a die roll)** Let $Y$ be the number shown by a fair six-sided die. The constant $\hat y= 3$ is a [prediction](#def-prediction) of $Y$.
>
> Let $X$ be the [indicator](https://morrison-lab.github.io/mds/indicator-functions.html#def-indicator-function) that $Y$ is even. The [function](https://morrison-lab.github.io/mcs/chapters/functions.html#def-function) $g(X) = 2 + 2X$ is also a prediction of $Y$: it guesses $2$ when $Y$ is [odd](https://morrison-lab.github.io/mcs/chapters/sets.html#def-odd) and $4$ when $Y$ is even.

> **NOTE:**
>
> *Remark 1* (A prediction from a random input is random). When no [covariate](#def-input) or feature is available, a [prediction](#def-prediction) is a single number $\hat y$ (such as a constant $c$). When an informative [random variable](random-variables.llms.md#def-random-variable) $X$ is observed, a prediction is a [function](https://morrison-lab.github.io/mcs/chapters/functions.html#def-function) $g(X)$, which is itself a random variable because $X$ is [random](notation.llms.md#def-random).

> **NOTE:**
>
> **Definition 2 (Loss function)** A **loss function** is a [function](https://morrison-lab.github.io/mcs/chapters/functions.html#def-function) $L$ from [pairs](https://morrison-lab.github.io/mcs/chapters/cartesian-products.html#def-ordered-pair) $(y, \hat{y})$ of an [observed value](random-variables.llms.md#def-realization) $y\in \mathfrak{Y}$ of the [random variable](random-variables.llms.md#def-random-variable) being predicted and a [prediction](#def-prediction) $\hat{y}\in \hat{\mathfrak{Y}}$ of it, to $[0, \infty)$, where $\mathfrak{Y}$ is the [set](https://morrison-lab.github.io/mcs/chapters/sets.html#def-set) of possible values of the random variable and $\hat{\mathfrak{Y}}$ is the set of possible predictions, whose [value](https://morrison-lab.github.io/mcs/chapters/functions.html#def-value) ${L\mathopen{}\left(y, \hat{y}\right)\mathclose{}}$ is the cost of [predicting](#def-prediction) $\hat{y}$ when the observed value is $y$ [\[1\]](#ref-wikipedia_loss_function), [\[2\]](#ref-wiktionary_loss_function):
>
> $$L: \mathfrak{Y}\times \hat{\mathfrak{Y}}\to [0, \infty)
> \tag{1}$$

> **NOTE:**
>
> **Example 2 (A loss function that charges more for overpredicting)** Let $L(y, \hat y)$ cost $2$ per unit of overprediction and $1$ per unit of underprediction:
>
> $$L(y, \hat y) =
> \begin{cases}
> 2\mathopen{}\left(\hat y- y\right)\mathclose{} & \text{if } \hat y> y \\
> y - \hat y& \text{if } \hat y\le y.
> \end{cases}$$
>
> This is a [loss function](#def-loss-function) because it is never negative. For the true value $y = 2$ and the [prediction](#def-prediction) $\hat y= 7$, the loss is $L(2, 7) = 2 \cdot 5 = 10$. For $y = 7$ and $\hat y= 2$, the loss is $L(7, 2) = 5$.

> **NOTE:**
>
> **Definition 3 (Squared error loss)** The **squared error loss** is the [loss function](#def-loss-function) that charges the [square](https://morrison-lab.github.io/mds/algebra-basics.html#def-square) of the [difference](https://morrison-lab.github.io/mds/algebra-basics.html#def-signed-difference) between the true value $y$ and the [prediction](#def-prediction) $\hat y$:
>
> $$L(y, \hat y) \stackrel{\text{def}}{=}{\mathopen{}\left(y - \hat y\right)\mathclose{}}^{2}$$

> **NOTE:**
>
> **Example 3 (Squared error loss for one prediction)** For the true value $y = 2$ and the [prediction](#def-prediction) $\hat y= 7$, the [squared error loss](#def-squared-error-loss) is
>
> $${\mathopen{}\left(2 - 7\right)\mathclose{}}^{2} = 25.$$

> **NOTE:**
>
> **Definition 4 (Absolute error loss)** The **absolute error loss** is the [loss function](#def-loss-function) that charges the [absolute value](https://morrison-lab.github.io/mds/algebra-basics.html#def-absolute-value) of the [difference](https://morrison-lab.github.io/mds/algebra-basics.html#def-signed-difference) between the true value $y$ and the [prediction](#def-prediction) $\hat y$:
>
> $$L(y, \hat y) \stackrel{\text{def}}{=}\mathopen{}\left|y - \hat y\right|\mathclose{}$$

> **NOTE:**
>
> **Example 4 (Absolute error loss for one prediction)** For the true value $y = 2$ and the [prediction](#def-prediction) $\hat y= 7$, the [absolute error loss](#def-absolute-error-loss) is
>
> $$\mathopen{}\left|2 - 7\right|\mathclose{} = 5.$$

> **NOTE:**
>
> *Remark 2* (Squared error loss is the most common choice). Hastie et al. [\[3, p. 18\]](#ref-hastie2009elements) call [squared error loss](#def-squared-error-loss) “by far the most common and convenient” choice.

> **NOTE:**
>
> **Definition 5 (Risk (expected loss))** For a [random variable](random-variables.llms.md#def-random-variable) $Y$ and a [prediction](#def-prediction) $\hat y$ (a constant, or a [function](https://morrison-lab.github.io/mcs/chapters/functions.html#def-function) $g(X)$ of a [random](notation.llms.md#def-random) input $X$), the **risk** is the [expectation](expectation.llms.md#def-expectation) of the [loss](#def-loss-function) [\[4\]](#ref-wikipedia_risk_function):
>
> $$R \stackrel{\text{def}}{=}{\mathbb{E}\mathopen{}\left[L(Y, \hat y)\right]\mathclose{}}$$

> **NOTE:**
>
> **Example 5 (Risk of a constant prediction)** Let $Y$ be a [random variable](random-variables.llms.md#def-random-variable) with $\mathbb{P}(Y = 0) = 0.5$ and $\mathbb{P}(Y = 2) = 0.5$, and use the constant [prediction](#def-prediction) $\hat y= 0$. The [risk](#def-risk) under [squared error loss](#def-squared-error-loss) is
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
> *Remark 3* (Risk measures the quality of a prediction). The quality of a [prediction](#def-prediction) is evaluated using a [loss function](#def-loss-function) and its [expected value](expectation.llms.md#def-expectation), the [risk](#def-risk).

> **NOTE:**
>
> **Exercise 1 (The squared error loss of one prediction)** Suppose that a quantity has the true value $y= 3$, and that its [prediction](#def-prediction) is $\hat{y}= 5$.
>
> What is the [squared error loss](#def-squared-error-loss)?

> **NOTE:**
>
> *Solution 1*. The [squared error loss](#def-squared-error-loss) is the [square](https://morrison-lab.github.io/mds/algebra-basics.html#def-square) of the [difference](https://morrison-lab.github.io/mds/algebra-basics.html#def-signed-difference) between the true value and the [prediction](#def-prediction):
>
> $$\begin{aligned}
> {\mathopen{}\left(y- \hat{y}\right)\mathclose{}}^{2}
> &= {\mathopen{}\left(3 - 5\right)\mathclose{}}^{2}
> && \text{(substitute)} \\
> &= 4
> && \text{(calculate)}
> \end{aligned}
> \tag{2}$$

> **NOTE:**
>
> **Exercise 2 (The absolute error loss of one prediction)** Take the true value and the [prediction](#def-prediction) of [Exercise 1](#exr-loss).
>
> What is the [absolute error loss](#def-absolute-error-loss)?

> **NOTE:**
>
> *Solution 2*. The [absolute error loss](#def-absolute-error-loss) is the [absolute value](https://morrison-lab.github.io/mds/algebra-basics.html#def-absolute-value) of the [difference](https://morrison-lab.github.io/mds/algebra-basics.html#def-signed-difference) between the true value and the [prediction](#def-prediction):
>
> $$\begin{aligned}
> \mathopen{}\left|y- \hat{y}\right|\mathclose{}
> &= \mathopen{}\left|3 - 5\right|\mathclose{}
> && \text{(substitute)} \\
> &= 2
> && \text{(calculate)}
> \end{aligned}
> \tag{3}$$

> **NOTE:**
>
> **Exercise 3 (The squared error risk of predicting 1)**
>
> Let the [discrete random variable](random-variables.llms.md#def-discrete-rv) $Y$ have ${\Pr\mathopen{}\left(Y= 0\right)\mathclose{}} = 0.5$ and ${\Pr\mathopen{}\left(Y= 4\right)\mathclose{}} = 0.5$. Use the constant [prediction](#def-prediction) $c = 1$.
>
> What is the [risk](#def-risk) under [squared error loss](#def-squared-error-loss)?

> **NOTE:**
>
> *Solution 3*. The [risk](#def-risk) under [squared error loss](#def-squared-error-loss) is an [expectation](expectation.llms.md#def-expectation) over the two values of $Y$:
>
> $$\begin{aligned}
> &{\mathbb{E}\mathopen{}\left[{\mathopen{}\left(Y- 1\right)\mathclose{}}^{2}\right]\mathclose{}} \\
> &= 0.5 \cdot{\mathopen{}\left(0 - 1\right)\mathclose{}}^{2} + 0.5 \cdot{\mathopen{}\left(4 - 1\right)\mathclose{}}^{2}
> && \text{(expectation)} \\
> &= 0.5 \cdot 1 + 0.5 \cdot 9
> && \text{(calculate)} \\
> &= 5
> && \text{(add)}
> \end{aligned}
> \tag{4}$$

> **NOTE:**
>
> **Exercise 4 (The absolute error risk of predicting 1)**
>
> Take $Y$ from [Exercise 3](#exr-risk-one), with the same constant [prediction](#def-prediction) $c = 1$.
>
> What is the [risk](#def-risk) under [absolute error loss](#def-absolute-error-loss)?

> **NOTE:**
>
> *Solution 4*. The [risk](#def-risk) under [absolute error loss](#def-absolute-error-loss) is an [expectation](expectation.llms.md#def-expectation) over the two values of $Y$:
>
> $$\begin{aligned}
> &{\mathbb{E}\mathopen{}\left[\mathopen{}\left|Y- 1\right|\mathclose{}\right]\mathclose{}} \\
> &= 0.5 \cdot\mathopen{}\left|0 - 1\right|\mathclose{} + 0.5 \cdot\mathopen{}\left|4 - 1\right|\mathclose{}
> && \text{(expectation)} \\
> &= 0.5 \cdot 1 + 0.5 \cdot 3
> && \text{(calculate)} \\
> &= 2
> && \text{(add)}
> \end{aligned}
> \tag{5}$$

> **NOTE:**
>
> **Exercise 5 (The squared error risk of predicting 2)**
>
> Take $Y$ from [Exercise 3](#exr-risk-one), but use the constant [prediction](#def-prediction) $c = 2$.
>
> What is the [risk](#def-risk) under [squared error loss](#def-squared-error-loss)?

> **NOTE:**
>
> *Solution 5*. The [risk](#def-risk) under [squared error loss](#def-squared-error-loss) is an [expectation](expectation.llms.md#def-expectation) over the two values of $Y$:
>
> $$\begin{aligned}
> &{\mathbb{E}\mathopen{}\left[{\mathopen{}\left(Y- 2\right)\mathclose{}}^{2}\right]\mathclose{}} \\
> &= 0.5 \cdot{\mathopen{}\left(0 - 2\right)\mathclose{}}^{2} + 0.5 \cdot{\mathopen{}\left(4 - 2\right)\mathclose{}}^{2}
> && \text{(expectation)} \\
> &= 0.5 \cdot 4 + 0.5 \cdot 4
> && \text{(calculate)} \\
> &= 4
> && \text{(add)}
> \end{aligned}
> \tag{6}$$

> **NOTE:**
>
> **Exercise 6 (The absolute error risk of predicting 2)**
>
> Take $Y$ from [Exercise 3](#exr-risk-one), but use the constant [prediction](#def-prediction) $c = 2$.
>
> What is the [risk](#def-risk) under [absolute error loss](#def-absolute-error-loss)?

> **NOTE:**
>
> *Solution 6*. The [risk](#def-risk) under [absolute error loss](#def-absolute-error-loss) is an [expectation](expectation.llms.md#def-expectation) over the two values of $Y$:
>
> $$\begin{aligned}
> &{\mathbb{E}\mathopen{}\left[\mathopen{}\left|Y- 2\right|\mathclose{}\right]\mathclose{}} \\
> &= 0.5 \cdot\mathopen{}\left|0 - 2\right|\mathclose{} + 0.5 \cdot\mathopen{}\left|4 - 2\right|\mathclose{}
> && \text{(expectation)} \\
> &= 0.5 \cdot 2 + 0.5 \cdot 2
> && \text{(calculate)} \\
> &= 2
> && \text{(add)}
> \end{aligned}
> \tag{7}$$

> **NOTE:**
>
> **Exercise 7 (The loss that chooses between two predictions)**
>
> Take $Y$ from [Exercise 3](#exr-risk-one). The constant [predictions](#def-prediction) $c = 1$ and $c = 2$ each have a [risk](#def-risk) under each loss.
>
> Under which loss, [squared error loss](#def-squared-error-loss) or [absolute error loss](#def-absolute-error-loss), does one of the two predictions have the smaller risk?

> **NOTE:**
>
> *Solution 7*.
>
> Under [squared error loss](#def-squared-error-loss), the [prediction](#def-prediction) $c = 2$ has the smaller [risk](#def-risk): it is $4$ by [Equation 6](#eq-sol-risk-two), against $5$ by [Equation 4](#eq-sol-risk-one). Under [absolute error loss](#def-absolute-error-loss), both risks are $2$, by [Equation 5](#eq-sol-risk-one-absolute) and [Equation 7](#eq-sol-risk-two-absolute), so this loss does not choose between the two predictions.
>
> The prediction that squared error loss chooses is the [expectation of](expectation.llms.md#def-expectation) $Y$:
>
> $$\begin{aligned}
> {\mathbb{E}\mathopen{}\left[Y\right]\mathclose{}}
> &= 0.5 \cdot 0 + 0.5 \cdot 4
> && \text{(expectation)} \\
> &= 2
> && \text{(calculate)}
> \end{aligned}
> \tag{8}$$

> **NOTE:**
>
> **Exercise 8 (The absolute error risk of any constant between the two values)**
>
> Take $Y$ from [Exercise 3](#exr-risk-one), and let $c \in \mathopen{}\left[0, 4\right]\mathclose{}$ be a constant [prediction](#def-prediction).
>
> What is the [risk](#def-risk) of $c$ under [absolute error loss](#def-absolute-error-loss)?

> **NOTE:**
>
> *Solution 8*.
>
> Since $c \in \mathopen{}\left[0, 4\right]\mathclose{}$, the two [absolute](https://morrison-lab.github.io/mds/algebra-basics.html#def-absolute-value) errors are $c$ and $4 - c$:
>
> $$\begin{aligned}
> {\mathbb{E}\mathopen{}\left[\mathopen{}\left|Y- c\right|\mathclose{}\right]\mathclose{}}
> &= 0.5 \cdot\mathopen{}\left|0 - c\right|\mathclose{} + 0.5 \cdot\mathopen{}\left|4 - c\right|\mathclose{}
> && \text{(expectation)} \\
> &= 0.5 \cdot c + 0.5 \cdot\mathopen{}\left(4 - c\right)\mathclose{}
> && \text{(simplify)} \\
> &= 2
> && \text{(add)}
> \end{aligned}
> \tag{9}$$
>
> The [risk](#def-risk) is $2$ for every such $c$.

> **NOTE:**
>
> *Remark 4* (The ranking of two predictions depends on the loss). The two constant [predictions](#def-prediction) of [Exercise 7](#exr-risk-choose) have different [risks](#def-risk) under [squared error loss](#def-squared-error-loss), but the same risk under [absolute error loss](#def-absolute-error-loss). Under absolute error loss, every constant prediction from $0$ to $4$ has that same risk, by [Equation 9](#eq-sol-risk-absolute-any). So a prediction that is worse than another under one loss can be just as good under another loss.

> **NOTE:**
>
> **Exercise 9 (The best predictor of a small joint distribution)** Let $(X, Y)$ be [jointly distributed](joint-conditional.llms.md#def-jointly-distributed) [discrete random variables](random-variables.llms.md#def-discrete-rv). Let ${\Pr\mathopen{}\left(X= 0\right)\mathclose{}} = 0.5$ and ${\Pr\mathopen{}\left(X= 1\right)\mathclose{}} = 0.5$.
>
> - Given $X= 0$, $Y$ is $0$ or $2$, each with [conditional probability](probability-basics.llms.md#def-conditional-prob) $0.5$.
> - Given $X= 1$, $Y$ is $4$ or $6$, each with conditional probability $0.5$.
>
> What is the [conditional expectation function](conditional-expectation.llms.md#def-cond-expectation-function) ${m^*\mathopen{}\left(X\right)\mathclose{}} \stackrel{\text{def}}{=}{{\mathbb{E}\mathopen{}\left[Y \mid X\right]\mathclose{}}}$?

> **NOTE:**
>
> *Solution 9*. Given $X= 0$, the [conditional mean](conditional-expectation.llms.md#def-cond-expectation) is:
>
> $$\begin{aligned}
> {{\mathbb{E}\mathopen{}\left[Y \mid X= 0\right]\mathclose{}}}
> &= 0.5 \cdot 0 + 0.5 \cdot 2
> && \text{(expectation)} \\
> &= 1
> && \text{(calculate)}
> \end{aligned}
> \tag{10}$$
>
> Given $X= 1$, it is:
>
> $$\begin{aligned}
> {{\mathbb{E}\mathopen{}\left[Y \mid X= 1\right]\mathclose{}}}
> &= 0.5 \cdot 4 + 0.5 \cdot 6
> && \text{(expectation)} \\
> &= 5
> && \text{(calculate)}
> \end{aligned}
> \tag{11}$$
>
> So, for both values of $X$:
>
> $${m^*\mathopen{}\left(X\right)\mathclose{}} = 1 + 4X
> \tag{12}$$

> **NOTE:**
>
> **Exercise 10 (The marginal mean from the conditional means)** Take $X$ and $Y$ from [Exercise 9](#exr-best-predictor).
>
> What is the [marginal](joint-conditional.llms.md#def-marginal) [mean](expectation.llms.md#def-expectation) ${\mathbb{E}\mathopen{}\left[Y\right]\mathclose{}}$?

> **NOTE:**
>
> *Solution 10*. By [the law of iterated expectations](fubini-tonelli.llms.md#thm-lie), the [marginal](joint-conditional.llms.md#def-marginal) [mean](expectation.llms.md#def-expectation) is the mean of the values in [Equation 10](#eq-sol-best-predictor-zero) and [Equation 11](#eq-sol-best-predictor-one):
>
> $$\begin{aligned}
> {\mathbb{E}\mathopen{}\left[Y\right]\mathclose{}}
> &= {\mathbb{E}\mathopen{}\left[{{\mathbb{E}\mathopen{}\left[Y \mid X\right]\mathclose{}}}\right]\mathclose{}}
> && \text{(iterated expectations)} \\
> &= 0.5 \cdot 1 + 0.5 \cdot 5
> && \text{(expectation)} \\
> &= 3
> && \text{(calculate)}
> \end{aligned}
> \tag{13}$$

> **NOTE:**
>
> **Exercise 11 (The risk of predicting the marginal mean)** Take $X$ and $Y$ from [Exercise 9](#exr-best-predictor). Let $m_1\mathopen{}\left(X\right)\mathclose{} \stackrel{\text{def}}{=}{\mathbb{E}\mathopen{}\left[Y\right]\mathclose{}}$ be the constant [prediction](#def-prediction) that ignores $X$.
>
> What is its [risk](#def-risk) under [squared error loss](#def-squared-error-loss)?

> **NOTE:**
>
> *Solution 11*. By [Equation 13](#eq-sol-best-predictor-mean), the constant [prediction](#def-prediction) $m_1\mathopen{}\left(X\right)\mathclose{}$ is always $3$.
>
> Given $X= 0$, the [conditional mean](conditional-expectation.llms.md#def-cond-expectation) of the [squared error loss](#def-squared-error-loss) is:
>
> $$\begin{aligned}
> &{{\mathbb{E}\mathopen{}\left[{\mathopen{}\left(Y- 3\right)\mathclose{}}^{2} \mid X= 0\right]\mathclose{}}} \\
> &= 0.5 \cdot{\mathopen{}\left(0 - 3\right)\mathclose{}}^{2} + 0.5 \cdot{\mathopen{}\left(2 - 3\right)\mathclose{}}^{2}
> && \text{(expectation)} \\
> &= 5
> && \text{(calculate)}
> \end{aligned}
> \tag{14}$$
>
> Given $X= 1$, it is:
>
> $$\begin{aligned}
> &{{\mathbb{E}\mathopen{}\left[{\mathopen{}\left(Y- 3\right)\mathclose{}}^{2} \mid X= 1\right]\mathclose{}}} \\
> &= 0.5 \cdot{\mathopen{}\left(4 - 3\right)\mathclose{}}^{2} + 0.5 \cdot{\mathopen{}\left(6 - 3\right)\mathclose{}}^{2}
> && \text{(expectation)} \\
> &= 5
> && \text{(calculate)}
> \end{aligned}
> \tag{15}$$
>
> By [the law of iterated expectations](fubini-tonelli.llms.md#thm-lie), the [risk](#def-risk) is the mean of these two values:
>
> $$\begin{aligned}
> {\mathbb{E}\mathopen{}\left[{\mathopen{}\left(Y- m_1\mathopen{}\left(X\right)\mathclose{}\right)\mathclose{}}^{2}\right]\mathclose{}}
> &= 0.5 \cdot 5 + 0.5 \cdot 5
> && \text{(expectation)} \\
> &= 5
> && \text{(calculate)}
> \end{aligned}
> \tag{16}$$

> **NOTE:**
>
> **Exercise 12 (The risk of a line through the origin)** Take $X$ and $Y$ from [Exercise 9](#exr-best-predictor). Let $m_2\mathopen{}\left(X\right)\mathclose{} \stackrel{\text{def}}{=}4X$ be a [prediction](#def-prediction).
>
> What is its [risk](#def-risk) under [squared error loss](#def-squared-error-loss)?

> **NOTE:**
>
> *Solution 12*. The [prediction](#def-prediction) $m_2\mathopen{}\left(X\right)\mathclose{} = 4X$ is $0$ when $X= 0$ and $4$ when $X= 1$.
>
> Given $X= 0$, the [conditional mean](conditional-expectation.llms.md#def-cond-expectation) of the [squared error loss](#def-squared-error-loss) is:
>
> $$\begin{aligned}
> &{{\mathbb{E}\mathopen{}\left[{\mathopen{}\left(Y- 0\right)\mathclose{}}^{2} \mid X= 0\right]\mathclose{}}} \\
> &= 0.5 \cdot{\mathopen{}\left(0 - 0\right)\mathclose{}}^{2} + 0.5 \cdot{\mathopen{}\left(2 - 0\right)\mathclose{}}^{2}
> && \text{(expectation)} \\
> &= 2
> && \text{(calculate)}
> \end{aligned}
> \tag{17}$$
>
> Given $X= 1$, it is:
>
> $$\begin{aligned}
> &{{\mathbb{E}\mathopen{}\left[{\mathopen{}\left(Y- 4\right)\mathclose{}}^{2} \mid X= 1\right]\mathclose{}}} \\
> &= 0.5 \cdot{\mathopen{}\left(4 - 4\right)\mathclose{}}^{2} + 0.5 \cdot{\mathopen{}\left(6 - 4\right)\mathclose{}}^{2}
> && \text{(expectation)} \\
> &= 2
> && \text{(calculate)}
> \end{aligned}
> \tag{18}$$
>
> By [the law of iterated expectations](fubini-tonelli.llms.md#thm-lie), the [risk](#def-risk) is the mean of these two values:
>
> $$\begin{aligned}
> {\mathbb{E}\mathopen{}\left[{\mathopen{}\left(Y- m_2\mathopen{}\left(X\right)\mathclose{}\right)\mathclose{}}^{2}\right]\mathclose{}}
> &= 0.5 \cdot 2 + 0.5 \cdot 2
> && \text{(expectation)} \\
> &= 2
> && \text{(calculate)}
> \end{aligned}
> \tag{19}$$

> **NOTE:**
>
> **Exercise 13 (The risk of the best predictor)** Take $X$ and $Y$ from [Exercise 9](#exr-best-predictor). Use the [conditional expectation function](conditional-expectation.llms.md#def-cond-expectation-function) ${m^*\mathopen{}\left(X\right)\mathclose{}}$ as the [prediction](#def-prediction).
>
> What is its [risk](#def-risk) under [squared error loss](#def-squared-error-loss)?

> **NOTE:**
>
> *Solution 13*. By [Equation 12](#eq-sol-best-predictor), the [prediction](#def-prediction) ${m^*\mathopen{}\left(X\right)\mathclose{}}$ is $1$ when $X= 0$ and $5$ when $X= 1$.
>
> Given $X= 0$, the [conditional mean](conditional-expectation.llms.md#def-cond-expectation) of the [squared error loss](#def-squared-error-loss) is:
>
> $$\begin{aligned}
> &{{\mathbb{E}\mathopen{}\left[{\mathopen{}\left(Y- 1\right)\mathclose{}}^{2} \mid X= 0\right]\mathclose{}}} \\
> &= 0.5 \cdot{\mathopen{}\left(0 - 1\right)\mathclose{}}^{2} + 0.5 \cdot{\mathopen{}\left(2 - 1\right)\mathclose{}}^{2}
> && \text{(expectation)} \\
> &= 1
> && \text{(calculate)}
> \end{aligned}
> \tag{20}$$
>
> Given $X= 1$, it is:
>
> $$\begin{aligned}
> &{{\mathbb{E}\mathopen{}\left[{\mathopen{}\left(Y- 5\right)\mathclose{}}^{2} \mid X= 1\right]\mathclose{}}} \\
> &= 0.5 \cdot{\mathopen{}\left(4 - 5\right)\mathclose{}}^{2} + 0.5 \cdot{\mathopen{}\left(6 - 5\right)\mathclose{}}^{2}
> && \text{(expectation)} \\
> &= 1
> && \text{(calculate)}
> \end{aligned}
> \tag{21}$$
>
> By [the law of iterated expectations](fubini-tonelli.llms.md#thm-lie), the [risk](#def-risk) is the mean of these two values:
>
> $$\begin{aligned}
> {\mathbb{E}\mathopen{}\left[{\mathopen{}\left(Y- {m^*\mathopen{}\left(X\right)\mathclose{}}\right)\mathclose{}}^{2}\right]\mathclose{}}
> &= 0.5 \cdot 1 + 0.5 \cdot 1
> && \text{(expectation)} \\
> &= 1
> && \text{(calculate)}
> \end{aligned}
> \tag{22}$$

> **NOTE:**
>
> **Exercise 14 (The predictor with the lowest risk)** Take the [predictions](#def-prediction) $m_1$ of [Exercise 11](#exr-best-predictor-constant), $m_2$ of [Exercise 12](#exr-best-predictor-line), and $m^*$ of [Exercise 9](#exr-best-predictor).
>
> Which one has the lowest [risk](#def-risk) under [squared error loss](#def-squared-error-loss)?

> **NOTE:**
>
> *Solution 14*. The [conditional expectation function](conditional-expectation.llms.md#def-cond-expectation-function) $m^*$ has the lowest [risk](#def-risk):
>
> - $m_1$ has risk $5$, by [Equation 16](#eq-sol-best-predictor-constant).
> - $m_2$ has risk $2$, by [Equation 19](#eq-sol-best-predictor-line).
> - $m^*$ has risk $1$, by [Equation 22](#eq-sol-best-predictor-risk).

> **NOTE:**
>
> **Definition 6 (Outcome)** The **outcome** $Y$ of a data point is the [random variable](random-variables.llms.md#def-random-variable) whose value a [prediction](#def-prediction) tries to guess.

> **NOTE:**
>
> **Example 6 (The outcome in the best-predictor exercise)** In [Exercise 9](#exr-best-predictor), the [outcome](#def-outcome) $Y$ takes the values $0$ and $2$ when the input is $0$, and the values $4$ and $6$ when the input is $1$.

> **NOTE:**
>
> **Definition 7 (Input)** The **input** $X$ of a data point (also called its **predictor** or **covariate**) is the observed [random variable](random-variables.llms.md#def-random-variable) from which a [prediction](#def-prediction) of its [outcome](#def-outcome) is computed.

> **NOTE:**
>
> **Example 7 (The input in the best-predictor exercise)** In [Exercise 9](#exr-best-predictor), the [input](#def-input) $X$ takes the values $0$ and $1$, each with [probability](probability-basics.llms.md#def-probability) $0.5$.

> **NOTE:**
>
> **Definition 8 (Prediction function)** A **prediction function** $m$ is a [function](https://morrison-lab.github.io/mcs/chapters/functions.html#def-function) that takes a value $x$ of the [input](#def-input) and returns a [prediction](#def-prediction) $\hat{y}$ of the [outcome](#def-outcome):
>
> $$\hat{y}= {m\mathopen{}\left(x\right)\mathclose{}}
> \tag{23}$$

> **NOTE:**
>
> **Example 8 (A constant prediction function)** In [Exercise 9](#exr-best-predictor), the [function](https://morrison-lab.github.io/mcs/chapters/functions.html#def-function) $m_1\mathopen{}\left(x\right)\mathclose{} = 3$ is a [prediction function](#def-prediction-function): it returns the [prediction](#def-prediction) $3$ for every value of the [input](#def-input).

> **NOTE:**
>
> **Definition 9 (New observation)** A **new observation** is an [input](#def-input) and [outcome](#def-outcome) [pair](https://morrison-lab.github.io/mcs/chapters/cartesian-products.html#def-ordered-pair) $(X, Y)$ with the same [joint distribution](joint-conditional.llms.md#def-joint-distribution) as the observations used to choose the [prediction](#def-prediction), [statistically independent](independence.llms.md#def-indpt) of them, whose input is observed and whose outcome is not yet observed. When the observations used to choose the prediction are $(X_1, Y_1), \ldots, (X_{n}, Y_{n})$, having the same joint distribution is the [condition](https://morrison-lab.github.io/mcs/chapters/propositional-logic.html#def-predicate) that, for every observation $i\in {\mathopen{}\left\{1, \ldots, n\right\}\mathclose{}}$ and every [set](https://morrison-lab.github.io/mcs/chapters/sets.html#def-set) $A$ of [pairs](https://morrison-lab.github.io/mcs/chapters/cartesian-products.html#def-ordered-pair) of values:
>
> $${\Pr\mathopen{}\left((X, Y) \in A\right)\mathclose{}} = {\Pr\mathopen{}\left((X_{i}, Y_{i}) \in A\right)\mathclose{}}
> \tag{24}$$

> **NOTE:**
>
> **Example 9 (A new observation in the best-predictor exercise)** In [Exercise 9](#exr-best-predictor), suppose the [new observation](#def-new-observation) $(X, Y)$ satisfies the suppositions of its [definition](#def-new-observation), with the [joint distribution](joint-conditional.llms.md#def-joint-distribution) given in the exercise as the population it is drawn from. Suppose also that its [input](#def-input) is observed to be $X= 1$. Then its unobserved [outcome](#def-outcome) is $4$ or $6$ with equal [probability](probability-basics.llms.md#def-probability), and a [prediction](#def-prediction) of $5$ is a guess for that outcome.

> **NOTE:**
>
> **Definition 10 (Prediction error)** The **prediction error** of a [prediction](#def-prediction) $\hat{Y}$ of an [outcome](#def-outcome) $Y$ is the prediction minus the outcome:
>
> $${\mathbb{e}\mathopen{}\left(\hat{Y}\right)\mathclose{}} \stackrel{\text{def}}{=}\hat{Y} - Y$$

> **NOTE:**
>
> **Example 10 (Prediction error in the best-predictor exercise)** In [Exercise 9](#exr-best-predictor), consider the constant [prediction](#def-prediction) $m_1\mathopen{}\left(X\right)\mathclose{} = 3$. Its [prediction error](#def-prediction-error) is ${\mathbb{e}\mathopen{}\left(m_1\right)\mathclose{}} = 3 - Y$. This is $3$ when $Y= 0$. It is $-3$ when $Y= 6$.

> **NOTE:**
>
> *Remark 5* (The prediction error of a prediction function). A [prediction function](#def-prediction-function) $m$ makes the [prediction](#def-prediction) ${m\mathopen{}\left(X\right)\mathclose{}}$ for the [outcome](#def-outcome) $Y$ of a [new observation](#def-new-observation) with [input](#def-input) $X$. We write ${\mathbb{e}\mathopen{}\left(m\right)\mathclose{}}$ for the [prediction error](#def-prediction-error) of that prediction, meaning ${\mathbb{e}\mathopen{}\left({m\mathopen{}\left(X\right)\mathclose{}}\right)\mathclose{}}$. It is
>
> $${\mathbb{e}\mathopen{}\left(m\right)\mathclose{}} = {m\mathopen{}\left(X\right)\mathclose{}} - Y$$
>
> The reference value in a prediction error is the observed outcome $Y$, not the [conditional mean](conditional-expectation.llms.md#def-cond-expectation-function) of that outcome.

> **NOTE:**
>
> **Definition 11 (Squared-error risk (expected prediction error))** The **squared-error risk** of a [prediction function](#def-prediction-function) $m$, also called its **expected prediction error** [\[3, p. 18\]](#ref-hastie2009elements), is the [expected](expectation.llms.md#def-expectation) [square](https://morrison-lab.github.io/mds/algebra-basics.html#def-square) of its [prediction error](#def-prediction-error):
>
> $${R\mathopen{}\left(m\right)\mathclose{}} \stackrel{\text{def}}{=}{\mathbb{E}\mathopen{}\left[{\mathopen{}\left({\mathbb{e}\mathopen{}\left(m\right)\mathclose{}}\right)\mathclose{}}^{2}\right]\mathclose{}}$$

> **NOTE:**
>
> **Example 11 (Squared-error risk in the best-predictor exercise)** In [Exercise 9](#exr-best-predictor), consider the constant [prediction](#def-prediction) $m_1\mathopen{}\left(X\right)\mathclose{} = 3$. Its [squared-error risk](#def-squared-error-risk) is ${R\mathopen{}\left(m_1\right)\mathclose{}} = 5$.

> **NOTE:**
>
> *Remark 6* (The squared-error risk is a risk). The [squared-error risk](#def-squared-error-risk) is the [risk](#def-risk) under [squared error loss](#def-squared-error-loss).

> **NOTE:**
>
> **Lemma 1 (Prediction error splits at the conditional mean)** Let ${\mu\mathopen{}\left(X\right)\mathclose{}} \stackrel{\text{def}}{=}{{\mathbb{E}\mathopen{}\left[Y \mid X\right]\mathclose{}}}$ be the [conditional expectation function](conditional-expectation.llms.md#def-cond-expectation-function) of $Y$ given $X$. For any [prediction function](#def-prediction-function) $m$, the [prediction error](#def-prediction-error) of $m$ is the prediction error of $\mu$ plus the [difference](https://morrison-lab.github.io/mds/algebra-basics.html#def-signed-difference) ${\mathopen{}\left({m\mathopen{}\left(X\right)\mathclose{}} - {\mu\mathopen{}\left(X\right)\mathclose{}}\right)\mathclose{}}$ between the [prediction](#def-prediction) ${m\mathopen{}\left(X\right)\mathclose{}}$ and ${\mu\mathopen{}\left(X\right)\mathclose{}}$:
>
> $${\mathbb{e}\mathopen{}\left(m\right)\mathclose{}} = {\mathbb{e}\mathopen{}\left(\mu\right)\mathclose{}} + {\mathopen{}\left({m\mathopen{}\left(X\right)\mathclose{}} - {\mu\mathopen{}\left(X\right)\mathclose{}}\right)\mathclose{}}
> \tag{25}$$

> **NOTE:**
>
> *Proof*. The notation ${\mathbb{e}\mathopen{}\left(m\right)\mathclose{}}$ is introduced in [Remark 5](#rem-prediction-error).
>
> $$\begin{aligned}
> {\mathbb{e}\mathopen{}\left(m\right)\mathclose{}}
> &= {m\mathopen{}\left(X\right)\mathclose{}} - Y
> && \text{(prediction error notation)} \\
> &= \mathopen{}\left({\mu\mathopen{}\left(X\right)\mathclose{}} - Y\right)\mathclose{} + {\mathopen{}\left({m\mathopen{}\left(X\right)\mathclose{}} - {\mu\mathopen{}\left(X\right)\mathclose{}}\right)\mathclose{}}
> && \text{(add and subtract } {\mu\mathopen{}\left(X\right)\mathclose{}} \text{)} \\
> &= {\mathbb{e}\mathopen{}\left(\mu\right)\mathclose{}} + {\mathopen{}\left({m\mathopen{}\left(X\right)\mathclose{}} - {\mu\mathopen{}\left(X\right)\mathclose{}}\right)\mathclose{}}
> && \text{(prediction error notation)}
> \end{aligned}
> \tag{26}$$

> **NOTE:**
>
> **Example 12 (The split in the best-predictor exercise)** In [Exercise 9](#exr-best-predictor), when $X= 0$ and $Y= 0$, the constant [prediction function](#def-prediction-function) $m_1$, with $m_1\mathopen{}\left(X\right)\mathclose{} = 3$, has [prediction error](#def-prediction-error) ${\mathbb{e}\mathopen{}\left(m_1\right)\mathclose{}} = 3$. The [conditional mean](conditional-expectation.llms.md#def-cond-expectation) is ${\mu\mathopen{}\left(0\right)\mathclose{}} = 1$, so ${\mathbb{e}\mathopen{}\left(\mu\right)\mathclose{}} = 1$ and ${\mathopen{}\left(m_1\mathopen{}\left(0\right)\mathclose{} - {\mu\mathopen{}\left(0\right)\mathclose{}}\right)\mathclose{}} = 2$, and $3 = 1 + 2$.

> **NOTE:**
>
> **Lemma 2 (The conditional mean’s error is uncorrelated with any function of the input)** Let ${\mu\mathopen{}\left(X\right)\mathclose{}} \stackrel{\text{def}}{=}{{\mathbb{E}\mathopen{}\left[Y \mid X\right]\mathclose{}}}$ be the [conditional expectation function](conditional-expectation.llms.md#def-cond-expectation-function) of $Y$ given $X$. Suppose $Y^2$ has an [expectation](expectation.llms.md#def-expectation) ${\mathbb{E}\mathopen{}\left[Y^2\right]\mathclose{}}$ that is less than infinity. Let $m$ be a [prediction function](#def-prediction-function) where ${m\mathopen{}\left(X\right)\mathclose{}}^2$ has an expectation ${\mathbb{E}\mathopen{}\left[{m\mathopen{}\left(X\right)\mathclose{}}^2\right]\mathclose{}}$ that is less than infinity. Then the [prediction error](#def-prediction-error) of $\mu$ times the [difference](https://morrison-lab.github.io/mds/algebra-basics.html#def-signed-difference) between ${m\mathopen{}\left(X\right)\mathclose{}}$ and ${\mu\mathopen{}\left(X\right)\mathclose{}}$ has expectation zero:
>
> $${\mathbb{E}\mathopen{}\left[{\mathbb{e}\mathopen{}\left(\mu\right)\mathclose{}} \cdot{\mathopen{}\left({m\mathopen{}\left(X\right)\mathclose{}} - {\mu\mathopen{}\left(X\right)\mathclose{}}\right)\mathclose{}}\right]\mathclose{}} = 0
> \tag{27}$$

> **NOTE:**
>
> *Proof*. The product has an [expectation](expectation.llms.md#def-expectation), for the following reason. The [law of total variance](variance-covariance.llms.md#thm-total-variance) gives ${\operatorname{Var}\mathopen{}\left({\mu\mathopen{}\left(X\right)\mathclose{}}\right)\mathclose{}} \le {\operatorname{Var}\mathopen{}\left(Y\right)\mathclose{}}$, so ${\mathbb{E}\mathopen{}\left[{\mu\mathopen{}\left(X\right)\mathclose{}}^2\right]\mathclose{}}$ is less than infinity, as ${\mathbb{E}\mathopen{}\left[Y^2\right]\mathclose{}}$ and ${\mathbb{E}\mathopen{}\left[{m\mathopen{}\left(X\right)\mathclose{}}^2\right]\mathclose{}}$ are. Each factor is the [difference](https://morrison-lab.github.io/mds/algebra-basics.html#def-signed-difference) of two of these variables, so the [square](https://morrison-lab.github.io/mds/algebra-basics.html#def-square) of each factor has an expectation less than infinity. The [absolute value](https://morrison-lab.github.io/mds/algebra-basics.html#def-absolute-value) of a product is at most half the [sum](https://morrison-lab.github.io/mds/algebra-sums.html#def-summation) of the two squares, so it has an expectation less than infinity too.
>
> Because ${m\mathopen{}\left(X\right)\mathclose{}} - {\mu\mathopen{}\left(X\right)\mathclose{}}$ is a [function](https://morrison-lab.github.io/mcs/chapters/functions.html#def-function) of $X$, by [the pull-out property](conditional-expectation.llms.md#thm-cond-pull-out) it factors out of the [conditional expectation](conditional-expectation.llms.md#def-cond-expectation):
>
> $$\begin{aligned}
> &{{\mathbb{E}\mathopen{}\left[{\mathbb{e}\mathopen{}\left(\mu\right)\mathclose{}}{\mathopen{}\left({m\mathopen{}\left(X\right)\mathclose{}} - {\mu\mathopen{}\left(X\right)\mathclose{}}\right)\mathclose{}} \mid X\right]\mathclose{}}} \\
> &= {\mathopen{}\left({m\mathopen{}\left(X\right)\mathclose{}} - {\mu\mathopen{}\left(X\right)\mathclose{}}\right)\mathclose{}} \cdot{{\mathbb{E}\mathopen{}\left[{\mathbb{e}\mathopen{}\left(\mu\right)\mathclose{}} \mid X\right]\mathclose{}}}
> && \text{(pull-out property)} \\
> &= {\mathopen{}\left({m\mathopen{}\left(X\right)\mathclose{}} - {\mu\mathopen{}\left(X\right)\mathclose{}}\right)\mathclose{}} \cdot{{\mathbb{E}\mathopen{}\left[{\mu\mathopen{}\left(X\right)\mathclose{}} - Y \mid X\right]\mathclose{}}}
> && \text{(definition of } {\mathbb{e}\mathopen{}\left(\mu\right)\mathclose{}} \text{)} \\
> &= {\mathopen{}\left({m\mathopen{}\left(X\right)\mathclose{}} - {\mu\mathopen{}\left(X\right)\mathclose{}}\right)\mathclose{}} \cdot{\mathopen{}\left({{\mathbb{E}\mathopen{}\left[{\mu\mathopen{}\left(X\right)\mathclose{}} \mid X\right]\mathclose{}}} - {{\mathbb{E}\mathopen{}\left[Y \mid X\right]\mathclose{}}}\right)\mathclose{}}
> && \text{(linearity)} \\
> &= {\mathopen{}\left({m\mathopen{}\left(X\right)\mathclose{}} - {\mu\mathopen{}\left(X\right)\mathclose{}}\right)\mathclose{}} \cdot{\mathopen{}\left({\mu\mathopen{}\left(X\right)\mathclose{}} - {{\mathbb{E}\mathopen{}\left[Y \mid X\right]\mathclose{}}}\right)\mathclose{}}
> && \text{(pull-out property)} \\
> &= {\mathopen{}\left({m\mathopen{}\left(X\right)\mathclose{}} - {\mu\mathopen{}\left(X\right)\mathclose{}}\right)\mathclose{}} \cdot{\mathopen{}\left({\mu\mathopen{}\left(X\right)\mathclose{}} - {\mu\mathopen{}\left(X\right)\mathclose{}}\right)\mathclose{}}
> && \text{(definition of } {\mu\mathopen{}\left(X\right)\mathclose{}} \text{)} \\
> &= 0
> && \text{(subtract)}
> \end{aligned}
> \tag{28}$$
>
> By [the law of iterated expectations](fubini-tonelli.llms.md#thm-lie):
>
> $$\begin{aligned}
> &{\mathbb{E}\mathopen{}\left[{\mathbb{e}\mathopen{}\left(\mu\right)\mathclose{}}{\mathopen{}\left({m\mathopen{}\left(X\right)\mathclose{}} - {\mu\mathopen{}\left(X\right)\mathclose{}}\right)\mathclose{}}\right]\mathclose{}} \\
> &= {\mathbb{E}\mathopen{}\left[{{\mathbb{E}\mathopen{}\left[{\mathbb{e}\mathopen{}\left(\mu\right)\mathclose{}}{\mathopen{}\left({m\mathopen{}\left(X\right)\mathclose{}} - {\mu\mathopen{}\left(X\right)\mathclose{}}\right)\mathclose{}} \mid X\right]\mathclose{}}}\right]\mathclose{}}
> && \text{(law of iterated expectations)} \\
> &= {\mathbb{E}\mathopen{}\left[0\right]\mathclose{}}
> && \text{(}\href{#eq-cross-term-zero-conditional}{\text{Equation~28}}\text{)} \\
> &= 0
> && \text{(expectation of a constant)}
> \end{aligned}
> \tag{29}$$

> **NOTE:**
>
> **Example 13 (The vanishing cross term in the best-predictor exercise)**
>
> In [Exercise 9](#exr-best-predictor), take the constant [prediction](#def-prediction) $m_1\mathopen{}\left(X\right)\mathclose{} = 3$. When $X= 0$, ${\mu\mathopen{}\left(0\right)\mathclose{}} = 1$, so $m_1\mathopen{}\left(0\right)\mathclose{} - {\mu\mathopen{}\left(0\right)\mathclose{}} = 2$, and ${\mathbb{e}\mathopen{}\left(\mu\right)\mathclose{}} = 1 - Y$ is $1$ or $-1$ with equal [probability](probability-basics.llms.md#def-probability), so the product has [conditional mean](conditional-expectation.llms.md#def-cond-expectation) $0$. The same cancellation happens when $X= 1$, so the [expectation of](expectation.llms.md#def-expectation) the product is $0$.

> **NOTE:**
>
> **Theorem 1 (Squared-error risk decomposition)**
>
> Let ${\mu\mathopen{}\left(X\right)\mathclose{}} \stackrel{\text{def}}{=}{{\mathbb{E}\mathopen{}\left[Y \mid X\right]\mathclose{}}}$ be the [conditional expectation function](conditional-expectation.llms.md#def-cond-expectation-function) of $Y$ given $X$. Suppose $Y^2$ has an [expectation](expectation.llms.md#def-expectation) ${\mathbb{E}\mathopen{}\left[Y^2\right]\mathclose{}}$ that is less than infinity. Let $m$ be a [prediction function](#def-prediction-function) where ${m\mathopen{}\left(X\right)\mathclose{}}^2$ has an expectation ${\mathbb{E}\mathopen{}\left[{m\mathopen{}\left(X\right)\mathclose{}}^2\right]\mathclose{}}$ that is less than infinity. Then the [squared-error risk](#def-squared-error-risk) of $m$ is the squared-error risk of $\mu$ plus the [expected](expectation.llms.md#def-expectation) squared [difference](https://morrison-lab.github.io/mds/algebra-basics.html#def-signed-difference) between ${m\mathopen{}\left(X\right)\mathclose{}}$ and ${\mu\mathopen{}\left(X\right)\mathclose{}}$:
>
> $${R\mathopen{}\left(m\right)\mathclose{}} = {R\mathopen{}\left(\mu\right)\mathclose{}} + {\mathbb{E}\mathopen{}\left[{\mathopen{}\left({m\mathopen{}\left(X\right)\mathclose{}} - {\mu\mathopen{}\left(X\right)\mathclose{}}\right)\mathclose{}}^{2}\right]\mathclose{}}
> \tag{30}$$

> **NOTE:**
>
> *Proof*. Let $D \stackrel{\text{def}}{=}{m\mathopen{}\left(X\right)\mathclose{}} - {\mu\mathopen{}\left(X\right)\mathclose{}}$ be the [difference](https://morrison-lab.github.io/mds/algebra-basics.html#def-signed-difference) between ${m\mathopen{}\left(X\right)\mathclose{}}$ and ${\mu\mathopen{}\left(X\right)\mathclose{}}$. [Lemma 1](#lem-prediction-error-split) splits the [prediction error](#def-prediction-error) of $m$ into ${\mathbb{e}\mathopen{}\left(\mu\right)\mathclose{}} + D$, and [Lemma 2](#lem-cross-term-zero) says that the product ${\mathbb{e}\mathopen{}\left(\mu\right)\mathclose{}} \cdot D$ has [expectation](expectation.llms.md#def-expectation) zero. The rest is algebra and the [linearity of expectation](expectation.llms.md#thm-linearity-expectation):
>
> $$\begin{aligned}
> &{R\mathopen{}\left(m\right)\mathclose{}}
> \\&= {\mathbb{E}\mathopen{}\left[{\mathopen{}\left({\mathbb{e}\mathopen{}\left(m\right)\mathclose{}}\right)\mathclose{}}^{2}\right]\mathclose{}}
> && \text{(squared-error risk)}
> \\&= {\mathbb{E}\mathopen{}\left[{\mathopen{}\left({\mathbb{e}\mathopen{}\left(\mu\right)\mathclose{}} + D\right)\mathclose{}}^{2}\right]\mathclose{}}
> && \text{(}\href{#eq-prediction-error-split}{\text{Equation~25}}\text{)}
> \\&= {\mathbb{E}\mathopen{}\left[{\mathopen{}\left({\mathbb{e}\mathopen{}\left(\mu\right)\mathclose{}}\right)\mathclose{}}^{2} + 2 \cdot{\mathbb{e}\mathopen{}\left(\mu\right)\mathclose{}} \cdot D + D^2\right]\mathclose{}}
> && \text{(expand)}
> \\&= {\mathbb{E}\mathopen{}\left[{\mathopen{}\left({\mathbb{e}\mathopen{}\left(\mu\right)\mathclose{}}\right)\mathclose{}}^{2}\right]\mathclose{}} + 2 \cdot{\mathbb{E}\mathopen{}\left[{\mathbb{e}\mathopen{}\left(\mu\right)\mathclose{}} \cdot D\right]\mathclose{}} + {\mathbb{E}\mathopen{}\left[D^2\right]\mathclose{}}
> && \text{(linearity)}
> \\&= {\mathbb{E}\mathopen{}\left[{\mathopen{}\left({\mathbb{e}\mathopen{}\left(\mu\right)\mathclose{}}\right)\mathclose{}}^{2}\right]\mathclose{}} + 2 \cdot 0 + {\mathbb{E}\mathopen{}\left[D^2\right]\mathclose{}}
> && \text{(}\href{#eq-cross-term-zero}{\text{Equation~27}}\text{)}
> \\&= {R\mathopen{}\left(\mu\right)\mathclose{}} + {\mathbb{E}\mathopen{}\left[D^2\right]\mathclose{}}
> && \text{(squared-error risk)}
> \end{aligned}
> \tag{31}$$

> **NOTE:**
>
> **Example 14 (The risk decomposition in the best-predictor exercise)** In [Exercise 9](#exr-best-predictor), the constant [prediction](#def-prediction) $m_1\mathopen{}\left(X\right)\mathclose{} = 3$ has [squared-error risk](#def-squared-error-risk) ${R\mathopen{}\left(m_1\right)\mathclose{}} = 5$, which [Theorem 1](#thm-risk-decomposition) splits as $5 = 1 + 4$: the [risk](#def-risk) $1$ of the [conditional expectation function](conditional-expectation.llms.md#def-cond-expectation-function) plus the excess $4$ from using $m_1$.

> **NOTE:**
>
> **Theorem 2 (Conditional mean minimizes squared-error risk)** Let $X$ and $Y$ be [jointly distributed random variables](joint-conditional.llms.md#def-jointly-distributed). Suppose $Y^2$ has an [expectation](expectation.llms.md#def-expectation) ${\mathbb{E}\mathopen{}\left[Y^2\right]\mathclose{}}$ that is less than infinity. Let ${\mu\mathopen{}\left(X\right)\mathclose{}} \stackrel{\text{def}}{=}{{\mathbb{E}\mathopen{}\left[Y \mid X\right]\mathclose{}}}$ be the [conditional expectation function](conditional-expectation.llms.md#def-cond-expectation-function) of $Y$ given $X$, and let $m^*\stackrel{\text{def}}{=}\mu$ be the [prediction function](#def-prediction-function) that uses it. Let $m$ be any prediction function where ${m\mathopen{}\left(X\right)\mathclose{}}^2$ has an expectation ${\mathbb{E}\mathopen{}\left[{m\mathopen{}\left(X\right)\mathclose{}}^2\right]\mathclose{}}$ that is less than infinity. Then the [squared-error risk](#def-squared-error-risk) of $m$ is at least that of $m^*$:
>
> $${R\mathopen{}\left(m\right)\mathclose{}} \ge {R\mathopen{}\left(m^*\right)\mathclose{}}
> \tag{32}$$
>
> The two [risks](#def-risk) are equal [if and only if](https://morrison-lab.github.io/mcs/chapters/propositional-logic.html#def-iff) ${m\mathopen{}\left(X\right)\mathclose{}}$ and ${m^*\mathopen{}\left(X\right)\mathclose{}}$ agree with [probability](probability-basics.llms.md#def-probability) $1$:
>
> $${R\mathopen{}\left(m\right)\mathclose{}} = {R\mathopen{}\left(m^*\right)\mathclose{}}
> \iff
> {\Pr\mathopen{}\left({m\mathopen{}\left(X\right)\mathclose{}} = {m^*\mathopen{}\left(X\right)\mathclose{}}\right)\mathclose{}} = 1
> \tag{33}$$

> **NOTE:**
>
> *Proof*. [Theorem 1](#thm-risk-decomposition) says how much larger the [risk](#def-risk) of $m$ is:
>
> $$\begin{aligned}
> {R\mathopen{}\left(m\right)\mathclose{}} - {R\mathopen{}\left(m^*\right)\mathclose{}}
> &= {\mathbb{E}\mathopen{}\left[{\mathopen{}\left({m\mathopen{}\left(X\right)\mathclose{}} - {m^*\mathopen{}\left(X\right)\mathclose{}}\right)\mathclose{}}^{2}\right]\mathclose{}}
> && \text{(}\href{#eq-risk-decomposition}{\text{Equation~30}}\text{)}
> \\&\ge 0
> && \text{(a square is never negative)}
> \end{aligned}
> \tag{34}$$
>
> The two risks are equal [exactly when](https://morrison-lab.github.io/mcs/chapters/propositional-logic.html#def-iff) the [expectation](expectation.llms.md#def-expectation) in [Equation 34](#eq-best-predictor-proof) is zero. The squared variable inside it is never negative, so its expectation is zero exactly when the variable is $0$ with [probability](probability-basics.llms.md#def-probability) $1$, as the [proof about reducible risk](#prp-reducible-risk-zero) shows. The variable is $0$ exactly when ${m\mathopen{}\left(X\right)\mathclose{}} = {m^*\mathopen{}\left(X\right)\mathclose{}}$.

> **NOTE:**
>
> **Example 15 (The best predictor in the best-predictor exercise)**
>
> In [Exercise 9](#exr-best-predictor), consider the constant [prediction](#def-prediction) $m_1\mathopen{}\left(X\right)\mathclose{} = 3$. Its [squared-error risk](#def-squared-error-risk) is ${R\mathopen{}\left(m_1\right)\mathclose{}} = 5$. The [risk](#def-risk) of the [conditional mean](conditional-expectation.llms.md#def-cond-expectation) is ${R\mathopen{}\left(m^*\right)\mathclose{}} = 1$. So $m_1$ has the larger risk. The [inequality](https://morrison-lab.github.io/mcs/chapters/divisibility.html#def-inequality) is [strict](https://morrison-lab.github.io/mds/algebra-basics.html#def-strict-inequality) because $m_1\mathopen{}\left(X\right)\mathclose{} \ne {m^*\mathopen{}\left(X\right)\mathclose{}}$.

> **NOTE:**
>
> *Remark 7* (The best prediction function under absolute error loss is a median). [Theorem 2](#thm-best-predictor) is about [squared error loss](#def-squared-error-loss). For [absolute error loss](#def-absolute-error-loss), Hastie et al. [\[3, p. 20\]](#ref-hastie2009elements) state that the best [prediction function](#def-prediction-function) is a median of the [conditional distribution](joint-conditional.llms.md#def-cond-distribution), instead of its [mean](conditional-expectation.llms.md#def-cond-expectation). This [statement](https://morrison-lab.github.io/mcs/chapters/propositional-logic.html#def-proposition) is given here without [proof](https://morrison-lab.github.io/mcs/chapters/direct-proof.html#def-proof).

> **NOTE:**
>
> **Definition 12 (Residual risk (irreducible risk))** The **residual risk** (also called the **irreducible risk**) is the [squared-error risk](#def-squared-error-risk) of the [conditional expectation function](conditional-expectation.llms.md#def-cond-expectation-function) $\mu$ of [Theorem 1](#thm-risk-decomposition):
>
> $${R\mathopen{}\left(\mu\right)\mathclose{}} = {\mathbb{E}\mathopen{}\left[{\mathopen{}\left({\mathbb{e}\mathopen{}\left(\mu\right)\mathclose{}}\right)\mathclose{}}^{2}\right]\mathclose{}}$$

> **NOTE:**
>
> **Theorem 3 (The residual risk is the expected conditional variance)** Let $X$ and $Y$ be as in [Theorem 2](#thm-best-predictor). Then the [residual risk](#def-irreducible-risk) is the [expectation](expectation.llms.md#def-expectation) of the [conditional variance](variance-covariance.llms.md#def-cond-variance) of $Y$ given $X$:
>
> $${R\mathopen{}\left(\mu\right)\mathclose{}} = {\mathbb{E}\mathopen{}\left[{{\operatorname{Var}\mathopen{}\left(Y \mid X\right)\mathclose{}}}\right]\mathclose{}}
> \tag{35}$$

> **NOTE:**
>
> *Proof*. $$\begin{aligned}
> &{R\mathopen{}\left(\mu\right)\mathclose{}}
> \\&= {\mathbb{E}\mathopen{}\left[{\mathopen{}\left({\mathbb{e}\mathopen{}\left(\mu\right)\mathclose{}}\right)\mathclose{}}^{2}\right]\mathclose{}}
> && \text{(residual risk)}
> \\&= {\mathbb{E}\mathopen{}\left[{\mathopen{}\left({\mu\mathopen{}\left(X\right)\mathclose{}} - Y\right)\mathclose{}}^{2}\right]\mathclose{}}
> && \text{(prediction error)}
> \\&= {\mathbb{E}\mathopen{}\left[{\mathopen{}\left(Y- {\mu\mathopen{}\left(X\right)\mathclose{}}\right)\mathclose{}}^{2}\right]\mathclose{}}
> && \text{(same square)}
> \\&= {\mathbb{E}\mathopen{}\left[{\mathopen{}\left(Y- {{\mathbb{E}\mathopen{}\left[Y \mid X\right]\mathclose{}}}\right)\mathclose{}}^{2}\right]\mathclose{}}
> && \text{(definition of } \mu\text{)}
> \\&= {\mathbb{E}\mathopen{}\left[{{\mathbb{E}\mathopen{}\left[{\mathopen{}\left(Y- {{\mathbb{E}\mathopen{}\left[Y \mid X\right]\mathclose{}}}\right)\mathclose{}}^{2} \mid X\right]\mathclose{}}}\right]\mathclose{}}
> && \text{(iterated expectations)}
> \\&= {\mathbb{E}\mathopen{}\left[{{\operatorname{Var}\mathopen{}\left(Y \mid X\right)\mathclose{}}}\right]\mathclose{}}
> && \text{(conditional variance)}
> \end{aligned}
> \tag{36}$$

> **NOTE:**
>
> *Remark 8* (The residual risk does not depend on the prediction function). The [residual risk](#def-irreducible-risk) depends only on the [joint distribution](joint-conditional.llms.md#def-joint-distribution) of $(X, Y)$ and not on the [prediction function](#def-prediction-function) $m$, so no choice of $m$ can achieve a smaller [risk](#def-risk). It is the [minimum](https://morrison-lab.github.io/mds/algebra-basics.html#def-minimum) only among [prediction functions](#def-prediction-function) of the given $X$: the [outcome](#def-outcome) may also depend on variables that $X$ leaves out, and those variables are part of the unexplained variation $Y- {{\mathbb{E}\mathopen{}\left[Y \mid X\right]\mathclose{}}}$. Measuring one of them and adding it to the variables in $X$ can reduce the residual risk, as in [Example 17](#exm-irreducible-risk-added-predictor). [\[5, Sec. 2.1.1\]](#ref-james2021islr2e), p. 18 makes the same point: the error term “may contain unmeasured variables that are useful in predicting \[$Y$\]”.

> **NOTE:**
>
> **Example 16 (Residual risk in the best-predictor exercise)**
>
> In [Exercise 9](#exr-best-predictor), the [conditional variance](variance-covariance.llms.md#def-cond-variance) of the [outcome](#def-outcome) is the same for both values of $X$: ${{\operatorname{Var}\mathopen{}\left(Y \mid X= 0\right)\mathclose{}}} = 1$ and ${{\operatorname{Var}\mathopen{}\left(Y \mid X= 1\right)\mathclose{}}} = 1$. Its [expectation](expectation.llms.md#def-expectation) is the [residual risk](#def-irreducible-risk):
>
> $$\begin{aligned}
> {R\mathopen{}\left(\mu\right)\mathclose{}}
> &= {\mathbb{E}\mathopen{}\left[{{\operatorname{Var}\mathopen{}\left(Y \mid X\right)\mathclose{}}}\right]\mathclose{}}
> && \text{(}\href{#eq-irreducible-risk-cond-variance}{\text{Equation~35}}\text{)}
> \\&= {\mathbb{E}\mathopen{}\left[1\right]\mathclose{}}
> && \text{(substitute)}
> \\&= 1
> && \text{(expectation of a constant)}
> \end{aligned}
> \tag{37}$$

> **NOTE:**
>
> **Example 17 (Adding a predictor lowers the residual risk)**
>
> Let $X_1$, $X_2$, and $\varepsilon$ be [independent](independence.llms.md#def-indpt) [random variables](random-variables.llms.md#def-random-variable) that each have [variance](variance-covariance.llms.md#def-variance) $1$, and let $Y= X_1 + X_2 + \varepsilon$.
>
> A [prediction](#def-prediction) from $X_1$ alone leaves $X_2$ and $\varepsilon$ unknown:
>
> $$\begin{aligned}
> {{\operatorname{Var}\mathopen{}\left(Y \mid X_1\right)\mathclose{}}}
> &= {{\operatorname{Var}\mathopen{}\left(X_2 + \varepsilon \mid X_1\right)\mathclose{}}}
> && \text{(} X_1 \text{ only shifts } Y\text{)}
> \\&= {\operatorname{Var}\mathopen{}\left(X_2 + \varepsilon\right)\mathclose{}}
> && \text{(independence)}
> \\&= {\operatorname{Var}\mathopen{}\left(X_2\right)\mathclose{}} + {\operatorname{Var}\mathopen{}\left(\varepsilon\right)\mathclose{}}
> && \text{(independence)}
> \\&= 1 + 1
> && \text{(substitute)}
> \\&= 2
> && \text{(add)}
> \end{aligned}
> \tag{38}$$
>
> So the [residual risk](#def-irreducible-risk) is $2$, as [Theorem 3](#thm-irreducible-risk-cond-variance) shows. A prediction from $(X_1, X_2)$ leaves only $\varepsilon$ unknown:
>
> $$\begin{aligned}
> {{\operatorname{Var}\mathopen{}\left(Y \mid X_1, X_2\right)\mathclose{}}}
> &= {{\operatorname{Var}\mathopen{}\left(\varepsilon \mid X_1, X_2\right)\mathclose{}}}
> && \text{(} X_1 + X_2 \text{ only shifts } Y\text{)}
> \\&= {\operatorname{Var}\mathopen{}\left(\varepsilon\right)\mathclose{}}
> && \text{(independence)}
> \\&= 1
> && \text{(substitute)}
> \end{aligned}
> \tag{39}$$
>
> So the residual risk falls to $1$.

> **NOTE:**
>
> **Definition 13 (Reducible risk)** The **reducible risk** of a [prediction function](#def-prediction-function) $m$ is the [expectation of](expectation.llms.md#def-expectation) the squared [difference](https://morrison-lab.github.io/mds/algebra-basics.html#def-signed-difference) between ${m\mathopen{}\left(X\right)\mathclose{}}$ and the [conditional mean](conditional-expectation.llms.md#def-cond-expectation-function) ${\mu\mathopen{}\left(X\right)\mathclose{}}$ of the [outcome](#def-outcome):
>
> $${\mathbb{E}\mathopen{}\left[{\mathopen{}\left({m\mathopen{}\left(X\right)\mathclose{}} - {\mu\mathopen{}\left(X\right)\mathclose{}}\right)\mathclose{}}^{2}\right]\mathclose{}}$$

> **NOTE:**
>
> **Proposition 1 (The reducible risk is zero only for the conditional mean)**
>
> The [reducible risk](#def-reducible-risk) is zero [if and only if](https://morrison-lab.github.io/mcs/chapters/propositional-logic.html#def-iff) the [prediction function](#def-prediction-function) $m$ equals the [conditional expectation function](conditional-expectation.llms.md#def-cond-expectation-function) with [probability](probability-basics.llms.md#def-probability) 1:
>
> $${\mathbb{E}\mathopen{}\left[{\mathopen{}\left({{\mathbb{E}\mathopen{}\left[Y \mid X\right]\mathclose{}}} - {m\mathopen{}\left(X\right)\mathclose{}}\right)\mathclose{}}^{2}\right]\mathclose{}} = 0
> \iff
> {\Pr\mathopen{}\left({m\mathopen{}\left(X\right)\mathclose{}} = {{\mathbb{E}\mathopen{}\left[Y \mid X\right]\mathclose{}}}\right)\mathclose{}} = 1
> \tag{40}$$

> **NOTE:**
>
> *Proof*. Let $Z \stackrel{\text{def}}{=}{\mathopen{}\left({{\mathbb{E}\mathopen{}\left[Y \mid X\right]\mathclose{}}} - {m\mathopen{}\left(X\right)\mathclose{}}\right)\mathclose{}}^{2}$. A [square](https://morrison-lab.github.io/mds/algebra-basics.html#def-square) is never negative, and it is $0$ only when the squared number is $0$. So $Z \ge 0$, and $Z = 0$ [exactly when](https://morrison-lab.github.io/mcs/chapters/propositional-logic.html#def-iff) ${m\mathopen{}\left(X\right)\mathclose{}} = {{\mathbb{E}\mathopen{}\left[Y \mid X\right]\mathclose{}}}$.
>
> **(**$\Leftarrow$) Suppose $\Pr(Z = 0) = 1$. Then the [expectation of](expectation.llms.md#def-expectation) $Z$ is $0$, because $0$ is its only value with positive [probability](probability-basics.llms.md#def-probability).
>
> **(**$\Rightarrow$) Suppose ${\mathbb{E}\mathopen{}\left[Z\right]\mathclose{}} = 0$, and let $a > 0$ be any positive number. When $Z \ge a$, the product $a \cdot\text{1}_{Z \ge a}$ is $a$, which is at most $Z$. Otherwise the product is $0$, which is also at most $Z$. So $a \cdot\text{1}_{Z \ge a} \le Z$, and:
>
> $$\begin{aligned}
> 0
> &= {\mathbb{E}\mathopen{}\left[Z\right]\mathclose{}}
> && \text{(assumption)}
> \\&\ge {\mathbb{E}\mathopen{}\left[a \cdot\text{1}_{Z \ge a}\right]\mathclose{}}
> && \text{(expectation keeps the order)}
> \\&= a \cdot{\mathbb{E}\mathopen{}\left[\text{1}_{Z \ge a}\right]\mathclose{}}
> && \text{(constant factor)}
> \\&= a \cdot\Pr(Z \ge a)
> && \text{(expectation of an indicator)}
> \end{aligned}
> \tag{41}$$
>
> A [probability](probability-basics.llms.md#def-probability) is never negative, so $\Pr(Z \ge a) = 0$ for every $a > 0$. For $n = 1, 2, \ldots$, let $A_n$ be the [event](probability-basics.llms.md#def-event) that $Z$ is positive and smaller than $1/n$. These events decrease as $n$ grows, and no [outcome](probability-basics.llms.md#def-experiment-outcome) is in all of them. The [continuity of probability](probability-basics.llms.md#thm-continuity-probability) shows that $\Pr(A_n)$ [converges to](https://morrison-lab.github.io/mds/algebra-polynomials.html#def-sequence-limit) $0$. Then:
>
> $$\begin{aligned}
> \Pr(Z > 0)
> &= \Pr(A_n) + \Pr(Z \ge 1/n)
> && \text{(two disjoint cases)}
> \\&= \Pr(A_n)
> && \text{(} a = 1/n \text{ above)}
> \\&\to 0
> && \text{(continuity of probability)}
> \end{aligned}
> \tag{42}$$
>
> The left side does not depend on $n$, so $\Pr(Z > 0) = 0$. Because $Z$ is never negative, the only other possibility is $Z = 0$:
>
> $$\begin{aligned}
> \Pr(Z = 0)
> &= 1 - \Pr(Z > 0)
> && \text{(complement)}
> \\&= 1 - 0
> && \text{(}\href{#eq-reducible-risk-zero-limit}{\text{Equation~42}}\text{)}
> \\&= 1
> && \text{(subtract)}
> \end{aligned}
> \tag{43}$$

> **NOTE:**
>
> **Example 18 (Reducible risk in the best-predictor exercise)** In [Exercise 9](#exr-best-predictor), the constant [prediction function](#def-prediction-function) $m_1$, with $m_1\mathopen{}\left(X\right)\mathclose{} = 3$, has [reducible risk](#def-reducible-risk) $5 - 1 = 4$, and the prediction function $m_2$, with $m_2\mathopen{}\left(X\right)\mathclose{} = 4X$, has reducible risk $2 - 1 = 1$.

> **NOTE:**
>
> *Remark*. This characterization of the best [prediction function](#def-prediction-function) under [squared error loss](#def-squared-error-loss) follows Hastie et al. [\[3, Sec. 2.4\]](#ref-hastie2009elements), eq. 2.11. The [risk](#def-risk) [identity](https://morrison-lab.github.io/mds/algebra-basics.html#def-identity) in [Theorem 1](#thm-risk-decomposition)
>
> $${\mathbb{E}\mathopen{}\left[{\mathopen{}\left(Y- {m\mathopen{}\left(X\right)\mathclose{}}\right)\mathclose{}}^{2}\right]\mathclose{}} = {\mathbb{E}\mathopen{}\left[{\mathopen{}\left(Y- {{\mathbb{E}\mathopen{}\left[Y \mid X\right]\mathclose{}}}\right)\mathclose{}}^{2}\right]\mathclose{}} + {\mathbb{E}\mathopen{}\left[{\mathopen{}\left({{\mathbb{E}\mathopen{}\left[Y \mid X\right]\mathclose{}}} - {m\mathopen{}\left(X\right)\mathclose{}}\right)\mathclose{}}^{2}\right]\mathclose{}}
> \tag{44}$$
>
> shows that the total [squared-error risk](#def-squared-error-risk) is the [sum](https://morrison-lab.github.io/mds/algebra-sums.html#def-summation) of the residual risk ([Definition 12](#def-irreducible-risk)) and the reducible risk ([Definition 13](#def-reducible-risk)). James et al. [\[5, Sec. 2.1.1\]](#ref-james2021islr2e), pp. 18–19 calls the squared difference between a [prediction function](#def-prediction-function) and the [conditional mean](conditional-expectation.llms.md#def-cond-expectation-function) the “reducible error”.

> **NOTE:**
>
> **Corollary 1 (Conditional mean as the minimizer of squared-error risk)** Let $X$ and $Y$ be [jointly distributed random variables](joint-conditional.llms.md#def-jointly-distributed). Suppose $Y^2$ has an [expectation](expectation.llms.md#def-expectation) ${\mathbb{E}\mathopen{}\left[Y^2\right]\mathclose{}}$ that is less than infinity. Among the [prediction functions](#def-prediction-function) $m$ where ${m\mathopen{}\left(X\right)\mathclose{}}^2$ has an expectation ${\mathbb{E}\mathopen{}\left[{m\mathopen{}\left(X\right)\mathclose{}}^2\right]\mathclose{}}$ that is less than infinity, the [conditional expectation function](conditional-expectation.llms.md#def-cond-expectation-function) is a [minimizer](https://morrison-lab.github.io/mds/algebra-basics.html#def-global-minimizer) of the [squared-error risk](#def-squared-error-risk):
>
> $${{\mathbb{E}\mathopen{}\left[Y \mid X\right]\mathclose{}}} \in \arg \min_{m} {\mathbb{E}\mathopen{}\left[{\mathopen{}\left(Y- {m\mathopen{}\left(X\right)\mathclose{}}\right)\mathclose{}}^{2}\right]\mathclose{}}
> \tag{45}$$
>
> Here $\arg \min$ is the [set of minimizers](https://morrison-lab.github.io/mds/algebra-basics.html#def-argmin).

> **NOTE:**
>
> *Proof*. The [law of total variance](variance-covariance.llms.md#thm-total-variance) gives ${\operatorname{Var}\mathopen{}\left({m^*\mathopen{}\left(X\right)\mathclose{}}\right)\mathclose{}} \le {\operatorname{Var}\mathopen{}\left(Y\right)\mathclose{}}$, so ${\mathbb{E}\mathopen{}\left[{m^*\mathopen{}\left(X\right)\mathclose{}}^2\right]\mathclose{}}$ is less than infinity, and $m^*$ is one of these [prediction functions](#def-prediction-function). The [risk](#def-risk) of ${m^*\mathopen{}\left(X\right)\mathclose{}} = {{\mathbb{E}\mathopen{}\left[Y \mid X\right]\mathclose{}}}$ is no larger than that of any other one $m$, as [Theorem 2](#thm-best-predictor) shows. So $m^*$ is a [minimizer](https://morrison-lab.github.io/mds/algebra-basics.html#def-global-minimizer).

> **NOTE:**
>
> **Example 19 (The minimizer in the best-predictor exercise)** In [Exercise 9](#exr-best-predictor), the [conditional expectation function](conditional-expectation.llms.md#def-cond-expectation-function) ${m^*\mathopen{}\left(X\right)\mathclose{}}$ has [risk](#def-risk) $1$. The constant [prediction function](#def-prediction-function) $m_1$, with $m_1\mathopen{}\left(X\right)\mathclose{} = 3$, has risk $5$ and $m_2\mathopen{}\left(X\right)\mathclose{} = 4X$ has risk $2$, both larger than $1$. So $m^*$ is the [minimizer](https://morrison-lab.github.io/mds/algebra-basics.html#def-global-minimizer) among the three.

> **NOTE:**
>
> **Corollary 2 (The minimizer of squared-error risk is unique up to probability-1 equality)** Let $X$ and $Y$ be [jointly distributed random variables](joint-conditional.llms.md#def-jointly-distributed). Suppose $Y^2$ has an [expectation](expectation.llms.md#def-expectation) ${\mathbb{E}\mathopen{}\left[Y^2\right]\mathclose{}}$ that is less than infinity. Let $m$ be a [minimizer](https://morrison-lab.github.io/mds/algebra-basics.html#def-global-minimizer) of the [squared-error risk](#def-squared-error-risk) among the [prediction functions](#def-prediction-function) of [Corollary 1](#cor-best-predictor-argmin). Then $m$ equals the [conditional expectation function](conditional-expectation.llms.md#def-cond-expectation-function) with [probability](probability-basics.llms.md#def-probability) $1$:
>
> $${\Pr\mathopen{}\left({m\mathopen{}\left(X\right)\mathclose{}} = {{\mathbb{E}\mathopen{}\left[Y \mid X\right]\mathclose{}}}\right)\mathclose{}} = 1
> \tag{46}$$

> **NOTE:**
>
> *Proof*. Both $m$ and $m^*$ are [minimizers](https://morrison-lab.github.io/mds/algebra-basics.html#def-global-minimizer), so their [risks](#def-risk) are equal. [Equation 33](#eq-best-predictor-equality) then says that the two agree with [probability](probability-basics.llms.md#def-probability) $1$.

> **NOTE:**
>
> **Example 20 (Uniqueness in the best-predictor exercise)**
>
> In [Exercise 9](#exr-best-predictor), $m_2\mathopen{}\left(X\right)\mathclose{} = 4X$ differs from ${m^*\mathopen{}\left(X\right)\mathclose{}}$ when $X= 0$, which has [probability](probability-basics.llms.md#def-probability) $0.5$. So $m_2$ is not a [minimizer](https://morrison-lab.github.io/mds/algebra-basics.html#def-global-minimizer), which matches its [risk](#def-risk) $2$ being larger than $1$.

# 2 The best constant prediction

> **NOTE:**
>
> **Exercise 15 (Predicting with one number)** A city must [predict](#def-prediction) how many burglaries $Y$ a randomly chosen neighborhood will have next year, using no [input](#def-input) at all: it predicts the same number $c$ for every neighborhood. Let $\mu$ be the [mean](expectation.llms.md#def-expectation) ${\mathbb{E}\mathopen{}\left[Y\right]\mathclose{}}$ of $Y$. The [expected squared error](#def-squared-error-risk) of $c$ says how far that one number misses on [average](expectation.llms.md#def-expectation), so it is the quantity the city wants to make small.
>
> Express the expected squared error of the [prediction](#def-prediction) $c$ as a [function](https://morrison-lab.github.io/mcs/chapters/functions.html#def-function) of $c$.
>
> > **TIP:**
> >
> > Apply the [squared error loss](#def-squared-error-loss) to the number $c$, and take its [expectation](expectation.llms.md#def-expectation).

> **NOTE:**
>
> *Solution 15*. The [squared error](#def-squared-error-loss) of the [prediction](#def-prediction) $c$ is ${\mathopen{}\left(Y - c\right)\mathclose{}}^{2}$, so its [expectation](expectation.llms.md#def-expectation) is ${\mathbb{E}\mathopen{}\left[{\mathopen{}\left(Y - c\right)\mathclose{}}^{2}\right]\mathclose{}}$.

> **NOTE:**
>
> **Exercise 16 (Predicting with one number (part 2))** Again, $Y$ is next year’s burglary count in a randomly chosen neighborhood, $c$ is a single number predicted for every neighborhood, and $\mu$ is the [mean](expectation.llms.md#def-expectation) ${\mathbb{E}\mathopen{}\left[Y\right]\mathclose{}}$ of $Y$.
>
> Split ${\mathbb{E}\mathopen{}\left[{\mathopen{}\left(Y - c\right)\mathclose{}}^{2}\right]\mathclose{}}$ into two parts: one that does not depend on $c$, and one that grows as $c$ moves away from $\mu$.
>
> > **TIP:**
> >
> > Inside the [square](https://morrison-lab.github.io/mds/algebra-basics.html#def-square), add and subtract $\mu$. Then use the [square of a sum](https://morrison-lab.github.io/mds/algebra-sums.html#thm-square-of-a-sum), [linearity of expectation](expectation.llms.md#thm-linearity-expectation), and the [variance as an expected squared deviation](variance-covariance.llms.md#thm-variance-expanded).

> **NOTE:**
>
> *Solution 16*.
>
> Add and subtract $\mu$ inside the [square](https://morrison-lab.github.io/mds/algebra-basics.html#def-square):
>
> $${\mathbb{E}\mathopen{}\left[{\mathopen{}\left(Y - c\right)\mathclose{}}^{2}\right]\mathclose{}}
> = {\mathbb{E}\mathopen{}\left[{\mathopen{}\left({\mathopen{}\left(Y - \mu\right)\mathclose{}} + {\mathopen{}\left(\mu - c\right)\mathclose{}}\right)\mathclose{}}^{2}\right]\mathclose{}} .
> \tag{47}$$
>
> [Expand](https://morrison-lab.github.io/mds/algebra-polynomials.html#def-expand-product) the square, using the [square of a sum](https://morrison-lab.github.io/mds/algebra-sums.html#thm-square-of-a-sum):
>
> $${\mathbb{E}\mathopen{}\left[{\mathopen{}\left(Y - c\right)\mathclose{}}^{2}\right]\mathclose{}}
> = {\mathbb{E}\mathopen{}\left[{\mathopen{}\left(Y - \mu\right)\mathclose{}}^{2} + 2 {\mathopen{}\left(Y - \mu\right)\mathclose{}}{\mathopen{}\left(\mu - c\right)\mathclose{}} + {\mathopen{}\left(\mu- c\right)\mathclose{}}^{2}\right]\mathclose{}} .
> \tag{48}$$
>
> Apply [linearity of expectation](expectation.llms.md#thm-linearity-expectation). The numbers $\mu$ and $c$ are [constant](https://morrison-lab.github.io/mds/algebra-polynomials.html#def-constant-function)s, so $2{\mathopen{}\left(\mu - c\right)\mathclose{}}$ and ${\mathopen{}\left(\mu- c\right)\mathclose{}}^{2}$ come outside the expectation:
>
> $${\mathbb{E}\mathopen{}\left[{\mathopen{}\left(Y - c\right)\mathclose{}}^{2}\right]\mathclose{}}
> = {\mathbb{E}\mathopen{}\left[{\mathopen{}\left(Y - \mu\right)\mathclose{}}^{2}\right]\mathclose{}} + 2 {\mathopen{}\left(\mu - c\right)\mathclose{}} {\mathbb{E}\mathopen{}\left[Y - \mu\right]\mathclose{}} + {\mathopen{}\left(\mu- c\right)\mathclose{}}^{2} .
> \tag{49}$$
>
> The middle expectation is zero, because
>
> $$\begin{aligned}
> {\mathbb{E}\mathopen{}\left[Y - \mu\right]\mathclose{}} &= {\mathbb{E}\mathopen{}\left[Y\right]\mathclose{}} - \mu\\
> &= \mu- \mu\\
> &= 0,
> \end{aligned}$$
>
> so the [squared-error risk](#def-squared-error-risk) reduces to:
>
> $${\mathbb{E}\mathopen{}\left[{\mathopen{}\left(Y - c\right)\mathclose{}}^{2}\right]\mathclose{}}
> = {\mathbb{E}\mathopen{}\left[{\mathopen{}\left(Y - \mu\right)\mathclose{}}^{2}\right]\mathclose{}} + {\mathopen{}\left(\mu- c\right)\mathclose{}}^{2} .
> \tag{50}$$
>
> The first term is the [variance of](variance-covariance.llms.md#thm-variance-expanded) $Y$:
>
> $${\mathbb{E}\mathopen{}\left[{\mathopen{}\left(Y - c\right)\mathclose{}}^{2}\right]\mathclose{}}
> = {\operatorname{Var}\mathopen{}\left(Y\right)\mathclose{}} + {\mathopen{}\left(\mu- c\right)\mathclose{}}^{2} .
> \tag{51}$$

> **NOTE:**
>
> **Theorem 4 (Expected squared error of a constant prediction)**
>
> Let $Y$ be a [random variable](random-variables.llms.md#def-random-variable) with [mean](expectation.llms.md#def-expectation) $\mu$ and finite [variance](variance-covariance.llms.md#def-variance). Then for every number $c$, the [expected squared error](#def-squared-error-risk) of $c$ is the variance of $Y$ plus the squared [difference](https://morrison-lab.github.io/mds/algebra-basics.html#def-signed-difference) between $\mu$ and $c$:
>
> $${\mathbb{E}\mathopen{}\left[{\mathopen{}\left(Y - c\right)\mathclose{}}^{2}\right]\mathclose{}} = {\operatorname{Var}\mathopen{}\left(Y\right)\mathclose{}} + {\mathopen{}\left(\mu- c\right)\mathclose{}}^{2}.
> \tag{52}$$

> **NOTE:**
>
> *Proof*. Add and subtract $\mu$ inside the [square](https://morrison-lab.github.io/mds/algebra-basics.html#def-square), [expand](https://morrison-lab.github.io/mds/algebra-polynomials.html#def-expand-product) it, and take the [expectation](expectation.llms.md#def-expectation) [term](https://morrison-lab.github.io/mds/algebra-sums.html#def-term) by term, with $\mu$ and $c$ as [constants](https://morrison-lab.github.io/mcs/chapters/functions.html#def-constant):
>
> $$\begin{aligned}
> &{\mathbb{E}\mathopen{}\left[{\mathopen{}\left(Y - c\right)\mathclose{}}^{2}\right]\mathclose{}} \\
> &= {\mathbb{E}\mathopen{}\left[{\mathopen{}\left({\mathopen{}\left(Y - \mu\right)\mathclose{}} + {\mathopen{}\left(\mu - c\right)\mathclose{}}\right)\mathclose{}}^{2}\right]\mathclose{}}
> && \text{(add and subtract } \mu\text{)} \\
> &= {\mathbb{E}\mathopen{}\left[{\mathopen{}\left(Y - \mu\right)\mathclose{}}^{2} + 2{\mathopen{}\left(\mu - c\right)\mathclose{}}{\mathopen{}\left(Y - \mu\right)\mathclose{}} + {\mathopen{}\left(\mu- c\right)\mathclose{}}^{2}\right]\mathclose{}}
> && \text{(expand)} \\
> &= {\mathbb{E}\mathopen{}\left[{\mathopen{}\left(Y - \mu\right)\mathclose{}}^{2}\right]\mathclose{}} + 2{\mathopen{}\left(\mu - c\right)\mathclose{}}{\mathbb{E}\mathopen{}\left[Y - \mu\right]\mathclose{}} + {\mathopen{}\left(\mu- c\right)\mathclose{}}^{2}
> && \text{(linearity)} \\
> &= {\operatorname{Var}\mathopen{}\left(Y\right)\mathclose{}} + 2{\mathopen{}\left(\mu - c\right)\mathclose{}}{\mathbb{E}\mathopen{}\left[Y - \mu\right]\mathclose{}} + {\mathopen{}\left(\mu- c\right)\mathclose{}}^{2}
> && \text{(variance)} \\
> &= {\operatorname{Var}\mathopen{}\left(Y\right)\mathclose{}} + 2{\mathopen{}\left(\mu - c\right)\mathclose{}} \cdot 0 + {\mathopen{}\left(\mu- c\right)\mathclose{}}^{2}
> && \text{(} {\mathbb{E}\mathopen{}\left[Y\right]\mathclose{}} = \mu\text{)} \\
> &= {\operatorname{Var}\mathopen{}\left(Y\right)\mathclose{}} + {\mathopen{}\left(\mu- c\right)\mathclose{}}^{2}
> && \text{(zero times a number)}
> \end{aligned}
> \tag{53}$$

> **NOTE:**
>
> **Exercise 17 (The best single number)** Use [Theorem 4](#thm-constant-prediction-decompose).
>
> Which number $c$ minimizes ${\mathbb{E}\mathopen{}\left[{\mathopen{}\left(Y - c\right)\mathclose{}}^{2}\right]\mathclose{}}$?
>
> > **TIP:**
> >
> > In [Equation 52](#eq-constant-prediction-decompose), ask which term depends on $c$, and when a [square](https://morrison-lab.github.io/mds/algebra-basics.html#def-square) is smallest.

> **NOTE:**
>
> *Solution 17*. In [Equation 52](#eq-constant-prediction-decompose), the first term, ${\operatorname{Var}\mathopen{}\left(Y\right)\mathclose{}}$, does not depend on $c$. The second term, ${\mathopen{}\left(\mu- c\right)\mathclose{}}^{2}$, is a [square](https://morrison-lab.github.io/mds/algebra-basics.html#def-square), so it is never negative, and it is zero [exactly when](https://morrison-lab.github.io/mcs/chapters/propositional-logic.html#def-iff) $c = \mu$. So
>
> $$\begin{aligned}
> c &= \mu\\
> &= {\mathbb{E}\mathopen{}\left[Y\right]\mathclose{}}
> \end{aligned}$$
>
> minimizes the [expected squared error](#def-squared-error-risk), and no other number does. The [set of minimizers](https://morrison-lab.github.io/mds/algebra-basics.html#def-argmin) has the single [element](https://morrison-lab.github.io/mcs/chapters/sets.html#def-element) $\mu$.

> **NOTE:**
>
> **Exercise 18 (The best single number (part 2))** Again, $Y$ is next year’s burglary count in a randomly chosen neighborhood, and $c$ is a single number predicted for every neighborhood.
>
> What is the smallest [expected squared error](#def-squared-error-risk) that any [constant](https://morrison-lab.github.io/mds/algebra-polynomials.html#def-constant-function) [prediction](#def-prediction) can achieve?
>
> > **TIP:**
> >
> > Use [Equation 52](#eq-constant-prediction-decompose) and your answer to [Exercise 17](#exr-best-constant).

> **NOTE:**
>
> *Solution 18*. At $c = \mu$, the second term is zero, so the smallest [expected squared error](#def-squared-error-risk) is ${\operatorname{Var}\mathopen{}\left(Y\right)\mathclose{}}$.
>
> Under [squared error](#def-squared-error-loss), the best [prediction](#def-prediction) made without any [input](#def-input) is the [mean](expectation.llms.md#def-expectation), and what remains is the [variance](variance-covariance.llms.md#def-variance). A prediction that uses an input $X$ can improve on ${\operatorname{Var}\mathopen{}\left(Y\right)\mathclose{}}$ only through how the mean of $Y$ changes with $X$. The [conditional expectation function](conditional-expectation.llms.md#def-cond-expectation-function) describes that change.

> **NOTE:**
>
> **Corollary 3 (The mean is the best constant prediction under squared error)**
>
> Under the assumptions of [Theorem 4](#thm-constant-prediction-decompose),
>
> $$\arg \min_{c \in \mathbb{R}} {\mathbb{E}\mathopen{}\left[{\mathopen{}\left(Y - c\right)\mathclose{}}^{2}\right]\mathclose{}} = {\mathopen{}\left\{\mu\right\}\mathclose{}}
> \quad \text{and} \quad
> \min_{c \in \mathbb{R}} {\mathbb{E}\mathopen{}\left[{\mathopen{}\left(Y - c\right)\mathclose{}}^{2}\right]\mathclose{}} = {\operatorname{Var}\mathopen{}\left(Y\right)\mathclose{}},$$
>
> where $\arg \min$ is the [set of minimizers](https://morrison-lab.github.io/mds/algebra-basics.html#def-argmin).

> **NOTE:**
>
> *Proof*. In [Equation 52](#eq-constant-prediction-decompose) the first term, ${\operatorname{Var}\mathopen{}\left(Y\right)\mathclose{}}$, does not depend on $c$. The second term, ${\mathopen{}\left(\mu- c\right)\mathclose{}}^{2}$, is a [square](https://morrison-lab.github.io/mds/algebra-basics.html#def-square), so it is never negative, and it is zero [exactly when](https://morrison-lab.github.io/mcs/chapters/propositional-logic.html#def-iff) $c = \mu$. So $c = \mu$ minimizes the [expected squared error](#def-squared-error-risk) and no other number does, and at $c = \mu$ the expected squared error is ${\operatorname{Var}\mathopen{}\left(Y\right)\mathclose{}}$.

> **NOTE:**
>
> **Example 21 (The best constant prediction of fuel economy)** Take the 392 cars in the Auto data [described on the limit theorems page](limit-theorems.llms.md#exm-clt-auto) as the whole population, and [predict](#def-prediction) the fuel economy (`mpg`) of a car drawn [at random](probability-basics.llms.md#def-random-choice) with one number $c$. This code computes the [expected squared error](#def-squared-error-risk) of three constant [predictions](#def-prediction), and puts each beside the right side of [Equation 52](#eq-constant-prediction-decompose).
>
> ``` downlit
> auto <- readr::read_csv("data/auto.csv", show_col_types = FALSE)
> mpg <- auto$mpg
> mu <- mean(mpg)
> squared_deviations <- (mpg - mu)^2
> sigma2 <- mean(squared_deviations)
>
> median_mpg <- median(mpg)
> c_values <- c(mean = mu, median = median_mpg, twenty = 20)
> constants <- names(c_values)
>
> errors_by_car <- outer(mpg, c_values, "-")
> squared_errors <- errors_by_car^2
> errors <- colMeans(squared_errors)
> shift_squared <- (mu - c_values)^2
>
> tibble::tibble(
>   constant = constants,
>   c = c_values,
>   expected_squared_error = errors,
>   decomposition = sigma2 + shift_squared
> )
> ```
>
> [Figure 1](#fig-best-constant-auto) plots the expected squared error of every constant from 10 to 40 against $c$, and marks the three constants in the table.
>
> Show code
>
> ``` downlit
> c_grid <- seq(10, 40, length.out = 301)
> grid_discrepancies <- outer(mpg, c_grid, "-")
> grid_squared <- grid_discrepancies^2
> grid_errors <- colMeans(grid_squared)
> curve <- tibble::tibble(c = c_grid, expected_squared_error = grid_errors)
> point_labels <- c("mean", "median", "c = 20")
> label_hjust <- c(0.5, 0.5, 1)
> label_vjust <- c(2.5, -2.5, -2)
> marked <- tibble::tibble(
>   point_label = point_labels,
>   c = c_values,
>   expected_squared_error = errors,
>   label_hjust = label_hjust,
>   label_vjust = label_vjust
> )
> curve_aes <- ggplot2::aes(x = c, y = expected_squared_error)
> label_aes <- ggplot2::aes(
>   label = point_label,
>   hjust = label_hjust,
>   vjust = label_vjust
> )
>
> curve |>
>   ggplot2::ggplot() +
>   curve_aes +
>   ggplot2::geom_line() +
>   ggplot2::geom_point(data = marked, size = 3) +
>   ggplot2::geom_text(label_aes, data = marked) +
>   ggplot2::labs(
>     x = "constant prediction c (miles per gallon)",
>     y = "expected squared error"
>   ) +
>   ggplot2::expand_limits(y = 0) +
>   ggplot2::theme_minimal()
> ```
>
> > **NOTE:**
> >
> > [![A U-shaped curve of expected squared error against the constant c, lowest at about 23.4 miles per gallon. Points on the curve mark the mean, which is at the bottom, the median, which sits just to the left of it, and c = 20, which sits higher on the left arm.](loss-risk_files/figure-html/fig-best-constant-auto-1.png)](loss-risk_files/figure-html/fig-best-constant-auto-1.png "Figure 1: Expected squared error of a constant prediction c of fuel economy for the 392 cars in the Auto data, for c from 10 to 40 miles per gallon. The points mark the mean, the median and c = 20.")
> >
> > Figure 1: Expected squared error of a constant prediction c of fuel economy for the 392 cars in the Auto data, for c from 10 to 40 miles per gallon. The points mark the mean, the median and c = 20.
>
> The two columns agree, as [Theorem 4](#thm-constant-prediction-decompose) says. The mean, 23.45, has the smallest expected squared error, 60.76, which is the [variance](variance-covariance.llms.md#def-variance) of `mpg` over these cars (divisor the number of cars, not one fewer), as [Corollary 3](#cor-best-constant) says; the median and $c = 20$ are each worse by ${\mathopen{}\left(\mu- c\right)\mathclose{}}^{2}$.

> **NOTE:**
>
> **Example 22 (Searching for the best constant)**
>
> For the `mpg` values of the Auto data of [Example 21](#exm-best-constant-auto), find the [constant](https://morrison-lab.github.io/mds/algebra-polynomials.html#def-constant-function) $c$ that minimizes the [average](https://morrison-lab.github.io/lads/linear-algebra-vectors.html#def-mean) [squared error](#def-squared-error-loss) by numerical search, without using the [mean](https://morrison-lab.github.io/lads/linear-algebra-vectors.html#def-mean):
>
> ## Python
>
> ``` python
> import numpy as np
> import pandas as pd
> from scipy.optimize import minimize_scalar
>
> mpg_search = pd.read_csv("data/auto.csv")["mpg"].to_numpy(dtype=float)
>
>
> def average_squared_error(c):
>     """The average squared error of the constant prediction c."""
>     return np.mean((mpg_search - c) ** 2)
>
>
> best_search = minimize_scalar(average_squared_error)
> print(best_search.x, best_search.fun)
> #> 23.445918367347897 60.76273844231571
> print(mpg_search.mean(), mpg_search.var())
> #> 23.445918367346938 60.76273844231571
> ```
>
> ## R
>
> ``` downlit
> auto_search <- readr::read_csv("data/auto.csv", show_col_types = FALSE)
> mpg_search <- auto_search$mpg
> mpg_range <- range(mpg_search)
> # The average squared error of the constant prediction c, minimized over c.
> best_search <- optimize(
>   \(c) {
>     errors <- mpg_search - c
>     mean(errors^2)
>   },
>   interval = mpg_range
> )
> mean_search <- mean(mpg_search)
> deviations_search <- mpg_search - mean_search
> variance_search <- mean(deviations_search^2)
> c(
>   minimizer = best_search$minimum,
>   minimum = best_search$objective,
>   mean = mean_search,
>   variance = variance_search
> )
> #> minimizer   minimum      mean  variance 
> #>  23.44592  60.76274  23.44592  60.76274
> ```
>
> The search ends at 23.446, the [mean](https://morrison-lab.github.io/lads/linear-algebra-vectors.html#def-mean) of `mpg`, and the smallest value it finds is 60.763, the [variance](variance-covariance.llms.md#def-variance) of `mpg` over these cars. This matches [Corollary 3](#cor-best-constant): the best [constant](https://morrison-lab.github.io/mds/algebra-polynomials.html#def-constant-function) under [squared error](#def-squared-error-loss) is the [mean](expectation.llms.md#def-expectation), and its [expected squared error](#def-squared-error-risk) is the variance.

# Definitions on this page

- [Definition 1 (Prediction)](#def-prediction)
- [Definition 2 (Loss function)](#def-loss-function)
- [Definition 3 (Squared error loss)](#def-squared-error-loss)
- [Definition 4 (Absolute error loss)](#def-absolute-error-loss)
- [Definition 5 (Risk (expected loss))](#def-risk)
- [Definition 6 (Outcome)](#def-outcome)
- [Definition 7 (Input)](#def-input)
- [Definition 8 (Prediction function)](#def-prediction-function)
- [Definition 9 (New observation)](#def-new-observation)
- [Definition 10 (Prediction error)](#def-prediction-error)
- [Definition 11 (Squared-error risk (expected prediction error))](#def-squared-error-risk)
- [Definition 12 (Residual risk (irreducible risk))](#def-irreducible-risk)
- [Definition 13 (Reducible risk)](#def-reducible-risk)

# References

\[1\]

Wikipedia contributors, “Loss function — Wikipedia, the free encyclopedia.” 2026. Available: <https://en.wikipedia.org/wiki/Loss_function>

\[2\]

Wiktionary contributors, “Loss function — Wiktionary, the free dictionary.” 2026. Available: <https://en.wiktionary.org/wiki/loss_function>

\[3\]

T. Hastie, R. Tibshirani, and J. Friedman, *The elements of statistical learning: Data mining, inference, and prediction*, 2nd ed. Springer, 2009. doi: [10.1007/978-0-387-84858-7](https://doi.org/10.1007/978-0-387-84858-7).

\[4\]

Wikipedia contributors, “Risk function — Wikipedia, the free encyclopedia.” 2026. Available: <https://en.wikipedia.org/wiki/Risk_function>

\[5\]

G. James, D. Witten, T. Hastie, and R. Tibshirani, *An introduction to statistical learning: With applications in R*, 2nd ed. Springer, 2021. doi: [10.1007/978-1-0716-1418-1](https://doi.org/10.1007/978-1-0716-1418-1).

Back to top
