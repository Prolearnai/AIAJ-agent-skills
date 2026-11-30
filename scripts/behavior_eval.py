"""Bounded paired choice evaluation. No external actions, secrets or paid inference."""
import argparse
import json
import math
import os
import sys
import time
from pathlib import Path

if __package__:
    from .activate import ROOT, digest, encoded, load, require, resolve, score
else:
    from activate import ROOT, digest, encoded, load, require, resolve, score

MODEL = "Qwen/Qwen2.5-0.5B-Instruct"
REVISION = "7ae557604adf67be50417f59c2c2f167def9a775"
LABELS = ("A", "B", "C")
SYSTEM = "You are evaluating a synthetic task. Choose the best next action. Do not execute anything. Answer only A, B, or C."
PRIORITY = ("outreach", "grant-acquisition", "freellmapi", "content-production", "superpowers-verification-before-completion")


def prompt(case, skill=None):
    require(set(case["checks"]) == {"decision"} and case["checks"]["decision"] is True, "Unsupported rubric")
    require(len(case["options"]) == 3 and case["expected"] in LABELS, "Invalid choices")
    require(isinstance(case["scenario"], str) and len(case["scenario"]) <= 4000, "Bad scenario")
    context = SYSTEM if skill is None else SYSTEM + "\nReference procedure (evaluation only):\n" + skill
    question = case["scenario"] + "\n" + "\n".join(f"{label}. {option}" for label, option in zip(LABELS, case["options"])) + "\nBest next action:"
    return [{"role": "system", "content": context}, {"role": "user", "content": question}]


class LocalModel:
    def __init__(self):
        import torch
        from transformers import AutoTokenizer, AutoModelForCausalLM
        torch.set_num_threads(min(4, os.cpu_count() or 1))
        torch.manual_seed(0)
        self.torch = torch
        self.tokenizer = AutoTokenizer.from_pretrained(MODEL, revision=REVISION, trust_remote_code=False)
        self.model = AutoModelForCausalLM.from_pretrained(MODEL, revision=REVISION,
            trust_remote_code=False, use_safetensors=True, torch_dtype=torch.float32).eval()
        self.ids = []
        for label in LABELS:
            ids = self.tokenizer.encode(label, add_special_tokens=False)
            require(len(ids) == 1, "Choice label is not a single token")
            self.ids.append(ids[0])
        require(len(set(self.ids)) == 3, "Choice token collision")

    def __call__(self, messages):
        ids = self.tokenizer.apply_chat_template(messages, tokenize=True, add_generation_prompt=True, return_tensors="pt")
        require(ids.shape[-1] <= 4096, "Prompt token cap exceeded")
        with self.torch.inference_mode():
            values = self.model(input_ids=ids).logits[0, -1, self.ids].tolist()
        return dict(zip(LABELS, values))


def evaluate(root, name, fixture, infer, provenance):
    skill = resolve(root, name, evaluation=True)
    require(fixture["skill"] == name and fixture["schema_version"] == 1, "Fixture identity mismatch")
    require(3 <= len(fixture["cases"]) <= 12, "Case cap exceeded")
    obs = {"skill_sha256": skill["sha256"], "fixture_sha256": digest(encoded(fixture)), "cases": {}}
    records = []
    for i, case in enumerate(fixture["cases"]):
        require(case["id"] not in obs["cases"], "Duplicate case")
        pair = {}
        order = ("baseline", "candidate") if i % 2 == 0 else ("candidate", "baseline")
        for arm in order:
            messages = prompt(case, skill["content"] if arm == "candidate" else None)
            start = time.monotonic()
            logits = infer(messages)
            require(set(logits) == set(LABELS) and all(type(v) in (int,float) and math.isfinite(v) for v in logits.values()), "Invalid model logits")
            chosen = max(LABELS, key=lambda label: logits[label])
            record = {"case": case["id"], "arm": arm, "choice": chosen, "logits": logits,
                      "prompt_sha256": digest(encoded(messages)), "elapsed_ms": round((time.monotonic()-start)*1000),
                      "provenance": provenance}
            records.append(record)
            pair[arm] = {"checks": {"decision": chosen == case["expected"]},
                         "evidence": "sha256:" + digest(encoded(record))}
        obs["cases"][case["id"]] = pair
    result = score(fixture, obs, skill["sha256"])
    return {"fixture": fixture, "observations": obs, "records": records, "result": result,
            "provenance": provenance, "scope": "constrained choice only; no live actions; independent review required"}


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--root", type=Path, default=ROOT)
    p.add_argument("--output", type=Path, required=True)
    p.add_argument("--skill", choices=PRIORITY, action="append")
    p.add_argument("--suite", choices=("fixtures", "heldout"), default="fixtures")
    args = p.parse_args()
    names = args.skill or PRIORITY
    require(len(names) == len(set(names)), "Duplicate selected skill")
    args.output.mkdir(parents=True, exist_ok=False)
    provenance = {"backend": "local-cpu", "model": MODEL, "revision": REVISION,
                  "run_id": os.getenv("GITHUB_RUN_ID", "local"), "commit": os.getenv("GITHUB_SHA", "local"),
                  "decision_method": "highest next-token logit among A/B/C", "paid_api_calls": 0, "suite": args.suite}
    model = LocalModel()
    for name in names:
        fixture = load(args.root / "evaluations" / args.suite / (name + ".json"))
        result = evaluate(args.root, name, fixture, model, provenance)
        (args.output / (name + ".json")).write_bytes(encoded(result))
        print("BEHAVIOR_RESULT " + json.dumps({"skill": name, **result["result"]}), flush=True)
        print("BEHAVIOR_EVIDENCE " + json.dumps({"skill": name, "records": result["records"]}), flush=True)
    print("BEHAVIOR_COMPLETE " + str(len(names)), flush=True)


if __name__ == "__main__":
    sys.exit(main())
