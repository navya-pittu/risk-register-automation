# Risk Register Report
_Generated 2026-12-01 · 19 risks assessed_

## Executive summary
- **13 of 19** risks are rated Critical or High today, outside the risk appetite.
- After planned treatments, **13** of those drop to Medium or Low.
- Average risk score falls from **12.7** to **5.3** (out of 25).
- Data-quality review found **0 error(s)** and **0 warning(s)** that need follow-up.

## Risk profile
| Rating | Current | Target residual |
|---|---|---|
| 🔴 Critical | 2 | 0 |
| 🟠 High | 11 | 0 |
| 🟡 Medium | 6 | 9 |
| 🟢 Low | 0 | 10 |

![Inherent vs residual heat maps](heatmap.png)

![Risks by rating](ratings.png)

## Treatment strategy
| Treatment | Risks |
|---|---|
| Accept | 1 |
| Mitigate | 17 |
| Transfer | 1 |

## Top risks (by current score)
| ID | Risk | Current | Target | Reduction | Owner | Due | Status |
|---|---|---|---|---|---|---|---|
| R-01 | Ransomware outage of clinical and business systems | 🔴 20 | 🟡 8 | 60% | IT Director | 2027-02-12 | Open |
| R-02 | Microsoft 365 account takeover via credential phishing | 🔴 20 | 🟡 8 | 60% | IT Director | 2027-01-29 | In progress |
| R-03 | Loss or theft of an unencrypted clinician device | 🟠 16 | 🟢 4 | 75% | IT Operations Manager | 2027-03-31 | In progress |
| R-05 | Exploitation of unpatched or end-of-life systems | 🟠 16 | 🟡 6 | 62% | IT Operations Manager | 2027-04-30 | Open |
| R-06 | Delayed detection of a security breach | 🟠 16 | 🟡 6 | 62% | Security Analyst | 2027-03-31 | Open |
| R-04 | Breach at a business associate holding Northbridge ePHI | 🟠 15 | 🟡 8 | 47% | Procurement Manager (with vCISO) | 2027-05-14 | Open |
| R-08 | Compromise of privileged administrator accounts | 🟠 15 | 🟡 8 | 47% | IT Director | 2027-03-31 | Open |
| R-09 | Ineffective incident response and missed breach-notification deadlines | 🟠 15 | 🟡 6 | 60% | vCISO | 2027-02-26 | Open |
| R-07 | Unauthorized access through orphaned or excessive accounts | 🟠 12 | 🟢 4 | 67% | HR Director (with IT Director) | 2027-04-30 | Open |
| R-10 | Unrecoverable data or prolonged outage after a system failure | 🟠 12 | 🟢 4 | 67% | IT Director | 2027-05-14 | Open |

## Items needing attention
No data-quality or governance issues found. ✅

## Full register
| ID | Risk | Category | Treatment | NIST CSF 2.0 | ISO 27001 | Current | Target |
|---|---|---|---|---|---|---|---|
| R-01 | Ransomware outage of clinical and business systems | Malware / Ransomware | Mitigate | PR.PS, PR.IR, DE.CM, RS.MI, RC.RP | 8.7, 8.13, 8.16, 8.22 | 20 (Critical) | 8 (Medium) |
| R-02 | Microsoft 365 account takeover via credential phishing | Identity & Access | Mitigate | PR.AA, PR.AT, DE.CM | 5.17, 8.5, 6.3 | 20 (Critical) | 8 (Medium) |
| R-03 | Loss or theft of an unencrypted clinician device | Data Protection | Mitigate | ID.AM, PR.DS, PR.PS | 8.1, 8.24, 7.9, 6.7 | 16 (High) | 4 (Low) |
| R-04 | Breach at a business associate holding Northbridge ePHI | Third-Party / Supply Chain | Mitigate | GV.SC | 5.19, 5.20, 5.21, 5.22, 5.23 | 15 (High) | 8 (Medium) |
| R-05 | Exploitation of unpatched or end-of-life systems | Vulnerability Management | Mitigate | ID.RA, PR.PS | 8.8, 8.9, 8.19, 5.7 | 16 (High) | 6 (Medium) |
| R-06 | Delayed detection of a security breach | Detection & Monitoring | Mitigate | DE.CM, DE.AE | 8.15, 8.16, 8.17 | 16 (High) | 6 (Medium) |
| R-07 | Unauthorized access through orphaned or excessive accounts | Identity & Access | Mitigate | PR.AA | 5.15, 5.16, 5.18, 6.5 | 12 (High) | 4 (Low) |
| R-08 | Compromise of privileged administrator accounts | Identity & Access | Mitigate | PR.AA, DE.CM | 8.2, 8.5, 8.18 | 15 (High) | 8 (Medium) |
| R-09 | Ineffective incident response and missed breach-notification deadlines | Incident Response | Mitigate | RS.MA, RS.AN, RS.CO, ID.IM | 5.24, 5.25, 5.26, 5.27, 5.28 | 15 (High) | 6 (Medium) |
| R-10 | Unrecoverable data or prolonged outage after a system failure | Business Continuity / DR | Mitigate | RC.RP, PR.IR | 5.29, 5.30, 8.13, 8.14 | 12 (High) | 4 (Low) |
| R-11 | Business email compromise and fraudulent payment | Fraud / Social Engineering | Mitigate | PR.AT, PR.DS, GV.PO | 5.14, 6.3 | 12 (High) | 4 (Low) |
| R-12 | ePHI shared through unapproved apps and personal devices | Data Protection | Mitigate | PR.DS, GV.PO | 5.10, 5.14, 8.12, 5.34 | 12 (High) | 4 (Low) |
| R-13 | Unmanaged assets missing from inventory | Asset Management | Mitigate | ID.AM | 5.9, 5.12, 8.1 | 9 (Medium) | 4 (Low) |
| R-14 | Weak security governance and outdated HIPAA risk analysis | Governance & Compliance | Mitigate | GV.RR, GV.RM, GV.OV, GV.PO | 5.2, 5.4, 5.35; Clauses 5.1, 6.1, 9.3 | 12 (High) | 4 (Low) |
| R-15 | Workforce snooping in patient records | Insider Threat | Mitigate | DE.CM, PR.AA | 8.15, 8.16, 6.4, 6.6 | 9 (Medium) | 4 (Low) |
| R-16 | Physical access to branch IT equipment and paper records | Physical Security | Mitigate | PR.AA, PR.IR | 7.1, 7.2, 7.7, 7.14 | 6 (Medium) | 2 (Low) |
| R-17 | Misconfigured AWS data-warehouse storage | Cloud Security | Mitigate | PR.PS, DE.CM | 5.23, 8.9, 8.16 | 8 (Medium) | 4 (Low) |
| R-18 | Legacy scheduling app cannot support MFA | Identity & Access | Accept | PR.AA, GV.RM | 5.15, 8.5 | 6 (Medium) | 6 (Medium) |
| R-19 | Cyber-incident costs exceed financial reserves | Financial / Insurance | Transfer | GV.RM, RC.RP | 5.31 | 10 (Medium) | 6 (Medium) |

---
_Scoring: likelihood × impact on a 5×5 matrix. Critical 20–25 · High 12–19 · Medium 6–11 · Low 1–5. Risk appetite: residual score of 11 or lower._
