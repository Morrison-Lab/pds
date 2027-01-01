# Zero-one loss

Code

- [Show All Code](javascript:void(0))

- [Hide All Code](javascript:void(0))

- 

  ------------------------------------------------------------------------

- [View Source](javascript:void(0))

Published

Last modified: 2027-01-01 12:54:16 (PST)

[Squared error loss](loss-risk.llms.md#def-squared-error-loss) and [absolute error loss](loss-risk.llms.md#def-absolute-error-loss) charge more for a [prediction](loss-risk.llms.md#def-prediction) that is further from the true value. When the values are categories, such as species or numbers of cylinders, a prediction is either right or wrong.

# 1 The cost of being wrong

> **NOTE:**
>
> **Exercise 1 (The loss from a wrong count)** You pack spark plugs for a car after [predicting](loss-risk.llms.md#def-prediction) its number of cylinders. If the [prediction](loss-risk.llms.md#def-prediction) is wrong, you have packed the wrong number of plugs, whichever wrong number you predicted.
>
> What [loss function](loss-risk.llms.md#def-loss-function) gives the same positive value to every wrong prediction and 0 to a correct one?

> **NOTE:**
>
> *Solution 1*. Let $y$ [denote](https://morrison-lab.github.io/mcs/chapters/expressions-algorithms.html#def-denotes) the car’s number of cylinders, and let $\hat{y}$ denote the [prediction](loss-risk.llms.md#def-prediction). Give each wrong [prediction](loss-risk.llms.md#def-prediction) a loss of 1. The loss is then 1 when $y\neq \hat{y}$, and 0 when $y= \hat{y}$. The [indicator](https://morrison-lab.github.io/mds/indicator-functions.html#def-predicate-indicator) ${\mathbb{1}\mathopen{}\left(y\neq \hat{y}\right)\mathclose{}}$ takes exactly these two values.

> **NOTE:**
>
> **Definition 1 (Zero-one loss)** The **zero-one loss** is the [loss function](loss-risk.llms.md#def-loss-function) that is 1 for a wrong [prediction](loss-risk.llms.md#def-prediction) $\hat{y}$ of the true value $y$ and 0 for a correct one [\[1\]](#ref-wikipedia_loss_function). It is the [indicator](https://morrison-lab.github.io/mds/indicator-functions.html#def-predicate-indicator) that the two values differ:
>
> $${L\mathopen{}\left(y, \hat{y}\right)\mathclose{}} \stackrel{\text{def}}{=}{\mathbb{1}\mathopen{}\left(y\neq \hat{y}\right)\mathclose{}} \tag{1}$$

> **NOTE:**
>
> **Example 1 (Zero-one loss for two wrong predictions)** Suppose a car has $y= 4$ cylinders. The [prediction](loss-risk.llms.md#def-prediction) $\hat{y}= 6$ is wrong, and its [zero-one loss](#def-zero-one-loss) is
>
> $${\mathbb{1}\mathopen{}\left(4 \neq 6\right)\mathclose{}} = 1. \tag{2}$$
>
> The prediction $\hat{y}= 8$ is further from the true value, but its zero-one loss is also 1. Under [squared error loss](loss-risk.llms.md#def-squared-error-loss) the two predictions have losses 4 and 16. [Figure 1](#fig-zero-one-vs-squared-error) draws both losses for the predictions from 2 to 8.
>
> Show code
>
> ``` downlit
> cylinders <- 4
> cylinder_loss <- tibble::tibble(prediction = 2:8) |>
>   dplyr::mutate(
>     "zero-one loss" = as.numeric(prediction != cylinders),
>     "squared error loss" = (prediction - cylinders)^2
>   ) |>
>   tidyr::pivot_longer(
>     -prediction,
>     names_to = "loss_function",
>     values_to = "loss"
>   ) |>
>   dplyr::rename("predicted number of cylinders" = prediction)
>
> cylinder_loss |>
>   ggplot2::ggplot() +
>   ggplot2::aes(
>     x = `predicted number of cylinders`,
>     y = loss
>   ) +
>   ggplot2::geom_point(color = "#1f77b4", size = 2.5) +
>   ggplot2::facet_wrap(~loss_function, scales = "free_y") +
>   ggplot2::theme_minimal()
> ```
>
> > **NOTE:**
> >
> > [![Two panels of points against the prediction, from 2 to 8. Zero-one loss is 0 at 4 and 1 at every other prediction. Squared error loss is 0 at 4, 4 at 6, and rises to 16 at 8.](zero-one-loss_files/figure-html/fig-zero-one-vs-squared-error-1.png)](zero-one-loss_files/figure-html/fig-zero-one-vs-squared-error-1.png "Figure 1: Zero-one loss and squared error loss of the predictions from 2 to 8, for a car with 4 cylinders. The vertical axes differ.")
> >
> > Figure 1: Zero-one loss and squared error loss of the predictions from 2 to 8, for a car with 4 cylinders. The vertical axes differ.

# 2 The probability of being wrong

> **NOTE:**
>
> **Exercise 2 (The risk under zero-one loss)** A [random variable](random-variables.llms.md#def-random-variable) $Y$ has a [prediction](loss-risk.llms.md#def-prediction) $\hat{y}$.
>
> Find the [risk](loss-risk.llms.md#def-risk) of the prediction under [zero-one loss](#def-zero-one-loss), as a [probability](probability-basics.llms.md#def-probability).

> **NOTE:**
>
> *Solution 2*. The [zero-one loss](#def-zero-one-loss) ${\mathbb{1}\mathopen{}\left(Y\neq \hat{y}\right)\mathclose{}}$ is a [random variable](random-variables.llms.md#def-random-variable) whose only possible values are 1 and 0. It is 1 when the [prediction](loss-risk.llms.md#def-prediction) is wrong, which has [probability](probability-basics.llms.md#def-probability) ${\Pr\mathopen{}\left(Y\neq \hat{y}\right)\mathclose{}}$. [Corollary: The expectation of a discrete random variable is a sum](expectation.llms.md#cor-expectation-discrete) writes its [expectation](expectation.llms.md#def-expectation) as the [sum](https://morrison-lab.github.io/mds/algebra-sums.html#def-summation) of the two values, each multiplied by its probability:
>
> $$\begin{aligned}
> {\mathbb{E}\mathopen{}\left[{\mathbb{1}\mathopen{}\left(Y\neq \hat{y}\right)\mathclose{}}\right]\mathclose{}}
> &= 1 \cdot{\Pr\mathopen{}\left(Y\neq \hat{y}\right)\mathclose{}} \\
> &\quad + 0 \cdot{\Pr\mathopen{}\left(Y= \hat{y}\right)\mathclose{}} \\
> &= {\Pr\mathopen{}\left(Y\neq \hat{y}\right)\mathclose{}}.
> \end{aligned}
> \tag{3}$$

> **NOTE:**
>
> **Theorem 1 (Risk under zero-one loss is the probability of a wrong prediction)** Let $Y$ be a [random variable](random-variables.llms.md#def-random-variable) with a [prediction](loss-risk.llms.md#def-prediction) $\hat{y}$. The [risk](loss-risk.llms.md#def-risk) of $\hat{y}$ under [zero-one loss](#def-zero-one-loss) equals the [probability](probability-basics.llms.md#def-probability) ${\Pr\mathopen{}\left(Y\neq \hat{y}\right)\mathclose{}}$ that the prediction is wrong:
>
> $${\mathbb{E}\mathopen{}\left[{\mathbb{1}\mathopen{}\left(Y\neq \hat{y}\right)\mathclose{}}\right]\mathclose{}} = {\Pr\mathopen{}\left(Y\neq \hat{y}\right)\mathclose{}} \tag{4}$$

> **NOTE:**
>
> *Proof*. [Equation 3](#eq-zero-one-risk-derivation) in [Solution 2](#sol-zero-one-risk) derives the equation.

> **NOTE:**
>
> **Example 2 (Predicting the number of cylinders)** Pick one of the 392 cars in the Auto data of [Example: The expected fuel economy of a randomly chosen car is the average over all the cars](expectation.llms.md#exm-population-mean-auto) [at random](probability-basics.llms.md#def-random-choice), and let $Y$ [denote](https://morrison-lab.github.io/mcs/chapters/expressions-algorithms.html#def-denotes) its number of cylinders. [Predict](loss-risk.llms.md#def-prediction) $Y$ with a constant $\hat{y}$. By [Theorem 1](#thm-zero-one-risk), the [risk](loss-risk.llms.md#def-risk) of $\hat{y}$ under [zero-one loss](#def-zero-one-loss) is ${\Pr\mathopen{}\left(Y\neq \hat{y}\right)\mathclose{}}$, the [proportion](https://morrison-lab.github.io/mds/algebra-sums.html#def-proportion) of the cars that do not have $\hat{y}$ cylinders.
>
> Show code
>
> ``` downlit
> auto <- readr::read_csv("data/auto.csv", show_col_types = FALSE)
> cylinder_risk <- auto |>
>   dplyr::count(cylinders, name = "cars") |>
>   dplyr::mutate(risk = 1 - cars / sum(cars))
> cylinder_risk
> ```
>
> [Figure 2](#fig-zero-one-risk-auto) draws the risk of each constant. The [prediction](loss-risk.llms.md#def-prediction) $\hat{y}= 4$ has the smallest risk, 0.49, because four is the most common number of cylinders. So under zero-one loss the best constant is the [mode](random-variables.llms.md#def-mode) of $Y$, while under [squared error loss](loss-risk.llms.md#def-squared-error-loss) it is the [mean](expectation.llms.md#def-expectation).
>
> Show code
>
> ``` downlit
> cylinder_risk |>
>   dplyr::mutate("predicted number of cylinders" = factor(cylinders)) |>
>   dplyr::rename("risk under zero-one loss" = risk) |>
>   ggplot2::ggplot() +
>   ggplot2::aes(
>     x = `predicted number of cylinders`,
>     y = `risk under zero-one loss`
>   ) +
>   ggplot2::geom_col(fill = "#1f77b4") +
>   ggplot2::theme_minimal()
> ```
>
> > **NOTE:**
> >
> > [![Bar chart of risk against the predicted number of cylinders. The bars for 3 and 5 reach almost to 1, the bars for 6 and 8 reach about three quarters, and the bar for 4 is the lowest, at about one half.](zero-one-loss_files/figure-html/fig-zero-one-risk-auto-1.png)](zero-one-loss_files/figure-html/fig-zero-one-risk-auto-1.png "Figure 2: The risk under zero-one loss of predicting the same number of cylinders for every car, for a car picked at random from the Auto data.")
> >
> > Figure 2: The risk under zero-one loss of predicting the same number of cylinders for every car, for a car picked at random from the Auto data.

# Definitions on this page

- [Definition 1 (Zero-one loss)](#def-zero-one-loss)

# References

\[1\]

Wikipedia contributors, “Loss function — Wikipedia, the free encyclopedia.” 2026. Available: <https://en.wikipedia.org/wiki/Loss_function>

Back to top
