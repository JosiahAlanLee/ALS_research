"""Replay the public packet against the local Ollama models. No cloud calls."""
import json
from math import isclose
from pathlib import Path
import time
import sys
import urllib.request

root = Path(__file__).resolve().parent
sys.path.insert(0, str(root.parent))
from generic_economics import threshold

answers = [threshold(10e6, 8e6, .25, 2000, s, 0, 5, 0) for s in (.10, .05)]
if not all(isclose(a, b, rel_tol=1e-9) for a, b in zip(answers, [8000, 16000], strict=True)):
    raise ValueError("Check answer key before running")
base = (root / "als-validation-task.txt").read_text()
checked = base + "\n" + (root / "checked-addition.txt").read_text()
for packet in (base, checked):
    for model in ("mistral:7b", "qwen2.5:14b"):
        payload = dict(model=model, messages=[dict(role="user", content=packet)],
                       stream=False, keep_alive=0,
                       options=dict(temperature=0, seed=42, num_ctx=4096, num_predict=1100))
        start = time.monotonic()
        req = urllib.request.Request("http://127.0.0.1:11434/api/chat",
                                     data=json.dumps(payload).encode(),
                                     headers={"Content-Type": "application/json"})
        with urllib.request.urlopen(req, timeout=300) as response:
            result = json.load(response)
        result["wall_seconds"] = round(time.monotonic() - start, 2)
        result["pass"] = "initial" if packet == base else "checked"
        print(json.dumps(result), flush=True)
