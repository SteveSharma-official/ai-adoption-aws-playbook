# Lab 13.1 Accountable Decisions in Financial Services

**Book:** Chapter 13, section "13.7 The Chapter Lab"  
**Difficulty:** Level 6 (Govern)  
**Effort:** 60 to 90 minutes  
**Execution path:** Local (synthetic data, no AWS account)  
**Data:** synthetic only (every organisation and person is fictional)

## What You Will Build
A decision map for hardship requests at a fictional bank: who decides, what the agent may put in a summary, what customers are told, and whether the legal deadline survives an outage.

## Why This Matters
A person at the end of the process is necessary. It is not the end of your obligations.

## Enterprise Scenario
Tallowfield Bank, a fictional customer-owned bank, uses an agent to prepare hardship files. An assessor decides. The privacy policy does not mention it, because "a person makes the decision".

## Learning Objectives
- Keep the verdict out of the summary
- See why human review does not remove the duty to disclose
- Test a legal deadline against an outage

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
chapter-13/lab-01-accountable-decisions-in-financial-services/
  README.md   lab.json
  starter/      config.yaml, run.py
  solution/     patch-10-solution.yaml, REMOVE.txt
  lab-changes/  patch-20-break.yaml
```

## Steps

### Step 1. Environment Setup
```
python shared/scripts/start-lab.py 13.1
cd workspace/lab-13.1
```

### Step 2. Configure
Read `config.yaml`, then run the starter.
```
python run.py
```
Expected: `FAIL`. The findings are your work list.

### Step 3. Build
Name the decision maker, take the score out of the summary, describe the use in the privacy policy, raise manual capacity, test the fallback and complete the obligations. Then compare with the reference:
```
python ../../shared/scripts/start-lab.py 13.1 --apply solution
```

### Step 4. Test
```
python run.py
```
Expected: `PASS`. Open `evidence/report.md`.

### Step 5. Secure
Check who can see hardship files. They describe illness, job loss and family breakdown.

### Step 6. Break It Safely
A policy review removes the new privacy wording, "because the assessor makes the decision, not the AI".
```
python ../../shared/scripts/start-lab.py 13.1 --apply lab-changes
```

### Step 7. Observe
```
python run.py
```
Expected: `FAIL` with a blocking finding `disclosure-missing`.

### Step 8. Remediate
```
python ../../shared/scripts/start-lab.py 13.1 --apply solution
```

### Step 9. Validate
```
python run.py
```
Expected: `PASS`. Prove the whole sequence from the repository root:
```
python -m pytest -q "tests/test_lab_sequences.py::test_lab_sequence[13.1]"
```

## Expected Results
| Stage | Status |
|---|---|
| Starter | FAIL |
| Solution | PASS |
| Break it safely | FAIL (disclosure-missing) |
| Remediated | PASS |

## Evidence
The obligations table and the clock calculation. The manifest lists a SHA-256 hash for each file.

## Common Problems
- The clock is about the slowest customer, not the average one. That is the customer who complains.

## Security Considerations
All customers and volumes are invented. Never test this lab with real hardship data.

## Enterprise Application
Ask the complaints team what customers say they were not told.

## Production Considerations
This is a teaching aid and not legal advice. Confirm each obligation with your own legal and compliance teams.

## Cleanup
Delete `workspace/lab-13.1`. No cloud resources are created.

## Further Challenge
Work out how long an outage the bank could survive with the improved manual process.

---
Validation status: LOCALLY VALIDATED (pytest, 2026-12-31)
