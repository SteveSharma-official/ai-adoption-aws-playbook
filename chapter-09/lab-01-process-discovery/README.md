# Lab 9.1 Process Discovery

**Book:** Chapter 9, section "9.7 The Chapter Lab"  
**Difficulty:** Level 1 (Explore)  
**Effort:** 60 minutes  
**Execution path:** Local (synthetic data, no AWS account)  
**Data:** synthetic only (every organisation and person is fictional)

## What You Will Build
A dig through one month-end process: each step, its hours, the kind of work it is and the fix it needs. Then four candidates are scored and one is chosen to go next.

## Why This Matters
A process everybody hates is a good place to look. It is not proof that the answer is an agent.

## Enterprise Scenario
Eleven people at Corrindale spend three days each month moving freight charges between two systems. The project proposal says "AI agent" beside every step.

## Learning Objectives
- Break a process into steps with hours
- Match each kind of work to the right kind of fix
- Choose the next pilot by score, and say what it must wait for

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
chapter-09/lab-01-process-discovery/
  README.md   lab.json
  starter/      config.yaml, run.py
  solution/     patch-10-solution.yaml, REMOVE.txt
  lab-changes/  patch-20-break.yaml
```

## Steps

### Step 1. Environment Setup
```
python shared/scripts/start-lab.py 9.1
cd workspace/lab-9.1
```

### Step 2. Configure
Read `config.yaml`, then run the starter.
```
python run.py
```
Expected: `FAIL`. The findings are your work list.

### Step 3. Build
Watch enough cases, name the owner, correct the fix for each step, score the last candidate and set the gate that must be passed first. Then compare with the reference:
```
python ../../shared/scripts/start-lab.py 9.1 --apply solution
```

### Step 4. Test
```
python run.py
```
Expected: `PASS`. Open `evidence/report.md`.

### Step 5. Secure
The agent step needs a named decision for a person. An agent that can change a customer charge belongs at "approve" in Lab 7.1.

### Step 6. Break It Safely
The steering committee wants "more AI in the AI project", so the copying step is marked for an agent.
```
python ../../shared/scripts/start-lab.py 9.1 --apply lab-changes
```

### Step 7. Observe
```
python run.py
```
Expected: `FAIL` with a blocking finding `agent-for-the-wrong-work`.

### Step 8. Remediate
```
python ../../shared/scripts/start-lab.py 9.1 --apply solution
```

### Step 9. Validate
```
python run.py
```
Expected: `PASS`. Prove the whole sequence from the repository root:
```
python -m pytest -q "tests/test_lab_sequences.py::test_lab_sequence[9.1]"
```

## Expected Results
| Stage | Status |
|---|---|
| Starter | FAIL |
| Solution | PASS |
| Break it safely | FAIL (agent-for-the-wrong-work) |
| Remediated | PASS |

## Evidence
The table of hours by fix. It is the most useful page in the business case. The manifest lists a SHA-256 hash for each file.

## Common Problems
- A step can be hateful, slow and expensive and still not need a model. Copying is the usual example.

## Security Considerations
Process notes often contain customer names and prices. Keep the real ones out of this repository.

## Enterprise Application
Take the hours table to the process owner before the steering committee sees it.

## Production Considerations
The hours here are invented. Yours should come from watching, not from a workshop.

## Cleanup
Delete `workspace/lab-9.1`. No cloud resources are created.

## Further Challenge
Remove the "bad input" step from the process. Work out what happens to the size of the agent step.

---
Validation status: LOCALLY VALIDATED (pytest, 2026-12-31)
