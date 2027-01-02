# Random walks

Code

Published

Last modified: 2027-01-02 06:52:12 (PST)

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

# 3 A walk that leans one way

> **NOTE:**
>
> **Exercise 2 (The mean of a power of the winnings after one flip)**
>
> Ann wins one dollar from Bob for heads, and she loses one dollar for tails. The coin shows heads with [probability](probability-basics.llms.md#def-probability) $\tfrac{2}{3}$. Let $S_1$ be what Ann has won after one flip.
>
> What is the [expectation of](expectation.llms.md#def-expectation) $\mathopen{}\left(\tfrac{1}{2}\right)\mathclose{}^{S_1}$?

> **NOTE:**
>
> *Solution 2*.
>
> For heads $S_1$ is $1$, and the [power](https://morrison-lab.github.io/mds/algebra-basics.html#def-power) is $\tfrac{1}{2}$. For tails $S_1$ is $-1$, and the power is $2$:
>
> $$\begin{aligned}
> {\mathbb{E}\mathopen{}\left[\mathopen{}\left(\tfrac{1}{2}\right)\mathclose{}^{S_1}\right]\mathclose{}}
> &= \tfrac{2}{3} \cdot\tfrac{1}{2} + \tfrac{1}{3} \cdot 2
> && \text{(two outcomes)} \\
> &= 1
> && \text{(add)}
> \end{aligned}
> \tag{16}$$
>
> Before the flip the power is $\mathopen{}\left(\tfrac{1}{2}\right)\mathclose{}^0$, which is $1$ too. The winnings tend to go up, but the mean of this power stays at $1$.

> **NOTE:**
>
> **Theorem 4 (The odds of a move down, raised to the position of a simple random walk, are a martingale)**
>
> Let $S_0, S_1, \ldots$ be a [simple random walk](#def-simple-random-walk) that moves up with [probability](probability-basics.llms.md#def-probability) $p$. Let $\omega\stackrel{\text{def}}{=}(1 - p) / p$ be the [odds](probability-basics.llms.md#def-odds) of a move down. The [powers](https://morrison-lab.github.io/mds/algebra-basics.html#def-power) $\omega^{S_0}, \omega^{S_1}, \ldots$ are a [martingale](martingales.llms.md#def-martingale) for the moves $X_1, X_2, \ldots$ of the walk: given the earlier moves, the [mean](expectation.llms.md#def-expectation) of $\omega^{S_i}$ is $\omega^{S_{i- 1}}$:
>
> $${{\mathbb{E}\mathopen{}\left[\omega^{S_i} \mid X_1, \ldots, X_{i- 1}\right]\mathclose{}}} = \omega^{S_{i- 1}}
> \tag{17}$$

> **NOTE:**
>
> *Proof*. Given the first $i$ moves, the [power](https://morrison-lab.github.io/mds/algebra-basics.html#def-power) $\omega^{S_i}$ is known. It is positive, and it is at most the larger of $\omega^i$ and $\omega^{-i}$, so its [mean](expectation.llms.md#def-expectation) is less than infinity.
>
> Move $i$ multiplies $\omega^{S_{i- 1}}$ by $\omega$ with [probability](probability-basics.llms.md#def-probability) $p$, and by $1 / \omega$ with probability $1 - p$. It is [independent](independence.llms.md#def-indpt) of the earlier moves:
>
> $$\begin{aligned}
> &{{\mathbb{E}\mathopen{}\left[\omega^{S_i} \mid X_1, \ldots, X_{i- 1}\right]\mathclose{}}} \\
> &= \omega^{S_{i- 1}} \cdot\mathopen{}\left(p \cdot\omega+ (1 - p) \cdot\frac{1}{\omega}\right)\mathclose{}
> && \text{(two outcomes)} \\
> &= \omega^{S_{i- 1}} \cdot\mathopen{}\left((1 - p) + p\right)\mathclose{}
> && \text{(put in } \omega\text{)} \\
> &= \omega^{S_{i- 1}}
> && \text{(add)}
> \end{aligned}
> \tag{18}$$

> **NOTE:**
>
> **Example 6 (The martingale compares a coin with its mirror image)**
>
> A coin shows heads with [probability](probability-basics.llms.md#def-probability) $\tfrac{1}{3}$. A friend says that heads and tails are the other way round, and that the coin shows heads with probability $\tfrac{2}{3}$.
>
> Both claims give a probability to the first $n$ flips. Take the [ratio](https://morrison-lab.github.io/mds/algebra-sums.html#def-ratio) of the friend’s probability to the true one. Each heads multiplies the ratio by $\tfrac{2}{3} / \tfrac{1}{3} = 2$, and each tails multiplies it by $\tfrac{1}{3} / \tfrac{2}{3} = \tfrac{1}{2}$. Let $S_n$ be the number of heads minus the number of tails. The ratio is then $2^{S_n}$.
>
> The [odds](probability-basics.llms.md#def-odds) of tails are $\tfrac{2}{3} / \tfrac{1}{3}$, which is $2$ as well. So the ratio is the [martingale](martingales.llms.md#def-martingale) of [Theorem 4](#thm-odds-martingale).

> **NOTE:**
>
> **Theorem 5 (With unequal chances up and down, powers of the odds of a move down give the probability of reaching a level first)**
>
> Let $S_0, S_1, \ldots$ be a [simple random walk](#def-simple-random-walk) that moves up with [probability](probability-basics.llms.md#def-probability) $p \ne \tfrac{1}{2}$. Let $\omega\stackrel{\text{def}}{=}(1 - p) / p$ be the [odds](probability-basics.llms.md#def-odds) of a move down. Let $a$ and $b$ be [positive integers](https://morrison-lab.github.io/mcs/chapters/sets.html#def-positive-integer), and let $T$ be the first time at which the walk is at $-a$ or at $b$. The probability ${\Pr\mathopen{}\left(S_T = b\right)\mathclose{}}$ that it reaches $b$ first is $1 - \omega^a$ divided by $1 - \omega^{a + b}$ [\[3, Sec. 7\]](#ref-billingsley1995probability):
>
> $${\Pr\mathopen{}\left(S_T = b\right)\mathclose{}} = \frac{1 - \omega^a}{1 - \omega^{a + b}}
> \tag{19}$$

> **NOTE:**
>
> *Proof*. **Stopping at time** $n$ at the latest. Let $n$ be a [positive integer](https://morrison-lab.github.io/mcs/chapters/sets.html#def-positive-integer), and let $T_n$ be the smaller of $T$ and $n$. For each $i$, the first $i$ moves decide whether $T_n = i$, so $T_n$ is a [stopping time](martingales.llms.md#def-stopping-time). It is never larger than $n$. [Theorem 4](#thm-odds-martingale) gives a [martingale](martingales.llms.md#def-martingale) that starts at $\omega^0 = 1$, so [Theorem: Optional stopping theorem: a martingale has the same mean at every bounded stopping time](martingales.llms.md#thm-optional-stopping) says that its [mean](expectation.llms.md#def-expectation) at the time $T_n$ is $1$:
>
> $${\mathbb{E}\mathopen{}\left[\omega^{S_{T_n}}\right]\mathclose{}} = 1
> \tag{20}$$
>
> **Larger and larger** $n$. Up to the time $T$ the walk stays between $-a$ and $b$. So $\omega^{S_{T_n}}$ and $\omega^{S_T}$ are positive, and they are at most the larger of $\omega^{-a}$ and $\omega^b$. They are equal unless $T > n$, so their [expectations](expectation.llms.md#def-expectation) differ by at most this larger number times ${\Pr\mathopen{}\left(T > n\right)\mathclose{}}$. [Theorem 1](#thm-walk-leaves) says that ${\mathbb{E}\mathopen{}\left[T\right]\mathclose{}}$ is less than infinity, and [Theorem: The expectation of a count is the sum of the probabilities that it is at least 1, at least 2, and so on](fubini-tonelli.llms.md#thm-mean-tail-sum) says that the [probabilities](probability-basics.llms.md#def-probability) ${\Pr\mathopen{}\left(T \ge i\right)\mathclose{}}$ have the [infinite sum](https://morrison-lab.github.io/mds/algebra-polynomials.html#def-infinite-sum) ${\mathbb{E}\mathopen{}\left[T\right]\mathclose{}}$. So ${\Pr\mathopen{}\left(T > n\right)\mathclose{}}$ [converges to](https://morrison-lab.github.io/mds/algebra-polynomials.html#def-sequence-limit) $0$ as $n$ grows, and $\omega^{S_T}$ has the expectation $1$ too.
>
> **The probability.** With probability $1$ the value of $S_T$ is $b$ or $-a$:
>
> $$\omega^b \cdot{\Pr\mathopen{}\left(S_T = b\right)\mathclose{}} + \omega^{-a} \cdot\mathopen{}\left(1 - {\Pr\mathopen{}\left(S_T = b\right)\mathclose{}}\right)\mathclose{} = 1
> \tag{21}$$
>
> Multiply by $\omega^a$:
>
> $$\omega^{a + b} \cdot{\Pr\mathopen{}\left(S_T = b\right)\mathclose{}} + 1 - {\Pr\mathopen{}\left(S_T = b\right)\mathclose{}} = \omega^a
> \tag{22}$$
>
> Put the two terms with ${\Pr\mathopen{}\left(S_T = b\right)\mathclose{}}$ together: $1 - \omega^{a + b}$ times this probability is $1 - \omega^a$. The number $\omega$ is positive, and it is not $1$ because $p$ is not $\tfrac{1}{2}$. So $1 - \omega^{a + b}$ is not $0$, and dividing by it gives [Equation 19](#eq-unfair-walk-levels).

> **NOTE:**
>
> **Example 7 (A small disadvantage decides a long game)**
>
> **Ann and Bob.** Ann has 2 dollars and Bob has 3 dollars, as in [Exercise 1](#exr-all-the-money), but now the coin shows heads with [probability](probability-basics.llms.md#def-probability) $\tfrac{2}{3}$. The [odds](probability-basics.llms.md#def-odds) of a loss are $\omega= \tfrac{1}{2}$. [Theorem 5](#thm-unfair-walk-levels) gives her the probability of getting all the money:
>
> $$\begin{aligned}
> \frac{1 - (1/2)^2}{1 - (1/2)^5}
> &= \frac{24}{31} \\
> &\approx 0.77
> \end{aligned}
> \tag{23}$$
>
> With a fair coin it is $\tfrac{2}{5}$.
>
> **A casino.** A bet of one dollar on red at an American roulette wheel wins with probability $\tfrac{18}{38}$ [\[3, Sec. 7\]](#ref-billingsley1995probability), so $\omega= \tfrac{20}{18}$. A player starts with some money, and stops when it is doubled or gone. Both levels are then equally far away. With $a = b$, [Equation 19](#eq-unfair-walk-levels) is:
>
> $$\begin{aligned}
> \frac{1 - \omega^a}{1 - \omega^{2 a}}
> &= \frac{1 - \omega^a}{(1 - \omega^a) (1 + \omega^a)}
> && \text{(factor)} \\
> &= \frac{1}{1 + \omega^a}
> && \text{(cancel)}
> \end{aligned}
> \tag{24}$$
>
> The probability of doubling the money is:
>
> - $0.47$ with $1$ dollar
> - $0.11$ with $20$ dollars
> - $0.00003$ with $100$ dollars
>
> [Figure 4](#fig-unfair-walk-levels) shows this probability for other chances of winning one bet. With more money the game is longer, and the curve is steeper.
>
> > **NOTE:**
> >
> > Show code
> >
> > ``` downlit
> > win_chances <- seq(0.4, 0.6, by = 0.001)
> > start_money <- c(1, 20, 100)
> > doubling_grid <- tidyr::expand_grid(
> >   win_chance = win_chances,
> >   money = start_money
> > )
> > doubling <-
> >   doubling_grid |>
> >   dplyr::mutate(
> >     loss_odds = (1 - win_chance) / win_chance,
> >     probability = 1 / (1 + loss_odds^money),
> >     dollars = factor(money)
> >   )
> > money_colors <- c("#0072B2", "#009E73", "#D55E00")
> > chance_label <- "Probability of winning one bet"
> > doubling_label <- "Probability of doubling the money"
> > dollars_label <- "Dollars at the start"
> >
> > doubling |>
> >   ggplot2::ggplot() +
> >   ggplot2::aes(
> >     x = win_chance,
> >     y = probability,
> >     color = dollars,
> >     linetype = dollars
> >   ) +
> >   ggplot2::geom_line(linewidth = 0.9) +
> >   ggplot2::scale_color_manual(
> >     name = dollars_label,
> >     values = money_colors
> >   ) +
> >   ggplot2::scale_linetype_discrete(name = dollars_label) +
> >   ggplot2::labs(
> >     x = chance_label,
> >     y = doubling_label
> >   ) +
> >   ggplot2::theme_minimal() +
> >   ggplot2::theme(legend.position = "bottom")
> > ```
> >
> > [![Three rising curves of the probability of doubling the money, against the probability of winning one bet from 0.4 to 0.6. All pass through one half at 0.5. The curve for 1 dollar is almost a straight line. The curve for 20 dollars is steeper, and the one for 100 dollars jumps from near 0 to near 1 between 0.48 and 0.52.](random-walks_files/figure-html/unnamed-chunk-6-1.png)](random-walks_files/figure-html/unnamed-chunk-6-1.png "Figure 4: The probability of doubling the money with bets of one dollar.")
> >
> > Figure 4: The [probability](probability-basics.llms.md#def-probability) of doubling the money with bets of one dollar.

> **NOTE:**
>
> **Theorem 6 (With unequal chances up and down, the expected time to reach one of two levels is the expected final position divided by the expected move)**
>
> Let $S_0, S_1, \ldots$ be a [simple random walk](#def-simple-random-walk) that moves up with [probability](probability-basics.llms.md#def-probability) $p \ne \tfrac{1}{2}$. Let $a$ and $b$ be [positive integers](https://morrison-lab.github.io/mcs/chapters/sets.html#def-positive-integer), and let $T$ be the first time at which the walk is at $-a$ or at $b$. The [expectation](expectation.llms.md#def-expectation) ${\mathbb{E}\mathopen{}\left[T\right]\mathclose{}}$ is the [expectation of](expectation.llms.md#def-expectation) the final position $S_T$ divided by $2 p - 1$:
>
> $${\mathbb{E}\mathopen{}\left[T\right]\mathclose{}} = \frac{b \cdot{\Pr\mathopen{}\left(S_T = b\right)\mathclose{}} - a \cdot{\Pr\mathopen{}\left(S_T = -a\right)\mathclose{}}}{2 p - 1}
> \tag{25}$$

> **NOTE:**
>
> *Proof*. A move is $1$ with [probability](probability-basics.llms.md#def-probability) $p$ and $-1$ with probability $1 - p$, so its [expectation](expectation.llms.md#def-expectation) is $p - (1 - p) = 2 p - 1$. For each $i$, the first $i$ moves decide whether $T = i$, so $T$ is a [stopping time](martingales.llms.md#def-stopping-time). [Theorem 1](#thm-walk-leaves) says that ${\mathbb{E}\mathopen{}\left[T\right]\mathclose{}}$ is less than infinity. So [Theorem: Wald’s identity: the expectation of a randomly stopped sum is the expected number of terms times the expectation of one term](martingales.llms.md#thm-wald) applies:
>
> $$\begin{aligned}
> &{\mathbb{E}\mathopen{}\left[T\right]\mathclose{}} \cdot(2 p - 1) \\
> &= {\mathbb{E}\mathopen{}\left[S_T\right]\mathclose{}}
> && \text{(Wald's identity)} \\
> &= b \cdot{\Pr\mathopen{}\left(S_T = b\right)\mathclose{}} - a \cdot{\Pr\mathopen{}\left(S_T = -a\right)\mathclose{}}
> && \text{(} S_T \text{ is } b \text{ or } -a \text{)}
> \end{aligned}
> \tag{26}$$
>
> The number $2 p - 1$ is not $0$ because $p$ is not $\tfrac{1}{2}$, and dividing by it gives [Equation 25](#eq-unfair-walk-time).

> **NOTE:**
>
> **Example 8 (The game with the unfair coin is a little shorter)**
>
> In [Example 7](#exm-unfair-walk-levels) the coin shows heads with [probability](probability-basics.llms.md#def-probability) $\tfrac{2}{3}$. Ann wins 3 dollars with probability $\tfrac{24}{31}$, and loses 2 dollars with probability $\tfrac{7}{31}$. A flip wins her $\tfrac{2}{3} - \tfrac{1}{3} = \tfrac{1}{3}$ dollar on average. The [expected](expectation.llms.md#def-expectation) number of flips ${\mathbb{E}\mathopen{}\left[T\right]\mathclose{}}$ is:
>
> $$\begin{aligned}
> {\mathbb{E}\mathopen{}\left[T\right]\mathclose{}}
> &= \frac{3 \cdot\tfrac{24}{31} - 2 \cdot\tfrac{7}{31}}{1/3}
> && \text{(}\href{#thm-unfair-walk-time}{\text{Theorem~6}}\text{)} \\
> &= 3 \cdot\frac{72 - 14}{31}
> && \text{(subtract)} \\
> &= \frac{174}{31}
> && \text{(multiply)}
> \end{aligned}
> \tag{27}$$
>
> It is about $5.6$ flips. With a fair coin it is $6$ flips, as in [Example 5](#exm-fair-walk-time).

# 4 Reaching one level

A game can also go on until one given level is reached, with no level on the other side.

> **NOTE:**
>
> **Theorem 7 (With equal chances up and down, a simple random walk reaches every level with probability 1)**
>
> Let $S_0, S_1, \ldots$ be a [simple random walk](#def-simple-random-walk) that moves up with [probability](probability-basics.llms.md#def-probability) $\tfrac{1}{2}$. Let $b$ be a [positive integer](https://morrison-lab.github.io/mcs/chapters/sets.html#def-positive-integer), and let $B$ be the [event](probability-basics.llms.md#def-event) that the walk is at $b$ at one or more times. The probability $\Pr(B)$ is $1$ [\[1\]](#ref-wikipedia_random_walk):
>
> $$\Pr(B) = 1
> \tag{28}$$

> **NOTE:**
>
> *Proof*. Let $a$ be a [positive integer](https://morrison-lab.github.io/mcs/chapters/sets.html#def-positive-integer). If the walk reaches $b$ before $-a$, then $B$ happens. [Theorem: An event has at least the probability of every event inside it](probability-basics.llms.md#thm-prob-monotone) compares the [probabilities](probability-basics.llms.md#def-probability) of the two [events](probability-basics.llms.md#def-event):
>
> $$\begin{aligned}
> \Pr(B)
> &\ge \frac{a}{a + b}
> && \text{(}\href{#thm-fair-walk-levels}{\text{Theorem~2}}\text{)} \\
> &= 1 - \frac{b}{a + b}
> && \text{(subtract from } 1 \text{)}
> \end{aligned}
> \tag{29}$$
>
> The number $a$ can be as large as we like, and $b / (a + b)$ [converges to](https://morrison-lab.github.io/mds/algebra-polynomials.html#def-sequence-limit) $0$ as $a$ grows. So $\Pr(B)$ is at least $1$, and no probability is more than $1$.

> **NOTE:**
>
> **Example 9 (A fair game against a bank without a limit ends in ruin)**
>
> Ann has 2 dollars and plays against a bank that never runs out of money. Each flip of a fair coin moves one dollar between them. Ann stops only when she has no money left.
>
> What the bank has won is a [simple random walk](#def-simple-random-walk) that moves up with [probability](probability-basics.llms.md#def-probability) $\tfrac{1}{2}$. [Theorem 7](#thm-fair-walk-reaches) with $b = 2$ says that the bank wins her 2 dollars with probability $1$. Each flip is fair. But the bank can lose any amount and play on, and Ann cannot play on once she has lost 2 dollars.
>
> [Figure 5](#fig-fair-walk-reaches) shows the probability that Ann still has money after each number of flips. It goes to $0$ slowly: after $1000$ flips it is still about $0.05$.
>
> > **NOTE:**
> >
> > Show code
> >
> > ``` downlit
> > most_flips <- 1000
> > most_money <- most_flips + 2
> > has_money <- seq_len(most_money)
> > chance <- as.numeric(has_money == 2)
> > still_playing <- numeric(most_flips)
> > for (flip in seq_len(most_flips)) {
> >   one_less <- dplyr::lag(chance, default = 0)
> >   one_more <- dplyr::lead(chance, default = 0)
> >   chance <- (one_less + one_more) / 2
> >   still_playing[flip] <- sum(chance)
> > }
> > flip_numbers <- 0:most_flips
> > playing_chance <- c(1, still_playing)
> > long_game <- tibble::tibble(
> >   flips = flip_numbers,
> >   probability = playing_chance
> > )
> > flips_label <- "Number of flips"
> > playing_label <- "Probability that Ann has money left"
> >
> > long_game |>
> >   ggplot2::ggplot() +
> >   ggplot2::aes(
> >     x = flips,
> >     y = probability
> >   ) +
> >   ggplot2::geom_step(color = "#0072B2") +
> >   ggplot2::expand_limits(y = 0) +
> >   ggplot2::labs(
> >     x = flips_label,
> >     y = playing_label
> >   ) +
> >   ggplot2::theme_minimal()
> > ```
> >
> > [![A falling curve of the probability that Ann still has money, for 0 to 1000 flips. It starts at 1, falls below 0.2 by flip 100, and then falls slowly to about 0.05 at flip 1000.](random-walks_files/figure-html/unnamed-chunk-8-1.png)](random-walks_files/figure-html/unnamed-chunk-8-1.png "Figure 5: The probability that Ann still has money after each number of fair flips.")
> >
> > Figure 5: The [probability](probability-basics.llms.md#def-probability) that Ann still has money after each number of fair flips.

> **NOTE:**
>
> **Theorem 8 (With equal chances up and down, the time to reach one given level has no expectation)**
>
> Let $S_0, S_1, \ldots$ be a [simple random walk](#def-simple-random-walk) that moves up with [probability](probability-basics.llms.md#def-probability) $\tfrac{1}{2}$. Let $b$ be a [positive integer](https://morrison-lab.github.io/mcs/chapters/sets.html#def-positive-integer), and let $U$ be the first time at which the walk is at $b$. [Theorem 7](#thm-fair-walk-reaches) says that there is such a time with probability $1$. The [infinite sum](https://morrison-lab.github.io/mds/algebra-polynomials.html#def-infinite-sum) of the probabilities ${\Pr\mathopen{}\left(U \ge i\right)\mathclose{}}$ is $\infty$ [\[3, Problem 35.10\]](#ref-billingsley1995probability):
>
> $$\sum_{i= 1}^{\infty} {\Pr\mathopen{}\left(U \ge i\right)\mathclose{}} = \infty
> \tag{30}$$
>
> As [Theorem: The expectation of a count is the sum of the probabilities that it is at least 1, at least 2, and so on](fubini-tonelli.llms.md#thm-mean-tail-sum) says, $U$ then has no defined [expectation](expectation.llms.md#def-expectation).

> **NOTE:**
>
> *Proof*. Let $a$ be a [positive integer](https://morrison-lab.github.io/mcs/chapters/sets.html#def-positive-integer), and let $T$ be the first time at which the walk is at $-a$ or at $b$. The walk is at $b$ at the time $U$, so $T$ is never later than $U$. If $T$ is at least $i$, then $U$ is too:
>
> $$\begin{aligned}
> \sum_{i= 1}^{\infty} {\Pr\mathopen{}\left(U \ge i\right)\mathclose{}}
> &\ge \sum_{i= 1}^{\infty} {\Pr\mathopen{}\left(T \ge i\right)\mathclose{}}
> && \text{(larger events)} \\
> &= {\mathbb{E}\mathopen{}\left[T\right]\mathclose{}}
> && \text{(add the probabilities)} \\
> &= a b
> && \text{(}\href{#thm-fair-walk-time}{\text{Theorem~3}}\text{)}
> \end{aligned}
> \tag{31}$$
>
> [Theorem: An event has at least the probability of every event inside it](probability-basics.llms.md#thm-prob-monotone) compares the [probabilities](probability-basics.llms.md#def-probability) of the [events](probability-basics.llms.md#def-event) one by one, and [Theorem: The expectation of a count is the sum of the probabilities that it is at least 1, at least 2, and so on](fubini-tonelli.llms.md#thm-mean-tail-sum) says that the probabilities for $T$ add up to ${\mathbb{E}\mathopen{}\left[T\right]\mathclose{}}$. The number $a$ can be as large as we like, and then $a b$ is larger than any given number. So the [infinite sum](https://morrison-lab.github.io/mds/algebra-polynomials.html#def-infinite-sum) on the left is $\infty$.

> **NOTE:**
>
> **Example 10 (Waiting until heads are one ahead)**
>
> Flip a fair coin until there is one more heads than tails. [Theorem 7](#thm-fair-walk-reaches) with $b = 1$ says that heads get one ahead with [probability](probability-basics.llms.md#def-probability) $1$. Half of the time one flip is enough. But the long games are so long that the number of flips has no [expectation](expectation.llms.md#def-expectation), as [Theorem 8](#thm-fair-walk-waits) says.
>
> Suppose that someone always stops the first time that heads are ahead. That person always sees more heads than tails, although the coin is fair.

> **NOTE:**
>
> **Theorem 9 (If a move down is more likely, the probability of ever reaching a level is the odds of a move up raised to the level)**
>
> Let $S_0, S_1, \ldots$ be a [simple random walk](#def-simple-random-walk) that moves up with [probability](probability-basics.llms.md#def-probability) $p < \tfrac{1}{2}$. Let $b$ be a [positive integer](https://morrison-lab.github.io/mcs/chapters/sets.html#def-positive-integer), and let $B$ be the [event](probability-basics.llms.md#def-event) that the walk is at $b$ at one or more times. The probability $\Pr(B)$ is the [odds](probability-basics.llms.md#def-odds) $p / (1 - p)$ of a move up to the [power](https://morrison-lab.github.io/mds/algebra-basics.html#def-power) $b$ [\[3, Sec. 7\]](#ref-billingsley1995probability):
>
> $$\Pr(B) = \mathopen{}\left(\frac{p}{1 - p}\right)\mathclose{}^b
> \tag{32}$$

> **NOTE:**
>
> *Proof*. Let $\omega\stackrel{\text{def}}{=}(1 - p) / p$ be the [odds](probability-basics.llms.md#def-odds) of a move down. It is more than $1$, because $p < \tfrac{1}{2}$. [Theorem 4](#thm-odds-martingale) says that the [powers](https://morrison-lab.github.io/mds/algebra-basics.html#def-power) $\omega^{S_0}, \omega^{S_1}, \ldots$ are a [martingale](martingales.llms.md#def-martingale), and they are positive.
>
> **At most.** The walk moves one unit at a time, so it is at $b$ at some time [exactly when](https://morrison-lab.github.io/mcs/chapters/propositional-logic.html#def-iff) $\omega^{S_n}$ is at least $\omega^b$ for some $n$. The first power is $\omega^0 = 1$. [Theorem: Ville’s inequality: a nonnegative martingale is at or above a level at some time with probability at most its first value over the level](martingales.llms.md#thm-ville) with the level $c = \omega^b$ says:
>
> $$\Pr(B) \le \frac{1}{\omega^b}
> \tag{33}$$
>
> **At least.** Let $a$ be a [positive integer](https://morrison-lab.github.io/mcs/chapters/sets.html#def-positive-integer), and let $T$ be the first time at which the walk is at $-a$ or at $b$. If $S_T = b$, then $B$ happens, and [Theorem: An event has at least the probability of every event inside it](probability-basics.llms.md#thm-prob-monotone) compares the two [probabilities](probability-basics.llms.md#def-probability):
>
> $$\begin{aligned}
> \Pr(B)
> &\ge {\Pr\mathopen{}\left(S_T = b\right)\mathclose{}}
> && \text{(larger event)} \\
> &= \frac{1 - \omega^a}{1 - \omega^{a + b}}
> && \text{(}\href{#thm-unfair-walk-levels}{\text{Theorem~5}}\text{)} \\
> &= \frac{1 - \omega^{-a}}{\omega^b - \omega^{-a}}
> && \text{(divide both parts by } -\omega^a \text{)}
> \end{aligned}
> \tag{34}$$
>
> As $a$ grows, $\omega^{-a}$ [converges to](https://morrison-lab.github.io/mds/algebra-polynomials.html#def-sequence-limit) $0$, and the last [ratio](https://morrison-lab.github.io/mds/algebra-sums.html#def-ratio) converges to $1 / \omega^b$. So $\Pr(B)$ is at least $1 / \omega^b$ too. It is therefore equal to $1 / \omega^b$, which is $\mathopen{}\left(p / (1 - p)\right)\mathclose{}^b$.

> **NOTE:**
>
> **Example 11 (The evidence for a wrong claim sometimes reaches a high level)**
>
> In [Example 6](#exm-odds-martingale) a coin shows heads with [probability](probability-basics.llms.md#def-probability) $\tfrac{1}{3}$, and a friend says that it is $\tfrac{2}{3}$. The [ratio](https://morrison-lab.github.io/mds/algebra-sums.html#def-ratio) for the friend’s claim is $2^{S_n}$ after $n$ flips. It is at least $8$ [exactly when](https://morrison-lab.github.io/mcs/chapters/propositional-logic.html#def-iff) $S_n$ is at least $3$. [Theorem 9](#thm-unfair-walk-reaches) gives the probability that this ever happens:
>
> $$\begin{aligned}
> \mathopen{}\left(\frac{1/3}{2/3}\right)\mathclose{}^3
> &= \mathopen{}\left(\frac{1}{2}\right)\mathclose{}^3 \\
> &= \frac{1}{8}
> \end{aligned}
> \tag{35}$$
>
> [Theorem: Ville’s inequality: a nonnegative martingale is at or above a level at some time with probability at most its first value over the level](martingales.llms.md#thm-ville) says that the probability is at most $\tfrac{1}{8}$. Here it is equal to $\tfrac{1}{8}$, so a smaller number in [Theorem: Ville’s inequality: a nonnegative martingale is at or above a level at some time with probability at most its first value over the level](martingales.llms.md#thm-ville) would be wrong for this [martingale](martingales.llms.md#def-martingale).
>
> [Figure 6](#fig-unfair-walk-reaches) shows the probability for other levels.
>
> > **NOTE:**
> >
> > Show code
> >
> > ``` downlit
> > levels <- 1:6
> > ratio_reached <- 2^levels
> > reach_chance <- (1 / 2)^levels
> > ratio_names <- factor(ratio_reached)
> > wrong_evidence <- tibble::tibble(
> >   ratio = ratio_names,
> >   probability = reach_chance
> > )
> > ratio_label <- "Ratio for the wrong claim"
> > reach_label <- "Probability of ever reaching it"
> >
> > wrong_evidence |>
> >   ggplot2::ggplot() +
> >   ggplot2::aes(
> >     x = ratio,
> >     y = probability
> >   ) +
> >   ggplot2::geom_col(fill = "#0072B2") +
> >   ggplot2::labs(
> >     x = ratio_label,
> >     y = reach_label
> >   ) +
> >   ggplot2::theme_minimal()
> > ```
> >
> > [![Six bars that fall by half each time. The probability that the ratio ever reaches 2 is 0.5, 4 is 0.25, 8 is 0.125, and it is about 0.016 for 64.](random-walks_files/figure-html/unnamed-chunk-10-1.png)](random-walks_files/figure-html/unnamed-chunk-10-1.png "Figure 6: The probability that the ratio for the wrong claim ever reaches a level.")
> >
> > Figure 6: The [probability](probability-basics.llms.md#def-probability) that the [ratio](https://morrison-lab.github.io/mds/algebra-sums.html#def-ratio) for the wrong claim ever reaches a level.

# 5 Further reading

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
