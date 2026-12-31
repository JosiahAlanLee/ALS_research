# Ohio data center approvals and restriction votes

[Decision ledger and sources](events.csv) · [Coverage by municipality](results.md) · [Block aggregates](ohio.csv) · [Original pilot](../README.md)

**The answer depends on which decisions we compare.** The two places granting planning approvals had a median of 69.18% fiber availability in June 2025, compared with 52.72% in the eleven Ohio places where voters subsequently passed restrictions. But New Albany alone was below that benchmark (43.69%) and Rossford was above it (94.67%). In a two-place sample, the median is simply their average.

The two places granting tax agreements had a median of 28.97%. Pooling the four official decisions would put their median at 37.38%, reversing the direction of the planning comparison. The same ordering holds for June 2026. Cable coverage was high across groups. These observations cannot tell us whether better broadband makes residents more willing to host a facility.

## What each decision authorized

* [New Albany](https://newalbanyohio.org/wp-content/uploads/2026/04/Approved-Minutes-and-Appendix-26-0406-PC-Meeting.pdf#page=15) granted conditional final development plan approval to Stack in December 2025. A later modification counts as the same project.
* [Rossford](https://www.13abc.com/2026/11/12/rossford-planning-commission-approves-special-use-permit-preliminary-site-plan-data-center/) granted a special use permit and preliminary plan approval in November 2026. This records the planning stage only. A [subsequent size-limit proposal](https://www.13abc.com/2026/12/30/rossford-sets-march-2-special-election-data-center-size-limit/) was scheduled for a March election.
* [Marysville](https://columbusrealtors.com/political-news/december-4-2025) and [Canton](https://www.aol.com/articles/canton-grants-tax-breaks-three-190050000.html) approved project-specific tax agreements. These votes establish fiscal support. They do not establish construction or public consent.
* [Piqua](https://ohiorecord.org/guides/ohio-data-centers/ohio-data-center-votes) granted a utility franchise before residents voted for a size restriction. We retain Piqua once in the original ballot group. Removing it lowers that group's June 2025 median fiber reach to 50.70%.

The four additional Ohio municipalities bring the wider pilot to 23 distinct places, including eight Maine towns outside this comparison. These are selected examples from public records and local reporting, with decisions between December 2025 and November 2026. We have no representative sampling frame of applications or final dispositions. The [national November 3 ballot review](https://news.ballotpedia.org/2026/11/06/voters-favored-limiting-data-center-development-in-40-of-41-local-ballot-measures-on-nov-3/) identifies Harwood's rejection of a review rule as the exception to the restrictive trend. That vote did not approve a named project.

## Timing and replication

June 2025 predates all listed decisions, though proposals or earlier projects could already have affected investment. June 2026 is a sensitivity check that postdates the two December decisions. We use the [same public Esri FCC BDC block layer and Census geography](../fcc-bdc/README.md#sources-and-definitions) as the original pilot. We matched 7,165 blocks in 2020 Ohio incorporated-place boundaries. The June 2026 layer's 12-month historical fields supply June 2025 values. For each vintage the denominator sums served, underserved and unserved serviceable locations. Blocks with all counts null contribute no locations and are counted separately. Each numerator counts locations with low-latency 100/20 Mbps service via that technology. A location can qualify for both. Each municipality gets the same weight.

Run Python 3.11+ with assertions enabled. From this directory run `python3 -B compare_oh.py` to check all eleven overlapping 2026 totals against the original study and reproduce results.md. The `--packet` option emits the summary reviewed by Mistral and Qwen. All arithmetic uses Python. To recollect, run collect_oh.py by absolute path from an empty scratch directory. It checks the rolling release before writing ohio.csv.

For a test of project acceptance, sample applications before consulting coverage, match approvals and denials by deciding body, project scale and stage, and track withdrawals separately. Keep resident votes in a separate analysis.
