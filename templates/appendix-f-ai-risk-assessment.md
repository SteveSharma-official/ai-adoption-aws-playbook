# Appendix F: AI Risk Assessment

From Chapter 8. The names come from the OWASP Top 10 for Agentic Applications for 2026. The last column is the one that matters. If you can’t fill it in, you have an intention and not a control.

| Threat | A control that works on the action | Prove it by |
|---|---|---|
| ASI01 Agent Goal Hijack | A gateway and an approval gate behind the agent | Hiding an instruction in an alert |
| ASI02 Tool Misuse and Exploitation | An allow-list with limits on each value | Calling a tool that is not listed |
| ASI03 Identity and Privilege Abuse | One role each, with a permissions boundary | Asking the role for something it must not have |
| ASI04 Agentic Supply Chain Vulnerabilities | An approved list of tools, models and connectors | Trying to add one that is not on it |
| ASI05 Unexpected Code Execution | No code tool, or an isolated one with no way out | Asking it to run a command |
| ASI06 Memory and Context Poisoning | Memory off, or cleared and owned | Planting a false fact, then starting again |
| ASI07 Insecure Inter-Agent Communication | An identity for every agent, and no shared roles | Calling one agent while claiming to be another |
| ASI08 Cascading Failures | A step cap, a token alarm and a shutdown | Making a lookup fail for an hour |
| ASI09 Human-Agent Trust Exploitation | An approval tied to one exact action | Changing the action after it is approved |
| ASI10 Rogue Agents | A register, a quiet alarm and an owner | Asking who owns each running role |
