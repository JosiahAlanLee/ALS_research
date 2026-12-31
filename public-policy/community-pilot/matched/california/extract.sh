#!/usr/bin/env bash
# In a scratch directory with ca.zip, generate temporary extracts. Keep outside Git.
set -euo pipefail
export LC_ALL=C
pattern='Lightcone|Lighthaven|Effective Ventures|Effective Altruism|Coefficient Giving|Public First|Guardrails Action|Guardrails Alliance|Americans for Responsible Innovation|Future of Life|AI Safety|Artificial Intelligence Safety|Anthropic|OpenAI|Open AI|Center for Applied Rationality|Good Ventures|Machine Intelligence Research|Manifold for Charity|Open Philanthropy|Abundant Future|Jobs and Democracy|Defending Our Values|Safe AI Project|Safe AI California|Encode Justice|Secure AI Project|Encode AI Corporation'
for f in CVR_CAMPAIGN_DISCLOSURE CVR_LOBBY_DISCLOSURE; do
 unzip -p ca.zip "CalAccess/DATA/${f}_CD.TSV" | cut -f1-8,14-16,44 > "$f.tsv"
done
awk -F'\t' '$6~/^(1479390|1466974|1478037|1468792|1478451|1476421|1476544)$/{print $1}' CVR_LOBBY_DISCLOSURE.tsv > selected
unzip -p ca.zip CalAccess/DATA/SMRY_CD.TSV |awk -F'\t' 'NR==FNR {a[$1];next} FNR==1 || $1 in a' selected - > smry.tsv
for f in RCPT EXPN; do
 unzip -p ca.zip "CalAccess/DATA/${f}_CD.TSV" |grep -aiE "^FILING_ID|^(2640702|2668547|2704164|2724907|2826297|2826300|2846469|2811196|2828042|2851651|3067629|3112354|3155609|3181153|3214923|3198865|3147426|3173395|3137975|3199095)[[:space:]]|1480805|1415551|Californians? for Responsible Artificial Intelligence|$pattern" > "$f.all"
done
