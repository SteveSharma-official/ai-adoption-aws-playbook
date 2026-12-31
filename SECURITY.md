# Security Policy

## Synthetic data only
This repository must never contain real tenant exports, personal information, credentials, tokens or customer, contract, clinical or code data. Corrindale Freight is fictional. Never commit an AWS access key, a session token or a Bedrock API key.

## Intentionally insecure material
Files under `lab-changes/` marked INTENTIONALLY INSECURE exist to be detected by the lab. Do not copy any of this material into a real environment.

## Cloud steps
No lab in this release calls AWS. Any optional cloud step belongs in a sandbox account with a budget, and is marked CLOUD VALIDATION REQUIRED until someone has run it.

## Reporting a vulnerability
Report suspected vulnerabilities in the lab code privately through GitHub's private vulnerability reporting for this repository. Do not open a public issue for a vulnerability.
