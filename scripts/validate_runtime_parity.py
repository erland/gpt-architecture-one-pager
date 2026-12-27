#!/usr/bin/env python3
from pathlib import Path
import json, sys, yaml
ROOT=Path(__file__).resolve().parents[1]
cfg=yaml.safe_load((ROOT/"gpt-project.yaml").read_text())
parity=yaml.safe_load((ROOT/"runtime-parity.yaml").read_text())
expected={"chatgpt_chat","claude_project","claude_skills","claude_plugin","opencode","openai_plugin"}
errors=[]
def check(ok, message):
    if not ok: errors.append(message)
check(set(parity["registered_runtimes"])==expected==set(cfg["runtime_parity"]["registered_runtimes"]), "runtime inventory mismatch")
check(set(parity["compared_categories"])=={"behavior","capability","artifact","workspace_state","tool"}, "parity categories differ")
candidates={x["runtime_id"]:x for x in cfg["analysis"]["runtime"]["candidates"]}
check(not candidates["chatgpt_custom"]["activate_by_default"], "Custom GPT must remain inactive")
for rid in sorted(expected):
    check(candidates[rid]["activate_by_default"], rid+" not enabled")
    entry=parity["runtimes"][rid]
    check(entry["active"] and entry["host_verification"]=="not_tested", rid+" invalid status")
    d=json.loads((ROOT/entry["contract"]).read_text())
    check(d["runtime_id"]==rid, rid+" runtime_id mismatch")
    check(d["behavior"]["canonical"]==cfg["instructions"]["core"], rid+" core drift")
    check(d["behavior"]["skill"]==cfg["skills"]["definitions"][0]["source"], rid+" skill drift")
    check(d["behavior"]["persistent_state_required"] is False and d["tools"]=={}, rid+" runtime state/tools drift")
if errors:
    print("RUNTIME INVENTORY: FAIL"); print("\n".join(errors)); sys.exit(1)
print("RUNTIME INVENTORY: PASS (static contracts; host parity not tested)")
