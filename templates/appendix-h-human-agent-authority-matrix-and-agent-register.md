# Appendix H: Human-Agent Authority Matrix and Agent Register

From Chapter 7 and Lab 7.1. One row for each action. If the last column is empty for every tool, somebody has not asked.

| Action | Impact | Can it be undone? | Level |
|---|---|---|---|
| Look up an asset | Low | Yes | Act |
| Draft a ticket | Low | Yes | Act |
| Restart a server | High | Yes | Approve |
| Isolate a server | High | Yes | Approve |
| Resize the database | High | Not quickly | Approve |
| Change an IAM role | Severe | No | Never |
| Yours |  |  |  |

| Register field | Corrindale example |
|---|---|
| Agent and purpose | Alert triage. Drafts, and never decides |
| Role and account | agent-secops-alert-triage, in its own account |
| Business owner and deputy | Dale Pruett; Moira |
| Keeper and deputy | Tomas Lindqvist; Marcus Oyelaran |
| Model and version, notice period | As approved; the shortest notice is 45 days |
| Last stopped on purpose | Date, and seconds |
| Gate expires | Six months after it was signed |
