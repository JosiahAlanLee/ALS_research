# Audit notes

## Federal receipts and independent spending

Use [FEC bulk downloads](https://www.fec.gov/data/browse-data/?tab=bulk-data). [files.csv](files.csv) identifies the exact snapshots. These archives can be refreshed. Keep original copies or compare hashes before interpreting a drift in totals.

1. In an external scratch directory place cn26.zip and the cm and pas2 archives for 22, 24 and 26. Under its cry subdirectory place the numbered files in the manifest from `https://docquery.fec.gov/dcdev/posted/NUMBER.fec`.
2. For each of 2022, 2024 and 2026 run `python3 screen.py /path/to/scratch YEAR > /path/to/scratch/cry/YEAR.valid`. Use a private scratch directory. These filtered rows include unverified name matches. Do not publish them. This step downloads about 12 GB total. Each temporary ZIP is closed after end-of-stream CRC validation. An earlier streaming extraction failed a length check and an intermediate parser expected an extra column. Neither supplied the final results.
3. With Python 3.11 or later run `python3 audit.py /path/to/scratch` to rebuild the tables. Run `python3 audit.py` without arguments to check the saved aggregate results. The rebuild compares transaction IDs against the [committee-to-candidate file](https://www.fec.gov/campaign-finance-data/contributions-committees-candidates-file-description/). It uses exact cents from periodic reports. Deaton is a separate opponent check in the same five Massachusetts reports. No rapid notices are added. Schedule E dates use field 20 (one-based) and may differ from disbursement dates.
4. For the [individual subset](https://www.fec.gov/campaign-finance-data/contributions-individuals-file-description/), inspect name, employer, transaction code and memo together. [FEC codes](https://www.fec.gov/campaign-finance-data/transaction-type-code-descriptions/) distinguish proceeds, earmarks and refunds. Exclude memo rows from cash totals. Each cycle’s gross Coinbase comparison filters the employer field for exactly COINBASE and sums positive nonmemo rows for the three principal committees. This comparison is illustrative and excludes other spellings. The selected public-figure export is narrower than the review of screening hits.

The search uses the 2026 congressional principal committee IDs across all three cycles, including years before some candidacies. It omits old or alternate committees, presidential campaigns, nonitemized contributions, undisclosed donors, lobbying contacts, travel, joint fundraising paths and issue campaigns outside these reports. The named screen is a lead generator. Names, aliases, misspellings and employer labels can produce both missed and false matches. A donor’s affiliation cannot establish a company donation. No private transactions or wallet ownership were inferred.

## Nonprofit sources

Extract the public XML matching the object number from each IRS ZIP. For example `7z e -so -r 2024_TEOS_XML_03A.zip '*202400669349300240*'` returns the FLI 2021 filing. Search Schedule M for the asset description and reported value. Search Schedule I for the recipient EIN and grant purpose. Use [the prior manifest](../reporting/returns.csv) for the 2025 returns and [the schedule audit](../reporting/disclosures.csv) for lobbying and related entities.

| Object | Filing and field | SHA-256 of XML |
| --- | --- | --- |
| [202400669349300240](https://apps.irs.gov/pub/epostcard/990/xml/2024/2024_TEOS_XML_03A.zip) | FLI 2021, Schedule M, one SHIB contribution | b9349ac192a7015e74af43b31e276d1fb3114df6f145f579c4c270aeffb2ede1 |
| [202523119349303667](https://apps.irs.gov/pub/epostcard/990/xml/2025/2025_TEOS_XML_11C.zip) | FLI 2024, Schedule I, recipient 20-5205488 | ebfc21f7420fd30bb994b85a12860b47cfdca91e1de78ddd57231bcd145f6d8d |
| [202543149349305759](https://apps.irs.gov/pub/epostcard/990/xml/2025/2025_TEOS_XML_11B.zip) | SVCF 2024, literal Encode search | 24fad57059f4fb65b9eb726f0aa83f1eb2a04951844d32ad9fa258e1f23ea706 |
| 202603139349306375 | MIRI 2025, Schedule M, ETH. Schedule O also discusses XLM and Tether accounting. | See prior manifest |
| 202603109349302575 | FLI 2025, Schedule I, recipient 33-4885213. Related receipt in 202603199349300710. | See prior manifest |

These are dollar valuations and disclosed organizational transactions. A link between the SHIB donation and a particular political payment would require additional source-specific accounting or instructions. No public records requests were sent.
