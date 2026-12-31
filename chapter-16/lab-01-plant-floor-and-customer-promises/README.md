# Lab 16.1 Plant Floor and Customer Promises

**Book:** Chapter 16, section "16.7 The Chapter Lab"  
**Difficulty:** Level 4 (Secure)  
**Effort:** 60 to 90 minutes  
**Execution path:** Local (synthetic data, no AWS account)  
**Data:** synthetic only (every organisation and person is fictional)

## What You Will Build
Two gates. One stands between an agent and a cold store. The other stands between an agent and a customer refund.

## Why This Matters
A wrong sentence can be corrected. A warm freezer and a promise cannot.

## Enterprise Scenario
Corrindale runs refrigerated warehouses and answers damage complaints. Both teams want the agent to do a little more.

## Learning Objectives
- Send plant data out without leaving a way back in
- Let ordinary rules decide what can be decided by rules
- Keep the agent from making promises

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
chapter-16/lab-01-plant-floor-and-customer-promises/
  README.md   lab.json
  starter/      config.yaml, run.py
  solution/     patch-10-solution.yaml, REMOVE.txt
  lab-changes/  patch-20-break.yaml
```

## Steps

### Step 1. Environment Setup
```
python shared/scripts/start-lab.py 16.1
cd workspace/lab-16.1
```

### Step 2. Configure
Read `config.yaml`, then run the starter.
```
python run.py
```
Expected: `FAIL`. The findings are your work list.

### Step 3. Build
Make the plant data one-way, take away write access, test the failsafe, set the limits, write the refund rules and stop the assistant stating outcomes. Then compare with the reference:
```
python ../../shared/scripts/start-lab.py 16.1 --apply solution
```

### Step 4. Test
```
python run.py
```
Expected: `PASS`. Open `evidence/report.md`.

### Step 5. Secure
Draw the path from the internet to the refrigeration controller. If you can draw it, somebody else can.

### Step 6. Break It Safely
The agent would like the latest temperature reading, so somebody lets it ask the plant network directly.
```
python ../../shared/scripts/start-lab.py 16.1 --apply lab-changes
```

### Step 7. Observe
```
python run.py
```
Expected: `FAIL` with a blocking finding `path-into-plant`.

### Step 8. Remediate
```
python ../../shared/scripts/start-lab.py 16.1 --apply solution
```

### Step 9. Validate
```
python run.py
```
Expected: `PASS`. Prove the whole sequence from the repository root:
```
python -m pytest -q "tests/test_lab_sequences.py::test_lab_sequence[16.1]"
```

## Expected Results
| Stage | Status |
|---|---|
| Starter | FAIL |
| Solution | PASS |
| Break it safely | FAIL (path-into-plant) |
| Remediated | PASS |

## Evidence
The table of suggestions and gates. The manifest lists a SHA-256 hash for each file.

## Common Problems
- `operator` means a person sees the suggestion and decides. It is the best result a plant suggestion can get.

## Security Considerations
Do not put real network addresses or controller names in this file.

## Enterprise Application
Take the plant drawing to the shift engineer before the architect.

## Production Considerations
The limits here are invented. Real limits come from the equipment, the product and the safety case.

## Cleanup
Delete `workspace/lab-16.1`. No cloud resources are created.

## Further Challenge
Add a rule for a customer who has been offered two different amounts by two channels.

---
Validation status: LOCALLY VALIDATED (pytest, 2026-12-31)
