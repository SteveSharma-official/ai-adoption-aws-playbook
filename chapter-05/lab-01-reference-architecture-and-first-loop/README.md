# Lab 5.1 Reference Architecture and First Loop

**Book:** Chapter 5, section "5.7 The Chapter Lab"  
**Difficulty:** Level 2 (Build)  
**Effort:** 60 to 90 minutes  
**Execution path:** Local (synthetic data, no AWS account)  
**Data:** synthetic only (every organisation and person is fictional)

## What You Will Build
The alert triage architecture written as data: who runs each part, which role sits on each arrow and where the logs go. Then one synthetic alert is walked through it, step by step.

## Why This Matters
A diagram hides its gaps. A file cannot: a missing role is an empty field, and a test can find it.

## Enterprise Scenario
The Corrindale CIO has 48 hours to approve a design with a home-built agent server and a home-built vector store. Two arrows have no role, and two parts share one.

## Learning Objectives
- Separate what AWS runs from what you run
- Put a named role on every arrow
- See a loop stop at the gateway, waiting for a person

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
chapter-05/lab-01-reference-architecture-and-first-loop/
  README.md   lab.json
  starter/      config.yaml, run.py
  solution/     patch-10-solution.yaml, REMOVE.txt
  lab-changes/  patch-20-break.yaml
```

## Steps

### Step 1. Environment Setup
```
python shared/scripts/start-lab.py 5.1
cd workspace/lab-5.1
```

### Step 2. Configure
Read `config.yaml`, then run the starter.
```
python run.py
```
Expected: `FAIL`. The findings are your work list.

### Step 3. Build
Move the agent and the search index to managed services, give every arrow its own role, move the logs to the archive account and set the step cap. Then compare with the reference:
```
python ../../shared/scripts/start-lab.py 5.1 --apply solution
```

### Step 4. Test
```
python run.py
```
Expected: `PASS`. Open `evidence/report.md`.

### Step 5. Secure
Read the connections table. Nothing should lead from the agent to a tool or a data store except through the gateway.

### Step 6. Break It Safely
To shave some latency, a developer connects the agent straight to the asset register.
```
python ../../shared/scripts/start-lab.py 5.1 --apply lab-changes
```

### Step 7. Observe
```
python run.py
```
Expected: `FAIL` with a blocking finding `agent-bypasses-gateway`.

### Step 8. Remediate
```
python ../../shared/scripts/start-lab.py 5.1 --apply solution
```

### Step 9. Validate
```
python run.py
```
Expected: `PASS`. Prove the whole sequence from the repository root:
```
python -m pytest -q "tests/test_lab_sequences.py::test_lab_sequence[5.1]"
```

## Expected Results
| Stage | Status |
|---|---|
| Starter | FAIL |
| Solution | PASS |
| Break it safely | FAIL (agent-bypasses-gateway) |
| Remediated | PASS |

## Evidence
The component, connection and loop tables in `report.md`. The manifest lists a SHA-256 hash for each file.

## Common Problems
- The gateway is not a tool. Its `kind` is `gateway`, and it is the only thing allowed to call tools.

## Security Considerations
An architecture file lists your roles and trust paths. Keep the real one in a private repository.

## Enterprise Application
Ask for this file, not a picture, in every design review.

## Production Considerations
The loop is a simulator with a scripted plan. It shows the order of checks. It does not show how a model behaves or how an AWS service performs.

## Cleanup
Delete `workspace/lab-5.1`. No cloud resources are created.

## Further Challenge
Add a second agent. Decide whether it gets its own gateway, and defend the answer.

---
Validation status: LOCALLY VALIDATED (pytest, 2026-12-31)
