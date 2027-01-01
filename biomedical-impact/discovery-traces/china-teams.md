# Biomedical machine learning in China, from algorithms to patient outcomes

31 December 2026 · [ALS project histories](README.md) · [US and Chinese study records](comparison.md)

For the ALS investigation, start with **Frank W. Pun and colleagues** for computational discovery, **Jing Fan and colleagues** for clinical subgroups, and **Zixiao Li and Yongjun Wang** for an example of how to measure whether a clinical system helps patients. The last example is in stroke. It supplies a study design to learn from, with no claim about ALS efficacy.

This is a shortlist by research question. Institutions refer to the cited work. Geography describes research sites and affiliations, without inferring nationality. A technical contribution, a hospital partnership, independent replication and improved patient outcomes are separate accomplishments. A second hospital can supply test data while the original developers still perform the evaluation.

## ALS evidence

| Group | What the public record establishes | What would advance the case |
| --- | --- | --- |
| **Frank W. Pun and colleagues**, Insilico Medicine Hong Kong, with 4B and international collaborators | The [2022 paper and author contributions](https://www.frontiersin.org/journals/aging-neuroscience/articles/10.3389/fnagi.2022.914017/full) credit Pun with analysis, interpretation and project administration. [Employment disclosures](https://pubmed.ncbi.nlm.nih.gov/35837482/) identify both companies. [NVIDIA](https://developer.nvidia.com/blog/insilico-medicine-identifies-therapeutic-targets-for-als-with-ai/) reports GPU use in the program. | A dated link between a particular model output and [FB1006](comparison.md), an independent test of that claim and public trial results. The [company account](https://company.cnstock.com/company/scp_gsxw/202402/5197139.htm) dates the collaboration to 2021, before publication. Publication order alone cannot reconstruct the discovery. |
| **Jing Fan, Xunzhe Yang, Dongchao Shen, Liying Cui and Mingsheng Liu**, Peking Union Medical College Hospital, Beijing | A [2023 preprint](https://doi.org/10.21203/rs.3.rs-3437583/v1) describes retrospective ML analysis of 1,166 ALS patients at one hospital. This addresses heterogeneity and prognosis. | Look for a peer-reviewed report and a different team reproducing the classification in another population. These are existing records, with no new trial enrollments attributable to the model. |
| **J. Zhang, S. Ye, L. Chen, X. Liu and D. Fan**, Peking University Third Hospital, Beijing | [Conference abstract EPO-0111](https://pmc.ncbi.nlm.nih.gov/articles/PMC13310587/) describes a retrospective classification and prognosis study using a hospital cohort plus PRO-ACT and Answer ALS. The hospital also leads the [CHALSR registry protocol](https://bmjopen.bmj.com/content/10/12/e042603.full). | Check a full report for participant overlap, how the models were evaluated and performance by site. The protocol describes collection plans. We did not assume that CHALSR provided this study's patients. |

The Beijing hospitals are different institutions. Reuse of Answer ALS also appears in the [Longitude cohort](README.md). Repeated analysis of a shared resource can be valuable, but it does not by itself give us independent populations.

## Mainland China beyond ALS

**Patient outcomes.** [Zixiao Li and Yongjun Wang's Beijing Tiantan Hospital team](https://news.ccmu.edu.cn/syyw_12977/adda9ff9dc1f4ea6bbdae52d8e248dd2.htm) led [GOLDEN BRIDGE II](https://www.bmj.com/content/392/bmj-2025-085810). The study randomized 77 hospitals caring for 21,603 patients with acute ischemic stroke. At three months, new vascular events occurred in 320 of 11,054 patients receiving care with decision support (2.9%) and 416 of 10,549 controls (3.9%). The adjusted hazard ratio was 0.74 (95% CI 0.58–0.93). Disability and all-cause mortality did not differ significantly. The intervention combined image interpretation, clinical classification and treatment recommendations. The trial cannot isolate the contribution of a single model.

**A useful negative finding.** At Zhongshan Ophthalmic Center in Guangzhou, **Haotian Lin** shared first authorship with **Erping Long** on the [2017 CC-Cruiser platform paper](https://www.nature.com/articles/s41551-016-0024). Lin and colleagues then [randomized patients at five clinics](https://pubmed.ncbi.nlm.nih.gov/31143882/). The system was faster, but diagnostic accuracy was 87.4% versus 99.1% for senior consultants. The same team published a result that exposed a gap between promising technical performance and clinical practice. This is particularly relevant to public funding of validation.

**Procedure quality.** **Lianlian Wu, Honggang Yu and colleagues** at Renmin Hospital of Wuhan University [randomized 324 patients](https://pubmed.ncbi.nlm.nih.gov/30858305/) in a study of WISENSE. Of 303 analyzed, the blind-spot rate was 5.86% with assistance and 22.46% in controls. This measures completeness of an examination. The study does not tell us how many lives were saved.

| Research group | Evidence worth reading | Limit on interpretation |
| --- | --- | --- |
| **Jie Tian** and colleagues, Institute of Automation, Chinese Academy of Sciences, Beijing | A [2020 Nature Communications paper](https://www.nature.com/articles/s41467-020-18162-9) evaluated imaging-based prediction of distant metastasis in rectal cancer across a primary cohort and three validation cohorts. | Predicting prognosis across cohorts does not establish benefit from choosing care on that prediction. |
| **Yefeng Zheng** and collaborators, Tencent's Jarvis team in Shenzhen, Westlake University and clinical partners including Fudan | A [2025 Lancet Digital Health study](https://doi.org/10.1016/j.landig.2025.03.001) assessed detection of nasopharyngeal carcinoma across centers, including external validation and an assisted reader comparison. See [author affiliations](https://pubmed.ncbi.nlm.nih.gov/40544083/). | The comparison measures diagnostic performance. Evidence of earlier treatment or improved survival requires follow-up. |
| **Jianxing He** and the Guangzhou Medical University clinical team | [LungPath](https://pubmed.ncbi.nlm.nih.gov/39263012/) assessed imaging-based classification in 385 development cases and 47 external cases. | Both cohorts were retrospective. Count He as a clinical coauthor here. The byline does not establish who wrote the algorithm. |

## Hong Kong and reproducibility

**Qi Dou** at the [Chinese University of Hong Kong](https://www.cse.cuhk.edu.hk/~qdou/) and collaborators provide a useful example for cross-institutional research. Their [2021 multinational imaging study](https://www.nature.com/articles/s41746-021-00431-6) included [external evaluation in mainland China and Europe](https://www.cse.cuhk.edu.hk/news/announcements/cuhk-research-team-develops-an-ai-system-for-detecting-covid-19-infections-in-ct-with-a-privacy-preserving-multinational-validation-study/). The team also published [training and evaluation code](https://github.com/med-air/FL-COVID). Public code makes implementation review possible. We did not reproduce the reported results or verify access to all clinical data. The study evaluated image analysis, not patient outcomes.

## How the shortlist was checked

DeepSeek proposed Tian, Zheng, Lin, He and Dou from memory without source access. We checked each against a specific paper, replaced tentative references and added the ALS, stroke and Wuhan studies through separate searches. The randomized cataract comparison materially changes the initial characterization of Lin's work. We did not use the model's proposed country-level judgment. The search favors accessible publications and imaging. It provides neither a census nor a national ranking.

For a follow-up, prioritize evidence that could change a funding decision. For ALS that means identifying an independent team, the exact claim tested, any overlap in patients and the sponsor willing to fund a definitive test. For a clinical AI system it means asking whether the system changed care and whether patients benefited, including any null results.
