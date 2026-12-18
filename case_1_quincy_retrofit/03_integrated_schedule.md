# Case 1: Integrated schedule

*As of month 0. Organized by track so the dependencies between Cascadia and the customer are visible. All durations derive from [01_assumptions_and_arithmetic.md](01_assumptions_and_arithmetic.md).*

## Milestones

| Milestone | Month | Track | Depends on |
|---|---|---|---|
| M0 Charter approved; long-lead POs placed | 0 | Procurement | Landlord's written confirmation of plant capacity and chilled water stubs |
| M1 Change window calendar agreed | 0.5 | Landlord | M0 |
| M2 Halls baselined (power, airflow, temperatures by pod) | 1 | Facilities | None |
| M3 Customer wave 0 complete: 60 positions clear in Hall A | 1.5 | **Customer** | Nothing on Cascadia's side. **Gates everything.** |
| M4 Rear-door exchangers delivered (pilot batch) | 2.5 | Procurement | M0; 10 to 14 week lead **[critical path]** |
| M5 Pilot pod converted | 3 | Conversion | M1, M3, M4 |
| M6 Pilot passes 14-day load test; A1 measured | 3.5 | Commissioning | M5 |
| M7 Playbook v1; crew signed off | 3.5 | Operations readiness | M6 |
| M8 Hall A complete (9 remaining pods) | 5.6 | Conversion | M7; one pod per week |
| M9 Second crew trained; Hall B starts | 5.0 | Operations readiness | M7 |
| M10 Hall B complete (10 pods) | 7.3 | Conversion | M9 **[sets the date]** |
| M11 Integrated full-load test, both halls | 7.8 | Commissioning | M8, M10 |
| M12 Maintenance plan updated, crews trained | 8.0 | Operations readiness | M7, M11 |
| M13 Customer acceptance | 8.2 | Customer | M11, M12 |

## Phases

| Phase | Months | Activities | Exit criterion |
|---|---|---|---|
| 0. Mobilize | 0 to 1.5 | Plant capacity and chilled water stubs confirmed in writing, including the summer design condition. Halls baselined. Long-lead POs placed. Window calendar agreed. Customer runs wave 0. | M0 to M3 |
| 1. Pilot pod | 1.5 to 3.5 | One pod in Hall A converted: electrical window, mechanical window, commissioning. 48 hours under synthetic load, then 14 days of the customer's real workload. Windows per pod measured. | M6, M7 |
| 2. Hall A | 3.5 to 5.6 | Nine remaining pods at one per week, paced against the customer's waves. | M8 |
| 3. Hall B | 5.0 to 7.3 | Ten pods at one per week with the second crew, overlapping Hall A's tail. | M10 |
| 4. Test and handover | 7.3 to 8.2 | Integrated full-load test. Maintenance plan. Crew sign-off. Customer acceptance. | M13 |

## Critical path

Two chains, and they converge at the pilot:

1. **Equipment.** Purchase order at month 0 → exchanger delivery at month 2.5 → pilot pod. At 10 to 14 weeks, a delivery at the long end, about month 3.2, pushes the pilot past month 3.5 and the whole program with it. This is why the PO is placed at charter under terms that allow a quantity change.
2. **Customer wave 0.** Kickoff → consolidation → 60 positions physically clear at month 1.5. No Cascadia person does any of this work and it still gates the pilot. It is on my schedule and in my weekly review for that reason alone.

After the pilot, the pace is set by whichever is slower: my windows or the customer's waves. At the assumed rates they are identical at one pod per week.

**Hall B sets the program date**, not Hall A. It starts later and runs the full ten pods. Anything that delays the second crew delays the program one for one.

## Margin

```
Hall B complete                 M7.3
Test and handover              +0.9
Program complete                M8.2
Commitment                      M9.0
Margin                          0.8 months (about 3.5 weeks)
```

Held at the program level, released only by the PM, reported weekly. The pilot phase carries no margin of its own: a pilot slip consumes program margin directly and visibly, which is intentional.

## What the schedule assumes about the customer

Every pod in phases 2 and 3 assumes the customer has retired 60 racks and physically cleared the positions the week before. Nine waves in Hall A, ten in Hall B, plus wave 0. If the customer's rate drops to 40 racks a week the program lands at month 9.4 and misses. The sensitivity table in document 01 is shared with the customer for exactly this reason.
