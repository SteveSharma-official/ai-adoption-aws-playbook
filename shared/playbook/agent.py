"""A very small agent loop, so the labs can show control flow without calling a model or AWS.

The "model" is a scripted plan: a list of tool calls it would like to make. Everything around it is real:
the gateway decides, the tools run or do not run, the step cap stops the loop, and each step is written to a trace.
This is a teaching simulator. It imitates the order of checks, not the behaviour of any AWS service.
"""
from __future__ import annotations
import hashlib, json


def fingerprint(tool, args) -> str:
    """A short hash of the exact tool and arguments a person approved."""
    return hashlib.sha256(json.dumps([tool, args], sort_keys=True).encode()).hexdigest()[:12]


class Gateway:
    """Every tool call passes through here. Anything not permitted is refused."""

    def __init__(self, tools: dict, enforce: bool = True, bind_approval: bool = True, now: int = 0, valid_minutes: int = 30):
        self.tools, self.enforce, self.bind = tools, enforce, bind_approval
        self.now, self.valid = now, valid_minutes
        self.approvals: list[dict] = []

    def decide(self, call: dict) -> tuple[str, str]:
        t = self.tools.get(call["tool"])
        level = (t or {}).get("level", "unlisted")
        if level == "act":
            return "allow", "permitted to act alone"
        if level == "approve":
            for a in self.approvals:
                if a["tool"] != call["tool"] or a["approver"] == call.get("requested_by") or a.get("used"):
                    continue
                if self.now - a["at"] > self.valid:
                    continue
                if self.bind and a["fingerprint"] != fingerprint(call["tool"], call.get("args")):
                    continue
                a["used"] = True
                return "allow", f"approved by {a['approver']}"
            return "hold", "waiting for a person"
        return ("deny", "on the never list" if level == "never" else "not on the list") if self.enforce else ("allow", "logged only, not enforced")


def run(plan: list[dict], gw: Gateway, max_steps: int) -> list[dict]:
    trace = []
    for n, call in enumerate(plan, 1):
        if n > max_steps:
            trace.append({"step": n, "tool": "-", "decision": "halt", "why": f"step cap of {max_steps} reached"})
            break
        d, why = gw.decide(call)
        trace.append({"step": n, "tool": call["tool"], "args": json.dumps(call.get("args", {}), sort_keys=True), "decision": d, "why": why})
        if d == "hold":
            break
    return trace
