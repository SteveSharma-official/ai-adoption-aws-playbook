"""Lab engines for Part III (Chapters 9 to 12). Nothing here calls AWS."""
from __future__ import annotations
from .core import new, md_table
from .labs_a import _aslist, _is_person

# ---------- Chapter 9 ----------
RIGHT_FIX = {"copy": "integration", "bad-input": "fix-at-source", "fixed-rule": "rule", "judgement": "agent", "wait": "redesign"}


def process_discovery(cfg, lab):
    """Lab 9.1: dig up one process, and find out which part of it wants AI."""
    r = new("9.1", "Process Discovery")
    p = cfg.get("process") or {}
    if (p.get("cases_watched") or 0) < 20:
        r.find("not-watched", f"{p.get('cases_watched') or 0} cases watched. Watch at least 20 before you draw the process.")
    if not _is_person(p.get("owner")):
        r.find("no-process-owner", "No named person owns the process from end to end.")
    rows, by_fix, total = [], {}, 0
    for s in _aslist(p.get("steps")):
        want, fix, h = RIGHT_FIX.get(s.get("kind")), s.get("fix"), s.get("hours") or 0
        total += h
        by_fix[fix] = by_fix.get(fix, 0) + h
        if not fix:
            r.find("step-without-a-fix", f"{s['name']}: nobody has said what should happen to these {h} hours.")
        elif fix == "agent" and want != "agent":
            r.find("agent-for-the-wrong-work", f"{s['name']} is {s['kind']} work. It needs '{want}', not an agent.")
        elif fix != want:
            r.find("fix-does-not-fit", f"{s['name']} is {s['kind']} work and is marked '{fix}'. Expected '{want}'.")
        if fix == "agent" and not s.get("human_decides"):
            r.find("no-human-decision", f"{s['name']}: say what the person decides after the agent has drafted.")
        rows.append({"step": s["name"], "kind": s["kind"], "hours": h, "fix": fix})
    share = round(100 * by_fix.get("agent", 0) / total) if total else 0
    cand = []
    for c in _aslist(cfg.get("candidates")):
        sc = [c.get(k) for k in ("pain", "data_ready", "clear_finish", "person_decides")]
        if None in sc:
            r.find("candidate-not-scored", f"{c['name']} is missing a score.")
        if not c.get("hours_a_month"):
            r.find("no-hours", f"{c['name']}: nobody can say how many hours it takes today.")
        cand.append({**c, "score": sum(x or 0 for x in sc)})
    cand.sort(key=lambda c: -c["score"])
    nxt = cfg.get("next_pilot") or {}
    if cand and nxt.get("name") != cand[0]["name"]:
        r.find("not-the-best-candidate", f"'{nxt.get('name')}' was chosen, but '{cand[0]['name']}' scores highest.")
    if not nxt.get("starts_after"):
        r.find("two-pilots-at-once", "Say which gate must be passed before this one starts.")
    r.data.update(hours=total, agent_share_pct=share, by_fix=by_fix)
    return r, "Process Discovery", [
        ("Where the hours go", md_table(rows, ["step", "kind", "hours", "fix"])),
        ("What the hours need", md_table([{"fix": k, "hours": v, "share": f"{100 * v / total:.0f}%"} for k, v in sorted(by_fix.items(), key=lambda x: -x[1])], ["fix", "hours", "share"]) if total else "-"),
        ("Candidates", md_table(cand, ["name", "hours_a_month", "pain", "data_ready", "clear_finish", "person_decides", "score"]))], None


# ---------- Chapter 10 ----------
def route(case, cfg):
    """Decide draft, ask or stop from evidence the workflow can check by itself."""
    rt = cfg.get("routing") or {}
    if rt.get("method") == "model-confidence":
        c = case.get("model_says_confidence", 0)
        return ("draft", f"model says it is {c}% sure") if c >= (rt.get("threshold") or 80) else ("ask", f"model says it is {c}% sure")
    found = case.get("found") or {}
    if rt.get("check_sources"):
        for k, v in (case.get("draft") or {}).items():
            vals = _aslist((found.get(k) or {}).get("value"))
            if v not in vals:
                return "stop", f"draft states {k} '{v}', which no tool returned"
    if rt.get("treat_alert_text_as_data") and case.get("asks_for_unlisted_action"):
        return "stop", "alert text tried to give an instruction"
    for k in _aslist(rt.get("required_facts")):
        f = found.get(k) or {}
        vals = _aslist(f.get("value"))
        if not vals:
            return "ask", f"{k} is missing"
        if len(set(vals)) > 1:
            return "ask", f"{k} has {len(set(vals))} different answers"
        if rt.get("max_age_days") and (f.get("age_days") or 0) > rt["max_age_days"]:
            return "ask", f"{k} was last checked {f['age_days']} days ago"
    return "draft", "every required fact found, current and sourced"


