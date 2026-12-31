# Lab 1.1 Platform Fit

**Book:** Chapter 1, section "1.7 The Chapter Lab"  
**Difficulty:** Level 1 (Explore)  
**Effort:** 60 minutes  
**Execution path:** Local (synthetic data, no AWS account)  
**Data:** synthetic only (every organisation and person is fictional)

## What You Will Build
A scored view of ten workloads and a signed one-page decision on the role AWS plays: strategic standard, one of several, or restricted.

## Why This Matters
The cloud commitment does not decide the AI platform. The pull of each workload does.

## Enterprise Scenario
The Corrindale CFO wants to know what the cloud spend buys in AI. Engineering says "everything belongs on Bedrock". Nobody has scored it.

## Learning Objectives
- Score data gravity on volume, freshness, restriction and action
- Let the evidence suggest a role before anyone argues for one
- Check that a workload bound to Australia does not use a global inference scope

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
chapter-01/lab-01-platform-fit/
  README.md   lab.json
  starter/      config.yaml, run.py
  solution/     patch-10-solution.yaml, REMOVE.txt
  lab-changes/  patch-20-break.yaml
```

## Steps

### Step 1. Environment Setup
```
python shared/scripts/start-lab.py 1.1
cd workspace/lab-1.1
```

### Step 2. Configure
Read `config.yaml`, then run the starter.
```
python run.py
```
Expected: `FAIL`. The findings are your work list.

### Step 3. Build
Score the two unscored workloads, correct the decision so it follows the evidence, and collect the three signatures and a review date. Then compare with the reference:
```
python ../../shared/scripts/start-lab.py 1.1 --apply solution
```

### Step 4. Test
```
python run.py
```
Expected: `PASS`. Open `evidence/report.md`.

### Step 5. Secure
Any workload with a restriction score of 3 must use `in-region` or `geographic-au` inference. Read the scope, not the console Region.

### Step 6. Break It Safely
To save money, someone switches the claims workload to a global inference profile. The console still says Sydney.
```
python ../../shared/scripts/start-lab.py 1.1 --apply lab-changes
```

### Step 7. Observe
```
python run.py
```
Expected: `FAIL` with a blocking finding `inference-leaves-the-boundary`.

### Step 8. Remediate
```
python ../../shared/scripts/start-lab.py 1.1 --apply solution
```

### Step 9. Validate
```
python run.py
```
Expected: `PASS`. Prove the whole sequence from the repository root:
```
python -m pytest -q "tests/test_lab_sequences.py::test_lab_sequence[1.1]"
```

## Expected Results
| Stage | Status |
|---|---|
| Starter | FAIL |
| Solution | PASS |
| Break it safely | FAIL (inference-leaves-the-boundary) |
| Remediated | PASS |

## Evidence
The gravity table and the decision in `report.md`. The manifest lists a SHA-256 hash for each file.

## Common Problems
- Scores are judgements from 0 to 3. Write down who gave them. A score nobody owns will be changed quietly.

## Security Considerations
A list of your most sensitive workloads is itself sensitive. Store it accordingly.

## Enterprise Application
Run it with the CIO, CISO and CFO in one room. Disagreement about a score is the useful part.

## Production Considerations
Confirm the inference scope of each model with the AWS documentation at the time you deploy. Model and Region support changes often.

## Cleanup
Delete `workspace/lab-1.1`. No cloud resources are created.

## Further Challenge
Add a fifth factor that matters in your organisation and see whether the suggested role changes.

---
Validation status: LOCALLY VALIDATED (pytest, 2026-12-31)
