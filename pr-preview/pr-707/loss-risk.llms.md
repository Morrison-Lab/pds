# Loss and risk

Code

- [Show All Code](javascript:void(0))

- [Hide All Code](javascript:void(0))

- 

  ------------------------------------------------------------------------

- [View Source](javascript:void(0))

Published

Last modified: 2026-12-25 20:27:32 (PST)

# 1 Loss, risk, and the best predictor

> **NOTE:**
>
> **Definition 1 (Prediction)** A **prediction** of a random variable $Y$ is a constant $\hat y$, or a function $\hat{Y} \stackrel{\text{def}}{=}g(X)$ of another observable random variable $X$, used as a guess for the value $Y$ takes:
>
> $$\hat y\quad \text{or} \quad \hat{Y} \stackrel{\text{def}}{=}g(X)$$

> **NOTE:**
>
> **Example 1 (Predictions of a die roll)** Let $Y$ be the number shown by a fair six-sided die. The constant $\hat y= 3$ is a [prediction](#def-prediction) of $Y$.
>
> Let $X$ be the indicator that $Y$ is even. The function $g(X) = 2 + 2X$ is also a prediction of $Y$: it guesses $2$ when $Y$ is odd and $4$ when $Y$ is even.

> **NOTE:**
>
> *Remark 1* (A prediction from a random input is random). When no covariate or feature is available, a prediction is a single number $\hat y$ (such as a constant $c$). When an informative random variable $X$ is observed, a prediction is a function $g(X)$, which is itself a random variable because $X$ is random.

> **NOTE:**
>
> **Definition 2 (Loss function)** A **loss function** is a [function](https://morrison-lab.github.io/mcs/chapters/functions.html#def-function) $L$ from [pairs](https://morrison-lab.github.io/mcs/chapters/cartesian-products.html#def-ordered-pair) $(y, \hat{y})$ of an [observed value](random-variables.llms.md#def-realization) $y\in \mathfrak{Y}$ of the [random variable](random-variables.llms.md#def-random-variable) being predicted and a [prediction](#def-prediction) $\hat{y}\in \hat{\mathfrak{Y}}$ of it, to $[0, \infty)$, where $\mathfrak{Y}$ is the set of possible values of the random variable and $\hat{\mathfrak{Y}}$ is the set of possible predictions, whose [value](https://morrison-lab.github.io/mcs/chapters/functions.html#def-value) ${L\mathopen{}\left(y, \hat{y}\right)\mathclose{}}$ is the cost of [predicting](#def-prediction) $\hat{y}$ when the observed value is $y$ [\[1\]](#ref-wikipedia_loss_function), [\[2\]](#ref-wiktionary_loss_function).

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
> This is a [loss function](#def-loss-function) because it is never negative. For the true value $y = 2$ and the prediction $\hat y= 7$, the loss is $L(2, 7) = 2 \cdot 5 = 10$. For $y = 7$ and $\hat y= 2$, the loss is $L(7, 2) = 5$.

> **NOTE:**
>
> **Definition 3 (Squared error loss)** The **squared error loss** is the [loss function](#def-loss-function) that charges the square of the difference between the true value $y$ and the [prediction](#def-prediction) $\hat y$:
>
> $$L(y, \hat y) \stackrel{\text{def}}{=}{\mathopen{}\left(y - \hat y\right)\mathclose{}}^{2}$$

> **NOTE:**
>
> **Example 3 (Squared error loss for one prediction)** For the true value $y = 2$ and the prediction $\hat y= 7$, the [squared error loss](#def-squared-error-loss) is
>
> $${\mathopen{}\left(2 - 7\right)\mathclose{}}^{2} = 25.$$

> **NOTE:**
>
> **Definition 4 (Absolute error loss)** The **absolute error loss** is the [loss function](#def-loss-function) that charges the absolute value of the difference between the true value $y$ and the [prediction](#def-prediction) $\hat y$:
>
> $$L(y, \hat y) \stackrel{\text{def}}{=}\mathopen{}\left|y - \hat y\right|\mathclose{}$$

> **NOTE:**
>
> **Example 4 (Absolute error loss for one prediction)** For the true value $y = 2$ and the prediction $\hat y= 7$, the [absolute error loss](#def-absolute-error-loss) is
>
> $$\mathopen{}\left|2 - 7\right|\mathclose{} = 5.$$

> **NOTE:**
>
> *Remark 2* (Squared error loss is the most common choice). Hastie et al. [\[3, p. 18\]](#ref-hastie2009elements) call squared error loss “by far the most common and convenient” choice.

> **NOTE:**
>
> **Definition 5 (Risk (expected loss))** For a random variable $Y$ and a [prediction](#def-prediction) $\hat y$ (a constant, or a function $g(X)$ of a random input $X$), the **risk** is the [expectation](expectation.llms.md#def-expectation) of the [loss](#def-loss-function) [\[4\]](#ref-wikipedia_risk_function):
>
> $$R \stackrel{\text{def}}{=}{\mathbb{E}\mathopen{}\left[L(Y, \hat y)\right]\mathclose{}}$$

> **NOTE:**
>
> **Example 5 (Risk of a constant prediction)** Let $Y$ be a random variable with $\mathbb{P}(Y = 0) = 0.5$ and $\mathbb{P}(Y = 2) = 0.5$, and use the constant [prediction](#def-prediction) $\hat y= 0$. The [risk](#def-risk) under [squared error loss](#def-squared-error-loss) is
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
> *Remark 3* (Risk measures the quality of a prediction). The quality of a prediction is evaluated using a [loss function](#def-loss-function) and its expected value, the [risk](#def-risk).

> **NOTE:**
>
> **Exercise 1 (Squared and absolute loss)**
>
> 1.  For a true value $y = 3$ and a prediction $\hat y= 5$, compute the [squared error loss](#def-squared-error-loss) ${\mathopen{}\left(y - \hat y\right)\mathclose{}}^{2}$ and the [absolute error loss](#def-absolute-error-loss) $\mathopen{}\left|y - \hat y\right|\mathclose{}$.
>
> 2.  A random variable $Y$ has $\mathbb{P}(Y = 0) = 0.5$ and $\mathbb{P}(Y = 4) = 0.5$. For the constant [prediction](#def-prediction) $c = 1$, compute the [risk](#def-risk) under squared error loss ${\mathbb{E}\mathopen{}\left[{\mathopen{}\left(Y - c\right)\mathclose{}}^{2}\right]\mathclose{}}$ and the risk under absolute error loss ${\mathbb{E}\mathopen{}\left[\mathopen{}\left|Y - c\right|\mathclose{}\right]\mathclose{}}$.
>
> 3.  Repeat part 2 for $c = 2$.
>
> 4.  Which of $c = 1$ and $c = 2$ gives the smaller risk under each loss?

> **NOTE:**
>
> *Solution 1*.
>
> 1.  For squared error loss: $${\mathopen{}\left(3 - 5\right)\mathclose{}}^{2} = 4$$ For absolute error loss: $$\mathopen{}\left|3 - 5\right|\mathclose{} = 2$$
>
> 2.  For $c = 1$: The risk under squared error loss is: $$\begin{aligned}
>     {\mathbb{E}\mathopen{}\left[{\mathopen{}\left(Y - 1\right)\mathclose{}}^{2}\right]\mathclose{}}
>     &= 0.5 \cdot{\mathopen{}\left(0 - 1\right)\mathclose{}}^{2} + 0.5 \cdot{\mathopen{}\left(4 - 1\right)\mathclose{}}^{2} \\
>     &= 0.5 \cdot 1 + 0.5 \cdot 9 \\
>     &= 5
>     \end{aligned}$$ The risk under absolute error loss is: $$\begin{aligned}
>     {\mathbb{E}\mathopen{}\left[\mathopen{}\left|Y - 1\right|\mathclose{}\right]\mathclose{}}
>     &= 0.5 \cdot\mathopen{}\left|0 - 1\right|\mathclose{} + 0.5 \cdot\mathopen{}\left|4 - 1\right|\mathclose{} \\
>     &= 0.5 \cdot 1 + 0.5 \cdot 3 \\
>     &= 2
>     \end{aligned}$$
>
> 3.  For $c = 2$: The risk under squared error loss is: $$\begin{aligned}
>     {\mathbb{E}\mathopen{}\left[{\mathopen{}\left(Y - 2\right)\mathclose{}}^{2}\right]\mathclose{}}
>     &= 0.5 \cdot{\mathopen{}\left(0 - 2\right)\mathclose{}}^{2} + 0.5 \cdot{\mathopen{}\left(4 - 2\right)\mathclose{}}^{2} \\
>     &= 0.5 \cdot 4 + 0.5 \cdot 4 \\
>     &= 4
>     \end{aligned}$$ The risk under absolute error loss is: $$\begin{aligned}
>     {\mathbb{E}\mathopen{}\left[\mathopen{}\left|Y - 2\right|\mathclose{}\right]\mathclose{}}
>     &= 0.5 \cdot\mathopen{}\left|0 - 2\right|\mathclose{} + 0.5 \cdot\mathopen{}\left|4 - 2\right|\mathclose{} \\
>     &= 0.5 \cdot 2 + 0.5 \cdot 2 \\
>     &= 2
>     \end{aligned}$$
>
> 4.  The prediction $c = 2$ has the smaller risk under squared error loss ($4$ versus $5$). The two predictions have the same risk under absolute error loss ($2$), so under absolute error loss this exercise does not choose one of them. The prediction $c = 2$ equals the expectation: $$\begin{aligned}
>     {\mathbb{E}\mathopen{}\left[Y\right]\mathclose{}}
>     &= 0.5 \cdot 0 + 0.5 \cdot 4 \\
>     &= 2
>     \end{aligned}$$

> **NOTE:**
>
> *Remark 4* (The best prediction depends on the loss). In [Exercise 1](#exr-loss) (parts 2 and 3), the [risk](#def-risk) of the prediction $c = 1$ is $5$ for squared error loss and $2$ for absolute error loss. The risk of the prediction $c = 2$ is $4$ for squared error loss and $2$ for absolute error loss.
>
> The prediction with the smallest risk depends on the loss. In [Exercise 1](#exr-loss), every constant $c$ from $0$ to $4$ has absolute error risk $2$, because
>
> $$\begin{aligned}
> {\mathbb{E}\mathopen{}\left[\mathopen{}\left|Y - c\right|\mathclose{}\right]\mathclose{}} &= 0.5\,c + 0.5\,(4 - c) \\
> &= 2.
> \end{aligned}$$
>
> Only $c = 2$ has the smallest squared error risk. Under squared error loss, the prediction function that minimizes risk is the conditional mean ${\mathbb{E}\mathopen{}\left[Y \mid X\right]\mathclose{}}$, proved below ([Theorem 2](#thm-best-predictor)). Hastie et al. [\[3, p. 20\]](#ref-hastie2009elements) state that, for absolute error loss, the best prediction function is the conditional median instead of the conditional mean. This statement is given here without proof.

> **NOTE:**
>
> **Exercise 2 (Comparing prediction functions under squared-error loss)** Let $(X, Y)$ be [jointly distributed](joint-conditional.llms.md#def-jointly-distributed) [discrete random variables](random-variables.llms.md#def-discrete-rv). $X$ takes values in $\{0, 1\}$ with $\mathbb{P}(X= 0) = 0.5$ and $\mathbb{P}(X= 1) = 0.5$. Given $X= 0$, $Y$ takes values in $\{0, 2\}$ with conditional probabilities $\mathbb{P}(Y= 0 \mid X= 0) = 0.5$ and $\mathbb{P}(Y= 2 \mid X= 0) = 0.5$. Given $X= 1$, $Y$ takes values in $\{4, 6\}$ with conditional probabilities $\mathbb{P}(Y= 4 \mid X= 1) = 0.5$ and $\mathbb{P}(Y= 6 \mid X= 1) = 0.5$.
>
> 1.  Compute the [marginal](joint-conditional.llms.md#def-marginal) [mean](expectation.llms.md#def-expectation) ${\mathbb{E}\mathopen{}\left[Y\right]\mathclose{}}$ and the [conditional expectation function](conditional-expectation.llms.md#def-cond-expectation-function) ${m^*\mathopen{}\left(X\right)\mathclose{}} \stackrel{\text{def}}{=}{\mathbb{E}\mathopen{}\left[Y\mid X\right]\mathclose{}}$.
>
> 2.  Consider the constant [prediction](#def-prediction) $m_1\mathopen{}\left(X\right)\mathclose{} \stackrel{\text{def}}{=}{\mathbb{E}\mathopen{}\left[Y\right]\mathclose{}} = 3$, which ignores $X$. Compute its [squared-error risk](#def-risk) ${\mathbb{E}\mathopen{}\left[{\mathopen{}\left(Y- m_1\mathopen{}\left(X\right)\mathclose{}\right)\mathclose{}}^{2}\right]\mathclose{}}$.
>
> 3.  Consider the alternate prediction $m_2\mathopen{}\left(X\right)\mathclose{} \stackrel{\text{def}}{=}4X$. Compute its squared-error risk ${\mathbb{E}\mathopen{}\left[{\mathopen{}\left(Y- m_2\mathopen{}\left(X\right)\mathclose{}\right)\mathclose{}}^{2}\right]\mathclose{}}$.
>
> 4.  Compute the squared-error risk ${\mathbb{E}\mathopen{}\left[{\mathopen{}\left(Y- {m^*\mathopen{}\left(X\right)\mathclose{}}\right)\mathclose{}}^{2}\right]\mathclose{}}$ of the conditional mean predictor ${m^*\mathopen{}\left(X\right)\mathclose{}}$. Which of $m_1$, $m_2$, and $m^*$ achieves the lowest risk?

> **NOTE:**
>
> *Solution 2*.
>
> 1.  For each value of $X$, compute the conditional expectation: $$\begin{aligned}
>     {\mathbb{E}\mathopen{}\left[Y\mid X= 0\right]\mathclose{}}
>     &= 0 \cdot 0.5 + 2 \cdot 0.5 \\
>     &= 1
>     \end{aligned}$$ $$\begin{aligned}
>     {\mathbb{E}\mathopen{}\left[Y\mid X= 1\right]\mathclose{}}
>     &= 4 \cdot 0.5 + 6 \cdot 0.5 \\
>     &= 5
>     \end{aligned}$$ By [the law of iterated expectations](fubini-tonelli.llms.md#thm-lie), the [marginal](joint-conditional.llms.md#def-marginal) [mean](expectation.llms.md#def-expectation) is: $$\begin{aligned}
>     {\mathbb{E}\mathopen{}\left[Y\right]\mathclose{}}
>     &= {\mathbb{E}\mathopen{}\left[{\mathbb{E}\mathopen{}\left[Y\mid X\right]\mathclose{}}\right]\mathclose{}} \\
>     &= 1 \cdot 0.5 + 5 \cdot 0.5 \\
>     &= 3
>     \end{aligned}$$ The conditional expectation function is ${m^*\mathopen{}\left(0\right)\mathclose{}} = 1$ and ${m^*\mathopen{}\left(1\right)\mathclose{}} = 5$, which can also be written ${m^*\mathopen{}\left(X\right)\mathclose{}} = 1 + 4X$.
>
> 2.  For the constant prediction $m_1\mathopen{}\left(X\right)\mathclose{} = 3$: Given $X= 0$: $$\begin{aligned}
>     {\mathbb{E}\mathopen{}\left[{\mathopen{}\left(Y- 3\right)\mathclose{}}^{2} \mid X= 0\right]\mathclose{}}
>     &= {\mathopen{}\left(0 - 3\right)\mathclose{}}^{2} \cdot 0.5 + {\mathopen{}\left(2 - 3\right)\mathclose{}}^{2} \cdot 0.5 \\
>     &= 9 \cdot 0.5 + 1 \cdot 0.5 \\
>     &= 5
>     \end{aligned}$$ Given $X= 1$: $$\begin{aligned}
>     {\mathbb{E}\mathopen{}\left[{\mathopen{}\left(Y- 3\right)\mathclose{}}^{2} \mid X= 1\right]\mathclose{}}
>     &= {\mathopen{}\left(4 - 3\right)\mathclose{}}^{2} \cdot 0.5 + {\mathopen{}\left(6 - 3\right)\mathclose{}}^{2} \cdot 0.5 \\
>     &= 1 \cdot 0.5 + 9 \cdot 0.5 \\
>     &= 5
>     \end{aligned}$$ By [the law of iterated expectations](fubini-tonelli.llms.md#thm-lie): $$\begin{aligned}
>     {\mathbb{E}\mathopen{}\left[{\mathopen{}\left(Y- m_1\mathopen{}\left(X\right)\mathclose{}\right)\mathclose{}}^{2}\right]\mathclose{}}
>     &= {\mathbb{E}\mathopen{}\left[{\mathbb{E}\mathopen{}\left[{\mathopen{}\left(Y- 3\right)\mathclose{}}^{2} \mid X\right]\mathclose{}}\right]\mathclose{}} \\
>     &= 5 \cdot 0.5 + 5 \cdot 0.5 \\
>     &= 5
>     \end{aligned}$$
>
> 3.  For the prediction $m_2\mathopen{}\left(X\right)\mathclose{} = 4X$: Here $m_2\mathopen{}\left(0\right)\mathclose{} = 0$ and $m_2\mathopen{}\left(1\right)\mathclose{} = 4$. Given $X= 0$: $$\begin{aligned}
>     {\mathbb{E}\mathopen{}\left[{\mathopen{}\left(Y- 0\right)\mathclose{}}^{2} \mid X= 0\right]\mathclose{}}
>     &= {\mathopen{}\left(0 - 0\right)\mathclose{}}^{2} \cdot 0.5 + {\mathopen{}\left(2 - 0\right)\mathclose{}}^{2} \cdot 0.5 \\
>     &= 0 \cdot 0.5 + 4 \cdot 0.5 \\
>     &= 2
>     \end{aligned}$$ Given $X= 1$: $$\begin{aligned}
>     {\mathbb{E}\mathopen{}\left[{\mathopen{}\left(Y- 4\right)\mathclose{}}^{2} \mid X= 1\right]\mathclose{}}
>     &= {\mathopen{}\left(4 - 4\right)\mathclose{}}^{2} \cdot 0.5 + {\mathopen{}\left(6 - 4\right)\mathclose{}}^{2} \cdot 0.5 \\
>     &= 0 \cdot 0.5 + 4 \cdot 0.5 \\
>     &= 2
>     \end{aligned}$$ By [the law of iterated expectations](fubini-tonelli.llms.md#thm-lie): $$\begin{aligned}
>     {\mathbb{E}\mathopen{}\left[{\mathopen{}\left(Y- m_2\mathopen{}\left(X\right)\mathclose{}\right)\mathclose{}}^{2}\right]\mathclose{}}
>     &= 2 \cdot 0.5 + 2 \cdot 0.5 \\
>     &= 2
>     \end{aligned}$$
>
> 4.  For the conditional mean predictor ${m^*\mathopen{}\left(X\right)\mathclose{}} = {\mathbb{E}\mathopen{}\left[Y\mid X\right]\mathclose{}}$: Given $X= 0$, ${m^*\mathopen{}\left(0\right)\mathclose{}} = 1$: $$\begin{aligned}
>     {\mathbb{E}\mathopen{}\left[{\mathopen{}\left(Y- 1\right)\mathclose{}}^{2} \mid X= 0\right]\mathclose{}}
>     &= {\mathopen{}\left(0 - 1\right)\mathclose{}}^{2} \cdot 0.5 + {\mathopen{}\left(2 - 1\right)\mathclose{}}^{2} \cdot 0.5 \\
>     &= 1 \cdot 0.5 + 1 \cdot 0.5 \\
>     &= 1
>     \end{aligned}$$ Given $X= 1$, ${m^*\mathopen{}\left(1\right)\mathclose{}} = 5$: $$\begin{aligned}
>     {\mathbb{E}\mathopen{}\left[{\mathopen{}\left(Y- 5\right)\mathclose{}}^{2} \mid X= 1\right]\mathclose{}}
>     &= {\mathopen{}\left(4 - 5\right)\mathclose{}}^{2} \cdot 0.5 + {\mathopen{}\left(6 - 5\right)\mathclose{}}^{2} \cdot 0.5 \\
>     &= 1 \cdot 0.5 + 1 \cdot 0.5 \\
>     &= 1
>     \end{aligned}$$ By [the law of iterated expectations](fubini-tonelli.llms.md#thm-lie): $$\begin{aligned}
>     {\mathbb{E}\mathopen{}\left[{\mathopen{}\left(Y- {m^*\mathopen{}\left(X\right)\mathclose{}}\right)\mathclose{}}^{2}\right]\mathclose{}}
>     &= 1 \cdot 0.5 + 1 \cdot 0.5 \\
>     &= 1
>     \end{aligned}$$ The conditional mean predictor $m^*$ achieves the lowest risk ($1$), strictly outperforming $m_2$ ($2$) and the constant prediction $m_1$ ($5$).

> **NOTE:**
>
> **Definition 6 (Outcome)** The **outcome** $Y$ of a data point is the random variable whose value a [prediction](#def-prediction) tries to guess.

> **NOTE:**
>
> **Example 6 (The outcome in the best-predictor exercise)** In [Exercise 2](#exr-best-predictor), the outcome $Y$ takes the values $0$ and $2$ when the input is $0$, and the values $4$ and $6$ when the input is $1$.

> **NOTE:**
>
> **Definition 7 (Input)** The **input** $X$ of a data point (also called its **predictor** or **covariate**) is the observed random variable from which a [prediction](#def-prediction) of its [outcome](#def-outcome) is computed.

> **NOTE:**
>
> **Example 7 (The input in the best-predictor exercise)** In [Exercise 2](#exr-best-predictor), the input $X$ takes the values $0$ and $1$, each with probability $0.5$.

> **NOTE:**
>
> **Definition 8 (Prediction function)** A **prediction function** $m$ is a [function](https://morrison-lab.github.io/mcs/chapters/functions.html#def-function) that takes a value $x$ of the [input](#def-input) and returns a [prediction](#def-prediction) ${m\mathopen{}\left(x\right)\mathclose{}}$ of the [outcome](#def-outcome).

> **NOTE:**
>
> **Example 8 (A constant prediction function)** In [Exercise 2](#exr-best-predictor), the [function](https://morrison-lab.github.io/mcs/chapters/functions.html#def-function) $m_1\mathopen{}\left(x\right)\mathclose{} = 3$ is a [prediction function](#def-prediction-function): it returns the [prediction](#def-prediction) $3$ for every value of the [input](#def-input).

> **NOTE:**
>
> **Definition 9 (New observation)** A **new observation** is an [input](#def-input) and [outcome](#def-outcome) pair $(X, Y)$ with the same [joint distribution](joint-conditional.llms.md#def-joint-distribution) as the observations used to choose the prediction, [statistically independent](independence.llms.md#def-indpt) of them, whose input is observed and whose outcome is not yet observed.

> **NOTE:**
>
> **Example 9 (A new observation in the best-predictor exercise)** In [Exercise 2](#exr-best-predictor), suppose the new observation $(X, Y)$ satisfies the suppositions of its [definition](#def-new-observation), with the joint distribution given in the exercise as the population it is drawn from. Suppose also that its input is observed to be $X= 1$. Then its unobserved outcome is $4$ or $6$ with equal probability, and a [prediction](#def-prediction) of $5$ is a guess for that outcome.

> **NOTE:**
>
> **Definition 10 (Prediction error)** The **prediction error** of a [prediction](#def-prediction) $\hat{Y}$ of an [outcome](#def-outcome) $Y$ is the prediction minus the outcome:
>
> $${\mathbb{e}\mathopen{}\left(\hat{Y}\right)\mathclose{}} \stackrel{\text{def}}{=}\hat{Y} - Y$$

> **NOTE:**
>
> **Example 10 (Prediction error in the best-predictor exercise)** In [Exercise 2](#exr-best-predictor), consider the constant [prediction](#def-prediction) $m_1\mathopen{}\left(X\right)\mathclose{} = 3$. Its [prediction error](#def-prediction-error) is ${\mathbb{e}\mathopen{}\left(m_1\right)\mathclose{}} = 3 - Y$. This is $3$ when $Y= 0$. It is $-3$ when $Y= 6$.

> **NOTE:**
>
> *Remark 5* (The prediction error of a prediction function). A [prediction function](#def-prediction-function) $m$ makes the [prediction](#def-prediction) ${m\mathopen{}\left(X\right)\mathclose{}}$ for the [outcome](#def-outcome) $Y$ of a [new observation](#def-new-observation) with [input](#def-input) $X$. We write ${\mathbb{e}\mathopen{}\left(m\right)\mathclose{}}$ for the [prediction error](#def-prediction-error) of that prediction, meaning ${\mathbb{e}\mathopen{}\left({m\mathopen{}\left(X\right)\mathclose{}}\right)\mathclose{}}$. It is
>
> $${\mathbb{e}\mathopen{}\left(m\right)\mathclose{}} = {m\mathopen{}\left(X\right)\mathclose{}} - Y$$
>
> The reference value in a prediction error is the observed outcome $Y$, not the [conditional mean](conditional-expectation.llms.md#def-cond-expectation-function) of that outcome.

> **NOTE:**
>
> **Definition 11 (Squared-error risk (expected prediction error))** The **squared-error risk** of a [prediction function](#def-prediction-function) $m$, also called its **expected prediction error** [\[3, p. 18\]](#ref-hastie2009elements), is the expected square of its [prediction error](#def-prediction-error):
>
> $${R\mathopen{}\left(m\right)\mathclose{}} \stackrel{\text{def}}{=}{\mathbb{E}\mathopen{}\left[{\mathopen{}\left({\mathbb{e}\mathopen{}\left(m\right)\mathclose{}}\right)\mathclose{}}^{2}\right]\mathclose{}}$$

> **NOTE:**
>
> **Example 11 (Squared-error risk in the best-predictor exercise)** In [Exercise 2](#exr-best-predictor), consider the constant [prediction](#def-prediction) $m_1\mathopen{}\left(X\right)\mathclose{} = 3$. Its [squared-error risk](#def-squared-error-risk) is ${R\mathopen{}\left(m_1\right)\mathclose{}} = 5$.

> **NOTE:**
>
> *Remark 6* (The squared-error risk is a risk). The [squared-error risk](#def-squared-error-risk) is the [risk](#def-risk) under [squared error loss](#def-squared-error-loss).

> **NOTE:**
>
> **Lemma 1 (Prediction error splits at the conditional mean)** Let ${\mu\mathopen{}\left(X\right)\mathclose{}} \stackrel{\text{def}}{=}{\mathbb{E}\mathopen{}\left[Y\mid X\right]\mathclose{}}$ be the [conditional expectation function](conditional-expectation.llms.md#def-cond-expectation-function) of $Y$ given $X$. For any [prediction function](#def-prediction-function) $m$, the [prediction error](#def-prediction-error) of $m$ is the prediction error of $\mu$ plus the difference ${\mathopen{}\left({m\mathopen{}\left(X\right)\mathclose{}} - {\mu\mathopen{}\left(X\right)\mathclose{}}\right)\mathclose{}}$ between the [prediction](#def-prediction) ${m\mathopen{}\left(X\right)\mathclose{}}$ and ${\mu\mathopen{}\left(X\right)\mathclose{}}$:
>
> $${\mathbb{e}\mathopen{}\left(m\right)\mathclose{}} = {\mathbb{e}\mathopen{}\left(\mu\right)\mathclose{}} + {\mathopen{}\left({m\mathopen{}\left(X\right)\mathclose{}} - {\mu\mathopen{}\left(X\right)\mathclose{}}\right)\mathclose{}}$$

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
> \end{aligned}$$

> **NOTE:**
>
> **Example 12 (The split in the best-predictor exercise)** In [Exercise 2](#exr-best-predictor), when $X= 0$ and $Y= 0$, the constant [prediction function](#def-prediction-function) $m_1$, with $m_1\mathopen{}\left(X\right)\mathclose{} = 3$, has [prediction error](#def-prediction-error) ${\mathbb{e}\mathopen{}\left(m_1\right)\mathclose{}} = 3$. The conditional mean is ${\mu\mathopen{}\left(0\right)\mathclose{}} = 1$, so ${\mathbb{e}\mathopen{}\left(\mu\right)\mathclose{}} = 1$ and ${\mathopen{}\left(m_1\mathopen{}\left(0\right)\mathclose{} - {\mu\mathopen{}\left(0\right)\mathclose{}}\right)\mathclose{}} = 2$, and $3 = 1 + 2$.

> **NOTE:**
>
> **Lemma 2 (The conditional mean’s error is uncorrelated with any function of the input)** Let ${\mu\mathopen{}\left(X\right)\mathclose{}} \stackrel{\text{def}}{=}{\mathbb{E}\mathopen{}\left[Y\mid X\right]\mathclose{}}$ be the [conditional expectation function](conditional-expectation.llms.md#def-cond-expectation-function) of $Y$ given $X$. For any [prediction function](#def-prediction-function) $m$ with ${\mathbb{E}\mathopen{}\left[{m\mathopen{}\left(X\right)\mathclose{}}^2\right]\mathclose{}} < \infty$:
>
> $${\mathbb{E}\mathopen{}\left[{\mathbb{e}\mathopen{}\left(\mu\right)\mathclose{}} \cdot\mathopen{}\left({m\mathopen{}\left(X\right)\mathclose{}} - {\mu\mathopen{}\left(X\right)\mathclose{}}\right)\mathclose{}\right]\mathclose{}} = 0$$

> **NOTE:**
>
> *Proof*. Because ${m\mathopen{}\left(X\right)\mathclose{}} - {\mu\mathopen{}\left(X\right)\mathclose{}}$ is a function of $X$, by [the pull-out property](conditional-expectation.llms.md#thm-cond-pull-out) it factors out of the [conditional expectation](conditional-expectation.llms.md#def-cond-expectation):
>
> $$\begin{aligned}
> {\mathbb{E}\mathopen{}\left[{\mathbb{e}\mathopen{}\left(\mu\right)\mathclose{}}\mathopen{}\left({m\mathopen{}\left(X\right)\mathclose{}} - {\mu\mathopen{}\left(X\right)\mathclose{}}\right)\mathclose{} \mid X\right]\mathclose{}}
> &= \mathopen{}\left({m\mathopen{}\left(X\right)\mathclose{}} - {\mu\mathopen{}\left(X\right)\mathclose{}}\right)\mathclose{} \cdot{\mathbb{E}\mathopen{}\left[{\mathbb{e}\mathopen{}\left(\mu\right)\mathclose{}} \mid X\right]\mathclose{}}
> && \text{(a function of } X\text{ factors out)} \\
> &= \mathopen{}\left({m\mathopen{}\left(X\right)\mathclose{}} - {\mu\mathopen{}\left(X\right)\mathclose{}}\right)\mathclose{} \cdot{\mathbb{E}\mathopen{}\left[{\mu\mathopen{}\left(X\right)\mathclose{}} - Y\mid X\right]\mathclose{}}
> && \text{(definition of } {\mathbb{e}\mathopen{}\left(\mu\right)\mathclose{}} \text{)} \\
> &= \mathopen{}\left({m\mathopen{}\left(X\right)\mathclose{}} - {\mu\mathopen{}\left(X\right)\mathclose{}}\right)\mathclose{} \cdot\mathopen{}\left({\mathbb{E}\mathopen{}\left[{\mu\mathopen{}\left(X\right)\mathclose{}} \mid X\right]\mathclose{}} - {\mathbb{E}\mathopen{}\left[Y\mid X\right]\mathclose{}}\right)\mathclose{}
> && \text{(linearity of conditional expectation)} \\
> &= \mathopen{}\left({m\mathopen{}\left(X\right)\mathclose{}} - {\mu\mathopen{}\left(X\right)\mathclose{}}\right)\mathclose{} \cdot\mathopen{}\left({\mu\mathopen{}\left(X\right)\mathclose{}} - {\mu\mathopen{}\left(X\right)\mathclose{}}\right)\mathclose{}
> && \text{(a function of } X\text{ is its own conditional mean, and definition of } {\mu\mathopen{}\left(X\right)\mathclose{}} \text{)} \\
> &= 0
> && \text{(evaluate)}
> \end{aligned}$$
>
> By [the law of iterated expectations](fubini-tonelli.llms.md#thm-lie):
>
> $$\begin{aligned}
> {\mathbb{E}\mathopen{}\left[{\mathbb{e}\mathopen{}\left(\mu\right)\mathclose{}}\mathopen{}\left({m\mathopen{}\left(X\right)\mathclose{}} - {\mu\mathopen{}\left(X\right)\mathclose{}}\right)\mathclose{}\right]\mathclose{}}
> &= {\mathbb{E}\mathopen{}\left[{\mathbb{E}\mathopen{}\left[{\mathbb{e}\mathopen{}\left(\mu\right)\mathclose{}}\mathopen{}\left({m\mathopen{}\left(X\right)\mathclose{}} - {\mu\mathopen{}\left(X\right)\mathclose{}}\right)\mathclose{} \mid X\right]\mathclose{}}\right]\mathclose{}}
> && \text{(law of iterated expectations)} \\
> &= {\mathbb{E}\mathopen{}\left[0\right]\mathclose{}}
> && \text{(the conditional expectation is } 0 \text{)} \\
> &= 0
> && \text{(expectation of a constant)}
> \end{aligned}$$

> **NOTE:**
>
> **Example 13 (The vanishing cross term in the best-predictor exercise)**
>
> In [Exercise 2](#exr-best-predictor), take the constant [prediction](#def-prediction) $m_1\mathopen{}\left(X\right)\mathclose{} = 3$. When $X= 0$, ${\mu\mathopen{}\left(0\right)\mathclose{}} = 1$, so $m_1\mathopen{}\left(0\right)\mathclose{} - {\mu\mathopen{}\left(0\right)\mathclose{}} = 2$, and ${\mathbb{e}\mathopen{}\left(\mu\right)\mathclose{}} = 1 - Y$ is $1$ or $-1$ with equal [probability](probability-basics.llms.md#def-probability), so the product has conditional mean $0$. The same cancellation happens when $X= 1$, so the expectation of the product is $0$.

> **NOTE:**
>
> **Theorem 1 (Squared-error risk decomposition)** Let ${\mu\mathopen{}\left(X\right)\mathclose{}} \stackrel{\text{def}}{=}{\mathbb{E}\mathopen{}\left[Y\mid X\right]\mathclose{}}$ be the [conditional expectation function](conditional-expectation.llms.md#def-cond-expectation-function) of $Y$ given $X$. For any [prediction function](#def-prediction-function) $m$ with ${\mathbb{E}\mathopen{}\left[{m\mathopen{}\left(X\right)\mathclose{}}^2\right]\mathclose{}} < \infty$:
>
> $${R\mathopen{}\left(m\right)\mathclose{}} = {R\mathopen{}\left(\mu\right)\mathclose{}} + {\mathbb{E}\mathopen{}\left[{\mathopen{}\left({m\mathopen{}\left(X\right)\mathclose{}} - {\mu\mathopen{}\left(X\right)\mathclose{}}\right)\mathclose{}}^{2}\right]\mathclose{}}$$

> **NOTE:**
>
> *Proof*. The steps use the [squared-error risk](#def-squared-error-risk) definition, [Lemma 1](#lem-prediction-error-split), [Lemma 2](#lem-cross-term-zero), and [linearity of expectation](expectation.llms.md#thm-linearity-expectation):
>
> $$\begin{aligned}
> {R\mathopen{}\left(m\right)\mathclose{}}
> &= {\mathbb{E}\mathopen{}\left[{\mathopen{}\left({\mathbb{e}\mathopen{}\left(m\right)\mathclose{}}\right)\mathclose{}}^{2}\right]\mathclose{}}
> && \text{(definition of the squared-error risk)} \\
> &= {\mathbb{E}\mathopen{}\left[{\mathopen{}\left({\mathbb{e}\mathopen{}\left(\mu\right)\mathclose{}} + {\mathopen{}\left({m\mathopen{}\left(X\right)\mathclose{}} - {\mu\mathopen{}\left(X\right)\mathclose{}}\right)\mathclose{}}\right)\mathclose{}}^{2}\right]\mathclose{}}
> && \text{(the prediction error splits at } \mu\text{)} \\
> &= {\mathbb{E}\mathopen{}\left[{\mathopen{}\left({\mathbb{e}\mathopen{}\left(\mu\right)\mathclose{}}\right)\mathclose{}}^{2}\right]\mathclose{}}
> + 2 \cdot{\mathbb{E}\mathopen{}\left[{\mathbb{e}\mathopen{}\left(\mu\right)\mathclose{}} \cdot{\mathopen{}\left({m\mathopen{}\left(X\right)\mathclose{}} - {\mu\mathopen{}\left(X\right)\mathclose{}}\right)\mathclose{}}\right]\mathclose{}}
> + {\mathbb{E}\mathopen{}\left[{\mathopen{}\left({\mathopen{}\left({m\mathopen{}\left(X\right)\mathclose{}} - {\mu\mathopen{}\left(X\right)\mathclose{}}\right)\mathclose{}}\right)\mathclose{}}^{2}\right]\mathclose{}}
> && \text{(expand the square; linearity of expectation)} \\
> &= {\mathbb{E}\mathopen{}\left[{\mathopen{}\left({\mathbb{e}\mathopen{}\left(\mu\right)\mathclose{}}\right)\mathclose{}}^{2}\right]\mathclose{}}
> + 2 \cdot 0
> + {\mathbb{E}\mathopen{}\left[{\mathopen{}\left({\mathopen{}\left({m\mathopen{}\left(X\right)\mathclose{}} - {\mu\mathopen{}\left(X\right)\mathclose{}}\right)\mathclose{}}\right)\mathclose{}}^{2}\right]\mathclose{}}
> && \text{(the cross term is } 0 \text{)} \\
> &= {R\mathopen{}\left(\mu\right)\mathclose{}}
> + {\mathbb{E}\mathopen{}\left[{\mathopen{}\left({\mathopen{}\left({m\mathopen{}\left(X\right)\mathclose{}} - {\mu\mathopen{}\left(X\right)\mathclose{}}\right)\mathclose{}}\right)\mathclose{}}^{2}\right]\mathclose{}}
> && \text{(definition of the squared-error risk of } \mu\text{)}
> \end{aligned}$$

> **NOTE:**
>
> **Example 14 (The risk decomposition in the best-predictor exercise)** In [Exercise 2](#exr-best-predictor), the constant [prediction](#def-prediction) $m_1\mathopen{}\left(X\right)\mathclose{} = 3$ has [squared-error risk](#def-squared-error-risk) ${R\mathopen{}\left(m_1\right)\mathclose{}} = 5$, which [Theorem 1](#thm-risk-decomposition) splits as $5 = 1 + 4$: the [risk](#def-risk) $1$ of the [conditional expectation function](conditional-expectation.llms.md#def-cond-expectation-function) plus the excess $4$ from using $m_1$.

> **NOTE:**
>
> **Theorem 2 (Conditional mean minimizes squared-error risk)** Let $X$ and $Y$ be [jointly distributed](joint-conditional.llms.md#def-jointly-distributed) random variables with ${\mathbb{E}\mathopen{}\left[Y^2\right]\mathclose{}} < \infty$. Let ${\mu\mathopen{}\left(X\right)\mathclose{}} \stackrel{\text{def}}{=}{\mathbb{E}\mathopen{}\left[Y\mid X\right]\mathclose{}}$ be the [conditional expectation function](conditional-expectation.llms.md#def-cond-expectation-function) of $Y$ given $X$. Write $m^*\stackrel{\text{def}}{=}\mu$ for the [prediction function](#def-prediction-function) that uses it. Then for any prediction function $m$ with ${\mathbb{E}\mathopen{}\left[{m\mathopen{}\left(X\right)\mathclose{}}^2\right]\mathclose{}} < \infty$:
>
> $${R\mathopen{}\left(m\right)\mathclose{}} \ge {R\mathopen{}\left(m^*\right)\mathclose{}}$$
>
> with equality if and only if $\mathbb{P}({m\mathopen{}\left(X\right)\mathclose{}} = {m^*\mathopen{}\left(X\right)\mathclose{}}) = 1$. That is, $m^*$ minimizes the [squared-error risk](#def-squared-error-risk) among all prediction functions of $X$.

> **NOTE:**
>
> *Proof*. By [Theorem 1](#thm-risk-decomposition):
>
> $$\begin{aligned}
> {R\mathopen{}\left(m\right)\mathclose{}} - {R\mathopen{}\left(m^*\right)\mathclose{}}
> &= {\mathbb{E}\mathopen{}\left[{\mathopen{}\left({m\mathopen{}\left(X\right)\mathclose{}} - {m^*\mathopen{}\left(X\right)\mathclose{}}\right)\mathclose{}}^{2}\right]\mathclose{}}
> && \text{(squared-error risk decomposition)} \\
> &\ge 0
> && \text{(the expectation of a non-negative variable)}
> \end{aligned}$$
>
> The expectation of the non-negative variable ${\mathopen{}\left({m\mathopen{}\left(X\right)\mathclose{}} - {m^*\mathopen{}\left(X\right)\mathclose{}}\right)\mathclose{}}^{2}$ is zero if and only if the variable is $0$ with probability $1$, meaning $\mathbb{P}({m\mathopen{}\left(X\right)\mathclose{}} = {m^*\mathopen{}\left(X\right)\mathclose{}}) = 1$.

> **NOTE:**
>
> **Example 15 (The best predictor in the best-predictor exercise)** In [Exercise 2](#exr-best-predictor), consider the constant [prediction](#def-prediction) $m_1\mathopen{}\left(X\right)\mathclose{} = 3$. Its [squared-error risk](#def-squared-error-risk) is ${R\mathopen{}\left(m_1\right)\mathclose{}} = 5$. The risk of the conditional mean is ${R\mathopen{}\left(m^*\right)\mathclose{}} = 1$. So $m_1$ has the larger risk. The inequality is strict because $m_1\mathopen{}\left(X\right)\mathclose{} \ne {m^*\mathopen{}\left(X\right)\mathclose{}}$.

> **NOTE:**
>
> **Definition 12 (Residual risk (irreducible risk))** The **residual risk** (also called the **irreducible risk**) is the [squared-error risk](#def-squared-error-risk) of the [conditional expectation function](conditional-expectation.llms.md#def-cond-expectation-function) $\mu$ of [Theorem 1](#thm-risk-decomposition):
>
> $${R\mathopen{}\left(\mu\right)\mathclose{}} = {\mathbb{E}\mathopen{}\left[{\mathopen{}\left({\mathbb{e}\mathopen{}\left(\mu\right)\mathclose{}}\right)\mathclose{}}^{2}\right]\mathclose{}}$$

> **NOTE:**
>
> **Theorem 3 (The residual risk is the expected conditional variance)** Let $X$ and $Y$ be as in [Theorem 2](#thm-best-predictor). Then the [residual risk](#def-irreducible-risk) is the [expectation of](expectation.llms.md#def-expectation) the [conditional variance](variance-covariance.llms.md#def-cond-variance) of $Y$ given $X$:
>
> $${R\mathopen{}\left(\mu\right)\mathclose{}} = {\mathbb{E}\mathopen{}\left[{\operatorname{Var}\mathopen{}\left(Y\mid X\right)\mathclose{}}\right]\mathclose{}}.
> \tag{1}$$

> **NOTE:**
>
> *Proof*. $$\begin{aligned}
> {R\mathopen{}\left(\mu\right)\mathclose{}}
> &= {\mathbb{E}\mathopen{}\left[{\mathopen{}\left({\mathbb{e}\mathopen{}\left(\mu\right)\mathclose{}}\right)\mathclose{}}^{2}\right]\mathclose{}}
> && \text{(definition of the residual risk)} \\
> &= {\mathbb{E}\mathopen{}\left[{\mathopen{}\left({\mu\mathopen{}\left(X\right)\mathclose{}} - Y\right)\mathclose{}}^{2}\right]\mathclose{}}
> && \text{(definition of the prediction error)} \\
> &= {\mathbb{E}\mathopen{}\left[{\mathopen{}\left(Y- {\mu\mathopen{}\left(X\right)\mathclose{}}\right)\mathclose{}}^{2}\right]\mathclose{}}
> && \text{(a square is unchanged by negation)} \\
> &= {\mathbb{E}\mathopen{}\left[{\mathopen{}\left(Y- {\mathbb{E}\mathopen{}\left[Y\mid X\right]\mathclose{}}\right)\mathclose{}}^{2}\right]\mathclose{}}
> && \text{(definition of } \mu\text{)} \\
> &= {\mathbb{E}\mathopen{}\left[{{\mathbb{E}\mathopen{}\left[{\mathopen{}\left(Y- {\mathbb{E}\mathopen{}\left[Y\mid X\right]\mathclose{}}\right)\mathclose{}}^{2} \mid X\right]\mathclose{}}}\right]\mathclose{}}
> && \text{(law of total expectation)} \\
> &= {\mathbb{E}\mathopen{}\left[{\operatorname{Var}\mathopen{}\left(Y\mid X\right)\mathclose{}}\right]\mathclose{}}
> && \text{(definition of conditional variance)}
> \end{aligned}$$

> **NOTE:**
>
> *Remark 7* (The residual risk does not depend on the prediction function). The [residual risk](#def-irreducible-risk) depends only on the [joint distribution](joint-conditional.llms.md#def-joint-distribution) of $(X, Y)$ and not on the prediction function $m$, so no choice of $m$ can achieve a smaller risk. It is the minimum only among [prediction functions](#def-prediction-function) of the given $X$: the [outcome](#def-outcome) may also depend on variables that $X$ leaves out, and those variables are part of the unexplained variation $Y- {\mathbb{E}\mathopen{}\left[Y\mid X\right]\mathclose{}}$. Measuring one of them and adding it to the variables in $X$ can lower the residual risk, as in [Example 17](#exm-irreducible-risk-added-predictor). [\[5, Sec. 2.1.1\]](#ref-james2021islr2e), p. 18 makes the same point: the error term “may contain unmeasured variables that are useful in predicting \[$Y$\]”.

> **NOTE:**
>
> **Example 16 (Residual risk in the best-predictor exercise)** In [Exercise 2](#exr-best-predictor), ${\operatorname{Var}\mathopen{}\left(Y\mid X= 0\right)\mathclose{}} = 1$ and ${\operatorname{Var}\mathopen{}\left(Y\mid X= 1\right)\mathclose{}} = 1$, so the [residual risk](#def-irreducible-risk) is ${\mathbb{E}\mathopen{}\left[{\operatorname{Var}\mathopen{}\left(Y\mid X\right)\mathclose{}}\right]\mathclose{}} = 1$.

> **NOTE:**
>
> **Example 17 (Adding a predictor lowers the residual risk)** Let $X_1$, $X_2$ and $\varepsilon$ be [independent](independence.llms.md#def-indpt), with ${\operatorname{Var}\mathopen{}\left(X_2\right)\mathclose{}} = 1$ and ${\operatorname{Var}\mathopen{}\left(\varepsilon\right)\mathclose{}} = 1$, and let $Y= X_1 + X_2 + \varepsilon$. A [prediction](#def-prediction) from $X_1$ alone has [conditional variance](variance-covariance.llms.md#def-cond-variance) ${\operatorname{Var}\mathopen{}\left(Y\mid X_1\right)\mathclose{}} = {\operatorname{Var}\mathopen{}\left(X_2\right)\mathclose{}} + {\operatorname{Var}\mathopen{}\left(\varepsilon\right)\mathclose{}} = 2$, so the [residual risk](#def-irreducible-risk) is $2$. A prediction from $(X_1, X_2)$ has conditional variance ${\operatorname{Var}\mathopen{}\left(Y\mid X_1, X_2\right)\mathclose{}} = {\operatorname{Var}\mathopen{}\left(\varepsilon\right)\mathclose{}} = 1$, so the residual risk is $1$.

> **NOTE:**
>
> **Definition 13 (Reducible risk)** The **reducible risk** of a [prediction function](#def-prediction-function) $m$ is the [expectation of](expectation.llms.md#def-expectation) the squared difference between ${m\mathopen{}\left(X\right)\mathclose{}}$ and the [conditional mean](conditional-expectation.llms.md#def-cond-expectation-function) ${\mu\mathopen{}\left(X\right)\mathclose{}}$ of the [outcome](#def-outcome):
>
> $${\mathbb{E}\mathopen{}\left[{\mathopen{}\left({m\mathopen{}\left(X\right)\mathclose{}} - {\mu\mathopen{}\left(X\right)\mathclose{}}\right)\mathclose{}}^{2}\right]\mathclose{}}$$

> **NOTE:**
>
> **Proposition 1 (The reducible risk is zero only for the conditional mean)** The [reducible risk](#def-reducible-risk) is zero [if and only if](https://morrison-lab.github.io/mcs/chapters/propositional-logic.html#def-iff) the [prediction function](#def-prediction-function) $m$ equals the [conditional expectation function](conditional-expectation.llms.md#def-cond-expectation-function) with [probability](probability-basics.llms.md#def-probability) 1:
>
> $${\mathbb{E}\mathopen{}\left[{\mathopen{}\left({\mathbb{E}\mathopen{}\left[Y\mid X\right]\mathclose{}} - {m\mathopen{}\left(X\right)\mathclose{}}\right)\mathclose{}}^{2}\right]\mathclose{}} = 0
> \iff
> \mathbb{P}({m\mathopen{}\left(X\right)\mathclose{}} = {\mathbb{E}\mathopen{}\left[Y\mid X\right]\mathclose{}}) = 1$$

> **NOTE:**
>
> *Proof*. Write $Z = {\mathopen{}\left({\mathbb{E}\mathopen{}\left[Y\mid X\right]\mathclose{}} - {m\mathopen{}\left(X\right)\mathclose{}}\right)\mathclose{}}^{2}$. Since $x^2 \ge 0$ for every $x$, with $x^2 = 0$ only at $x = 0$, $Z \ge 0$, and $Z = 0$ exactly when ${m\mathopen{}\left(X\right)\mathclose{}} = {\mathbb{E}\mathopen{}\left[Y\mid X\right]\mathclose{}}$.
>
> **(**$\Leftarrow$) If $\mathbb{P}(Z = 0) = 1$, then $Z$ takes the value 0 with [probability](probability-basics.llms.md#def-probability) 1, so ${\mathbb{E}\mathopen{}\left[Z\right]\mathclose{}} = 0$ by the [definition of expectation](expectation.llms.md#def-expectation).
>
> **(**$\Rightarrow$) Suppose ${\mathbb{E}\mathopen{}\left[Z\right]\mathclose{}} = 0$, and fix $a > 0$. Since $Z \ge 0$, and $Z \ge a$ on the [event](probability-basics.llms.md#def-event) ${\mathopen{}\left\{Z \ge a\right\}\mathclose{}}$:
>
> $$\begin{aligned}
> Z &\ge a \cdot\text{1}_{Z \ge a}
> && \text{(on } {\mathopen{}\left\{Z \ge a\right\}\mathclose{}} \text{ the right side is } a \le Z \text{; elsewhere it is } 0 \le Z \text{)}
> \\ {\mathbb{E}\mathopen{}\left[Z\right]\mathclose{}} &\ge {\mathbb{E}\mathopen{}\left[a \cdot\text{1}_{Z \ge a}\right]\mathclose{}}
> && \text{(expectation preserves inequalities)}
> \\ &= a \cdot\mathbb{P}(Z \ge a)
> && \text{(the expectation of an indicator is the probability of its event)}
> \end{aligned}$$
>
> With ${\mathbb{E}\mathopen{}\left[Z\right]\mathclose{}} = 0$, the displayed chain gives $a \cdot\mathbb{P}(Z \ge a) \le 0$, so $\mathbb{P}(Z \ge a) = 0$. The events ${\mathopen{}\left\{Z \ge 1/n\right\}\mathclose{}}$ for $n = 1, 2, \ldots$ increase to the event ${\mathopen{}\left\{Z > 0\right\}\mathclose{}}$, so by the [continuity of probability](probability-basics.llms.md#thm-continuity-probability):
>
> $$\begin{aligned}
> \mathbb{P}(Z > 0)
> &= \lim_{n \to \infty} \mathbb{P}(Z \ge 1/n)
> && \text{(continuity of probability)}
> \\ &= 0
> && \text{(each term is 0, taking } a = 1/n \text{)}
> \end{aligned}$$
>
> Hence $\mathbb{P}(Z = 0) = 1 - \mathbb{P}(Z > 0) = 1$.

> **NOTE:**
>
> **Example 18 (Reducible risk in the best-predictor exercise)** In [Exercise 2](#exr-best-predictor), the constant [prediction function](#def-prediction-function) $m_1$, with $m_1\mathopen{}\left(X\right)\mathclose{} = 3$, has [reducible risk](#def-reducible-risk) $5 - 1 = 4$, and the prediction function $m_2$, with $m_2\mathopen{}\left(X\right)\mathclose{} = 4X$, has reducible risk $2 - 1 = 1$.

> **NOTE:**
>
> *Remark*. This characterization of the best predictor under squared error loss follows Hastie et al. [\[3, Sec. 2.4\]](#ref-hastie2009elements), eq. 2.11. The risk identity in [Theorem 1](#thm-risk-decomposition)
>
> $${\mathbb{E}\mathopen{}\left[{\mathopen{}\left(Y- {m\mathopen{}\left(X\right)\mathclose{}}\right)\mathclose{}}^{2}\right]\mathclose{}} = {\mathbb{E}\mathopen{}\left[{\mathopen{}\left(Y- {\mathbb{E}\mathopen{}\left[Y\mid X\right]\mathclose{}}\right)\mathclose{}}^{2}\right]\mathclose{}} + {\mathbb{E}\mathopen{}\left[{\mathopen{}\left({\mathbb{E}\mathopen{}\left[Y\mid X\right]\mathclose{}} - {m\mathopen{}\left(X\right)\mathclose{}}\right)\mathclose{}}^{2}\right]\mathclose{}}$$
>
> shows that the total squared-error risk is the sum of the residual risk ([Definition 12](#def-irreducible-risk)) and the reducible risk ([Definition 13](#def-reducible-risk)). James et al. [\[5, Sec. 2.1.1\]](#ref-james2021islr2e), pp. 18–19 calls the squared difference between a [prediction function](#def-prediction-function) and the [conditional mean](conditional-expectation.llms.md#def-cond-expectation-function) the “reducible error”.

> **NOTE:**
>
> **Corollary 1 (Conditional mean as the minimizer of squared-error risk)** Let $X$ and $Y$ be [jointly distributed](joint-conditional.llms.md#def-jointly-distributed) random variables with ${\mathbb{E}\mathopen{}\left[Y^2\right]\mathclose{}} < \infty$. Among [prediction functions](#def-prediction-function) $m$ with ${\mathbb{E}\mathopen{}\left[{m\mathopen{}\left(X\right)\mathclose{}}^2\right]\mathclose{}} < \infty$, the [conditional expectation function](conditional-expectation.llms.md#def-cond-expectation-function) is a [minimizer](https://morrison-lab.github.io/mds/algebra-basics.html#def-global-minimizer) of the [squared-error risk](#def-squared-error-risk):
>
> $${\mathbb{E}\mathopen{}\left[Y\mid X\right]\mathclose{}} \in \arg \min_{m} {\mathbb{E}\mathopen{}\left[{\mathopen{}\left(Y- {m\mathopen{}\left(X\right)\mathclose{}}\right)\mathclose{}}^{2}\right]\mathclose{}},$$
>
> where $\arg \min$ is the [set of minimizers](https://morrison-lab.github.io/mds/algebra-basics.html#def-argmin).

> **NOTE:**
>
> *Proof*. By [Theorem 2](#thm-best-predictor), ${m^*\mathopen{}\left(X\right)\mathclose{}} = {\mathbb{E}\mathopen{}\left[Y\mid X\right]\mathclose{}}$ has [risk](#def-risk) no larger than that of any [prediction function](#def-prediction-function) $m$, so it is a [minimizer](https://morrison-lab.github.io/mds/algebra-basics.html#def-global-minimizer).

> **NOTE:**
>
> **Example 19 (The minimizer in the best-predictor exercise)** In [Exercise 2](#exr-best-predictor), the [conditional expectation function](conditional-expectation.llms.md#def-cond-expectation-function) ${m^*\mathopen{}\left(X\right)\mathclose{}}$ has [risk](#def-risk) $1$. The constant [prediction function](#def-prediction-function) $m_1$, with $m_1\mathopen{}\left(X\right)\mathclose{} = 3$, has risk $5$ and $m_2\mathopen{}\left(X\right)\mathclose{} = 4X$ has risk $2$, both larger than $1$. So $m^*$ is the [minimizer](https://morrison-lab.github.io/mds/algebra-basics.html#def-global-minimizer) among the three.

> **NOTE:**
>
> **Corollary 2 (The minimizer of squared-error risk is unique up to probability-1 equality)** Let $X$ and $Y$ be [jointly distributed](joint-conditional.llms.md#def-jointly-distributed) random variables with ${\mathbb{E}\mathopen{}\left[Y^2\right]\mathclose{}} < \infty$. Every [prediction function](#def-prediction-function) $m$ with ${\mathbb{E}\mathopen{}\left[{m\mathopen{}\left(X\right)\mathclose{}}^2\right]\mathclose{}} < \infty$ that is a [minimizer](https://morrison-lab.github.io/mds/algebra-basics.html#def-global-minimizer) of the [squared-error risk](#def-squared-error-risk) (see [Corollary 1](#cor-best-predictor-argmin)) satisfies:
>
> $$\mathbb{P}({m\mathopen{}\left(X\right)\mathclose{}} = {\mathbb{E}\mathopen{}\left[Y\mid X\right]\mathclose{}}) = 1$$

> **NOTE:**
>
> *Proof*. If $m$ is a [minimizer](https://morrison-lab.github.io/mds/algebra-basics.html#def-global-minimizer), its [risk](#def-risk) equals that of $m^*$, so the equality case of [Theorem 2](#thm-best-predictor) gives $\mathbb{P}({m\mathopen{}\left(X\right)\mathclose{}} = {m^*\mathopen{}\left(X\right)\mathclose{}}) = 1$.

> **NOTE:**
>
> **Example 20 (Uniqueness in the best-predictor exercise)** In [Exercise 2](#exr-best-predictor), $m_2\mathopen{}\left(X\right)\mathclose{} = 4X$ differs from ${m^*\mathopen{}\left(X\right)\mathclose{}}$ when $X= 0$, which has probability $0.5$. So $m_2$ is not a [minimizer](https://morrison-lab.github.io/mds/algebra-basics.html#def-global-minimizer), which matches its [risk](#def-risk) $2$ being larger than $1$.

# 2 The best constant prediction

> **NOTE:**
>
> **Exercise 3 (Predicting with one number)** A city must predict how many burglaries $Y$ a randomly chosen neighborhood will have next year, using no [input](#def-input) at all: it predicts the same number $c$ for every neighborhood. Let $\mu$ be the [mean](expectation.llms.md#def-expectation) ${\mathbb{E}\mathopen{}\left[Y\right]\mathclose{}}$ of $Y$. The [expected squared error](#def-squared-error-risk) of $c$ says how far that one number misses on [average](expectation.llms.md#def-expectation), so it is the quantity the city wants to make small.
>
> Express the expected squared error of the [prediction](#def-prediction) $c$ as a function of $c$.
>
> > **TIP:**
> >
> > Apply the [squared error loss](#def-squared-error-loss) to the number $c$, and take its [expectation](expectation.llms.md#def-expectation).

> **NOTE:**
>
> *Solution 3*. The [squared error](#def-squared-error-loss) of the [prediction](#def-prediction) $c$ is ${\mathopen{}\left(Y - c\right)\mathclose{}}^{2}$, so its [expectation](expectation.llms.md#def-expectation) is ${\mathbb{E}\mathopen{}\left[{\mathopen{}\left(Y - c\right)\mathclose{}}^{2}\right]\mathclose{}}$.

> **NOTE:**
>
> **Exercise 4 (Predicting with one number (part 2))** Again, $Y$ is next year’s burglary count in a randomly chosen neighborhood, $c$ is a single number predicted for every neighborhood, and $\mu$ is the [mean](expectation.llms.md#def-expectation) ${\mathbb{E}\mathopen{}\left[Y\right]\mathclose{}}$ of $Y$.
>
> Split ${\mathbb{E}\mathopen{}\left[{\mathopen{}\left(Y - c\right)\mathclose{}}^{2}\right]\mathclose{}}$ into two parts: one that does not depend on $c$, and one that grows as $c$ moves away from $\mu$.
>
> > **TIP:**
> >
> > Inside the [square](https://morrison-lab.github.io/mds/algebra-basics.html#def-square), add and subtract $\mu$. Then use the [square of a sum](https://morrison-lab.github.io/mds/algebra-sums.html#thm-square-of-a-sum), [linearity of expectation](expectation.llms.md#thm-linearity-expectation), and the [variance as an expected squared deviation](variance-covariance.llms.md#thm-variance-expanded).

> **NOTE:**
>
> *Solution 4*. Add and subtract $\mu$ inside the [square](https://morrison-lab.github.io/mds/algebra-basics.html#def-square):
>
> $${\mathbb{E}\mathopen{}\left[{\mathopen{}\left(Y - c\right)\mathclose{}}^{2}\right]\mathclose{}}
> = {\mathbb{E}\mathopen{}\left[{\mathopen{}\left((Y - \mu) + (\mu- c)\right)\mathclose{}}^{2}\right]\mathclose{}} .$$
>
> Expand the square, using the [square of a sum](https://morrison-lab.github.io/mds/algebra-sums.html#thm-square-of-a-sum):
>
> $$= {\mathbb{E}\mathopen{}\left[{\mathopen{}\left(Y - \mu\right)\mathclose{}}^{2} + 2 (Y - \mu)(\mu- c) + {\mathopen{}\left(\mu- c\right)\mathclose{}}^{2}\right]\mathclose{}} .$$
>
> Apply [linearity of expectation](expectation.llms.md#thm-linearity-expectation). The numbers $\mu$ and $c$ are [constant](https://morrison-lab.github.io/mds/algebra-polynomials.html#def-constant-function)s, so $2(\mu- c)$ and ${\mathopen{}\left(\mu- c\right)\mathclose{}}^{2}$ come outside the expectation:
>
> $$= {\mathbb{E}\mathopen{}\left[{\mathopen{}\left(Y - \mu\right)\mathclose{}}^{2}\right]\mathclose{}} + 2 (\mu- c) {\mathbb{E}\mathopen{}\left[Y - \mu\right]\mathclose{}} + {\mathopen{}\left(\mu- c\right)\mathclose{}}^{2} .$$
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
> $$= {\mathbb{E}\mathopen{}\left[{\mathopen{}\left(Y - \mu\right)\mathclose{}}^{2}\right]\mathclose{}} + {\mathopen{}\left(\mu- c\right)\mathclose{}}^{2} .$$
>
> The first term is the [variance of](variance-covariance.llms.md#thm-variance-expanded) $Y$:
>
> $$= {\operatorname{Var}\mathopen{}\left(Y\right)\mathclose{}} + {\mathopen{}\left(\mu- c\right)\mathclose{}}^{2} .$$

> **NOTE:**
>
> **Theorem 4 (Expected squared error of a constant prediction)** Let $Y$ be a [random variable](random-variables.llms.md#def-random-variable) with [mean](expectation.llms.md#def-expectation) $\mu$ and finite [variance](variance-covariance.llms.md#def-variance). Then for every number $c$,
>
> $${\mathbb{E}\mathopen{}\left[{\mathopen{}\left(Y - c\right)\mathclose{}}^{2}\right]\mathclose{}} = {\operatorname{Var}\mathopen{}\left(Y\right)\mathclose{}} + {\mathopen{}\left(\mu- c\right)\mathclose{}}^{2}.
> \tag{2}$$

> **NOTE:**
>
> *Proof*. Add and subtract $\mu$ inside the square, expand it, and take the [expectation](expectation.llms.md#def-expectation) [term](https://morrison-lab.github.io/mds/algebra-sums.html#def-term) by term:
>
> $$\begin{aligned}
> {\mathbb{E}\mathopen{}\left[{\mathopen{}\left(Y - c\right)\mathclose{}}^{2}\right]\mathclose{}}
> &= {\mathbb{E}\mathopen{}\left[{\mathopen{}\left((Y - \mu) + (\mu- c)\right)\mathclose{}}^{2}\right]\mathclose{}}
> && \text{(add and subtract } \mu\text{)} \\
> &= {\mathbb{E}\mathopen{}\left[{\mathopen{}\left(Y - \mu\right)\mathclose{}}^{2} + 2(\mu- c)(Y - \mu) + {\mathopen{}\left(\mu- c\right)\mathclose{}}^{2}\right]\mathclose{}}
> && \text{(expand the square of a sum)} \\
> &= {\mathbb{E}\mathopen{}\left[{\mathopen{}\left(Y - \mu\right)\mathclose{}}^{2}\right]\mathclose{}} + 2(\mu- c){\mathbb{E}\mathopen{}\left[Y - \mu\right]\mathclose{}} + {\mathopen{}\left(\mu- c\right)\mathclose{}}^{2}
> && \text{(linearity of expectation; } \mu\text{ and } c \text{ are constants)} \\
> &= {\operatorname{Var}\mathopen{}\left(Y\right)\mathclose{}} + 2(\mu- c){\mathbb{E}\mathopen{}\left[Y - \mu\right]\mathclose{}} + {\mathopen{}\left(\mu- c\right)\mathclose{}}^{2}
> && \text{(variance as expected squared deviation)} \\
> &= {\operatorname{Var}\mathopen{}\left(Y\right)\mathclose{}} + 2(\mu- c) \cdot 0 + {\mathopen{}\left(\mu- c\right)\mathclose{}}^{2}
> && \text{(} {\mathbb{E}\mathopen{}\left[Y - \mu\right]\mathclose{}} = {\mathbb{E}\mathopen{}\left[Y\right]\mathclose{}} - \mu= 0 \text{)} \\
> &= {\operatorname{Var}\mathopen{}\left(Y\right)\mathclose{}} + {\mathopen{}\left(\mu- c\right)\mathclose{}}^{2}
> && \text{(zero times a number)}
> \end{aligned}$$

> **NOTE:**
>
> **Exercise 5 (The best single number)** Use [Theorem 4](#thm-constant-prediction-decompose).
>
> Which number $c$ minimizes ${\mathbb{E}\mathopen{}\left[{\mathopen{}\left(Y - c\right)\mathclose{}}^{2}\right]\mathclose{}}$?
>
> > **TIP:**
> >
> > In [Equation 2](#eq-constant-prediction-decompose), ask which term depends on $c$, and when a [square](https://morrison-lab.github.io/mds/algebra-basics.html#def-square) is smallest.

> **NOTE:**
>
> *Solution 5*. In [Equation 2](#eq-constant-prediction-decompose), the first term, ${\operatorname{Var}\mathopen{}\left(Y\right)\mathclose{}}$, does not depend on $c$. The second term, ${\mathopen{}\left(\mu- c\right)\mathclose{}}^{2}$, is a [square](https://morrison-lab.github.io/mds/algebra-basics.html#def-square), so it is never negative, and it is zero exactly when $c = \mu$. So
>
> $$\begin{aligned}
> c &= \mu\\
> &= {\mathbb{E}\mathopen{}\left[Y\right]\mathclose{}}
> \end{aligned}$$
>
> minimizes the [expected squared error](#def-squared-error-risk), and no other number does. The [set of minimizers](https://morrison-lab.github.io/mds/algebra-basics.html#def-argmin) has the single element $\mu$.

> **NOTE:**
>
> **Exercise 6 (The best single number (part 2))** Again, $Y$ is next year’s burglary count in a randomly chosen neighborhood, and $c$ is a single number predicted for every neighborhood.
>
> What is the smallest [expected squared error](#def-squared-error-risk) that any [constant](https://morrison-lab.github.io/mds/algebra-polynomials.html#def-constant-function) [prediction](#def-prediction) can achieve?
>
> > **TIP:**
> >
> > Use [Equation 2](#eq-constant-prediction-decompose) and your answer to [Exercise 5](#exr-best-constant).

> **NOTE:**
>
> *Solution 6*. At $c = \mu$, the second term is zero, so the smallest [expected squared error](#def-squared-error-risk) is ${\operatorname{Var}\mathopen{}\left(Y\right)\mathclose{}}$.
>
> Under [squared error](#def-squared-error-loss), the best [prediction](#def-prediction) made without any [input](#def-input) is the [mean](expectation.llms.md#def-expectation), and what remains is the [variance](variance-covariance.llms.md#def-variance). A prediction that uses an input $X$ can improve on ${\operatorname{Var}\mathopen{}\left(Y\right)\mathclose{}}$ only through how the mean of $Y$ changes with $X$. The [conditional expectation function](conditional-expectation.llms.md#def-cond-expectation-function) describes that change.

> **NOTE:**
>
> **Corollary 3 (The mean is the best constant prediction under squared error)** Under the assumptions of [Theorem 4](#thm-constant-prediction-decompose),
>
> $$\arg \min_{c \in \mathbb{R}} {\mathbb{E}\mathopen{}\left[{\mathopen{}\left(Y - c\right)\mathclose{}}^{2}\right]\mathclose{}} = {\mathopen{}\left\{\mu\right\}\mathclose{}}
> \quad \text{and} \quad
> \min_{c \in \mathbb{R}} {\mathbb{E}\mathopen{}\left[{\mathopen{}\left(Y - c\right)\mathclose{}}^{2}\right]\mathclose{}} = {\operatorname{Var}\mathopen{}\left(Y\right)\mathclose{}},$$
>
> where $\arg \min$ is the [set of minimizers](https://morrison-lab.github.io/mds/algebra-basics.html#def-argmin).

> **NOTE:**
>
> *Proof*. In [Equation 2](#eq-constant-prediction-decompose) the first term, ${\operatorname{Var}\mathopen{}\left(Y\right)\mathclose{}}$, does not depend on $c$. The second term, ${\mathopen{}\left(\mu- c\right)\mathclose{}}^{2}$, is a square, so it is never negative, and it is zero exactly when $c = \mu$. So $c = \mu$ minimizes the expected squared error and no other number does, and at $c = \mu$ the expected squared error is ${\operatorname{Var}\mathopen{}\left(Y\right)\mathclose{}}$.

> **NOTE:**
>
> **Example 21 (The best constant prediction of fuel economy)** Take the 392 cars in the Auto data [described on the limit theorems page](limit-theorems.llms.md#exm-clt-auto) as the whole population, and predict the fuel economy (`mpg`) of a car drawn at random with one number $c$. The code below computes the expected squared error of three constants, and sets each beside the right side of [Equation 2](#eq-constant-prediction-decompose).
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
> grid_deviations <- outer(mpg, c_grid, "-")
> grid_squared <- grid_deviations^2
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

# 3 Independent noise plus a random variable

## Additive noise decomposition

> **NOTE:**
>
> **Definition 14 (Additive noise decomposition)** For [random variables](random-variables.llms.md#def-random-variable) $Y$ and $X$, the **additive noise decomposition** expresses the [outcome](#def-outcome) $Y$ as its [conditional expectation](conditional-expectation.llms.md#def-cond-expectation) ${{\mathbb{E}\mathopen{}\left[Y \mid X\right]\mathclose{}}}$ given $X$ plus the [conditional noise](variance-covariance.llms.md#rem-conditional-marginal-noise) $\varepsilon= Y- {{\mathbb{E}\mathopen{}\left[Y \mid X\right]\mathclose{}}}$ [\[6\]](#ref-wikipedia_additive_noise), [\[7\]](#ref-wiktionary_decomposition):
>
> $$Y= {{\mathbb{E}\mathopen{}\left[Y \mid X\right]\mathclose{}}} + \varepsilon
> \tag{3}$$

> **NOTE:**
>
> **Example 23 (Additive noise decomposition for a line)**
>
> Suppose ${{\mathbb{E}\mathopen{}\left[Y \mid X\right]\mathclose{}}} = 1 + 2X$. Given $X= 3$, the [conditional expectation](conditional-expectation.llms.md#def-cond-expectation) is $1 + 2 \cdot 3 = 7$, so an [outcome](#def-outcome) of $Y= 8$ has [noise](variance-covariance.llms.md#rem-conditional-marginal-noise) $\varepsilon= 8 - 7 = 1$, and $8 = 7 + 1$ is [Equation 3](#eq-additive-noise-decomposition) at that outcome.

Because the [noise](variance-covariance.llms.md#rem-conditional-marginal-noise) is measured from that [conditional expectation](conditional-expectation.llms.md#def-cond-expectation), it has [mean](expectation.llms.md#def-expectation) zero given every value of $X$ by definition, as [the remark on noise given a covariate or value](variance-covariance.llms.md#rem-noise-given-covariate-or-value) shows. A model assumes something about the noise’s [variance](variance-covariance.llms.md#def-variance) or [distribution](random-variables.llms.md#def-distribution), such as a constant variance $\sigma^2$, and never about its mean.

> **NOTE:**
>
> **Proposition 2 (A prediction function’s error is its gap from the conditional mean plus the noise)** Let $Y$ and $X$ be [random variables](random-variables.llms.md#def-random-variable) with [conditional mean](conditional-expectation.llms.md#def-cond-expectation) ${\mu\mathopen{}\left(x\right)\mathclose{}} = {{\mathbb{E}\mathopen{}\left[Y \mid X= x\right]\mathclose{}}}$, let $\varepsilon= Y- {\mu\mathopen{}\left(X\right)\mathclose{}}$ be the [conditional noise](variance-covariance.llms.md#rem-conditional-marginal-noise) of $Y$, and let $m$ be any [function](https://morrison-lab.github.io/mcs/chapters/functions.html#def-function) of a value of $X$. Then the error $Y- {m\mathopen{}\left(X\right)\mathclose{}}$ of $m$ is its gap ${\mu\mathopen{}\left(X\right)\mathclose{}} - {m\mathopen{}\left(X\right)\mathclose{}}$ from the conditional mean plus the noise:
>
> $$Y- {m\mathopen{}\left(X\right)\mathclose{}} = {\mathopen{}\left({\mu\mathopen{}\left(X\right)\mathclose{}} - {m\mathopen{}\left(X\right)\mathclose{}}\right)\mathclose{}} + \varepsilon
> \tag{4}$$
>
> Given $X= x$, the error has [conditional expectation](conditional-expectation.llms.md#def-cond-expectation) ${\mu\mathopen{}\left(x\right)\mathclose{}} - {m\mathopen{}\left(x\right)\mathclose{}}$, which is zero for every value $x$ exactly when $m$ is the conditional mean $\mu$.

> **NOTE:**
>
> *Proof*. Start from the right side of [Equation 4](#eq-prediction-error-gap). Its [noise](variance-covariance.llms.md#rem-conditional-marginal-noise) is $\varepsilon= Y- {\mu\mathopen{}\left(X\right)\mathclose{}}$ by definition, and each later row applies one operation, named at its right end:
>
> $$\begin{aligned}
> {\mathopen{}\left({\mu\mathopen{}\left(X\right)\mathclose{}} - {m\mathopen{}\left(X\right)\mathclose{}}\right)\mathclose{}} + \varepsilon
> &= {\mathopen{}\left({\mu\mathopen{}\left(X\right)\mathclose{}} - {m\mathopen{}\left(X\right)\mathclose{}}\right)\mathclose{}} + {\mathopen{}\left(Y - {\mu\mathopen{}\left(X\right)\mathclose{}}\right)\mathclose{}} && \text{(definition of the noise)} \\
> &= {\mu\mathopen{}\left(X\right)\mathclose{}} - {m\mathopen{}\left(X\right)\mathclose{}} + Y- {\mu\mathopen{}\left(X\right)\mathclose{}} && \text{(removing the parentheses)} \\
> &= Y+ {\mu\mathopen{}\left(X\right)\mathclose{}} - {\mu\mathopen{}\left(X\right)\mathclose{}} - {m\mathopen{}\left(X\right)\mathclose{}} && \text{(reordering the terms)} \\
> &= Y+ {\mathopen{}\left({\mu\mathopen{}\left(X\right)\mathclose{}} - {\mu\mathopen{}\left(X\right)\mathclose{}}\right)\mathclose{}} - {m\mathopen{}\left(X\right)\mathclose{}} && \text{(grouping the like terms)} \\
> &= Y+ 0 - {m\mathopen{}\left(X\right)\mathclose{}} && \text{(a quantity minus itself is zero)} \\
> &= Y- {m\mathopen{}\left(X\right)\mathclose{}} && \text{(adding zero changes nothing)}
> \end{aligned}
> \tag{5}$$
>
> The last line is the left side of [Equation 4](#eq-prediction-error-gap).
>
> Given $X= x$, the gap ${\mu\mathopen{}\left(x\right)\mathclose{}} - {m\mathopen{}\left(x\right)\mathclose{}}$ is a constant, so its [expectation](expectation.llms.md#def-expectation) is itself. The [noise](variance-covariance.llms.md#rem-conditional-marginal-noise) has expectation zero given $X= x$ by the remark on [noise given a covariate or value](variance-covariance.llms.md#rem-noise-given-covariate-or-value). By [linearity of conditional expectation](conditional-expectation.llms.md#thm-cond-linearity), the [expectation of](expectation.llms.md#def-expectation) the [sum](https://morrison-lab.github.io/mds/algebra-sums.html#def-summation) is the sum of these two expectations, which is ${\mu\mathopen{}\left(x\right)\mathclose{}} - {m\mathopen{}\left(x\right)\mathclose{}}$. The gap is zero for every $x$ exactly when ${m\mathopen{}\left(x\right)\mathclose{}} = {\mu\mathopen{}\left(x\right)\mathclose{}}$ for every $x$.

> **NOTE:**
>
> **Example 24 (A line through the origin has error with a nonzero mean)**
>
> Suppose ${\mu\mathopen{}\left(x\right)\mathclose{}} = 1 + 2x$ and ${m\mathopen{}\left(x\right)\mathclose{}} = 2x$. Given $X= 3$, the [conditional mean](conditional-expectation.llms.md#def-cond-expectation) is $1 + 2 \cdot 3 = 7$ and the [prediction](#def-prediction) is $2 \cdot 3 = 6$, so the gap is $7 - 6 = 1$. An [outcome](#def-outcome) of $Y= 8$ has error $8 - 6 = 2$, which is the gap $1$ plus the [noise](variance-covariance.llms.md#rem-conditional-marginal-noise) $8 - 7 = 1$, as [Equation 4](#eq-prediction-error-gap) says. The error has mean $1$ given $X= 3$ because $m$ is not the conditional mean.

That the noise has mean zero gives one [identity](https://morrison-lab.github.io/mds/algebra-basics.html#def-identity), used repeatedly across statistical modeling and machine learning.

> **NOTE:**
>
> *Remark 8* (Requiring mean zero restricts only the function). Suppose an [outcome](#def-outcome) is written as a function of the [input](#def-input) plus a [random](random-variables.llms.md#def-random-variable) term whose mean given the input is not zero, and that mean may depend on the input. That term differs from the [noise](variance-covariance.llms.md#rem-conditional-marginal-noise). The data identify only the [sum](https://morrison-lab.github.io/mds/algebra-sums.html#def-summation) of the function and the term’s mean given the input. That sum is the mean of the outcome given the input. The noise is the [deviation](variance-covariance.llms.md#def-deviation) of the term from its own mean given the input. So requiring mean zero does not change which [distributions](random-variables.llms.md#def-distribution) the data can have. It restricts the model for the function only when the function cannot take the value of the outcome’s mean given the input, as with a regression through the origin, and then the restriction is on the function alone, as [Example 24](#exm-prediction-error-gap) shows.

> **NOTE:**
>
> **Exercise 7 (The conditional distribution of the noise)** Let $Y$ and $X$ be [random variables](random-variables.llms.md#def-random-variable), with [conditional mean](conditional-expectation.llms.md#def-cond-expectation) ${\mu\mathopen{}\left(x\right)\mathclose{}} = {{\mathbb{E}\mathopen{}\left[Y \mid X= x\right]\mathclose{}}}$ at each value $x$ of $X$, and let $\varepsilon= Y- {\mu\mathopen{}\left(X\right)\mathclose{}}$ be the [conditional noise](variance-covariance.llms.md#rem-conditional-marginal-noise) of $Y$, and fix a [real number](https://morrison-lab.github.io/mcs/chapters/sets.html#def-real-numbers) $\varepsilon$.
>
> Find ${{\Pr\mathopen{}\left(\varepsilon\le \varepsilon \mid X= x\right)\mathclose{}}}$ as a [conditional probability](probability-basics.llms.md#def-conditional-prob) about $Y$ alone.

> **NOTE:**
>
> *Solution 7*. Given $X= x$, the value ${\mu\mathopen{}\left(X\right)\mathclose{}}$ is the constant ${\mu\mathopen{}\left(x\right)\mathclose{}}$. Moving that constant across the inequality turns a statement about the [noise](variance-covariance.llms.md#rem-conditional-marginal-noise) into one about the [outcome](#def-outcome).
>
> $$\begin{aligned}
> {{\Pr\mathopen{}\left(\varepsilon\le \varepsilon \mid X= x\right)\mathclose{}}}
> &= {{\Pr\mathopen{}\left(Y- {\mu\mathopen{}\left(X\right)\mathclose{}} \le \varepsilon \mid X= x\right)\mathclose{}}}
> && \text{(definition of the noise)} \\
> &= {{\Pr\mathopen{}\left(Y- {\mu\mathopen{}\left(x\right)\mathclose{}} \le \varepsilon \mid X= x\right)\mathclose{}}}
> && \text{(given } X= x\text{, } {\mu\mathopen{}\left(X\right)\mathclose{}} = {\mu\mathopen{}\left(x\right)\mathclose{}} \text{)} \\
> &= {{\Pr\mathopen{}\left(Y\le {\mu\mathopen{}\left(x\right)\mathclose{}} + \varepsilon \mid X= x\right)\mathclose{}}}
> && \text{(add } {\mu\mathopen{}\left(x\right)\mathclose{}} \text{ to both sides of the inequality)}
> \end{aligned}
> \tag{6}$$
>
> So the noise at $\varepsilon$ has the [probability](probability-basics.llms.md#def-probability) that the [outcome](#def-outcome) has at ${\mu\mathopen{}\left(x\right)\mathclose{}} + \varepsilon$: the noise’s [conditional distribution](joint-conditional.llms.md#def-cond-distribution) is the outcome’s, moved left by ${\mu\mathopen{}\left(x\right)\mathclose{}}$.

> **NOTE:**
>
> **Theorem 5 (The noise’s conditional distribution is the outcome’s, shifted by the mean)** Let $Y$ and $X$ be [random variables](random-variables.llms.md#def-random-variable) with [conditional mean](conditional-expectation.llms.md#def-cond-expectation) ${\mu\mathopen{}\left(x\right)\mathclose{}} = {{\mathbb{E}\mathopen{}\left[Y \mid X= x\right]\mathclose{}}}$, and let $\varepsilon= Y- {\mu\mathopen{}\left(X\right)\mathclose{}}$ be the [conditional noise](variance-covariance.llms.md#rem-conditional-marginal-noise) of $Y$. Then, given any value $x$ of $X$, the noise has the same [conditional distribution](joint-conditional.llms.md#def-cond-distribution) as the [outcome](#def-outcome) shifted down by its conditional mean ${\mu\mathopen{}\left(x\right)\mathclose{}}$: the [probability](probability-basics.llms.md#def-probability) ${{\Pr\mathopen{}\left(\varepsilon\le \varepsilon \mid X= x\right)\mathclose{}}}$ that the noise is at most a [real number](https://morrison-lab.github.io/mcs/chapters/sets.html#def-real-numbers) $\varepsilon$ equals the probability ${{\Pr\mathopen{}\left(Y\le {\mu\mathopen{}\left(x\right)\mathclose{}} + \varepsilon \mid X= x\right)\mathclose{}}}$ that the outcome is at most ${\mu\mathopen{}\left(x\right)\mathclose{}} + \varepsilon$,
>
> $${{\Pr\mathopen{}\left(\varepsilon\le \varepsilon \mid X= x\right)\mathclose{}}} = {{\Pr\mathopen{}\left(Y\le {\mu\mathopen{}\left(x\right)\mathclose{}} + \varepsilon \mid X= x\right)\mathclose{}}}
> \tag{7}$$
>
> Reading [Equation 7](#eq-noise-shift) from right to left gives the [converse](https://morrison-lab.github.io/mcs/chapters/propositional-logic.html#def-converse): the outcome’s conditional distribution function at $y$ is the noise’s at $y- {\mu\mathopen{}\left(x\right)\mathclose{}}$.

> **NOTE:**
>
> *Proof*. Substituting the definition of the [noise](variance-covariance.llms.md#rem-conditional-marginal-noise), the [event](probability-basics.llms.md#def-event) $\{\varepsilon\le \varepsilon\}$ is the event $\{Y- {\mu\mathopen{}\left(X\right)\mathclose{}} \le \varepsilon\}$. Given $X= x$, ${\mu\mathopen{}\left(X\right)\mathclose{}}$ is the constant ${\mu\mathopen{}\left(x\right)\mathclose{}}$. Adding this constant to both sides turns the event into $\{Y\le {\mu\mathopen{}\left(x\right)\mathclose{}} + \varepsilon\}$, which gives [Equation 7](#eq-noise-shift). Each step is an equivalence, so the same steps in reverse prove the [converse](https://morrison-lab.github.io/mcs/chapters/propositional-logic.html#def-converse), with $y= {\mu\mathopen{}\left(x\right)\mathclose{}} + \varepsilon$. These steps are the solution to [Exercise 7](#exr-noise-distribution-shift), worked in [Solution 7](#sol-noise-distribution-shift).

> **NOTE:**
>
> **Example 25 (A Gaussian outcome has Gaussian noise)** Let ${\mu\mathopen{}\left(x\right)\mathclose{}} = 1 + 2x$, and suppose that given $X= x$ the [outcome](#def-outcome) $Y$ has the [Gaussian distribution](random-variables.llms.md#def-normal) ${\operatorname{N}\mathopen{}\left({\mu\mathopen{}\left(x\right)\mathclose{}}, 1\right)\mathclose{}}$. By [Theorem 5](#thm-noise-distribution-shift), the [noise](variance-covariance.llms.md#rem-conditional-marginal-noise)’s [conditional distribution](joint-conditional.llms.md#def-cond-distribution) function at $\varepsilon$ is the outcome’s at ${\mu\mathopen{}\left(x\right)\mathclose{}} + \varepsilon$, which is the [standard Gaussian distribution](random-variables.llms.md#def-normal) function at $\varepsilon$ for every $x$. So the noise has the [standard Gaussian distribution](random-variables.llms.md#def-normal) given every value of $X$. Conversely, if the noise has that [distribution](random-variables.llms.md#def-distribution) given every value of $X$, then the [converse](https://morrison-lab.github.io/mcs/chapters/propositional-logic.html#def-converse) in [Theorem 5](#thm-noise-distribution-shift) says $Y= {\mu\mathopen{}\left(X\right)\mathclose{}} + \varepsilon$ has the distribution ${\operatorname{N}\mathopen{}\left({\mu\mathopen{}\left(x\right)\mathclose{}}, 1\right)\mathclose{}}$ given $X= x$, because adding the constant ${\mu\mathopen{}\left(x\right)\mathclose{}}$ moves the mean of a [Gaussian distribution](random-variables.llms.md#def-normal) and leaves its [variance](variance-covariance.llms.md#def-variance) unchanged.
>
> So each assumption implies the other. [Figure 2](#fig-noise-distribution-shift) shows the shift.
>
> > **NOTE:**
> >
> > Code: plot the density of the outcome and of the noise at three values of the input
> >
> > ``` python
> > import numpy as np
> > import matplotlib.pyplot as plt
> >
> > inputs = [0, 1, 2]
> > colors = ["#1f77b4", "#ff7f0e", "#2ca02c"]
> > values = np.linspace(-4, 8, 400)
> >
> >
> > def normal_density(z):
> >     return np.exp(-(z**2) / 2) / np.sqrt(2 * np.pi)
> >
> >
> > fig, axes = plt.subplots(1, 2, figsize=(7, 3.5), sharey=True, layout="constrained")
> > for x, color in zip(inputs, colors):
> >     mean = 1 + 2 * x
> >     axes[0].plot(values, normal_density(values - mean), color=color, label=f"x = {x}")
> >     axes[1].plot(values - mean, normal_density(values - mean), color=color, linestyle="--")
> > axes[0].set_title("outcome given x")
> > axes[1].set_title("noise given x")
> > axes[0].set_xlabel("outcome")
> > axes[1].set_xlabel("noise")
> > axes[0].set_ylabel("density")
> > axes[0].legend()
> > plt.show()
> > ```
> >
> > Code: plot the outcome and noise densities
> >
> > ``` downlit
> > input_values <- c(0, 1, 2)
> > inputs <- dplyr::tibble(x = input_values)
> > value_seq <- seq(-4, 8, length.out = 400)
> > grid <- dplyr::tibble(value = value_seq)
> > curves <- dplyr::cross_join(inputs, grid)
> > curves <- dplyr::mutate(curves, mean = 1 + 2 * x, density = dnorm(value - mean))
> > outcome_curves <- dplyr::transmute(
> >   curves,
> >   x = factor(x),
> >   `outcome or noise` = value,
> >   density,
> >   quantity = "outcome given x"
> > )
> > noise_curves <- dplyr::transmute(
> >   curves,
> >   x = factor(x),
> >   `outcome or noise` = value - mean,
> >   density,
> >   quantity = "noise given x"
> > )
> > both <- dplyr::bind_rows(outcome_curves, noise_curves)
> > quantity_order <- c("outcome given x", "noise given x")
> > both <- dplyr::mutate(
> >   both,
> >   quantity = factor(quantity, levels = quantity_order)
> > )
> >
> > both |>
> >   ggplot2::ggplot() +
> >   ggplot2::aes(x = `outcome or noise`, y = density, colour = x) +
> >   ggplot2::geom_line() +
> >   ggplot2::facet_wrap(ggplot2::vars(quantity)) +
> >   ggplot2::theme_minimal()
> > ```
> >
> > ## Python
> >
> > [![Two panels side by side. The left panel shows three bell curves of the outcome, centered at 1, 3 and 5, one for each input value 0, 1 and 2. The right panel shows the noise: the same three curves, each moved to be centered at 0, so that they lie exactly on top of one another.](loss-risk_files/figure-html/noise-distribution-shift-py-1.png)](loss-risk_files/figure-html/noise-distribution-shift-py-1.png "Figure 2: The conditional densities of the outcome, and of the noise, given three values of the input. Moving each outcome curve left by its conditional mean lays it exactly on the noise curve, which is the same for every value of the input.")
> >
> > ## R
> >
> > [![Two panels side by side. The left panel shows three bell curves of the outcome, centered at 1, 3 and 5, one for each input value 0, 1 and 2. The right panel shows the noise: the same three curves, each moved to be centered at 0, so that they lie exactly on top of one another.](loss-risk_files/figure-html/noise-distribution-shift-r-1.png)](loss-risk_files/figure-html/noise-distribution-shift-r-1.png "Figure 2: The conditional densities of the outcome, and of the noise, given three values of the input. Moving each outcome curve left by its conditional mean lays it exactly on the noise curve, which is the same for every value of the input.")
> >
> > Figure 2: The [conditional densities](joint-conditional.llms.md#def-cond-distribution) of the [outcome](#def-outcome), and of the [noise](variance-covariance.llms.md#rem-conditional-marginal-noise), given three values of the [input](#def-input). Moving each outcome curve left by its [conditional mean](conditional-expectation.llms.md#def-cond-expectation) lays it exactly on the noise curve, which is the same for every value of the input.

> **NOTE:**
>
> **Exercise 8 (The average squared error of pure noise)** Let $\varepsilon$ be a [random variable](random-variables.llms.md#def-random-variable) with $\mathbb{E}[\varepsilon] = 0$ and ${\operatorname{Var}\mathopen{}\left(\varepsilon\right)\mathclose{}} = \sigma^2$.
>
> Find $\mathbb{E}[\varepsilon^2]$ in terms of $\sigma^2$, and say which earlier result you used.

> **NOTE:**
>
> *Solution 8*. [The simplified expression for variance](variance-covariance.llms.md#thm-variance) says ${\operatorname{Var}\mathopen{}\left(X\right)\mathclose{}} = \mathbb{E}[X^2] - (\mathbb{E}[X])^2$ for any $X$. Taking $X = \varepsilon$ and substituting $\mathbb{E}[\varepsilon] = 0$,
>
> $$\begin{aligned}
> \mathbb{E}[\varepsilon^2]
> &= {\operatorname{Var}\mathopen{}\left(\varepsilon\right)\mathclose{}} + 0^2 \\
> &= \sigma^2
> \end{aligned}
> \tag{8}$$
>
> so for mean-zero [noise](https://morrison-lab.github.io/sds/model-validation.html#def-noise) the average squared value *is* the [variance](variance-covariance.llms.md#def-variance).
>
> The identity looks slight and does a lot of work. [Equation 8](#eq-noise-second-moment) is the step that produces the [residual variance](https://morrison-lab.github.io/sds/model-validation.html#def-irreducible-error) term in regression and statistical modeling: it converts a statement about the *spread* of the noise, which is what a model of the world gives you, into a statement about *squared error*, which is what the fitting objective measures.

> **NOTE:**
>
> **Theorem 6 (The second moment of mean-zero noise)** Let $\varepsilon$ be a [random variable](random-variables.llms.md#def-random-variable) with $\mathbb{E}[\varepsilon] = 0$ and ${\operatorname{Var}\mathopen{}\left(\varepsilon\right)\mathclose{}} = \sigma^2$. Then
>
> $$\mathbb{E}[\varepsilon^2] = \sigma^2$$

> **NOTE:**
>
> *Proof*. This is the solution to [Exercise 8](#exr-noise-second-moment), worked in [Solution 8](#sol-noise-second-moment). It rearranges [the simplified expression for variance](variance-covariance.llms.md#thm-variance), using $\mathbb{E}[\varepsilon] = 0$.

> **NOTE:**
>
> **Theorem 7 (The second moment of independent noise plus a random variable)** Let $\varepsilon$ be a [random variable](random-variables.llms.md#def-random-variable) with ${\mathbb{E}\mathopen{}\left[\varepsilon\right]\mathclose{}} = 0$ and ${\operatorname{Var}\mathopen{}\left(\varepsilon\right)\mathclose{}} = \sigma^2$. Let $X$ be a random variable with ${\mathbb{E}\mathopen{}\left[X^2\right]\mathclose{}} < \infty$ that is [independent](independence.llms.md#def-indpt) of $\varepsilon$. Then
>
> $${\mathbb{E}\mathopen{}\left[\mathopen{}\left(\varepsilon+ X\right)\mathclose{}^2\right]\mathclose{}} = \sigma^2+ {\operatorname{Var}\mathopen{}\left(X\right)\mathclose{}} + {\mathopen{}\left({\mathbb{E}\mathopen{}\left[X\right]\mathclose{}}\right)\mathclose{}}^{2}$$

> **NOTE:**
>
> *Proof*. Expanding the square and using [linearity of expectation](expectation.llms.md#thm-linearity-expectation), first for the [expectation](expectation.llms.md#def-expectation) of a [sum](https://morrison-lab.github.io/mds/algebra-sums.html#def-summation) and then for a constant factor,
>
> $$\begin{aligned}
> {\mathbb{E}\mathopen{}\left[\mathopen{}\left(\varepsilon+ X\right)\mathclose{}^2\right]\mathclose{}}
> &= {\mathbb{E}\mathopen{}\left[\varepsilon^2 + 2 \varepsilon X+ X^2\right]\mathclose{}}
> && \text{(expand: } \mathopen{}\left(a + b\right)\mathclose{}^2 = a^2 + 2ab + b^2 \text{)} \\
> &= {\mathbb{E}\mathopen{}\left[\varepsilon^2\right]\mathclose{}} + {\mathbb{E}\mathopen{}\left[2 \varepsilon X\right]\mathclose{}} + {\mathbb{E}\mathopen{}\left[X^2\right]\mathclose{}}
> && \text{(expectation of a sum)} \\
> &= {\mathbb{E}\mathopen{}\left[\varepsilon^2\right]\mathclose{}} + 2{\mathbb{E}\mathopen{}\left[\varepsilon X\right]\mathclose{}} + {\mathbb{E}\mathopen{}\left[X^2\right]\mathclose{}}
> && \text{(constant factor 2)}
> \end{aligned}$$
>
> Each of the three terms is evaluated in turn.
>
> - ${\mathbb{E}\mathopen{}\left[\varepsilon^2\right]\mathclose{}} = \sigma^2$, by [Theorem 6](#thm-noise-second-moment).
>
> - Because $\varepsilon$ and $X$ are [independent](independence.llms.md#def-indpt), the expectation of the product is the product of the expectations:
>
>   $$\begin{aligned}
>   {\mathbb{E}\mathopen{}\left[\varepsilon X\right]\mathclose{}}
>   &= {\mathbb{E}\mathopen{}\left[\varepsilon\right]\mathclose{}}{\mathbb{E}\mathopen{}\left[X\right]\mathclose{}}
>   && \text{(independence)} \\
>   &= 0 \cdot {\mathbb{E}\mathopen{}\left[X\right]\mathclose{}}
>   && \text{(} {\mathbb{E}\mathopen{}\left[\varepsilon\right]\mathclose{}} = 0 \text{)} \\
>   &= 0
>   && \text{(zero times a number)}
>   \end{aligned}$$
>
> - ${\mathbb{E}\mathopen{}\left[X^2\right]\mathclose{}} = {\operatorname{Var}\mathopen{}\left(X\right)\mathclose{}} + {\mathopen{}\left({\mathbb{E}\mathopen{}\left[X\right]\mathclose{}}\right)\mathclose{}}^{2}$, by [the simplified expression for variance](variance-covariance.llms.md#thm-variance).
>
> Substituting the three terms gives
>
> $$\begin{aligned}
> {\mathbb{E}\mathopen{}\left[\mathopen{}\left(\varepsilon+ X\right)\mathclose{}^2\right]\mathclose{}}
> &= \sigma^2+ 2 \cdot 0 + \mathopen{}\left({\operatorname{Var}\mathopen{}\left(X\right)\mathclose{}} + {\mathopen{}\left({\mathbb{E}\mathopen{}\left[X\right]\mathclose{}}\right)\mathclose{}}^{2}\right)\mathclose{}
> && \text{(the three terms above)} \\
> &= \sigma^2+ {\operatorname{Var}\mathopen{}\left(X\right)\mathclose{}} + {\mathopen{}\left({\mathbb{E}\mathopen{}\left[X\right]\mathclose{}}\right)\mathclose{}}^{2}
> && \text{(drop } 2 \cdot 0 \text{)}
> \end{aligned}$$

> **NOTE:**
>
> *Remark 9* (Link to the bias, variance, and noise decomposition). Let $\varepsilon$ be the [noise](https://morrison-lab.github.io/sds/model-validation.html#def-noise) in a new [outcome](#def-outcome), and let $X$ be the difference between the true mean and a [prediction](#def-prediction) of that outcome, where the prediction is [independent](independence.llms.md#def-indpt) of $\varepsilon$. Then [Theorem 7](#thm-second-moment-noise-sum) gives the [expected](expectation.llms.md#def-expectation) squared [prediction error](#def-prediction-error) as the [residual variance](https://morrison-lab.github.io/sds/model-validation.html#def-irreducible-error) plus the [variance](variance-covariance.llms.md#def-variance) of the prediction plus the squared [bias](https://morrison-lab.github.io/sds/model-validation.html#def-prediction-bias) of the prediction. The [bias, variance, and noise decomposition](https://morrison-lab.github.io/sds/model-validation.html#thm-epe-decomposition) states this [identity](https://morrison-lab.github.io/mds/algebra-basics.html#def-identity) in full, with the training data that the prediction depends on.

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
- [Definition 14 (Additive noise decomposition)](#def-additive-noise-decomposition)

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

\[6\]

Wikipedia contributors, “Additive noise — Wikipedia, the free encyclopedia.” 2026. Available: <https://en.wikipedia.org/wiki/Additive_noise>

\[7\]

Wiktionary contributors, “Decomposition — Wiktionary, the free dictionary.” 2026. Available: <https://en.wiktionary.org/wiki/decomposition>

Back to top
