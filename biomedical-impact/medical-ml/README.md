# Who benefits from drug research rules, and who explains medical ML?

31 December 2026 · [ALS generic economics](../als-generic-economics.md) · [Workshop roles](workshops.csv) · [Audit](audit.py) · [Congressional comparison](../../public-policy/community-pilot/matched/briefings/hearings/qualifications/recheck/README.md) · [Follow-up on selection and economic returns](selection/README.md) · [Congressional research guide](../../public-policy/congressional-ai/README.md)

**Commercial organizations held 14 of 20 substantive presenter slots across two public workshops on AI in drug development.** Their share falls to 16 of 42 when all named agenda roles are counted. These two events give us a way to test speaker selection across a larger sample. They cannot establish preferential invitations or a change over time.

## Who can recover the cost of evidence?

[The FDA's overview of exclusivity](https://www.fda.gov/drugs/development-approval-process-drugs/frequently-asked-questions-patents-and-exclusivity) distinguishes patents from regulatory exclusivity. A qualifying new chemical entity can receive five years of exclusivity. A qualifying change to an existing drug can earn three years when the applicant conducts or sponsors essential new clinical investigations beyond bioavailability studies. Protection attaches to the qualifying change. See the [FDA's draft questions and answers on three-year exclusivity](https://www.fda.gov/media/191368/download#page=6).

This gives a sponsor able to protect a new use a potential way to recover trial costs. When competing suppliers can continue selling the same generic for older uses, investigators who establish a new benefit may capture little of the resulting sales. The effect depends on substitution, reimbursement, patents and actual prescribing. A large sponsor may also spread validation, data licensing and compliance costs across programs. That scale advantage is a hypothesis to measure. These rules alone do not identify a winning firm or quantify profits.

For ALS, compare an unprotected repurposed medicine, a protected formulation or use, and a new molecule at similar evidence stages. Track who funds the trial, owns or licenses the data, can file for approval, receives payment and can reuse the evidence. Include abandoned programs and public or nonprofit trials to avoid sampling only successes.

## Who had the floor?

| Agenda | Commercial substantive slots | Commercial share of all named roles |
| --- | ---: | ---: |
| [Duke-Margolis, 13 December 2022](https://healthpolicy.duke.edu/sites/default/files/2022-12/AI%20and%20ML%20in%20Drug%20Development%20Lifecycle%20Agenda_Final.pdf) | 5/7 (71.4%) | 5/14 (35.7%) |
| [CTTI and FDA, 6 August 2024](https://ctti-clinicaltrials.org/wp-content/uploads/2024/08/AI-MEETING-AGENDA_FINAL-5-Aug.pdf) | 9/13 (69.2%) | 11/28 (39.3%) |
| Combined | 14/20 (70.0%) | 16/42 (38.1%) |

The 2022 workshop acknowledges FDA/HHS support under award U01FD006807. Both speakers opening the governance session represented companies, Unlearn.AI and Exscientia. In 2024, three of the four presenters in session four represented GSK, AbbVie and Novartis. The fourth represented MIT. Across both agendas, **13 of 19 distinct substantive presenters** represented companies. Charles Fisher appeared twice. No substantive slot was explicitly designated for a patient organization. The agendas do not tell us who participated in open discussion or had lived experience.

The events were chosen purposively for public agendas with separable roles. Count named initial remarks and responses in the three 2022 sessions and presenters in the four 2024 sessions. The alternative counts every named role including opening remarks, overview, moderators, discussion and closing. One person may hold several roles. Stephen Pyke's two Parexel/ACRO roles count as commercial in the expanded measure. Code affiliation as printed, including [ideas42 as a nonprofit](https://www.ideas42.org/about-us/). Commercial includes vendors and pharmaceutical firms. Sector does not measure technical expertise, independence, compensation or viewpoint. These are scheduled roles, with no weighting for speaking time or confirmation of attendance. Neither workshop was a voting advisory committee.

Run `python3 -B audit.py` here to reproduce the role and person counts from the hand-transcribed CSV.

## A regulatory decision with a narrower endpoint

On 8 December 2025 [FDA qualified AIM-NASH](https://www.fda.gov/drugs/drug-safety-and-availability/fda-qualifies-first-ai-drug-development-tool-will-be-used-mash-clinical-trials) to assist pathologists scoring liver biopsies in MASH trials. FDA compared agreement with expert consensus for assisted readings and individual pathologists. The pathologist retains final responsibility. That evidence concerns measurement consistency. It leaves open whether any given drug improves patient outcomes.

The [validation publication](https://pubmed.ncbi.nlm.nih.gov/39496972/) discloses company employment and consulting relationships. Record those alongside the study design, independent replication and error rates. Under the [qualification program](https://www.fda.gov/drugs/development-approval-process-drugs/drug-development-tool-ddt-qualification-programs), other sponsors can rely on a qualified tool within its accepted context. Actual access, pricing and rights to code and data require separate evidence. We found no basis here to attribute the decision to either workshop.

## How to test selective presentation

1. Freeze the universe of FDA drug-development ML workshops and advisory meetings by year, and match non-ML methods meetings by organizer, disease area and regulatory stage. Analyze public consultation, invited talks and voting seats separately.
2. Record who nominated candidates, offers, refusals, selection criteria, conflicts, presentations and speaking time where public. Mark unknowns explicitly. Compare expertise against relevant prior work, including clinical validation, statistics, deployment and patient experience.
3. Match agenda claims and public comments to draft language, revisions, agency explanations and final decisions. Trace payments or contracts at the individual, institution and product level separately.
4. Estimate selection rates only with credible candidate pools. Test whether commercial concentration changes over time within comparable events, then check who can access and benefit from accepted tools. Keep these results separate from the congressional EA funding screen.
