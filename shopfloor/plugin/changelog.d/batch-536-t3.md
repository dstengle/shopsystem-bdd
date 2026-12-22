- **`shop measure batch` prices each model as itself, and checks its cost against what the agents' runs gave** (i1833).
  Claude Opus 5.6 has its price in the plugin's table (4, 20 and 0.20 dollars per million input, output and cache-read
  tokens); it was priced as Claude Opus 5, about half too much. A model name takes the price of a key it is, or is with
  a date after it; a further version with no price of its own is listed as unpriced and left out of the cost. When the
  cost measured of a batch's agents is over 5 percent from the cost their node runs give, the measurement says so with
  both figures. A `[prices."claude-opus-5-6"]` table in `.shop/delivery.toml` at those prices can be removed.
