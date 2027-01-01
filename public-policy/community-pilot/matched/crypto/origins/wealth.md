# Wealth, donor-advised funds and grant recipients

31 December 2026 · [Funding ledger](README.md) · [Vehicles and evidence gaps](vehicles.csv) · [Comparison](comparison.csv) · [Check of the Berkeley essay](berkeley.md)

**The cleanest donor-to-recipient evidence comes from Jaan Tallinn’s own list of disbursements.** He identifies three personal donor-advised funds (DAFs). His payments can be compared with sponsors’ tax returns. Separately, a $1.309 billion transfer connects Silicon Valley Community Foundation (SVCF) to a charity endowed by Jed McCaleb. The public filings do not reveal the originating account. Sharing a sponsor does not establish that donors shared a fund.

## Jaan Tallinn

[Ambient Sound Investments](https://www.asi.ee/) describes the four Skype engineers’ minority stake, sold to eBay in 2005. [Tallinn](https://asi.ee/team) later [described most of his wealth in 2020 as crypto](https://fortune.com/2020/11/13/jaan-tallinn-ai-safety-bitcoin-cryptocurrency-elon-musk/). Neither source estimates his current portfolio.

**The price link is explicit.** In his [2019 pledge and results](https://jaan.online/philanthropy/2020_2024_pledge.html), Tallinn set an annual minimum for 2020–24 equal to the greater of $2 million or 20,000 times that year’s lowest ETH price in dollars. Using his published prices gives a combined floor of **$102,241,600**. His five headline grant figures sum to **$146.8 million**. He includes $1.9 million to regrantors in 2021 and $1.3 million in software and administration in 2023, while excluding $2 million of overhead in 2024. This is a self-reported series with changing coverage. [Annual arithmetic](pledge.csv)

His [disbursement list and key](https://jaan.online/philanthropy/donations.html) identify the routes below. The downloaded [CSV](https://jaan.online/philanthropy/donations.csv) ends March 31, 2025. The totals cover all available dates and purposes for each route, including transfers to intermediaries.

| Donor’s code | Intermediary | Recorded disbursements |
| --- | --- | ---: |
| TCF | Tallinn Community Fund at SVCF | $1,215,000 across 14 entries |
| FP-US | His US DAF at Founders Pledge | $70,413,893 across 241 entries |
| FP-UK | His UK DAF at Founders Pledge | $16,018,266 and £70,000 across 67 entries |

[Route totals](routes.csv) also show six direct ETH entries totaling 139.5 ETH and one 50 BTC transfer to Faculty Science. The latter is a company. These counts describe the file’s currency column. Tallinn also discussed an earlier 350 ETH Faculty gift in [Fortune](https://fortune.com/2020/11/13/jaan-tallinn-ai-safety-bitcoin-cryptocurrency-elon-musk/) that the file does not capture as an ETH entry. The grants, DAF totals and direct token rows overlap in time. Do not add them to the pledge figures.

**SFF is a separate arrangement.** [BERI’s 2019 handoff](https://www.existence.org/blog/2019-08-25-tallinn-grants-future) describes a $2 million grant to the Survival and Flourishing Fund at SVCF. [SFF](https://survivalandflourishing.fund/about) confirms the same-name DAF and use of other DAFs. Tallinn calls SFF grants regrants of earlier support to BERI. The program’s DAF is distinct from his personal TCF. A recommendation can precede, follow or differ from a distribution.

### 2024 cross-check

The [donor entries](tallinn-2024.csv) group by route and recipient. The [institutional grants](institutional.csv) come from IRS Schedule I. We compared FP-US with Founders Pledge Inc and tested SFF plus SFF-spec against SVCF as a possible sponsor. The latter is a hypothesis for each payment. We selected ten recipients relevant to this investigation after reading the filings. **11 of 16 annual amounts agree exactly.** The sample was selected for tracing, so the fraction is descriptive only.

| Recipient | Donor route | Donor list | Sponsor filing |
| --- | --- | ---: | ---: |
| Center for Applied Rationality (CFAR) | SFF group | $2,290,000 | $2,290,000 |
| Lightcone Infrastructure | SFF group | $590,000 | $590,000 |
| Palisade Research | FP-US | $726,000 | $726,000 |
| Palisade Research | SFF group | $80,000 | $80,000 |
| Artificial Intelligence Forecasting | FP-US | $315,000 | $315,000 |
| MIRI | FP-US | $45,500 | $45,500 |
| MIRI | SFF group | $50,000 | $50,000 |
| Effective Ventures USA | SFF group | $230,000 | $422,311 |
| Rethink Priorities | SFF group | $75,000 | $5,118,886 |

See [all 16 comparisons](comparison.csv), including the five differences. The donor list provides attribution and purpose. The returns provide annual institutional totals. An exact match strengthens the proposed routing without identifying the underlying DAF, cryptocurrency or ultimate beneficiary. A difference leaves amounts unattributed. Count a matching payment only once.

## Jed McCaleb

[Ripple](https://ripple.com/insights/the-stand-is-finally-out-of-tacos/) reports an original **9 billion XRP** holding in 2012. Its 2016 settlement required McCaleb to donate **2 billion XRP** to a DAF. Ripple chairman Chris Larsen identified [SVCF to the San Francisco Chronicle](https://www.sfchronicle.com/business/article/Silicon-Valley-foundation-s-crypto-assets-14029709.php). The report also describes Larsen’s own separate XRP giving. We have no public account title or transaction chain from McCaleb’s settlement to a particular later grant.

There is stronger evidence about a later cash transfer.

1. [SVCF’s 2023 return, Schedule I, row 1142](https://www.svcf.org/assets/img/media/SVCF-2023-990-PDC.pdf#page=123) records **$1,309,000,000 cash** for Further Future Foundation, EIN 92-1117448, with zero noncash assistance.
2. [Navigation’s 2023 return](https://projects.propublica.org/nonprofits/organizations/921117448/202433209349325783/full) identifies the same EIN and former name. Its entire annual contribution line equals that amount. [Navigation](https://www.navigation.org/about) identifies McCaleb as the source of its founding endowment. Neither record identifies the original DAF or which assets were sold.
3. In 2023–25 Navigation reported $38.7 million paid to [Vanguard Charitable](https://www.vanguardcharitable.org/), a DAF sponsor, and $43.82 million to Humane America Animal Foundation. Navigation describes nonbinding recommendations in 2024 and 2025. These are separate recipient totals. The grants to Vanguard do not prove that McCaleb holds a personal Vanguard account or that its grants funded AI policy.

[Astera Institute](https://astera.org/team/jed-mccaleb/) is another McCaleb-founded organization. Its 2023–25 Form 990-PF filings identify him as a contributing manager. Keep that private foundation, Navigation and the unnamed settlement account separate. [Filing IDs, hashes and links](wealth-sources.csv)

## Ben Delo

[His biography](https://delo.org/about-ben-delo) attributes the Oxford fellowship gift to half his first major BitMEX dividend. [Oxford](https://www.cs.ox.ac.uk/news/1586-full.html) confirms a **£5 million endowment** in 2018. This is affirmative evidence of crypto-business wealth financing a gift outside the EA sample. The payment asset remains unspecified.

[Centre for Long-Term Resilience, annual report, PDF p. 5](https://www.longtermresilience.org/wp-content/uploads/2024/07/CLTRs-Annual-Report-2021.pdf#page=5) credits Delo with roughly **£430,000** of seed funding in 2019. Its later support also illustrates another route. Tallinn lists two July 2024 SFF-spec payments to Founders Pledge for CLTR totaling $110,000. SVCF reports an equal annual cash grant to Founders Pledge. These gifts came years apart.

[His lawyers told the Guardian](https://www.theguardian.com/politics/2026/mar/18/crypto-billionaire-ben-delo-westminster-political-base-the-sanctuary-hosting-anti-woke-rightwing-activists) in March 2026 that his philanthropy used a DAF at a UK charity provider. The provider was unnamed. Longview Philanthropy’s role as adviser does not establish sponsorship of the DAF. We have no account-level link to the Oxford, CLTR or 80,000 Hours gifts.

**Correction to the funding history.** [Open Philanthropy’s proposed partnership](https://coefficientgiving.org/research/our-progress-in-2019-and-plans-for-2020/) contemplated approximately $5 million annually. [MIRI’s later correction](https://intelligence.org/2020/04/27/miris-largest-grant-to-date/) says the partnership did not proceed. Other funders supplied the $7,703,750 grant. Exclude the initially credited $1.46 million from Delo’s paid grants.

## Anonymous sources

* **2018 Canada.** [RC Forward’s 2018 report, note 5, item 4](https://forum.effectivealtruism.org/posts/wYCfsJtycGNGMh5o4/rc-forward-canada-s-effective-giving-experiment-results-and) identifies a single donor behind two cryptocurrency gifts, approximately C$1.3 million for MIRI and C$1.6 million for Against Malaria Foundation (AMF). The body also uses C$1.5 million for AMF. RC Forward says it referred the AMF gift only. [MIRI’s US$1.02 million account](https://intelligence.org/2018/09/01/summer-miri-updates/) matches the route, period and scale. These are likely two descriptions of the same MIRI gift. The evidence now supports **crypto at origin**, while the asset ultimately received by MIRI remains unresolved.
* [RC Forward’s partnership with Charitable Impact (CHIMP)](https://forum.effectivealtruism.org/posts/4BsAtZgXoevoc48fS/rethink-charity-forward-giving-platform-for-canadian-donors) and its [historical processing note](https://docs.google.com/document/d/1SrCHlUbix7O0_QWBHWrXE3xtvCzWiQLYmkEK2zAz4V0/edit) describe infrastructure available to donors. The latter is marked obsolete. Neither identifies an individual DAF for this donor.
* **2017 and 2021.** [MIRI’s announcement](https://intelligence.org/2021/05/13/two-major-donations/) and [contributor history](https://intelligence.org/transparency/) disagree on which earlier investor also gave 3,001 MKR. The new Canadian record does not resolve that conflict. We kept both earlier donors separate.
* **Pineapple Fund.** [Pine’s interview](https://bitcoinmagazine.com/culture/meet-pine-bitcoin-philanthropist-who-set-85-million-pineapple-fund) describes early Bitcoin mining, purchases and trading. The fund name alone establishes no DAF sponsor. The anonymous [EV US Schedule B donor](https://ev.org/wp-content/uploads/2025/06/2024_Form990_EVFUS.pdf#page=22) also remains unidentified. No evidence links these sources to one another.

## Verification

Run `python3 -B wealth.py` for the offline checks and `python3 -B audit.py` for the parent ledger. To check originals, download the [manifest](wealth-sources.csv) entries under their filenames, extracting each IRS object from the named ZIP with 7-Zip as in the parent instructions. Run `python3 -B wealth.py /path/to/files` to verify hashes and compare derived tables. Add `--write` to regenerate. Websites may change after the recorded snapshot. Pledge inputs and source narratives were read manually. Three agents, Mistral and Qwen assisted with discovery and review. We rejected model suggestions that reversed the XRP obligation or confused Delo with Buterin.
