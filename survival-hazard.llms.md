# Survival and hazard functions

Code

- [Show All Code](javascript:void(0))

- [Hide All Code](javascript:void(0))

- 

  ------------------------------------------------------------------------

- [View Source](javascript:void(0))

Published

Last modified: 2026-12-31 08:31:06 (PST)

# 1 Survival functions

> **NOTE:**
>
> **Definition 1 (Survival function (survivor function))** The **survival function** (or **survivor function**) of a random variable $T$, denoted $\mathbb{S}(t)$, is the probability that $T$ exceeds $t$ [\[1\]](#ref-wikipedia_survival_function):
>
> $$\mathbb{S}(t) \stackrel{\text{def}}{=}\Pr(T > t)$$

> **NOTE:**
>
> *Remark*. The name comes from time-to-event analysis: if $T$ is the time at which a participant dies, then $\mathbb{S}(t)$ is the probability that the participant is still alive at time $t$. The definition itself applies to any random variable.

> **NOTE:**
>
> **Theorem 1 (The survival function is one minus the CDF)**
>
> Let $T$ be a [random variable](random-variables.llms.md#def-random-variable), and let $t$ be a [real number](https://morrison-lab.github.io/mcs/chapters/sets.html#def-real-numbers). The [survival function](#def-surv-fn) of $T$ is one minus its [CDF](cumulative-distributions.llms.md#def-cdf) $\mathbb{F}$:
>
> $$\mathbb{S}(t) = 1 - {\mathbb{F}\mathopen{}\left(t\right)\mathclose{}} \tag{1}$$
>
> If $T$ is a [continuous random variable](random-variables.llms.md#def-continuous-rv) with [density](random-variables.llms.md#def-pdf) $\mathbb{f}$, then the survival function is also the [integral](https://morrison-lab.github.io/mds/measures-integrals.html#def-integral) of the density above $t$:
>
> $$\mathbb{S}(t) = \int_{u=t}^{\infty} \mathbb{f}(u)\,du \tag{2}$$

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
> &= 1 - {\mathbb{F}\mathopen{}\left(t\right)\mathclose{}}
> && \text{(definition of the CDF)}
> \end{aligned}
> \tag{3}$$
>
> For [continuous](random-variables.llms.md#def-continuous-rv) $T$, [the density integrates to 1 over the real line](cumulative-distributions.llms.md#thm-density-sums-to-one), and [the CDF is the integral of the density up to](cumulative-distributions.llms.md#thm-density-vs-CDF) $t$, so:
>
> $$\begin{aligned}
> 1 - {\mathbb{F}\mathopen{}\left(t\right)\mathclose{}}
> &= \int_{u=-\infty}^{\infty} \mathbb{f}(u)\,du - \int_{u=-\infty}^{t} \mathbb{f}(u)\,du
> && \text{(total integral is 1; } \mathbb{F}\text{ is the integral of } \mathbb{f}\text{)} \\
> &= \int_{u=t}^{\infty} \mathbb{f}(u)\,du
> && \text{(split the first integral at } t \text{ and cancel)}
> \end{aligned}
> \tag{4}$$

> **NOTE:**
>
> **Example 1 (Survival function of an exponential distribution)**
>
> Let $T$ have the [exponential distribution with rate](random-variables.llms.md#def-exponential) ${\lambda}> 0$, so $T$ has [density](random-variables.llms.md#def-pdf) $\mathbb{f}(t) = {\lambda}\text{e}^{-{\lambda}t}$ for $t \ge 0$. For $t \ge 0$, [the survival function is the integral of the density above](#thm-survival-expressions-1) $t$:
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
> \end{aligned}
> \tag{5}$$
>
> For $t < 0$,
>
> $$\begin{aligned}
> \mathbb{S}(t) &= \Pr(T > t) \\
> &= 1,
> \end{aligned}$$
>
> since $T \ge 0$. With ${\lambda}= 0.5$, for example, $\mathbb{S}(2) = \text{e}^{-1} \approx 0.368$. [Figure 1](#fig-exp-survfn) draws this survival function.
>
> > **NOTE:**
> >
> > Show code
> >
> > ``` downlit
> > rate <- 0.5
> > exp_time <- seq(-2, 6, by = 0.02)
> > exp_cumhaz <- rate * pmax(exp_time, 0)
> > exp_surv <- exp(-exp_cumhaz)
> > exp_surv_data <- tibble::tibble(
> >   `Time (t)` = exp_time,
> >   `Survival function` = exp_surv
> > )
> > marked_time <- dplyr::filter(
> >   exp_surv_data,
> >   dplyr::near(`Time (t)`, 2)
> > )
> > exp_surv_data |>
> >   ggplot2::ggplot() +
> >   ggplot2::aes(
> >     x = `Time (t)`,
> >     y = `Survival function`
> >   ) +
> >   ggplot2::geom_line() +
> >   ggplot2::geom_point(
> >     data = marked_time,
> >     size = 3
> >   ) +
> >   ggplot2::expand_limits(y = 0) +
> >   ggplot2::theme_bw()
> > ```
> >
> > [![Line graph of the survival function against time from -2 to 6. The line is flat at 1 until time 0, then falls in a curve, through 0.37 at time 2, to 0.05 at time 6.](survival-hazard_files/figure-html/unnamed-chunk-2-1.png)](survival-hazard_files/figure-html/unnamed-chunk-2-1.png "Figure 1: Survival function of an exponential distribution with {\lambda}= 0.5. The dot marks \mathbb{S}(2) = \text{e}^{-1}.")
> >
> > Figure 1: [Survival function](#def-surv-fn) of an [exponential distribution](random-variables.llms.md#def-exponential) with ${\lambda}= 0.5$. The dot marks $\mathbb{S}(2) = \text{e}^{-1}$.

> **NOTE:**
>
> **Example 2 (Living past age 80 in the United States)** The [life tables of the National Center for Health Statistics](https://www.cdc.gov/nchs/products/life_tables.htm) follow an imaginary group of 100,000 newborns, who die at each age as often as people in the country did that year. The table for 2022 lists how many of them are alive at each birthday [\[2\]](#ref-arias2025lifetables). This site has a copy of those counts at [`data/life-table-2022.csv`](data/life-table-2022.csv).
>
> Let $T$ be the age at death of a newborn from this group, picked [at random](probability-basics.llms.md#def-random-choice). Suppose that nobody dies exactly on a birthday. At a whole age $t$, the [survival function](#def-surv-fn) of $T$ is the [proportion](https://morrison-lab.github.io/mds/algebra-sums.html#def-proportion) of the group that is still alive:
>
> $$\mathbb{S}(t) = \frac{\text{number alive at age } t}{100{,}000}.
> \tag{6}$$
>
> ## Python
>
> Show code
>
> ``` python
> import pandas as pd
>
> life_table = pd.read_csv("data/life-table-2022.csv")
> survival = life_table.set_index("age")["survivors"] / 100_000
> print(survival.loc[[65, 80, 90]].round(3).to_string())
> #> age
> #> 65    0.817
> #> 80    0.550
> #> 90    0.224
>
> past_80_given_65 = survival[80] / survival[65]
> print(f"past 80, given past 65: {past_80_given_65:.3f}")
> #> past 80, given past 65: 0.673
> ```
>
> ## R
>
> Show code
>
> ``` downlit
> life_table <- readr::read_csv(
>   "data/life-table-2022.csv",
>   show_col_types = FALSE
> )
> survival <- dplyr::mutate(life_table, alive = survivors / 100000)
> dplyr::filter(survival, age %in% c(65, 80, 90))
> ```
>
> Show code
>
> ``` downlit
>
> alive <- purrr::set_names(survival$alive, survival$age)
> past_eighty_given <- alive[["80"]] / alive[["65"]]
> round(past_eighty_given, 3)
> #> [1] 0.673
> ```
>
> - **From birth.** About 55% of the group live past age 80.
> - **From age 65.** The chance is higher for someone who has already reached 65, since the people who died earlier no longer count:
>
> $$\begin{aligned}
> &{{\Pr\mathopen{}\left(T > 80 \mid T > 65\right)\mathclose{}}} \\
> &= \frac{\Pr(T > 80, T > 65)}{\Pr(T > 65)}
> && \text{(definition)} \\
> &= \frac{\Pr(T > 80)}{\Pr(T > 65)}
> && \text{(80 exceeds 65)} \\
> &= \frac{\mathbb{S}(80)}{\mathbb{S}(65)}
> && \text{(survival)}
> \end{aligned}
> \tag{7}$$
>
> So about 67% of those who live past 65 also live past 80.
>
> [Figure 2](#fig-surv-life-table) shows the whole function. It falls slowly until about age 60 and then steeply. More than half of the group is alive at age 81, and less than half at age 82.
>
> > **NOTE:**
> >
> > Show code
> >
> > ``` python
> > import matplotlib.pyplot as plt
> >
> > marked_ages = [65, 80]
> > fig, axes = plt.subplots(figsize=(7, 4), layout="constrained")
> > curve = axes.plot(survival.index, survival, color="black")
> > marked = survival[marked_ages]
> > dots = axes.plot(marked, "o", color="firebrick")
> > x_label = axes.set_xlabel("Age, t (years)")
> > y_label = axes.set_ylabel("Proportion alive, S(t)")
> > limits = axes.axis([0, 100, 0, 1.02])
> > plt.show()
> > ```
> >
> > Show code
> >
> > ``` downlit
> > marked <- dplyr::filter(survival, age %in% c(65, 80))
> > age_limits <- c(0, 100)
> > alive_limits <- c(0, 1.02)
> > age_label <- "Age, t (years)"
> > alive_label <- "Proportion alive, S(t)"
> > survival |>
> >   ggplot2::ggplot() +
> >   ggplot2::aes(
> >     x = age,
> >     y = alive
> >   ) +
> >   ggplot2::geom_line() +
> >   ggplot2::geom_point(
> >     data = marked,
> >     color = "firebrick",
> >     size = 2.5
> >   ) +
> >   ggplot2::coord_cartesian(
> >     xlim = age_limits,
> >     ylim = alive_limits,
> >     expand = FALSE
> >   ) +
> >   ggplot2::xlab(age_label) +
> >   ggplot2::ylab(alive_label) +
> >   ggplot2::theme_bw()
> > ```
> >
> > ## Python
> >
> > [![A curve of the proportion still alive against age, from 0 to 100 years. The curve starts at 1, stays above 0.85 until age 60, and then falls steeply to almost 0 at age 100. Dots mark about 0.82 at age 65 and 0.55 at age 80.](survival-hazard_files/figure-html/unnamed-chunk-6-1.png)](survival-hazard_files/figure-html/unnamed-chunk-6-1.png "Figure 2: Survival function of the age at death, from the 2022 life table of the United States. The dots are at ages 65 and 80.")
> >
> > ## R
> >
> > [![A curve of the proportion still alive against age, from 0 to 100 years. The curve starts at 1, stays above 0.85 until age 60, and then falls steeply to almost 0 at age 100. Dots mark about 0.82 at age 65 and 0.55 at age 80.](survival-hazard_files/figure-html/unnamed-chunk-7-3.png)](survival-hazard_files/figure-html/unnamed-chunk-7-3.png "Figure 2: Survival function of the age at death, from the 2022 life table of the United States. The dots are at ages 65 and 80.")
> >
> > Figure 2: [Survival function](#def-surv-fn) of the age at death, from the 2022 life table of the United States. The dots are at ages 65 and 80.

# 2 Hazard functions

> **NOTE:**
>
> **Definition 2 (Hazard function (hazard rate, hazard rate function))** The **hazard function** (also called the **hazard rate** or **hazard rate function**) of a continuous random variable $T$ at a value $t$ with $\Pr(T \ge t) > 0$, typically denoted ${\mathbb{h}}(t)$ or $\lambda(t)$, is the limit of the [conditional probability](probability-basics.llms.md#def-conditional-prob) that $T$ falls in an interval starting at $t$, given $T \ge t$, divided by the width of that interval, as that width shrinks to 0 [\[3\]](#ref-wikipedia_failure_rate):
>
> $${\mathbb{h}}(t) \stackrel{\text{def}}{=}\lim_{\Delta\downarrow 0} \frac{\Pr(t \le T < t + \Delta\mid T \ge t)}{\Delta}$$

> **NOTE:**
>
> *Remark*. Sources differ on the symbol: $\mathbb{h}(t)$ appears in Dobson and Barnett [\[4\]](#ref-dobson4e), Vittinghoff et al. [\[5\]](#ref-vittinghoff2e), Klein and Moeschberger [\[6\]](#ref-klein2003survival), and Kleinbaum and Klein [\[7\]](#ref-kleinbaum2012survival), while $\lambda(t)$ appears in Rothman et al. [\[8\]](#ref-me4) and Kalbfleisch and Prentice [\[9\]](#ref-kalbfleisch2011statistical).
>
> If $T$ is the time at which an event occurs, then ${\mathbb{h}}(t)$ is a rate, not a probability: for a small interval width $\Delta> 0$, ${\mathbb{h}}(t) \cdot\Delta$ is approximately the probability that the event occurs in $[t, t + \Delta)$, given that it has not occurred before $t$. Many sources write the hazard as ${\mathbb{h}}(t) = \mathbb{p}(T = t \mid T \ge t)$, reading it as the density of $T$ at $t$, conditional on the event $T \ge t$; that notation abbreviates the limit in [Definition 2](#def-hazard). For a discrete $T$, the analogous quantity is the [discrete-time hazard](#def-discrete-hazard).
>
> The name “hazard” carries a connotation that the event is undesirable — death, relapse, equipment failure, and so on. When the event in question is neutral or desirable (recovery, conception, graduation, response to treatment), the same quantity ${\mathbb{h}}(t)$ is often called the **event incidence rate** instead. This terminology parallels the convention that conditional probabilities of undesirable events are called **risks**, while the same conditional probabilities for neutral or desirable events are simply called **probabilities**. The math is identical; only the name changes with the valence of the event.

> **NOTE:**
>
> **Example 3 (A hazard greater than 1)** A hazard can exceed 1, just as a density can ([Example: Normal densities at their centers](random-variables.llms.md#exm-normal)). Let $T$ be [exponential](random-variables.llms.md#def-exponential) with rate ${\lambda}= 2$, so $\mathbb{S}(t) = \text{e}^{-2t}$ for $t \ge 0$ ([Example 1](#exm-exp-survfn)). Since $T$ is continuous, $\Pr(T = s) = 0$ for every $s$, so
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
> {\mathbb{h}}(t)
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
> So ${\mathbb{h}}(t) = 2 > 1$ at every $t \ge 0$: a hazard is a rate, not a probability.

> **NOTE:**
>
> **Definition 3 (Discrete-time hazard)** The **discrete-time hazard** of a [discrete](random-variables.llms.md#def-discrete-rv) random variable $T$ at a value $t$ with $\Pr(T \ge t) > 0$ is the [conditional probability](probability-basics.llms.md#def-conditional-prob) that $T$ equals $t$, given $T \ge t$:
>
> $$\Pr(T = t \mid T \ge t)$$

> **NOTE:**
>
> **Example 4 (Rolling until the first six)** Roll a fair die repeatedly, and let $T$ be the number of the roll that first shows a six. Then $T \ge t$ exactly when the first $t - 1$ rolls are not sixes, which has probability $(5/6)^{t-1}$, and $T = t$ when, in addition, roll $t$ is a six. So, for each $t = 1, 2, \ldots$:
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
> **Corollary 1 (A discrete-time hazard lies in** ${[0, 1]}$) The [discrete-time hazard](#def-discrete-hazard) of a discrete random variable $T$ at a value $t$ with $\Pr(T \ge t) > 0$ satisfies:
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
> *Remark*. Unlike the continuous-time [hazard function](#def-hazard), which is a rate and can exceed 1 ([Example 3](#exm-hazard-exceeds-one)), the discrete-time hazard is a probability.

> **NOTE:**
>
> **Theorem 2 (A hazard is non-negative)** If ${\mathbb{h}}(t)$ is the [hazard function](#def-hazard) of a [continuous random variable](random-variables.llms.md#def-continuous-rv) $T$ at a value $t$ with $\Pr(T \ge t) > 0$, then:
>
> $${\mathbb{h}}(t) \ge 0$$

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
> A [limit](https://morrison-lab.github.io/mds/calculus-derivatives.html#def-limit) of non-negative values is non-negative, so ${\mathbb{h}}(t) \ge 0$.

> **NOTE:**
>
> *Remark 1* (The range of a hazard). A hazard can exceed $1$: [Example 3](#exm-hazard-exceeds-one) has ${\mathbb{h}}(t) = 2$. Together with [Theorem 2](#thm-hazard-nonnegative), the hazards of a [continuous random variable](random-variables.llms.md#def-continuous-rv) take values in $[0, \infty)$. The [discrete-time hazard](#def-discrete-hazard) differs: it lies in $[0, 1]$ by [Corollary 1](#cor-discrete-hazard-unit-interval).

> **NOTE:**
>
> **Theorem 3 (The hazard equals the density over the survival function)**
>
> Let $T$ be a [continuous random variable](random-variables.llms.md#def-continuous-rv) with [density](random-variables.llms.md#def-pdf) $\mathbb{f}$ and [survival function](#def-surv-fn) $\mathbb{S}$. Let $t$ be a value at which $\mathbb{f}$ is [continuous](https://morrison-lab.github.io/mds/calculus-integration.html#def-continuous) and $\mathbb{S}$ is positive. The [hazard](#def-hazard) at $t$ equals the density divided by the survival function:
>
> $${\mathbb{h}}(t) = \frac{\mathbb{f}(t)}{\mathbb{S}(t)} \tag{8}$$

> **NOTE:**
>
> *Proof*. The proof uses three facts. First, for $\Delta> 0$ the event $\{t \le T < t + \Delta\}$ is a subset of the event $\{T \ge t\}$, so intersecting them leaves $\{t \le T < t + \Delta\}$ (the [subset property](probability-basics.llms.md#thm-prob-subset)). Second, $\Pr(T = t) = 0$ for a continuous $T$, so
>
> $$\begin{aligned}
> \Pr(T \ge t) &= \Pr(T > t) \\
> &= \mathbb{S}(t),
> \end{aligned}$$
>
> which is positive. Third, $\mathbb{f}$ is [continuous at](https://morrison-lab.github.io/mds/calculus-integration.html#def-continuous) $t$, so [the density there is a limit of interval probabilities](cumulative-distributions.llms.md#thm-density-limit):
>
> $$\mathbb{f}(t) = \lim_{\Delta\downarrow 0} \frac{\Pr(t \le T < t + \Delta)}{\Delta} \tag{9}$$
>
> Then:
>
> $$\begin{aligned}
> {\mathbb{h}}(t)
> &\stackrel{\text{def}}{=}\lim_{\Delta\downarrow 0} \frac{\Pr(t \le T < t + \Delta\mid T \ge t)}{\Delta}
> && \text{(definition of the hazard)} \\
> &= \lim_{\Delta\downarrow 0} \frac{1}{\Delta} \cdot\frac{\Pr(\{t \le T < t + \Delta\} \cap \{T \ge t\})}{\Pr(T \ge t)}
> && \text{(conditional probability)} \\
> &= \lim_{\Delta\downarrow 0} \frac{1}{\Delta} \cdot\frac{\Pr(t \le T < t + \Delta)}{\Pr(T \ge t)}
> && \text{(subset property)} \\
> &= \frac{1}{\Pr(T \ge t)} \cdot\lim_{\Delta\downarrow 0} \frac{\Pr(t \le T < t + \Delta)}{\Delta}
> && \text{(constant factor)} \\
> &= \frac{\mathbb{f}(t)}{\Pr(T \ge t)}
> && \text{(}\href{#eq-prf-hazard-density-limit}{\text{Equation~9}}\text{)} \\
> &= \frac{\mathbb{f}(t)}{\mathbb{S}(t)}
> && \text{(} \Pr(T \ge t) = \mathbb{S}(t) \text{)}
> \end{aligned}
> \tag{10}$$

> **NOTE:**
>
> **Example 5 (Hazard function of an exponential distribution)**
>
> Let $T$ have the [exponential distribution with rate](random-variables.llms.md#def-exponential) ${\lambda}> 0$, as in [Example 1](#exm-exp-survfn). Its [density function](random-variables.llms.md#def-pdf) $\mathbb{f}$ is [continuous at](https://morrison-lab.github.io/mds/calculus-integration.html#def-continuous) every $t > 0$, so there:
>
> $$\begin{aligned}
> {\mathbb{h}}(t)
> &= \frac{\mathbb{f}(t)}{\mathbb{S}(t)}
> && \text{(hazard equals density over survival)} \\
> &= \frac{{\lambda}\text{e}^{-{\lambda}t}}{\text{e}^{-{\lambda}t}}
> && \text{(substitute the density and survival formulas)} \\
> &= {\lambda}
> && \text{(cancel } \text{e}^{-{\lambda}t} \text{)}
> \end{aligned}
> \tag{11}$$
>
> At $t = 0$, where $\mathbb{f}$ jumps from $0$ to ${\lambda}$, [Definition 2](#def-hazard) gives the same value directly: $\Pr(0 \le T < \Delta\mid T \ge 0) / \Delta= \mathopen{}\left(1 - \text{e}^{-{\lambda}\Delta}\right)\mathclose{} / \Delta\to {\lambda}$ as $\Delta\downarrow 0$. So the exponential distribution has a constant hazard for $t \ge 0$, equal to ${\lambda}$. For $t < 0$, $\mathbb{f}(t) = 0$, so ${\mathbb{h}}(t) = 0$. [Figure 3](#fig-exp-haz) draws this hazard for ${\lambda}= 0.5$.
>
> > **NOTE:**
> >
> > Show code
> >
> > ``` downlit
> > hazard_pieces <- tibble::tribble(
> >   ~`Time (t)`, ~end, ~Hazard,
> >   -2, 0, 0,
> >   0, 6, 0.5
> > )
> > hazard_dots <- tibble::tribble(
> >   ~`Time (t)`, ~Hazard, ~fill,
> >   0, 0, "white",
> >   0, 0.5, "black"
> > )
> > hazard_pieces |>
> >   ggplot2::ggplot() +
> >   ggplot2::aes(
> >     x = `Time (t)`,
> >     y = Hazard
> >   ) +
> >   ggplot2::geom_segment(
> >     ggplot2::aes(
> >       xend = end,
> >       yend = Hazard
> >     )
> >   ) +
> >   ggplot2::geom_point(
> >     ggplot2::aes(fill = fill),
> >     data = hazard_dots,
> >     shape = 21,
> >     size = 3
> >   ) +
> >   ggplot2::scale_fill_identity() +
> >   ggplot2::theme_bw()
> > ```
> >
> > [![Graph of the hazard against time from -2 to 6. The hazard is a flat line at 0 before time 0, with an open dot at its end, and a flat line at 0.5 from time 0 on, with a filled dot at its start.](survival-hazard_files/figure-html/unnamed-chunk-8-1.png)](survival-hazard_files/figure-html/unnamed-chunk-8-1.png "Figure 3: Hazard function of an exponential distribution with {\lambda}= 0.5. The value jumps from 0 to 0.5 at time 0, where the filled dot marks the value at that time.")
> >
> > Figure 3: [Hazard function](#def-hazard) of an [exponential distribution](random-variables.llms.md#def-exponential) with ${\lambda}= 0.5$. The value jumps from $0$ to $0.5$ at time $0$, where the filled dot marks the value at that time.

# 3 Cumulative hazard functions

> **NOTE:**
>
> **Definition 4 (Cumulative hazard function)** The **cumulative hazard function** of a continuous random variable $T$, often denoted ${\mathbb{H}}(t)$ or $\Lambda(t)$, is the [integral](https://morrison-lab.github.io/mds/calculus-integration.html#def-riemann-integral) of its [hazard function](#def-hazard) up to $t$ [\[3\]](#ref-wikipedia_failure_rate), [\[10\]](#ref-wiktionary_cumulative):
>
> $${\mathbb{H}}(t) \stackrel{\text{def}}{=}\int_{u=-\infty}^{t} {\mathbb{h}}(u)\,du$$

> **NOTE:**
>
> **Example 6 (Cumulative hazard function of an exponential distribution)** Continuing [Example 5](#exm-exp-haz), the hazard is ${\mathbb{h}}(u) = {\lambda}$ for $u \ge 0$ and $0$ for $u < 0$, so for $t \ge 0$:
>
> $$\begin{aligned}
> {\mathbb{H}}(t)
> &= \int_{u=-\infty}^{0} 0\,du + \int_{u=0}^{t} {\lambda}\,du
> && \text{(split the integral at } 0 \text{)} \\
> &= 0 + {\lambda}t
> && \text{(integrate each piece)} \\
> &= {\lambda}t
> && \text{(simplify)}
> \end{aligned}$$
>
> and ${\mathbb{H}}(t) = 0$ for $t < 0$. [Figure 4](#fig-exp-cumhaz) [graphs](https://morrison-lab.github.io/mcs/chapters/functions.html#def-graph) this function for ${\lambda}= 0.5$.
>
> > **NOTE:**
> >
> > Show code
> >
> > ``` downlit
> > rate <- 0.5
> > time <- seq(-2, 6, by = 0.02)
> > cumhaz <- rate * pmax(time, 0)
> > attr(time, "label") <- "Time, t"
> > attr(cumhaz, "label") <- "Cumulative hazard, H(t)"
> > cumhaz_data <- tibble::tibble(time, cumhaz)
> > cumhaz_data |>
> >   ggplot2::ggplot() +
> >   ggplot2::aes(x = time, y = cumhaz) +
> >   ggplot2::geom_line() +
> >   ggplot2::theme_bw()
> > ```
> >
> > [![Line graph of the cumulative hazard against time from -2 to 6. The line is flat at 0 until time 0, then rises in a straight line to 3 at time 6.](survival-hazard_files/figure-html/unnamed-chunk-9-1.png)](survival-hazard_files/figure-html/unnamed-chunk-9-1.png "Figure 4: Cumulative hazard function of an exponential distribution with {\lambda}= 0.5. The function is 0 until time 0 and then increases at a constant slope of 0.5.")
> >
> > Figure 4: [Cumulative hazard function](#def-cuhaz) of an [exponential distribution](random-variables.llms.md#def-exponential) with ${\lambda}= 0.5$. The function is $0$ until time $0$ and then increases at a constant [slope](https://morrison-lab.github.io/mds/algebra-polynomials.html#def-slope) of $0.5$.

> **NOTE:**
>
> **Corollary 2 (Cumulative hazard of a non-negative random variable)** If $T$ is a continuous random variable with $T \ge 0$, such as a time to event, then ${\mathbb{h}}(u) = 0$ for every $u < 0$, and for every $t \ge 0$:
>
> $${\mathbb{H}}(t) = \int_{u=0}^{t} {\mathbb{h}}(u)\,du$$

> **NOTE:**
>
> *Proof*. Let $u < 0$. Every outcome has $T(\omega) \ge 0 > u$, so $\{T \ge u\} = \Omega$, which has probability $1 > 0$, and ${\mathbb{h}}(u)$ is defined. For $0 < \Delta\le -u$, the event $\{u \le T < u + \Delta\}$ is empty, because $u + \Delta\le 0$, so:
>
> $$\begin{aligned}
> {\mathbb{h}}(u)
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
> {\mathbb{H}}(t)
> &= \int_{u=-\infty}^{t} {\mathbb{h}}(u)\,du
> && \text{(definition of the cumulative hazard)} \\
> &= \int_{u=-\infty}^{0} {\mathbb{h}}(u)\,du + \int_{u=0}^{t} {\mathbb{h}}(u)\,du
> && \text{(split the integral at } 0 \text{)} \\
> &= \int_{u=-\infty}^{0} 0\,du + \int_{u=0}^{t} {\mathbb{h}}(u)\,du
> && \text{(} {\mathbb{h}}(u) = 0 \text{ for } u < 0 \text{)} \\
> &= \int_{u=0}^{t} {\mathbb{h}}(u)\,du
> && \text{(integrate)}
> \end{aligned}$$

> **NOTE:**
>
> *Remark*. The form in [Corollary 2](#cor-cuhaz-nonneg), with lower limit $0$, is the form most survival-analysis texts use.

> **NOTE:**
>
> **Corollary 3 (The survival function is the exponential of minus the cumulative hazard)**
>
> Let $T$ be a [continuous random variable](random-variables.llms.md#def-continuous-rv) whose [density](random-variables.llms.md#def-pdf) $\mathbb{f}$ is [continuous at](https://morrison-lab.github.io/mds/calculus-integration.html#def-continuous) all but [finitely many](https://morrison-lab.github.io/mcs/chapters/cardinality.html#def-finite-set) values, and let $t$ be a value at which its [survival function](#def-surv-fn) $\mathbb{S}$ is positive. The [cumulative hazard](#def-cuhaz) at $t$ is minus the [logarithm](https://morrison-lab.github.io/mds/algebra-exponentials.html#def-natural-log) of the survival function:
>
> $${\mathbb{H}}(t) = -{\operatorname{log}\mathopen{}\left\{\mathbb{S}(t)\right\}\mathclose{}} \tag{12}$$
>
> The survival function at $t$ is the [exponential](https://morrison-lab.github.io/mds/algebra-exponentials.html#def-exponential-function) of minus the cumulative hazard:
>
> $$\mathbb{S}(t) = {\operatorname{exp}\mathopen{}\left\{-{\mathbb{H}}(t)\right\}\mathclose{}} \tag{13}$$

> **NOTE:**
>
> *Proof*. [Theorem 1](#thm-survival-expressions-1) gives the [survival function](#def-surv-fn) as $1 - \mathbb{F}$, where $\mathbb{F}$ is the [CDF](cumulative-distributions.llms.md#def-cdf) of $T$, and [Theorem: The derivative of the CDF is the density where the density is continuous](cumulative-distributions.llms.md#thm-cdf-derivative-is-density) gives $\mathbb{F}$ the [derivative](https://morrison-lab.github.io/mds/calculus-derivatives.html#def-derivative) $\mathbb{f}$ wherever $\mathbb{f}$ is [continuous](https://morrison-lab.github.io/mds/calculus-integration.html#def-continuous). So $\mathbb{S}$ has derivative $-\mathbb{f}$ wherever $\mathbb{f}$ is continuous. At each such $u$ with $\mathbb{S}(u) > 0$:
>
> $$\begin{aligned}
> \frac{d}{du}\mathopen{}\left(-{\operatorname{log}\mathopen{}\left\{\mathbb{S}(u)\right\}\mathclose{}}\right)\mathclose{}
> &= -\frac{1}{\mathbb{S}(u)} \cdot\frac{d}{du}\mathbb{S}(u)
> && \text{(chain rule)} \\
> &= -\frac{1}{\mathbb{S}(u)} \cdot\mathopen{}\left(-\mathbb{f}(u)\right)\mathclose{}
> && \text{(} \mathbb{S}' = -\mathbb{f}\text{)} \\
> &= \frac{\mathbb{f}(u)}{\mathbb{S}(u)}
> && \text{(simplify)} \\
> &= {\mathbb{h}}(u)
> && \text{(hazard equals density over survival)}
> \end{aligned}
> \tag{14}$$
>
> The function $-{\operatorname{log}\mathopen{}\left\{\mathbb{S}(u)\right\}\mathclose{}}$ is continuous, because $\mathbb{S}$ is continuous for a continuous $T$, and it has derivative ${\mathbb{h}}(u)$ at all but finitely many points, so it is an antiderivative of ${\mathbb{h}}$ for the fundamental theorem of calculus. As $u \to -\infty$, $\mathbb{S}(u) \to 1$, so $-{\operatorname{log}\mathopen{}\left\{\mathbb{S}(u)\right\}\mathclose{}} \to 0$. Therefore:
>
> $$\begin{aligned}
> {\mathbb{H}}(t)
> &\stackrel{\text{def}}{=}\int_{u=-\infty}^{t} {\mathbb{h}}(u)\,du
> && \text{(definition of the cumulative hazard)} \\
> &= \mathopen{}\left[-{\operatorname{log}\mathopen{}\left\{\mathbb{S}(u)\right\}\mathclose{}}\right]\mathclose{}_{u=-\infty}^{t}
> && \text{(} -\log \mathbb{S}\text{ is an antiderivative of } {\mathbb{h}}\text{)} \\
> &= -{\operatorname{log}\mathopen{}\left\{\mathbb{S}(t)\right\}\mathclose{}} - 0
> && \text{(evaluate at the bounds)} \\
> &= -{\operatorname{log}\mathopen{}\left\{\mathbb{S}(t)\right\}\mathclose{}}
> && \text{(simplify)}
> \end{aligned}
> \tag{15}$$
>
> Exponentiating both sides of $-{\mathbb{H}}(t) = {\operatorname{log}\mathopen{}\left\{\mathbb{S}(t)\right\}\mathclose{}}$ gives [Equation 13](#eq-surv-int-haz).

> **NOTE:**
>
> **Example 7 (Recovering the exponential survival function from its cumulative hazard)** Continuing [Example 6](#exm-exp-cumhaz), for $t \ge 0$:
>
> $$\begin{aligned}
> \mathbb{S}(t)
> &= {\operatorname{exp}\mathopen{}\left\{-{\mathbb{H}}(t)\right\}\mathclose{}}
> && \text{(survival function from the cumulative hazard)} \\
> &= {\operatorname{exp}\mathopen{}\left\{-{\lambda}t\right\}\mathclose{}}
> && \text{(substitute } {\mathbb{H}}(t) = {\lambda}t \text{)}
> \end{aligned}$$
>
> which matches the survival function computed directly in [Example 1](#exm-exp-survfn).

# 4 Conversions between the functions

> **NOTE:**
>
> | Name | Symbols | Definition |
> |:---|----|----|
> | [Probability density function (PDF)](random-variables.llms.md#def-pdf) | $\mathbb{f}(t), \mathbb{p}(t)$ | $\mathbb{f}\ge 0$ with $\int_a^b \mathbb{f}(u)\,du = {\Pr\mathopen{}\left(T \in \mathopen{}\left[a, b\right]\mathclose{}\right)\mathclose{}}$ |
> | [Cumulative distribution function (CDF)](cumulative-distributions.llms.md#def-cdf) | ${\mathbb{F}\mathopen{}\left(t\right)\mathclose{}}$ | $\Pr(T\leq t)$ |
> | [Survival function](#def-surv-fn) | $\mathbb{S}(t), \bar{\mathbb{F}}(t)$ | $\Pr(T > t)$ |
> | [Hazard function](#def-hazard) | ${\mathbb{h}}(t), \lambda(t)$ | $\lim_{\Delta\downarrow 0} {{\Pr\mathopen{}\left(t \le T < t + \Delta \mid T \ge t\right)\mathclose{}}} / \Delta$ |
> | [Cumulative hazard function](#def-cuhaz) | ${\mathbb{H}}(t), \Lambda(t)$ | $\int_{u=-\infty}^t {\mathbb{h}}(u)\,du$ |
> | Log-hazard function | $\eta(t)$ | ${\operatorname{log}\mathopen{}\left\{{\mathbb{h}}(t)\right\}\mathclose{}}$ |
>
> Table 1: Probability distribution functions of a continuous random variable $T$

> **NOTE:**
>
> *Remark*. For a continuous random variable $T \ge 0$ whose density is continuous at all but finitely many points, the following results connect the functions in [Table 1](#tbl-prob-dist-fns):
>
> - [Theorem 1](#thm-survival-expressions-1)
> - [Theorem 3](#thm-hazard-dens-surv)
> - [Corollary 2](#cor-cuhaz-nonneg)
> - [Corollary 3](#cor-surv-int-haz)
>
> Each arrow in the following diagram converts one function into the next:
>
> $$\mathbb{f}(t)
> \xleftarrow[\mathbb{S}(t){\mathbb{h}}(t)]{-\mathbb{S}'(t)}
> \mathbb{S}(t)
> \xleftarrow[]{{\operatorname{exp}\mathopen{}\left\{-{\mathbb{H}}(t)\right\}\mathclose{}}}
> {\mathbb{H}}(t)
> \xleftarrow[]{\int_{u=0}^t {\mathbb{h}}(u)\,du}
> {\mathbb{h}}(t)
> \xleftarrow[]{{\operatorname{exp}\mathopen{}\left\{\eta(t)\right\}\mathclose{}}}
> \eta(t)
> \tag{16}$$
>
> $$\mathbb{f}(t)
> \xrightarrow[\int_{u=t}^\infty \mathbb{f}(u)\,du]{\mathbb{f}(t)/{\mathbb{h}}(t)}
> \mathbb{S}(t)
> \xrightarrow[-{\operatorname{log}\mathopen{}\left\{\mathbb{S}(t)\right\}\mathclose{}}]{}
> {\mathbb{H}}(t)
> \xrightarrow[{\mathbb{H}}'(t)]{}
> {\mathbb{h}}(t)
> \xrightarrow[{\operatorname{log}\mathopen{}\left\{{\mathbb{h}}(t)\right\}\mathclose{}}]{}
> \eta(t)
> \tag{17}$$

# Definitions on this page

- [Definition 1 (Survival function (survivor function))](#def-surv-fn)
- [Definition 2 (Hazard function (hazard rate, hazard rate function))](#def-hazard)
- [Definition 3 (Discrete-time hazard)](#def-discrete-hazard)
- [Definition 4 (Cumulative hazard function)](#def-cuhaz)

# References

\[1\]

Wikipedia contributors, “Survival function — Wikipedia, the free encyclopedia.” 2026. Available: <https://en.wikipedia.org/wiki/Survival_function>

\[2\]

E. Arias, J. Xu, and K. Kochanek, “United States life tables, 2022,” National Center for Health Statistics, Hyattsville, MD, National Vital Statistics Reports 74(2), 2025. doi: [10.15620/cdc/174575](https://doi.org/10.15620/cdc/174575).

\[3\]

Wikipedia contributors, “Failure rate — Wikipedia, the free encyclopedia.” 2026. Available: <https://en.wikipedia.org/wiki/Failure_rate>

\[4\]

A. J. Dobson and A. G. Barnett, *An introduction to generalized linear models*, 4th ed. CRC press, 2018. doi: [10.1201/9781315182780](https://doi.org/10.1201/9781315182780).

\[5\]

E. Vittinghoff, D. V. Glidden, S. C. Shiboski, and C. E. McCulloch, *Regression methods in biostatistics: Linear, logistic, survival, and repeated measures models*, 2nd ed. Springer, 2012. doi: [10.1007/978-1-4614-1353-0](https://doi.org/10.1007/978-1-4614-1353-0).

\[6\]

J. P. Klein and M. L. Moeschberger, *Survival analysis: Techniques for censored and truncated data*, 2nd ed. Springer, 2003. Available: <https://link.springer.com/book/10.1007/b97377>

\[7\]

D. G. Kleinbaum and M. Klein, *Survival analysis: A self-learning text*, 3rd ed. Springer, 2012. Available: <https://link.springer.com/book/10.1007/978-1-4419-6646-9>

\[8\]

K. J. Rothman, T. L. Lash, T. J. VanderWeele, and S. Haneuse, *Modern epidemiology*, Fourth edition. Philadelphia: Wolters Kluwer, 2021.

\[9\]

J. D. Kalbfleisch and R. L. Prentice, *The statistical analysis of failure time data*. John Wiley & Sons, 2011.

\[10\]

Wiktionary contributors, “Cumulative — Wiktionary, the free dictionary.” 2026. Available: <https://en.wiktionary.org/wiki/cumulative>

Back to top
