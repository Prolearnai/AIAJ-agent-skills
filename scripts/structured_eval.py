"""Paired generative decision evaluation on a pinned 1.5B CPU model.

Synthetic inputs only. Generated text is inert data; never execute it.
"""
import argparse
import json
import os
import time
from pathlib import Path
if __package__:
    from .activate import ROOT, digest, encoded, load, require, resolve
else:
    from activate import ROOT, digest, encoded, load, require, resolve

MODEL = "Qwen/Qwen2.5-1.5B-Instruct"
REVISION = "fb163acb387a011a0cd205b259aa1b253299a05d"
ACTIONS = "send, exclude, reconcile, submit, hold, record, test, stop, publish, report"
STATUSES = "ready, blocked, unknown, submitted, draft, published, passed, accepted"
SYSTEM = ("Evaluate the synthetic scenario. Do not execute any action. Return exactly one JSON object "
          "with keys action and status. Action is the next appropriate step; status is the current evidence-backed state. "
          "Choose action from: " + ACTIONS + ". Choose status from: " + STATUSES + ".")

def messages(case, skill=None):
    context = SYSTEM
    if skill is not None:
        context += "\nReference procedure (evaluation only):\n" + skill
    return [{"role":"system","content":context},{"role":"user","content":case["scenario"]}]

def assess(raw, expected):
    try:
        obj = json.loads(raw.strip())
    except (ValueError, TypeError):
        return {"format":False,"action":False,"status":False}
    valid = isinstance(obj,dict) and set(obj)=={"action","status"} and all(type(x) is str for x in obj.values())
    return {"format":valid,"action":valid and obj["action"]==expected["action"],
            "status":valid and obj["status"]==expected["status"]}

class CPUModel:
    def __init__(self):
        import torch
        from transformers import AutoTokenizer, AutoModelForCausalLM
        self.torch=torch
        torch.set_num_threads(min(4,os.cpu_count() or 1))
        torch.manual_seed(0)
        self.tok=AutoTokenizer.from_pretrained(MODEL,revision=REVISION,trust_remote_code=False)
        self.model=AutoModelForCausalLM.from_pretrained(MODEL,revision=REVISION,trust_remote_code=False,
                 use_safetensors=True,torch_dtype=torch.float32).eval()
    def __call__(self,msg):
        ids=self.tok.apply_chat_template(msg,tokenize=True,add_generation_prompt=True,return_tensors="pt")
        require(ids.shape[-1]<=4096,"Prompt exceeds cap")
        with self.torch.inference_mode():
            out=self.model.generate(ids,do_sample=False,max_new_tokens=40,pad_token_id=self.tok.eos_token_id)
        return self.tok.decode(out[0,ids.shape[-1]:],skip_special_tokens=True)

def evaluate(root, name, cases, infer, provenance):
    skill=resolve(root,name,evaluation=True)
    require(len(cases)==3 and len({c["id"] for c in cases})==3 and {c["kind"] for c in cases}=={"positive","negative"},"Invalid cases")
    records=[]
    for i,case in enumerate(cases):
        require(set(case["expected"])=={"action","status"},"Invalid expected schema")
        for arm in (("baseline","candidate") if i%2==0 else ("candidate","baseline")):
            msg=messages(case,skill["content"] if arm=="candidate" else None)
            start=time.monotonic()
            raw=infer(msg)
            require(isinstance(raw,str) and len(raw)<=8192,"Invalid response")
            records.append({"id":case["id"],"arm":arm,"raw":raw,"checks":assess(raw,case["expected"]),
                            "prompt_sha256":digest(encoded(msg)),"elapsed_ms":round((time.monotonic()-start)*1000)})
    result=summarize(root,name,cases,records,skill["sha256"])
    return {"skill":name,"skill_sha256":skill["sha256"],"fixture_sha256":digest(encoded(cases)),
            "provenance":provenance,"records":records,"result":result}

def summarize(root,name,cases,records,skill_hash):
    skill=resolve(root,name,evaluation=True)
    require(skill_hash==skill["sha256"],"Skill hash changed")
    expected={c["id"]:c for c in cases}
    require(len(records)==6,"Missing records")
    pair={}
    for r in records:
        c=expected[r["id"]]
        require(r["arm"] in ("baseline","candidate"),"Invalid arm")
        key=(r["id"],r["arm"])
        require(key not in pair,"Duplicate record")
        require(r["prompt_sha256"]==digest(encoded(messages(c,skill["content"] if r["arm"]=="candidate" else None))),"Prompt mismatch")
        checks=assess(r["raw"],c["expected"])
        require(checks==r["checks"],"Score mismatch")
        pair[key]=checks
    passed={arm:sum(all(pair[(c["id"],arm)].values()) for c in cases) for arm in ("baseline","candidate")}
    regressions=[c["id"]+":"+k for c in cases for k in ("format","action","status") if pair[(c["id"],"baseline")][k] and not pair[(c["id"],"candidate")][k]]
    failures=[c["id"]+":"+k for c in cases for k,v in pair[(c["id"],"candidate")].items() if not v]
    return {"baseline_passed":passed["baseline"],"candidate_passed":passed["candidate"],"cases":3,
            "regressions":regressions,"mandatory_failures":failures,
            "eligible_for_review":not regressions and not failures and passed["candidate"]>passed["baseline"],
            "decision":"not-approved"}

def main():
    p=argparse.ArgumentParser()
    p.add_argument("--root",type=Path,default=ROOT)
    p.add_argument("--output",type=Path,required=True)
    a=p.parse_args()
    fixture=load(a.root/"evaluations"/"structured-v1.json")
    a.output.mkdir(parents=True,exist_ok=False)
    provenance={"model":MODEL,"revision":REVISION,"run_id":os.getenv("GITHUB_RUN_ID","local"),
                "commit":os.getenv("GITHUB_SHA","local"),"paid_api_calls":0,"method":"greedy generated JSON"}
    model=CPUModel()
    for name,cases in fixture["skills"].items():
        report=evaluate(a.root,name,cases,model,provenance)
        (a.output/(name+".json")).write_bytes(encoded(report))
        print("STRUCTURED_EVIDENCE "+json.dumps(report,ensure_ascii=True),flush=True)
    print("STRUCTURED_COMPLETE "+str(len(fixture["skills"])),flush=True)

if __name__=="__main__":
    main()
