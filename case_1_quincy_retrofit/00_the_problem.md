# Case 1: The Quincy Retrofit. The problem

*Cascadia Compute is fictional and so is this program. Every number below is either given by the scenario or derived in* [*01\_assumptions\_and\_arithmetic.md*](01_assumptions_and_arithmetic.md)*. Nothing is asserted without a source or a formula.*

## What I am asked to do

Cascadia leases two data halls at a colocation facility in Quincy, Washington. A managed cloud customer is refreshing the hardware in those halls: out goes a large fleet of low-density servers, in comes a smaller fleet of much denser ones. The new hardware draws 30 kW per rack. The halls have been operated at 10 kW per rack since Cascadia moved in.

The customer needs the full refreshed fleet in production nine months from kickoff. The halls stay in service the entire time; there is no window in which Cascadia can take the floor down.

I own delivery of the power and cooling the new hardware needs, on that date, without a customer-visible interruption.

## What I was handed

These are the facts of the situation. I did not choose any of them, and each has a source a reviewer could check.

|#|Given|Value|Source|
|-|-|-|-|
|G1|Halls leased|2|Lease|
|G2|Contracted power per hall|6 MW|Lease|
|G3|Physical rack positions per hall|600|Landlord's as-built floor plan|
|G4|Current average rack draw|10 kW|Rack PDU metering, trailing 90 days|
|G5|Target rack draw|30 kW|Customer's hardware specification|
|G6|Program duration|9 months|Signed customer commitment|
|G7|Change windows|2 per week per hall, 4 hours each|Lease master services agreement|
|G8|Floor layout|Pods of 2 rows × 10 racks facing a contained aisle|As-built floor plan|
|G9|Halls were designed for 30 kW per rack|Busway rated for it; chilled water stubbed and capped at every rack position|Landlord's as-built drawings, confirmed in writing in Phase 0|

**G9 is the one that makes this program possible rather than a construction project.** The halls were built for high density and have been run at low density. The chilled water piping that rear-door heat exchangers need already reaches every rack position and is capped. If that piping did not exist, connecting 400 rack positions to chilled water would be months of pipefitting under a live floor, and the nine-month commitment would be unachievable. The first thing I did was get that confirmed in writing, because the entire plan rests on it.

## What I have to figure out

1. **How many racks the halls hold after the refresh**, and therefore how much work there is. The customer's hardware is three times denser, so the rack count falls, but the power does not change.
2. **What the smallest unit of work is.** I cannot hand the customer a half-finished row.
3. **How fast I can produce those units**, given that the landlord controls when I am allowed to touch anything electrical.
4. **What the customer has to do for me, and when.** Their old hardware occupies the power my new pods need. Neither of us can move without the other.
5. **Whether the resulting schedule fits in nine months**, and what margin is left.

Those five questions are answered in order in [01\_assumptions\_and\_arithmetic.md](01_assumptions_and_arithmetic.md). The answer to the fourth turned out to be the one that changed how I ran the program.

## What is not mine

* **The customer's hardware.** They buy it, install it, and migrate their workloads onto it. I provide powered, cooled, commissioned pods and a date for each one.
* **The empty floor space afterwards.** The refresh leaves roughly two-thirds of the rack positions empty. Using that space needs power the lease does not provide, so it is a separate negotiation with the landlord and a separate business case. It is declared out of scope in the charter on purpose; it is the single most likely thing to absorb this program if I let it.
* **The landlord's plant.** I verify its capacity in writing and then treat it as a given.

## Documents in this folder

|#|Document|What it is|
|-|-|-|
|00|The problem|This document|
|01|[Assumptions and arithmetic](01_assumptions_and_arithmetic.md)|Every number, where it comes from, and what it implies|
|02|[Program charter](02_program_charter.md)|Scope, success criteria, governance, the four decisions made before anything is ordered|
|03|[Integrated schedule](03_integrated_schedule.md)|Phases, milestones, critical path, margin|
|04|[Migration and the power ledger](04_migration_and_power_ledger.md)|The joint workstream with the customer, and the artifact that tracks it|
|05|[Change window plan](05_change_window_plan.md)|How eight hours a week per hall are actually spent|
|06|[Risk register](06_risk_register.md)|What I am watching, with triggers|
|07|[Commissioning and acceptance](07_commissioning_and_acceptance.md)|How a pod is proved before the customer deploys on it|
|08|[What I would watch](08_what_i_would_watch.md)|The weekly metrics, and the two numbers that would make me re-plan|



