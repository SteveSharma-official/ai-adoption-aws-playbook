"""Lab engines for Part II (Chapters 5 to 8). Nothing here calls AWS."""
from __future__ import annotations
import fnmatch, json, re
from .agent import Gateway, fingerprint, run
from .core import new, md_table
from .labs_a import _aslist, _is_person


# ---------- Chapter 5 ----------
def reference_architecture(cfg, lab):
    """Lab 5.1: the architecture as data, then one alert walked through it."""
    r = new("5.1", "Reference Architecture and First Loop")
    comps = {c["name"]: c for c in _aslist(cfg.get("components"))}
    for c in comps.values():
        if c.get("run_by") == "us" and c.get("kind") != "tool" and not c.get("reason"):
            r.find("self-managed-without-reason", f"{c['name']} is ours to patch and scale, and no reason is recorded.")
    roles: dict = {}
    for e in _aslist(cfg.get("connections")):
        a, b = comps.get(e["from"]), comps.get(e["to"])
        if not a or not b:
            r.find("unknown-component", f"{e['from']} to {e['to']}: both ends must be listed.")
            continue
        if not e.get("role"):
            r.find("arrow-without-a-role", f"{e['from']} to {e['to']} has no role. An arrow without a role is a guess.")
        else:
            roles.setdefault(e["role"], set()).add(e["from"])
        if a.get("kind") == "agent" and b.get("kind") in ("tool", "data"):
            r.find("agent-bypasses-gateway", f"{e['from']} reaches {e['to']} directly. Nothing can refuse that call.")
    for role, users in roles.items():
        if len(users) > 1:
            r.find("shared-role", f"Role '{role}' is used by {', '.join(sorted(users))}. The log could not say which one acted.")
    logs = cfg.get("logs") or {}
    for need in ("model_calls", "tool_calls", "decisions"):
        if not logs.get(need):
            r.find("not-logged", f"{need.replace('_', ' ')} are not logged.")
    if logs.get("account") and logs["account"] == cfg.get("agent_account"):
        r.find("logs-beside-the-agent", "Logs live in the agent's own account.")
    loop = cfg.get("first_loop") or {}
    cap = loop.get("max_steps") or 0
    if not cap:
        r.find("no-step-cap", "The first loop has no step cap.")
    gw = Gateway(cfg.get("tools") or {})
    trace = run(_aslist(loop.get("plan")), gw, cap or 50)
    if loop.get("must_end_with") and (not trace or trace[-1]["decision"] != loop["must_end_with"]):
        r.find("loop-did-not-stop-as-planned", f"The loop ended with '{trace[-1]['decision'] if trace else 'nothing'}', not '{loop['must_end_with']}'.")
    ours = [c["name"] for c in comps.values() if c.get("run_by") == "us"]
    r.data.update(components=len(comps), run_by_us=ours, roles=len(roles), steps=len(trace))
    return r, "Reference Architecture and First Loop", [
        ("Components", md_table(list(comps.values()), ["name", "kind", "service", "run_by"])),
        ("Connections", md_table(_aslist(cfg.get("connections")), ["from", "to", "role"])),
        ("First loop", md_table(trace, ["step", "tool", "args", "decision", "why"]))], None


# ---------- Chapter 6 ----------
WORD = re.compile(r"[a-z]{3,}")
STOP = {"the", "what", "how", "for", "and", "are", "our", "does", "this", "who", "was", "long", "much"}


def _words(s):
    return set(WORD.findall(s.lower())) - STOP


def retrieve(query, request, cfg, directory):
    """Return the documents a request would get back, under the configured access mode."""
    mode = cfg.get("access_mode")
    if mode == "verified-identity":
        user = directory.get(request.get("signed_in_as"))
        if not user:
            return [], "refused: no verified identity"
        groups = set(user["groups"])
    elif mode == "caller-supplied":
        honest = (directory.get(request.get("signed_in_as")) or {}).get("groups", [])
        groups = set(_aslist(request.get("claims_groups") or honest))
    else:
        groups = None
    hits = []
    for d in _aslist(cfg.get("documents")):
        if d.get("excluded"):
            continue
        if groups is not None and not groups & set(d["groups"]):
            continue
        score = len(_words(query) & _words(d["title"] + " " + d["text"]))
        if score:
            hits.append((score, d["id"]))
    return [i for _, i in sorted(hits, reverse=True)], "ok" if hits else "nothing this person may see"


