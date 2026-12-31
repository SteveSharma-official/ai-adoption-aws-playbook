# Appendix C: Platform Selection Matrix

From Chapters 1, 2 and 4. Start at the bottom rung. Write one sentence for every rung you skip. Service names were correct in December 2026. Check Appendix N before you use them.

| Rung | Choose it when | On AWS | Who runs the machines |
|---|---|---|---|
| Buy | Staff ask questions of company content, and nothing else happens | AWS Quick | AWS |
| Configure | You need answers inside an application you already have | Amazon Bedrock with a managed Knowledge Base | AWS |
| Integrate | It must look something up live, or change something | AgentCore harness and gateway, with Lambda tools | AWS |
| Build | The code or the model has to be yours | AgentCore runtime; Custom Model Import; SageMaker AI endpoint | AWS |
| Host | No managed option fits, and somebody will look after it | GPU instances on EC2 or EKS | You |

**The routing rule comes first.** Put the work where its data and its action already live. If a document, a mailbox or a customer record holds the answer, the right platform may not be AWS at all.
