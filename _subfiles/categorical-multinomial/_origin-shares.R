auto <- readr::read_csv("data/auto.csv", show_col_types = FALSE)
origin_names <- c("American", "European", "Japanese")

origin_shares <-
  auto |>
  dplyr::count(origin) |>
  dplyr::mutate(
    probability = n / sum(n),
    probability_text = format(probability, digits = 3),
    origin = factor(origin, labels = origin_names)
  )

print(origin_shares)
