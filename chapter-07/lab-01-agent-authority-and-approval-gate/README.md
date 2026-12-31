# Lab 7.1 Agent Authority and the Approval Gate

**Book:** Chapter 7, section "7.7 The Chapter Lab"  
**Difficulty:** Level 4 (Secure)  
**Effort:** 90 minutes  
**Execution path:** Local (synthetic data, no AWS account)  
**Data:** synthetic only (every organisation and person is fictional)

## What You Will Build
An authority matrix for six tools and an approval gate that is tested with eight cases, including three that try to cheat.

## Why This Matters
An approval that says "yes, isolate a server" is not the same as "yes, isolate this one, now".

## Enterprise Scenario
The triage agent can restart servers. At 2:15 a.m. it restarted most of a fleet, exactly as instructed.

## Learning Objectives
- Set authority from impact and reversibility, not enthusiasm
- Bind an approval to one exact action
- Keep the people who build the agent away from the gate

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
chapter-07/lab-01-agent-authority-and-approval-gate/
  README.md   lab.json
  starter/      config.yaml, run.py
  solution/     patch-10-solution.yaml, REMOVE.txt
  lab-changes/  patch-20-break.yaml
```

## Steps

### Step 1. Environment Setup
```
python shared/scripts/start-lab.py 7.1
cd workspace/lab-7.1
```

### Step 2. Configure
Read `config.yaml`, then run the starter.
```
python run.py
```
Expected: `FAIL`. The findings are your work list.

### Step 3. Build
Correct three authority levels, set the policy engine to ENFORCE, bind approvals, set an expiry and take the build team off the gate. Then compare with the reference:
```
python ../../shared/scripts/start-lab.py 7.1 --apply solution
```

### Step 4. Test
```
python run.py
```
Expected: `PASS`. Open `evidence/report.md`.

### Step 5. Secure
Ask who can change the gate itself. On AgentCore, the permission to update a gateway can also switch its policy engine from ENFORCE to LOG_ONLY.

### Step 6. Break It Safely
Approvers complain about clicking twice when details change, so the binding to exact arguments is removed.
```
python ../../shared/scripts/start-lab.py 7.1 --apply lab-changes
```

### Step 7. Observe
```
python run.py
```
Expected: `FAIL` with a blocking finding `approval-not-bound`.

### Step 8. Remediate
```
python ../../shared/scripts/start-lab.py 7.1 --apply solution
```

### Step 9. Validate
```
python run.py
```
Expected: `PASS`. Prove the whole sequence from the repository root:
```
python -m pytest -q "tests/test_lab_sequences.py::test_lab_sequence[7.1]"
```

## Expected Results
| Stage | Status |
|---|---|
| Starter | FAIL |
| Solution | PASS |
| Break it safely | FAIL (approval-not-bound) |
| Remediated | PASS |

## Evidence
The matrix and the case results. The manifest lists a SHA-256 hash for each file.

## Common Problems
- A case that returns `hold` has not failed. Holding is the correct outcome when nobody has decided.

## Security Considerations
The approver must not be the requester. The lab checks this for the agent. You must check it for people.

## Enterprise Application
Take the matrix to the business owner first. They usually want less automation than the engineers expect.

## Production Considerations
This is a simulator. In production the wait belongs in a workflow that can outlive the agent session, and the approver signs in before deciding.

## Cleanup
Delete `workspace/lab-7.1`. No cloud resources are created.

## Further Challenge
Add a tool with high impact that is reversible within ten minutes. Argue for its level.

---
Validation status: LOCALLY VALIDATED (pytest, 2026-12-31)
