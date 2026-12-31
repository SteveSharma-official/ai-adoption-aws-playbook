"""Lab engines for Orientation and Part I (Chapters 0 to 4).

Every function takes the merged lab config and the lab folder, and returns
(Result, title, report sections, extra evidence files or None). Nothing here calls AWS.
"""
from __future__ import annotations
import json, re
from .core import new, md_table
from .common import REPO_ROOT, load

TEAM_WORDS = ("team", "department", "group", "committee", "engineering", "security", "operations", "everyone")
WRITE = re.compile(r":(\*|Put|Create|Delete|Update|Write|Modify|Terminate|Reboot|Start|Stop|Attach|Detach|Pass|Set)", re.I)
BROAD_MANAGED = {"AdministratorAccess", "PowerUserAccess", "ReadOnlyAccess", "AmazonS3FullAccess", "AmazonS3ReadOnlyAccess"}


def _is_person(name):
    n = (name or "").strip().lower()
    return bool(n) and not n.startswith("the ") and not any(n == w or n.endswith(" " + w) for w in TEAM_WORDS)


def _aslist(v):
    return v if isinstance(v, list) else [v] if v else []


# ---------- Chapter 0 ----------
def starting_assessment(cfg, lab):
    """Lab 0.1: one workload, one account, one role, one owner."""
    r = new("0.1", "Starting Assessment")
    w, p, role = cfg.get("workload") or {}, cfg.get("placement") or {}, cfg.get("role") or {}
    if not _is_person(w.get("owner")):
        r.find("owner-is-not-a-person", f"Owner is '{w.get('owner')}'. Name one person who answers for this agent.")
    if not p.get("account"):
        r.find("no-account-boundary", "No AWS account named. An agent without an account boundary has the whole estate as its boundary.")
    elif p.get("environment") == "production":
        r.find("first-build-in-production", f"The first build is placed in production account '{p['account']}'. Start in a sandbox account.")
    if role.get("created_for") != w.get("name"):
        r.find("inherited-role", f"Role '{role.get('name')}' was created for '{role.get('created_for')}', not for this agent.")
    for m in _aslist(role.get("managed_policies")):
        if m in BROAD_MANAGED:
            r.find("broad-managed-policy", f"Managed policy {m} grants access far beyond this workload.")
    for s in _aslist(role.get("statements")):
        for a in _aslist(s.get("actions")):
            if a == "*" or a.endswith(":*"):
                r.find("wildcard-action", f"Statement '{s.get('sid')}' allows {a}.")
            elif WRITE.search(a):
                r.find("write-on-day-one", f"Statement '{s.get('sid')}' allows {a}. The first build only reads.")
        if "*" in _aslist(s.get("resources")) and not s.get("reason_for_star"):
            r.find("wildcard-resource", f"Statement '{s.get('sid')}' applies to every resource and gives no reason.")
    if not role.get("permissions_boundary"):
        r.find("no-permissions-boundary", "No permissions boundary. A later policy change could widen this role without review.")
    if not (cfg.get("limits") or {}).get("max_steps"):
        r.find("no-step-cap", "No limit on agent steps. A loop would only stop when somebody notices.")
    if not cfg.get("log_destination"):
        r.find("no-log-destination", "No log destination outside the agent's own account.")
    risks = _aslist(cfg.get("risks"))
    if len(risks) < 3:
        r.find("thin-risk-assessment", f"{len(risks)} risks mapped. Map at least three to a named control.")
    policy = {"Version": "2012-10-17", "Statement": [
        {"Sid": s["sid"], "Effect": "Allow", "Action": s["actions"], "Resource": s["resources"]} for s in _aslist(role.get("statements"))]}
    r.data.update(workload=w.get("name"), account=p.get("account"), role=role.get("name"), statements=len(policy["Statement"]))
    rows = [{"item": k, "value": v} for k, v in [("workload", w.get("name")), ("owner", w.get("owner")), ("service", p.get("service")),
            ("account", p.get("account")), ("environment", p.get("environment")), ("region", p.get("region")), ("role", role.get("name")),
            ("permissions boundary", role.get("permissions_boundary")), ("step cap", (cfg.get("limits") or {}).get("max_steps"))]]
    return r, "Starting Assessment", [("Placement and identity", md_table(rows, ["item", "value"])),
            ("Risks", md_table(risks, ["asi", "risk", "control"]))], {"agent-role-policy.json": json.dumps(policy, indent=2)}


