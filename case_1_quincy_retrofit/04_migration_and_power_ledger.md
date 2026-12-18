# Case 1: Migration and the power ledger

*The joint workstream with the customer. This is the document I would not have written if I had treated the retrofit as a facilities job with a handover at the end.*

## Why there is a joint workstream at all

The customer is replacing 1,200 racks of 10 kW hardware with 400 racks of 30 kW hardware. Split the work the obvious way and you get: Cascadia converts pods, the customer deploys into them. That split does not survive contact with the power ledger.

The hall is at its 6 MW cap today. Every kilowatt is committed to the customer's existing hardware. A converted pod needs 600 kW, and there is none free. So the sequence is not "convert, then deploy." It is:

1. Customer retires 60 old racks, freeing 600 kW
2. Cascadia converts one pod, committing that 600 kW
3. Customer deploys new hardware into the pod
4. Repeat, 10 times per hall

Neither organization can move without the other, every single week, for ten weeks per hall. That is a joint workstream whether or not anyone calls it one.

## Wave 0: the step with nowhere to go

Steps 2 through 10 are self-sustaining. The customer retires hardware whose workload has somewhere to land, because the previous pod is live. **The first step is different: there is no converted pod to migrate into.**

Wave 0 is therefore a pure consolidation on the customer's side. The existing racks average 10 kW, and many are well under that; the customer consolidates workloads onto the remaining racks to empty 60 of them. No new capacity is involved. It is housekeeping, it is entirely theirs, and **nothing in my program can start until it finishes.**

I put wave 0 on my critical path and track it weekly from kickoff, even though no Cascadia person does any of the work. A program manager who tracks only their own organization's tasks would discover wave 0 at month 3 when the pilot pod has nowhere to go.

## The power ledger

This is the artifact that makes the coupling visible. One hall, first four cycles. The free column is the one everybody watches.

| Step | Old racks | Old kW | New kW | Free kW |
|---|---|---|---|---|
| Start: hall full at 10 kW | 600 | 6,000 | 0 | 0 |
| Customer retires 60 racks (wave 0) | 540 | 5,400 | 0 | 600 |
| Cascadia converts pod 1 | 540 | 5,400 | 600 | 0 |
| Customer retires 60 racks (wave 1) | 480 | 4,800 | 600 | 600 |
| Cascadia converts pod 2 | 480 | 4,800 | 1,200 | 0 |
| Customer retires 60 racks (wave 2) | 420 | 4,200 | 1,200 | 600 |
| Cascadia converts pod 3 | 420 | 4,200 | 1,800 | 0 |
| Customer retires 60 racks (wave 3) | 360 | 3,600 | 1,800 | 600 |
| Cascadia converts pod 4 | 360 | 3,600 | 2,400 | 0 |
| ... | ... | ... | ... | ... |
| End state | 0 | 0 | 6,000 | 0 |

Three things this table is good for:

- **It makes the dependency undeniable.** Free power oscillates between 0 and 600 kW and is never higher. There is no cushion anywhere in the sequence.
- **It is the escalation document.** When the customer is late on a wave, I do not argue about effort or intent. I show the free column sitting at zero and the pod that cannot start.
- **It catches a scope change immediately.** If anyone proposes converting a pod early, or adding a rack to a pod, the ledger goes negative and the proposal fails arithmetic rather than opinion.

## Who does what

| Activity | Owner | Depends on |
|---|---|---|
| Wave 0 consolidation | Customer | Nothing. Starts at kickoff. |
| Retire 60 racks, wave N | Customer | Pod N−1 live and accepting workload |
| Remove racks from the floor | Customer | Retirement complete |
| Convert pod N (electrical window) | Cascadia | Positions physically clear, 600 kW free on the ledger |
| Convert pod N (mechanical window) | Cascadia | Electrical window complete |
| Commission pod N | Cascadia | Both windows complete |
| Deploy hardware into pod N | Customer | Pod accepted |
| Migrate workload into pod N | Customer | Hardware deployed |

The handoff that gets missed is the third row. "Retired" and "physically removed from the floor" are not the same state, and I cannot send an electrician into a pod that still has dead racks bolted into it. The weekly review tracks both separately.

## Governance for the joint part

A weekly **migration sync**, separate from the program review, with Cascadia's facilities lead and the customer's infrastructure lead. One agenda:

1. Ledger position: free kW, old racks remaining, pods live
2. Last week's wave: committed versus retired versus physically cleared
3. Next week's wave: confirmed or at risk
4. Next pod: ready to convert, yes or no

It runs for fifteen minutes when things are going well. It is the first meeting I would protect if the calendar got crowded, because it is the only forum where both halves of the critical path are in the room.

## The risk nobody names in the charter

The customer's retirement rate is a commitment from an organization I do not manage, made by a person whose own leadership may re-prioritize them mid-program. I negotiated 60 racks a week because it matches my throughput, but I have no lever to enforce it beyond the contract and the relationship.

What I do about that:

- **The ledger is shared, not internal.** The customer's lead sees the same table I do, every week, and it shows their name on the step that is blocking.
- **The commitment is in the program charter**, signed by both sponsors, not buried in a project plan.
- **The sensitivity analysis is public.** The customer knows that 50 racks a week still lands the program and 40 does not. That is a far more useful thing for them to know than a demand for 60.
- **Wave 0 is the early warning.** If wave 0 is not complete by month 1.5, I know before the pilot that the 60-rack assumption is wrong, and I re-plan while there is still margin to re-plan with.
