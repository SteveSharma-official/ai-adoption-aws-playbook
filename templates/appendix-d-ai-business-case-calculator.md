# Appendix D: AI Business Case Calculator

From Chapter 3 and Lab 3.1. Work down the lines. If line 9 is less than three times line 8, look for a better process before you look for a cheaper model. Rates here are illustrative and are not AWS prices.

| Line | What to enter | Corrindale example |
|---|---|---|
| 1. Tasks a month | Counted over a normal month | 1,500 |
| 2. Minutes saved on each accepted task | Timed before and after | 12 |
| 3. Share accepted | A guess until the pilot measures it. Say so | 80% |
| 4. Loaded hourly rate | From finance | $90 |
| 5. Tokens | Tokens per task × price × tasks | $287 |
| 6. Platform | Runtime, logs, guardrails, evidence | $400 |
| 7. People | Reading failures, updating tests | $1,760 |
| 8. Full running cost | Lines 5 + 6 + 7 | $2,447 |
| 9. Value of accepted work | Line 1 × line 3 × line 2 ÷ 60 × line 4 | $21,600 |
| 10. Time lost on rejected work | 300 tasks × 3 minutes × line 4 | $1,350 |
| 11. Net value | Line 9 − line 10 − line 8 | $17,803 |
| 12. Cost for each accepted task | Line 8 ÷ accepted tasks | $2.04 |
| 13. The worst night | What does it cost if it is stuck, with your step cap on? | $77. Without a cap, about $1,900 |

This is *time released*. It is not cash unless a budget goes down, and somebody has to agree to that in writing.