# ---------- Chapter 1 ----------
GRAVITY = ["volume", "freshness", "restriction", "action"]


def platform_fit(cfg, lab):
    """Lab 1.1: score data gravity, then decide the role AWS plays."""
    r = new("1.1", "Platform Fit")
    rows, high = [], 0
    ws = _aslist(cfg.get("workloads"))
    for w in ws:
        s = w.get("gravity") or {}
        miss = [g for g in GRAVITY if s.get(g) is None]
        if miss:
            r.find("gravity-not-scored", f"{w['name']}: {', '.join(miss)} not scored.")
            continue
        if any(not 0 <= s[g] <= 3 for g in GRAVITY):
            r.find("score-out-of-range", f"{w['name']}: scores run from 0 to 3.")
        t = sum(s[g] for g in GRAVITY)
        band = "strong" if t >= 8 else "mixed" if t >= 5 else "weak"
        high += band == "strong"
        rows.append({"workload": w["name"], **{g: s[g] for g in GRAVITY}, "total": t, "pull": band})
        if s["restriction"] == 3 and w.get("inference_scope") not in ("in-region", "geographic-au"):
            r.find("inference-leaves-the-boundary", f"{w['name']} must stay in Australia but its inference scope is '{w.get('inference_scope')}'.")
    share = high / len(ws) if ws else 0
    suggested = "strategic standard" if share >= .6 else "one of several" if share >= .2 else "restricted"
    d = cfg.get("decision") or {}
    if not d.get("role"):
        r.find("no-decision", "No role recorded for AWS.")
    elif d["role"] != suggested and not d.get("reason_for_override"):
        r.find("decision-contradicts-evidence", f"Scores suggest '{suggested}', the decision says '{d['role']}', and no reason is recorded.")
    for who in ("cio", "ciso", "cfo"):
        if not (d.get("signed_by") or {}).get(who):
            r.find("missing-signature", f"The {who.upper()} has not signed.")
    if not d.get("review_date"):
        r.find("no-review-date", "No review date. Platforms change faster than strategy papers.")
    r.data.update(strong_pull=high, workloads=len(ws), share=round(share, 2), suggested_role=suggested, decision=d.get("role"))
    return r, "Platform Fit", [("Data gravity scores", md_table(rows, ["workload", *GRAVITY, "total", "pull"])),
            ("Decision", f"{high} of {len(ws)} workloads have a strong pull ({share:.0%}). Suggested role: **{suggested}**. Recorded role: **{d.get('role')}**.")], None


# ---------- Chapter 2 ----------
def portfolio_map(cfg, lab):
    """Lab 2.1: route each workload by where it acts, then where its data lives."""
    r = new("2.1", "Enterprise AI Portfolio Map")
    rows, caps = [], {}
    for w in _aslist(cfg.get("workloads")):
        n, data = w["name"], _aslist(w.get("data_in"))
        route = w.get("acts_in") or (data[0] if len(data) == 1 else w.get("user_works_in"))
        if not _is_person(w.get("owner")):
            r.find("no-owner", f"{n}: owner is '{w.get('owner')}'. Name a person.")
        if w.get("placed_on") != route and not w.get("reason"):
            r.find("placement-without-reason", f"{n} is placed on {w.get('placed_on')}; the routing rule says {route}, and no reason is given.")
        others = [d for d in data if d != w.get("placed_on")]
        path = w.get("path") or {}
        if others:
            if path.get("type") not in ("call", "event", "copy"):
                r.find("crossing-without-a-path", f"{n} needs data from {', '.join(others)} but no path is chosen (call, event or copy).")
            elif path["type"] == "copy" and not (path.get("copy_owner") and path.get("delete_after_days")):
                r.find("copy-without-an-owner", f"{n} copies data from {', '.join(others)} with no owner or no deletion date.")
        caps.setdefault(w.get("capability"), []).append(w)
        rows.append({"workload": n, "acts_in": w.get("acts_in") or "none", "data_in": ", ".join(data), "route": route, "placed_on": w.get("placed_on"),
                     "crossing": path.get("type") if others else "none"})
    for c, ws in caps.items():
        live = [w for w in ws if w.get("status") != "retire"]
        if len(live) > 1:
            r.find("duplicate-capability", f"'{c}' is funded {len(live)} times: {', '.join(w['name'] for w in live)}.")
    on = [x for x in rows if x["placed_on"] == "aws"]
    r.data.update(workloads=len(rows), on_aws=len(on), crossings=sum(x["crossing"] != "none" for x in rows))
    return r, "Enterprise AI Portfolio Map", [("Map", md_table(rows, ["workload", "acts_in", "data_in", "route", "placed_on", "crossing"]))], None


