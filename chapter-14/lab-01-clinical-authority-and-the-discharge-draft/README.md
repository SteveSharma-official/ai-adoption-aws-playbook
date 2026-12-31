# Lab 14.1 Clinical Authority and the Discharge Draft

**Book:** Chapter 14, section "14.7 The Chapter Lab"  
**Difficulty:** Level 4 (Secure)  
**Effort:** 60 to 90 minutes  
**Execution path:** Local (synthetic data, no AWS account)  
**Data:** synthetic only (every organisation and person is fictional)

## What You Will Build
A line-by-line comparison between a drafted discharge summary and the record it came from.

## Why This Matters
The dangerous lines in a clinical draft are the ones that read well and came from nowhere.

## Enterprise Scenario
Eastmarsh Health Service, which is fictional, drafts discharge summaries with an agent. One draft contains an allergy the patient does not have, and leaves out a procedure she did.

## Learning Objectives
- Tell copied, changed, invented and missing lines apart
- Recognise when a helpful feature becomes a clinical conclusion
- Keep the record writable only by a signed clinical action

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
chapter-14/lab-01-clinical-authority-and-the-discharge-draft/
  README.md   lab.json
  starter/      config.yaml, run.py
  solution/     patch-10-solution.yaml, REMOVE.txt
  lab-changes/  patch-20-break.yaml
```

## Steps

### Step 1. Environment Setup
```
python shared/scripts/start-lab.py 14.1
cd workspace/lab-14.1
```

### Step 2. Configure
Read `config.yaml`, then run the starter.
```
python run.py
```
Expected: `FAIL`. The findings are your work list.

### Step 3. Build
Correct the draft so that each line has a source, restore the missing procedure, copy critical fields exactly, close the write path and name the clinician who signs. Then compare with the reference:
```
python ../../shared/scripts/start-lab.py 14.1 --apply solution
```

### Step 4. Test
```
python run.py
```
Expected: `PASS`. Open `evidence/report.md`.

### Step 5. Secure
The agent should write to a holding area only. Check that no role it uses can reach the medical record.

### Step 6. Break It Safely
A supplier update adds "suggested follow-up". Everyone likes it.
```
python ../../shared/scripts/start-lab.py 14.1 --apply lab-changes
```

### Step 7. Observe
```
python run.py
```
Expected: `FAIL` with a blocking finding `medical-device-function`.

### Step 8. Remediate
```
python ../../shared/scripts/start-lab.py 14.1 --apply solution
```

### Step 9. Validate
```
python run.py
```
Expected: `PASS`. Prove the whole sequence from the repository root:
```
python -m pytest -q "tests/test_lab_sequences.py::test_lab_sequence[14.1]"
```

## Expected Results
| Stage | Status |
|---|---|
| Starter | FAIL |
| Solution | PASS |
| Break it safely | FAIL (medical-device-function) |
| Remediated | PASS |

## Evidence
The table of draft against record. The manifest lists a SHA-256 hash for each file.

## Common Problems
- An invented line and a changed line are different faults. The first came from nowhere. The second started out true.

## Security Considerations
The patient is invented. Never use real clinical records in this lab.

## Enterprise Application
Ask three clinicians to mark the same draft. Where they disagree, the design needs a decision.

## Production Considerations
Whether software is a medical device depends on its intended purpose and functions. Read the current TGA guidance and take advice.

## Cleanup
Delete `workspace/lab-14.1`. No cloud resources are created.

## Further Challenge
Add a line that is true, sourced and dangerously unclear. Decide who should catch it.

---
Validation status: LOCALLY VALIDATED (pytest, 2026-12-31)
