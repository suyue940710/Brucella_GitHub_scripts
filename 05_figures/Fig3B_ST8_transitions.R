# ============================================================
# Global Phylogeographic Transitions of B. melitensis ST8
# All 57 country-to-country transitions
# ============================================================

# 1. Install and load packages
packages <- c("tidyverse", "maps")

new_packages <- packages[
  !packages %in% installed.packages()[, "Package"]
]

if (length(new_packages) > 0) {
  install.packages(new_packages)
}

library(tidyverse)
library(maps)


# 2. Read transitions.csv
transitions <- read.csv(
  "transitions.csv",
  stringsAsFactors = FALSE,
  check.names = FALSE
)

# Check data
stopifnot(
  all(c("from", "to", "n_branches") %in% names(transitions))
)

cat("Original number of transitions:", nrow(transitions), "\n")


# 3. Retain ALL 57 transitions
migration_counts_fixed <- transitions %>%
  transmute(
    from_loc = from,
    to_loc = to,
    count = as.numeric(n_branches)
  ) %>%
  arrange(desc(count))

cat("Number of transitions plotted:",
    nrow(migration_counts_fixed), "\n")

# Export all routes
write.csv(
  migration_counts_fixed,
  "ST8_all_57_transitions.csv",
  row.names = FALSE
)


# 4. Obtain country coordinates
world_centroids <- map_data("world") %>%
  filter(region != "Antarctica") %>%
  group_by(region) %>%
  summarise(
    lon = mean(range(long)),
    lat = mean(range(lat)),
    .groups = "drop"
  )


# 5. Standardize country names
country_alias <- c(
  "United Kingdom" = "UK"
)

standardize_country <- function(x) {
  ifelse(
    x %in% names(country_alias),
    unname(country_alias[x]),
    x
  )
}

migration_counts_fixed <- migration_counts_fixed %>%
  mutate(
    from_map = standardize_country(from_loc),
    to_map = standardize_country(to_loc)
  )


# 6. Match geographic coordinates
plot_data <- migration_counts_fixed %>%
  left_join(
    world_centroids,
    by = c("from_map" = "region")
  ) %>%
  rename(
    from_lon = lon,
    from_lat = lat
  ) %>%
  left_join(
    world_centroids,
    by = c("to_map" = "region")
  ) %>%
  rename(
    to_lon = lon,
    to_lat = lat
  )

# Check unmatched countries
unmatched <- plot_data %>%
  filter(
    is.na(from_lon) | is.na(from_lat) |
      is.na(to_lon) | is.na(to_lat)
  )

if (nrow(unmatched) > 0) {
  cat("\nCountries not matched:\n")
  print(
    unmatched %>%
      select(from_loc, to_loc, from_map, to_map)
  )
  
  stop("Please correct unmatched country names.")
}


# 7. Identify countries involved in transitions
involved_countries <- unique(c(
  plot_data$from_map,
  plot_data$to_map
))

world_map <- map_data("world") %>%
  filter(region != "Antarctica") %>%
  mutate(
    is_involved = if_else(
      region %in% involved_countries,
      "Involved",
      "Other"
    )
  )


# 8. Distinguish opposite-direction routes
# Reciprocal routes are drawn with opposite curvature
# to reduce overlap.

plot_data <- plot_data %>%
  mutate(
    pair_id = map2_chr(
      from_map,
      to_map,
      ~ paste(sort(c(.x, .y)), collapse = "_")
    ),
    direction = if_else(
      from_map < to_map,
      1,
      -1
    ),
    curvature = 0.05 * direction
  )


# 9. Plot all 57 geographic transitions
p <- ggplot() +
  
  # World map
  geom_polygon(
    data = world_map,
    aes(
      x = long,
      y = lat,
      group = group,
      fill = is_involved
    ),
    color = "#000000",
    linewidth = 0.05
  ) +
  
  # Country colors
  scale_fill_manual(
    values = c(
      "Involved" = "#518FBB",
      "Other" = "#CCCCCC"
    ),
    guide = "none"
  ) +
  
  # All directed geographic transitions
  geom_curve(
    data = plot_data,
    aes(
      x = from_lon,
      y = from_lat,
      xend = to_lon,
      yend = to_lat,
      linewidth = count,
      curvature = curvature
    ),
    arrow = arrow(
      length = unit(0.16, "cm"),
      type = "closed"
    ),
    color = "#000000",
    alpha = 0.65,
    lineend = "round"
  ) +
  
  # Destination points
  geom_point(
    data = plot_data %>%
      distinct(to_lon, to_lat),
    aes(
      x = to_lon,
      y = to_lat
    ),
    color = "#C00000",
    size = 0.9,
    alpha = 0.65
  ) +
  
  # Arrow width represents number of branches
  scale_linewidth_continuous(
    range = c(0.15, 1.5),
    breaks = 1:4,
    limits = c(1, 4),
    name = "Number of inferred\ngeographic-state changes"
  ) +
  
  # Map projection
  coord_fixed(1.3) +
  
  # Theme
  theme_minimal() +
  
  theme(
    panel.background = element_rect(
      fill = "#FFFFFF",
      color = NA
    ),
    panel.grid = element_blank(),
    
    axis.text = element_blank(),
    axis.title = element_blank(),
    
    plot.title = element_text(
      size = 14,
      face = "bold",
      hjust = 0.5
    ),
    
    legend.position = "bottom",
    legend.box = "horizontal",
    
    plot.margin = margin(10, 10, 10, 10)
  ) +
  
  labs(
    title = expression(
      "Global Phylogeographic Transitions of " *
        italic("Brucella melitensis") * " ST8"
    )
  )

print(p)
