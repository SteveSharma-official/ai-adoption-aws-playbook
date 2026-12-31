# Lab 8.1 Controls Before Connections

**Book:** Chapter 8, section "8.7 The Chapter Lab"  
**Difficulty:** Level 4 (Secure)  
**Effort:** 90 minutes  
**Execution path:** Local (synthetic data, no AWS account)  
**Data:** synthetic only (every organisation and person is fictional)

## What You Will Build
Four layers of access control tested with ten requests, and a control catalogue in which every control has an owner and a test.

## Why This Matters
Everyone can describe the guardrail. Few teams have tried to walk around it.

## Enterprise Scenario
The agent needs one table in the production account. The quick answer is a cross-account administrator role. Hanna has 48 hours to offer a better one.

## Learning Objectives
- Open one narrow path between accounts
- Watch each layer refuse a request the others would allow
- Record a control only when somebody has tested it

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
chapter-08/lab-01-controls-before-connections/
  README.md   lab.json
  starter/      config.yaml, run.py
  solution/     patch-10-solution.yaml, REMOVE.txt
  lab-changes/  patch-20-break.yaml
```

## Steps

### Step 1. Environment Setup
```
python shared/scripts/start-lab.py 8.1
cd workspace/lab-8.1
```

### Step 2. Configure
Read `config.yaml`, then run the starter.
```
python run.py
```
Expected: `FAIL`. The findings are your work list.

### Step 3. Build
Replace the administrator access with one named path, add the boundary and the organisation guardrail, and complete the catalogue. Then compare with the reference:
```
python ../../shared/scripts/start-lab.py 8.1 --apply solution
```

### Step 4. Test
```
python run.py
```
Expected: `PASS`. Open `evidence/report.md`.

### Step 5. Secure
Read the "why" column. Each refusal names the layer that made it. If one layer does all the work, the others are untested.

### Step 6. Break It Safely
The claims gateway is refused, so an engineer widens the trust to every gateway role in the AI account.
```
python ../../shared/scripts/start-lab.py 8.1 --apply lab-changes
```

### Step 7. Observe
```
python run.py
```
Expected: `FAIL` with a blocking finding `trust-too-wide`.

### Step 8. Remediate
```
python ../../shared/scripts/start-lab.py 8.1 --apply solution
```

### Step 9. Validate
```
python run.py
```
Expected: `PASS`. Prove the whole sequence from the repository root:
```
python -m pytest -q "tests/test_lab_sequences.py::test_lab_sequence[8.1]"
```

## Expected Results
| Stage | Status |
|---|---|
| Starter | FAIL |
| Solution | PASS |
| Break it safely | FAIL (trust-too-wide) |
| Remediated | PASS |

## Evidence
The access tests and the control catalogue. The manifest lists a SHA-256 hash for each file.

## Common Problems
- `useful-access-lost` means a control works too well. Fix it, or somebody will switch the control off.

## Security Considerations
The evaluator covers only what this lab needs. Real IAM evaluation has more rules. Use AWS policy simulation and a sandbox before you rely on a policy.

## Enterprise Application
Give the catalogue to internal audit before they ask for it.

## Production Considerations
Service control policies do not grant access and do not restrict the management account. Keep workloads out of that account.

## Cleanup
Delete `workspace/lab-8.1`. No cloud resources are created.

## Further Challenge
Add a request that only the service control policy would refuse, then prove it by removing that layer.

---
Validation status: LOCALLY VALIDATED (pytest, 2026-12-31)
