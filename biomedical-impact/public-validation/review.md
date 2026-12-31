# Can local Qwen review an ALS funding proposal?

[Policy study](README.md) · [Shared evidence packet](als-validation-task.txt) · [Second-pass addition](checked-addition.txt) · [Local replay script](run_local.py)

**For a first policy review, yes. For unsupervised financial analysis, no.** This December 31, 2026 exercise compared one response per setup per pass. The reviewers received the same short evidence packet and an intentionally misleading pitch. They were asked to use only the supplied evidence. No patient records were provided. The models were reviewers, not research sources.

| Setup | Initial review | With verified numbers supplied |
|---|---|---|
| Qwen2.5 14B, local | Identified the ceftriaxone precedent, premature trial proposal, privacy concern and separate coverage decision. Failed to compute the contribution and claimed a negative funding need. | Repeated both thresholds but introduced an unsupported $2,000 unit assumption and calculated revenue incorrectly. Overstated what was known about the absence of an earmark. |
| Mistral 7B, local | Challenged the pitch but proposed a hypothetical trial as precedent and confused a share reduction with an increase. Neither threshold was correct. | Repeated both thresholds. Did not derive them and inferred a budget shortfall from a commercial calculation. |
| Mistral Medium 3.5 through Vibe | Used the right precedent and separated review from coverage. Reported $2,000 and $4,000 by omitting success probability. | Correctly derived $8,000 and $16,000. Limited the earmark conclusion to evidence provided. |

### Independent answer key

The hypothetical $10 million cost less $8 million grant leaves $2 million. At 10% share the sponsor supplies 2,000 × 5 × 0.10 = 1,000 patient-years conditional on success. Weighting by 25% yields 250 expected patient-years. Dividing $2 million by 250 gives **$8,000**. At 5% share the denominator falls to 125, so the threshold is **$16,000**. This uses zero discounting as requested in the exercise. The [original financial scenarios](../generic-scenarios.csv) use different timing and discount assumptions.

### Reproducibility and limits

Local runs used Ollama 0.5.4 on a workstation with an RTX 4090. Qwen2.5 14B (7cdf5a0187d5, Q4_K_M, 9.0 GB) and Mistral 7B (6577803aa9a0, 4.4 GB) ran sequentially at temperature zero, seed 42, 4,096-token context and a 1,100-token generation cap. Local wall times including model loading were 13.11 and 7.98 seconds for Qwen, 7.00 and 3.98 for Mistral. The two Vibe jobs reported combined usage of about $0.13. The hosted wrapper adds instructions and has different runtime settings. Local compute and electricity costs were not measured.

Run `python3 -B run_local.py` here with the two models installed in local Ollama. The script checks the answer key using the [existing function](../generic_economics.py) before making requests, then prints JSON lines to stdout. The second pass is a fresh request with a verified answer and tighter length target. It measures how reviewers use a correction, not independent problem solving. A different model revision or runtime can change outputs.

No general ranking follows from this sample. The exercise did not test autonomous literature searches, citation retrieval, tool use or long documents. Use Qwen to flag unsupported claims, identify missing evidence and draft questions. Give arithmetic to tested code. Have a person check every conclusion against sources before it enters a decision record.
