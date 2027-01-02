# At least one of many events

Code

Published

Last modified: 2027-01-02 03:57:47 (PST)

One repeated code or one failed part can be enough to cause trouble. The [union bound](almost-sure-convergence.llms.md#thm-countable-union-bound) says that the [probability](probability-basics.llms.md#def-probability) of at least one of many [events](probability-basics.llms.md#def-event) is at most the [sum](https://morrison-lab.github.io/mds/algebra-sums.html#def-summation) of their probabilities. This page gives the exact probability, and it says how much too large the union bound can be.

# 1 Counting the events that happen

> **NOTE:**
>
> **Exercise 1 (Three friends and their hats)**
>
> Three friends put their hats in a box. Each of them takes out one hat without looking, and the 6 ways to hand out the hats are equally likely.
>
> What is the [probability](probability-basics.llms.md#def-probability) that at least one friend gets their own hat?

> **NOTE:**
>
> *Solution 1*. Count the 6 ways by the number of friends with their own hat:
>
> - In 1 way all three friends have their own hat.
> - In 3 ways exactly one friend does, and the other two have each other’s hats.
> - In 2 ways nobody does, and each friend has the hat of the next one, in one of two directions.
>
> At least one friend has the right hat in 4 of the 6 ways:
>
> $$\begin{aligned}
> {\Pr\mathopen{}\left(\text{at least one own hat}\right)\mathclose{}}
> &= \frac{1 + 3}{6}
> && \text{(count the ways)} \\
> &= \frac{2}{3}
> && \text{(cancel)}
> \end{aligned}
> \tag{1}$$

> **NOTE:**
>
> **Theorem 1 (The expected count of events is the sum of their probabilities)**
>
> Let $A_1, \ldots, A_n$ be [events](probability-basics.llms.md#def-event), and let $K$ be the number of them that happen. The [expectation](expectation.llms.md#def-expectation) ${\mathbb{E}\mathopen{}\left[K\right]\mathclose{}}$ is the [sum](https://morrison-lab.github.io/mds/algebra-sums.html#def-summation) of their [probabilities](probability-basics.llms.md#def-probability):
>
> $${\mathbb{E}\mathopen{}\left[K\right]\mathclose{}} = \sum_{i=1}^n{\Pr\mathopen{}\left(A_i\right)\mathclose{}}
> \tag{2}$$

> **NOTE:**
>
> *Proof*. The [indicator](https://morrison-lab.github.io/mds/indicator-functions.html#def-indicator-function) $\mathbb{1}_{A_i}$ is $1$ if $A_i$ happens, and $0$ otherwise. Its [expectation](expectation.llms.md#def-expectation) is the [probability](probability-basics.llms.md#def-probability) of $A_i$. [Lemma: Linearity of expectation for finite sums](expectation.llms.md#lem-linearity-finite-sum) adds the $n$ expectations:
>
> $$\begin{aligned}
> {\mathbb{E}\mathopen{}\left[K\right]\mathclose{}}
> &= {\mathbb{E}\mathopen{}\left[\sum_{i=1}^n\mathbb{1}_{A_i}\right]\mathclose{}}
> && \text{(count with indicators)} \\
> &= \sum_{i=1}^n{\mathbb{E}\mathopen{}\left[\mathbb{1}_{A_i}\right]\mathclose{}}
> && \text{(linearity)} \\
> &= \sum_{i=1}^n{\Pr\mathopen{}\left(A_i\right)\mathclose{}}
> && \text{(mean of an indicator)}
> \end{aligned}
> \tag{3}$$

> **NOTE:**
>
> **Example 1 (One friend gets the right hat on average)**
>
> Let $n$ friends take their hats out of a box, as in [Exercise 1](#exr-own-hat). Each friend gets their own hat with [probability](probability-basics.llms.md#def-probability) $\tfrac{1}{n}$. [Theorem 1](#thm-count-mean) says that the [expected](expectation.llms.md#def-expectation) number of friends with their own hat is $n \cdot\tfrac{1}{n} = 1$, for three friends and for three thousand.
>
> The number can still be $0$. For three friends it is $3$ once and $1$ three times in the 6 ways of [Solution 1](#sol-own-hat), and $0$ two times. The average is $\tfrac{3 + 3}{6} = 1$.

> **NOTE:**
>
> **Theorem 2 (The probability of at least one event is at least the sum of the probabilities minus the sum for all pairs)**
>
> Let $A_1, \ldots, A_n$ be [events](probability-basics.llms.md#def-event). The [probability](probability-basics.llms.md#def-probability) ${\Pr\mathopen{}\left(\bigcup_{i= 1}^{n} A_i\right)\mathclose{}}$ that at least one of them happens is at least the [sum](https://morrison-lab.github.io/mds/algebra-sums.html#def-summation) of their probabilities minus the sum of the probabilities that two given events both happen [\[1\]](#ref-wikipedia_inclusion_exclusion):
>
> $${\Pr\mathopen{}\left(\bigcup_{i= 1}^{n} A_i\right)\mathclose{}} \ge \sum_{i=1}^n{\Pr\mathopen{}\left(A_i\right)\mathclose{}} - \sum_{i< j} {\Pr\mathopen{}\left(A_i\cap A_j\right)\mathclose{}}
> \tag{4}$$

> **NOTE:**
>
> *Proof*. Let $K$ be the number of [events](probability-basics.llms.md#def-event) that happen. These $K$ events make $K (K - 1) / 2$ [subsets](https://morrison-lab.github.io/mcs/chapters/subsets.html#def-subset) of two. The [indicator](https://morrison-lab.github.io/mds/indicator-functions.html#def-predicate-indicator) ${\mathbb{1}\mathopen{}\left(K \ge 1\right)\mathclose{}}$ of at least one event is never smaller than $K - K (K - 1) / 2$:
>
> - For $K = 0$ both are $0$.
> - For $K = 1$ and for $K = 2$ both are $1$.
> - For $K \ge 3$ the second number is $K (3 - K) / 2$, which is not positive.
>
> The [mean](expectation.llms.md#def-expectation) of the indicator is then [at least the mean](expectation.llms.md#thm-expectation-monotone) of the second number:
>
> $$\begin{aligned}
> {\Pr\mathopen{}\left(\bigcup_{i= 1}^{n} A_i\right)\mathclose{}}
> &= {\mathbb{E}\mathopen{}\left[{\mathbb{1}\mathopen{}\left(K \ge 1\right)\mathclose{}}\right]\mathclose{}}
> && \text{(mean of an indicator)} \\
> &\ge {\mathbb{E}\mathopen{}\left[K - \frac{K (K - 1)}{2}\right]\mathclose{}}
> && \text{(the three cases)} \\
> &= {\mathbb{E}\mathopen{}\left[K\right]\mathclose{}} - {\mathbb{E}\mathopen{}\left[\frac{K (K - 1)}{2}\right]\mathclose{}}
> && \text{(linearity)} \\
> &= \sum_{i=1}^n{\Pr\mathopen{}\left(A_i\right)\mathclose{}} - \sum_{i< j} {\Pr\mathopen{}\left(A_i\cap A_j\right)\mathclose{}}
> && \text{(}\href{#thm-count-mean}{\text{Theorem~1}}\text{, two times)}
> \end{aligned}
> \tag{5}$$
>
> The last equality uses [Theorem 1](#thm-count-mean) for the events $A_i$ and for the [intersections](https://morrison-lab.github.io/mcs/chapters/set-operations.html#def-intersection) $A_i\cap A_j$: exactly $K (K - 1) / 2$ of the intersections happen.

> **NOTE:**
>
> **Example 2 (The bound for a repeated code is close to the truth)**
>
> In the [example of random codes](without-replacement.llms.md#exm-repeat), each of 100 files gets one of $N = 65536$ codes. The codes of the files are [independent](independence.llms.md#def-indpt), and all codes are equally likely. Two given files have the same code with [probability](probability-basics.llms.md#def-probability) $\tfrac{1}{N}$. There are $4950$ ways to choose two files, so the [union bound](almost-sure-convergence.llms.md#thm-countable-union-bound) for a repeat is $\tfrac{4950}{N} \approx 0.0755$.
>
> Now compare two different choices of two files. Both choices give a repeat with probability $\tfrac{1}{N^2}$:
>
> - If the two choices share a file, three files have the same code. The three files all get one given code with probability $\tfrac{1}{N^3}$, and there are $N$ codes.
> - If they share no file, the two repeats are independent.
>
> There are $12248775$ ways to compare two such choices. [Theorem 2](#thm-union-pairs) gives the [lower bound](https://morrison-lab.github.io/mds/algebra-convexity.html#def-lower-bound):
>
> $$\begin{aligned}
> {\Pr\mathopen{}\left(\text{a repeated code}\right)\mathclose{}}
> &\ge \frac{4950}{N} - \frac{12248775}{N^2}
> && \text{(}\href{#thm-union-pairs}{\text{Theorem~2}}\text{)} \\
> &\approx 0.0727
> && \text{(divide, then subtract)}
> \end{aligned}
> \tag{6}$$
>
> The true probability is between $0.0726$ and $0.0756$, so the union bound is at most $0.003$ too large.

# 2 The exact probability

> **NOTE:**
>
> **Theorem 3 (Inclusion-exclusion principle: the probability of at least one event is the sum for single events, minus the sum for pairs, plus the sum for triples, and so on)**
>
> Let $A_1, \ldots, A_n$ be [events](probability-basics.llms.md#def-event). For $k$ from $1$ to $n$, let $s_k$ be the [sum](https://morrison-lab.github.io/mds/algebra-sums.html#def-summation) of the [probabilities](probability-basics.llms.md#def-probability) ${\Pr\mathopen{}\left(\bigcap_{i\in T} A_i\right)\mathclose{}}$ over all [sets](https://morrison-lab.github.io/mcs/chapters/sets.html#def-set) $T$ of $k$ different [indices](https://morrison-lab.github.io/mcs/chapters/subsets.html#def-index-set). The probability ${\Pr\mathopen{}\left(\bigcup_{i= 1}^{n} A_i\right)\mathclose{}}$ that at least one event happens is $s_1 - s_2 + s_3 - \cdots$, with a plus sign for [odd](https://morrison-lab.github.io/mcs/chapters/sets.html#def-odd) $k$ and a minus sign for [even](https://morrison-lab.github.io/mcs/chapters/sets.html#def-even-odd) $k$ [\[2, Equation 2.9\]](#ref-billingsley1995probability):
>
> $${\Pr\mathopen{}\left(\bigcup_{i= 1}^{n} A_i\right)\mathclose{}} = \sum_{k=1}^{n} (-1)^{k + 1} s_k
> \tag{7}$$

> **NOTE:**
>
> *Proof*. Let $K$ be the number of [events](probability-basics.llms.md#def-event) that happen.
>
> **The [sum](https://morrison-lab.github.io/mds/algebra-sums.html#def-summation)** $s_k$ is a [mean](expectation.llms.md#def-expectation). Exactly $\binom{K}{k}$ of the [sets](https://morrison-lab.github.io/mcs/chapters/sets.html#def-set) $T$ with $k$ [indices](https://morrison-lab.github.io/mcs/chapters/subsets.html#def-index-set) name only events that happen. [Theorem 1](#thm-count-mean), for the [intersections](https://morrison-lab.github.io/mcs/chapters/set-operations.html#def-intersection) $\bigcap_{i\in T} A_i$, says that this number is $s_k$ on average.
>
> **Counting the sets of events that happen.** Suppose that $K$ is at least $1$, and pick one event that happens. Take any set of events that happen. Put the picked event in if it is missing, and take it out if it is there. Doing so makes an [even](https://morrison-lab.github.io/mcs/chapters/sets.html#def-even-odd) size [odd](https://morrison-lab.github.io/mcs/chapters/sets.html#def-odd) and an odd size even. Doing so twice gives the first set back. So there are as many sets of even size as sets of odd size. The [empty set](https://morrison-lab.github.io/mcs/chapters/sets.html#def-empty-set) is one of the sets of even size:
>
> $$\begin{aligned}
> \sum_{k \text{ odd}} \binom{K}{k}
> &= \sum_{k \text{ even}} \binom{K}{k}
> && \text{(as many of each)} \\
> &= 1 + \sum_{k \text{ even}, \ k \ge 2} \binom{K}{k}
> && \text{(split off the empty set)}
> \end{aligned}
> \tag{8}$$
>
> For $k$ larger than $K$ the number $\binom{K}{k}$ is $0$, so the sums can run up to $n$. Subtract the last sum from both sides: $\sum_{k=1}^{n} (-1)^{k + 1} \binom{K}{k}$ is $1$. If $K$ is $0$, every $\binom{K}{k}$ with $k \ge 1$ is $0$, and so is the sum. In both cases the sum is the [indicator](https://morrison-lab.github.io/mds/indicator-functions.html#def-predicate-indicator) ${\mathbb{1}\mathopen{}\left(K \ge 1\right)\mathclose{}}$.
>
> **The [probability](probability-basics.llms.md#def-probability).** Take the [mean](expectation.llms.md#def-expectation) of the indicator, and use [Lemma: Linearity of expectation for finite sums](expectation.llms.md#lem-linearity-finite-sum):
>
> $$\begin{aligned}
> {\Pr\mathopen{}\left(K \ge 1\right)\mathclose{}}
> &= {\mathbb{E}\mathopen{}\left[{\mathbb{1}\mathopen{}\left(K \ge 1\right)\mathclose{}}\right]\mathclose{}}
> && \text{(mean of an indicator)} \\
> &= {\mathbb{E}\mathopen{}\left[\sum_{k=1}^{n} (-1)^{k + 1} \binom{K}{k}\right]\mathclose{}}
> && \text{(the two cases)} \\
> &= \sum_{k=1}^{n} (-1)^{k + 1} {\mathbb{E}\mathopen{}\left[\binom{K}{k}\right]\mathclose{}}
> && \text{(linearity)} \\
> &= \sum_{k=1}^{n} (-1)^{k + 1} s_k
> && \text{(} s_k \text{ is a mean)}
> \end{aligned}
> \tag{9}$$

> **NOTE:**
>
> **Example 3 (The hats of any number of friends)**
>
> Let $n$ friends take their hats out of a box, as in [Exercise 1](#exr-own-hat). This question is called the hat-check problem [\[3\]](#ref-wikipedia_derangement). For two friends [Theorem 3](#thm-probability-inclusion-exclusion) is the [addition rule](probability-basics.llms.md#thm-prob-union).
>
> There are $n!$ ways to hand out the hats. In $(n - k)!$ of them $k$ given friends all get their own hats, because the other $n - k$ hats can go to the other friends in any order. There are $\binom{n}{k}$ ways to choose the $k$ friends:
>
> $$\begin{aligned}
> s_k
> &= \binom{n}{k} \cdot\frac{(n - k)!}{n!}
> && \text{(add over the choices)} \\
> &= \frac{n!}{k! \, (n - k)!} \cdot\frac{(n - k)!}{n!}
> && \text{(binomial coefficient)} \\
> &= \frac{1}{k!}
> && \text{(cancel)}
> \end{aligned}
> \tag{10}$$
>
> [Theorem 3](#thm-probability-inclusion-exclusion) gives the [probability](probability-basics.llms.md#def-probability) that at least one friend gets their own hat:
>
> $${\Pr\mathopen{}\left(\text{at least one own hat}\right)\mathclose{}} = \sum_{k=1}^{n} \frac{(-1)^{k + 1}}{k!}
> \tag{11}$$
>
> For $n = 3$ it is $1 - \tfrac{1}{2} + \tfrac{1}{6} = \tfrac{2}{3}$, as in [Solution 1](#sol-own-hat). [Figure 1](#fig-inclusion-exclusion) shows that the number of friends soon matters very little: from 6 friends on the probability is about $0.632$. An order with no own hat is called a [derangement](https://morrison-lab.github.io/mcs/chapters/counting.html#def-derangement), and [about 37% of the orders](https://morrison-lab.github.io/mcs/chapters/counting.html#rem-derangements-limit) of many hats are derangements.
>
> > **NOTE:**
> >
> > Show code
> >
> > ``` downlit
> > friend_counts <- 1:10
> > signs <- (-1)^(friend_counts + 1)
> > hat_terms <- signs / factorial(friend_counts)
> > own_hat_chance <- cumsum(hat_terms)
> > hat_rows <- tibble::tibble(
> >   friends = friend_counts,
> >   probability = own_hat_chance
> > )
> > friends_label <- "Number of friends"
> > hat_label <- "Probability of an own hat"
> >
> > hat_rows |>
> >   ggplot2::ggplot() +
> >   ggplot2::aes(
> >     x = friends,
> >     y = probability
> >   ) +
> >   ggplot2::geom_line(color = "#0072B2") +
> >   ggplot2::geom_point(
> >     color = "#0072B2",
> >     size = 2.5
> >   ) +
> >   ggplot2::scale_x_continuous(breaks = friend_counts) +
> >   ggplot2::expand_limits(y = 0) +
> >   ggplot2::labs(
> >     x = friends_label,
> >     y = hat_label
> >   ) +
> >   ggplot2::theme_minimal()
> > ```
> >
> > [![Points joined by a line, for 1 to 10 friends. The probability is 1 for one friend, 0.5 for two, 0.667 for three, and 0.625 for four. Then it stays near 0.632.](at-least-one_files/figure-html/unnamed-chunk-3-1.png)](at-least-one_files/figure-html/unnamed-chunk-3-1.png "Figure 1: The probability that at least one friend gets their own hat.")
> >
> > Figure 1: The [probability](probability-basics.llms.md#def-probability) that at least one friend gets their own hat.

# 3 Lower bounds from the mean

> **NOTE:**
>
> **Theorem 4 (The probability of at least one event is at least the squared mean of the count divided by the mean of its square)**
>
> Let $A_1, \ldots, A_n$ be [events](probability-basics.llms.md#def-event), at least one of them with a positive [probability](probability-basics.llms.md#def-probability). Let $K$ be the number of them that happen. The probability ${\Pr\mathopen{}\left(\bigcup_{i= 1}^{n} A_i\right)\mathclose{}}$ that at least one happens is at least the [square](https://morrison-lab.github.io/mds/algebra-basics.html#def-square) of ${\mathbb{E}\mathopen{}\left[K\right]\mathclose{}}$ divided by ${\mathbb{E}\mathopen{}\left[K^2\right]\mathclose{}}$ [\[4\]](#ref-wikipedia_second_moment_method):
>
> $${\Pr\mathopen{}\left(\bigcup_{i= 1}^{n} A_i\right)\mathclose{}} \ge \frac{\mathopen{}\left({\mathbb{E}\mathopen{}\left[K\right]\mathclose{}}\right)\mathclose{}^2}{{\mathbb{E}\mathopen{}\left[K^2\right]\mathclose{}}}
> \tag{12}$$

> **NOTE:**
>
> *Proof*. The number $K$ of [events](probability-basics.llms.md#def-event) that happen is a whole number, so $K^2$ is at least $K$. So ${\mathbb{E}\mathopen{}\left[K^2\right]\mathclose{}}$ is [at least](expectation.llms.md#thm-expectation-monotone) ${\mathbb{E}\mathopen{}\left[K\right]\mathclose{}}$, which is positive by [Theorem 1](#thm-count-mean).
>
> The product of $K$ and the [indicator](https://morrison-lab.github.io/mds/indicator-functions.html#def-predicate-indicator) ${\mathbb{1}\mathopen{}\left(K \ge 1\right)\mathclose{}}$ is $K$. The indicator is its own [square](https://morrison-lab.github.io/mds/algebra-basics.html#def-square). Apply the [Cauchy-Schwarz inequality](covariance-matrix.llms.md#thm-cauchy-schwarz-expectation) to the product:
>
> $$\begin{aligned}
> {\mathbb{E}\mathopen{}\left[K\right]\mathclose{}}
> &= {\mathbb{E}\mathopen{}\left[K \cdot{\mathbb{1}\mathopen{}\left(K \ge 1\right)\mathclose{}}\right]\mathclose{}}
> && \text{(same variable)} \\
> &\le \sqrt{{\mathbb{E}\mathopen{}\left[K^2\right]\mathclose{}}} \cdot\sqrt{{\mathbb{E}\mathopen{}\left[{\mathbb{1}\mathopen{}\left(K \ge 1\right)\mathclose{}}\right]\mathclose{}}}
> && \text{(Cauchy-Schwarz inequality)} \\
> &= \sqrt{{\mathbb{E}\mathopen{}\left[K^2\right]\mathclose{}}} \cdot\sqrt{{\Pr\mathopen{}\left(K \ge 1\right)\mathclose{}}}
> && \text{(mean of an indicator)}
> \end{aligned}
> \tag{13}$$
>
> Square both sides, and [divide](https://morrison-lab.github.io/mds/algebra-sums.html#def-quotient) by ${\mathbb{E}\mathopen{}\left[K^2\right]\mathclose{}}$.

> **NOTE:**
>
> **Example 4 (At least half of the time somebody gets the right hat)**
>
> Let $n \ge 2$ friends take their hats out of a box, as in [Exercise 1](#exr-own-hat). Let $K$ be the number of friends with their own hat. Its [mean](expectation.llms.md#def-expectation) is $1$ by [Example 1](#exm-count-mean).
>
> The [square](https://morrison-lab.github.io/mds/algebra-basics.html#def-square) $K^2$ counts the [pairs](https://morrison-lab.github.io/mcs/chapters/cartesian-products.html#def-ordered-pair) of friends who both have their own hats:
>
> - A friend paired with the same friend has the right hat with [probability](probability-basics.llms.md#def-probability) $\tfrac{1}{n}$, and there are $n$ such pairs.
> - Two different friends both have their own hats with probability $\tfrac{1}{n (n - 1)}$, and there are $n (n - 1)$ such pairs.
>
> [Theorem 1](#thm-count-mean) for these [events](probability-basics.llms.md#def-event) gives ${\mathbb{E}\mathopen{}\left[K^2\right]\mathclose{}} = 1 + 1$. [Theorem 4](#thm-second-moment) then says that at least one friend gets their own hat with probability at least $\tfrac{1}{2}$. For two friends the probability is exactly $\tfrac{1}{2}$.

> **NOTE:**
>
> **Theorem 5 (If every two events are independent, the probability of at least one is at least the expected count divided by one plus the expected count)**
>
> Let $A_1, \ldots, A_n$ be [events](probability-basics.llms.md#def-event) with ${\Pr\mathopen{}\left(A_i\cap A_j\right)\mathclose{}} = {\Pr\mathopen{}\left(A_i\right)\mathclose{}} \cdot{\Pr\mathopen{}\left(A_j\right)\mathclose{}}$ for any two different events. Let $\mu$ be the [sum](https://morrison-lab.github.io/mds/algebra-sums.html#def-summation) of their [probabilities](probability-basics.llms.md#def-probability), which is the [expected](expectation.llms.md#def-expectation) number of events that happen. The probability ${\Pr\mathopen{}\left(\bigcup_{i= 1}^{n} A_i\right)\mathclose{}}$ that at least one happens is at least $\mu/ (1 + \mu)$:
>
> $${\Pr\mathopen{}\left(\bigcup_{i= 1}^{n} A_i\right)\mathclose{}} \ge \frac{\mu}{1 + \mu}
> \tag{14}$$

> **NOTE:**
>
> *Proof*. If $\mu$ is $0$, the right side is $0$, and no [probability](probability-basics.llms.md#def-probability) is smaller.
>
> Let $\mu$ be positive, and let $K$ be the number of [events](probability-basics.llms.md#def-event) that happen. Its [square](https://morrison-lab.github.io/mds/algebra-basics.html#def-square) counts the [ordered pairs](https://morrison-lab.github.io/mcs/chapters/cartesian-products.html#def-ordered-pair) of events that both happen. An event paired with itself counts if the event happens:
>
> $$\begin{aligned}
> {\mathbb{E}\mathopen{}\left[K^2\right]\mathclose{}}
> &= \sum_{i=1}^n{\Pr\mathopen{}\left(A_i\right)\mathclose{}} + \sum_{i\ne j} {\Pr\mathopen{}\left(A_i\cap A_j\right)\mathclose{}}
> && \text{(}\href{#thm-count-mean}{\text{Theorem~1}}\text{ for the pairs)} \\
> &= \mu+ \sum_{i\ne j} {\Pr\mathopen{}\left(A_i\right)\mathclose{}} \cdot{\Pr\mathopen{}\left(A_j\right)\mathclose{}}
> && \text{(every two are independent)} \\
> &\le \mu+ \sum_{i=1}^n\sum_{j=1}^n{\Pr\mathopen{}\left(A_i\right)\mathclose{}} \cdot{\Pr\mathopen{}\left(A_j\right)\mathclose{}}
> && \text{(add the pairs with } i= j \text{)} \\
> &= \mu+ \mu^2
> && \text{(the double sum is a product)}
> \end{aligned}
> \tag{15}$$
>
> Put this [bound](https://morrison-lab.github.io/mcs/chapters/subsets.html#def-bound) into [Theorem 4](#thm-second-moment):
>
> $$\begin{aligned}
> {\Pr\mathopen{}\left(\bigcup_{i= 1}^{n} A_i\right)\mathclose{}}
> &\ge \frac{\mu^2}{{\mathbb{E}\mathopen{}\left[K^2\right]\mathclose{}}}
> && \text{(}\href{#thm-second-moment}{\text{Theorem~4}}\text{)} \\
> &\ge \frac{\mu^2}{\mu+ \mu^2}
> && \text{(}\href{#eq-pairwise-union-square}{\text{Equation~15}}\text{)} \\
> &= \frac{\mu}{1 + \mu}
> && \text{(cancel } \mu\text{)}
> \end{aligned}
> \tag{16}$$

> **NOTE:**
>
> **Example 5 (A union bound of at most 1 for repeated codes is at most twice the probability)**
>
> Let each of $n$ files get one of $N$ codes, as in [Example: Random codes of 16 bits](without-replacement.llms.md#exm-repeat). Take the [event](probability-basics.llms.md#def-event) of the same code for each choice of two files. [Example 2](#exm-union-pairs) finds that two of these events both happen with [probability](probability-basics.llms.md#def-probability) $\tfrac{1}{N^2}$, which is the product of their probabilities. So [Theorem 5](#thm-pairwise-union) applies with $\mu= \tfrac{n (n - 1)}{2 N}$.
>
> The [union bound](almost-sure-convergence.llms.md#thm-countable-union-bound) says that a repeat has a probability of at most $\mu$. [Theorem 5](#thm-pairwise-union) says that it is at least $\tfrac{\mu}{1 + \mu}$. If $\mu$ is at most $1$, this [lower bound](https://morrison-lab.github.io/mds/algebra-convexity.html#def-lower-bound) is at least $\tfrac{\mu}{2}$. The union bound is then at most twice the true probability.
>
> [Figure 2](#fig-pairwise-union) compares both bounds with the exact probability. For 300 files the lower bound is $0.41$, the exact probability is $0.50$, and the union bound is $0.68$.
>
> > **NOTE:**
> >
> > Show code
> >
> > ``` downlit
> > code_count <- 2^16
> > most_files <- 800
> > file_counts <- seq_len(most_files)
> > used_codes <- file_counts - 1
> > fresh_chance <- 1 - used_codes / code_count
> > no_repeat <- cumprod(fresh_chance)
> > repeat_chance <- 1 - no_repeat
> > mean_repeats <- file_counts * used_codes / (2 * code_count)
> > union_bound <- pmin(mean_repeats, 1)
> > lower_bound <- mean_repeats / (1 + mean_repeats)
> > union_rows <- tibble::tibble(
> >   files = file_counts,
> >   probability = union_bound,
> >   curve = "union bound"
> > )
> > exact_rows <- tibble::tibble(
> >   files = file_counts,
> >   probability = repeat_chance,
> >   curve = "exact"
> > )
> > lower_rows <- tibble::tibble(
> >   files = file_counts,
> >   probability = lower_bound,
> >   curve = "lower bound"
> > )
> > bound_rows <- dplyr::bind_rows(
> >   union_rows,
> >   exact_rows,
> >   lower_rows
> > )
> > curve_colors <- c("#0072B2", "#009E73", "#D55E00")
> > files_label <- "Number of files"
> > repeat_label <- "Probability of a repeated code"
> >
> > bound_rows |>
> >   ggplot2::ggplot() +
> >   ggplot2::aes(
> >     x = files,
> >     y = probability,
> >     color = curve,
> >     linetype = curve
> >   ) +
> >   ggplot2::geom_line(linewidth = 1) +
> >   ggplot2::scale_color_manual(
> >     name = NULL,
> >     values = curve_colors
> >   ) +
> >   ggplot2::scale_linetype_discrete(name = NULL) +
> >   ggplot2::labs(
> >     x = files_label,
> >     y = repeat_label
> >   ) +
> >   ggplot2::theme_minimal() +
> >   ggplot2::theme(legend.position = "bottom")
> > ```
> >
> > [![Three curves against the number of files from 1 to 800. All start at 0. The union bound rises fastest and is cut off at 1 near 360 files. The exact probability rises to 0.99. The lower bound rises to 0.83.](at-least-one_files/figure-html/unnamed-chunk-5-1.png)](at-least-one_files/figure-html/unnamed-chunk-5-1.png "Figure 2: The probability of a repeated code, with the union bound (not drawn above 1) and the lower bound of Theorem 5.")
> >
> > Figure 2: The [probability](probability-basics.llms.md#def-probability) of a repeated code, with the [union bound](almost-sure-convergence.llms.md#thm-countable-union-bound) (not drawn above 1) and the [lower bound](https://morrison-lab.github.io/mds/algebra-convexity.html#def-lower-bound) of [Theorem 5](#thm-pairwise-union).

# References

\[1\]

Wikipedia contributors, “Inclusion-exclusion principle — Wikipedia, the free encyclopedia.” 2027. Available: <https://en.wikipedia.org/wiki/Inclusion%E2%80%93exclusion_principle>

\[2\]

P. Billingsley, *Probability and measure*, 3rd ed. in Wiley series in probability and mathematical statistics. New York: Wiley, 1995.

\[3\]

Wikipedia contributors, “Derangement — Wikipedia, the free encyclopedia.” 2027. Available: <https://en.wikipedia.org/wiki/Derangement>

\[4\]

Wikipedia contributors, “Second moment method — Wikipedia, the free encyclopedia.” 2027. Available: <https://en.wikipedia.org/wiki/Second_moment_method>

Back to top
