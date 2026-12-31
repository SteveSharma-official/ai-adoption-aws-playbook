# Validation Status

| Status | Meaning |
|---|---|
| LOCALLY VALIDATED | Executed on a local machine with the stated versions and passed |
| CLOUD VALIDATION REQUIRED | Needs a real AWS account; not executed |
| EXECUTION VALIDATION REQUIRED | Not yet executed in the stated environment |

## Results on 2026-12-31
Environment: Linux container, Python 3.13.18, pytest 8.4.2, PyYAML 6.0.3. Synthetic data only. All commands in the 20 lab READMEs were run as printed. Windows text handling was simulated on Linux. The labs have not been run on a Windows computer.

| Lab | Local sequence | Optional cloud step | GitHub Actions |
|---|---|---|---|
| 0.1 | LOCALLY VALIDATED | CLOUD VALIDATION REQUIRED (policy validation) | EXECUTION VALIDATION REQUIRED |
| 1.1 | LOCALLY VALIDATED | Not applicable | EXECUTION VALIDATION REQUIRED |
| 2.1 | LOCALLY VALIDATED | Not applicable | EXECUTION VALIDATION REQUIRED |
| 3.1 | LOCALLY VALIDATED | Not applicable | EXECUTION VALIDATION REQUIRED |
| 4.1 | LOCALLY VALIDATED | Not applicable | EXECUTION VALIDATION REQUIRED |
| 5.1 | LOCALLY VALIDATED | Not applicable | EXECUTION VALIDATION REQUIRED |
| 6.1 | LOCALLY VALIDATED | Not applicable | EXECUTION VALIDATION REQUIRED |
| 7.1 | LOCALLY VALIDATED | Not applicable | EXECUTION VALIDATION REQUIRED |
| 8.1 | LOCALLY VALIDATED | CLOUD VALIDATION REQUIRED (IAM policy simulator) | EXECUTION VALIDATION REQUIRED |
| 9.1 | LOCALLY VALIDATED | Not applicable | EXECUTION VALIDATION REQUIRED |
| 10.1 | LOCALLY VALIDATED | Not applicable | EXECUTION VALIDATION REQUIRED |
| 11.1 | LOCALLY VALIDATED | Not applicable | EXECUTION VALIDATION REQUIRED |
| 12.1 | LOCALLY VALIDATED | CLOUD VALIDATION REQUIRED (shutdown drill) | EXECUTION VALIDATION REQUIRED |
| 13.1 | LOCALLY VALIDATED | Not applicable | EXECUTION VALIDATION REQUIRED |
| 14.1 | LOCALLY VALIDATED | Not applicable | EXECUTION VALIDATION REQUIRED |
| 15.1 | LOCALLY VALIDATED | Not applicable | EXECUTION VALIDATION REQUIRED |
| 16.1 | LOCALLY VALIDATED | Not applicable | EXECUTION VALIDATION REQUIRED |
| 17.1 | LOCALLY VALIDATED | Not applicable | EXECUTION VALIDATION REQUIRED |
| 18.1 | LOCALLY VALIDATED | Not applicable | EXECUTION VALIDATION REQUIRED |
| C.1 | LOCALLY VALIDATED | Not applicable | EXECUTION VALIDATION REQUIRED |

The agent loop, the gateway, the access evaluator and the shutdown drill are teaching simulators. They show the order of checks. They do not reproduce the behaviour of an AWS service. The sector labs (13.1 to 16.1) check a design against a simplified set of rules. They have not been reviewed by a lawyer, a clinician or a safety engineer.
