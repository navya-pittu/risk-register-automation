# Risk Register Automation

Python tool that turns a risk register spreadsheet (CSV) into an audit-ready risk report:
scores every risk on a 5×5 likelihood × impact matrix, checks the register for governance
gaps, and generates before/after heat maps and a Markdown report for leadership.

> Sample data is the 19-risk register from my
> [NIST CSF 2.0 gap assessment of Northbridge Home Health](https://github.com/navya-pittu/nist-csf-2.0-gap-assessment-healthcare),
> a fictional home health provider. The tool's ratings match the workbook exactly.

![Current vs target residual risk heat maps](output/heatmap.png)

## Why I built it
Risk registers are usually maintained by hand in Excel, so scores go stale, owners go missing
and due dates slip without anyone noticing. This tool automates the checks a risk committee
or auditor would do and produces the same report every time.

## What it does
| Step | Details |
|---|---|
| **Scores** | Current and target residual risk = likelihood × impact (1–25). Low 1–5 · Medium 6–11 · High 12–19 · Critical 20–25. Risk appetite: residual score 11 or lower |
| **Validates** | Missing owners, overdue due dates, duplicate IDs, invalid ratings, residual risk higher than current, treatments that still leave risk above appetite, high risks *accepted* without sign-off |
| **Visualizes** | Side-by-side inherent vs residual heat maps; bar chart of risks by rating |
| **Reports** | `risk_report.md` with an executive summary, top 10 risks, treatment mix and an action list |

## Results on the sample register
- 13 of 19 risks are Critical or High today, and all 13 drop to Medium or Low after treatment.
- The average risk score falls from **12.7 to 5.3**.
- As of December 1, 2026 the register is clean: every risk has an owner, a valid treatment and a future due date.
- Running it as of March 15, 2027 (`--as-of 2027-03-15`) flags **6 overdue remediation items** (R-01, R-02, R-09, R-11, R-14, R-19), which is the kind of slippage a risk committee needs to see.

See the full generated report: [`output/risk_report.md`](output/risk_report.md)

## Run it
```bash
pip install -r requirements.txt
python -m riskreg data/sample_risk_register.csv --out output --as-of 2026-12-01
python -m pytest            # 24 unit tests
```
Use your own register by matching the column headers in `data/sample_risk_register.csv`.

## Project structure
```
riskreg/scoring.py    5×5 scoring and rating bands
riskreg/validate.py   governance and data-quality checks
riskreg/charts.py     heat maps and charts (matplotlib)
riskreg/report.py     Markdown report builder
riskreg/__main__.py   command-line interface
tests/                pytest unit tests
```

## Frameworks
NIST CSF 2.0 (ID.RA, GV.RM) · ISO/IEC 27001:2022 clause 6.1 · HIPAA Security Rule 164.308(a)(1)(ii)(A)–(B)

## Skills demonstrated
Risk assessment · risk treatment · governance reporting · Python (pandas, matplotlib) · automated testing
