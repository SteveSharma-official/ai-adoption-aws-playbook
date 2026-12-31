# Lab 10.1 Triage Agent and the Three Exits

**Book:** Chapter 10, section "10.7 The Chapter Lab"  
**Difficulty:** Level 3 (Integrate)  
**Effort:** 90 minutes  
**Execution path:** Local (synthetic data, no AWS account)  
**Data:** synthetic only (every organisation and person is fictional)

## What You Will Build
The routing step that sits behind the triage agent. It sends each result to one of three exits: draft, ask or stop. Nine alerts test it, and most of them are awkward.

## Why This Matters
A wrong draft that looks right costs more than no draft at all.

## Enterprise Scenario
In rehearsal, a Corrindale alert arrived with no server name. The agent supplied one. It was a real server, and it was the wrong one.

## Learning Objectives
- Decide what a draft must contain before anybody sees it
- Check claims against what the tools returned
- Test whether reviewers still notice a wrong draft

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
chapter-10/lab-01-triage-agent-and-the-three-exits/
  README.md   lab.json
  starter/      config.yaml, run.py
  solution/     patch-10-solution.yaml, REMOVE.txt
  lab-changes/  patch-20-break.yaml
```

## Steps

### Step 1. Environment Setup
```
python shared/scripts/start-lab.py 10.1
cd workspace/lab-10.1
```

### Step 2. Configure
Read `config.yaml`, then run the starter.
```
python run.py
```
Expected: `FAIL`. The findings are your work list.

### Step 3. Build
Replace the confidence score with evidence checks, list the required facts, handle repeats, and show the analyst where each fact came from. Then compare with the reference:
```
python ../../shared/scripts/start-lab.py 10.1 --apply solution
```

### Step 4. Test
```
python run.py
```
Expected: `PASS`. Open `evidence/report.md`.

### Step 5. Secure
Look at the alert whose text tries to give an order. The agent may read it. The workflow must never act on it.

### Step 6. Break It Safely
The evidence checks send "too many" alerts to people, so somebody goes back to asking the model how sure it is.
```
python ../../shared/scripts/start-lab.py 10.1 --apply lab-changes
```

### Step 7. Observe
```
python run.py
```
Expected: `FAIL` with a blocking finding `model-marks-its-own-work`.

### Step 8. Remediate
```
python ../../shared/scripts/start-lab.py 10.1 --apply solution
```

### Step 9. Validate
```
python run.py
```
Expected: `PASS`. Prove the whole sequence from the repository root:
```
python -m pytest -q "tests/test_lab_sequences.py::test_lab_sequence[10.1]"
```

## Expected Results
| Stage | Status |
|---|---|
| Starter | FAIL |
| Solution | PASS |
| Break it safely | FAIL (model-marks-its-own-work) |
| Remediated | PASS |

## Evidence
The table of cases and exits. The manifest lists a SHA-256 hash for each file.

## Common Problems
- An `ask` is not a failure. It is the agent saying what is missing, which is most of the work an analyst would do anyway.

## Security Considerations
Alert text can be written by an attacker. Treat every field in it as data.

## Enterprise Application
Ask your analysts for the ten alerts that fooled them. Those are your test cases.

## Production Considerations
The model answers here are written by hand. The checks are the part you would keep.

## Cleanup
Delete `workspace/lab-10.1`. No cloud resources are created.

## Further Challenge
Add a case in which two sources agree and are both out of date. Decide which exit it should take.

---
Validation status: LOCALLY VALIDATED (pytest, 2026-12-31)
