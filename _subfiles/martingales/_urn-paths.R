# Share of red balls in an urn that starts with one ball of each color.
# After each draw, the ball goes back with a new ball of the same color.
draw_urn_path <- function(n_draws) {
  red <- rep(1, times = n_draws + 1)
  total <- seq_len(n_draws + 1) + 1
  for (i_draw in seq_len(n_draws)) {
    red_share <- red[[i_draw]] / total[[i_draw]]
    is_red <- stats::runif(n = 1) < red_share
    red[[i_draw + 1]] <- red[[i_draw]] + is_red
  }
  tibble::tibble(
    draw = seq_len(n_draws + 1) - 1,
    share = red / total
  )
}
