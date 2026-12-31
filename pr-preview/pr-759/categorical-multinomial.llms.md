# Categorical and multinomial distributions

Code

- [Show All Code](javascript:void(0))

- [Hide All Code](javascript:void(0))

- 

  ------------------------------------------------------------------------

- [View Source](javascript:void(0))

Published

Last modified: 2026-12-30 20:24:50 (PST)

# 1 The categorical distribution

> **NOTE:**
>
> **Definition 1 (Categorical distribution)**
>
> Let $K$ be a [positive integer](https://morrison-lab.github.io/mcs/chapters/sets.html#def-positive-integer). Let $\pi_1, \dots, \pi_K$ be numbers in $[0, 1]$ whose [sum](https://morrison-lab.github.io/mds/algebra-sums.html#def-summation) is $1$. A [discrete random variable](random-variables.llms.md#def-discrete-rv) $C$ has the **categorical [distribution](random-variables.llms.md#def-distribution)** with [probabilities](probability-basics.llms.md#def-probability) $\pi_1, \dots, \pi_K$ if:
>
> $${\Pr\mathopen{}\left(C = k\right)\mathclose{}} = \pi_k, \quad k \in {\mathopen{}\left\{1, \dots, K\right\}\mathclose{}}
> \tag{1}$$
>
> See also Murphy [\[1, Ch. 2\]](#ref-murphy2012mlpp) and Wikipedia contributors [\[2\]](#ref-wikipedia_categorical_distribution).

> **NOTE:**
>
> **Example 1 (The origin of a randomly chosen car has a categorical distribution)**
>
> The [Auto data](probability-basics.llms.md#exm-random-choice-auto) record the origin of each car [\[3\]](#ref-james2021islr2e).
>
> Show code
>
> ``` downlit
> auto <- readr::read_csv("data/auto.csv", show_col_types = FALSE)
> origin_names <- c("American", "European", "Japanese")
>
> origin_shares <-
>   auto |>
>   dplyr::count(origin) |>
>   dplyr::mutate(
>     probability = n / sum(n),
>     probability_text = format(probability, digits = 3),
>     origin = factor(origin, labels = origin_names)
>   )
>
> print(origin_shares)
> #> # A tibble: 3 × 4
> #>   origin       n probability probability_text
> #>   <fct>    <int>       <dbl> <chr>           
> #> 1 American   245       0.625 0.625           
> #> 2 European    68       0.173 0.173           
> #> 3 Japanese    79       0.202 0.202
> ```
>
> [Choose one of the 392 cars at random](probability-basics.llms.md#def-random-choice), and let $C$ be $1$ if it is American, $2$ if it is European, and $3$ if it is Japanese. Then $C$ has a [categorical distribution](#def-categorical-dist), whose three [probabilities](probability-basics.llms.md#def-probability) are the shares of the cars ([Figure 1](#fig-categorical-dist)).
>
> Show code
>
> ``` downlit
> origin_label <- "Origin of the car"
> probability_label <- "Probability"
>
> origin_plot <-
>   origin_shares |>
>   ggplot2::ggplot() +
>   ggplot2::aes(
>     x = origin,
>     y = probability
>   ) +
>   ggplot2::geom_col(
>     fill = "grey75",
>     colour = "black"
>   ) +
>   ggplot2::geom_text(
>     ggplot2::aes(label = probability_text),
>     vjust = -0.5
>   ) +
>   ggplot2::expand_limits(y = 0.7) +
>   ggplot2::labs(
>     x = origin_label,
>     y = probability_label
>   )
>
> print(origin_plot)
> ```
>
> > **NOTE:**
> >
> > [![Three bars. The bar for American cars is 0.625 high, and the bars for European and Japanese cars are about 0.173 and 0.202 high.](categorical-multinomial_files/figure-html/fig-categorical-dist-1.png)](categorical-multinomial_files/figure-html/fig-categorical-dist-1.png "Figure 1: The categorical distribution of the origin of a randomly chosen car. The number above each bar is its probability, to three decimals")
> >
> > Figure 1: The categorical distribution of the origin of a randomly chosen car. The number above each bar is its probability, to three decimals

# 2 The multinomial distribution

> **NOTE:**
>
> **Definition 2 (Multinomial distribution)**
>
> Let $n$ and $K$ be [positive integers](https://morrison-lab.github.io/mcs/chapters/sets.html#def-positive-integer). Let $\pi_1, \dots, \pi_K$ be numbers in $[0, 1]$ whose [sum](https://morrison-lab.github.io/mds/algebra-sums.html#def-summation) is $1$. [Discrete random variables](random-variables.llms.md#def-discrete-rv) $N_1, \dots, N_K$ have the **multinomial [distribution](random-variables.llms.md#def-distribution)** with $n$ trials and [probabilities](probability-basics.llms.md#def-probability) $\pi_1, \dots, \pi_K$ if, [for all](https://morrison-lab.github.io/mcs/chapters/predicates-quantifiers.html#def-universal-quantifier) $n_1, \dots, n_K \in {\mathopen{}\left\{0, 1, \dots, n\right\}\mathclose{}}$ whose sum is $n$:
>
> $${\Pr\mathopen{}\left(N_1 = n_1, \dots, N_K = n_K\right)\mathclose{}}
> = \frac{n!}{n_1! \cdots n_K!} \, \pi_1^{n_1} \cdots \pi_K^{n_K}
> \tag{2}$$
>
> Here $0^0$ is $1$.
>
> See also Blitzstein and Hwang [\[4, Ch. 7\]](#ref-blitzstein2019introduction) and Wikipedia contributors [\[5\]](#ref-wikipedia_multinomial_distribution).

> **NOTE:**
>
> **Example 2 (Four spins of a wheel with three colors)**
>
> A wheel is half red, one quarter blue, and one quarter green. Let $N_1$, $N_2$, and $N_3$ be the numbers of red, blue, and green [outcomes](probability-basics.llms.md#def-experiment-outcome) in four spins. Suppose that they have the [multinomial distribution](#def-multinomial-dist) with $4$ trials and [probabilities](probability-basics.llms.md#def-probability) $\frac{1}{2}$, $\frac{1}{4}$, and $\frac{1}{4}$. The probability of two red outcomes, one blue, and one green is:
>
> $$\begin{aligned}
> {\Pr\mathopen{}\left(N_1 = 2, N_2 = 1, N_3 = 1\right)\mathclose{}}
> &= \frac{4!}{2! \, 1! \, 1!} \mathopen{}\left(\frac{1}{2}\right)\mathclose{}^2 \mathopen{}\left(\frac{1}{4}\right)\mathclose{}^1 \mathopen{}\left(\frac{1}{4}\right)\mathclose{}^1
> && \text{(}\href{#eq-def-multinomial-dist}{\text{Equation~2}}\text{)} \\
> &= 12 \cdot\frac{1}{4} \cdot\frac{1}{4} \cdot\frac{1}{4}
> && \text{(simplify)} \\
> &= \frac{3}{16}
> && \text{(multiply)}
> \end{aligned}
> \tag{3}$$

# 3 Counting categorical variables

> **NOTE:**
>
> **Exercise 1 (Finding the distribution of the counts)**
>
> Let $C_1, \dots, C_n$ be [IID](independence.llms.md#def-iid) [random variables](random-variables.llms.md#def-random-variable) that have the [categorical distribution](#def-categorical-dist) with [probabilities](probability-basics.llms.md#def-probability) $\pi_1, \dots, \pi_K$. For each $k \in {\mathopen{}\left\{1, \dots, K\right\}\mathclose{}}$, let $N_k$ be the number of the variables $C_1, \dots, C_n$ that equal $k$. Let $n_1, \dots, n_K \in {\mathopen{}\left\{0, 1, \dots, n\right\}\mathclose{}}$ have [sum](https://morrison-lab.github.io/mds/algebra-sums.html#def-summation) $n$.
>
> Find ${\Pr\mathopen{}\left(N_1 = n_1, \dots, N_K = n_K\right)\mathclose{}}$.

> **NOTE:**
>
> *Solution 1*.
>
> Take one [sequence](https://morrison-lab.github.io/mcs/chapters/functions.html#def-finite-sequence) $c_1, \dots, c_n$ in which each $k$ appears exactly $n_k$ times. Its [probability](probability-basics.llms.md#def-probability) is:
>
> $$\begin{aligned}
> {\Pr\mathopen{}\left(C_1 = c_1, \dots, C_n = c_n\right)\mathclose{}}
> &= \prod_{i=1}^n{{\Pr\mathopen{}\left(C_i = c_i\right)\mathclose{}}}
> && \text{(independence)} \\
> &= \prod_{i=1}^n{\pi_{c_i}}
> && \text{(}\href{#eq-def-categorical-dist}{\text{Equation~1}}\text{)} \\
> &= \pi_1^{n_1} \cdots \pi_K^{n_K}
> && \text{(each } \pi_k \text{ appears } n_k \text{ times)}
> \end{aligned}
> \tag{4}$$
>
> Next, count the sequences of this kind. The $n$ positions of one sequence can be put in $n!$ [orders](https://morrison-lab.github.io/mcs/chapters/counting.html#thm-permutations-count). Swapping positions that hold the same value does not change the sequence, so each different sequence appears $n_1! \cdots n_K!$ times among the $n!$ orders. The number of different sequences is therefore:
>
> $$\frac{n!}{n_1! \cdots n_K!}
> \tag{5}$$
>
> The counts are $n_1, \dots, n_K$ [exactly when](https://morrison-lab.github.io/mcs/chapters/propositional-logic.html#def-iff) $C_1, \dots, C_n$ is one of these sequences. Two different sequences cannot both [occur](probability-basics.llms.md#def-occurs), so their [events](probability-basics.llms.md#def-event) are [mutually exclusive](probability-basics.llms.md#def-mutually-exclusive), and [Corollary: Probability measures are finitely additive](probability-basics.llms.md#cor-probability-finitely-additive) says that their probabilities add. In the [sums](https://morrison-lab.github.io/mds/algebra-sums.html#def-summation) below, $(c_1, \dots, c_n)$ runs over these sequences:
>
> $$\begin{aligned}
> &{\Pr\mathopen{}\left(N_1 = n_1, \dots, N_K = n_K\right)\mathclose{}} \\
> &\quad = \sum_{(c_1, \dots, c_n)} {\Pr\mathopen{}\left(C_1 = c_1, \dots, C_n = c_n\right)\mathclose{}}
> && \text{(probabilities add)} \\
> &\quad = \sum_{(c_1, \dots, c_n)} \pi_1^{n_1} \cdots \pi_K^{n_K}
> && \text{(}\href{#eq-multinomial-counts-one-sequence}{\text{Equation~4}}\text{)} \\
> &\quad = \frac{n!}{n_1! \cdots n_K!} \, \pi_1^{n_1} \cdots \pi_K^{n_K}
> && \text{(number of sequences)}
> \end{aligned}
> \tag{6}$$

> **NOTE:**
>
> **Theorem 1 (Counts of IID categorical variables have a multinomial distribution)**
>
> Let $C_1, \dots, C_n$ be [IID](independence.llms.md#def-iid) [random variables](random-variables.llms.md#def-random-variable) that have the [categorical distribution](#def-categorical-dist) with [probabilities](probability-basics.llms.md#def-probability) $\pi_1, \dots, \pi_K$. For each $k \in {\mathopen{}\left\{1, \dots, K\right\}\mathclose{}}$, let $N_k$ be the number of the variables $C_1, \dots, C_n$ that equal $k$. Then the counts have the [multinomial distribution](#def-multinomial-dist) with $n$ trials and probabilities $\pi_1, \dots, \pi_K$. [For all](https://morrison-lab.github.io/mcs/chapters/predicates-quantifiers.html#def-universal-quantifier) $n_1, \dots, n_K \in {\mathopen{}\left\{0, 1, \dots, n\right\}\mathclose{}}$ whose [sum](https://morrison-lab.github.io/mds/algebra-sums.html#def-summation) is $n$:
>
> $${\Pr\mathopen{}\left(N_1 = n_1, \dots, N_K = n_K\right)\mathclose{}}
> = \frac{n!}{n_1! \cdots n_K!} \, \pi_1^{n_1} \cdots \pi_K^{n_K}
> \tag{7}$$

> **NOTE:**
>
> *Proof*. Let $(c_1, \dots, c_n)$ be a [sequence](https://morrison-lab.github.io/mcs/chapters/functions.html#def-finite-sequence) in which each $k$ appears exactly $n_k$ times. The variables are [independent](independence.llms.md#def-indpt), so the [probability](probability-basics.llms.md#def-probability) of this sequence is a product of $n$ factors. The factor $\pi_k$ appears $n_k$ times:
>
> $${\Pr\mathopen{}\left(C_1 = c_1, \dots, C_n = c_n\right)\mathclose{}} = \pi_1^{n_1} \cdots \pi_K^{n_K}
> \tag{8}$$
>
> There are $\frac{n!}{n_1! \cdots n_K!}$ such sequences, because the $n$ positions have $n!$ [orders](https://morrison-lab.github.io/mcs/chapters/counting.html#thm-permutations-count), and $n_1! \cdots n_K!$ of these orders give the same sequence. The [events](probability-basics.llms.md#def-event) of different sequences are [mutually exclusive](probability-basics.llms.md#def-mutually-exclusive), and together they make up the event that the counts are $n_1, \dots, n_K$. Add their equal probabilities to get [Equation 7](#eq-multinomial-counts-pmf).

> **NOTE:**
>
> **Example 3 (Twelve orders give two red outcomes, one blue, and one green)**
>
> Spin the wheel of [Example 2](#exm-multinomial-dist) four times, with [independent](independence.llms.md#def-indpt) [outcomes](probability-basics.llms.md#def-experiment-outcome). [Theorem 1](#thm-multinomial-counts) shows that the counts of the three colors have the [multinomial distribution](#def-multinomial-dist) of that example.
>
> [Table 1](#tbl-multinomial-counts) shows every order of two red outcomes (R), one blue (B), and one green (G). Each order has the same [probability](probability-basics.llms.md#def-probability):
>
> $$\frac{1}{2} \cdot\frac{1}{2} \cdot\frac{1}{4} \cdot\frac{1}{4} = \frac{1}{64}
> \tag{9}$$
>
> The probability of the counts is the total over the twelve orders, as in [Equation 3](#eq-multinomial-dist-wheel):
>
> $$12 \cdot\frac{1}{64} = \frac{3}{16}
> \tag{10}$$
>
> > **NOTE:**
> >
> > | Place of blue | Green in the first free place | Green in the second | Green in the third |
> > |:---|:---|:---|:---|
> > | First | BGRR | BRGR | BRRG |
> > | Second | GBRR | RBGR | RBRG |
> > | Third | GRBR | RGBR | RRBG |
> > | Fourth | GRRB | RGRB | RRGB |
> >
> > Table 1: The twelve orders of two red outcomes, one blue, and one green

# 4 One count at a time

> **NOTE:**
>
> **Theorem 2 (Each count of a multinomial distribution has a binomial distribution)**
>
> Let $N_1, \dots, N_K$ have the [multinomial distribution](#def-multinomial-dist) with $n$ trials and [probabilities](probability-basics.llms.md#def-probability) $\pi_1, \dots, \pi_K$. Then each count has a [binomial distribution](distributions.llms.md#def-binomial):
>
> $$N_k \sim {\operatorname{Bin}\mathopen{}\left(n, \pi_k\right)\mathclose{}}, \quad k \in {\mathopen{}\left\{1, \dots, K\right\}\mathclose{}}
> \tag{11}$$

> **NOTE:**
>
> *Proof*. The [distribution](random-variables.llms.md#def-distribution) of $N_k$ depends only on the [joint distribution](joint-conditional.llms.md#def-joint-distribution) of $N_1, \dots, N_K$. So by [Theorem 1](#thm-multinomial-counts), we can take $N_k$ to be the number of [IID](independence.llms.md#def-iid) variables $C_1, \dots, C_n$ that equal $k$, where each $C_i$ has the [categorical distribution](#def-categorical-dist) with [probabilities](probability-basics.llms.md#def-probability) $\pi_1, \dots, \pi_K$. For each $i$, let $B_i$ be $1$ if $C_i = k$ and $0$ otherwise. Each $B_i$ depends only on $C_i$, so [Theorem: Functions of separate independent random variables are independent](independence.llms.md#thm-indpt-functions) shows that $B_1, \dots, B_n$ are [independent](independence.llms.md#def-indpt). Each has the distribution $\operatorname{Ber}(\pi_k)$, because ${\Pr\mathopen{}\left(C_i = k\right)\mathclose{}} = \pi_k$. Their [sum](https://morrison-lab.github.io/mds/algebra-sums.html#def-summation) is $N_k$, so [Theorem: A sum of IID Bernoulli variables is binomial](distributions.llms.md#thm-binomial-sum-bernoulli) gives [Equation 11](#eq-multinomial-count-binomial).

> **NOTE:**
>
> **Example 4 (The number of European cars in a sample of ten)**
>
> [Choose ten cars at random](probability-basics.llms.md#def-random-choice) from the [Auto data](probability-basics.llms.md#exm-random-choice-auto) [\[3\]](#ref-james2021islr2e), one after another, and put each car back before the next choice. These choices are [IID](independence.llms.md#def-iid), so [Theorem 1](#thm-multinomial-counts) shows that the counts of the three origins have a [multinomial distribution](#def-multinomial-dist). The data have 68 European cars among 392. Let $N_2$ be the number of European cars chosen. [Theorem 2](#thm-multinomial-count-binomial) shows that $N_2$ has the [binomial distribution](distributions.llms.md#def-binomial) with $10$ trials and [probability](probability-basics.llms.md#def-probability) $\frac{68}{392}$. Its [expectation](expectation.llms.md#def-expectation) is given by [Theorem: Mean and variance of the binomial distribution](distributions.llms.md#thm-binomial-moments):
>
> $${\mathbb{E}\mathopen{}\left[N_2\right]\mathclose{}} = 10 \cdot\frac{68}{392} \approx 1.73
> \tag{12}$$
>
> The two other origins do not matter for $N_2$. Each chosen car is either European or not.

# 5 Two counts together

> **NOTE:**
>
> **Theorem 3 (Two counts of a multinomial distribution have a covariance of zero or less)**
>
> Let $N_1, \dots, N_K$ have the [multinomial distribution](#def-multinomial-dist) with $n$ trials and [probabilities](probability-basics.llms.md#def-probability) $\pi_1, \dots, \pi_K$. Then the [covariance](covariance.llms.md#def-cov) ${\operatorname{Cov}\mathopen{}\left(N_j, N_k\right)\mathclose{}}$ of any two of the counts is zero or less. For $j$ and $k$ in ${\mathopen{}\left\{1, \dots, K\right\}\mathclose{}}$:
>
> $${\operatorname{Cov}\mathopen{}\left(N_j, N_k\right)\mathclose{}} = -n \pi_j \pi_k, \quad j \ne k
> \tag{13}$$

> **NOTE:**
>
> *Proof*. As for [Theorem 2](#thm-multinomial-count-binomial), we can take $N_j$ and $N_k$ to be counts of [IID](independence.llms.md#def-iid) variables $C_1, \dots, C_n$ that have the [categorical distribution](#def-categorical-dist) with [probabilities](probability-basics.llms.md#def-probability) $\pi_1, \dots, \pi_K$. For each $i$, let $D_i$ be $1$ if $C_i$ is $j$ or $k$, and $0$ otherwise. No $C_i$ is both $j$ and $k$, so the two probabilities add:
>
> $${\Pr\mathopen{}\left(D_i = 1\right)\mathclose{}} = \pi_j + \pi_k
> \tag{14}$$
>
> Each $D_i$ depends only on $C_i$, so [Theorem: Functions of separate independent random variables are independent](independence.llms.md#thm-indpt-functions) shows that $D_1, \dots, D_n$ are [independent](independence.llms.md#def-indpt). The [sum](https://morrison-lab.github.io/mds/algebra-sums.html#def-summation) of $D_1, \dots, D_n$ is $N_j + N_k$. So [Theorem: A sum of IID Bernoulli variables is binomial](distributions.llms.md#thm-binomial-sum-bernoulli) shows that $N_j + N_k$ has the [binomial distribution](distributions.llms.md#def-binomial) ${\operatorname{Bin}\mathopen{}\left(n, \pi_j + \pi_k\right)\mathclose{}}$. Its [variance](variance-covariance.llms.md#def-variance) can be written in two ways. The first uses [Theorem: Mean and variance of the binomial distribution](distributions.llms.md#thm-binomial-moments) for the sum:
>
> $$\begin{aligned}
> {\operatorname{Var}\mathopen{}\left(N_j + N_k\right)\mathclose{}}
> &= n (\pi_j + \pi_k)(1 - \pi_j - \pi_k)
> && \text{(binomial variance)} \\
> &= n \mathopen{}\left(\pi_j - \pi_j^2 + \pi_k - \pi_k^2 - 2 \pi_j \pi_k\right)\mathclose{}
> && \text{(multiply out)} \\
> &= n \pi_j (1 - \pi_j) + n \pi_k (1 - \pi_k) - 2 n \pi_j \pi_k
> && \text{(group by } j \text{ and } k \text{)}
> \end{aligned}
> \tag{15}$$
>
> The second uses [Corollary: Variance of a sum of two random variables](covariance-matrix.llms.md#cor-var-lincom2), and then [Theorem: Mean and variance of the binomial distribution](distributions.llms.md#thm-binomial-moments) for each count:
>
> $$\begin{aligned}
> {\operatorname{Var}\mathopen{}\left(N_j + N_k\right)\mathclose{}}
> &= {\operatorname{Var}\mathopen{}\left(N_j\right)\mathclose{}} + {\operatorname{Var}\mathopen{}\left(N_k\right)\mathclose{}} + 2 {\operatorname{Cov}\mathopen{}\left(N_j, N_k\right)\mathclose{}}
> && \text{(variance of a sum)} \\
> &= n \pi_j (1 - \pi_j) + n \pi_k (1 - \pi_k) + 2 {\operatorname{Cov}\mathopen{}\left(N_j, N_k\right)\mathclose{}}
> && \text{(binomial variances)}
> \end{aligned}
> \tag{16}$$
>
> The last lines of [Equation 15](#eq-multinomial-covariance-sum) and [Equation 16](#eq-multinomial-covariance-parts) are equal. Remove the parts that they share:
>
> $$2 {\operatorname{Cov}\mathopen{}\left(N_j, N_k\right)\mathclose{}} = -2 n \pi_j \pi_k
> \tag{17}$$
>
> Half of each side gives [Equation 13](#eq-multinomial-covariance).

> **NOTE:**
>
> **Example 5 (More American cars leave less room for Japanese cars)**
>
> [Choose ten cars at random](probability-basics.llms.md#def-random-choice) from the [Auto data](probability-basics.llms.md#exm-random-choice-auto) [\[3\]](#ref-james2021islr2e), one after another, and put each car back before the next choice. These choices are [IID](independence.llms.md#def-iid), so [Theorem 1](#thm-multinomial-counts) shows that the counts of the three origins have a [multinomial distribution](#def-multinomial-dist). The data have 245 American and 79 Japanese cars among 392. Let $N_1$ and $N_3$ be the numbers of American and Japanese cars chosen. [Theorem 3](#thm-multinomial-covariance) gives their [covariance](covariance.llms.md#def-cov):
>
> $${\operatorname{Cov}\mathopen{}\left(N_1, N_3\right)\mathclose{}} = -10 \cdot\frac{245}{392} \cdot\frac{79}{392} \approx -1.26
> \tag{18}$$
>
> [Figure 2](#fig-multinomial-covariance) shows why the covariance is negative. The two counts add up to at most $10$, so a large value of one goes with a small value of the other.
>
> Show code
>
> ``` downlit
> n_chosen <- 10
> counts <- 0:n_chosen
> shares <- dplyr::pull(origin_shares, probability)
>
> count_grid <-
>   tidyr::expand_grid(
>     american = counts,
>     japanese = counts
>   ) |>
>   dplyr::mutate(european = n_chosen - american - japanese) |>
>   dplyr::filter(european >= 0) |>
>   dplyr::mutate(
>     orders = factorial(n_chosen) /
>       (factorial(american) * factorial(european) * factorial(japanese)),
>     Probability = orders *
>       shares[[1]]^american * shares[[2]]^european * shares[[3]]^japanese
>   )
>
> american_label <- "Number of American cars"
> japanese_label <- "Number of Japanese cars"
>
> count_plot <-
>   count_grid |>
>   ggplot2::ggplot() +
>   ggplot2::aes(
>     x = american,
>     y = japanese,
>     fill = Probability
>   ) +
>   ggplot2::geom_tile(colour = "grey60") +
>   ggplot2::scale_fill_gradient(
>     low = "white",
>     high = "black"
>   ) +
>   ggplot2::scale_x_continuous(breaks = counts) +
>   ggplot2::scale_y_continuous(breaks = counts) +
>   ggplot2::coord_equal() +
>   ggplot2::labs(
>     x = american_label,
>     y = japanese_label
>   )
>
> print(count_plot)
> ```
>
> > **NOTE:**
> >
> > [![A grid of squares on and under the diagonal line where the two counts add up to 10. The dark squares form a band that slopes down to the right, centered near 6 or 7 American cars and 2 Japanese cars.](categorical-multinomial_files/figure-html/fig-multinomial-covariance-1.png)](categorical-multinomial_files/figure-html/fig-multinomial-covariance-1.png "Figure 2: Probabilities of the numbers of American and Japanese cars among ten randomly chosen cars. Darker squares are more probable")
> >
> > Figure 2: Probabilities of the numbers of American and Japanese cars among ten randomly chosen cars. Darker squares are more probable

# Definitions on this page

- [Definition 1 (Categorical distribution)](#def-categorical-dist)
- [Definition 2 (Multinomial distribution)](#def-multinomial-dist)

# References

\[1\]

K. P. Murphy, *Machine learning: A probabilistic perspective*. in Adaptive computation and machine learning. MIT Press, 2012.

\[2\]

Wikipedia contributors, “Categorical distribution — Wikipedia, the free encyclopedia.” 2026. Available: <https://en.wikipedia.org/wiki/Categorical_distribution>

\[3\]

G. James, D. Witten, T. Hastie, and R. Tibshirani, *An introduction to statistical learning: With applications in R*, 2nd ed. Springer, 2021. doi: [10.1007/978-1-0716-1418-1](https://doi.org/10.1007/978-1-0716-1418-1).

\[4\]

J. K. Blitzstein and J. Hwang, *Introduction to probability*, 2nd ed. Chapman and Hall/CRC, 2019. doi: [10.1201/9780429428357](https://doi.org/10.1201/9780429428357).

\[5\]

Wikipedia contributors, “Multinomial distribution — Wikipedia, the free encyclopedia.” 2026. Available: <https://en.wikipedia.org/wiki/Multinomial_distribution>

Back to top
