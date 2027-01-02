# Random walks

Code

Published

Last modified: 2027-01-02 01:08:30 (PST)

A player wins or loses one dollar at a time, and the winnings move up and down by chance. When data arrive one at a time, the evidence for one [probability](probability-basics.llms.md#def-probability) model over another moves in the same way. Who wins in the end is a question about which of two levels comes first.

# 1 Adding up random moves

> **NOTE:**
>
> **Definition 1 (Random walk)**
>
> Let $X_1, X_2, \ldots$ be a [sequence](https://morrison-lab.github.io/mcs/chapters/functions.html#def-sequence) of [random variables](random-variables.llms.md#def-random-variable), where the first $n$ of them are [independent and identically distributed](independence.llms.md#def-iid) [for every](https://morrison-lab.github.io/mcs/chapters/predicates-quantifiers.html#def-universal-quantifier) $n$. Each variable is a move. The positions $S_0, S_1, S_2, \ldots$ are a **random walk**: the walk starts at $0$, and each position is the [sum](https://morrison-lab.github.io/mds/algebra-sums.html#def-summation) of the moves so far [\[1\]](#ref-wikipedia_random_walk), [\[2\]](#ref-wiktionary_random_walk):
>
> $$S_n \stackrel{\text{def}}{=}X_1 + \cdots + X_n, \quad S_0 \stackrel{\text{def}}{=}0
> \tag{1}$$

> **NOTE:**
>
> **Example 1 (The evidence for one coin over another is a random walk)**
>
> In [Example: Checking a fair coin after every flip](martingales.llms.md#exm-ville) two claims give a [probability](probability-basics.llms.md#def-probability) to the same coin flips. Each flip multiplies the [ratio](https://morrison-lab.github.io/mds/algebra-sums.html#def-ratio) of the two probabilities by $1.2$ for heads and by $0.8$ for tails. Take the [natural logarithm](https://morrison-lab.github.io/mds/algebra-exponentials.html#def-natural-log) of the ratio after $n$ flips, and let it be $S_n$. Each flip then adds the [logarithm](https://morrison-lab.github.io/mds/algebra-exponentials.html#def-natural-log) $\log(1.2) \approx 0.182$ or $\log(0.8) \approx -0.223$. The flips are [independent](independence.llms.md#def-indpt) and have the same [distribution](random-variables.llms.md#def-distribution). The ratio starts at $1$, and so its logarithm starts at $0$. Therefore $S_0, S_1, S_2, \ldots$ is a [random walk](#def-random-walk).
>
> [Figure 1](#fig-random-walk-evidence) shows four such walks with a fair coin, and four with a coin that shows heads with probability $0.6$.
>
> > **NOTE:**
> >
> > Show code
> >
> > ``` downlit
> > # Almost any seed shows the same pattern: this one makes the picture repeatable
> > set.seed(901)
> > flip_count <- 1000
> > walk_count <- 4
> > coins <- c(0.5, 0.6)
> > walk_numbers <- seq_len(walk_count)
> > flip_numbers <- seq_len(flip_count)
> > flip_grid <- tidyr::expand_grid(
> >   heads_probability = coins,
> >   walk = walk_numbers,
> >   flip = flip_numbers
> > )
> > draw_count <- nrow(flip_grid)
> > walks <-
> >   flip_grid |>
> >   dplyr::mutate(
> >     is_head = runif(draw_count) < heads_probability,
> >     move = dplyr::if_else(is_head, log(1.2), log(0.8))
> >   ) |>
> >   dplyr::mutate(
> >     .by = c(heads_probability, walk),
> >     position = cumsum(move)
> >   )
> > starts <-
> >   walks |>
> >   dplyr::distinct(heads_probability, walk) |>
> >   dplyr::mutate(
> >     flip = 0,
> >     position = 0
> >   )
> > all_positions <-
> >   walks |>
> >   dplyr::bind_rows(starts) |>
> >   dplyr::mutate(
> >     panel = paste("Probability of heads", heads_probability),
> >     walk = factor(walk)
> >   )
> > flip_label <- "Number of flips"
> > position_label <- "Logarithm of the ratio"
> >
> > all_positions |>
> >   ggplot2::ggplot() +
> >   ggplot2::aes(
> >     x = flip,
> >     y = position,
> >     group = walk
> >   ) +
> >   ggplot2::geom_hline(
> >     yintercept = 0,
> >     linetype = "dashed"
> >   ) +
> >   ggplot2::geom_line(color = "#0072B2") +
> >   ggplot2::facet_wrap(ggplot2::vars(panel)) +
> >   ggplot2::labs(
> >     x = flip_label,
> >     y = position_label
> >   ) +
> >   ggplot2::theme_minimal()
> > ```
> >
> > [![Two panels with four jagged lines each, against the number of flips from 0 to 1000. All lines start at 0. With the fair coin they drift down. With the coin that shows heads with probability 0.6 they drift up.](random-walks_files/figure-html/unnamed-chunk-1-1.png)](random-walks_files/figure-html/unnamed-chunk-1-1.png "Figure 1: Simulated random walks of the logarithm of the ratio, four for each coin.")
> >
> > Figure 1: Simulated [random walks](#def-random-walk) of the [logarithm](https://morrison-lab.github.io/mds/algebra-exponentials.html#def-natural-log) of the [ratio](https://morrison-lab.github.io/mds/algebra-sums.html#def-ratio), four for each coin.

> **NOTE:**
>
> **Definition 2 (Simple random walk)**
>
> Let $p \in (0, 1)$. A [random walk](#def-random-walk) is a **simple random walk** if each move $X_i$ goes up by $1$ with [probability](probability-basics.llms.md#def-probability) $p$, and down by $1$ otherwise [\[1\]](#ref-wikipedia_random_walk), [\[3, Sec. 7\]](#ref-billingsley1995probability):
>
> $$\begin{aligned}
> {\Pr\mathopen{}\left(X_i= 1\right)\mathclose{}} &\stackrel{\text{def}}{=}p \\
> {\Pr\mathopen{}\left(X_i= -1\right)\mathclose{}} &\stackrel{\text{def}}{=}1 - p
> \end{aligned}
> \tag{2}$$

> **NOTE:**
>
> **Example 2 (Betting one dollar on each flip)**
>
> A player bets one dollar on heads at each flip of a fair coin. The winnings $S_n$ after $n$ flips are a [simple random walk](#def-simple-random-walk) with $p = \tfrac{1}{2}$. The flips heads, heads, tails, heads give the walk in [Figure 2](#fig-simple-random-walk).
>
> After two flips the winnings are $0$ if one flip is heads and the other is tails. Two of the four equally likely [outcomes](probability-basics.llms.md#def-experiment-outcome) have one of each, so the [probability](probability-basics.llms.md#def-probability) of winnings of $0$ after two flips is $\tfrac{1}{2}$.
>
> > **NOTE:**
> >
> > Show code
> >
> > ``` downlit
> > moves <- c(1, 1, -1, 1)
> > winnings <- cumsum(moves)
> > flip_steps <- 0:4
> > positions <- c(0, winnings)
> > bets <- tibble::tibble(
> >   flip = flip_steps,
> >   position = positions
> > )
> > flip_label <- "Number of flips"
> > winnings_label <- "Winnings (dollars)"
> >
> > bets |>
> >   ggplot2::ggplot() +
> >   ggplot2::aes(
> >     x = flip,
> >     y = position
> >   ) +
> >   ggplot2::geom_line(color = "#0072B2") +
> >   ggplot2::geom_point(
> >     color = "#0072B2",
> >     size = 2.5
> >   ) +
> >   ggplot2::labs(
> >     x = flip_label,
> >     y = winnings_label
> >   ) +
> >   ggplot2::theme_minimal()
> > ```
> >
> > [![Points joined by lines, for 0 to 4 flips. The winnings are 0, 1, 2, 1, and 2 dollars.](random-walks_files/figure-html/unnamed-chunk-3-1.png)](random-walks_files/figure-html/unnamed-chunk-3-1.png "Figure 2: The winnings after the flips heads, heads, tails, heads.")
> >
> > Figure 2: The winnings after the flips heads, heads, tails, heads.

> **NOTE:**
>
> *Remark 1* (Some texts keep the name for equal chances).
>
> Some texts call a [random walk](#def-random-walk) simple only if $p = \tfrac{1}{2}$ [\[1\]](#ref-wikipedia_random_walk). Here the name covers every $p$ in $(0, 1)$.

# 2 Reaching one of two levels

> **NOTE:**
>
> **Exercise 1 (Playing until one player has all the money)**
>
> Ann has 2 dollars and Bob has 3 dollars. They flip a fair coin again and again. Heads moves one dollar from Bob to Ann, and tails moves one dollar from Ann to Bob. They stop when one of them has all 5 dollars.
>
> What is the [probability](probability-basics.llms.md#def-probability) that Ann gets all the money?

> **NOTE:**
>
> *Solution 1*.
>
> Let $h(m)$ be the [probability](probability-basics.llms.md#def-probability) that Ann gets all the money when she has $m$ dollars now. With no money she has lost, so $h(0) = 0$. With 5 dollars she has won, so $h(5) = 1$.
>
> For $m$ from $1$ to $4$, the next flip gives her $m + 1$ or $m - 1$ dollars with probability $\tfrac{1}{2}$ each:
>
> $$h(m) = \tfrac{1}{2} \, h(m + 1) + \tfrac{1}{2} \, h(m - 1)
> \tag{3}$$
>
> Multiply by $2$, and subtract $h(m) + h(m - 1)$ from both sides:
>
> $$h(m) - h(m - 1) = h(m + 1) - h(m)
> \tag{4}$$
>
> So each dollar adds the same number to $h$. Five dollars add $1$, so one dollar adds $\tfrac{1}{5}$. Ann has two dollars, and her probability is $h(2) = \tfrac{2}{5}$.

> **NOTE:**
>
> **Theorem 1 (The expected time for a simple random walk to reach one of two levels is less than infinity)**
>
> Let $S_0, S_1, \ldots$ be a [simple random walk](#def-simple-random-walk) that moves up with [probability](probability-basics.llms.md#def-probability) $p$. Let $a$ and $b$ be [positive integers](https://morrison-lab.github.io/mcs/chapters/sets.html#def-positive-integer). Let $T$ be the first time at which the walk is at $-a$ or at $b$, or $\infty$ if it never is. Then $T$ is less than infinity with probability $1$, and its [expectation](expectation.llms.md#def-expectation) ${\mathbb{E}\mathopen{}\left[T\right]\mathclose{}}$ is at most the number $(a + b) / p^{a + b}$:
>
> $$\begin{aligned}
> {\mathbb{E}\mathopen{}\left[T\right]\mathclose{}} &\le \frac{a + b}{p^{a + b}} \\
> &< \infty
> \end{aligned}
> \tag{5}$$

> **NOTE:**
>
> *Proof*. Let $m \stackrel{\text{def}}{=}a + b$. Cut the moves into stretches of $m$ moves each. All the moves of one stretch go up with [probability](probability-basics.llms.md#def-probability) $p^m$, because the moves are [independent](independence.llms.md#def-indpt).
>
> Suppose that the walk is between the two levels when a stretch starts. Its position is then more than $-a$. If the whole stretch goes up, the walk moves up by $a + b$, so it is at $b$ at some time in the stretch.
>
> If $T > k m$, the walk is between the levels at the start of each of the first $k$ stretches, and it does not reach $b$ in them. So none of these stretches goes up as a whole. The stretches have no moves in common, so they are [independent](independence.llms.md#def-indpt) too:
>
> $${\Pr\mathopen{}\left(T > k m\right)\mathclose{}} \le (1 - p^m)^k
> \tag{6}$$
>
> The right side [converges to](https://morrison-lab.github.io/mds/algebra-polynomials.html#def-sequence-limit) $0$ as $k$ grows, and ${\Pr\mathopen{}\left(T = \infty\right)\mathclose{}}$ is never more than the left side. So $T$ is less than infinity with probability $1$.
>
> [Theorem: The expectation of a count is the sum of the probabilities that it is at least 1, at least 2, and so on](fubini-tonelli.llms.md#thm-mean-tail-sum) therefore applies to $T$. It says that ${\mathbb{E}\mathopen{}\left[T\right]\mathclose{}}$ is the [infinite sum](https://morrison-lab.github.io/mds/algebra-polynomials.html#def-infinite-sum) of the probabilities ${\Pr\mathopen{}\left(T \ge i\right)\mathclose{}}$. Take the terms in groups of $m$. In the group for $k$, each $i$ is more than $k m$, so each of its $m$ terms is at most ${\Pr\mathopen{}\left(T > k m\right)\mathclose{}}$:
>
> $$\begin{aligned}
> {\mathbb{E}\mathopen{}\left[T\right]\mathclose{}}
> &\le \sum_{k = 0}^{\infty} m \cdot{\Pr\mathopen{}\left(T > k m\right)\mathclose{}}
> && \text{(groups of } m \text{ terms)} \\
> &\le m \sum_{k = 0}^{\infty} (1 - p^m)^k
> && \text{(}\href{#eq-walk-leaves-blocks}{\text{Equation~6}}\text{)} \\
> &= \frac{m}{p^m}
> && \text{(geometric series)}
> \end{aligned}
> \tag{7}$$
>
> The last equality is the value of a [geometric series](https://morrison-lab.github.io/mds/algebra-power-series.html#thm-geometric-series). So the [expectation](expectation.llms.md#def-expectation) ${\mathbb{E}\mathopen{}\left[T\right]\mathclose{}}$ is less than infinity.

> **NOTE:**
>
> **Example 3 (The game of Ann and Bob ends)**
>
> In [Exercise 1](#exr-all-the-money), let $S_n$ be what Ann has won after $n$ flips. It is a [simple random walk](#def-simple-random-walk) that moves up with [probability](probability-basics.llms.md#def-probability) $\tfrac{1}{2}$. The game ends when $S_n$ is at $-2$ or at $3$. [Theorem 1](#thm-walk-leaves) says that the game ends with probability $1$. The [expected](expectation.llms.md#def-expectation) number of flips ${\mathbb{E}\mathopen{}\left[T\right]\mathclose{}}$ is at most $160$:
>
> $$\begin{aligned}
> {\mathbb{E}\mathopen{}\left[T\right]\mathclose{}}
> &\le \frac{2 + 3}{(1/2)^5}
> && \text{(}\href{#thm-walk-leaves}{\text{Theorem~1}}\text{)} \\
> &= 160
> && \text{(} 5 \cdot 32 \text{)}
> \end{aligned}
> \tag{8}$$
>
> The true number is much smaller, because most games end long before five heads come one after another.

> **NOTE:**
>
> **Theorem 2 (With equal chances up and down, the probability of reaching a level first is the distance to the other level divided by the distance between the two)**
>
> Let $S_0, S_1, \ldots$ be a [simple random walk](#def-simple-random-walk) that moves up with [probability](probability-basics.llms.md#def-probability) $\tfrac{1}{2}$. Let $a$ and $b$ be [positive integers](https://morrison-lab.github.io/mcs/chapters/sets.html#def-positive-integer), and let $T$ be the first time at which the walk is at $-a$ or at $b$. The [probability](probability-basics.llms.md#def-probability) ${\Pr\mathopen{}\left(S_T = b\right)\mathclose{}}$ that it reaches $b$ first is $a$ divided by $a + b$ [\[1\]](#ref-wikipedia_random_walk), [\[3, Sec. 7\]](#ref-billingsley1995probability):
>
> $${\Pr\mathopen{}\left(S_T = b\right)\mathclose{}} = \frac{a}{a + b}
> \tag{9}$$
>
> The probability ${\Pr\mathopen{}\left(S_T = -a\right)\mathclose{}}$ that it reaches $-a$ first is $b$ divided by $a + b$.

> **NOTE:**
>
> *Proof*. For each $i$, the first $i$ moves decide whether $T = i$, so $T$ is a [stopping time](martingales.llms.md#def-stopping-time). [Theorem 1](#thm-walk-leaves) says that its [expectation](expectation.llms.md#def-expectation) is less than infinity. A move is $1$ or $-1$ with equal [probabilities](probability-basics.llms.md#def-probability), so its expectation is $0$. [Theorem: Wald’s identity: the expectation of a randomly stopped sum is the expected number of terms times the expectation of one term](martingales.llms.md#thm-wald) says that the [expectation of](expectation.llms.md#def-expectation) $S_T$ is ${\mathbb{E}\mathopen{}\left[T\right]\mathclose{}}$ times this number, which is $0$ too.
>
> With probability $1$ the value of $S_T$ is $b$ or $-a$:
>
> $$b \cdot{\Pr\mathopen{}\left(S_T = b\right)\mathclose{}} - a \cdot\mathopen{}\left(1 - {\Pr\mathopen{}\left(S_T = b\right)\mathclose{}}\right)\mathclose{} = 0
> \tag{10}$$
>
> Put the two terms with ${\Pr\mathopen{}\left(S_T = b\right)\mathclose{}}$ together: $a + b$ times this probability is $a$, which is [Equation 9](#eq-fair-walk-levels). The other probability is $1 - \tfrac{a}{a + b} = \tfrac{b}{a + b}$.

> **NOTE:**
>
> **Example 4 (A player with more money wins more often)**
>
> In [Exercise 1](#exr-all-the-money) Ann can lose 2 dollars and can win 3 dollars. [Theorem 2](#thm-fair-walk-levels) with $a = 2$ and $b = 3$ gives her the [probability](probability-basics.llms.md#def-probability) $\tfrac{2}{5}$ of getting all the money, as in [Solution 1](#sol-all-the-money).
>
> Against a casino with $98$ dollars for her $2$, the probability is only $\tfrac{2}{100}$, even though each flip is fair.

> **NOTE:**
>
> **Theorem 3 (With equal chances up and down, the expected time to reach one of two levels is the product of their distances from the start)**
>
> Let $S_0, S_1, \ldots$ be a [simple random walk](#def-simple-random-walk) that moves up with [probability](probability-basics.llms.md#def-probability) $\tfrac{1}{2}$. Let $a$ and $b$ be [positive integers](https://morrison-lab.github.io/mcs/chapters/sets.html#def-positive-integer), and let $T$ be the first time at which the walk is at $-a$ or at $b$. The [expectation](expectation.llms.md#def-expectation) ${\mathbb{E}\mathopen{}\left[T\right]\mathclose{}}$ is $a$ times $b$ [\[1\]](#ref-wikipedia_random_walk):
>
> $${\mathbb{E}\mathopen{}\left[T\right]\mathclose{}} = a b
> \tag{11}$$

> **NOTE:**
>
> *Proof*. **A [martingale](martingales.llms.md#def-martingale).** Let $M_{n} \stackrel{\text{def}}{=}S_n^2 - n$. The [square](https://morrison-lab.github.io/mds/algebra-basics.html#def-power) of a move is always $1$. Given the first $i- 1$ moves, the position $S_{i- 1}$ is known, and the next move still has the [expectation](expectation.llms.md#def-expectation) $0$:
>
> $$\begin{aligned}
> &{{\mathbb{E}\mathopen{}\left[S_i^2 \mid X_1, \ldots, X_{i- 1}\right]\mathclose{}}} \\
> &= {{\mathbb{E}\mathopen{}\left[S_{i- 1}^2 + 2 S_{i- 1} X_i+ X_i^2 \mid X_1, \ldots, X_{i- 1}\right]\mathclose{}}}
> && \text{(multiply out)} \\
> &= S_{i- 1}^2 + 2 S_{i- 1} \cdot 0 + 1
> && \text{(linearity)}
> \end{aligned}
> \tag{12}$$
>
> Subtract $i$ from both sides: given the earlier moves, $M_{i}$ has the expectation $M_{i- 1}$. Its [absolute value](https://morrison-lab.github.io/mds/algebra-basics.html#def-absolute-value) is never more than $i^2 + i$. So $M_{0}, M_{1}, \ldots$ is a martingale with $M_{0} = 0$.
>
> **Stopping at time** $n$ at the latest. Let $n$ be a [positive integer](https://morrison-lab.github.io/mcs/chapters/sets.html#def-positive-integer), and let $T_n$ be the smaller of $T$ and $n$. For each $i$, the first $i$ moves decide whether $T_n = i$, so $T_n$ is a [stopping time](martingales.llms.md#def-stopping-time). It is never larger than $n$, so [Theorem: Optional stopping theorem: a martingale has the same mean at every bounded stopping time](martingales.llms.md#thm-optional-stopping) says that $M_{T_n}$ has the expectation $0$:
>
> $${\mathbb{E}\mathopen{}\left[T_n\right]\mathclose{}} = {\mathbb{E}\mathopen{}\left[S_{T_n}^2\right]\mathclose{}}
> \tag{13}$$
>
> **Larger and larger** $n$. $T_n$ and $T$ are equal unless $T > n$. Both $S_{T_n}^2$ and $S_T^2$ are at most $(a + b)^2$, so their expectations differ by at most $(a + b)^2 \cdot{\Pr\mathopen{}\left(T > n\right)\mathclose{}}$. [Theorem 1](#thm-walk-leaves) says that ${\mathbb{E}\mathopen{}\left[T\right]\mathclose{}}$ is less than infinity, and [Theorem: The expectation of a count is the sum of the probabilities that it is at least 1, at least 2, and so on](fubini-tonelli.llms.md#thm-mean-tail-sum) says that the [probabilities](probability-basics.llms.md#def-probability) ${\Pr\mathopen{}\left(T \ge i\right)\mathclose{}}$ have the [infinite sum](https://morrison-lab.github.io/mds/algebra-polynomials.html#def-infinite-sum) ${\mathbb{E}\mathopen{}\left[T\right]\mathclose{}}$. So these probabilities [converge to](https://morrison-lab.github.io/mds/algebra-polynomials.html#def-sequence-limit) $0$ as $i$ grows, and so does $(a + b)^2 \cdot{\Pr\mathopen{}\left(T > n\right)\mathclose{}}$. The [expectation](expectation.llms.md#def-expectation) ${\mathbb{E}\mathopen{}\left[T_n\right]\mathclose{}}$ is the [sum](https://morrison-lab.github.io/mds/algebra-sums.html#def-summation) of the first $n$ of them, so it [converges to](https://morrison-lab.github.io/mds/algebra-polynomials.html#def-sequence-limit) ${\mathbb{E}\mathopen{}\left[T\right]\mathclose{}}$. So [Equation 13](#eq-fair-walk-time-stopped) becomes an equation for $T$ itself:
>
> $$\begin{aligned}
> {\mathbb{E}\mathopen{}\left[T\right]\mathclose{}}
> &= {\mathbb{E}\mathopen{}\left[S_T^2\right]\mathclose{}}
> && \text{(larger and larger } n \text{)} \\
> &= b^2 \cdot\frac{a}{a + b} + a^2 \cdot\frac{b}{a + b}
> && \text{(}\href{#thm-fair-walk-levels}{\text{Theorem~2}}\text{)} \\
> &= \frac{a b \, (b + a)}{a + b}
> && \text{(factor out } a b \text{)} \\
> &= a b
> && \text{(cancel)}
> \end{aligned}
> \tag{14}$$

> **NOTE:**
>
> **Example 5 (A game of 2 dollars against 3 dollars takes 6 flips on average)**
>
> In [Exercise 1](#exr-all-the-money) the levels are 2 and 3 dollars away. [Theorem 3](#thm-fair-walk-time) gives the [expected](expectation.llms.md#def-expectation) number of flips ${\mathbb{E}\mathopen{}\left[T\right]\mathclose{}}$:
>
> $$\begin{aligned}
> {\mathbb{E}\mathopen{}\left[T\right]\mathclose{}}
> &= 2 \cdot 3
> && \text{(}\href{#thm-fair-walk-time}{\text{Theorem~3}}\text{)} \\
> &= 6
> && \text{(multiply)}
> \end{aligned}
> \tag{15}$$
>
> [Figure 3](#fig-fair-walk-time) shows the [probability](probability-basics.llms.md#def-probability) that the game needs at least a given number of flips. [Theorem: The expectation of a count is the sum of the probabilities that it is at least 1, at least 2, and so on](fubini-tonelli.llms.md#thm-mean-tail-sum) says that the heights of all the bars add up to $6$, with the small bars after $25$ flips that the figure leaves out. Half of the games need at least $5$ flips, and about $5$ in $100$ need more than $15$.
>
> A game can have a long expected time even though most games are short. With 1 dollar against $99$, half of the games end at the first flip, but the expected number of flips is $99$.
>
> > **NOTE:**
> >
> > Show code
> >
> > ``` downlit
> > most_flips <- 400
> > positions <- -2:3
> > is_inside <- positions > -2 & positions < 3
> > inside <- as.numeric(positions == 0)
> > at_least <- numeric(most_flips)
> > for (flip in seq_len(most_flips)) {
> >   at_least[flip] <- sum(inside)
> >   from_below <- dplyr::lag(inside, default = 0)
> >   from_above <- dplyr::lead(inside, default = 0)
> >   inside <- is_inside * (from_below + from_above) / 2
> > }
> > flip_numbers <- seq_len(most_flips)
> > game_lengths <- tibble::tibble(
> >   flips = flip_numbers,
> >   probability = at_least
> > )
> > flips_label <- "Number of flips"
> > tail_label <- "Probability of at least this many"
> >
> > game_lengths |>
> >   dplyr::filter(flips <= 25) |>
> >   ggplot2::ggplot() +
> >   ggplot2::aes(
> >     x = flips,
> >     y = probability
> >   ) +
> >   ggplot2::geom_col(fill = "#0072B2") +
> >   ggplot2::labs(
> >     x = flips_label,
> >     y = tail_label
> >   ) +
> >   ggplot2::theme_minimal()
> > ```
> >
> > [![Bars for the probability that at least a given number of flips is needed, for 1 to 25 flips. The first two bars have height 1, the third 0.75, the fifth about 0.5, and the bars after 20 are close to 0.](random-walks_files/figure-html/unnamed-chunk-4-1.png)](random-walks_files/figure-html/unnamed-chunk-4-1.png "Figure 3: The probability that the game of Ann and Bob needs at least a given number of flips.")
> >
> > Figure 3: The [probability](probability-basics.llms.md#def-probability) that the game of Ann and Bob needs at least a given number of flips.

# 3 Further reading

- Section 7 of Billingsley [\[3\]](#ref-billingsley1995probability) finds the [probability](probability-basics.llms.md#def-probability) that a gambler loses all the money, which it calls the problem of the gambler’s ruin. It also covers a coin that is not fair.

# Definitions on this page

- [Definition 1 (Random walk)](#def-random-walk)
- [Definition 2 (Simple random walk)](#def-simple-random-walk)

# References

\[1\]

Wikipedia contributors, “Random walk — Wikipedia, the free encyclopedia.” 2027. Available: <https://en.wikipedia.org/wiki/Random_walk>

\[2\]

Wiktionary contributors, “Random walk — Wiktionary, the free dictionary.” 2027. Available: <https://en.wiktionary.org/wiki/random_walk>

\[3\]

P. Billingsley, *Probability and measure*, 3rd ed. in Wiley series in probability and mathematical statistics. New York: Wiley, 1995.

Back to top
