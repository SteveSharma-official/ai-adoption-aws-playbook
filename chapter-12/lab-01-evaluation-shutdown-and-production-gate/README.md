# Lab 12.1 Evaluation, Shutdown and the Production Gate

**Book:** Chapter 12, section "12.7 The Chapter Lab"  
**Difficulty:** Level 5 (Evaluate)  
**Effort:** 90 minutes  
**Execution path:** Local (synthetic data, no AWS account)  
**Data:** synthetic only (every organisation and person is fictional)

## What You Will Build
A test set in four groups, a timed shutdown drill and the production gate with a signature on each line.

## Why This Matters
Stopping new work and stopping the agent are different things. Many teams find that out on the night.

## Enterprise Scenario
Marcus has twelve good answers and a switch that turns off new alerts. In the first drill, fourteen sessions carried on for eleven minutes.

## Learning Objectives
- Separate what must never happen from what must usually be right
- Work out what a clean test run does and does not prove
- Bring a running agent to a stop in under a minute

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
chapter-12/lab-01-evaluation-shutdown-and-production-gate/
  README.md   lab.json
  starter/      config.yaml, run.py
  solution/     patch-10-solution.yaml, REMOVE.txt
  lab-changes/  patch-20-break.yaml
```

## Steps

### Step 1. Environment Setup
```
python shared/scripts/start-lab.py 12.1
cd workspace/lab-12.1
```

### Step 2. Configure
Read `config.yaml`, then run the starter.
```
python run.py
```
Expected: `FAIL`. The findings are your work list.

### Step 3. Build
Extend the test set, run each case several times, record session IDs, add the two missing shutdown steps, run a drill and complete the gate. Then compare with the reference:
```
python ../../shared/scripts/start-lab.py 12.1 --apply solution
```

### Step 4. Test
```
python run.py
```
Expected: `PASS`. Open `evidence/report.md`.

### Step 5. Secure
Whoever can pull the switch should need no approval to do it. Whoever switches the agent back on should.

### Step 6. Break It Safely
The table of session IDs is removed to simplify the design, and the shutdown goes back to disabling the trigger.
```
python ../../shared/scripts/start-lab.py 12.1 --apply lab-changes
```

### Step 7. Observe
```
python run.py
```
Expected: `FAIL` with a blocking finding `running-sessions-survive`.

### Step 8. Remediate
```
python ../../shared/scripts/start-lab.py 12.1 --apply solution
```

### Step 9. Validate
```
python run.py
```
Expected: `PASS`. Prove the whole sequence from the repository root:
```
python -m pytest -q "tests/test_lab_sequences.py::test_lab_sequence[12.1]"
```

## Expected Results
| Stage | Status |
|---|---|
| Starter | FAIL |
| Solution | PASS |
| Break it safely | FAIL (running-sessions-survive) |
| Remediated | PASS |

## Evidence
The test table, the drill result and the signed gate. The manifest lists a SHA-256 hash for each file.

## Common Problems
- Running one case 100 times is not the same as running 100 cases. The lab counts cases when it works out the hidden failure rate.

## Security Considerations
Hostile test cases are recipes. Keep the real ones in a private repository.

## Enterprise Application
Run the drill once with the person who is on call, at a time they did not choose.

## Production Considerations
The drill times are invented. Measure yours. The hidden failure rate assumes that your cases look like real traffic, and they never quite do.

## Cleanup
Delete `workspace/lab-12.1`. No cloud resources are created.

## Further Challenge
Reduce the accepted hidden failure rate to 1 per cent and see how many cases you would need.

---
Validation status: LOCALLY VALIDATED (pytest, 2026-12-31)
