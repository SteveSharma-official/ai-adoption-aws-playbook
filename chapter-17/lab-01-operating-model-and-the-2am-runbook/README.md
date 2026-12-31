# Lab 17.1 Operating Model and the 2 a.m. Runbook

**Book:** Chapter 17, section "17.7 The Chapter Lab"  
**Difficulty:** Level 6 (Govern)  
**Effort:** 60 to 90 minutes  
**Execution path:** Local (synthetic data, no AWS account)  
**Data:** synthetic only (every organisation and person is fictional)

## What You Will Build
An ownership table and a runbook, tested as a tabletop against the permissions the person on call really has.

## Why This Matters
A runbook that needs somebody else's permission is a phone list.

## Enterprise Scenario
Seven months after launch, the triage agent goes quiet overnight. The engineer who built it left in March.

## Learning Objectives
- Give every duty a person and a deputy
- Check each runbook step against real permissions
- Notice silence as well as noise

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
chapter-17/lab-01-operating-model-and-the-2am-runbook/
  README.md   lab.json
  starter/      config.yaml, run.py
  solution/     patch-10-solution.yaml, REMOVE.txt
  lab-changes/  patch-20-break.yaml
```

## Steps

### Step 1. Environment Setup
```
python shared/scripts/start-lab.py 17.1
cd workspace/lab-17.1
```

### Step 2. Configure
Read `config.yaml`, then run the starter.
```
python run.py
```
Expected: `FAIL`. The findings are your work list.

### Step 3. Build
Replace the owner who has left, add deputies, reorder the runbook, give the on-call person the stop permission, alarm on silence and shorten the model move. Then compare with the reference:
```
python ../../shared/scripts/start-lab.py 17.1 --apply solution
```

### Step 4. Test
```
python run.py
```
Expected: `PASS`. Open `evidence/report.md`.

### Step 5. Secure
The on-call person can stop the agent and cannot restart it. That is deliberate.

### Step 6. Break It Safely
An access review finds that on-call staff can stop a production agent, and removes the permission.
```
python ../../shared/scripts/start-lab.py 17.1 --apply lab-changes
```

### Step 7. Observe
```
python run.py
```
Expected: `FAIL` with a blocking finding `on-call-cannot-stop`.

### Step 8. Remediate
```
python ../../shared/scripts/start-lab.py 17.1 --apply solution
```

### Step 9. Validate
```
python run.py
```
Expected: `PASS`. Prove the whole sequence from the repository root:
```
python -m pytest -q "tests/test_lab_sequences.py::test_lab_sequence[17.1]"
```

## Expected Results
| Stage | Status |
|---|---|
| Starter | FAIL |
| Solution | PASS |
| Break it safely | FAIL (on-call-cannot-stop) |
| Remediated | PASS |

## Evidence
The ownership table and the tabletop result. The manifest lists a SHA-256 hash for each file.

## Common Problems
- A step that somebody can do in theory is not the same as one their role allows. The lab checks the role.

## Security Considerations
Keep phone numbers out of the repository. Link to the rota.

## Enterprise Application
Run the tabletop with the newest person on the rota.

## Production Considerations
Minutes are invented. Time a real person doing it.

## Cleanup
Delete `workspace/lab-17.1`. No cloud resources are created.

## Further Challenge
Run the tabletop again with the owner and the deputy both away.

---
Validation status: LOCALLY VALIDATED (pytest, 2026-12-31)