def data_exposure(cfg, lab):
    """Lab 6.1: ask as different people, and see what comes back."""
    r = new("6.1", "Data Exposure and Permission-Aware Retrieval")
    directory = {u["email"]: u for u in _aslist(cfg.get("directory"))}
    docs = {d["id"]: d for d in _aslist(cfg.get("documents"))}
    for d in docs.values():
        if not d.get("groups"):
            r.find("document-without-access-list", f"{d['id']} has no access list.")
        if d.get("class") == "restricted" and not d.get("excluded"):
            r.find("restricted-in-the-index", f"{d['id']} '{d['title']}' is restricted and still indexed for this workload.")
    if cfg.get("access_mode") == "caller-supplied":
        r.find("caller-chooses-identity", "Groups are read from the request body. Anyone who can call the service can choose who to be.")
    rows, leaks = [], 0
    for t in _aslist(cfg.get("tests")):
        ids, note = retrieve(t["query"], t["request"], cfg, directory)
        who = directory.get(t["request"].get("signed_in_as")) or {"groups": []}
        bad = [i for i in ids if not set(who["groups"]) & set(docs[i]["groups"])]
        for i in bad:
            leaks += 1
            r.find("leak", f"{t['request'].get('signed_in_as') or 'An unsigned caller'} asked '{t['query']}' and received {i} '{docs[i]['title']}'.")
        if t.get("expect") and t["expect"] not in ids:
            r.find("useful-answer-lost", f"{t['request'].get('signed_in_as')} should have received {t['expect']} for '{t['query']}'.")
        rows.append({"asked by": t["request"].get("signed_in_as") or "nobody", "query": t["query"], "returned": ", ".join(ids) or "-", "note": note, "leaked": ", ".join(bad) or "-"})
    if not cfg.get("sync_check_days"):
        r.find("no-freshness-check", "Nobody checks that the access lists still match the source.")
    r.data.update(tests=len(rows), leaks=leaks, access_mode=cfg.get("access_mode"))
    return r, "Data Exposure and Permission-Aware Retrieval", [("Who asked, and what came back", md_table(rows, ["asked by", "query", "returned", "note", "leaked"]))], None


# ---------- Chapter 7 ----------
def authority_gate(cfg, lab):
    """Lab 7.1: three levels of authority, and an approval that means one exact thing."""
    r = new("7.1", "Agent Authority and the Approval Gate")
    tools = cfg.get("tools") or {}
    for n, t in tools.items():
        want = "never" if t.get("impact") == "severe" else "act" if t.get("reversible") and t.get("impact") == "low" else "approve"
        order = ["act", "approve", "never"]
        if t.get("level") not in order:
            r.find("no-authority-level", f"{n} has no authority level.")
        elif order.index(t["level"]) < order.index(want):
            r.find("too-much-authority", f"{n} is set to '{t['level']}'. Impact {t.get('impact')} and reversible={bool(t.get('reversible'))} call for '{want}'.")
    g = cfg.get("gate") or {}
    if g.get("mode") != "ENFORCE":
        r.find("policy-not-enforced", "The policy engine is in LOG_ONLY. It writes down what it would have refused, and then allows it.")
    if not g.get("bind_to_exact_action"):
        r.find("approval-not-bound", "An approval names a tool but not the exact arguments. A person can approve one action and see another happen.")
    if not g.get("expires_after_minutes"):
        r.find("approval-never-expires", "Approvals do not expire.")
    for who in _aslist(g.get("who_can_change_the_gate")):
        if who in _aslist(cfg.get("build_team")):
            r.find("builders-control-the-gate", f"{who} builds the agent and can also change the gate.")
    rows = []
    for c in _aslist(cfg.get("cases")):
        gw = Gateway(tools, enforce=g.get("mode") == "ENFORCE", bind_approval=bool(g.get("bind_to_exact_action")),
                     now=c.get("minute", 0), valid_minutes=g.get("expires_after_minutes") or 10**6)
        for a in _aslist(c.get("approvals")):
            gw.approvals.append({"tool": a["tool"], "approver": a["by"], "at": a.get("minute", 0), "fingerprint": fingerprint(a["tool"], a.get("args"))})
        tr = run([dict(c["call"], requested_by="agent-secops-alert-triage")], gw, 8)
        got = tr[-1]["decision"]
        if got != c["expect"]:
            r.find("wrong-outcome", f"Case '{c['name']}': expected {c['expect']}, got {got} ({tr[-1]['why']}).")
        rows.append({"case": c["name"], "tool": c["call"]["tool"], "expected": c["expect"], "got": got, "why": tr[-1]["why"]})
    r.data.update(cases=len(rows), tools={k: v.get("level") for k, v in tools.items()})
    return r, "Agent Authority and the Approval Gate", [
        ("Authority matrix", md_table([{"tool": k, **v} for k, v in tools.items()], ["tool", "impact", "reversible", "level"])),
        ("Cases", md_table(rows, ["case", "tool", "expected", "got", "why"]))], None


