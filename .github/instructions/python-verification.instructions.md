---
name: Python verification instructions
description: Run the math-notes Python verification scripts from Windows using WSLc.
applyTo: "docs/books/微分幾何入門/python/**/*.py"
---
# Python verification instructions

- When verifying a Python script in this directory from Windows, use PowerShell from the repository root and run it through `wslc\Run-PythonWithWslc.ps1`. Do not invoke `python` directly from Windows.
- Follow the script's command in `docs/books/微分幾何入門/python/README.adoc` when it is listed there. For example:

```powershell
.\wslc\Run-PythonWithWslc.ps1 docs\books\微分幾何入門\python\chap02_3_4_ex02_23.py
```

- For scripts not listed in the README, use the same command with the path to the target script relative to the repository root.
- Check the command's exit status and output; report failures rather than treating an unsuccessful run as verified.