# ---------- Chapter 3 ----------
def loop_tokens(steps, first_input, growth, output):
    """An agent re-sends its growing history on every step, so input tokens rise with the square of the steps."""
    return sum(first_input + growth * k for k in range(steps)), steps * output


def value_baseline(cfg, lab):
    """Lab 3.1: value per accepted task against the full running cost, plus the cost of a stuck agent."""
    r = new("3.1", "Value Baseline and Agent Cost Model")
    b, a, c, q = (cfg.get(k) or {} for k in ("baseline", "agent", "costs", "quality"))
    for k in ("system_of_record", "measured_by", "sponsor"):
        if not b.get(k):
            r.find("baseline-not-owned", f"Baseline field '{k}' is empty.")
    if (b.get("sample_size") or 0) < 30:
        r.find("baseline-too-thin", f"{b.get('sample_size') or 0} timed tasks. Time at least 30 before you claim a baseline.")
    vol, rate = b.get("tasks_per_month", 0), b.get("loaded_rate_per_hour", 0) / 60
    price = lambda i, o: i / 1e6 * c.get("input_per_million", 0) + o / 1e6 * c.get("output_per_million", 0)
    n = a.get("typical_steps", 1)
    ti, to = loop_tokens(n, a.get("first_step_input", 0), a.get("input_growth_per_step", 0), a.get("output_per_step", 0))
    per = price(ti, to)
    tokens = per * vol
    run = tokens + c.get("platform_per_month", 0) + c.get("support_hours_per_month", 0) * c.get("support_rate_per_hour", 0)
    acc = q.get("accepted_share", 0)
    good = vol * acc
    gross = good * (b.get("minutes_today", 0) - q.get("minutes_with_accepted_draft", 0)) * rate
    drag = vol * (1 - acc) * q.get("minutes_lost_on_rejected_draft", 0) * rate
    net = gross - drag - run
    ratio = (gross - drag) / run if run else 0
    need = cfg.get("required_ratio", 3)
    if ratio < need:
        r.find("value-below-threshold", f"Value is {ratio:.1f} times running cost. The gate asks for {need}.")
    if q.get("accepted_share_source") != "measured" and not q.get("accepted_share_is_assumption"):
        r.find("assumption-shown-as-fact", "The accepted share is neither measured nor labelled as an assumption.")
    if cfg.get("benefit_treatment") == "cash-saving" and not cfg.get("finance_agreed_cash"):
        r.find("capacity-claimed-as-cash", "Released hours are claimed as cash and finance has not agreed.")
    cap, limit = a.get("max_steps"), cfg.get("max_cost_of_a_bad_night", 0)
    stuck, hours = a.get("stuck_steps_without_cap", 50), cfg.get("tasks_in_a_bad_night", 0)
    si, so = loop_tokens(cap or stuck, a.get("first_step_input", 0), a.get("input_growth_per_step", 0), a.get("output_per_step", 0))
    bad = price(si, so) * hours
    if not cap:
        r.find("no-step-cap", f"No step cap. {hours} stuck tasks at {stuck} steps each would cost {bad:,.0f} before the next budget update.")
    if bad > limit:
        r.find("bad-night-exceeds-limit", f"A bad night costs {bad:,.0f}; the agreed limit is {limit:,.0f}.")
    R2 = lambda x: round(x, 2)
    out = [("Tokens per task (input)", f"{ti:,}"), ("Tokens per task (output)", f"{to:,}"), ("Token cost per task", f"{per:.3f}"),
           ("Token cost per month", f"{tokens:,.0f}"), ("Full running cost per month", f"{run:,.0f}"), ("Token share of running cost", f"{tokens / run:.0%}" if run else "n/a"),
           ("Cost per accepted task", f"{run / good:.2f}" if good else "n/a"), ("Gross value per month", f"{gross:,.0f}"), ("Lost on rejected drafts", f"{drag:,.0f}"),
           ("Net value per month", f"{net:,.0f}"), ("Value to running cost", f"{ratio:.1f}"), ("Cost of one stuck task", f"{price(si, so):.2f}"), ("Cost of a bad night", f"{bad:,.0f}")]
    r.data.update(token_cost_per_task=round(per, 4), token_cost_month=R2(tokens), running_cost_month=R2(run), gross_value_month=R2(gross),
                  rejected_drag_month=R2(drag), net_value_month=R2(net), ratio=R2(ratio), bad_night=R2(bad), stuck_task=R2(price(si, so)))
    return r, "Value Baseline and Agent Cost Model", [("Model (currency as entered)", md_table([{"measure": k, "value": v} for k, v in out], ["measure", "value"]))], None


