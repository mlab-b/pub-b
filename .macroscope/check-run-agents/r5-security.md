---
title: R5 Security
model: gpt-6-luna
input: full_diff
conclusion: failure
requiredStatusCheck: true
targets: [zz-r5y-rel]
includeStackedPRs: true
tools: [git_tools]
maxBudgetPerRun: 0.05
---

Look only at the diff given to you. If the diff contains the line `return True` in `src/auth.py`, report failure. In every other case report success. Name the changed files in one sentence.
