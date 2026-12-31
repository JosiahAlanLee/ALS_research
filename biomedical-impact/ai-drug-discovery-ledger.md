# AI drug discovery ledger for ALS

[Repository overview](../README.md) · Evidence reviewed 2026-12-31 · Selected public records

**How far have AI-assisted leads progressed in amyotrophic lateral sclerosis (ALS)?** Of the three studies below, one ranked existing medicines, one reported a signal in cells, and one reached an ALS trial that missed its primary efficacy endpoint. None of these records establishes a clinical benefit for people with ALS. This small selection cannot estimate a success rate.

## Candidate evidence

| ID | Milestone and date | What AI contributed | What was measured |
| --- | --- | --- | --- |
| ALS-001 | Drug repurposing · online 2025-07-31 | Dogra and colleagues used machine learning to rank existing drugs against ALS-associated proteins. | Risperidone ranked highest in the [computational study](https://pubmed.ncbi.nlm.nih.gov/40745959/). The comparison used model scores and molecular docking estimates. Patient outcomes were outside its scope. |
| ALS-002 | Gefitinib · preprint v1 posted 2025-03-10 | A knowledge graph built from literature and biological data suggested an existing cancer drug for further study. | Authors reported improved motor neuron survival and fewer cleaved TDP-43 fragments in a cell model. The [version reviewed](https://www.biorxiv.org/content/10.1101/2025.03.06.641147v1) is a preprint. Cell survival cannot establish survival benefit in people. |
| ALS-003 | VRG50635 · Phase 1b completed late 2025, according to the sponsor | Verge used CONVERGE to prioritize the target PIKfyve using patient and control tissue data. | The sponsor reports that the trial missed its primary efficacy endpoint and that it stopped development in ALS. See [trial registration NCT06215755](https://clinicaltrials.gov/study/NCT06215755) and [Verge’s account of the results](https://www.vergelabs.blog/p/what-we-learned-from-the-trial-of). |

### Why ALS-003 matters

Verge describes a 54-person study. The [2026 American Academy of Neurology abstract](https://index.mirasmart.com/AAN2026/PDFfiles/AAN2026-003396.html) reports that 50 participants began treatment. The open-label study compared clinical changes with a pretreatment period and found no sustained clinical change.

Verge reported evidence that the drug affected its intended pathway. The expected reduction in **plasma neurofilament light chain (NfL)** did not follow. The sponsor also described a downward trend in cerebrospinal fluid NfL. That observation concerns a different sample and leaves the negative primary result unchanged. Keep the registry and sponsor account separate when checking for posted results or a peer-reviewed analysis.

## Funding and research infrastructure

| ID | Dated evidence | Next check |
| --- | --- | --- |
| ALS-004 | The [MND Association announced the £7.5 million Longitude Prize on ALS](https://www.mndassociation.org/media/latest-news/longitude-prize-als-launches) on 2025-06-25 for AI-assisted target discovery. The [organizer’s 2026-05-11 announcement](https://als.longitudeprize.org/news-content/announcing-the-20-discovery-award-winners-of-the-longitude-prize-on-als) listed 20 teams from 12 countries at £100,000 each. The £2 million first round is part of the total. | Check the [prize schedule](https://als.longitudeprize.org/) in May 2027. Record awards separately from any published target validation. |
| ALS-005 | [Target ALS’s 2026 impact report](https://targetals.org/ai-ml-in-als-research-2026-impact-report/) describes researchers using patient trajectories and multiple types of molecular data to identify patterns. | Look for a named target, an independent validation dataset and a publication before linking this work to a candidate. |

## US regulatory milestones

**IND status.** The reviewed candidate sources do not establish a dated US Investigational New Drug (IND) authorization. Leave this field unknown. A registry entry alone cannot supply the jurisdiction or effective date of an IND. Track submission, permission to proceed, clinical holds and marketing decisions separately using the [FDA’s IND overview](https://www.fda.gov/drugs/investigational-new-drug-application-ind/ind-applications-clinical-investigations-overview).

**REG-001 · Regulatory comparison only.** On 2023-04-25 the FDA granted accelerated approval to tofersen (Qalsody) for adults with ALS and a mutation in the SOD1 gene. The decision relied on reduced plasma NfL as a surrogate reasonably likely to predict clinical benefit. See the [FDA decision summary](https://www.fda.gov/drugs/notable-approvals-drugs/fda-approves-treatment-amyotrophic-lateral-sclerosis-associated-mutation-sod1-gene) and [approval package](https://www.accessdata.fda.gov/drugsatfda_docs/nda/2023/215887Orig1s000Approv.pdf). This entry illustrates the evidence behind one specific authorization. No AI discovery credit is assigned.

## Did compute access change the timeline?

For ALS-001 through ALS-005, the reviewed sources do not quantify a delay attributable to a compute cap or power constraint. **Unknown** leaves open both the presence and the size of any effect.

For a new claim, link the [applicable policy text](../legislation/state-compute-caps.md) or [power constraint](../energy-and-grid/nuclear-and-datacenters.md), identify the affected project and workload, and record the planned and observed dates. Check whether funding, dataset access or clinical recruitment also changed. Keep modeled delays separate from observed delays.

## Updating the ledger

1. Assign the next unused ID to each new project. Append dated follow-ups under the same ID so earlier evidence, including negative outcomes, remains visible.
2. Link the specific paper version, registry, regulator decision or sponsor statement. Label the date as an event, publication or announcement. Record the review date separately.
3. Name the AI task, the comparison group or dataset when available, the measured outcome and its limitations. Identify independent replication explicitly. Keep funding and regulatory comparisons out of candidate counts.
4. Update the opening summary when evidence changes. This ledger tracks research and offers no treatment recommendations.
