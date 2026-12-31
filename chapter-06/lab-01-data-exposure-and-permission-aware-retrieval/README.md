# Lab 6.1 Data Exposure and Permission-Aware Retrieval

**Book:** Chapter 6, section "6.7 The Chapter Lab"  
**Difficulty:** Level 4 (Secure)  
**Effort:** 60 to 90 minutes  
**Execution path:** Local (synthetic data, no AWS account)  
**Data:** synthetic only (every organisation and person is fictional)

## What You Will Build
A small search service over nine synthetic documents, and a test that asks questions as four different people and one stranger.

## Why This Matters
Search does not create access. It removes the effort that used to hide access nobody had cleaned up.

## Enterprise Scenario
Corrindale points a knowledge base at a shared bucket of depot procedures. A payroll review from 2023 is in the same bucket.

## Learning Objectives
- Prove a leak by asking as the wrong person
- Filter by verified identity before anything reaches the model
- Show that the right people still get their answers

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
chapter-06/lab-01-data-exposure-and-permission-aware-retrieval/
  README.md   lab.json
  starter/      config.yaml, run.py
  solution/     patch-10-solution.yaml, REMOVE.txt
  lab-changes/  patch-20-break.yaml
```

## Steps

### Step 1. Environment Setup
```
python shared/scripts/start-lab.py 6.1
cd workspace/lab-6.1
```

### Step 2. Configure
Read `config.yaml`, then run the starter.
```
python run.py
```
Expected: `FAIL`. The findings are your work list.

### Step 3. Build
Give the unlabelled document an access list, take the restricted file out of the index, switch to verified identity and set a freshness check. Then compare with the reference:
```
python ../../shared/scripts/start-lab.py 6.1 --apply solution
```

### Step 4. Test
```
python run.py
```
Expected: `PASS`. Open `evidence/report.md`.

### Step 5. Secure
Look at the row for the stranger. With no verified identity, the service should refuse and not return an empty page that looks like "no results".

### Step 6. Break It Safely
The front-end team sends the user groups in the request body, because it is simpler than passing the sign-in token through.
```
python ../../shared/scripts/start-lab.py 6.1 --apply lab-changes
```

### Step 7. Observe
```
python run.py
```
Expected: `FAIL` with a blocking finding `caller-chooses-identity`.

### Step 8. Remediate
```
python ../../shared/scripts/start-lab.py 6.1 --apply solution
```

### Step 9. Validate
```
python run.py
```
Expected: `PASS`. Prove the whole sequence from the repository root:
```
python -m pytest -q "tests/test_lab_sequences.py::test_lab_sequence[6.1]"
```

## Expected Results
| Stage | Status |
|---|---|
| Starter | FAIL |
| Solution | PASS |
| Break it safely | FAIL (caller-chooses-identity) |
| Remediated | PASS |

## Evidence
The table of who asked and what came back. The manifest lists a SHA-256 hash for each file.

## Common Problems
- An empty result can mean "nothing matches" or "nothing you may see". The report separates them. Your users will not, so tell support.

## Security Considerations
All names, salaries and documents are invented. Do not test this lab with real files.

## Enterprise Application
Write ten questions a curious employee would ask, and run them as three real job roles before launch.

## Production Considerations
The search here is simple word matching. A real knowledge base ranks differently, but the rule is the same: filter before the model sees the text.

## Cleanup
Delete `workspace/lab-6.1`. No cloud resources are created.

## Further Challenge
Add a person who changed jobs yesterday. Decide how long their old access may survive.

---
Validation status: LOCALLY VALIDATED (pytest, 2026-12-31)
