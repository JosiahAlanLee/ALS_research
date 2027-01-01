# California and San Francisco disclosure checks

31 December 2026 · [Federal reconciliation](../finance/README.md) · [Related-party baseline](../reporting/README.md) · [SB 53 correspondence](../sb53/README.md)

**We verified an onward funding route, a former fiscal sponsor receiving service fees, and an advocacy organization sharing staff with a related foundation.** These records do not demonstrate the same money returning to its original donor or a campaign payment determining an enforcement decision. The comparisons include advocacy groups and commercial AI labs. A research lead or shared issue does not imply Effective Altruism affiliation.

## A traceable ballot campaign route

The [California Secretary of State extract](https://www.sos.ca.gov/campaign-lobbying/helpful-resources/raw-data-campaign-finance-and-lobbying-activity) records five transfers in 2021–22. Cari Tuna's major-donor reports show $9.5 million, and Dustin Moskovitz's report shows $750,000, to Open Philanthropy Action Fund's pandemic initiative committee (1415551). That committee reported the same amounts on the same dates to Californians Against Pandemics (1442218).

| Date | Amount | Donor filing | Intermediary filing | Recipient filing |
|---|---:|---|---|---|
| 2021-12-02 | $5,000,000 | 2640236 | 2640702 | 2644776 |
| 2022-03-10 | $1,500,000 | 2704034 | 2668547 | 2677681 |
| 2022-04-19 | $3,000,000 | 2704034 | 2704164 | 2708327 |
| 2022-07-26 | $600,000 | 2776056 | 2724907 | 2749399 |
| 2022-08-11 | $150,000 | 2776056 | 2724907 | 2749399 |

The [ledger](ballot.csv) matches amount and date across donor Form 461, the intermediary’s [Form 460](https://www.fppc.ca.gov/siteassets/documents/tad/forms/campaign/460.pdf) schedules A and D, and the recipient’s schedule A. Schedule E also reconciles in aggregate. The final committee reported **$10.25 million** from this route. Each disclosure represents a view of a payment. The matches cannot identify particular dollars in a pooled account. This campaign concerned pandemic preparation, separate from subsequent AI campaigns.

**The amendments matter.** In 2023, 11 Schedule C entries totaling $38,519.75 initially named the Open Philanthropy committee. Amendments to 2811196, 2828042 and 2851651 reattributed the entries to Californians Against Pandemics, General Fund, with memo flags. [Before and after](amendments.csv). We exclude them from cash totals. The filing changes alone do not explain why the original attribution changed.

## State election spending and the regulator

[Selected 2026 recipient entries](state.csv) · [Outgoing payments](payments.csv) · [Sponsor administrative memos](sponsor.csv) · [Search California filings](https://powersearch.sos.ca.gov/)

* Californians for Responsible Artificial Intelligence, sponsored by Encode AI Corporation (1480805), reported **$19,600** to Rob Bonta for CA Attorney General 2026 (1456428). Two distinct $9,800 entries appear in filing 3155609 on May 11 and in recipient filing 3156506 amendment 4 on May 16. The dates differ. The recipient also reported $9,800 from Anthropic on July 23 and −$9,800 on August 9 (3199564 amendment 2), net zero for that pair. These are campaign records. They do not establish personal receipt or a connection to the [DOJ subpoena announced October 1](https://oag.ca.gov/news/press-releases/part-ongoing-investigation-attorney-general-bonta-serves-investigative-subpoena).
* Through October 17 the Encode-sponsored PAC reported 28 Schedule D payments totaling $212,700. Recipient disclosures match 22 payments worth $177,300 by committee ID and amount. Two further $5,900 entries are plausible matches under “CA For Responsible Artificial Intelligence” without the source ID (3215347 INC722 on September 24 and 3215428 INC729 on September 23 versus the payer’s September 23 entries). Four payments totaling $23,600 lack a match. For those recipients the extracted Form 460 series ends before the relevant payment dates. The abbreviated entries are outside the ID-only receipt ledger. We compare recipient ID, amount and multiplicity. Timing, reporting windows and spelling can differ. The PAC's 19 sponsor administrative memos are excluded. Several have zero numeric amounts with costs in the descriptions.
* Smart Justice California Action Fund (1423131) reported $250,000 each on February 17 and September 11 to Abundant Future, labeled federal contributions. State filings 3137975 and 3199095 amendment 1 match federal [Q1, A-36](https://docquery.fec.gov/cgi-bin/forms/C00922229/1962725/) and [Q3, IA201](https://docquery.fec.gov/cgi-bin/forms/C00922229/2047581/). The federal committee ID in payments.csv is our crosswalk. The second federal entry includes the state ID. These are two payments totaling $500,000, separate from Public First Action’s $3.5 million. No grant-to-ad attribution follows.
* An OpenAI-sponsored child safety ballot committee (1486064) reported $10 million from OpenAI OpCo (3147426). A different housing committee (1485601) reported $500,000 each from OpenAI OpCo and Anthropic (3216010). The California Democratic Party (741666) reported $801,000 and $49,000 from Anthropic on August 5 (3198722 amendment 1). We preserve the original entity codes in the ledger. Three Anthropic-named rows elsewhere have individual or committee codes, so an unqualified corporate total would be misleading.

## What the state lobbying reports add

The [37 selected reports](lobby.csv) retain the latest amendment per filing through September 2026. [Form 635](https://lunar.fppc.ca.gov/content/dam/fppc/NS-Documents/TAD/Lobbying/Lobbyist-Form-Folder/635.pdf) totals cover all reported subjects that quarter. The two Form 645 records are kept separate.

Secure AI Project (1479390) listed SB 53 implementation in all three available 2026 quarters. The filings total **$278,653.19** across all subjects. Filing 3228468 names the Department of Justice among the offices on its implementation and AI safety line. That identifies an advocacy target. It does not identify a specific case, the requested interpretation or an agency response. The group's [public California policy proposals](https://secureaiproject.org/california-policy/) are another source for its positions. We cannot assign the entire amount to SB 53.

The Center for AI Safety Action Fund (1466974) named SB 1047 in the first three quarters of 2024 and reported no legislation or administrative actions lobbied in Q4. Anthropic, OpenAI and Encode listed SB 53 in 2025. Some narratives refer to attachments. Absence of a bill number from these fields alone is inconclusive.

## San Francisco

The [Ethics Commission](https://sfethics.org/disclosures/campaign-finance-disclosure/campaign-finance-disclosure-data) transaction search covered **187,447 rows** dated 2023–26. [Nine matches](city.csv) include three Schedule A receipts totaling **$1.25 million**.

* The [Muni committee](https://campaign.sfethics.org/elections/2026-11-03/committees/CA1479782.html) reported $500,000 from Anthropic on March 23 and $500,000 from OpenAI on June 5.
* The [housing committee](https://campaign.sfethics.org/elections/2026-11-03/committees/CA1492671) reported $250,000 from OpenAI OpCo on October 9. Its rapid notice and Schedule A share transaction ID INC139. Count once.
* Five Schedule E vendor entries totaling $529.22 flow in the other direction. The search produced no matching local campaign entry for Lightcone, Lighthaven or Effective Ventures in the three fields searched. This excludes employer attribution and does not test individual donors, unlisted aliases, nonprofit activity outside election filings or all indirect funding.

## Agreements and related parties

[Six IRS returns with archive links, object numbers and XML hashes](grants.csv) · [IRS Schedule R codes](https://www.irs.gov/pub/irs-pdf/f990sr.pdf)

**Lightcone and the Center for Applied Rationality (CFAR).** CFAR's 2025 Schedule D describes a March 20 fiscal sponsorship termination and transfer agreement with Lightcone Infrastructure Inc. It transferred project responsibilities, assets, liabilities and the membership interest in Lightcone Rose Garden LLC. The accounting transfer date was March 31. Schedule I separately reports $77,448 to Lightcone for project expenses and restricted fund reconciliation. Lightcone’s amended Schedule O describes a March 27 services agreement reimbursing labor plus 8% overhead. Part VII-B reports $752,501 for staffing and administration paid to CFAR. Lightcone expressly classifies CFAR as unrelated under Form 990 instructions. Different purposes explain why the two directions cannot be netted as grants. The returns summarize agreements. We did not obtain those signed instruments or the restricted-fund ledger.

**Manifold for Charity.** A [signed May 2024 project agreement](https://mani.fund/projects/lightcone-infrastructure/agreement) names Oliver Habryka as recipient and Lightcone Infrastructure as project. Clauses 2–5 restrict purpose, bar legislative influence and candidate intervention with grant funds, and provide for reporting and recovery. The charity’s 2025 Schedule I lists $128,278 to the corporation (EIN 92-0861538), including support for the Inkhaven residency. The agreement cannot be assumed to govern that later corporate grant. The same return separately reports $50,000 to The AI Policy Network for lobbying. Schedule C describes $125,000 in total direct lobbying through grants including foreign work. Do not add the overlapping amounts or transfer one grant's terms to another.

**Shared staffing.** Secure AI Project and Foundation for Secure AI report matching Schedule R code O amounts of $418,128 for shared personnel. The foundation’s code P and project's code Q describe a single $300,993 reimbursement from foundation to project. The returns do not establish how much of the reimbursement relates to the shared staff, California activity or any particular law.

**Political grant.** Encode AI Corporation's 2025 schedules C and I both identify $22,500 to the Republican Attorneys General Association. Schedule C also discusses PAC fundraising costs and reports $26,805 total political expenditures. The two $22,500 disclosures describe one grant. No record here links the association's grant to California DOJ or establishes a return payment.

## Reproduction

Run `python3 audit.py` and `python3 -B grants.py` for offline checks. To rebuild, keep raw data in a separate scratch directory. Download [CAL-ACCESS](https://campaignfinance.cdn.sos.ca.gov/dbwebexport.zip) as ca.zip. Run city.py there with Python requests and extract.sh there with Bash, GNU grep, awk, cut and unzip. From this directory run `python3 audit.py /path/to/scratch`. Save the five IRS archive URLs from grants.csv as 07A.zip, 08A.zip, 11A.zip, 11B.zip and 11C.zip in scratch and run `python3 -B grants.py /path/to/scratch`. Compare outputs with the snapshot. Live data can change.

The search terms are in extract.sh. The city check uses word boundaries against transaction, filer and intermediary names. The state tables are targeted case studies with a separate ID search, not a statewide census. The state check uses the highest cover amendment and excludes memo rows from Schedule A totals. Names in parentheses are stripped from displayed contributor names. No employer field is used to assign an individual's giving. Accounting matches, corporate sponsorship and agency lobbying disclosures require separate evidence before inferring direction of a regulatory decision.
