# Did service failures erode trust before infrastructure votes?

[Community pilot](../README.md) · [Place records](places.csv) · [Electric utility records](electricity.csv) · 2026-12-31

**Some residents explicitly distrusted the officials making development decisions. The missing link is whether past service failures caused that distrust.** Across the original 11 Ohio and eight Maine communities we found complaints, delayed connections, rising electricity prices and a regulatory finding of poor customer service. None of the sources follows the same people from a service problem through a change of trust to a vote. The California evidence concerns a different decision about an existing nuclear plant.

## Which institution did people distrust?

- **Sunbury, Ohio.** In [October 2026 interviews](https://insideclimatenews.org/news/19102026/ohio-data-centers-us-senate-race/), supporters of restrictions questioned whether either political party would hold technology companies accountable. Neighbors discussed farmland and development near their homes. The interviews establish a concern about representation. They cannot tell us how common it was among city voters or whether broadband experiences prompted it. The restriction won 78.6%.
- **Wiscasset, Maine.** The town signed a confidentiality agreement on August 19, 2025. [The local paper obtained the unredacted agreement](https://www.wiscassetnewspaper.com/node/273584) when it expired a year later, before the vote. The documents establish a limit on what the public could see during negotiations. They provide no measure of how residents responded. Wiscasset recorded the smallest majority for a pause in this sample.
- **Central Maine Power (CMP).** The [Maine commission’s 2020 annual report, p. 24](https://www.maine.gov/mpuc/sites/maine.gov.mpuc/files/inline-files/2020-Annual-Report-Final-Version.pdf#page=24) documented serious call center problems during 2016–19 and required independent oversight and a process for unresolved high-usage complaints. That finding supports a specific failure in handling customer problems. It does not establish that disputed bills were all wrong or that residents lost faith in the regulator.

## How much of the broadband promise reached homes?

| Location and scope | Commitment and delivery evidence | What remains open |
|---|---|---|
| Freedom and four other Maine towns | [Waldo Broadband Corporation](https://www.waldobroadband.org/) reports June 2024 grant approval and on-time mainline construction. In September 2026 the state extended the October 15, 2026 deadline for drops and installations to June 30, 2027. | Some household work remained beyond the original schedule. The extension preceded the vote. No proven default or count of affected Freedom voters. |
| Ashtabula County, including the Conneaut area | [County report, Q4 2025, p. 4](https://www.ashtabulacounty.us/DocumentCenter/View/9365/2025-4th-quarter#page=4) recorded fiber available for **at least 54 of 1,125** Brightspeed award addresses. Charter was approaching construction for 1,355 locations. The county lacked an update on Windstream’s federal project. | A lower bound on availability at one checkpoint. Subtracting 54 from 1,125 would overstate what we know about outstanding work. No confirmed city-level breach or election-day completion figure. |
| Defiance and Williams counties | [Ohio’s August 2024 awards, pp. 1–3](https://content.govdelivery.com/attachments/OHIOGOVERNOR/2024/08/20/file_attachments/2972481/Attachment.pdf) list $17,269,871 for a project targeting 6,053 households across two counties. The same round includes multicounty projects covering parts of Butler, Lucas, Ashtabula and Trumbull counties. | An award does not establish payment or service at a given address. We assign none of these dollars to a city. |

The [FCC complaint data](https://opendata.fcc.gov/resource/3xyp-aqkj.json) yielded **151 internet complaints** in matching state and city labels during 2020–25. Ohio contributed 125 and Maine 26. Across both, 57 concerned availability, 47 billing and 19 speed. The FCC does not verify these reports. A zero means no matching report. Freedom had zero during that window. Its project extension came later, in 2026. People may complain elsewhere, and complaint categories do not identify outage duration.

**Phone complaints.** The same [FCC aggregate query](sources.json) returned 641 phone reports in those state and place labels, 552 in Ohio and 89 in Maine. [The CSV](places.csv) preserves all nine categories separately. Setting aside 468 unwanted calls, two junk faxes and 15 privacy reports leaves 156. Of these, 34 concerned availability, 32 equipment, seven interference, 58 billing, six unauthorized charges and 19 number portability. The 66 availability and equipment complaints are leads for investigation. These categories cannot establish copper service, physical failures or outage duration.

Peru had one phone billing report. Wiscasset had two billing reports and one availability complaint. Neither place had a matching internet complaint. Freedom had only an unwanted call in the phone series. Tracking both services changes which places appear to have disputes.

The [USAC Connect America Fund map](https://opendata.usac.org/High-Cost/High-Cost-Connect-America-Fund-Broadband-Map-CAF-M/r59r-rpip) had reported deployments under **13 of 19** matching labels through filing year 2025. The table separates program counts to avoid double counting across funds. Blank means no matching row. Neither mailing labels nor complaint city names reliably trace voting boundaries. Without comparable subscriber denominators we do not rank towns by complaint volume or treat funded locations as subsidy dollars, unique homes or proof of successful installation.

## Did earlier energy votes predict data center opposition?

We compared [Maine’s 2021 Question 1](https://www3.maine.gov/sos/elections-voting/election-results-data/election-results-2021) on transmission corridor restrictions and legislative approval with [2023 Question 3](https://www3.maine.gov/sos/elections-voting/election-results-data/election-results-2023) on creating Pine Tree Power, a consumer-owned utility. These test whether towns repeatedly favored related policy changes. Neither question asked about trust. A voter could oppose both an investor-owned utility and its proposed replacement.

| Maine town | 2021 corridor restrictions | 2023 public ownership proposal | 2026 data center restriction |
|---|---:|---:|---:|
| Brownfield | 67.7% | 31.6% | 77.8% |
| Eliot | 58.0% | 30.5% | 76.5% |
| Freedom | 70.1% | 36.5% | 74.2% |
| Peru | 63.7% | 19.0% | 76.1% |
| Sabattus | 59.2% | 18.0% | 66.4% |
| Wells | 56.8% | 24.4% | 81.9% |
| Wiscasset | 57.3% | 31.0% | 65.7% |
| North Berwick, size limit | 63.5% | 26.3% | 78.4% |

For the seven pauses, the Spearman rank correlations with the [2026 yes share](../votes.csv) were **−0.107** for the corridor and **+0.036** for utility ownership. Omitting one town at a time gave ranges of −0.429 to +0.429 and −0.314 to +0.257 respectively. Including North Berwick gave −0.095 and −0.071. Each town counts once, using yes divided by yes plus no, excluding blanks. All eight favored the 2021 restrictions, rejected the 2023 proposal and favored the 2026 restrictions. Only the size of those majorities varies. Turnout and voters changed over time. The small, selected sample cannot rule out a trust effect.

## Electricity prices and outages can move in different directions

[US EIA Form 861](https://www.eia.gov/electricity/data/eia861/) supplies utility-wide averages. The 2021 to 2025 comparison includes a separate 2024 observation to show how major events affect outage measurements.

| Utility | Residential cents/kWh, 2021 → 2025 | Nominal change | Annual minutes interrupted per customer, 2021 → 2024 → 2025 |
|---|---:|---:|---:|
| Central Maine Power | 16.46 → 27.41 | +66.5% | 327 → 1,894 → 318 |
| Ohio Power | 13.01 → 18.97 | +45.8% | 231 → 272 → 221 |
| Ohio Edison | 12.37 → 16.01 | +29.4% | 162 → 234 → 244 |
| Toledo Edison | 13.00 → 16.49 | +26.8% | 167 → 121 → 110 |
| Duke Energy Ohio | 11.20 → 16.83 | +50.2% | 144 → 321 → 178 |
| Dayton Power & Light | 9.26 → 16.12 | +74.2% | 180 → 503 → 168 |
| City of Piqua | 11.70 → 13.21 | +12.9% | 78 → 26 → 18 |

CMP’s 2024 average falls from 1,893.5 to **215.4 minutes** when major event days are excluded. Piqua’s municipal system saw shorter total interruptions alongside rising unit prices and a 66.6% vote for restrictions. A single measure of deterioration would obscure these differences.

Prices equal 100 times bundled residential revenue in thousands of dollars divided by MWh sold. They exclude delivery-only accounts and vary with consumption and customer mix. Fuel costs, storm recovery and rate design can change prices independently of data centers. Minutes use IEEE SAIDI including major events. The CSV also reports minutes excluding major days and the average number of interruptions (SAIFI). These selected systems illustrate regional conditions. Their averages cannot be assigned to individual towns or used as internet downtime.

## California before the January 2022 Diablo Canyon survey

The [original survey comparison](../methods.md) found 23% opposition to extending operations in San Luis Obispo County and 41% in Los Angeles County. We use only prior service periods here.

- **Outages.** A 2020 Spectrum interruption [disrupted classes in Atascadero](https://www.ksby.com/news/local-news/charter-spectrum-internet-outage-affects-virtual-learning-in-parts-of-northern-slo-county). A separate [2018 outage involved truck damage](https://www.ksby.com/news/2018/05/17/northern-slo-county-experiences-widespread-internet-outage). In Los Angeles County the [FCC’s October 27, 2019 snapshot, p. 3](https://docs.fcc.gov/public/attachments/DOC-360454A1.pdf#page=3) recorded 16 of 7,056 cell sites down. These incidents involve different networks and cannot establish which county had worse service.
- **Affordability.** For December 2021, [USAC’s Emergency Broadband Benefit county workbook](https://www.usac.org/wp-content/uploads/about/documents/acp/EBB-Households-and-Claims-by-County-May-2021-Dec-2021.xlsx) records 3,139 claimed subscribers and $148,989.84 in service support in San Luis Obispo County, versus 303,355 and $14,564,714.61 in Los Angeles County. These manually checked service-month claims cover household assistance. Population and eligibility differ. They reveal neither construction spending nor take-up rates.
- **Electricity.** From 2020 to 2021 bundled residential prices rose 9.4% at PG&E, 2.7% at Los Angeles Department of Water and Power and 17.1% at Southern California Edison. Their 2021 all-event outage averages were 626, 140 and 180 minutes respectively. These are utility territories, so comparing them directly with county opinion would misclassify respondents.
- **Trust.** A [late 2021 survey of 1,500 Latino Los Angeles County residents, Q24d](https://www.calstatela.edu/sites/default/files/Click-Here-for-Topline-Results.pdf#page=10) found 48% trusted local government to respond always or most of the time and 52% some of the time or never. [San Luis Obispo’s 2007 survey, figure 15](https://www.slocounty.ca.gov/departments/administrative-office/forms-documents/data-and-reports/2007-county-of-slo-citizen-survey#page=22) scored county listening at 52 out of 100. Different questions, populations, units and years preclude a county trust ranking. Neither survey links these answers to nuclear preferences.

## What would change the conclusion?

The most informative follow-up would compare households whose connections slipped past the original deadline with households connected on time in the same project. Record original and amended milestones, availability, requested installation, actual connection and repair dates separately. Include people who declined service. Ask the same respondents before and after delivery about trust in the provider, regulator, municipal government and developer separately, then ask about a specific proposal. Measure proximity, price changes at fixed usage, weather exposure, local employment, prior politics and water or land concerns. Include communities that approved projects and places without ballot campaigns. Differences in terrain or customer choice could otherwise look like a trust effect.

## Replication

From this directory run `python3 analyze.py` with Python 3.11 or later. To rebuild both CSVs install openpyxl and run `python3 extract.py /path/to/external/cache` followed by the analysis. [Source URLs and aggregate queries](sources.json) include the separately checked California subsidy workbook. The extractor reads Maine town returns, FCC phone and internet complaint categories from 2020–25, USAC deployment sums and EIA reliability and sales worksheets. It matches exact uppercase city and state pairs, including Granville for the village. The Maine returns use trimmed municipality names. The aggregate queries retrieve no complainant identities. Live agency tables can be revised. The committed CSVs preserve this comparison.
