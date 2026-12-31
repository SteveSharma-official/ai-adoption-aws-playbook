# AI Adoption Playbook: AWS Enterprise AI Labs

Hands-on labs for *The AWS Enterprise AI Playbook* (Book 6 of the AI Adoption Playbooks series) by Steve Sharma.

The labs use fictional organisations (Corrindale Freight, Tallowfield Bank, Eastmarsh Health Service and a state housing agency) and synthetic data. No lab in this release needs an AWS account. Every lab ends in an evidence pack you could hand to a reviewer.

> **Release: all chapters (0 to 18) and the capstone.** Every lab in the book is in this repository.
>
> **Labs 13.1 to 16.1 are teaching aids, not legal, clinical or safety advice.** Their rules are a simplified reading of requirements checked in December 2026. A PASS does not show that a real system complies with anything.

## Quick start
```
python -m pip install -r requirements.txt
python shared/scripts/start-lab.py 0.1
cd workspace/lab-0.1
python run.py
```
You need Python 3.11 or later. Every lab README lists its own commands. To check all 20 labs at once, go back to the repository root and run:
```
python -m pytest -q
```

## Labs
| Lab | Title | Level | Effort | Local sequence (2026-12-31) |
|---|---|---|---|---|
| 0.1 | [Starting Assessment](chapter-00/lab-01-starting-assessment/) | 1 (Explore) | 60 to 90 minutes | Passed |
| 1.1 | [Platform Fit](chapter-01/lab-01-platform-fit/) | 1 (Explore) | 60 minutes | Passed |
| 2.1 | [Enterprise AI Portfolio Map](chapter-02/lab-01-portfolio-map/) | 3 (Integrate) | 60 minutes | Passed |
| 3.1 | [Value Baseline and Agent Cost Model](chapter-03/lab-01-value-baseline-and-agent-cost-model/) | 5 (Evaluate) | 60 to 90 minutes | Passed |
| 4.1 | [AWS Decision Ladder](chapter-04/lab-01-decision-ladder/) | 2 (Build) | 45 to 60 minutes | Passed |
| 5.1 | [Reference Architecture and First Loop](chapter-05/lab-01-reference-architecture-and-first-loop/) | 2 (Build) | 60 to 90 minutes | Passed |
| 6.1 | [Data Exposure and Permission-Aware Retrieval](chapter-06/lab-01-data-exposure-and-permission-aware-retrieval/) | 4 (Secure) | 60 to 90 minutes | Passed |
| 7.1 | [Agent Authority and the Approval Gate](chapter-07/lab-01-agent-authority-and-approval-gate/) | 4 (Secure) | 90 minutes | Passed |
| 8.1 | [Controls Before Connections](chapter-08/lab-01-controls-before-connections/) | 4 (Secure) | 90 minutes | Passed |
| 9.1 | [Process Discovery](chapter-09/lab-01-process-discovery/) | 1 (Explore) | 60 minutes | Passed |
| 10.1 | [Triage Agent and the Three Exits](chapter-10/lab-01-triage-agent-and-the-three-exits/) | 3 (Integrate) | 90 minutes | Passed |
| 11.1 | [The 90-Day Pilot](chapter-11/lab-01-the-90-day-pilot/) | 5 (Evaluate) | 60 to 90 minutes | Passed |
| 12.1 | [Evaluation, Shutdown and the Production Gate](chapter-12/lab-01-evaluation-shutdown-and-production-gate/) | 5 (Evaluate) | 90 minutes | Passed |
| 13.1 | [Accountable Decisions in Financial Services](chapter-13/lab-01-accountable-decisions-in-financial-services/) | 6 (Govern) | 60 to 90 minutes | Passed |
| 14.1 | [Clinical Authority and the Discharge Draft](chapter-14/lab-01-clinical-authority-and-the-discharge-draft/) | 4 (Secure) | 60 to 90 minutes | Passed |
| 15.1 | [Decision Record for a Public Service](chapter-15/lab-01-decision-record-for-a-public-service/) | 6 (Govern) | 60 to 90 minutes | Passed |
| 16.1 | [Plant Floor and Customer Promises](chapter-16/lab-01-plant-floor-and-customer-promises/) | 4 (Secure) | 60 to 90 minutes | Passed |
| 17.1 | [Operating Model and the 2 a.m. Runbook](chapter-17/lab-01-operating-model-and-the-2am-runbook/) | 6 (Govern) | 60 to 90 minutes | Passed |
| 18.1 | [Portfolio Ranking and the Spend Guard](chapter-18/lab-01-portfolio-ranking-and-the-spend-guard/) | 6 (Govern) | 60 to 90 minutes | Passed |
| C.1 | [The Whole File](capstone/lab-01-the-whole-file/) | 6 (Govern) | 60 to 90 minutes | Passed |

## How a lab works
Every lab follows the same proof sequence: run the starter, build the fix, **break it safely**, observe the failure, remediate and **prove the fix**. Inputs live in `config.yaml`. Overlays add numbered patch files that merge in order, so each change can be read and reviewed.

## Repository map
| Path | Purpose |
|---|---|
| `chapter-NN/lab-NN-slug/` | One folder per lab: README, starter, solution and lab-changes |
| `capstone/lab-01-the-whole-file/` | The last lab: one evidence file, from start to decision |
| `shared/playbook/` | The engine: checks, evidence and the runner |
| `shared/platform-status.yaml` | Dated status of the AWS services the book names |
| `shared/scripts/start-lab.py` | Creates a workspace and applies overlays |
| `tests/` | Runs every proof sequence and checks that each break fails for its named rule |
| `templates/` | The book's appendices as files you can copy |
| `docs/` | Validation status, terminology and troubleshooting |

Part of the AI Adoption Playbooks series: github.com/SteveSharma-official/ai-adoption-playbooks. Independent. Not sponsored or endorsed by Amazon Web Services.
