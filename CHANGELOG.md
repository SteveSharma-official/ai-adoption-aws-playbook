# Changelog

## 1.0.0 (2026-12-31)
- Published. The GitHub Actions workflow passed on its first hosted run.

## 1.0.0-rc2 (2026-12-31)
- Quick start: one command on each line, because Windows PowerShell 5.1 does not accept `&&`.
- Evidence hashes now match on Windows. Line endings were changed after the hash was taken.
- The tests now compare every evidence hash with its file.
- Files are read as UTF-8 on every system.
- `start-lab.py` accepts `c.1` as well as `C.1`.
- GitHub Actions: current versions, each pinned to a commit.
- `.gitattributes` keeps line endings the same on every system.

## 1.0.0-rc1 (2026-12-31)
- `templates/`: 14 appendices from the book as Markdown.
- `platform-status.yaml`: AgentCore quarantine (AWS Agent Registry) added in December 2026.
- `docs/validation-status.md` still lists what has not been tested: AWS itself, Windows and (at that time) the GitHub Actions workflow.

## 0.4.0 (2026-12-31)
- Phase 4: Labs 13.1 (financial services), 14.1 (healthcare), 15.1 (government), 16.1 (plant floor and retail), 17.1 (operating model), 18.1 (portfolio and spend guard) and the capstone, C.1.
- Lab 9.1: two descriptions were cut short by unquoted commas in `config.yaml`. Fixed. The checks and results do not change.

## 0.3.0 (2026-12-31)
- Phase 3: Labs 9.1 (process discovery), 10.1 (triage agent exits), 11.1 (90-day pilot) and 12.1 (evaluation, shutdown and production gate).

## 0.2.0 (2026-12-31)
- Phase 2: Labs 5.1, 6.1, 7.1 and 8.1, with a small offline agent loop (`shared/playbook/agent.py`).
- Lab 4.1: *Build* now covers your own agent code or your own model weights with AWS running the machines. *Host* means you run the machines on EC2 or EKS. New rule `service-not-in-region`.
- `platform-status.yaml`: Regions for Bedrock Custom Model Import, plus SageMaker AI endpoint, Model Monitor and AI Factories entries.

## 0.1.0 (2026-12-31)
- Phase 1: Labs 0.1, 1.1, 2.1, 3.1 and 4.1, shared engine, tests and dated platform status file.
