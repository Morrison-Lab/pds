katrina <-
  dplyr::storms |>
  dplyr::filter(
    name == "Katrina",
    year == 2005,
    hour %in% c(0, 6, 12, 18),
    status %in% c("tropical depression", "tropical storm", "hurricane")
  ) |>
  dplyr::mutate(
    observed_at = ISOdatetime(year, month, day, hour, 0, 0, tz = "UTC"),
    strength = ifelse(status == "hurricane", "2 (hurricane)", "1 (weaker)")
  )

date_label <- "Day of August 2005 (UTC)"
strength_label <- "Value"

katrina_plot <-
  katrina |>
  ggplot2::ggplot() +
  ggplot2::aes(
    x = observed_at,
    y = strength
  ) +
  ggplot2::geom_point() +
  ggplot2::scale_x_datetime(
    date_breaks = "1 day",
    date_labels = "%d"
  ) +
  ggplot2::labs(
    x = date_label,
    y = strength_label
  )

print(katrina_plot)
