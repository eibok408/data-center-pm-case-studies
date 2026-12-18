# Case 1: Change window plan

*The landlord allows two four-hour windows per week per hall. Those eight hours are the production capacity of the program. Nothing happens in a window that is not on its plan.*

## One pod, two windows

### Window 1: electrical

| Step | Duration | Owner | Rollback |
|---|---|---|---|
| Confirm the pod's 20 positions are clear of live and dead racks | 10 min | Facilities lead | Abort the window |
| De-energize the pod's circuits; lock out, tag out | 20 min | Electrician | Re-energize |
| Install busway tap-offs and in-row PDUs rated for 30 kW per rack | 2 hr 15 min | Electrician, two-person | Reinstall original PDUs, kept on site until the pod is accepted |
| Install hot-aisle containment panels and doors | 45 min | Facilities crew | Remove panels |
| Re-energize; verify voltage and phase at every rack position | 30 min | Electrician | Lock out and investigate |

### Window 2: mechanical

| Step | Duration | Owner | Rollback |
|---|---|---|---|
| Uncap chilled water stubs at 20 positions | 20 min | Mechanical contractor | Re-cap |
| Hang rear-door heat exchangers; connect supply and return | 2 hr | Facilities crew, mechanical contractor | Cap stubs, remove doors; pod runs containment-only at reduced density |
| Leak check at every connection, 30 minutes under pressure | 30 min | Mechanical contractor | Isolate the affected position |
| Verify airflow and inlet temperatures, pod empty | 40 min | Facilities lead | Investigate before loading |
| Hand the pod to commissioning | 10 min | PM | None |

Both windows run close to their four hours. That is the fragile part of the plan, and it is why document 01 treats "two windows per pod" as the assumption most likely to break the schedule.

## Go/no-go, before every window

The change control board confirms:

- The pod's positions are clear, verified physically and on the power ledger
- 600 kW is free on the ledger
- The equipment for this window is on site and inspected
- The crew assigned has completed pilot-pod training
- The rollback for each step is understood and original equipment is available
- No open incident in either hall
- The landlord has no tenant issue that would withdraw the window

Any "no" cancels the window. A cancelled window is logged as lost throughput and the pod sequence shifts. It is never made up by extending a window, because an overrunning window in a live hall is how people get hurt and how tenants get woken up.

## Rules

- Two-person rule for all electrical work.
- No work on a live pod. Retirement and physical clearance happen outside windows, on the customer's side, in the week before.
- A window ends on time. Incomplete work rolls back to the last safe state rather than being left half done.
- Every window produces a short written record: plan, what was done, deviations, rollback used, time used. Those records are what the pilot's measurement comes from.

## Why the sequence is pod by pod

Workloads move only into already-commissioned pods. The pilot pod is the first landing zone; each accepted pod becomes the landing zone for the next wave of retirement. After wave 0, which consolidates workload onto the remaining racks to clear the pilot positions, a position is only emptied when converted capacity exists to receive what was on it.

## Throughput reporting, weekly

Windows planned, used, and lost with reasons. Pods completed and remaining. Customer waves committed, retired, and physically cleared. Projected completion against M8 and M10. Margin remaining.
