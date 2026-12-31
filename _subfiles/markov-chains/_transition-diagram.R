circle_angles <- seq(0, 2 * pi, length.out = 100)
loop_angles <- seq(0.23 * pi, 1.77 * pi, length.out = 100)

nodes <- dplyr::tribble(
  ~node_x, ~node_name,
  0, "1 (weaker)",
  4, "2 (hurricane)"
)

node_outlines <-
  nodes |>
  dplyr::reframe(
    .by = node_name,
    x = node_x + 0.75 * cos(circle_angles),
    y = 0.75 * sin(circle_angles)
  )

loops <-
  dplyr::tribble(
    ~loop_x, ~direction,
    -1.05, 1,
    5.05, -1
  ) |>
  dplyr::reframe(
    .by = loop_x,
    x = loop_x + 0.5 * direction * cos(loop_angles),
    y = 0.5 * sin(loop_angles)
  )

arrows <- dplyr::tribble(
  ~x, ~y, ~xend, ~yend,
  0.6, 0.55, 3.4, 0.55,
  3.4, -0.55, 0.6, -0.55
)

arrow_labels <- dplyr::tribble(
  ~x, ~y, ~probability,
  2, 1.2, "0.04",
  2, -1.2, "0.07",
  -1.95, 0, "0.96",
  5.95, 0, "0.93"
)

head_length <- grid::unit(0.1, "inches")
arrow_head <- grid::arrow(length = head_length)

transition_diagram <-
  ggplot2::ggplot() +
  ggplot2::geom_path(
    data = node_outlines,
    ggplot2::aes(
      x = x,
      y = y,
      group = node_name
    )
  ) +
  ggplot2::geom_text(
    data = nodes,
    ggplot2::aes(
      x = node_x,
      y = 0,
      label = node_name
    ),
    size = 3
  ) +
  ggplot2::geom_path(
    data = loops,
    ggplot2::aes(
      x = x,
      y = y,
      group = loop_x
    ),
    arrow = arrow_head
  ) +
  ggplot2::geom_curve(
    data = arrows,
    ggplot2::aes(
      x = x,
      y = y,
      xend = xend,
      yend = yend
    ),
    curvature = -0.2,
    arrow = arrow_head
  ) +
  ggplot2::geom_text(
    data = arrow_labels,
    ggplot2::aes(
      x = x,
      y = y,
      label = probability
    )
  ) +
  ggplot2::coord_equal(clip = "off") +
  ggplot2::theme_void()

print(transition_diagram)
