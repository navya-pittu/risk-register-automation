# Risk Register Automation

Python tool that turns a risk register spreadsheet (CSV) into an audit-ready risk report:
scores every risk on a 5×5 likelihood × impact matrix, checks the register for governance
gaps, and generates before/after heat maps and a Markdown report for leadership.

> Sample data is the 19-risk register from my
> [NIST CSF 2.0 gap assessment of a mock healthcare provider](../nist-csf-2.0-gap-assessment-healthcare).
> The organization is fictional.

![Inherent vs residual heat maps](output/heatmap.png)

## Why I built it
Risk registers are usually maintained by hand in Excel, so scores go stale, owners go missing
and due dates slip without anyone noticing. This tool automates the checks a risk committee
or auditor would do and produces the same report every time.

## What it does
| Step | Details |
|---|---|
| **Scores** | Inherent and residual risk = likelihood × impact (1–25). Critical 20–25 · High 10–19 · Medium 5–9 · Low 1–4 |
| **Validates** | Missing owners, overdue due dates, duplicate IDs, invalid ratings, residual risk higher than inherent, high risks *accepted* without sign-off |
| **Visualizes** | Side-by-side inherent vs residual heat maps; bar chart of risks by rating |
| **Reports** | `risk_report.md` with an executive summary, top 10 risks, treatment mix and an action list |

## Results on the sample register
- 13 of 19 risks were Critical or High before treatment, and all 13 drop to Medium or Low after treatment.
- The average risk score falls from **14.4 to 4.9**.
- 2 overdue remediation items were flagged for follow-up.

See the full generated report: [`output/risk_report.md`](output/risk_report.md)

## Run it
```bash
pip install -r requirements.txt
python -m riskreg data/sample_risk_register.csv --out output --as-of 2026-12-01
python -m pytest            # 22 unit tests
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
NIST CSF 2.0 (ID.RA, GV.RM) · NIST SP 800-30 risk assessment concepts · ISO/IEC 27001:2022 clause 6.1 · HIPAA Security Rule

## Skills demonstrated
Risk assessment · risk treatment · governance reporting · Python (pandas, matplotlib) · automated testing
