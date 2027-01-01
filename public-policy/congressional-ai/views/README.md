# How often did Congress hear that AI could threaten humanity?

1 January 2027 · [The funding and legislative history](../README.md) · [160 hearings](panels.csv) · [622 witness listings](statements.csv) · [Passage decisions](readings.csv) · [All comparisons](comparisons.csv)

**Two Senate panels account for all five explicit acknowledgments of humanity-wide AI risk among the published machine-learning researchers we could screen.** The argument was prominent on the July 2023 panel. Across the wider record it was unusual. We found stronger evidence of concentration in particular conversations than of a congressional consensus.

The original investigation traced funding, hiring, hearing access and language in bills. This study tests a different proposition. Did the witnesses themselves make human extinction or permanent loss of human control a central policy concern? Those arguments feature in some effective altruism (EA) advocacy. Other people also make them. The results measure exposure to an argument. They cannot count adherents, infer personal beliefs from employment or establish a donor’s effect on testimony.

## Start with the panels

| Hearing | What reached Congress |
| --- | --- |
| [Senate Judiciary, July 25, 2023](https://www.judiciary.senate.gov/committee-activity/hearings/oversight-of-ai-principles-for-regulation) | All three witnesses had [previously endorsed prioritizing extinction risk](https://safe.ai/work/press-release-ai-risk). [Stuart Russell](https://www.judiciary.senate.gov/download/2023-07-26-testimony-russell) and [Yoshua Bengio](https://www.judiciary.senate.gov/download/2023-07-26-testimony-bengio) made extinction or losing control of humanity’s future central to their case for safeguards. [Dario Amodei](https://www.judiciary.senate.gov/download/2023-07-26-testimony-amodei) acknowledged that concern and explicitly directed attention to medium-term dangers. All three qualify as prior ML authors. None met our main institutional funding test. |
| [Senate Judiciary, September 17, 2024](https://www.judiciary.senate.gov/committee-activity/hearings/oversight-of-ai-insiders-perspectives) | Margaret Mitchell discussed the possibility of worldwide harm while advocating common tests for current and future problems. William Saunders included a letter he had signed acknowledging possible extinction. Helen Toner attributed some forecasts to other people. David Evan Harris included reporting on others’ views. Two of four met the broader test. None met the central test. |
| [House Energy and Commerce, April 9, 2025](https://docs.house.gov/Committee/Calendar/ByEvent.aspx?EventID=118133) | Eric Schmidt cited shared existential dangers as a reason for dialogue with China. We counted this as acknowledgment, with misuse and escalation as mechanisms. Excluding it reduces the broader total to six. |
| [House select committee, June 25, 2025](https://docs.house.gov/Committee/Calendar/ByEvent.aspx?EventID=118428) | [Mark Beall](https://docs.house.gov/meetings/ZS/ZS00/20250625/118428/HHRG-119-ZS00-Wstate-BeallM-20250625.pdf) framed a superintelligence race as a threat to survival and called for bilateral talks. His was the third central case. |
| [Rogue AI, September 30, 2026](https://www.hsgac.senate.gov/subcommittees/dmdcc/hearings/rogue-ai-securing-the-homeland-against-ai-agent-attacks/) | Three of five seats went to representatives of projects backed by Jaan Tallinn. The witnesses discussed unintended goals, concealment and loss of control. All three count as examples of technical control concerns. We found no clear personal assertion in those statements that humanity could be extinguished or permanently dispossessed. |

The last case explains why the research chain matters. If the question is whether a committee heard repeated warnings about misaligned agents, this panel is strong evidence. Restricting the question to extinction would erase that finding. Counting all three as extinction advocates would misstate their testimony.

## Compare the denominators

We located written material for **597 of 622 appearances (96.0%)**, with at least one statement from each of 160 hearings. Complete rosters were covered at 143 hearings. House coverage was 383/399, Senate 206/215 and Joint Economic Committee 8/8. The 25 missing appearances remain unknown. The [panel ledger](panels.csv) identifies each gap. Documents with identical normalized text count once per listed witness for exposure, yielding 590 distinct texts. Counting each text once gives 3/590 and 7/590.

| Group | Screened / listed | Central to the argument | Explicit concern, including central |
| --- | ---: | ---: | ---: |
| All appearances | 597/622 | 3 (0.50%) | 7 (1.17%) |
| Published ML authors | 59/61 | 2 (3.39%) | 5 (8.47%) |
| Published ML authors excluding the July 2023 panel | 56/58 | 0 | 2 (3.57%) |
| All other or unresolved credentials | 538/561 | 1 (0.19%) | 2 (0.37%) |
| Research and policy institutes | 108/109 | 1 (0.93%) | 2 (1.85%) |
| Calendar 2024, the survey year | 95/102 | 0 | 2 (2.11%) |

The groups overlap. The [prior publication study](../../community-pilot/matched/briefings/hearings/qualifications/recheck/README.md) required qualifying work before the hearing year. Two unavailable appearances belong to authors represented at other hearings. Counting each identifiable author once, 2/50 had a central statement and 5/50 explicitly acknowledged the concern at least once. The 376 unresolved expertise listings from the prior study could include additional researchers.

The five qualifying ML appearances came from **two hearings**, and both central ML appearances came from **one**. A witness-level test that assumes independent random invitations would give misleading precision. Keeping the text classifications fixed and assigning every missing appearance first zero and then one gives 0.48–4.50% central across all 622, and 3.28–6.56% among the 61 ML appearances. These bounds cover missing documents only. They exclude coding error and undiscovered hearings.

## What is the researcher baseline?

The closest independent comparison we located is the [2024 survey of AI paper authors, methods and Table 1](https://arxiv.org/pdf/2603.06223#page=7). Researchers contacted 99,516 arXiv authors across AI, ML, vision and language fields. They retained 4,260 responses, including 3,718 nonblank answers to the question about their single greatest worry. Up to three categories could apply. The authors report **3.4% existential risk** and **4.0% alignment and control** separately. Adding them would risk double counting. The acknowledgments identify Responsible AI UK and public research funding.

The central ML share of **3.39%** is close numerically to 3.4%. The broader 8.47% is about 2.5 times that benchmark, but that comparison changes the question from priority to acknowledgment. **Neither ratio estimates EA overrepresentation.** An invited statement has a topic set by a committee, can cover several concerns, and rarely asks for a ranking. The survey is international, spans more than ML, has substantial nonresponse and captures one period. Even the central test is only a proxy for a top worry. These data cannot establish either equivalence or a Congress-wide excess.

There is also a distinction between worrying about harm and supporting slower progress. In the [2023 AI Impacts survey](https://wiki.aiimpacts.org/ai_timelines/predictions_of_human-level_ai_timelines/ai_timeline_surveys/2023_expert_survey_on_progress_in_ai), 34.7% of 675 pace responses favored slower global progress, 26.9% unchanged and 38.4% faster. The [paper](https://arxiv.org/pdf/2401.02843#page=16) reports 70% favoring more safety research among 1,329 responses to that item and discloses Open Philanthropy funding. Neither is a vote on a construction ban. A supplementary search for pauses and moratoria surfaced proposals ranging from a pause on releases to a ban on state regulation. Treating them as a common slowdown position would reverse the meaning of some statements.

## Compare institutional access with direct exposure

The [earlier 24-record funding screen](../README.md) identified 18 appearances for previously supported units. Seventeen had usable statements. None met the two humanity-wide outcome tests. Of 33 other screened seats on the same panels, two met the broader test. These small counts are especially sensitive to how attributed warnings are handled. Counting Toner’s two discussions as endorsements would move the institutional result to 2/17. Her two appearances would still represent one person.

The access question has additional evidence. The [personal connection records](../../community-pilot/matched/briefings/hearings/qualifications/connections.csv) document prior organizing, named grants and conference appearances. [Russell also spoke at EA Global in 2015](https://intelligence.org/2015/08/28/ai-and-effective-altruism/). Including the documented conference appearances broadens coverage to 10 listings by six people at eight hearings. Combining those with the institutional test yields 23 distinct listings at 18 hearings. This is a selected set of documented contacts. Conference participation carries much weaker implications than a financial relationship. Neither is an affiliation census.

## How to check the result

- [Statement ledger](statements.csv) preserves the public source, listing number, normalized text length and SHA-256, search hits, publication evidence and prior institutional support. [Reading notes](readings.csv) identify the decisive passages. [Group comparisons](comparisons.csv) include missing-document bounds. No private briefings or oral Q&A enter the counts.
- We extracted full available statements with pdftotext, using OCR for scans and damaged text. Listing 93 uses the submitted Sherman statement on printed pp. 26–38. Listings 599–601 use named prepared sections from the published hearing. Listing 622 uses NIST’s prepared remarks. Listing 512 remains unavailable because the testimony file linked alongside the biography carries another name.
- The [search rules](audit.py) flag extinction, loss of control, existential language, catastrophic harm and related wording. A hit prompts review. A central case requires the witness to use a threat to survival or permanent human control as a major reason for action. Explicit cases also include accepted possibilities outside the main argument, including a signed attachment. A cited prediction, rejection or risk to a single occupation is insufficient. The four control examples are illustrative, with no claim to comprehensive coding of technical safety. No hit means the search found no qualifying wording. Silence does not indicate disagreement.
- This was an exploratory screen with targeted passage review. It was neither preregistered nor independently double-coded by blinded human reviewers. DeepSeek reviewed methods. Local Mistral and Qwen independently checked an earlier 118-item candidate set. They agreed on only 50 of 117 jointly usable three-way decisions. Consequently their labels were excluded from the counts. OCR, attachments, missed paraphrases and interpretive judgments remain limitations.
- Run `python3 -B public-policy/congressional-ai/views/audit.py` from the repository root to rebuild counts in memory and compare them against all three tables. The optional `--cache PATH` checks the local extraction archive. Raw testimony is linked rather than redistributed. A complete independent replication needs the source texts and compatible extraction settings. The audit cannot verify a judgment about a witness’s beliefs.

The strongest next comparison would put the same priority and policy questions to a contemporaneous sample of witnesses and ML researchers, then compare like topics and report nonresponse. Until then, the most defensible findings concern panel composition, repeated institutional access and the words witnesses used.
