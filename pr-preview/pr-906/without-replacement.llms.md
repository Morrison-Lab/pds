# Drawing without replacement

Code

Published

Last modified: 2027-01-02 02:10:27 (PST)

Most samples are drawn without replacement [\[1\]](#ref-wikipedia_simple_random_sample): nobody is asked twice, and no file is checked twice. The draws are then not [independent](independence.llms.md#def-indpt), and the number of draws with a given property is not [binomial](distributions.llms.md#def-binomial).

# 1 Draws that are not independent

> **NOTE:**
>
> **Exercise 1 (The color of the second ball)**
>
> A bag has 3 red balls and 2 blue balls. You take one ball [at random](probability-basics.llms.md#def-random-choice) and keep it out of the bag. You then take a second ball at random from the other four.
>
> What is the [probability](probability-basics.llms.md#def-probability) that the second ball is red?

> **NOTE:**
>
> *Solution 1*. The first ball is red with [probability](probability-basics.llms.md#def-probability) $\tfrac{3}{5}$, and then 2 of the other 4 balls are red. It is blue with probability $\tfrac{2}{5}$, and then 3 of the other 4 balls are red. Each case ends with a red second ball. The [law of conditional probability](probability-basics.llms.md#thm-law-conditional-prob) says that its probability is a product: the probability of the first color times the probability that the second ball is then red. [Theorem: Law of total probability](probability-basics.llms.md#thm-total-prob) adds the two products:
>
> $$\begin{aligned}
> &{\Pr\mathopen{}\left(\text{the second ball is red}\right)\mathclose{}} \\
> &= \tfrac{3}{5} \cdot\tfrac{2}{4} + \tfrac{2}{5} \cdot\tfrac{3}{4}
> && \text{(red first, blue first)} \\
> &= \tfrac{6}{20} + \tfrac{6}{20}
> && \text{(multiply)} \\
> &= \tfrac{3}{5}
> && \text{(add)}
> \end{aligned}
> \tag{1}$$
>
> The second ball is red with the same probability as the first one.

> **NOTE:**
>
> **Definition 1 (Drawing without replacement)**
>
> Let there be $N$ items, and let $n$ be a [positive integer](https://morrison-lab.github.io/mcs/chapters/sets.html#def-positive-integer) that is not larger than $N$. To **draw** $n$ items without replacement is to take $n$ items in order, where no item is taken twice [\[2\]](#ref-wikipedia_sampling) and all [sequences](https://morrison-lab.github.io/mcs/chapters/functions.html#def-finite-sequence) of $n$ different items are equally likely. For any $n$ different items $c_1, \ldots, c_n$:
>
> $${\Pr\mathopen{}\left(\text{the sequence is } (c_1, \ldots, c_n)\right)\mathclose{}} \stackrel{\text{def}}{=}\frac{1}{N (N - 1) \cdots (N - n + 1)}
> \tag{2}$$
>
> There are $N$ items for the first draw, $N - 1$ for the second, and $N - n + 1$ for the last. The [denominator](https://morrison-lab.github.io/mds/algebra-sums.html#def-denominator) is the number of these sequences.

> **NOTE:**
>
> **Example 1 (Two cards from four)** Four cards have the numbers 1 to 4. [Draw two of them without replacement](#def-draw-without-replacement). [Figure 1](#fig-draw-without-replacement) shows the $4 \cdot 3 = 12$ [sequences](https://morrison-lab.github.io/mcs/chapters/functions.html#def-finite-sequence) of two different cards, so each one has the [probability](probability-basics.llms.md#def-probability) $\tfrac{1}{12}$.
>
> If the first card goes back before the second draw, the same card can come twice. Then there are $4^2 = 16$ sequences, and each one has the probability $\tfrac{1}{16}$.
>
> > **NOTE:**
> >
> > Show code
> >
> > ``` downlit
> > card_numbers <- 1:4
> > card_pairs <- expand.grid(
> >   first = card_numbers,
> >   second = card_numbers
> > )
> > pair_squares <- card_pairs |>
> >   dplyr::mutate(
> >     possible = first != second,
> >     chance = dplyr::if_else(
> >       condition = possible,
> >       true = "1/12",
> >       false = "0"
> >     )
> >   )
> > square_colors <- c("gray80", "#56B4E9")
> > first_label <- "First card"
> > second_label <- "Second card"
> >
> > pair_squares |>
> >   ggplot2::ggplot() +
> >   ggplot2::aes(
> >     x = first,
> >     y = second,
> >     fill = possible,
> >     label = chance
> >   ) +
> >   ggplot2::geom_tile(color = "white") +
> >   ggplot2::geom_text() +
> >   ggplot2::scale_fill_manual(
> >     values = square_colors,
> >     guide = "none"
> >   ) +
> >   ggplot2::coord_equal() +
> >   ggplot2::labs(
> >     x = first_label,
> >     y = second_label
> >   ) +
> >   ggplot2::theme_minimal()
> > ```
> >
> > [![A grid of 16 squares, the first card across and the second card up. The 12 squares with two different cards are blue and say 1/12. The four squares on the diagonal are gray and say 0.](without-replacement_files/figure-html/unnamed-chunk-1-1.png)](without-replacement_files/figure-html/unnamed-chunk-1-1.png "Figure 1: The probability of each ordered choice of two cards from four, without replacement.")
> >
> > Figure 1: The [probability](probability-basics.llms.md#def-probability) of each ordered choice of two cards from four, without replacement.

> **NOTE:**
>
> **Theorem 1 (Each draw without replacement is marked with the same probability, whatever its place in the order)**
>
> Let $M$ of $N$ items be marked, and [draw](#def-draw-without-replacement) $n$ items without replacement. Let $X_i$ be $1$ if item $i$ in the order is marked, and $0$ if it is not. The [probability](probability-basics.llms.md#def-probability) ${\Pr\mathopen{}\left(X_i= 1\right)\mathclose{}}$ is the share of marked items, $M / N$, for each $i$ from $1$ to $n$:
>
> $${\Pr\mathopen{}\left(X_i= 1\right)\mathclose{}} = \frac{M}{N}
> \tag{3}$$

> **NOTE:**
>
> *Proof*. Count the [sequences](https://morrison-lab.github.io/mcs/chapters/functions.html#def-finite-sequence) with a marked item at place $i$. There are $M$ items for this place. The other $n - 1$ places take different items from the $N - 1$ that are left, in $(N - 1) \cdots (N - n + 1)$ ways. [Divide](https://morrison-lab.github.io/mds/algebra-sums.html#def-quotient) by the number of all sequences:
>
> $$\begin{aligned}
> {\Pr\mathopen{}\left(X_i= 1\right)\mathclose{}}
> &= \frac{M \cdot(N - 1) \cdots (N - n + 1)}{N (N - 1) \cdots (N - n + 1)}
> && \text{(equally likely sequences)} \\
> &= \frac{M}{N}
> && \text{(cancel)}
> \end{aligned}
> \tag{4}$$

> **NOTE:**
>
> **Example 2 (The last card of a deck)**
>
> Turn over all 52 cards of a shuffled deck, which has 4 aces. [Theorem 1](#thm-each-draw) with $N = 52$ and $M = 4$ says that the last card is an ace with [probability](probability-basics.llms.md#def-probability) $\tfrac{4}{52} = \tfrac{1}{13}$, just like the first card.

> **NOTE:**
>
> **Theorem 2 (Any two draws without replacement are both marked with the same probability)**
>
> Let $M$ of $N$ items be marked, and [draw](#def-draw-without-replacement) $n \ge 2$ items without replacement. Let $X_i$ be $1$ if item $i$ in the order is marked, and $0$ if it is not. For two different places $i$ and $j$ from $1$ to $n$, the [probability](probability-basics.llms.md#def-probability) ${\Pr\mathopen{}\left(X_i= 1, \ X_j = 1\right)\mathclose{}}$ that both items are marked does not depend on the places:
>
> $${\Pr\mathopen{}\left(X_i= 1, \ X_j = 1\right)\mathclose{}} = \frac{M (M - 1)}{N (N - 1)}
> \tag{5}$$

> **NOTE:**
>
> *Proof*. Count the [sequences](https://morrison-lab.github.io/mcs/chapters/functions.html#def-finite-sequence) with marked items at the places $i$ and $j$. There are $M$ items for place $i$, and then $M - 1$ for place $j$. The other $n - 2$ places take different items from the $N - 2$ that are left:
>
> $$\begin{aligned}
> &{\Pr\mathopen{}\left(X_i= 1, \ X_j = 1\right)\mathclose{}} \\
> &= \frac{M (M - 1) \cdot(N - 2) \cdots (N - n + 1)}{N (N - 1) (N - 2) \cdots (N - n + 1)}
> && \text{(equally likely sequences)} \\
> &= \frac{M (M - 1)}{N (N - 1)}
> && \text{(cancel)}
> \end{aligned}
> \tag{6}$$

> **NOTE:**
>
> **Example 3 (The first card and the last card)**
>
> Turn over all 52 cards of a shuffled deck, which has 4 aces. [Theorem 2](#thm-two-draws) says that the first card and the last card are both aces with the [probability](probability-basics.llms.md#def-probability) $\tfrac{4 \cdot 3}{52 \cdot 51} = \tfrac{1}{221}$.
>
> Each of them alone is an ace with the probability $\tfrac{1}{13}$. If the two draws were [independent](independence.llms.md#def-indpt), both cards would be aces with the probability $\tfrac{1}{13} \cdot\tfrac{1}{13} = \tfrac{1}{169}$. This product is larger than the true probability, so the draws are not independent. An ace at the start leaves fewer aces for the end.

# 2 Counting the marked items

> **NOTE:**
>
> **Definition 2 (Hypergeometric distribution)**
>
> Let $M$ of $N$ items be marked, and let $n$ be a [positive integer](https://morrison-lab.github.io/mcs/chapters/sets.html#def-positive-integer) that is at most $N$. A [discrete random variable](random-variables.llms.md#def-discrete-rv) $H$ has the **hypergeometric [distribution](random-variables.llms.md#def-distribution)** for $n$ draws from these items if its [probability mass function](random-variables.llms.md#def-pmf) is [\[3\]](#ref-wikipedia_hypergeometric), [\[4\]](#ref-wiktionary_hypergeometric):
>
> $${\Pr\mathopen{}\left(H = h\right)\mathclose{}} \stackrel{\text{def}}{=}\frac{\binom{M}{h} \binom{N - M}{n - h}}{\binom{N}{n}},
> \quad h \in {\mathopen{}\left\{0, 1, \ldots, n\right\}\mathclose{}}
> \tag{7}$$
>
> The [binomial coefficient](https://morrison-lab.github.io/mcs/chapters/subsets.html#def-binomial-coefficient) $\binom{M}{h}$ is $0$ if $h > M$. In the same way, $\binom{N - M}{n - h}$ is $0$ if $n - h > N - M$.

> **NOTE:**
>
> **Example 4 (Checking 10 of 50 files)**
>
> A disk has $N = 50$ files, and $M = 5$ of them are damaged. Check $n = 10$ files, and let the number $H$ of damaged files among them have the [hypergeometric distribution](#def-hypergeometric). The [probability](probability-basics.llms.md#def-probability) that the check finds no damaged file is:
>
> $$\begin{aligned}
> {\Pr\mathopen{}\left(H = 0\right)\mathclose{}}
> &= \frac{\binom{5}{0} \binom{45}{10}}{\binom{50}{10}} \\
> &\approx 0.31
> \end{aligned}
> \tag{8}$$
>
> [Figure 2](#fig-hypergeometric) shows the other probabilities. One damaged file is the most likely count. The axis names every count from 0 to 5, because the last bar is too short to see.
>
> > **NOTE:**
> >
> > Show code
> >
> > ``` downlit
> > file_count <- 50
> > damaged_count <- 5
> > check_count <- 10
> > found <- 0:5
> > found_chance <- dhyper(
> >   x = found,
> >   m = damaged_count,
> >   n = file_count - damaged_count,
> >   k = check_count
> > )
> > found_files <- tibble::tibble(
> >   damaged = found,
> >   probability = found_chance
> > )
> > damaged_label <- "Damaged files among the 10"
> > chance_label <- "Probability"
> >
> > found_files |>
> >   ggplot2::ggplot() +
> >   ggplot2::aes(
> >     x = damaged,
> >     y = probability
> >   ) +
> >   ggplot2::geom_col(fill = "#0072B2") +
> >   ggplot2::scale_x_continuous(breaks = found) +
> >   ggplot2::labs(
> >     x = damaged_label,
> >     y = chance_label
> >   ) +
> >   ggplot2::theme_minimal()
> > ```
> >
> > [![Six bars for 0 to 5 damaged files. The probabilities are 0.31, 0.43, 0.21, 0.04, and two numbers close to 0.](without-replacement_files/figure-html/unnamed-chunk-2-1.png)](without-replacement_files/figure-html/unnamed-chunk-2-1.png "Figure 2: The hypergeometric distribution for 10 draws from 50 items, 5 of them marked.")
> >
> > Figure 2: The [hypergeometric distribution](#def-hypergeometric) for 10 draws from 50 items, 5 of them marked.

> **NOTE:**
>
> **Theorem 3 (The number of marked items among draws without replacement has a hypergeometric distribution)**
>
> Let $M$ of $N$ items be marked, and [draw](#def-draw-without-replacement) $n$ items without replacement. Let $H$ be the number of marked items among the $n$. It has the [hypergeometric distribution](#def-hypergeometric) for $n$ draws from these items [\[3\]](#ref-wikipedia_hypergeometric):
>
> $${\Pr\mathopen{}\left(H = h\right)\mathclose{}} = \frac{\binom{M}{h} \binom{N - M}{n - h}}{\binom{N}{n}},
> \quad h \in {\mathopen{}\left\{0, 1, \ldots, n\right\}\mathclose{}}
> \tag{9}$$

> **NOTE:**
>
> *Proof*. A [set](https://morrison-lab.github.io/mcs/chapters/sets.html#def-set) of $n$ items can come in $n!$ orders, and each order is one of the equally likely [sequences](https://morrison-lab.github.io/mcs/chapters/functions.html#def-finite-sequence). So each of the $\binom{N}{n}$ [subsets](https://morrison-lab.github.io/mcs/chapters/subsets.html#def-subset) with $n$ items has the same [probability](probability-basics.llms.md#def-probability) [\[1\]](#ref-wikipedia_simple_random_sample).
>
> Count the subsets with exactly $h$ marked items. There are $\binom{M}{h}$ ways to choose the marked items. For each of them, there are $\binom{N - M}{n - h}$ ways to choose the other $n - h$ items from the $N - M$ that are not marked. The [product principle](https://morrison-lab.github.io/mcs/chapters/counting.html#thm-product-principle) multiplies the two numbers. [Divide](https://morrison-lab.github.io/mds/algebra-sums.html#def-quotient) the product by $\binom{N}{n}$ to get [Equation 9](#eq-marked-count).

> **NOTE:**
>
> **Example 5 (Two aces in a hand of five cards)**
>
> Deal a hand of $n = 5$ cards from $N = 52$ cards with $M = 4$ aces. [Theorem 3](#thm-marked-count) gives the [probability](probability-basics.llms.md#def-probability) of exactly two aces:
>
> $$\begin{aligned}
> {\Pr\mathopen{}\left(H = 2\right)\mathclose{}}
> &= \frac{\binom{4}{2} \binom{48}{3}}{\binom{52}{5}}
> && \text{(}\href{#thm-marked-count}{\text{Theorem~3}}\text{)} \\
> &= \frac{6 \cdot 17296}{2598960}
> && \text{(count the subsets)} \\
> &\approx 0.040
> && \text{(multiply, then divide)}
> \end{aligned}
> \tag{10}$$
>
> About one hand in $25$ has exactly two aces.

> **NOTE:**
>
> **Theorem 4 (Draws without replacement have the mean of a binomial count, and a variance that is never larger)**
>
> Let $H$ have the [hypergeometric distribution](#def-hypergeometric) for $n$ draws from $N \ge 2$ items, $M$ of them marked. Let $\pi\stackrel{\text{def}}{=}M / N$ be the share of marked items. The [mean](expectation.llms.md#def-expectation) of $H$ is $n$ times $\pi$. Its [variance](variance-covariance.llms.md#def-variance) is the variance $n \pi(1 - \pi)$ of the [binomial distribution](distributions.llms.md#def-binomial) times the factor $(N - n) / (N - 1)$ [\[3\]](#ref-wikipedia_hypergeometric):
>
> $$\begin{aligned}
> {\mathbb{E}\mathopen{}\left[H\right]\mathclose{}} &= n \pi\\
> {\operatorname{Var}\mathopen{}\left(H\right)\mathclose{}} &= n \pi(1 - \pi) \cdot\frac{N - n}{N - 1}
> \end{aligned}
> \tag{11}$$

> **NOTE:**
>
> *Proof*. The [mean](expectation.llms.md#def-expectation) and the [variance](variance-covariance.llms.md#def-variance) depend only on the [distribution](random-variables.llms.md#def-distribution). [Theorem 3](#thm-marked-count) says that $H$ can be the number of marked items among $n$ draws without replacement. Then $H = X_1 + \cdots + X_n$, where $X_i$ is $1$ if draw $i$ is marked and $0$ if it is not.
>
> **The mean.** [Theorem 1](#thm-each-draw) says that $X_i$ has the [Bernoulli distribution](random-variables.llms.md#def-bernoulli) $\operatorname{Ber}(\pi)$. Its mean is $\pi$, and [Lemma: Linearity of expectation for finite sums](expectation.llms.md#lem-linearity-finite-sum) adds the $n$ [means](expectation.llms.md#def-expectation):
>
> $${\mathbb{E}\mathopen{}\left[H\right]\mathclose{}} = n \pi
> \tag{12}$$
>
> **Two draws.** Let $i\ne j$. The product $X_iX_j$ is $1$ when both draws are marked, and $0$ otherwise. Its [mean](expectation.llms.md#def-expectation) is the [probability](probability-basics.llms.md#def-probability) that both draws are marked, which [Theorem 2](#thm-two-draws) gives. [Theorem: Alternative formula for covariance](covariance.llms.md#thm-alt-cov) subtracts the product $\pi^2$ of the two means:
>
> $$\begin{aligned}
> {\operatorname{Cov}\mathopen{}\left(X_i, X_j\right)\mathclose{}}
> &= {\Pr\mathopen{}\left(X_i= 1, \ X_j = 1\right)\mathclose{}} - \pi^2
> && \text{(covariance formula)} \\
> &= \pi\cdot\frac{M - 1}{N - 1} - \pi^2
> && \text{(}\href{#thm-two-draws}{\text{Theorem~2}}\text{)} \\
> &= \pi\cdot\frac{N (M - 1) - M (N - 1)}{N (N - 1)}
> && \text{(} \pi= M / N \text{)} \\
> &= -\frac{\pi(1 - \pi)}{N - 1}
> && \text{(} M - N = -N (1 - \pi) \text{)}
> \end{aligned}
> \tag{13}$$
>
> **The variance.** [Theorem: Variance of a linear combination](covariance-matrix.llms.md#thm-var-lincom), with every [constant](https://morrison-lab.github.io/mcs/chapters/functions.html#def-constant) equal to $1$, adds the [covariances](covariance.llms.md#def-cov) of all $n^2$ [ordered pairs](https://morrison-lab.github.io/mcs/chapters/cartesian-products.html#def-ordered-pair) of draws. In $n$ of them a draw is paired with itself, and the covariance is the [Bernoulli variance](variance-covariance.llms.md#exm-variance-bernoulli) $\pi(1 - \pi)$. The other $n (n - 1)$ have the covariance in [Equation 13](#eq-hypergeometric-covariance):
>
> $$\begin{aligned}
> {\operatorname{Var}\mathopen{}\left(H\right)\mathclose{}}
> &= n \pi(1 - \pi) - n (n - 1) \cdot\frac{\pi(1 - \pi)}{N - 1}
> && \text{(all pairs)} \\
> &= n \pi(1 - \pi) \cdot\mathopen{}\left(1 - \frac{n - 1}{N - 1}\right)\mathclose{}
> && \text{(factor out)} \\
> &= n \pi(1 - \pi) \cdot\frac{N - n}{N - 1}
> && \text{(subtract)}
> \end{aligned}
> \tag{14}$$

> **NOTE:**
>
> **Example 6 (Asking half of a small town)**
>
> A town has $N = 40$ people, and $M = 20$ of them want a new park. Ask $n = 20$ people, each [chosen at random](probability-basics.llms.md#def-random-choice). The share of people in favor is $\pi= \tfrac{1}{2}$.
>
> If the same person can be asked twice, the number of people in favor is [binomial](distributions.llms.md#def-binomial). [Theorem: Mean and variance of the binomial distribution](distributions.llms.md#thm-binomial-moments) gives the [mean](expectation.llms.md#def-expectation) $20 \cdot\tfrac{1}{2} = 10$ and the [variance](variance-covariance.llms.md#def-variance) $20 \cdot\tfrac{1}{2} \cdot\tfrac{1}{2} = 5$.
>
> If nobody can be asked twice, [Theorem 4](#thm-hypergeometric-moments) gives the same mean. The variance is $5 \cdot\tfrac{40 - 20}{40 - 1} \approx 2.6$, about half as large. [Figure 3](#fig-hypergeometric-moments) shows both [distributions](random-variables.llms.md#def-distribution).
>
> If all $40$ people are asked, the factor is $\tfrac{40 - 40}{40 - 1} = 0$: the count is $20$ for certain.
>
> > **NOTE:**
> >
> > Show code
> >
> > ``` downlit
> > town_size <- 40
> > in_favor <- 20
> > asked <- 20
> > counts <- 0:asked
> > without_chance <- dhyper(
> >   x = counts,
> >   m = in_favor,
> >   n = town_size - in_favor,
> >   k = asked
> > )
> > with_chance <- dbinom(
> >   x = counts,
> >   size = asked,
> >   prob = in_favor / town_size
> > )
> > without_rows <- tibble::tibble(
> >   count = counts,
> >   probability = without_chance,
> >   method = "without replacement"
> > )
> > with_rows <- tibble::tibble(
> >   count = counts,
> >   probability = with_chance,
> >   method = "with replacement"
> > )
> > poll_rows <- dplyr::bind_rows(without_rows, with_rows)
> > method_colors <- c("#D55E00", "#0072B2")
> > count_label <- "People in favor among the 20"
> > chance_label <- "Probability"
> >
> > poll_rows |>
> >   ggplot2::ggplot() +
> >   ggplot2::aes(
> >     x = count,
> >     y = probability,
> >     color = method,
> >     shape = method
> >   ) +
> >   ggplot2::geom_line() +
> >   ggplot2::geom_point(size = 2.2) +
> >   ggplot2::scale_color_manual(
> >     name = NULL,
> >     values = method_colors
> >   ) +
> >   ggplot2::scale_shape_discrete(name = NULL) +
> >   ggplot2::labs(
> >     x = count_label,
> >     y = chance_label
> >   ) +
> >   ggplot2::theme_minimal() +
> >   ggplot2::theme(legend.position = "bottom")
> > ```
> >
> > [![Two sets of points joined by lines, for 0 to 20 people in favor. Both are highest at 10. Without replacement the peak is 0.25, and with replacement it is 0.18, with more probability far from 10.](without-replacement_files/figure-html/unnamed-chunk-4-1.png)](without-replacement_files/figure-html/unnamed-chunk-4-1.png "Figure 3: The number of people in favor among 20 draws from a town of 40, with and without replacement.")
> >
> > Figure 3: The number of people in favor among 20 draws from a town of 40, with and without replacement.

# Definitions on this page

- [Definition 1 (Drawing without replacement)](#def-draw-without-replacement)
- [Definition 2 (Hypergeometric distribution)](#def-hypergeometric)

# References

\[1\]

Wikipedia contributors, “Simple random sample — Wikipedia, the free encyclopedia.” 2027. Available: <https://en.wikipedia.org/wiki/Simple_random_sample>

\[2\]

Wikipedia contributors, “Sampling (statistics) — Wikipedia, the free encyclopedia.” 2027. Available: <https://en.wikipedia.org/wiki/Sampling_(statistics)>

\[3\]

Wikipedia contributors, “Hypergeometric distribution — Wikipedia, the free encyclopedia.” 2027. Available: <https://en.wikipedia.org/wiki/Hypergeometric_distribution>

\[4\]

Wiktionary contributors, “Hypergeometric distribution — Wiktionary, the free dictionary.” 2027. Available: <https://en.wiktionary.org/wiki/hypergeometric_distribution>

Back to top
