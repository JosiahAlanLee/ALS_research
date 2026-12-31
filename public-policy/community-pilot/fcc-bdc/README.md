# Does counting Spectrum cable as fiber reverse the Ohio result?

[Place and correlation tables](results.md) · [Provider totals](providers.csv) · [Coverage totals](coverage.csv) · [Original pilot](../README.md) · 2026-12-31

**Yes, the substitution can reverse the sign.** The public data cannot establish how BroadbandNow produced its figures. For analysis of fiber availability, use the FCC-based columns below. Keep the commercial listings for auditing the earlier result.

## What changed

Each place gets one vote share, yes divided by yes plus no on the data center restriction. Higher positive correlations mean wider reach accompanies stronger support for restrictions. We held geography, release, denominators, other providers and vote shares fixed. In each place we ranked the largest fiber provider. Then we replaced only Spectrum’s fiber count with its cable count and selected the largest provider again. The substitution is a hypothetical classification error.

| Places | Largest FTTP | With substitution | Any FTTP at 100/20 | Any cable at 100/20 |
|---|---:|---:|---:|---:|
| Original Ohio 10 | −0.515 | +0.358 | −0.503 | +0.273 |
| All Ohio 11 | −0.482 | +0.273 | −0.473 | +0.200 |
| Maine 7 pauses | −0.286 | −0.071 | −0.286 | +0.286 |
| Maine 8 including North Berwick | −0.405 | +0.167 | −0.405 | +0.405 |

The original ten exclude Upper Sandusky because its listing postdates the vote. On these ten, the December 2025 any-provider fiber estimate was −0.491. Leaving out each place once kept June 2026 largest-provider fiber negative (−0.583 to −0.417) and the substituted result positive (+0.117 to +0.500). Hubbard rose from first to ninth in ascending coverage rank and Trenton from fourth to tenth. Oregon's unchanged value fell from seventh to first as other places moved past it.

The paired change was +0.8727. Holding both coverage rankings fixed, 203,696 of 3,628,800 permutations of Ohio vote shares produced an absolute difference at least that large (p = 0.0561 under exchangeable votes across places). The single fiber estimate has p = 0.1334. These are exploratory comparisons selected after seeing the original discrepancy. They cannot establish that poor service causes opposition or explain individual votes. All 19 places passed restrictions. The pilot cannot estimate the probability of passage.

## How closely did the listings match?

All 16 Spectrum figures were closer to Spectrum cable than Spectrum FTTP. Only five were within five percentage points of cable. Median absolute gaps were 10.9 points for cable and 86.5 for FTTP. The saved [commercial pages](../methods.md#coverage-and-service-quality) show the same number on Spectrum’s general availability card and the Fiber row in all 16. Their speed tables label Spectrum cable. The listing range starts at 33%, below the audit's stated minimum of 67.8%.

* Pataskala listed 95.4%. Spectrum reported 6,493 cable and 213 FTTP locations out of 6,688. Other fiber providers bring any-provider qualifying fiber to 13.62%.
* Hubbard listed 88.4%. Spectrum reported 3,200 cable and 39 FTTP locations out of 3,216. Changing just Hubbard and Pataskala to the original alternate listings leaves rho at +0.152.
* Brownfield is a warning against treating closeness as a match. Its 33% listing is far from both 2 cable and 873 fiber locations out of 927.
* Eliot listed Xfinity at 0.9%. Xfinity reported 30 FTTP locations (1.03%) and 2,837 cable locations (97.86%) out of 2,899. This supports a distinction in this example. One town cannot establish a company-wide rule or identify the fiber protocol.

## Sources and definitions

We used [Esri Living Atlas, FCC Broadband Data Collection June 2026](https://www.arcgis.com/home/item.html?id=e1343efcefc344709057260ee57290a0) on December 31, 2026. The [metadata](https://www.arcgis.com/sharing/rest/content/items/e1343efcefc344709057260ee57290a0?f=json) identify the release. The rolling service URL retains an older date. [Blocks](https://services8.arcgis.com/peDZJliSvYims39Q/arcgis/rest/services/FCC_Broadband_Data_Collection_December_2024_View/FeatureServer/4) supply total broadband serviceable locations (BSLs) and technology tiers. [Related records](https://services8.arcgis.com/peDZJliSvYims39Q/arcgis/rest/services/FCC_Broadband_Data_Collection_December_2024_View/FeatureServer/7) supply provider counts at any speed. This is a public aggregation of provider filings. It includes all reported BSLs, without a residential-only filter. It measures reported availability. Subscriptions, installed lines and performance require separate evidence.

[2020 Census PL files](https://www2.census.gov/programs-surveys/decennial/2020/data/01-Redistricting_File--PL_94-171/) identify incorporated places in Ohio (including Granville village) and county subdivisions in Maine (whole towns). All 3,997 block IDs matched. 464 had null current totals and contributed no locations. The rest contained 76,116 BSLs. Boundary changes since 2020 and differences from commercial market areas or 2026 voting boundaries remain possible.

* [FCC code 50](https://help.bdc.fcc.gov/hc/en-us/articles/5290793888795-Fixed-Technology-Codes) requires fiber to the premises. Code 40 includes coax and hybrid fiber-coax. The data cannot isolate HFC alone. Each of 7,634 provider rows had a unique block, FCC registration number (FRN) and technology combination. A missing provider-technology pair contributes zero reported locations. Each FRN is treated separately, including affiliates. Spectrum uses 0025646373.
* In the results, largest means the maximum code 50 count for one FRN divided by all BSLs. Swap uses code 40 for Spectrum in that calculation. Fiber and Cable count locations served by any provider of that technology at low latency and at least 100/20 Mbps. A location may have both. Prior columns use six-month historical fields and their own denominators. The 25 columns include the 25/3 tier. For any-speed reach, min and max sum block bounds using the larger of qualifying reach and the biggest provider, and the smaller of total locations and summed provider counts. Provider overlaps prevent exact any-speed unions.
* Listing and alternate refer to the two [original sources](../votes.csv). Repair replaces Spectrum-led listings with largest BDC FTTP, leaving Oregon unchanged. Two changes just the two Ohio examples to alternate listings. Percentages are rounded for display only. Exact p values use two-sided rank permutations. Sensitivity ranges omit one place at a time.

## Replication

Run Python 3.11+ with assertions enabled from this directory.

```sh
python3 -B compare.py
python3 -B check.py
python3 -B shift.py
python3 -B compare.py --packet
```

The packet gives local reviewers computed values and explicit sign flags. Python determines the results. A Mistral and Qwen review misread the reversal and a later response overstated statistical certainty. Neither assessment enters the tables.

To refresh from public sources, run collect.py then aggregate.py by absolute path from a fresh empty scratch directory. The collector checks the rolling release and stops when the vintage changes. Aggregation writes the two summary CSVs beside the scripts. Regenerate results.md with compare.py and run the checks. The original commercial pages can change. The listing audit used the saved editions recorded in votes.csv.