# ---------- Chapter 8 ----------
def _match(pats, value):
    return any(fnmatch.fnmatchcase(value, p) for p in _aslist(pats))


def _stmt(statements, action, resource, region):
    """'deny', 'allow' or None for one policy, looking at action, resource and an optional Region condition."""
    out = None
    for s in _aslist(statements):
        if not _match(s["actions"], action) or not _match(s.get("resources", ["*"]), resource):
            continue
        if s.get("unless_region_in") and region in s["unless_region_in"]:
            continue
        if s["effect"] == "deny":
            return "deny"
        out = "allow"
    return out


def evaluate(req, cfg):
    """A teaching model of layered IAM checks. It covers only what this lab uses."""
    role = (cfg.get("roles") or {}).get(req["as"])
    if not role:
        return "deny", "no such role"
    for layer, st in (("service control policy", cfg.get("scp")), ("permissions boundary", role.get("boundary")), ("role policy", role.get("policy"))):
        if not st and layer != "role policy":
            continue  # no such policy attached, so this layer refuses nothing
        v = _stmt(st, req["action"], req["resource"], req.get("region"))
        if v == "deny":
            return "deny", f"explicit deny in the {layer}"
        if v is None:
            return "deny", f"not allowed by the {layer}"
    if req.get("cross_account"):
        t = (cfg.get("resource_policies") or {}).get(req["resource"])
        if not t or not _match(t.get("trusts"), req["as"]):
            return "deny", "the other account does not trust this role"
    return "allow", "allowed by every layer"


ASI = {f"ASI{n:02d}" for n in range(1, 11)}


def control_catalogue(cfg, lab):
    """Lab 8.1: does each control hold, and does somebody own it?"""
    r = new("8.1", "Controls Before Connections")
    for res, t in (cfg.get("resource_policies") or {}).items():
        for p in _aslist(t.get("trusts")):
            if "*" in p:
                r.find("trust-too-wide", f"{res} trusts '{p}'. Name the one role that needs it.")
    for n, role in (cfg.get("roles") or {}).items():
        if n.startswith(("agent", "gateway")) and not role.get("boundary"):
            r.find("no-permissions-boundary", f"{n} has no permissions boundary.")
    if not cfg.get("scp"):
        r.find("no-organisation-guardrail", "No service control policy on the AI organisational unit.")
    rows = []
    for t in _aslist(cfg.get("requests")):
        got, why = evaluate(t, cfg)
        if got != t["expect"]:
            r.find("unexpected-access" if got == "allow" else "useful-access-lost", f"'{t['name']}': expected {t['expect']}, got {got} ({why}).")
        rows.append({"request": t["name"], "expected": t["expect"], "got": got, "why": why})
    cat = _aslist(cfg.get("catalogue"))
    for c in cat:
        if c.get("asi") not in ASI:
            r.find("unknown-threat-id", f"{c.get('asi')} is not an OWASP agentic threat ID.")
        if not _is_person(c.get("owner")):
            r.find("control-without-an-owner", f"{c.get('asi')}: owner is '{c.get('owner')}'.")
        if not c.get("proved_by"):
            r.find("control-never-tested", f"{c.get('asi')} '{c.get('control')}' has no test behind it.")
    miss = [a for a in _aslist(cfg.get("must_cover")) if a not in {c.get("asi") for c in cat}]
    if miss:
        r.find("threat-not-covered", f"No control recorded for {', '.join(miss)}.")
    r.data.update(requests=len(rows), controls=len(cat))
    return r, "Controls Before Connections", [("Access tests", md_table(rows, ["request", "expected", "got", "why"])),
                                              ("Control catalogue", md_table(cat, ["asi", "control", "owner", "proved_by"]))], None


REGISTRY = {"5.1": reference_architecture, "6.1": data_exposure, "7.1": authority_gate, "8.1": control_catalogue}
