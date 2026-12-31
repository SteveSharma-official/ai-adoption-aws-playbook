# Lab 18.1 Portfolio Ranking and the Spend Guard

**Book:** Chapter 18, section "18.7 The Chapter Lab"  
**Difficulty:** Level 6 (Govern)  
**Effort:** 60 to 90 minutes  
**Execution path:** Local (synthetic data, no AWS account)  
**Data:** synthetic only (every organisation and person is fictional)

## What You Will Build
A ranked list of the next agents, a check on what the platform already provides, and a spend guard that follows a rule.

## Why This Matters
The second agent should cost less than the first. If it does not, you have a collection and not a platform.

## Enterprise Scenario
The Corrindale board would like forty agents. R. Tennant would like two good ones, and a platform that makes the third one cheap.

## Learning Objectives
- Rank by hours released, effort and reuse
- Find what every team is about to build again
- Guard spending without stopping something critical

## Prerequisites
- Python 3.11 or later and `python -m pip install -r requirements.txt` from the repository root
- The book section above read first: the lab tests the decision, not the reading

## Architecture
```
config.yaml + patch-*.yaml  -->  run.py  -->  shared/playbook engine  -->  evidence/
```
Overlays add numbered patch files that merge in order, so every change can be read and reviewed. Nothing calls AWS.

## Repository Structure
```
chapter-18/lab-01-portfolio-ranking-and-the-spend-guard/
  README.md   lab.json
  starter/      config.yaml, run.py
  solution/     patch-10-solution.yaml, REMOVE.txt
  lab-changes/  patch-20-break.yaml
```

## Steps

### Step 1. Environment Setup
```
python shared/scripts/start-lab.py 18.1
cd workspace/lab-18.1
```

### Step 2. Configure
Read `config.yaml`, then run the starter.
```
python run.py
```
Expected: `FAIL`. The findings are your work list.

### Step 3. Build
Add the two missing platform parts, remove the candidate with no hours, choose by the ranking, and cut the guard down to a rule with two actions. Then compare with the reference:
```
python ../../shared/scripts/start-lab.py 18.1 --apply solution
```

### Step 4. Test
```
python run.py
```
Expected: `PASS`. Open `evidence/report.md`.

### Step 5. Secure
The guard needs permission to page and to pause. If it can do more, somebody will find out how.

### Step 6. Break It Safely
To save time, the new agent reuses the triage agent's role. The bill arrives as one number.
```
python ../../shared/scripts/start-lab.py 18.1 --apply lab-changes
```

### Step 7. Observe
```
python run.py
```
Expected: `FAIL` with a blocking finding `cost-without-a-name`.

### Step 8. Remediate
```
python ../../shared/scripts/start-lab.py 18.1 --apply solution
```

### Step 9. Validate
```
python run.py
```
Expected: `PASS`. Prove the whole sequence from the repository root:
```
python -m pytest -q "tests/test_lab_sequences.py::test_lab_sequence[18.1]"
```

## Expected Results
| Stage | Status |
|---|---|
| Starter | FAIL |
| Solution | PASS |
| Break it safely | FAIL (cost-without-a-name) |
| Remediated | PASS |

## Evidence
The ranking and the guard table. The manifest lists a SHA-256 hash for each file.

## Common Problems
- The biggest candidate is not always first. Effort and reuse count as well.

## Security Considerations
Do not publish real spending figures by team.

## Enterprise Application
Show the ranking to the owners of the ideas that lost. They will tell you what you got wrong.

## Production Considerations
The scoring is deliberately simple. Use it to start the conversation.

## Cleanup
Delete `workspace/lab-18.1`. No cloud resources are created.

## Further Challenge
Halve the weeks for the biggest candidate and see whether the order changes.

---
Validation status: LOCALLY VALIDATED (pytest, 2026-12-31)
