# Lab 2.1 Enterprise AI Portfolio Map

**Book:** Chapter 2, section "2.7 The Chapter Lab"  
**Difficulty:** Level 3 (Integrate)  
**Effort:** 60 minutes  
**Execution path:** Local (synthetic data, no AWS account)  
**Data:** synthetic only (every organisation and person is fictional)

## What You Will Build
A routed map of ten workloads across four platforms, with an owner for each and a named path for every platform crossing.

## Why This Matters
A pile of licences is not a portfolio. The map shows what is funded twice, what sits on the wrong platform and where data crosses a boundary.

## Enterprise Scenario
Corrindale runs Microsoft 365, Salesforce and AWS, and one team has bought a separate transcription tool. Two teams are building the same depot assistant.

## Learning Objectives
- Route by where the work acts, then by where its data lives
- Give every crossing a path: call, event or copy
- Find and close a duplicate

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
chapter-02/lab-01-portfolio-map/
  README.md   lab.json
  starter/      config.yaml, run.py
  solution/     patch-10-solution.yaml, REMOVE.txt
  lab-changes/  patch-20-break.yaml
```

## Steps

### Step 1. Environment Setup
```
python shared/scripts/start-lab.py 2.1
cd workspace/lab-2.1
```

### Step 2. Configure
Read `config.yaml`, then run the starter.
```
python run.py
```
Expected: `FAIL`. The findings are your work list.

### Step 3. Build
Move the leave policy assistant off AWS, retire the duplicate depot assistant, name the missing owner and choose a path for the claims workload. Then compare with the reference:
```
python ../../shared/scripts/start-lab.py 2.1 --apply solution
```

### Step 4. Test
```
python run.py
```
Expected: `PASS`. Open `evidence/report.md`.

### Step 5. Secure
A copy is a new system of record with none of the old controls. The lab accepts one only with an owner and a deletion date.

### Step 6. Break It Safely
The claims team replaces the live call to Salesforce with a nightly export to S3, because it is faster to build.
```
python ../../shared/scripts/start-lab.py 2.1 --apply lab-changes
```

### Step 7. Observe
```
python run.py
```
Expected: `FAIL` with a blocking finding `copy-without-an-owner`.

### Step 8. Remediate
```
python ../../shared/scripts/start-lab.py 2.1 --apply solution
```

### Step 9. Validate
```
python run.py
```
Expected: `PASS`. Prove the whole sequence from the repository root:
```
python -m pytest -q "tests/test_lab_sequences.py::test_lab_sequence[2.1]"
```

## Expected Results
| Stage | Status |
|---|---|
| Starter | FAIL |
| Solution | PASS |
| Break it safely | FAIL (copy-without-an-owner) |
| Remediated | PASS |

## Evidence
The routed map in `report.md`. The manifest lists a SHA-256 hash for each file.

## Common Problems
- If a workload acts nowhere and its data is in two places, the rule falls back to where the user works.

## Security Considerations
The map shows where sensitive data crosses platforms. Treat it as an architecture document, not a slide.

## Enterprise Application
Review the map every quarter. New workloads join it before they get a budget code.

## Production Considerations
Crossings need identity on both sides. Chapter 6 covers retrieval and Chapter 8 covers cross-account access.

## Cleanup
Delete `workspace/lab-2.1`. No cloud resources are created.

## Further Challenge
Add one workload from your own organisation and see which rule it breaks.

---
Validation status: LOCALLY VALIDATED (pytest, 2026-12-31)
