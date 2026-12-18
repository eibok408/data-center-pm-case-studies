# Case 1: Program charter

| | |
|---|---|
| Program | Quincy Halls A and B density retrofit, 10 kW to 30 kW per rack |
| Sponsor | Chief Operating Officer |
| Customer sponsor | Customer VP of Infrastructure (co-signs the retirement commitment) |
| Program manager | [name] |
| Version | 1.0, month 0 |

## Objective

Deliver 20 commissioned pods (10 per hall) at 30 kW per rack within nine months, with no customer-visible interruption, so the customer's refreshed fleet is in production on their committed date.

## Success criteria

1. Twenty pods commissioned and accepted, each holding 30 kW per rack with inlet temperatures inside the design envelope for 14 consecutive days.
2. Zero customer-visible incidents attributable to the retrofit.
3. Program complete by month 9.
4. Crew trained and the maintenance plan updated for the new equipment before handover.
5. A playbook the Hillsboro site can reuse.

## Scope

**In scope.** Hot-aisle containment and rear-door heat exchangers in 20 pods. Busway tap-offs and in-row PDUs rated for 30 kW per rack. Commissioning of each pod and an integrated full-load test. Crew training. Maintenance plan update. Joint governance of the migration sequence with the customer.

**Out of scope.** The customer's hardware purchase, installation, and workload migration (their workstream; I govern the interface, not the work). Any use of the 800 freed rack positions. Any change to the utility feed, UPS, or generator plant. Any change to the lease.

**Why the freed space is out of scope.** The retrofit leaves roughly 400 empty positions per hall, and they have no power to serve them: the hall is at its 6 MW cap before and after. Using that space requires buying power from the landlord, which is a separate negotiation with separate economics and a separate business case. Folding it into this program is the single most likely way for this program to miss its date.

## Constraints

- Both halls stay live. No interruption to an operating rack outside an agreed change window.
- The landlord approves every electrical change and controls the windows: two four-hour windows per week per hall.
- Other tenants share the building's mechanical plant; the retrofit cannot degrade their environment.
- The hall is at its power cap. No pod can be converted until the customer has freed 600 kW.
- Capital is approved for the retrofit only.

## The four decisions made before anything is ordered

| Decision | Choice | Reasoning | Cost |
|---|---|---|---|
| Pilot one pod before converting a hall | Yes | A crew that has never installed containment or rear-door exchangers learns on one pod out of twenty, and both throughput assumptions get measured before nineteen pods depend on them | About six weeks of schedule |
| Convert in place, pod by pod, or empty a hall first | In place | The halls are at their power cap with no spare capacity to hold a hall's load elsewhere. In place is the only sequence that keeps 12 MW live | Slower per pod; every window is a live-facility window |
| Rear-door exchangers on every pod or only the densest | Every pod | One cooling model for a crew new to the equipment. Operational simplicity removes more from the risk register than the capital saves | Higher capital |
| Order long-lead equipment before design freeze | Yes, month 0, under cancellation terms | Exchanger delivery gates the pilot and the pilot gates everything. A change order is cheaper than a month of schedule | A bounded cancellation exposure |

## Governance

| Forum | Cadence | Attendees | Purpose |
|---|---|---|---|
| Program review | Weekly | PM, VP Infrastructure, Director of Facilities Operations, Head of Procurement | Schedule, risks, decisions |
| Migration sync | Weekly | PM, Cascadia facilities lead, customer infrastructure lead | Power ledger, waves, next pod readiness |
| Landlord coordination | Weekly | PM, landlord facilities lead | Windows, plant status, tenant issues |
| Change control board | Per window | PM, Director of Facilities Operations, landlord representative | Go/no-go on each window's plan |
| Sponsor review | Monthly | PM, COO, customer sponsor | Margin, budget, escalations |

## Decision rights

- The PM decides sequencing, window content, and margin use.
- The Director of Facilities Operations holds a veto on any window plan on safety or operational grounds.
- The COO decides scope, budget, and any change to the month 9 date.
- The customer owns their retirement rate; the charter records the 60-racks-per-week commitment and both sponsors sign it.
- The landlord's approval is required for every electrical change. That is a constraint, not a decision right the program can override.

## The commitment that makes this program work

The customer commits to retiring 60 racks per week per hall, matched to Cascadia's window throughput of one pod per week per hall. Neither organization carries idle capacity. Neither has an excuse. The consequence, stated here so nobody is surprised by it later, is that the program has no slack on either side: a sustained miss by either party moves the date, and the published sensitivity analysis shows exactly how much.
