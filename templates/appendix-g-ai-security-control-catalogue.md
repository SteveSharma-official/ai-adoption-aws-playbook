# Appendix G: AI Security Control Catalogue

From Chapters 5 to 8. One line for each control, one person’s name for each line.

| Control | What good looks like | Owner | Last tested |
|---|---|---|---|
| Agent role | Made for this agent. Calls one approved model and one gateway |  |  |
| Permissions boundary | A ceiling the team cannot raise |  |  |
| Organisation policy | Approved Regions only. Nobody but security changes the gateway |  |  |
| Gateway policy | ENFORCE and not LOG_ONLY. Anything not listed is refused |  |  |
| Retrieval | Filtered by the person who is asking, on the server |  |  |
| Storage | S3 Block Public Access on for the whole account |  |  |
| Guardrails | On for every account. Never the only control |  |  |
| Logs | In an account that the agent cannot reach |  |  |
| Limits | Steps, tokens and time, for each run |  |  |
| Exceptions | Each one ends within seven days |  |  |
