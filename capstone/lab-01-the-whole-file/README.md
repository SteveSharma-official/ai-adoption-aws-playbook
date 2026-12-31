# Lab C.1 The Whole File

**Book:** Capstone  
**Difficulty:** Level 6 (Govern)  
**Effort:** 60 to 90 minutes  
**Execution path:** Local (synthetic data, no AWS account)  
**Data:** synthetic only (every organisation and person is fictional)

## What You Will Build
The complete evidence file for Corrindale's second agent, and a decision that has to follow from it.

## Why This Matters
Each document can be right by itself. The question is whether they describe the same agent.

## Enterprise Scenario
It is day 90 for the vehicle breakdown agent. The results are good, the drivers love it, and the decision already says "go".

## Learning Objectives
- Read twelve pieces of evidence as one file
- Catch what is missing, out of date or contradictory
- Make a decision that the file supports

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
capstone/lab-01-the-whole-file/
  README.md   lab.json
  starter/      config.yaml, run.py
  solution/     patch-10-solution.yaml, REMOVE.txt
  lab-changes/  patch-20-break.yaml
```

## Steps

### Step 1. Environment Setup
```
python shared/scripts/start-lab.py C.1
cd workspace/lab-C.1
```

### Step 2. Configure
Read `config.yaml`, then run the starter.
```
python run.py
```
Expected: `FAIL`. The findings are your work list.

### Step 3. Build
Finish the drill and the runbook, repeat the expired access tests, name the missing owner and record what to watch first. Then compare with the reference:
```
python ../../shared/scripts/start-lab.py C.1 --apply solution
```

### Step 4. Test
```
python run.py
```
Expected: `PASS`. Open `evidence/report.md`.

### Step 5. Secure
Ask who could change each document after it was signed.

### Step 6. Break It Safely
The step cap was raised to 25 during a busy week. One document was updated. The cost model was not.
```
python ../../shared/scripts/start-lab.py C.1 --apply lab-changes
```

### Step 7. Observe
```
python run.py
```
Expected: `FAIL` with a blocking finding `documents-disagree`.

### Step 8. Remediate
```
python ../../shared/scripts/start-lab.py C.1 --apply solution
```

### Step 9. Validate
```
python run.py
```
Expected: `PASS`. Prove the whole sequence from the repository root:
```
python -m pytest -q "tests/test_lab_sequences.py::test_lab_sequence[C.1]"
```

## Expected Results
| Stage | Status |
|---|---|
| Starter | FAIL |
| Solution | PASS |
| Break it safely | FAIL (documents-disagree) |
| Remediated | PASS |

## Evidence
The evidence table and the decision. This is the approval record. The manifest lists a SHA-256 hash for each file.

## Common Problems
- "Hold" is a complete answer. It says exactly what is left to do.

## Security Considerations
An evidence file is a map of your controls. Decide who may read it.

## Enterprise Application
Build the same file for an agent you already have in production. Do it before somebody asks.

## Production Considerations
The lab checks that the file is complete and consistent. It cannot check that it is true.

## Cleanup
Delete `workspace/lab-C.1`. No cloud resources are created.

## Further Challenge
Add the evidence from the sector chapter closest to your own work.

---
Validation status: LOCALLY VALIDATED (pytest, 2026-12-31)