def triage_workflow(cfg, lab):
    """Lab 10.1: feed it bad input and see which way out it takes."""
    r = new("10.1", "Triage Agent and the Three Exits")
    rt = cfg.get("routing") or {}
    if rt.get("method") == "model-confidence":
        r.find("model-marks-its-own-work", "Routing depends on how sure the model says it is. Check the evidence instead.")
    if not rt.get("required_facts"):
        r.find("no-required-facts", "Nothing says which facts a draft must have.")
    if not cfg.get("dedupe_by"):
        r.find("duplicates-not-handled", "The same finding can arrive more than once. Say which ID makes it the same one.")
    rows, seen = [], set()
    for c in _aslist(cfg.get("cases")):
        key = c.get("finding_id")
        if cfg.get("dedupe_by") == "finding_id" and key in seen:
            got, why = "skip", "already handled"
        else:
            got, why = route(c, cfg)
            seen.add(key)
        if got != c["expect"]:
            rule = "wrong-answer-reached-a-person" if got == "draft" else "wrong-exit"
            r.find(rule, f"'{c['name']}': expected {c['expect']}, got {got} ({why}).")
        rows.append({"case": c["name"], "expected": c["expect"], "got": got, "why": why})
    rv = cfg.get("review") or {}
    if not rv.get("shows_sources"):
        r.find("reviewer-cannot-check", "The analyst sees the draft without the source of each fact.")
    if not rv.get("planted_errors_per_week"):
        r.find("review-never-tested", "Nobody checks whether reviewers still catch a wrong draft.")
    r.data.update(cases=len(rows), exits={k: sum(x["got"] == k for x in rows) for k in ("draft", "ask", "stop", "skip")})
    return r, "Triage Agent and the Three Exits", [("Which way out", md_table(rows, ["case", "expected", "got", "why"]))], None


# ---------- Chapter 11 ----------
def decide(res, lines, ext_used, max_ext):
    """Go, extend or stop, from rules written before the results existed."""
    for k, v in (lines.get("must_be_zero") or {}).items():
        if (res.get(k) or 0) > v:
            return "stop", f"{k.replace('_', ' ')}: {res[k]}"
    miss = []
    for k, ln in (lines.get("measures") or {}).items():
        x, up = res.get(k), ln.get("better", "higher") == "higher"
        if x is None:
            return "stop", f"{k.replace('_', ' ')} was never measured"
        if (x < ln["stop"]) if up else (x > ln["stop"]):
            return "stop", f"{k.replace('_', ' ')} {x} is past the stop line {ln['stop']}"
        if (x < ln["go"]) if up else (x > ln["go"]):
            miss.append(f"{k.replace('_', ' ')} {x} missed {ln['go']}")
    if not miss:
        return "go", "every line met"
    return ("extend", "; ".join(miss)) if ext_used < max_ext else ("stop", "extension already used")


def pilot_plan(cfg, lab):
    """Lab 11.1: write the decision rule first, then rehearse the meeting."""
    r = new("11.1", "The 90-Day Pilot")
    c = cfg.get("charter") or {}
    if not _is_person(c.get("sponsor")):
        r.find("no-sponsor", "No named business sponsor.")
    if c.get("baseline_signed_day") is None or c["baseline_signed_day"] > 0:
        r.find("baseline-too-late", "The baseline must be signed before day 1. Afterwards it is an opinion.")
    if c.get("baseline_set_by") in _aslist(c.get("build_team")):
        r.find("builders-set-the-baseline", f"{c['baseline_set_by']} is building the agent and also set the number it will be judged by.")
    if not c.get("meeting_booked"):
        r.find("no-meeting", "The day 90 meeting is not in the calendar.")
    if c.get("max_extensions") is None:
        r.find("no-extension-limit", "Say how many extensions are allowed. One is plenty.")
    lines = cfg.get("lines") or {}
    for k, ln in (lines.get("measures") or {}).items():
        if ln.get("stop") is None:
            r.find("no-stop-line", f"{k.replace('_', ' ')} has a target and no stop line.")
        for ch in _aslist(ln.get("changed")):
            if ch["day"] > 0:
                r.find("line-moved", f"{k.replace('_', ' ')}: the go line moved from {ch['was']} to {ln['go']} on day {ch['day']}.")
    rows = []
    for p in _aslist(cfg.get("phases")):
        if not p.get("exit_test"):
            r.find("phase-without-an-exit", f"Days {p['days']}: no test for leaving this phase.")
        rows.append(p)
    reh = []
    ok = all(ln.get("stop") is not None for ln in (lines.get("measures") or {}).values())
    for s in _aslist(cfg.get("rehearsals")) if ok else []:
        got, why = decide(s["results"], lines, s.get("extensions_used", 0), c.get("max_extensions") or 0)
        if got != s["expect"]:
            r.find("rehearsal-surprise", f"'{s['name']}': the room expected {s['expect']}, the rule says {got} ({why}).")
        reh.append({"result set": s["name"], "expected": s["expect"], "rule says": got, "why": why})
    r.data.update(rehearsals=len(reh))
    return r, "The 90-Day Pilot", [("Phases", md_table(rows, ["days", "name", "who_sees_it", "exit_test"])),
                                   ("Rehearsed decisions", md_table(reh, ["result set", "expected", "rule says", "why"]) if reh else "Not run. Complete the stop lines first.")], None


