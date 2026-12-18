# Program charter: Columbia Basin AI Campus

| | |
|---|---|
| Program | Columbia Basin AI Campus: 150 MW liquid-cooled GPU cluster |
| Sponsor | Chief Operating Officer |
| Program manager | [name] |
| Approved | Month 0 (v1.0); revised month 1 after the interconnect study (v1.1) |
| Version | 1.1 |

## Objective

Deliver a usable 150 MW GPU cluster to the anchor AI customer on the Columbia Basin site, with the facility, the compute, and the operations team ready together.

*See [00_the_problem.md](00_the_problem.md) for the situation and [01_assumptions_and_arithmetic.md](01_assumptions_and_arithmetic.md) for every number used here.*

*v1.1 note.* The interconnect study received in month 1 makes the month 24 date for full capacity unachievable on this site. This charter is revised to deliver phase one (about 52 MW IT, about 31,000 accelerators) as a usable cluster committed at month 21.5, and to carry the decision on the balance to leadership through the [decision memo](04_decision_memo.md). The month 24 objective is retained in the contract until the renegotiation concludes.

## Success criteria

1. Phase one usable cluster accepted by the customer by month 21.5 (internal target month 20.3): facility commissioned, accelerators installed, fabric validated, burn-in complete, customer training job running at scale.
2. Leadership decision on the balance of capacity made by month 2 and the chosen option executing by month 6.
3. Operations team able to run liquid cooling and a large cluster without the operations partner by month 32.
4. No safety incident in construction, commissioning, or bring-up.
5. Utility relationship managed as a program track with its own milestones, not as a procurement line.

## Scope

**In scope.** Site works, shell, electrical rooms, 60 MW of electrical plant and liquid cooling plant for phase one. GPU allocation, procurement, and installation for phase one. Back-end and front-end network fabric. Cluster bring-up and burn-in. Operations partner contract and crew training. Utility co-funding and interconnect workstream. Permitting and community engagement. Design and long-lead procurement for phase two, paced to the utility.

**Out of scope.** The customer's software stack above the cluster scheduler. Any second site (Option C in the decision memo) unless leadership selects it. Water right pursuit beyond the application; dry cooling is the fallback if it is denied.

## Tracks

| Track | Lead | Scope |
|---|---|---|
| Utility and power | PM, with the utility account manager | Interconnect agreement, substation co-funding, energization milestones, load forecasting |
| Facility | VP Infrastructure | Design, permits, construction, electrical and mechanical plant, Level 1 to 5 commissioning |
| Compute | Director of Platform Engineering | GPU allocation and delivery, network fabric, rack integration, bring-up, burn-in, cluster acceptance |
| Procurement | Head of Procurement | Long-lead register, framework agreements, allocation negotiations, second sourcing |
| Operations readiness | Director of Facilities Operations | Operations partner, crew hiring and training, procedures, spares, handoff |
| Customer and commercial | AI customer account lead, CFO | Renegotiation, penalty exposure, acceptance definition, bridge option readiness |

## Constraints

- Power: 60 MW facility at month 18, the remaining 112.5 MW facility not before month 36. The utility owns that schedule.
- Electrical equipment lead times exceed the phase one schedule if ordered after design freeze.
- GPU allocation is constrained and lead times are long; the compute chain is a critical path in its own right.
- Operations: Cascadia has never run liquid cooling at scale or a cluster of this size.
- Water: a new water right is uncertain; dry cooling is certain and costs about ten points of PUE.
- Capital: leadership is wary of self-build after Hillsboro.
- Contract: penalties from month 27; the customer will learn about the interconnect study whether or not Cascadia tells them.

## Governance

| Forum | Cadence | Purpose |
|---|---|---|
| Program review | Weekly | All track leads. Milestones, long-lead register, risks, decisions needed |
| Utility executive review | Monthly, weekly near energization | COO, utility executive sponsor, PM |
| Customer steering | Biweekly | Account lead, customer program lead, PM. Renegotiation, acceptance definition, bring-up coordination |
| Sponsor review | Biweekly until the decision; monthly after | COO, CFO, PM |
| Change control board | Weekly | Baseline changes across any track |

## Decision rights

- The PM decides sequencing, buffer use, and track integration.
- Track leads decide within their track's baseline.
- The COO decides option selection, scope, and any change to the phase one date.
- The CFO decides capital commitments and penalty-versus-concession tradeoffs.
- The customer decides acceptance against the agreed definition of usable.

## Decisions already made at v1.1

| Decision | Choice | Reasoning |
|---|---|---|
| Order switchgear and transformers before the option is chosen | Yes, in month 2, under cancellation terms | At 80 to 120 week lead times, equipment ordered after design freeze cannot land for month 18. The cost of cancelling is bounded; the cost of waiting is the only firm date in the program. |
| Place the GPU allocation request before the option is chosen | Yes, in month 2, for the phase one quantity | Allocation lead times and the compute chain is as long as the facility chain. Phase one quantity is needed under every option. |
| Dry cooling or pursue the water right | Design for evaporative towers at PUE 1.15, the figure every number in this case uses, and pursue the water right. Keep dry cooling as the fallback. | Towers deliver about 4 MW more IT on the same 60 MW, and power is the binding constraint. Size phase one electrical for PUE 1.25 so the fallback still works. |
| Operations partner | Contract for year one under every option | A crew's first liquid cooling deployment and first large cluster should not be 150 MW of someone else's accelerators. |
| Tell the customer about the interconnect study | Immediately, jointly with the account lead | Their leverage grows the longer they are not told. |

**NOTE:** You should verify current lead times for accuracy.