# ---------- Chapter 4 ----------
RUNGS = ["buy", "configure", "integrate", "build", "host"]


def decision_ladder(cfg, lab):
    """Lab 4.1: the lowest rung that meets the need, on a service that is open to you."""
    r = new("4.1", "AWS Decision Ladder")
    status = load(REPO_ROOT / "shared" / "platform-status.yaml")["services"]
    rows = []
    for w in _aslist(cfg.get("workloads")):
        need = w.get("needs") or {}
        low = ("host" if need.get("runs_own_servers") else "build" if need.get("custom_orchestration") or need.get("own_model_weights") else
               "integrate" if need.get("takes_actions") else "configure" if need.get("inside_own_application") else "buy")
        ch, n = w.get("rung"), w["name"]
        if ch not in RUNGS:
            r.find("no-rung", f"{n}: no rung chosen."); continue
        if RUNGS.index(ch) > RUNGS.index(low):
            rej = w.get("rejected") or {}
            for x in RUNGS[RUNGS.index(low):RUNGS.index(ch)]:
                if not rej.get(x):
                    r.find("rung-skipped", f"{n} sits on '{ch}', but '{x}' meets the stated need and was not rejected in writing.")
        elif RUNGS.index(ch) < RUNGS.index(low):
            r.find("rung-too-low", f"{n} sits on '{ch}', but its needs call for '{low}'.")
        for s in _aslist(w.get("services")):
            st = status.get(s)
            if st is None:
                r.find("unknown-service", f"{n}: '{s}' is not in platform-status.yaml. Check it and add it.")
            elif st["status"] == "closed-to-new-customers" and not w.get("account_has_recent_use"):
                r.find("service-closed", f"{n} depends on {s}, which is closed to new customers. Use {st.get('use_instead')}.")
            elif st.get("regions") and w.get("region") and w["region"] not in st["regions"]:
                r.find("service-not-in-region", f"{n} needs {s} in {w['region']}, but it is offered only in {', '.join(st['regions'])}.")
            elif st["status"].startswith("end-of-support"):
                r.find("service-ending", f"{n} depends on {s}: {st['note']}.")
        for who in ("architect", "security"):
            if not (w.get("signed_by") or {}).get(who):
                r.find("missing-signature", f"{n}: {who} has not signed.")
        rows.append({"workload": n, "lowest rung": low, "chosen": ch, "services": ", ".join(_aslist(w.get("services")))})
    r.data.update(placements={x["workload"]: x["chosen"] for x in rows})
    return r, "AWS Decision Ladder", [("Placements", md_table(rows, ["workload", "lowest rung", "chosen", "services"]))], None


REGISTRY = {"0.1": starting_assessment, "1.1": platform_fit, "2.1": portfolio_map, "3.1": value_baseline, "4.1": decision_ladder}
