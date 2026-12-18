# Case 2: The Columbia Basin AI Campus. The problem

*Cascadia Compute is fictional and so is this program. Every number below is either given by the scenario or derived in* [*01\_assumptions\_and\_arithmetic.md*](01_assumptions_and_arithmetic.md)*.*

## What I am asked to do

Cascadia has signed an anchor AI customer for a 150 MW liquid-cooled GPU cluster on land it owns in the Columbia Basin. The contract defines delivery as a **usable cluster**: accelerators installed, network fabric validated, burn-in complete, and the customer's training job running at scale. Full capacity is due at month 24, with schedule penalties beginning month 27.

I am the program manager. In the kickoff month, the utility's interconnect study lands on my desk.

## What the study says

The utility can energize 60 MW of facility load by month 18. The remainder cannot come before month 36, pending a substation expansion on the utility's own capital schedule. Capacity beyond that is subject to a further study the utility has not started.

Those dates belong to the utility. They depend on its capital plan, its own transformer procurement, and its regulatory approvals. Nothing I do on site moves them.

## What I was handed

|#|Given|Value|Source|
|-|-|-|-|
|G1|Contracted IT load|150 MW|Signed contract|
|G2|Definition of delivered|Usable cluster, not energized halls|Signed contract|
|G3|Contract date|Month 24|Signed contract|
|G4|Penalties begin|Month 27|Signed contract|
|G5|Utility phase one|60 MW facility by month 18|Interconnect study|
|G6|Utility phase two|A further 112.5 MW facility by month 36|Interconnect study|
|G7|Site|Greenfield, owned land, no existing infrastructure|Property records|
|G8|Organizational starting point|Cascadia has never operated liquid cooling at scale, nor a cluster above a few hundred accelerators|[Company brief](../company_brief.md)|

## What I have to figure out

1. **What the contract actually asks for in physical terms**: racks, accelerators, and megawatts of interconnect, which is not the same number as the contracted megawatts.
2. **What phase one actually delivers**, as a share of the contract.
3. **When phase one is genuinely usable**, which is not when the utility energizes it.
4. **How big the gap is and how long it lasts.**
5. **What options exist**, given that none of them close the gap by changing anything inside the program.

Those are answered in order in [01\_assumptions\_and\_arithmetic.md](01_assumptions_and_arithmetic.md).

## The short answer

No plan delivers a usable 150 MW cluster on this site by month 24. The utility can power roughly a third of it by month 18, and that third is not usable until about month 21.5 once commissioning and cluster bring-up are done. The balance is not usable until about month 39.5, which is fifteen and a half months past the contract date and twelve and a half months into penalties.

So my first deliverable is not a schedule. A schedule showing 150 MW at month 24 would be fiction, and a schedule showing month 39.5 without a decision about the intervening period would be incomplete. **The first deliverable is an assessment in week 2 and a decision memo in week 4**, and the two things that cannot wait for that decision are a long-lead purchase order and an accelerator allocation request.

## Why this case exists

Case 1 is a program where the plan closes and the job is to protect it. This one is a program where the plan does not close and the job is to say so, early, with options, to people who do not want to hear it. The second situation is more common at scale and is where a program manager either earns trust or loses it.

It also carries the layer most facility-led programs discover late: the cluster. The customer is buying a computer, not a building, and the chain from accelerator allocation to a running training job is as long as the chain from switchgear order to energization, and it finishes afterwards.

## Documents in this folder

|#|Document|What it is|
|-|-|-|
|00|The problem|This document|
|01|[Assumptions and arithmetic](01_assumptions_and_arithmetic.md)|Every number, with its formula|
|02|[Program charter](02_program_charter.md)|Scope, tracks, governance, decisions made before the option is chosen|
|03|[Interconnect assessment](03_interconnect_assessment.md)|Written week 2: what the study means and what I need now|
|04|[Decision memo](04_decision_memo.md)|Written week 4: three options, a recommendation, what leadership accepts|
|05|[Long-lead register](05_long_lead_register.md)|Every item whose lead time exceeds its float, facility and compute|
|06|[Integrated schedule](06_integrated_schedule.md)|Three critical-path chains and where they interlock|
|07|[Compute workstream](07_compute_workstream.md)|Allocation, fabric, bring-up: the layer the facility plan does not cover|
|08|[Risk register](08_risk_register.md)|Fourteen risks with owners and triggers|
|09|[Status report, month 6](09_status_report_month_6.md)|A projected report, written at month 0, showing the format and the two risks most likely to have fired|
|10|[Status report, month 12](10_status_report_month_12.md)|A projected report continuing month 6: the switchgear vendor choice, the pilot pod result, and the hiring gap|



