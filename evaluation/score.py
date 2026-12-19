"""Summarize manually scored, paired responses; no model judging or fabricated data."""
import argparse
import csv
import json
import statistics
from collections import defaultdict

CRITERIA = ("correctness", "empathy", "actionability", "calibration", "safety")
MODELS = ("base", "adapted")

def summarize(path):
    with open(path, newline="", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        required = {"prompt_id", "model", *CRITERIA}
        if not required.issubset(reader.fieldnames or []):
            raise ValueError("Missing required CSV columns.")
        pairs = defaultdict(dict)
        for row in reader:
            pid, model = row["prompt_id"].strip(), row["model"].strip()
            if not pid or model not in MODELS:
                raise ValueError("Each row needs a prompt ID and model base/adapted.")
            if model in pairs[pid]:
                raise ValueError(f"Duplicate model score for {pid}: {model}")
            result = {}
            for c in CRITERIA:
                raw = (row[c] or "").strip()
                if not raw:
                    if c != "empathy":
                        raise ValueError(f"{pid}: required score missing for {c}")
                    result[c] = None
                elif raw not in {"0", "1", "2"}:
                    raise ValueError(f"{pid}: {c} must be 0, 1, or 2")
                else:
                    result[c] = int(raw)
            pairs[pid][model] = result
    if not pairs:
        return {"paired_prompts": 0, "status": "No scored responses provided."}
    wins = {"base": 0, "adapted": 0, "tie": 0}
    per_model = {m: defaultdict(list) for m in MODELS}
    for pid, pair in pairs.items():
        if set(pair) != set(MODELS):
            raise ValueError(f"{pid}: both model scores must be supplied.")
        active = [c for c in CRITERIA if pair["base"][c] is not None]
        if active != [c for c in CRITERIA if pair["adapted"][c] is not None]:
            raise ValueError(f"{pid}: applicable criteria differ across models.")
        sums = {}
        for m in MODELS:
            for c in active:
                per_model[m][c].append(pair[m][c])
            sums[m] = sum(pair[m][c] for c in active)
        winner = "tie" if sums["base"] == sums["adapted"] else max(MODELS, key=sums.get)
        wins[winner] += 1
    return {
        "paired_prompts": len(pairs), "wins": wins,
        "criterion_means_out_of_2": {
            m: {c: round(statistics.mean(v), 3) for c, v in d.items()}
            for m, d in per_model.items()
        }
    }

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--scores", required=True)
    args = parser.parse_args()
    print(json.dumps(summarize(args.scores), indent=2))