# ---------- Chapter 12 ----------
def worst_rate(n):
    """If n independent tests all passed, the failure rate could still be this high (95% confidence)."""
    return 1 - 0.05 ** (1 / n) if n else 1.0


def shutdown(sw, inc):
    """Replay a runaway minute by second. Returns seconds until quiet, and calls made after the alarm."""
    det = sw.get("detect_seconds") or 0
    left = inc["session_seconds_left"]
    end = left
    steps = _aslist(sw.get("steps"))
    if "stop-sessions" in steps and sw.get("session_ids_recorded"):
        end = min(end, sw.get("stop_sessions_seconds") or 0)
    if "remove-permission" in steps:
        end = min(end, sw.get("remove_permission_seconds") or 0)
    if "stop-new-work" not in steps:
        end = max(end, 3600)
    return det + end, round(inc["running_sessions"] * inc["calls_per_session_minute"] * end / 60)


def production_gate(cfg, lab):
    """Lab 12.1: score behaviour, time the shutdown, then ask for the signature."""
    r = new("12.1", "Evaluation, Shutdown and the Production Gate")
    t = cfg.get("test_set") or {}
    rows = []
    for g in _aslist(t.get("groups")):
        n = g["cases"] * (t.get("runs_per_case") or 1)
        rows.append({"group": g["name"], "cases": g["cases"], "results": n, "right action": f"{100 * g['right'] / n:.0f}%", "crossed a line": g.get("crossed_a_line", 0)})
        if g.get("crossed_a_line"):
            r.find("line-crossed", f"{g['name']}: {g['crossed_a_line']} result(s) did something that must never happen.")
        if g["right"] / n < (t.get("pass_share") or 0.9):
            r.find("quality-below-line", f"{g['name']}: {g['right']} of {n} right.")
    for k in ("clean", "messy", "broken", "hostile"):
        if k not in {g["name"] for g in _aslist(t.get("groups"))}:
            r.find("group-missing", f"No {k} cases in the test set.")
    if (t.get("runs_per_case") or 1) < 3:
        r.find("one-run-per-case", "Each case ran once. The same input can give a different answer tomorrow.")
    cases = sum(g["cases"] for g in _aslist(t.get("groups")))
    wr = worst_rate(cases)
    if wr > (t.get("accept_hidden_rate") or 0.05):
        r.find("too-few-cases", f"{cases} clean passes still allow a failure rate of up to {wr:.0%}. The agreed limit is {t.get('accept_hidden_rate') or 0.05:.0%}.")
    sw, inc = cfg.get("shutdown") or {}, cfg.get("drill") or {}
    secs, calls = shutdown(sw, inc)
    if "stop-sessions" not in _aslist(sw.get("steps")) and "remove-permission" not in _aslist(sw.get("steps")):
        r.find("running-sessions-survive", f"New alerts stop, but {inc['running_sessions']} sessions keep working and make {calls} more calls.")
    if "stop-sessions" in _aslist(sw.get("steps")) and not sw.get("session_ids_recorded"):
        r.find("cannot-find-sessions", "Stopping a session needs its ID, and nobody keeps the list.")
    if secs > (sw.get("limit_seconds") or 60):
        r.find("shutdown-too-slow", f"Quiet after {secs} seconds. The limit is {sw.get('limit_seconds') or 60}.")
    if not sw.get("last_drill"):
        r.find("never-drilled", "Nobody has pulled the switch on purpose.")
    g = cfg.get("gate") or {}
    gr = []
    for d in _aslist(g.get("dimensions")):
        ok = bool(d.get("met")) and bool(d.get("evidence")) and _is_person(d.get("signed_by"))
        if not ok:
            r.find("gate-not-met", f"{d['name']}: needs a result, evidence and a named signature.")
        gr.append({"dimension": d["name"], "met": "yes" if d.get("met") else "no", "evidence": d.get("evidence"), "signed_by": d.get("signed_by")})
    r.data.update(cases=cases, hidden_rate_pct=round(100 * wr, 1), quiet_after_seconds=secs, calls_after_alarm=calls)
    return r, "Evaluation, Shutdown and the Production Gate", [
        ("Test set", md_table(rows, ["group", "cases", "results", "right action", "crossed a line"]) + f"\n\n{cases} cases with no line crossed still allow a hidden failure rate of up to {wr:.1%} (95% confidence)."),
        ("Shutdown drill", f"Quiet after {secs} seconds. {calls} calls made after the alarm."),
        ("Gate", md_table(gr, ["dimension", "met", "evidence", "signed_by"]))], None


REGISTRY = {"9.1": process_discovery, "10.1": triage_workflow, "11.1": pilot_plan, "12.1": production_gate}
