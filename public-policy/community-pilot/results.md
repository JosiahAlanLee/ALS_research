# Local comparisons

Each row represents a place. Network values are medians of available monthly medians. Fiber is the largest reported single-provider footprint in the pre-vote BroadbandNow listings. See [methods and sources](methods.md) for the time windows and missing values.

| Place | Restriction yes % | Fiber % | Tests | Mbps | ms | 1987 nuclear no % |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| Conneaut, OH | 65.4 | 88.4 | 1721 | 109.7 | 32.9 | — |
| Defiance, OH | 64.7 | 67.8 | 2835 | 355.5 | 30.2 | — |
| Granville, OH | 82.6 | 85.9 | 270 | 73.7 | 22.8 | — |
| Hubbard, OH | 76.6 | 88.4 | 1030 | 469.7 | 30.0 | — |
| Oregon, OH | 60.8 | 80.0 | 585 | 188.2 | 24.7 | — |
| Pataskala, OH | 73.6 | 95.4 | 3238 | 321.4 | 28.1 | — |
| Piqua, OH | 66.6 | 87.8 | 1835 | 318.0 | 28.3 | — |
| Sunbury, OH | 78.6 | 74.4 | 3451 | 414.7 | 29.9 | — |
| Trenton, OH | 79.5 | 90.2 | 324 | 270.6 | 22.1 | — |
| Upper Sandusky, OH | 76.9 | — | 1168 | 466.5 | 34.4 | — |
| Urbana, OH | 77.3 | 75.0 | 2059 | 250.8 | 30.7 | — |
| Brownfield, ME | 77.8 | 33.0 | 454 | 109.8 | 35.5 | 53.7 |
| Eliot, ME | 76.5 | 0.9 | 1204 | 142.3 | 18.6 | 25.9 |
| Freedom, ME | 74.2 | 63.7 | 519 | 10.8 | 25.1 | 59.2 |
| North Berwick, ME | 78.4 | 95.3 | 171 | 186.8 | 38.2 | 32.9 |
| Peru, ME | 76.1 | 93.5 | — | — | — | 40.4 |
| Sabattus, ME | 66.4 | 95.2 | 6553 | 195.6 | 19.6 | 43.8 |
| Wells, ME | 81.9 | 95.5 | 6682 | 155.2 | 35.8 | 32.6 |
| Wiscasset, ME | 65.7 | 84.5 | 4453 | 380.9 | 25.3 | 26.3 |

## Spearman rank correlations with restriction vote share

Positive means higher values accompany more yes votes. Ranges omit each place once. They are sensitivity checks, not confidence intervals.

| Group | Measure | Places | Rank correlation | Leave one out | Permutation p |
| --- | --- | ---: | ---: | --- | ---: |
| OH bans | fiber | 10 | +0.16 | -0.11 to +0.29 | 0.663 |
| OH bans | down | 11 | -0.02 | -0.21 to +0.31 | 0.967 |
| OH bans | latency | 11 | -0.27 | -0.47 to -0.04 | 0.418 |
| OH bans | early down | 11 | -0.23 | -0.37 to +0.03 | — |
| OH bans | late down | 11 | +0.08 | -0.04 to +0.44 | — |
| OH bans | early latency | 11 | -0.16 | -0.43 to +0.12 | — |
| OH bans | late latency | 11 | -0.25 | -0.43 to -0.01 | — |
| OH bans | dense down | 8 | +0.33 | +0.14 to +0.64 | — |
| OH bans | dense latency | 8 | +0.02 | -0.21 to +0.29 | — |
| OH bans | alternate | 11 | -0.52 | -0.63 to -0.43 | 0.103 |
| OH same places | alternate | 10 | -0.57 | -0.66 to -0.48 | 0.092 |
| OH verified 25 MW subset | down | 7 | +0.32 | +0.03 to +0.60 | 0.498 |
| OH verified 25 MW subset | latency | 7 | -0.32 | -0.77 to +0.09 | 0.498 |
| OH verified 25 MW subset | alternate | 7 | -0.63 | -0.76 to -0.52 | 0.152 |
| ME pauses | fiber | 7 | -0.04 | -0.66 to +0.14 | 0.963 |
| ME pauses | down | 6 | -0.49 | -0.70 to -0.10 | 0.356 |
| ME pauses | latency | 6 | +0.49 | +0.10 to +0.70 | 0.356 |
| ME pauses | early down | 6 | -0.60 | -0.90 to -0.30 | — |
| ME pauses | late down | 6 | +0.26 | -0.10 to +0.80 | — |
| ME pauses | early latency | 6 | +0.83 | +0.70 to +1.00 | — |
| ME pauses | late latency | 6 | +0.09 | -0.10 to +0.90 | — |
| ME pauses | dense down | 5 | -0.60 | -0.80 to -0.20 | — |
| ME pauses | dense latency | 5 | +0.10 | -0.80 to +0.40 | — |
| ME pauses | nuclear | 7 | -0.04 | -0.43 to +0.14 | 0.963 |
| ME with North Berwick | fiber | 8 | +0.31 | -0.04 to +0.46 | 0.462 |
| ME with North Berwick | down | 7 | -0.36 | -0.54 to +0.03 | 0.444 |
| ME with North Berwick | latency | 7 | +0.64 | +0.43 to +0.77 | 0.139 |
| ME with North Berwick | nuclear | 8 | -0.12 | -0.54 to +0.04 | 0.793 |
