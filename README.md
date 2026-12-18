# 100_days_python_codes
All the 100 days of code from anjela Yu lecture python

## Local credentials

Scripts that need credentials read them from environment variables instead of source-code literals. `.env.example` lists the variable names, but Python does not load that file automatically. Set the variables in your shell before running the relevant script; on Windows PowerShell, use `$env:NAME = "your value"`. Keep real values out of Git. The root `.gitignore` excludes local `.env` files.

The password-manager data files in `Day 29` and `Day 30` are local-only and ignored by Git because they store passwords in plain text.
