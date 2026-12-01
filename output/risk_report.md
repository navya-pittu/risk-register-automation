# Risk Register Report
_Generated 2026-12-01 · 19 risks assessed_

## Executive summary
- **13 of 19** risks are rated Critical or High before treatment.
- After planned treatments, **13** of those drop to Medium or Low.
- Average risk score falls from **14.4** to **4.9** (out of 25).
- Data-quality review found **0 error(s)** and **2 warning(s)** that need follow-up.

## Risk profile
| Rating | Inherent | Residual |
|---|---|---|
| 🔴 Critical | 5 | 0 |
| 🟠 High | 8 | 0 |
| 🟡 Medium | 6 | 11 |
| 🟢 Low | 0 | 8 |

![Inherent vs residual heat maps](heatmap.png)

![Risks by rating](ratings.png)

## Treatment strategy
| Treatment | Risks |
|---|---|
| Accept | 1 |
| Mitigate | 17 |
| Transfer | 1 |

## Top risks (by inherent score)
| ID | Risk | Inherent | Residual | Reduction | Owner | Due | Status |
|---|---|---|---|---|---|---|---|
| R-01 | Phishing leads to credential compromise | 🔴 20 | 🟡 6 | 70% | IT Security Manager | 2027-02-28 | In Progress |
| R-02 | MFA not enforced on remote access VPN | 🔴 20 | 🟡 5 | 75% | Network Engineer | 2027-01-15 | In Progress |
| R-03 | Ransomware encrypts EHR servers | 🔴 20 | 🟡 8 | 60% | IT Security Manager | 2027-03-31 | Open |
| R-04 | Backups not tested or immutable | 🔴 20 | 🟢 4 | 80% | Infrastructure Lead | 2027-02-15 | In Progress |
| R-05 | No centralized security monitoring | 🔴 20 | 🟡 6 | 70% | IT Security Manager | 2027-04-30 | Open |
| R-06 | Excessive privileged accounts | 🟠 16 | 🟡 6 | 62% | IAM Analyst | 2027-01-31 | In Progress |
| R-07 | Terminated users not deprovisioned promptly | 🟠 16 | 🟢 4 | 75% | IAM Analyst | 2026-11-15 | In Progress |
| R-08 | Unpatched internet-facing systems | 🟠 16 | 🟡 6 | 62% | Infrastructure Lead | 2027-01-31 | Open |
| R-10 | Unencrypted laptops containing PHI | 🟠 16 | 🟢 2 | 88% | Desktop Support Lead | 2026-12-31 | In Progress |
| R-11 | No tested incident response plan | 🟠 16 | 🟡 6 | 62% | CISO | 2027-02-28 | Open |

## Items needing attention
| Risk | Severity | Check | Detail |
|---|---|---|---|
| R-07 | Warning | Overdue | Due 2026-11-15 — 16 days overdue |
| R-19 | Warning | Overdue | Due 2026-10-31 — 31 days overdue |

## Full register
| ID | Risk | Category | Treatment | Control reference | Inherent | Residual |
|---|---|---|---|---|---|---|
| R-01 | Phishing leads to credential compromise | Identity & Access | Mitigate | ISO A.5.17 / 800-53 IA-2(1) | 20 (Critical) | 6 (Medium) |
| R-02 | MFA not enforced on remote access VPN | Identity & Access | Mitigate | ISO A.8.5 / 800-53 IA-2 | 20 (Critical) | 5 (Medium) |
| R-03 | Ransomware encrypts EHR servers | Malware | Mitigate | ISO A.8.7 / 800-53 SI-3 | 20 (Critical) | 8 (Medium) |
| R-04 | Backups not tested or immutable | Resilience | Mitigate | ISO A.8.13 / 800-53 CP-9 | 20 (Critical) | 4 (Low) |
| R-05 | No centralized security monitoring | Detection | Mitigate | ISO A.8.16 / 800-53 SI-4 | 20 (Critical) | 6 (Medium) |
| R-06 | Excessive privileged accounts | Identity & Access | Mitigate | ISO A.8.2 / 800-53 AC-6 | 16 (High) | 6 (Medium) |
| R-07 | Terminated users not deprovisioned promptly | Identity & Access | Mitigate | ISO A.5.18 / 800-53 AC-2 | 16 (High) | 4 (Low) |
| R-08 | Unpatched internet-facing systems | Vulnerability Mgmt | Mitigate | ISO A.8.8 / 800-53 RA-5 | 16 (High) | 6 (Medium) |
| R-09 | Third-party billing vendor breach | Third Party | Transfer | ISO A.5.19 / 800-53 SR-6 | 15 (High) | 6 (Medium) |
| R-10 | Unencrypted laptops containing PHI | Data Protection | Mitigate | ISO A.8.24 / 800-53 SC-28 | 16 (High) | 2 (Low) |
| R-11 | No tested incident response plan | Response | Mitigate | ISO A.5.24 / 800-53 IR-8 | 16 (High) | 6 (Medium) |
| R-12 | Flat network allows lateral movement | Network | Mitigate | ISO A.8.22 / 800-53 SC-7 | 16 (High) | 6 (Medium) |
| R-13 | Medical IoT devices on legacy OS | Network | Mitigate | ISO A.8.20 / 800-53 SC-7 | 15 (High) | 6 (Medium) |
| R-14 | Incomplete asset inventory | Governance | Mitigate | ISO A.5.9 / 800-53 CM-8 | 9 (Medium) | 4 (Low) |
| R-15 | Low security awareness among staff | People | Mitigate | ISO A.6.3 / 800-53 AT-2 | 9 (Medium) | 4 (Low) |
| R-16 | Audit logs not retained for 6 years | Compliance | Mitigate | HIPAA 164.316(b)(2) / 800-53 AU-11 | 9 (Medium) | 2 (Low) |
| R-17 | Legacy fax server end-of-life | Technology | Accept | ISO A.8.8 / 800-53 SA-22 | 6 (Medium) | 6 (Medium) |
| R-18 | Physical access to network closets | Physical | Mitigate | ISO A.7.2 / 800-53 PE-3 | 6 (Medium) | 2 (Low) |
| R-19 | Security policies outdated (>3 years) | Governance | Mitigate | ISO A.5.1 / 800-53 PL-1 | 9 (Medium) | 4 (Low) |

---
_Scoring: likelihood × impact on a 5×5 matrix. Critical 20–25 · High 10–19 · Medium 5–9 · Low 1–4._
