# Lab 11.1 The 90-Day Pilot

**Book:** Chapter 11, section "11.7 The Chapter Lab"  
**Difficulty:** Level 5 (Evaluate)  
**Effort:** 60 to 90 minutes  
**Execution path:** Local (synthetic data, no AWS account)  
**Data:** synthetic only (every organisation and person is fictional)

## What You Will Build
A pilot charter with go and stop lines, three phases with exit tests, and a rehearsal of the day 90 meeting using four invented sets of results.

## Why This Matters
A decision rule written after the results is a description of the results.

## Enterprise Scenario
The Corrindale board has asked when it will see value. Marcus wants to start on Monday. Ines wants to know what would make them stop.

## Learning Objectives
- Sign a baseline before the pilot starts
- Write a stop line beside every target
- Rehearse the decision before there is anything to defend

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
chapter-11/lab-01-the-90-day-pilot/
  README.md   lab.json
  starter/      config.yaml, run.py
  solution/     patch-10-solution.yaml, REMOVE.txt
  lab-changes/  patch-20-break.yaml
```

## Steps

### Step 1. Environment Setup
```
python shared/scripts/start-lab.py 11.1
cd workspace/lab-11.1
```

### Step 2. Configure
Read `config.yaml`, then run the starter.
```
python run.py
```
Expected: `FAIL`. The findings are your work list.

### Step 3. Build
Name the sponsor, move the baseline, take the build team off it, book the meeting, limit extensions and complete the stop lines and exit tests. Then compare with the reference:
```
python ../../shared/scripts/start-lab.py 11.1 --apply solution
```

### Step 4. Test
```
python run.py
```
Expected: `PASS`. Open `evidence/report.md`.

### Step 5. Secure
Missed incidents have a limit of zero and no "extend" option. Decide what else belongs in that list for your workload.

### Step 6. Break It Safely
On day 84 the accepted share is 66 per cent. Somebody lowers the go line from 75 to 60, "to reflect what we have learned".
```
python ../../shared/scripts/start-lab.py 11.1 --apply lab-changes
```

### Step 7. Observe
```
python run.py
```
Expected: `FAIL` with a blocking finding `line-moved`.

### Step 8. Remediate
```
python ../../shared/scripts/start-lab.py 11.1 --apply solution
```

### Step 9. Validate
```
python run.py
```
Expected: `PASS`. Prove the whole sequence from the repository root:
```
python -m pytest -q "tests/test_lab_sequences.py::test_lab_sequence[11.1]"
```

## Expected Results
| Stage | Status |
|---|---|
| Starter | FAIL |
| Solution | PASS |
| Break it safely | FAIL (line-moved) |
| Remediated | PASS |

## Evidence
The charter and the rehearsed decisions, signed before day 1. The manifest lists a SHA-256 hash for each file.

## Common Problems
- `rehearsal-surprise` means the people in the room and the rule disagree. That is worth finding out now.

## Security Considerations
Store the signed charter where the build team cannot edit it.

## Enterprise Application
Ask the CFO to write one of the stop lines. It changes the meeting.

## Production Considerations
The thresholds belong to this story. Copy the shape, not the numbers.

## Cleanup
Delete `workspace/lab-11.1`. No cloud resources are created.

## Further Challenge
Add a set of results that you would find hard to call. See whether the rule gives an answer you could defend.

---
Validation status: LOCALLY VALIDATED (pytest, 2026-12-31)
