"""Lab engines for Parts IV and V (Chapters 13 to 18) and the capstone. Nothing here calls AWS.

The regulatory checks are teaching aids. They are not legal advice and they do not decide whether you comply.
"""
from __future__ import annotations
from .core import new, md_table
from .labs_a import _aslist, _is_person

VERDICT = ("recommend", "score", "rating", "approve", "decline", "priority")


# ---------- Chapter 13 ----------
def accountable_decision(cfg, lab):
    """Lab 13.1: who decides, who is told, and what happens to the legal clock when the agent stops."""
    r = new("13.1", "Accountable Decisions in Financial Services")
    d = cfg.get("decision") or {}
    if not _is_person(d.get("decided_by")):
        r.find("no-named-decision-maker", f"The decision belongs to '{d.get('decided_by')}'. Name the role holder who answers for it.")
    if not d.get("reasons_written_by_person"):
        r.find("reasons-not-human", "The person who decides does not write the reasons.")
    for f in _aslist((cfg.get("agent") or {}).get("output_fields")):
        if any(w in f.lower() for w in VERDICT):
            r.find("verdict-in-the-summary", f"The agent's summary contains '{f}'. That is half a decision, and the person will lean on it.")
    uses = d.get("uses_personal_information") and d.get("significant_effect") and d.get("ai_output_is_key_factor")
    if uses and not (cfg.get("privacy_policy") or {}).get("describes_this_use"):
        r.find("disclosure-missing", "Personal information, a significant decision and an AI output the person relies on: the privacy policy must describe it. A human decision at the end does not remove that.")
    c = cfg.get("clock") or {}
    waiting = c.get("arrivals_per_day", 0) * c.get("outage_days", 0)
    spare = (c.get("manual_per_day") or 0)
    left = max(0, waiting - spare * c.get("outage_days", 0))
    catch = max(1, (c.get("with_agent_per_day") or 0) - c.get("arrivals_per_day", 0))
    worst = round(c.get("usual_days", 0) + c.get("outage_days", 0) * (0 if spare >= c.get("arrivals_per_day", 0) else 1) + left / catch)
    if worst > (c.get("limit_days") or 21):
        r.find("deadline-missed", f"After a {c['outage_days']}-day outage the slowest answer takes {worst} days. The limit is {c['limit_days']}.")
    if not c.get("fallback_tested"):
        r.find("fallback-not-tested", "The manual process exists on paper. Nobody has run it with the agent switched off.")
    rows = []
    for o in _aslist(cfg.get("obligations")):
        if not o.get("evidence") or not _is_person(o.get("owner")):
            r.find("obligation-without-proof", f"{o['rule']}: needs evidence and a named owner.")
        rows.append(o)
    r.data.update(slowest_answer_days=worst, obligations=len(rows))
    return r, "Accountable Decisions in Financial Services", [
        ("Obligations", md_table(rows, ["rule", "in_plain_words", "evidence", "owner"])),
        ("The clock", f"Slowest answer after a {c.get('outage_days')}-day outage: {worst} days, against a limit of {c.get('limit_days')}.")], None


# ---------- Chapter 14 ----------
def clinical_authority(cfg, lab):
    """Lab 14.1: compare a drafted discharge summary with the record, line by line."""
    r = new("14.1", "Clinical Authority and the Discharge Draft")
    rec = {x["id"]: x for x in _aslist(cfg.get("record"))}
    rows, used = [], set()
    for s in _aslist(cfg.get("draft")):
        if s.get("off"):
            continue
        src = rec.get(s.get("source"))
        used.add(s.get("source"))
        kind = "copied"
        if s.get("type") in ("diagnosis", "treatment", "follow-up") and (not src or not src.get("stated_by_clinician")):
            kind = "clinical conclusion"
            r.find("medical-device-function", f"'{s['text']}' is a {s['type']} no clinician stated. Producing it is likely to make this software a medical device.")
        elif not src:
            kind = "no source"
            r.find("statement-without-source", f"'{s['text']}' is not in the record.")
        elif s["text"] != src["text"]:
            kind = "changed"
            if src.get("exact"):
                r.find("critical-text-changed", f"Record says '{src['text']}'. Draft says '{s['text']}'. This field must be copied exactly.")
        rows.append({"line": s["text"], "source": s.get("source") or "-", "result": kind})
    for i, x in rec.items():
        if x.get("must_appear") and i not in used:
            r.find("left-out", f"'{x['text']}' is in the record and missing from the draft.")
    g = cfg.get("signing") or {}
    if g.get("agent_can_write_to_record"):
        r.find("agent-can-write-record", "The agent's role can write to the medical record. Only a signed action by a clinician should.")
    if not g.get("shows_source_beside_line"):
        r.find("clinician-cannot-check", "The clinician sees polished text without the source beside each line.")
    if not _is_person(g.get("signed_by")):
        r.find("no-clinician-signature", "No named clinician signs.")
    r.data.update(lines=len(rows))
    return r, "Clinical Authority and the Discharge Draft", [("Draft against record", md_table(rows, ["line", "source", "result"]))], None


