# Do communities with worse connections vote against large infrastructure?

[Infrastructure trust hypothesis](../infrastructure-trust.md) · [All local results](results.md) · [Data and replication](methods.md) · [Trust and service history](service-history/README.md) · 2026-12-31

**The pilot found no consistent relationship between poorer broadband and stronger opposition.** Places with good connections also voted heavily for restrictions. This weakens the simple prediction that present network performance explains local opposition. It leaves open whether past failures, broken promises or poor repair service affect trust.

We compared 19 communities that voted on data center restrictions on November 3, 2026, and examined a separate California nuclear survey. The [local vote counts](votes.csv) total 72,307 yes and no votes. Each community counts once in its comparison. All the selected restrictions passed. This design measures the size of a majority where an issue reached the ballot. It cannot explain why other communities never put a measure to voters.

[Ohio approvals comparison](approvals/README.md) adds four municipalities. The two planning approvals and two tax agreements give different results, so the original voter sample stays separate.

The [matched decision audit](matched/README.md) follows seven projects through review. The [lobbying and enforcement study](matched/influence.md) traces proposed amendments, enacted duties and remedies separately.

## Data center votes

If poor connections predicted stronger opposition, higher download speeds and wider fiber coverage should accompany fewer votes for restrictions. Higher latency, meaning longer delays, should accompany more votes for restrictions. The table uses Spearman rank correlations, ranging from −1 to +1. A value near zero indicates little consistent ordering across places.

| Network measure | Ohio prohibitions | Maine temporary pauses | Interpretation |
| --- | ---: | ---: | --- |
| Download speed | −0.02 (11) | −0.49 (6) | The Ohio ordering is almost flat. Maine’s association reverses across time windows. |
| Latency | −0.27 (11) | +0.49 (6) | The signs differ. Among Maine towns with at least 30 tests each month, the value falls to +0.10. |
| Largest listed fiber provider’s reach | +0.16 (10) | −0.04 (7) | Neither estimate is robust to omission of individual communities. |

**Ohio.** Granville and Hubbard both approved restrictions by more than three quarters of votes cast on the question. Their download measures were 73.7 and 469.7 Mbps respectively. The [seven verified over-25-MW measures](results.md) gave a positive speed correlation of +0.32. This smaller group helps check sensitivity to ballot wording.

**The [FCC replication](fcc-bdc/README.md) changes the fiber finding.** On the same ten Ohio places, the two commercial estimates gave +0.16 and −0.57. Using the largest provider reporting fiber to the premises gives −0.515. Substituting Spectrum cable for Spectrum fiber alone changes that to +0.358. The substitution can explain the direction of the reversal. The underlying commercial calculation remains unknown. The table above preserves the original listing comparison. Use the FCC estimates for technology-specific coverage.

**Maine.** Seven towns voted for roughly six-month pauses. For the six with speed data, the download correlation went from −0.60 in late 2025 to +0.26 in spring 2026. Adding North Berwick’s size-based prohibition changes the question and raises the full-period latency correlation to +0.64. [The results table](results.md) shows both specifications and all omissions.

## Nuclear power

### Wiscasset and seven other Maine towns

[Local reporting on Wiscasset](https://mainemorningstar.com/2026/05/11/how-a-data-center-derailed-240000-for-affordable-housing-in-wiscasset/) describes how the former Maine Yankee plant’s electrical infrastructure attracted development interest. In 1987, **26.3%** of Wiscasset voters answering [Question 1](https://lldc.mainelegislature.org/Open/Elections/Returns/1987/elec_19871103b.pdf#page=33) voted against continued operation of qualifying nuclear plants. In 2026, **65.7%** backed a temporary data center pause. Those decisions involved different generations of voters and different stakes.

Across all eight towns the correlation between historical nuclear opposition and the 2026 restriction share was **−0.12**. Among the seven pause votes it was **−0.04**. The earlier vote provides a check on longstanding differences among places. Modern broadband cannot explain a vote taken in 1987.

### Diablo Canyon, California

Here the telecom measures precede the opinion survey by weeks. [FM3’s January 2022 survey, question 6, slides 11–12](https://static1.squarespace.com/static/57165981f699bb6763045c26/t/66ad44c9d167c0090650a6cd/1722631370175/CarbonFree%2BCA%2BNuclear%2BEnergy%2BIssues%2BSurvey%2BAnalysis.pdf#page=12) asked about continued operation past 2025. The two explicitly identified counties are shown alongside the overlapping statewide benchmark. The percentages include undecided respondents.

| Area | Households offered ≥25/3 Mbps | Fixed download | Latency | Support extension | Oppose extension |
| --- | ---: | ---: | ---: | ---: | ---: |
| San Luis Obispo County, host | 90.3% | 132.5 Mbps | 23.1 ms | 74% | 23% |
| Los Angeles County | 90.0% | 203.6 Mbps | 16.0 ms | 49% | 41% |
| California | 93.3% | 204.1 Mbps | 19.1 ms | 56% | 33% |

The host county had **18 percentage points less opposition** than Los Angeles County despite slower measured downloads and similar advertised availability. This runs against the simple prediction. The [California availability table](https://www.cpuc.ca.gov/-/media/cpuc-website/divisions/communications-division/documents/broadband-mapping/docs-uploaded-2023/household-deployment-by-county-as-of-dec-31-2021.pdf) and [independent calculation from Ookla tiles](california-performance.csv) describe different populations from the surveyed voters. Two counties cannot isolate host employment, familiarity, risk perception or demographic differences. This was an extension question about an existing facility. It did not ask about building a reactor for a data center.

## What still needs testing

The missing observation is whether the **same resident** experienced service failures, lost trust and then opposed a project. Public speed tests miss people who cannot connect. They do not measure outage hours, repair delays, price increases or promises left unfulfilled. These limitations also apply to the [communications investment ledger](../../communications-infrastructure/infrastructure-investment-ledger.md).

The next study should include places without ballot campaigns and proposals that won approval. Match pre-announcement outage hours and complaint resolution times to a representative local survey. Ask about project benefits, utility costs and prior service experiences separately. The [proposed survey experiment](../infrastructure-trust.md) can test whether an enforceable local commitment changes opinions.
