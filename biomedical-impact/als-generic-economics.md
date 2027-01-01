# Who would pay to test a generic drug for ALS?

December 31, 2026 · [Candidate ledger](ai-drug-discovery-ledger.md) · [US study delays](us-als-research-delays.md) · [Economic scenarios](generic-scenarios.csv) · [Medical ML and expert selection](medical-ml/README.md)

**A funder can buy an answer to a clinical question even when no manufacturer can recover the cost from sales.** For the two AI-ranked generics in this ledger, the immediate decision is whether to fund independent validation. We found no human ALS efficacy evidence for either in the reviewed sources, no verified sponsor refusal on financial grounds and no basis for recommending either treatment.

## Which candidates qualify?

Here “AI-ranked generic” means a model proposed a new use for an existing active ingredient with a US generic drug application. The AI contribution was candidate selection. The original molecules predate these studies.

| Candidate | Evidence reviewed | Financing decision |
|---|---|---|
| Risperidone | [Dogra et al.](https://pubmed.ncbi.nlm.nih.gov/40745959/) ranked it highest in a computational screen. A [US tablet label](https://dailymed.nlm.nih.gov/dailymed/drugInfo.cfm?setid=43aa2a4f-1123-4f86-800b-9218882f7bcd) lists an abbreviated application. | Model scores alone cannot support a sales forecast or trial investment. Seek independent validation before assigning commercial value. |
| Gefitinib | A [2025 preprint](https://www.biorxiv.org/content/10.1101/2025.03.06.641147v1) describes AI-assisted selection and preclinical findings. [DailyMed](https://dailymed.nlm.nih.gov/dailymed/drugInfo.cfm?setid=6402435f-9f6a-4f02-91a2-6267d783fa78) lists ANDA211591. | The experimental evidence gives a funder more to examine. Clinical benefit, suitability for ALS and payer acceptance remain unknown. |
| Metformin | [NCT04220021](https://clinicaltrials.gov/study/NCT04220021?tab=results) has human data in C9orf72 ALS/FTD. | Useful repurposing comparator. We found no basis for attributing its selection here to AI. |
| FB1006 | [NCT05923905](https://clinicaltrials.gov/study/NCT05923905) and the [sponsor account](ai-drug-discovery-ledger.md#als-006--fb1006-and-an-outdated-recruitment-label) describe an AI-assisted program. | The registry code alone does not identify a US generic product. Exclude from generic economics pending verification. |

A case-insensitive search for “risperidone” and “gefitinib” in the 462 [December 29 registry records](https://github.com/JosiahAlanLee/ALS_research/blob/cec5d4f/biomedical-impact/als-registry.json) returned zero matches. Codes, synonyms, studies outside the registry and unregistered work can escape this check. A generic application does not establish current supply, freedom to operate or the absence of use patents.

## What a sponsor can protect

1. **Patents.** An existing ingredient may have a separately patented method of use or formulation. The scope depends on the actual claims. The [FDA describes patent listings and approval exclusivity separately](https://www.fda.gov/drugs/development-approval-process-drugs/frequently-asked-questions-patents-and-exclusivity). A commercial review would need the proposed product, indication, prior disclosures, claims and expiration dates. No candidate-specific patent clearance was performed.
2. **New clinical evidence.** Under [21 USC 355](https://uscode.house.gov/us/usc/t21/s355/), qualifying new clinical investigations conducted or sponsored by the applicant and essential to approval can support three years of protection for the approved change. Bioavailability studies alone do not qualify. A sponsor hoping to rely on an academic trial should settle sponsorship and data rights before assuming eligibility.
3. **Orphan incentives.** [Designation](https://www.fda.gov/industry/medical-products-rare-diseases-and-conditions/designating-orphan-product-drugs-and-biological-products) can bring fee relief and tax benefits. [Seven-year exclusivity](https://uscode.house.gov/us/usc/119-154/t21/s360cc/) generally concerns approval of the same drug for the same rare use, subject to exceptions. The [standard 25% credit](https://www.irs.gov/pub/irs-pdf/f8820.pdf) applies to qualifying clinical expenses. Exclude grant-funded costs and pre-designation work. Do not add the three and seven years together.
4. **Existing competitors.** [FDA explains off-label prescribing](https://www.fda.gov/patients/learn-about-expanded-access-and-other-treatment-options/understanding-unapproved-use-approved-drugs-label). An ALS label for one product would not remove all other suppliers of that ingredient. [FDA’s generic competition research](https://www.fda.gov/about-fda/center-drug-evaluation-and-research-cder/generic-competition-and-drug-prices) supports testing for price erosion. It does not tell us what fraction of ALS prescriptions a sponsor would retain.

**ALS precedent.** [FDA’s review of Exservan](https://www.accessdata.fda.gov/drugsatfda_docs/nda/2019/212640Orig1s000SumR.pdf#page=3) describes reliance on earlier riluzole tablet findings under 505(b)(2). The [orphan database](https://www.accessdata.fda.gov/scripts/opdlisting/oopd/detailedIndex.cfm?cfgridkey=563216) records designation and approval with no exclusivity end date listed. That case changed the formulation for a known indication. A proposed new ALS use still needs its own evidentiary justification.

## What NIH can fund

[NIH categorical spending](https://report.nih.gov/funding/categorical-spending?os=a) reports the following rounded nominal totals in millions of dollars.

| FY2020 | FY2021 | FY2022 | FY2023 | FY2024 | FY2025 |
|---:|---:|---:|---:|---:|---:|
| 107 | 120 | 151 | 219 | 234 | 252 |

ALS spending more than doubled. The series does not identify the share devoted to AI-ranked generics. Adding [ACT for ALS awards](https://files.gao.gov/reports/GAO-26-107691/index.html) would risk double counting and would mix agencies and diseases. [Congress renewed authorization through FY2031](https://www.govinfo.gov/app/details/PLAW-119publ138). Annual appropriations and award decisions still determine when a site can hire.

- **Evidence ready for human testing.** [NINDS PAR-27-065](https://files.simpler.grants.gov/opportunities/d87d3264-4bd8-470d-9b31-29bebd33c707/attachments/f410e4c6-0b6c-49a8-9908-8020e478f509/PAR-27-065-Full-Announcement.html) accepts investigator-led exploratory and efficacy trials. The February 10, 2027 new-application round lists December 2027 as the earliest start. The startup phase cannot pay for unfinished preclinical development. Implementation depends on milestones, priorities and funds. Neither candidate above has been determined eligible.
- **Expanded access.** The [expired NIH solicitation RFA-NS-25-024](https://grants.nih.gov/grants/guide/rfa-files/RFA-NS-25-024.html) required a site involved in a pivotal trial and a qualifying small-business sponsor. It illustrates why funding for access cannot automatically finance a computational lead.
- **What public funding buys.** [NINDS grant U01NS049640](https://reporter.nih.gov/quickSearch/U01NS049640) supported a [59-site US and Canadian study of ceftriaxone](https://pubmed.ncbi.nlm.nih.gov/25297012/). Stage 3 found no significant functional or survival benefit. That result resolved an important uncertainty even though it produced no successful ALS product.

## What insurers pay for

| Decision | Rule or example | Missing evidence |
|---|---|---|
| Who pays during a trial? | [Medicare NCD 310.1](https://www.cms.gov/medicare-coverage-database/view/ncd.aspx?NCDId=1) covers routine costs of qualifying trials, with exclusions for research-only data collection and the investigational item unless otherwise covered. | A site-specific billing plan separating sponsor expenses from ordinary care. |
| Can Part D cover a new use before labeling? | Under [42 USC 1395w-102(e)(4)](https://www.law.cornell.edu/uscode/text/42/1395w-102) and [1396r-8(k)(6)](https://www.law.cornell.edu/uscode/text/42/1396r-8), a non-cancer use generally needs FDA approval for that use or qualifying compendium support. Gefitinib’s oncology history does not make ALS an anticancer regimen. | A current accepted citation for the exact ALS use and the applicable formulary and authorization rules. We did not verify such a citation for either candidate. |
| What about commercial insurance? | [Sharp Health Plan’s 2025 commercial manual, p. 111](https://www.sharphealthplan.com/docs/default-source/providers/manuals/2025-sharphp-comm-pom-final.pdf#page=111) describes evidence routes including reference compendia or at least two qualifying peer-reviewed studies. | Current member contracts and actual decisions. One historical plan cannot establish a national denial rate. |

Clinical trial funding, permission to prescribe, coverage and the amount retained by a manufacturer are separate decisions. An inexpensive prescription can coexist with a costly study.

## How much would sales have to contribute?

This is a **hypothetical sensitivity analysis**. No input estimates an actual candidate’s probability, eligible population, grant, price or patent term. Suppose a sponsor spends $10 million in present dollars, has a 25% chance of commercial success and waits three full years. After success, assume 2,000 paid patient-years across all suppliers each year for five years, a constant 10% sponsor share and an 8% annual discount rate. The first receipts arrive at the end of year four.

Divide spending left after grants by the expected discounted patient-years supplied by the sponsor. The result is the contribution needed per sponsor patient-year after rebates, production and distribution costs. It is neither the patient bill nor a suggested price.

| Change from the illustration | Required contribution per sponsor patient-year |
|---|---:|
| Base assumptions | $63,101 |
| Sponsor retains only 2% | $315,503 |
| Paid volume halves | $126,201 |
| Success probability falls to 10% | $157,752 |
| Sales begin two years later | $73,601 |
| Sponsor retains 50% | $12,620 |
| Grant covers $8 million, share stays 10% | $12,620 |
| $8 million grant and 50% share | $2,524 |

**The same reduction in the threshold comes from covering 80% of costs or increasing market share fivefold.** The former shifts risk to a funder. The latter depends on product choice and competition. Neither guarantees affordability. The model fixes sales volume independently of price, ignores tax credits, assumes no salvage value on failure and holds margin constant. Lower coverage or falling margins would make recovery harder. A sponsor with zero sales share would need another revenue source.

Run `python3 generic_economics.py` to reproduce the [scenario table](generic-scenarios.csv). The five-year horizon is an assumption independent of legal exclusivity. The model measures private cost recovery. Estimating public value also requires evidence of health benefit, harms, caregiver impact and opportunity cost.

## Cost timing and ongoing obligations

The scenarios treat the stated outlay and grant as present values. If $10 million instead means four equal nominal payments in years 0–3, discounting at 8% gives $2.5 million × (1 + 1/1.08 + 1/1.08² + 1/1.08³) ≈ $8.94 million. That is 10.6% below paying the same nominal sum immediately. Discount scheduled grant payments separately. Interim stopping can reduce expected later spending further, but the magnitude depends on the probability of reaching each stage. Do not discount an already discounted cost twice.

A successful applicant also faces [postmarketing safety reporting](https://www.law.cornell.edu/cfr/text/21/314.80) and [other reporting duties](https://www.law.cornell.edu/cfr/text/21/314.81). The scenarios omit fixed monitoring, labeling and legal costs. For example, an assumed $100,000 annual fixed cost incurred only after success during the five sales years would add $500 per sponsor patient-year at 10% of 2,000 annual patient-years and $2,500 at 2%. The assumed shares do not measure actual generic dispensing. The model cannot allocate legal liability or prove that public financing is necessary.

## Decision for this ledger

Prioritize an independent evidence review of gefitinib over a commercial sales projection. Keep risperidone at the computational stage. If a candidate earns a clinical rationale, compare a publicly funded platform study with an industry-sponsored application using the same endpoints and reporting obligations. Require a costed protocol, evidence of sponsor interest or refusal, verified coverage criteria and a plan for open results even if the study fails. Where sales cannot support the work, a public or philanthropic contract for evidence could keep multiple suppliers in the market. No payment commitment has been identified for that proposal.

[Read the proposed public validation program and publication terms.](public-validation/README.md)
