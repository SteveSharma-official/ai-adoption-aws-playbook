# Lab 4.1 AWS Decision Ladder

**Book:** Chapter 4, section "4.7 The Chapter Lab"  
**Difficulty:** Level 2 (Build)  
**Effort:** 45 to 60 minutes  
**Execution path:** Local (synthetic data, no AWS account)  
**Data:** synthetic only (every organisation and person is fictional)

## What You Will Build
A decision record that places four workloads on the lowest rung that meets the need, on services a new customer can still buy.

## Why This Matters
Every rung adds cost, ownership and attack surface. And a design can be sound on paper and still rest on a service that is closed to you.

## Enterprise Scenario
A Corrindale engineer has asked for a GPU endpoint to answer depot questions. The alert triage design came from a 2025 tutorial.

## Learning Objectives
- Find the lowest rung from the need, not the preference
- Reject each lower rung in writing before climbing
- Check each service against a dated status file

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
chapter-04/lab-01-decision-ladder/
  README.md   lab.json
  starter/      config.yaml, run.py
  solution/     patch-10-solution.yaml, REMOVE.txt
  lab-changes/  patch-20-break.yaml
```

## Steps

### Step 1. Environment Setup
```
python shared/scripts/start-lab.py 4.1
cd workspace/lab-4.1
```

### Step 2. Configure
Read `config.yaml`, then run the starter.
```
python run.py
```
Expected: `FAIL`. The findings are your work list.

### Step 3. Build
Drop the depot assistant to Buy, move the claims pack to Integrate, move alert triage to AgentCore and collect signatures. Then compare with the reference:
```
python ../../shared/scripts/start-lab.py 4.1 --apply solution
```

### Step 4. Test
```
python run.py
```
Expected: `PASS`. Open `evidence/report.md`.

### Step 5. Secure
Each rung you climb is one more thing security signs for. The signature belongs on the record, not in a chat thread.

### Step 6. Break It Safely
A contractor proposes the original Bedrock Agents service, because the tutorial used it.
```
python ../../shared/scripts/start-lab.py 4.1 --apply lab-changes
```

### Step 7. Observe
```
python run.py
```
Expected: `FAIL` with a blocking finding `service-closed`.

### Step 8. Remediate
```
python ../../shared/scripts/start-lab.py 4.1 --apply solution
```

### Step 9. Validate
```
python run.py
```
Expected: `PASS`. Prove the whole sequence from the repository root:
```
python -m pytest -q "tests/test_lab_sequences.py::test_lab_sequence[4.1]"
```

## Expected Results
| Stage | Status |
|---|---|
| Starter | FAIL |
| Solution | PASS |
| Break it safely | FAIL (service-closed) |
| Remediated | PASS |

## Evidence
The placement table in `report.md`. The manifest lists a SHA-256 hash for each file.

## Common Problems
- `platform-status.yaml` is dated. If a service is missing, check the AWS page and add it with the date.

## Security Considerations
The status file is public information. Your decision record is not.

## Enterprise Application
Make the record a condition of funding. No record, no account.

## Production Considerations
Existing accounts with recent use of a closed service may keep it. Set `account_has_recent_use: true` only if you have checked, and plan the exit anyway.

## Cleanup
Delete `workspace/lab-4.1`. No cloud resources are created.

## Further Challenge
Add a fifth workload with `needs: {own_model_weights: true}`, `rung: build`, `region: ap-southeast-2` and `services: [bedrock-custom-model-import]`. The lab blocks it with `service-not-in-region`. Change the service to `sagemaker-ai-endpoint` and it passes. Then ask who would patch the GPU server on each option.

---
Validation status: LOCALLY VALIDATED (pytest, 2026-12-31)
