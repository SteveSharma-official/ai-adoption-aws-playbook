# Lab 15.1 Decision Record for a Public Service

**Book:** Chapter 15, section "15.7 The Chapter Lab"  
**Difficulty:** Level 6 (Govern)  
**Effort:** 60 to 90 minutes  
**Execution path:** Local (synthetic data, no AWS account)  
**Data:** synthetic only (every organisation and person is fictional)

## What You Will Build
A decision record for one housing application, with the policy steps and hosting checks that have to stand behind it.

## Why This Matters
The person who receives the letter is entitled to a reason. A number is not one.

## Enterprise Scenario
A fictional housing agency used an assistant to sort applications. One applicant was placed low on the list. She has asked why.

## Learning Objectives
- Write reasons that come from the criteria
- Put the assessment before the launch
- Tell an IRAP assessment apart from an approval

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
chapter-15/lab-01-decision-record-for-a-public-service/
  README.md   lab.json
  starter/      config.yaml, run.py
  solution/     patch-10-solution.yaml, REMOVE.txt
  lab-changes/  patch-20-break.yaml
```

## Steps

### Step 1. Environment Setup
```
python shared/scripts/start-lab.py 15.1
cd workspace/lab-15.1
```

### Step 2. Configure
Read `config.yaml`, then run the starter.
```
python run.py
```
Expected: `FAIL`. The findings are your work list.

### Step 3. Build
Name the legal power and the delegate, rewrite the reasons, tell the person about review, correct the policy steps and check every service against the data. Then compare with the reference:
```
python ../../shared/scripts/start-lab.py 15.1 --apply solution
```

### Step 4. Test
```
python run.py
```
Expected: `PASS`. Open `evidence/report.md`.

### Step 5. Secure
Look for the service nobody listed. Translation, transcription and email are the usual ones.

### Step 6. Break It Safely
The backlog is growing, so staff begin to paste the assistant's priority score into the reasons box.
```
python ../../shared/scripts/start-lab.py 15.1 --apply lab-changes
```

### Step 7. Observe
```
python run.py
```
Expected: `FAIL` with a blocking finding `reason-is-the-score`.

### Step 8. Remediate
```
python ../../shared/scripts/start-lab.py 15.1 --apply solution
```

### Step 9. Validate
```
python run.py
```
Expected: `PASS`. Prove the whole sequence from the repository root:
```
python -m pytest -q "tests/test_lab_sequences.py::test_lab_sequence[15.1]"
```

## Expected Results
| Stage | Status |
|---|---|
| Starter | FAIL |
| Solution | PASS |
| Break it safely | FAIL (reason-is-the-score) |
| Remediated | PASS |

## Evidence
The decision record. Read it as if it were about you. The manifest lists a SHA-256 hash for each file.

## Common Problems
- A reason can be short. It has to connect a criterion with a fact about this person.

## Security Considerations
The applicant is invented. Applications like this one contain information that can put people in danger.

## Enterprise Application
Ask a review officer to try to defend one record without help.

## Production Considerations
Rules differ between the Commonwealth and each state and territory. Take legal advice for your own jurisdiction.

## Cleanup
Delete `workspace/lab-15.1`. No cloud resources are created.

## Further Challenge
Write the same reasons in plain language that a tired person could read on a phone.

---
Validation status: LOCALLY VALIDATED (pytest, 2026-12-31)
