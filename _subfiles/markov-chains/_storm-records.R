storm_records <-
  dplyr::storms |>
  dplyr::filter(
    hour %in% c(0, 6, 12, 18),
    status %in% c("tropical depression", "tropical storm", "hurricane")
  ) |>
  dplyr::mutate(
    observed_at = ISOdatetime(year, month, day, hour, 0, 0, tz = "UTC"),
    present = ifelse(status == "hurricane", "Hurricane", "Weaker")
  ) |>
  dplyr::arrange(name, observed_at) |>
  dplyr::mutate(
    .by = c(name, year),
    earlier = dplyr::lag(present),
    later = dplyr::lead(present),
    hours_since = as.numeric(
      observed_at - dplyr::lag(observed_at),
      units = "hours"
    ),
    hours_until = as.numeric(
      dplyr::lead(observed_at) - observed_at,
      units = "hours"
    )
  )
