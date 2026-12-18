# What a program manager owns on an infrastructure build

The other fundamentals files describe the facility and the cluster. This one describes the job. Both case folders are organized around these eight ownerships; each artifact in them is one of these made concrete.

## 1. The integrated schedule

Not the construction schedule, not the procurement schedule, not the utility schedule, not the compute schedule: the one plan that shows how they depend on each other. On a data center program the critical path usually runs through things the construction team does not control (utility energization, long-lead electrical equipment, accelerator allocation), so a schedule built from the general contractor's plan alone is wrong from day one.

In practice: a milestone plan with each chain as a track and the dependencies between tracks drawn explicitly. Case 2's [integrated schedule](../case_2_columbia_basin_ai_campus/06_integrated_schedule.md) has three chains and shows where they interlock.

## 2. Long-lead procurement

Transformers, switchgear, generators, chillers, CDUs, accelerators, and network fabric have lead times measured in quarters or years. The PM does not write the purchase orders, but the PM owns the decision about when to place them, which often means ordering before design is final under cancellation terms, and before leadership has chosen between options.

**NOTE:** You should verify current lead times for accuracy.

In practice: a [long-lead register](../case_2_columbia_basin_ai_campus/05_long_lead_register.md) with each item's quoted lead time, required-on-site date, latest order date, and status, reviewed weekly until the last item is on site. Accelerator allocation belongs on it; the vendor's allocation decision, not the PO, is the gate.

## 3. The utility relationship

On a new build the utility controls the critical path and does not report to anyone on the program. Interconnect studies, substation work, and energization dates move on the utility's schedule. The PM's levers are a firm load forecast, co-funding, and an executive relationship.

In practice: a utility track with its own owner and milestones, reviewed at the same cadence as construction, and an [assessment](../case_2_columbia_basin_ai_campus/03_interconnect_assessment.md) written the week the interconnect study lands.

## 4. Commissioning and acceptance

Commissioning is the staged testing that proves the facility does what the design says, from factory acceptance of equipment (Level 1) through integrated systems testing under full simulated load (Level 5). On an AI program it does not end there: the cluster has its own bring-up and burn-in before it is usable. The PM owns the commissioning plan, the test load, the bring-up sequence, and the acceptance criteria agreed with the customer in advance.

In practice: a [commissioning and acceptance plan](../case_1_quincy_retrofit/07_commissioning_and_acceptance.md) that names who signs what, and a definition of usable agreed at charter.

## 5. Operations readiness

A facility is not delivered when it is commissioned; it is delivered when a team can run it. Crew hiring and training, maintenance procedures, spares, runbooks, and the handoff from the build organization to operations are program deliverables. On a first liquid cooling deployment or a first large cluster, operations readiness is a top-three risk, and an operations partner for the first year is a program decision, not a weakness.

## 6. Risk and change control

A living risk register with owners, responses, and escalation triggers, reviewed weekly. A change control process light enough to be used and strict enough to protect the baseline. Inside a live facility, change control extends to every change window: a plan, a rollback, and a go/no-go.

In practice: [Case 1's register](../case_1_quincy_retrofit/06_risk_register.md) with twelve risks and triggers, and its [change window plan](../case_1_quincy_retrofit/05_change_window_plan.md).

## 7. Telling leadership the truth

When the plan cannot close, the PM says so early and brings options with the tradeoffs and the risks each one accepts. A schedule that pretends is worse than no schedule. The deliverable is a [decision memo](../case_2_columbia_basin_ai_campus/04_decision_memo.md), with a decision date and a statement of what happens if no decision is made.

## 8. Closing out

A program that ends without a closeout starts the next program from zero. The closeout records what happened against the plan, which risks fired, what the measurements said against the assumptions, and what the next program should reuse. Both cases here stop at the plan rather than the closeout, so the nearest equivalent is [what I would watch](../case_1_quincy_retrofit/08_what_i_would_watch.md): the metrics that would populate a closeout, named before the program starts.

## Metrics a PM reports, in general

| Metric | Cadence | Purpose |
|---|---|---|
| Milestones hit versus plan, by chain | Weekly | The integrated schedule made visible |
| Long-lead items: ordered, confirmed, received, slip | Weekly until received | The usual critical path |
| Accelerator allocation and delivery status | Weekly from request | The other long-lead chain |
| Utility milestones | Monthly, weekly near energization | The critical path the program does not own |
| Risk register movement: new, fired, closed | Weekly | Shows the register is alive |
| Buffer remaining | Weekly | The honest health signal |
| Commissioning levels and bring-up steps complete | Weekly from commissioning start | Proof, not progress |
| Operations readiness: hired, trained, procedures, spares | Monthly from mid-program | The handoff that gets forgotten |
| Customer-visible incidents (live sites) | Weekly | Zero is the target |
