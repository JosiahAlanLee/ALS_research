# How the ALS inventory works

[Active and planned trials](active-als-trials.md) · [Clinical evidence](ai-drug-discovery-ledger.md) · [Machine-readable snapshot](als-registry.json)

## Coverage

The [ClinicalTrials.gov v2 API](https://clinicaltrials.gov/data-api/api) provides the data. The snapshot includes the exact search and registry release timestamp. It contains public study metadata, with no participant records. ClinicalTrials.gov has not evaluated this analysis.

- Search the condition, brief title and official title worldwide for ALS, amyotrophic lateral sclerosis, Lou Gehrig, motor neuron disease, motor neurone disease or MND. Require interventional design and at least one **Drug**, **Biological** or **Genetic** intervention. This includes biologics, control agents, diagnostic drugs and mixed interventions. The purpose column helps identify treatment trials. Supplements, devices and observational studies alone do not qualify.
- Count an ALS match when a field explicitly names ALS, amyotrophic lateral sclerosis or Lou Gehrig. Exclude the drug code ALS-L1023 and two documented title collisions in [the scanner](registry.py). Retain ambiguous matches in the JSON with scope `review`. Active or planned review records appear separately. Check these manually, since MND can refer to a broader population and unrelated acronyms can match.
- Count each NCT ID once, including distinct platform protocols and substudies. Counts measure registry records, not distinct therapies, patients or AI discoveries. A study mentioning ALS only in eligibility or free text outside the searched fields can be missed.
- Group [registry statuses](https://clinicaltrials.gov/prs-info/protocol-definitions) into recruiting, enrolling by invitation and active without recruitment. List not-yet-recruiting studies separately. Keep suspended, unknown and closed records in the results watch. Never substitute a historical status for an unknown one.
- Use the registry's results flag and first posting date. Later edits to a record with results trigger review even when only its metadata changed. Read the results tables before interpreting an update. Publications outside the registry require separate review.

## December 31 scope correction

Genetic interventions now appear alongside drugs and biologicals. If the only qualifying type is genetic, count it in the ALS group only for treatment purposes. Route other or missing purposes to manual review. Mixed studies retain the existing rules.

On the same December 29 release the broader search returns 466 records, up from 462. It adds [INS1202](https://clinicaltrials.gov/study/NCT07290062) and [NTF001](https://clinicaltrials.gov/study/NCT07618585) to the active count, [HYNR-CS-Allo](https://clinicaltrials.gov/study/NCT01758510) to completed studies and a [diagnostic study](https://clinicaltrials.gov/study/NCT07567664) to review. It also restores VTx-002 alongside the previously listed corticosteroid in [NCT07287397](https://clinicaltrials.gov/study/NCT07287397). These were coverage changes during audit, not new registrations.

The stale marker uses the previous calendar anniversary for dates with a day, treating February 28 as the anniversary cutoff for February 29. For month-only dates the entire cutoff month remains unflagged. Missing dates are flagged.

## Running a check

From the repository root with Python 3.10+ and internet access, no API key or third-party modules are needed.

```sh
# Compare against the public snapshot without changing files
python3 biomedical-impact/registry.py

# Compare with the last successful local scan and save the new baseline
python3 biomedical-impact/registry.py --state .git/als-weekly.json

# Regenerate the two public inventory files for editorial review
python3 biomedical-impact/registry.py --refresh

# Run offline tests and the separate eight-record evidence check
python3 -B biomedical-impact/test_registry.py
python3 biomedical-impact/check-trials.py
```

The local weekly job uses the second command. On first use it starts from the committed JSON. Its report distinguishes new matches, newly posted results, recruitment transitions and records leaving the search. A new match can be an older registration with revised wording. A record leaving the search needs manual follow-up. The job does not publish changes or rewrite the evidence ledger. Other clones need their own scheduler.

The scanner checks the data release before and after pagination, compares unique IDs to the first page's total and rejects repeated tokens, incomplete pages, unexpected statuses and large drops in coverage. A failed scan exits with an error before advancing the local baseline. Keep the previous file and retry. When the search itself changes, review the new population before replacing the baseline.