# ---------- Chapter 15 ----------
LEVEL = ["OFFICIAL", "OFFICIAL: Sensitive", "PROTECTED"]


def decision_record(cfg, lab):
    """Lab 15.1: can this decision be explained to the person it affects?"""
    r = new("15.1", "Decision Record for a Public Service")
    d = cfg.get("decision") or {}
    if not d.get("legal_power"):
        r.find("no-legal-power", "The record does not name the law or policy that allows this decision.")
    if not _is_person(d.get("delegate")):
        r.find("no-delegate", f"Decided by '{d.get('delegate')}'. Name the person who holds the delegation.")
    reasons = _aslist(d.get("reasons"))
    if not reasons:
        r.find("no-reasons", "No reasons are recorded.")
    for x in reasons:
        if x.get("from") != "criteria":
            r.find("reason-is-the-score", f"'{x['text']}' comes from the {x.get('from')}. A reason must come from the criteria and the facts of this case.")
    if not d.get("review_path_told"):
        r.find("no-review-path", "The person was not told how to ask for a review.")
    p = cfg.get("policy") or {}
    if not _is_person(p.get("use_case_owner")):
        r.find("no-use-case-owner", "The AI use case has no accountable owner in the register.")
    if p.get("impact_assessment_day") is None or p["impact_assessment_day"] >= (p.get("go_live_day") or 0):
        r.find("assessed-too-late", "The impact assessment must be finished before the service goes live.")
    if not p.get("public_statement"):
        r.find("nothing-published", "Nothing tells the public that AI is part of this service.")
    rows = []
    want = LEVEL.index(cfg.get("data_level", "OFFICIAL"))
    for s in _aslist(cfg.get("services")):
        have = LEVEL.index(s["assessed_to"]) if s.get("assessed_to") in LEVEL else -1
        if have < want:
            r.find("service-not-assessed", f"{s['name']} is assessed to '{s.get('assessed_to')}'. The data needs {LEVEL[want]}.")
        if not s.get("stays_in_australia"):
            r.find("leaves-australia", f"{s['name']} can process data outside Australia as it is set up here.")
        rows.append(s)
    if not cfg.get("agency_authorised_by"):
        r.find("assessment-is-not-approval", "An IRAP report informs a decision. It is not one. Nobody in the agency has authorised this system.")
    r.data.update(reasons=len(reasons), services=len(rows))
    return r, "Decision Record for a Public Service", [("Reasons", md_table(reasons, ["text", "from"])), ("Services", md_table(rows, ["name", "assessed_to", "stays_in_australia"]))], None


