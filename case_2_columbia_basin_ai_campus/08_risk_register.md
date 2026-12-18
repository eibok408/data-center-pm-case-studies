# Risk register: Columbia Basin AI Campus

*As of month 2, after the decision. Reviewed weekly. Three-point scale. Risks are ordered by what moves the phase one date, then by what moves phase two.*

| # | Risk | Likelihood | Impact | Owner | Response | Trigger to escalate |
|---|---|---|---|---|---|---|
| 1 | Switchgear and transformer delivery exceeds the month 14 need | High | Critical | Head of Procurement | Ordered month 2 under cancellation terms. Vendor allocation from an existing slot pursued. Second vendor quoting. Design adapted to accept either vendor's unit. | No confirmed ship date by month 4 |
| 2 | GPU allocation confirmed late or short | High | Critical | Director of Platform Engineering | Requested month 2 through the integrator and directly. Phase one quantity only. Pilot pod request made separately so training is not gated on the main allocation. | No allocation confirmation by month 4 |
| 3 | Customer rejects the renegotiation and holds to penalties | Medium | Critical | AI customer account lead, CFO | Conversation opened in month 1 before the memo. Option B providers qualified by month 3 with indicative pricing. CFO models penalty versus concession. | No agreement in principle by month 5 |
| 4 | Utility slips the 60 MW past month 18 | Medium | Critical | PM | Co-funding proposal. Firm load forecast. Monthly executive review. Everything downstream (commissioning, bring-up) is sequenced to start the week energization lands. | Any change to the utility's substation schedule |
| 5 | Burn-in runs past twelve weeks | Medium | High | Director of Platform Engineering | Pilot pod rehearses bring-up and node replacement. Vendor on-site support. Spares on site. Four-week program buffer sits here. | Node failure rate above the vendor's guidance in the first two weeks of bring-up |
| 6 | Operations team cannot run liquid cooling or the cluster safely | Medium | High | Director of Facilities Operations | Operations partner for year one. Pilot pod at Hillsboro. Procedures and spares as deliverables. | Crew certification incomplete by month 15 |
| 7 | Fabric design slips because allocation slips, delaying the fabric order | Medium | High | Director of Platform Engineering | Design two candidate topologies against the two likely rack-scale systems so the order can be placed the week allocation confirms. | Allocation unconfirmed at month 5 |
| 8 | Utility slips the balance past month 36 | Medium | High | PM | Co-funding. Option B remains available as a longer bridge. Phase two procurement paced to confirmed utility dates, not planned ones. | Utility substation milestones slip |
| 9 | Water right denied; dry cooling raises power demand beyond the interconnect | Medium | Medium | VP Infrastructure | Dry cooling is the fallback design. Phase one electrical sized for PUE 1.25, so a denial costs about 4 MW of IT in phase one and no redesign. | Water right decision delayed past design freeze, or denied |
| 10 | County hearing imposes conditions that change the design | Medium | Medium | VP Infrastructure | Community engagement from month 1. Noise, traffic, and water plans ready for month 4. | Hearing outcome conditions issued |
| 11 | Bridge colocation capacity unavailable or priced above the penalty | Medium | High | CFO, Head of Procurement | Providers qualified by month 3. Indicative pricing by month 3 so Option B can be compared against penalties with real numbers. | No provider able to commit by month 5 |
| 12 | Procurement team capacity: thin on electrical plant, no direct accelerator vendor relationship | High | Medium | Head of Procurement | Electrical procurement lead added in month 1. Direct vendor engagement opened alongside the integrator. | Any long-lead register item missing its weekly update |
| 13 | Measured rack power under the customer's workload exceeds 120 kW | Low | High | Director of Platform Engineering | Measured on the pilot pod by month 12. If exceeded, phase one rack count re-planned before install. | Pilot pod measurement above 115 kW sustained |
| 14 | Facility Level 5 slips, gating bring-up | Medium | High | VP Infrastructure | Test load ordered by month 14. Commissioning agent engaged by month 10. Bring-up sequenced to start the day L5 signs. | Test load not on site by month 17.5 |

## How this register is read

Risks 1 through 4 are the program. Any one of them firing moves the phase one date, and three of them are controlled by parties outside Cascadia (two vendors and a utility). The register's job is to make sure each has a named owner, a trigger that is checked weekly, and a response that is already in motion rather than planned for later.

Risks 5 and 14 are the ones a facility-led team underweights: the cluster is not usable when the building is commissioned, and the weeks between those two events are where the schedule is most often lost.
