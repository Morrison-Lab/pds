# Random vectors and matrices

Code

- [Show All Code](javascript:void(0))

- [Hide All Code](javascript:void(0))

- 

  ------------------------------------------------------------------------

- [View Source](javascript:void(0))

Published

Last modified: 2026-12-20 02:19:54 (PST)

> **NOTE:**
>
> **Definition 1 (Random vector)** A **random vector** of length $p$ is a [column vector](https://morrison-lab.github.io/lads/linear-algebra-vectors.html#def-column-vector) whose $p$ entries are [random variables](random-variables.llms.md#def-random-variable) on one [sample space](probability-basics.llms.md#def-sample-space) $\Omega$ [\[1\]](#ref-wikipedia_random_vector):
>
> $$\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{X}}\vphantom{X}}\stackrel{\text{def}}{=}\begin{pmatrix}X_1 \\ \vdots \\ X_{p}\end{pmatrix}
> \tag{1}$$

> **NOTE:**
>
> **Example 1 (Both coin flips as one random vector)** In [the coin-flip example](random-variables.llms.md#exm-random-variable), $X_1$ and $X_2$ record whether the first and second flips land heads. Stacking them gives a [random vector](#def-random-vector) of length $2$:
>
> $$\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{X}}\vphantom{X}}= \begin{pmatrix}X_1 \\ X_2\end{pmatrix}
> \tag{2}$$
>
> Each [outcome](probability-basics.llms.md#def-experiment-outcome) in $\Omega= {\mathopen{}\left\{HH, HT, TH, TT\right\}\mathclose{}}$ gives one value of $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{X}}\vphantom{X}}$, which is a [point](https://morrison-lab.github.io/lads/linear-algebra-vectors.html#def-real-coordinate-space) of the plane. [Figure 1](#fig-random-vector-coins) plots those four points.
>
> Show code
>
> ``` downlit
> coin_points <-
>   dplyr::tribble(
>     ~outcome, ~`heads on first flip`, ~`heads on second flip`,
>     "HH", 1, 1,
>     "HT", 1, 0,
>     "TH", 0, 1,
>     "TT", 0, 0
>   )
>
> coin_plot <-
>   coin_points |>
>   ggplot2::ggplot() +
>   ggplot2::aes(
>     x = `heads on first flip`,
>     y = `heads on second flip`,
>     label = outcome
>   ) +
>   ggplot2::geom_point(size = 3) +
>   ggplot2::geom_text(nudge_y = 0.08) +
>   ggplot2::coord_equal()
>
> print(coin_plot)
> ```
>
> > **NOTE:**
> >
> > [![Four points at the corners of the unit square, labeled TT at (0, 0), TH at (0, 1), HT at (1, 0), and HH at (1, 1).](random-vectors_files/figure-html/fig-random-vector-coins-1.png)](random-vectors_files/figure-html/fig-random-vector-coins-1.png "Figure 1: The value of the random vector for each outcome of two coin flips")
> >
> > Figure 1: The value of the random vector for each outcome of two coin flips

> **NOTE:**
>
> **Definition 2 (Random matrix)** A **random matrix** of size $n\times p$ is a [matrix](https://morrison-lab.github.io/lads/linear-algebra-matrices.html#def-matrix) whose entries are [random variables](random-variables.llms.md#def-random-variable) on one [sample space](probability-basics.llms.md#def-sample-space) $\Omega$ [\[2\]](#ref-wikipedia_random_matrix):
>
> $$\mathbf{X}\stackrel{\text{def}}{=}\begin{pmatrix}
>   X_{11}       & \cdots & X_{1p} \\
>   \vdots           & \ddots & \vdots \\
>   X_{n1} & \cdots & X_{np}
> \end{pmatrix}
> \tag{3}$$

> **NOTE:**
>
> **Example 2 (The self outer product of the coin-flip vector)** Take the [random vector](#def-random-vector) $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{X}}\vphantom{X}}$ of [Example 1](#exm-random-vector). Its [self outer product](https://morrison-lab.github.io/lads/linear-algebra-orthonormal-bases.html#def-self-outer-product) is a [random matrix](#def-random-matrix) of size $2 \times 2$:
>
> $$\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{X}}\vphantom{X}} {\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{X}}\vphantom{X}}}^{\top} = \begin{pmatrix}
>   X_1 X_1 & X_1 X_2 \\
>   X_2 X_1 & X_2 X_2
> \end{pmatrix}
> \tag{4}$$
>
> Each entry multiplies two [random variables](random-variables.llms.md#def-random-variable) on $\Omega$, so each entry is itself a random variable on $\Omega$. For the [outcome](probability-basics.llms.md#def-experiment-outcome) $HT$, $X_1 = 1$ and $X_2 = 0$, so the [matrix](https://morrison-lab.github.io/lads/linear-algebra-matrices.html#def-matrix) has a $1$ in its top-left entry and $0$ in the other three. [Figure 2](#fig-random-matrix-coins) shows the value of $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{X}}\vphantom{X}} {\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{X}}\vphantom{X}}}^{\top}$ at each of the four outcomes.
>
> Show code
>
> ``` downlit
> coin_outcomes <-
>   dplyr::tribble(
>     ~outcome, ~first, ~second,
>     "HH", 1, 1,
>     "HT", 1, 0,
>     "TH", 0, 1,
>     "TT", 0, 0
>   )
>
> matrix_cells <-
>   coin_outcomes |>
>   tidyr::expand_grid(row = 1:2, column = 1:2) |>
>   dplyr::mutate(
>     row_factor = dplyr::if_else(row == 1, first, second),
>     column_factor = dplyr::if_else(column == 1, first, second),
>     entry = row_factor * column_factor,
>     entry = factor(entry)
>   )
>
> matrix_plot <-
>   matrix_cells |>
>   ggplot2::ggplot() +
>   ggplot2::aes(x = column, y = row, fill = entry, label = entry) +
>   ggplot2::geom_tile(color = "white") +
>   ggplot2::geom_text() +
>   ggplot2::scale_y_reverse() +
>   ggplot2::coord_equal() +
>   ggplot2::facet_wrap(ggplot2::vars(outcome), nrow = 1)
>
> print(matrix_plot)
> ```
>
> > **NOTE:**
> >
> > [![Four 2-by-2 grids of cells, one per outcome. HH has all four cells equal to 1. HT has only the top-left cell equal to 1. TH has only the bottom-right cell equal to 1. TT has all four cells equal to 0.](random-vectors_files/figure-html/fig-random-matrix-coins-1.png)](random-vectors_files/figure-html/fig-random-matrix-coins-1.png "Figure 2: The value of the self outer product of the coin-flip vector for each outcome of two coin flips")
> >
> > Figure 2: The value of the self outer product of the coin-flip vector for each outcome of two coin flips

# Definitions on this page

- [Definition 1 (Random vector)](#def-random-vector)
- [Definition 2 (Random matrix)](#def-random-matrix)

# References

\[1\]

Wikipedia contributors, “Multivariate random variable — Wikipedia, the free encyclopedia.” 2026. Available: <https://en.wikipedia.org/wiki/Random_vector>

\[2\]

Wikipedia contributors, “Random matrix — Wikipedia, the free encyclopedia.” 2026. Available: <https://en.wikipedia.org/wiki/Random_matrix>

Back to top