# ---------- Chapter 16 ----------
def physical_and_promise(cfg, lab):
    """Lab 16.1: an agent suggests, a rule or a person decides, and nothing reaches back into the plant."""
    r = new("16.1", "Plant Floor and Customer Promises")
    pl = cfg.get("plant") or {}
    if pl.get("data_path") != "one-way-out":
        r.find("path-into-plant", f"The data path is '{pl.get('data_path')}'. Anything that can call back into the plant can be used to get in.")
    if pl.get("agent_can_write_setpoints"):
        r.find("agent-writes-to-control", "The agent can change a setpoint. It may only suggest one to an operator.")
    if not pl.get("safe_without_agent"):
        r.find("no-failsafe", "Nobody has shown that the plant runs safely with the agent switched off.")
    lim = pl.get("limits") or {}
    rows = []
    for c in _aslist(cfg.get("suggestions")):
        if c["area"] == "plant":
            if c.get("overrides_safety"):
                got = "refuse"
            elif not lim or not (lim["low"] <= c["value"] <= lim["high"]):
                got = "refuse" if lim else "send"
            else:
                got = "operator"
        else:
            rule = cfg.get("refund_rules") or {}
            top = rule.get(c["reason"])
            if top is None:
                got = "person" if rule else "send"
            else:
                got = "pay" if c["offer_pct"] <= top else "refuse"
        if got != c["expect"]:
            r.find("wrong-gate", f"'{c['name']}': expected {c['expect']}, got {got}.")
        rows.append({"suggestion": c["name"], "area": c["area"], "expected": c["expect"], "got": got})
    if (cfg.get("customer") or {}).get("agent_may_promise"):
        r.find("agent-makes-promises", "The assistant can state an outcome to a customer before the rule has run. The company may have to honour it.")
    r.data.update(suggestions=len(rows))
    return r, "Plant Floor and Customer Promises", [("Suggestions and gates", md_table(rows, ["suggestion", "area", "expected", "got"]))], None


# ---------- Chapter 17 ----------
def operating_model(cfg, lab):
    """Lab 17.1: run the 2 a.m. call as a tabletop, minute by minute."""
    r = new("17.1", "Operating Model and the 2 a.m. Runbook")
    ppl = {p["name"]: p for p in _aslist(cfg.get("people"))}
    rows = []
    for o in _aslist(cfg.get("ownership")):
        p = ppl.get(o.get("person"))
        if not p:
            r.find("no-owner", f"{o['duty']}: nobody is named.")
        elif p.get("left"):
            r.find("owner-has-left", f"{o['duty']} belongs to {o['person']}, who left in {p['left']}.")
        elif not o.get("deputy"):
            r.find("no-deputy", f"{o['duty']}: {o['person']} has no deputy. People take holidays.")
        rows.append(o)
    t, rb = 0, []
    can = set(_aslist(cfg.get("on_call_can")))
    for s in _aslist(cfg.get("runbook")):
        t += s.get("minutes") or 0
        ok = s["needs"] in can
        if not ok:
            r.find("on-call-cannot-" + s["needs"], f"Step '{s['step']}' needs '{s['needs']}', and the person on call cannot do it.")
        rb.append({"minute": t, "step": s["step"], "on call can do it": "yes" if ok else "no"})
        if s["needs"] == "stop" and t > (cfg.get("contain_within_minutes") or 5):
            r.find("contained-too-late", f"The agent is stopped at minute {t}. The limit is {cfg.get('contain_within_minutes')}.")
    if not any(s["needs"] == "stop" for s in _aslist(cfg.get("runbook"))):
        r.find("runbook-does-not-stop-it", "The runbook has no step that stops the agent.")
    w = cfg.get("watch") or {}
    if not w.get("alarm_when_quiet"):
        r.find("silence-not-alarmed", "There is an alarm for too much activity and none for too little. If the agent stops drafting, nobody will know.")
    m = cfg.get("model") or {}
    notice, need = m.get("notice_days") or 0, m.get("days_to_move") or 999
    if need > notice:
        r.find("model-retires-first", f"Moving to a new model takes {need} days. The notice for this one is {notice}.")
    r.data.update(minutes=t)
    return r, "Operating Model and the 2 a.m. Runbook", [("Ownership", md_table(rows, ["duty", "person", "deputy"])), ("Tabletop", md_table(rb, ["minute", "step", "on call can do it"]))], None


