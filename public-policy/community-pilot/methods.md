# Community comparison methods and source register

[Findings](README.md) · [Local results](results.md) · [Vote and coverage inputs](votes.csv) · [Monthly performance](monthly.csv)

## Selection and coding

This exploratory sample used [Ballotpedia’s November 3, 2026 returns](https://ballotpedia.org/Data_center_regulations_ballot_measures). Select Ohio municipal construction prohibitions with separate counts, including [Piqua’s separate result](https://ballotpedia.org/Piqua%2C_Ohio%2C_Prohibit_Data_Center_Construction_Initiative_%28November_2026%29). Exclude votes about zoning authority, specific rezonings, tax districts, contract negotiations and future voter review. Seven measures explicitly identified a 25 MW threshold in the reviewed summaries or ballot wording, including [Pataskala](https://ballotpedia.org/Pataskala%2C_Ohio%2C_Prohibit_Data_Centers_Initiative_%28November_2026%29) and [Trenton](https://ballotpedia.org/Trenton%2C_Ohio%2C_Issue_17%2C_Prohibit_Data_Centers_Initiative_%28November_2026%29). The generic ban label on remaining measures does not rule out other definitions or thresholds.

Use Maine’s November moratoria for the primary comparison. Include North Berwick’s prohibition for the expanded comparison only. Support for a temporary pause can reflect demand for more information. Do not read a yes vote as opposition to every facility. Ballotpedia is a secondary compilation. The counts were transcribed from its returns, without an independent canvass of every precinct.

For each place, divide yes votes by yes plus no. For [Maine’s official November 1987 returns](https://lldc.mainelegislature.org/Open/Elections/Returns/1987/elec_19871103b.pdf), use **no** divided by yes plus no for Question 1, which asked whether to allow continued operation after July 4, 1988 if plants generated high-level nuclear waste. Page numbers in the CSV count the PDF cover. Compare past voting patterns to current voting patterns only.

## Coverage and service quality

Use the largest individual fiber provider percentage listed for each place. Provider footprints overlap, so adding them overstates reach. These are commercial estimates for named places. BroadbandNow's listing month is the displayed page edition, not necessarily the date of field collection. Upper Sandusky’s December 2026 edition postdates voting and is excluded from that calculation. The alternative Ohio figures use the largest residential provider in each of Broadband Map's separate fiber and cable tables. Its reported FCC data vintages vary between December 2025 and June 2026. Live pages may change. The frozen figures and months are in [votes.csv](votes.csv).

The [frozen table](votes.csv) lists Spectrum in 16 places (10 Ohio, six Maine), ranging from 33% in Brownfield to 95.5% in Wells. Eliot lists Xfinity at 0.9%. Pataskala changes from 95.4% to 46% between the two fiber measures and Hubbard from 88.4% to 59%. The alternative cable figures there are 100% and 99%. The difference also runs the other way, including Defiance at 67.8% versus 99% fiber. The table lacks a provider-by-location technology match. These comparisons cannot identify HFC misclassification or establish what technology Xfinity used in Eliot.

For replication with direct [FCC BDC technology codes](https://help.bdc.fcc.gov/hc/en-us/articles/5290793888795-Fixed-Technology-Codes), match the same release, voting boundaries, residential locations and provider identifiers. Separate code 40 (coaxial cable or HFC) from code 50 (fiber to the premises). Compare both largest-provider reach and deduplicated any-provider coverage before attributing the rank reversal to a technology label.

| Community | Main listing | Alternative |
| --- | --- | --- |
| Conneaut, OH | [BroadbandNow](https://broadbandnow.com/Ohio/Conneaut) | [Broadband Map](https://broadbandmap.com/internet-providers/conneaut-oh/) |
| Defiance, OH | [BroadbandNow](https://broadbandnow.com/Ohio/Defiance) | [Broadband Map](https://broadbandmap.com/internet-providers/defiance-oh/) |
| Granville, OH | [BroadbandNow](https://broadbandnow.com/Ohio/Granville) | [Broadband Map](https://broadbandmap.com/internet-providers/granville-oh/) |
| Hubbard, OH | [BroadbandNow](https://broadbandnow.com/Ohio/Hubbard) | [Broadband Map](https://broadbandmap.com/internet-providers/hubbard-oh/) |
| Oregon, OH | [BroadbandNow](https://broadbandnow.com/Ohio/Oregon) | [Broadband Map](https://broadbandmap.com/internet-providers/oregon-oh/) |
| Pataskala, OH | [BroadbandNow](https://broadbandnow.com/Ohio/Pataskala) | [Broadband Map](https://broadbandmap.com/internet-providers/pataskala-oh/) |
| Piqua, OH | [BroadbandNow](https://broadbandnow.com/Ohio/Piqua) | [Broadband Map](https://broadbandmap.com/internet-providers/piqua-oh/) |
| Sunbury, OH | [BroadbandNow](https://broadbandnow.com/Ohio/Sunbury) | [Broadband Map](https://broadbandmap.com/internet-providers/sunbury-oh/) |
| Trenton, OH | [BroadbandNow](https://broadbandnow.com/Ohio/Trenton) | [Broadband Map](https://broadbandmap.com/internet-providers/trenton-oh/) |
| Upper Sandusky, OH | [BroadbandNow](https://broadbandnow.com/Ohio/Upper-Sandusky) | [Broadband Map](https://broadbandmap.com/internet-providers/upper-sandusky-oh/) |
| Urbana, OH | [BroadbandNow](https://broadbandnow.com/Ohio/Urbana) | [Broadband Map](https://broadbandmap.com/internet-providers/urbana-oh/) |
| Brownfield, ME | [BroadbandNow](https://broadbandnow.com/Maine/Brownfield) | — |
| Eliot, ME | [BroadbandNow](https://broadbandnow.com/Maine/Eliot) | — |
| Freedom, ME | [BroadbandNow](https://broadbandnow.com/Maine/Freedom) | — |
| North Berwick, ME | [BroadbandNow](https://broadbandnow.com/Maine/North-Berwick) | — |
| Peru, ME | [BroadbandNow](https://broadbandnow.com/Maine/Peru) | — |
| Sabattus, ME | [BroadbandNow](https://broadbandnow.com/Maine/Sabattus) | — |
| Wells, ME | [BroadbandNow](https://broadbandnow.com/Maine/Wells) | — |
| Wiscasset, ME | [BroadbandNow](https://broadbandnow.com/Maine/Wiscasset) | — |

[Measurement Lab monthly data](https://www.measurementlab.net/kb/monthly-stats-dataset/) cover October–December 2025 and April–June 2026. These are two pre-vote windows, which may include periods after project announcements. Use the US state code and exact city label in the download files. M-Lab uses IP geography. City labels and commercial listings can cross voting boundaries, especially in small towns. There is no address match to voters.

Extract sample_count, download_p50 in Mbps and latency_p50 in milliseconds (minimum round-trip time per test). Use the median of monthly medians so one busy month does not dominate. The 38,552 tests are self-selected and can include repeat testers and different access technologies. Peru, Maine has no matching row. North Berwick has five months. Missing tests stay missing. Early and late use one quarter each. Dense requires at least 30 tests in each of the six months, an exploratory sensitivity cutoff.

## California comparison

- [CPUC December 2021 deployment](https://www.cpuc.ca.gov/-/media/cpuc-website/divisions/communications-division/documents/broadband-mapping/docs-uploaded-2023/household-deployment-by-county-as-of-dec-31-2021.pdf) uses the then-applicable 25/3 Mbps threshold. Served/all households were 98,304/108,846 in San Luis Obispo, 3,097,660/3,443,284 in Los Angeles and 12,706,784/13,612,650 statewide. Preserve CPUC's published rounded percentages.
- [FM3 survey](https://static1.squarespace.com/static/57165981f699bb6763045c26/t/66ad44c9d167c0090650a6cd/1722631370175/CarbonFree%2BCA%2BNuclear%2BEnergy%2BIssues%2BSurvey%2BAnalysis.pdf) commissioned by [Carbon Free California](https://www.prnewswire.com/news-releases/poll-strong-local-and-statewide-support-for-diablo-canyon-nuclear-power-plant-301551747.html) interviewed 620 registered voters statewide January 11–19, 2022 with an oversample yielding 217 host county interviews. Reported margins of sampling error were ±3.9 points statewide and ±6.7 for the host county. The Los Angeles subgroup precision is unspecified here. Use Q6 totals as printed, including rounding, rather than Q5’s general continuation wording. No inference test treats the state as independent.
- For Q4 2021 fixed tests, assign tile centers within [county polygons](https://github.com/plotly/datasets/blob/master/geojson-counties-fips.json) using FIPS 06079, 06037 and the union of California counties. Weight tile means by tests. Counts and results are in [california-performance.csv](california-performance.csv). Boundary approximations and self-selection limit precision. These means cannot be pooled with the M-Lab medians.
- Speedtest® by Ookla® Global Fixed and Mobile Network Performance Maps accessed December 31, 2026 from AWS. This repository aggregated the Q4 2021 fixed data. [Ookla data and license](https://github.com/teamookla/ookla-open-data) and the adapted California performance table are under [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/). M-Lab data are CC0.

## Reproduce

Run from this directory with Python 3.11 or later. The offline command prints [results.md](results.md) from the two small CSV inputs.

```sh
python3 analyze.py
```

Rank places equally, using average ranks for ties. Positive coefficients mean that larger values of the named measurement accompany stronger restriction votes. For each row omit one place at a time and recompute ranks. The exact two-sided permutation reference counts all assignments of the observed vote ranks to places with absolute correlation at least as large as observed. The code counts equivalent assignments using integer rank products. Dashes indicate omitted tests. These are exploratory, unadjusted comparisons. Place exchangeability is a hypothetical reference, given different geography, demographics and campaign conditions. Neither permutation values nor omission ranges correct selection bias.

To rebuild the performance inputs, save the eight public downloads in [sources.csv](sources.csv) under the listed filenames in a separate directory. The extractor checks SHA-256 before reading. Tested with DuckDB 2.0.1, NumPy 2.4.6 and Shapely 2.2.0. Running it replaces the two derived network CSVs. Vote and listing transcriptions remain separate.

```sh
python3 extract.py /path/to/downloads
python3 analyze.py > results.md
```
