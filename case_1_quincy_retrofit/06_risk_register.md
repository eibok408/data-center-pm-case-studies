# Case 1: Risk register

*As of month 0. Reviewed weekly. Likelihood and impact on a three-point scale. Every risk has an owner, a response already in motion, and a trigger that is checked rather than felt.*

| # | Risk | Likelihood | Impact | Owner | Response | Escalation trigger |
|---|---|---|---|---|---|---|
| 1 | A pod takes more than two change windows | Medium | **Critical** | PM | Pilot measures it before 19 pods depend on it. Second crew trained so a re-plan can parallelize. Sensitivity table published to the sponsor at charter. | Pilot pod needs a third window |
| 2 | Customer retirement rate falls below 60 racks/week | Medium | High | PM with customer lead | Rate committed in the charter and co-signed. Power ledger shared weekly. Wave 0 is the early warning. Program still lands at 50/week. | Any wave delivered late, or wave 0 not complete by month 1.5 |
| 3 | Rear-door exchanger delivery slips past week 14 | Medium | High | Head of Procurement | PO placed at charter under cancellation terms. Second vendor qualified by month 1. Pilot can proceed containment-only at reduced density to keep crew training on schedule. | Vendor misses the week 8 ship confirmation |
| 4 | Landlord withdraws or narrows change windows | Medium | High | PM | Written window calendar at M1. Weekly landlord coordination. Margin held at program level. | Any window cancelled by the landlord |
| 5 | Chilled water stubs are not where the as-built drawings say | Low | **Critical** | Director of Facilities Operations | Physically verified during the month-1 baseline, before the pilot and while the exchanger order still allows a quantity change. | Any discrepancy found during baseline |
| 6 | Crew error in a live hall | Medium | High | Director of Facilities Operations | Pilot pod is the training. Two-person rule. Rollback per step. No work on live pods. | Any deviation logged in a window record |
| 7 | Shared mechanical plant cannot reject the added heat at peak summer | Low | High | Director of Facilities Operations | Landlord's written capacity confirmation includes the summer design condition. Pilot runs through at least one hot week. | Pilot inlet temperatures exceed envelope on a warm day |
| 8 | Real rack power exceeds 30 kW under the customer's workload | Medium | Medium | PM | Measured on the pilot with the real workload, not synthetic load alone. Re-plan density before Hall A rollout if exceeded. | Pilot measurement above 28 kW sustained |
| 9 | Scope expands to the 800 freed rack positions | Medium | Medium | COO | Declared out of scope in the charter with the power reasoning written down. New scope goes to a separate business case. | Any stakeholder request to use the space before acceptance |
| 10 | Second crew not ready at month 5 | Medium | High | Director of Facilities Operations | Two crews trained on the pilot rather than one. Hall B start is on the critical path and tracked weekly from month 3.5. | Second crew not signed off by month 4.5 |
| 11 | Retired racks not physically removed from the floor | Medium | Medium | PM with customer lead | "Retired" and "cleared" tracked as separate states in the migration sync. An electrician cannot work a pod with dead racks bolted in. | Any pod where retirement is done but clearance is not |
| 12 | PDU and busway tap-off lead times exceed quotes | Low | Medium | Head of Procurement | Ordered with the exchangers in the charter PO batch. | Vendor misses week 6 ship confirmation |

## How this register is used

- Weekly: each owner updates likelihood, impact, and status. New risks added, closed risks kept for the record.
- A risk whose trigger fires is raised at the next sponsor review, the same week, with a recommendation rather than a question.
- This is not a list of everything that could go wrong. It is the twelve things most likely to move the month 9 date, each with a named person watching a specific signal.

## The two that are the program

Risks 1 and 2 are the throughput assumptions from document 01. Everything else is schedule hygiene by comparison. If I had to brief the sponsor in sixty seconds I would talk about those two, say that the pilot measures both by month 3.5, and say that the program is more exposed to my own crew than to the customer's.