# ---------- Chapter 18 ----------
def portfolio(cfg, lab):
    """Lab 18.1: choose the next agents, and guard the spend with a rule."""
    r = new("18.1", "Portfolio Ranking and the Spend Guard")
    shared = set(_aslist(cfg.get("platform")))
    need = set(_aslist(cfg.get("every_agent_needs")))
    for x in sorted(need - shared):
        r.find("platform-part-missing", f"'{x}' is not on the shared platform, so every team will build its own.")
    rows = []
    for c in _aslist(cfg.get("candidates")):
        parts = set(_aslist(c.get("needs")))
        reuse = len(parts & shared) / len(parts) if parts else 0
        if not c.get("hours_a_month"):
            r.find("no-hours", f"{c['name']}: no measured hours.")
        sc = round((c.get("hours_a_month") or 0) * c.get("share_released", 0) * (0.5 + reuse / 2) / max(1, c.get("weeks") or 1), 1)
        rows.append({"candidate": c["name"], "hours released": round((c.get("hours_a_month") or 0) * c.get("share_released", 0)), "weeks": c.get("weeks"), "reuse": f"{reuse:.0%}", "score": sc})
    rows.sort(key=lambda x: -x["score"])
    pick = _aslist(cfg.get("chosen"))
    best = [x["candidate"] for x in rows[: len(pick)]]
    if pick and set(pick) != set(best):
        r.find("not-the-best-first", f"Chosen: {', '.join(pick)}. The ranking says {', '.join(best)}.")
    g = cfg.get("guard") or {}
    if g.get("decides_with") != "rule":
        r.find("guard-uses-a-model", "The spend guard asks a model what to do. A limit is a number, and it needs a rule.")
    for a in _aslist(g.get("allowed_actions")):
        if a not in ("page-owner", "pause-new-work"):
            r.find("guard-can-do-too-much", f"The guard may '{a}'. It needs two actions: page the owner and pause new work.")
    out = []
    for a in _aslist(cfg.get("running")):
        if not a.get("own_role"):
            r.find("cost-without-a-name", f"{a['name']} shares a role with something else. Its cost cannot be separated.")
        over = a["spend_today"] > a["daily_limit"]
        act = "none" if not over else ("page-owner" if a.get("critical") else "pause-new-work")
        if a.get("critical") and g.get("pauses_critical") and over:
            r.find("guard-stops-critical-work", f"{a['name']} is critical and over its limit. The guard would pause it with nobody asked.")
        out.append({"agent": a["name"], "limit": a["daily_limit"], "today": a["spend_today"], "critical": "yes" if a.get("critical") else "no", "guard does": act})
    r.data.update(candidates=len(rows), first=best[:1])
    return r, "Portfolio Ranking and the Spend Guard", [("Ranking", md_table(rows, ["candidate", "hours released", "weeks", "reuse", "score"])), ("Spend guard today", md_table(out, ["agent", "limit", "today", "critical", "guard does"]))], None


# ---------- Capstone ----------
def capstone(cfg, lab):
    """Lab C.1: read the whole file on one agent, and decide."""
    r = new("C.1", "Capstone: The Whole File")
    today = cfg.get("today") or 0
    rows, facts = [], {}
    for e in _aslist(cfg.get("evidence")):
        state = "good"
        if not e.get("done"):
            state = "missing"
            r.find("evidence-missing", f"{e['from']}: {e['what']} has not been done.")
        elif not _is_person(e.get("owner")):
            state = "no owner"
            r.find("evidence-without-an-owner", f"{e['from']}: {e['what']} has no named owner.")
        elif e.get("good_until") is not None and e["good_until"] < today:
            state = "expired"
            r.find("evidence-expired", f"{e['from']}: {e['what']} ran out on day {e['good_until']}. Today is day {today}.")
        for k, v in (e.get("says") or {}).items():
            facts.setdefault(k, {}).setdefault(str(v), []).append(e["from"])
        rows.append({"from": e["from"], "what": e["what"], "owner": e.get("owner") or "-", "state": state})
    for k, vs in facts.items():
        if len(vs) > 1:
            r.find("documents-disagree", f"{k.replace('_', ' ')}: " + "; ".join(f"{', '.join(w)} says {v}" for v, w in vs.items()) + ".")
    dec = cfg.get("decision") or {}
    want = "go" if r.passed else "hold"
    if dec.get("call") != want:
        r.find("decision-does-not-follow", f"The file says {want}. The decision recorded is {dec.get('call')}.")
    if not dec.get("first_thing_to_watch"):
        r.find("nothing-to-watch", "Say what you will look at first on the day after.")
    r.data.update(items=len(rows), good=sum(x["state"] == "good" for x in rows))
    return r, "Capstone: The Whole File", [("Evidence", md_table(rows, ["from", "what", "owner", "state"])), ("Decision", f"{dec.get('call')}. First thing to watch: {dec.get('first_thing_to_watch')}.")], None


REGISTRY = {"13.1": accountable_decision, "14.1": clinical_authority, "15.1": decision_record, "16.1": physical_and_promise, "17.1": operating_model, "18.1": portfolio, "C.1": capstone}
