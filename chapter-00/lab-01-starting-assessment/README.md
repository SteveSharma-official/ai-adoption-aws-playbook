# Lab 0.1 Starting Assessment

**Book:** Chapter 0, section "0.8 The Chapter Lab"  
**Difficulty:** Level 1 (Explore)  
**Effort:** 60 to 90 minutes  
**Execution path:** Local (synthetic data, no AWS account)  
**Data:** synthetic only (every organisation and person is fictional)

## What You Will Build
A one-page starting assessment for one agent: a named owner, a sandbox account, a role written for this agent, a step cap, a log destination outside the account and three mapped risks. The lab also writes the IAM policy document as evidence.

## Why This Matters
Most agents on AWS do not fail because the model is poor. They stall because nobody can say which role the agent assumes, in which account, or who answers for it.

## Enterprise Scenario
Corrindale Freight, a fictional Australian freight company, has a prototype that triages security alerts. It was built in an afternoon and borrowed a role created for an integration in 2021.

## Learning Objectives
- Place one workload in one service and one non-production account
- Replace a borrowed role with a role written for the agent
- Prove the role reads only the resources it needs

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
chapter-00/lab-01-starting-assessment/
  README.md   lab.json
  starter/      config.yaml, run.py
  solution/     patch-10-solution.yaml, REMOVE.txt
  lab-changes/  patch-20-break.yaml
```

## Steps

### Step 1. Environment Setup
```
python shared/scripts/start-lab.py 0.1
cd workspace/lab-0.1
```

### Step 2. Configure
Read `config.yaml`, then run the starter.
```
python run.py
```
Expected: `FAIL`. The findings are your work list.

### Step 3. Build
Replace the borrowed role with three read-only statements, move the build to the sandbox account, name the owner, and add the boundary, step cap, log destination and risks. Then compare with the reference:
```
python ../../shared/scripts/start-lab.py 0.1 --apply solution
```

### Step 4. Test
```
python run.py
```
Expected: `PASS`. Open `evidence/report.md`.

### Step 5. Secure
Open `evidence/agent-role-policy.json`. Read every action aloud. If you cannot say why the agent needs it, remove it.

### Step 6. Break It Safely
A colleague attaches the AWS managed policy `AmazonS3ReadOnlyAccess` so that "the demo stops failing".
```
python ../../shared/scripts/start-lab.py 0.1 --apply lab-changes
```

### Step 7. Observe
```
python run.py
```
Expected: `FAIL` with a blocking finding `broad-managed-policy`.

### Step 8. Remediate
```
python ../../shared/scripts/start-lab.py 0.1 --apply solution
```

### Step 9. Validate
```
python run.py
```
Expected: `PASS`. Prove the whole sequence from the repository root:
```
python -m pytest -q "tests/test_lab_sequences.py::test_lab_sequence[0.1]"
```

## Expected Results
| Stage | Status |
|---|---|
| Starter | FAIL |
| Solution | PASS |
| Break it safely | FAIL (broad-managed-policy) |
| Remediated | PASS |

## Evidence
`report.md`, `result.json`, `agent-role-policy.json` and the manifest. The manifest lists a SHA-256 hash for each file.

## Common Problems
- `glue:GetTables` or similar list actions may only support `"*"` as a resource. Record the reason in `reason_for_star`; the lab accepts a star with a reason, not a star by default.

## Security Considerations
The account numbers are AWS documentation placeholders. A geographic inference profile needs permission on the profile and on the model in each Region it can route to, which is why the Bedrock statement lists three ARNs. Never paste a policy containing real account numbers into a public repository.

## Enterprise Application
Repeat the assessment for every agent already running in your estate. The ones you cannot complete are your first findings.

## Production Considerations
A permissions boundary limits what a role can be given. It does not grant anything. Production also needs service control policies, covered in Chapter 8.

## Cleanup
Delete `workspace/lab-0.1`. No cloud resources are created.

## Further Challenge
Optional cloud step: in a sandbox account, run `aws accessanalyzer validate-policy --policy-type IDENTITY_POLICY --policy-document file://evidence/agent-role-policy.json`. It checks the document and creates nothing. Status: CLOUD VALIDATION REQUIRED.

---
Validation status: LOCALLY VALIDATED (pytest, 2026-12-31)
