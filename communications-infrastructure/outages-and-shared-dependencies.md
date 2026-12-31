# How far can a single failure travel?

[Research brief](README.md) · Reviewed 2026-12-31

## Two different failure patterns

**Shared facilities.** [GAO’s analysis of FCC reports](https://www.gao.gov/products/gao-18-198) counted 189 wireless outages attributed to physical incidents in 2009 and 1,079 in 2016. Most growth came by 2011. The FCC cited growth in customers and infrastructure as contributing factors. These counts lack a constant exposure denominator and cannot establish that per-customer reliability deteriorated by the same factor.

Carriers attributed **87% of this physical-incident subset** to failures in another provider’s network. This statistic does not cover all outages. GAO subsequently marked its three oversight recommendations implemented.

**Operational controls.** The [FCC investigation of AT&T Mobility’s February 22, 2024 outage](https://docs.fcc.gov/public/attachments/DOC-404150A1.pdf) identified a configuration error alongside deficiencies in testing, review and recovery. More than 125 million registered devices were affected. More than 92 million voice calls were blocked, including over 25,000 attempts to reach emergency call centers. Devices, attempted calls and people are different units. No individual injury count follows from those totals.

## Implications for infrastructure reviews

For a communications project, ask for customer-hours lost per thousand lines, the share of repeated interruptions and the distribution of restoration times. Compare like reporting thresholds. A national outage and frequent small rural outages can produce the same aggregate loss and very different household experiences.

For a data center project, ask how much grid service the customer needs during a generator outage and who pays to reserve it. This is an analogy about shared dependencies. The wireless evidence supplies no estimate of electric outage risk. See [power arrangements](../energy-and-grid/hyperscaler-power-agreements.md).
