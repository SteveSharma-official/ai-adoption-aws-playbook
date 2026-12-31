# Lab 3.1 Value Baseline and Agent Cost Model

**Book:** Chapter 3, section "3.7 The Chapter Lab"  
**Difficulty:** Level 5 (Evaluate)  
**Effort:** 60 to 90 minutes  
**Execution path:** Local (synthetic data, no AWS account)  
**Data:** synthetic only (every organisation and person is fictional)

## What You Will Build
A cost and value model for one agent: a measured baseline, a full running cost, the cost per accepted task and the cost of a bad night.

## Why This Matters
Token price is the number everyone asks for and usually the smallest line. The costs that hurt are the people who run the agent and the loop nobody stopped.

## Enterprise Scenario
Corrindale expects 1,500 security alerts a month. The team has timed two and quoted a token price. The CFO wants a number she can defend.

## Learning Objectives
- Measure the baseline before estimating the benefit
- Count the time lost on rejected drafts
- See why input tokens rise with the square of the steps, and cap the steps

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
chapter-03/lab-01-value-baseline-and-agent-cost-model/
  README.md   lab.json
  starter/      config.yaml, run.py
  solution/     patch-10-solution.yaml, REMOVE.txt
  lab-changes/  patch-20-break.yaml
```

## Steps

### Step 1. Environment Setup
```
python shared/scripts/start-lab.py 3.1
cd workspace/lab-3.1
```

### Step 2. Configure
Read `config.yaml`, then run the starter.
```
python run.py
```
Expected: `FAIL`. The findings are your work list.

### Step 3. Build
Time 40 alerts, name the sponsor and system of record, label the accepted share as an assumption, and set a step cap. Then compare with the reference:
```
python ../../shared/scripts/start-lab.py 3.1 --apply solution
```

### Step 4. Test
```
python run.py
```
Expected: `PASS`. Open `evidence/report.md`.

### Step 5. Secure
Rates in `config.yaml` are illustrative and not AWS prices. Replace them with your own before you show anyone the result.

### Step 6. Break It Safely
The step cap is removed because "some alerts need more thinking".
```
python ../../shared/scripts/start-lab.py 3.1 --apply lab-changes
```

### Step 7. Observe
```
python run.py
```
Expected: `FAIL` with a blocking finding `no-step-cap`.

### Step 8. Remediate
```
python ../../shared/scripts/start-lab.py 3.1 --apply solution
```

### Step 9. Validate
```
python run.py
```
Expected: `PASS`. Prove the whole sequence from the repository root:
```
python -m pytest -q "tests/test_lab_sequences.py::test_lab_sequence[3.1]"
```

## Expected Results
| Stage | Status |
|---|---|
| Starter | FAIL |
| Solution | PASS |
| Break it safely | FAIL (no-step-cap) |
| Remediated | PASS |

## Evidence
The model table in `report.md`. Attach it to the pilot charter in Chapter 11. The manifest lists a SHA-256 hash for each file.

## Common Problems
- If value collapses when you change one input, that input is what the pilot must measure.

## Security Considerations
Time samples can identify a person. Record the task, not the analyst.

## Enterprise Application
Run the same model for every candidate and rank by net value, not by excitement.

## Production Considerations
AWS billing data arrives hours late. A step cap, a rate limit and a token alarm act in seconds or minutes; a budget does not.

## Cleanup
Delete `workspace/lab-3.1`. No cloud resources are created.

## Further Challenge
Find the accepted share at which the value ratio falls below 3. That is your stop line.

---
Validation status: LOCALLY VALIDATED (pytest, 2026-12-31)
