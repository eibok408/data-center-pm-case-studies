# Case 1: Assumptions and arithmetic

*This document exists so that no number anywhere else in the case is unexplained. Run* [*`capacity_model.py`*](../capacity_model.py) *to reproduce all of it. Change any input at the top of the `Quincy` class and every figure below moves.*

## The three kinds of number

Everything in this case is one of three things, and I label which:

|Type|Meaning|Who can argue with it|
|-|-|-|
|**GIVEN**|Someone outside the program states it: the lease, the floor plan, the metering, the customer's hardware spec|Nobody, without producing a different document|
|**DERIVED**|Arithmetic on givens and assumptions. Always shown with its formula|Nobody, unless the arithmetic is wrong|
|**ASSUMED**|I chose it. Each one names the thing that would measure it|Anyone. These are where the program is actually exposed|

A plan is only as good as its assumptions, so there are exactly two that matter here: the pilot measures one, and the customer's wave 0 measures the other.

\---

## Step 1. How many racks, before and after

The lease gives each hall 6 MW. Power does not change; the density of what consumes it does.

```
GIVEN    power per hall                    = 6 MW = 6,000 kW
GIVEN    current average rack draw         = 10 kW
GIVEN    target rack draw                  = 30 kW
GIVEN    physical rack positions per hall  = 600

DERIVED  racks powered now, per hall       = 6,000 kW ÷ 10 kW  = 600 racks
DERIVED  racks powered after, per hall     = 6,000 kW ÷ 30 kW  = 200 racks
DERIVED  positions left empty, per hall    = 600 − 200         = 400 positions
DERIVED  racks now, both halls             = 600 × 2           = 1,200 racks
DERIVED  racks after, both halls           = 200 × 2           = 400 racks
```

Two things fall out of this that are easy to miss.

The hall runs out of power before it runs out of space. It has 600 physical positions and 6 MW. At 10 kW per rack those two numbers happen to match, so today the hall is both full and fully powered. At 30 kW per rack the power runs out after 200 positions. The other 400 are floor space with nothing to feed them.

The retrofit frees floor space, and the power stays the same. Before and after, the hall draws 6 MW. What changes is that the same 6 MW arrives at 200 racks instead of 600. This is why I cannot simply use the empty floor: using it requires buying more power from the landlord, which is a different conversation with different economics. The charter puts it out of scope for exactly this reason.

\---

## Step 2. What one unit of work is

I cannot convert a single rack, and I cannot convert a single row either. Containment encloses an **aisle**, and an aisle is bounded by the two rows of racks that face it. Half a contained aisle is not a thing you can hand to a customer. The smallest finishable unit is therefore a **pod**: two rows plus the contained aisle between them.

```
GIVEN    pod shape                = 2 rows × 10 racks per row
DERIVED  racks per pod            = 2 × 10            = 20 racks
DERIVED  pods per hall            = 200 ÷ 20          = 10 pods
DERIVED  pods, both halls         = 10 × 2            = 20 pods
DERIVED  power per converted pod  = 20 × 30 kW        = 600 kW
```

Getting the unit of work right decides whether the plan closes. Counting rows of 10 racks instead of pods of 20 doubles the apparent amount of work and makes the schedule impossible.

\---

## Step 3. How fast I can produce pods

Converting a pod takes two kinds of work that cannot share a window, because the hall is live and each has its own isolation and verification:

* **Electrical**: de-energize the pod's positions, install busway tap-offs and 30 kW in-row PDUs, re-energize, verify voltage and phase at every rack position.
* **Mechanical**: uncap the chilled water stubs, hang rear-door heat exchangers, connect and leak-check, verify airflow and inlet temperatures.

```
GIVEN    change windows per week per hall  = 2 (4 hours each)
ASSUMED  change windows per pod            = 2 (1 electrical + 1 mechanical)
           ↳ MEASURED BY: the pilot pod

DERIVED  pods per week, window-limited     = 2 ÷ 2  = 1.00 pods per week per hall
DERIVED  windows per hall                  = 10 pods × 2  = 20 windows
DERIVED  weeks per hall, window-limited    = 20 ÷ 2        = 10 weeks
```

The schedule is built on ten weeks per hall. Eight hours a week per hall is the production capacity of this program, and crews, equipment, and budget do not change it. Going faster takes more windows from the landlord, which is a lease negotiation, and a faster retirement commitment from the customer to match.

\---

## Step 4. What the customer has to do, and why it binds me

This step is why the case has a joint workstream with the customer.

The hall is at its 6 MW cap on day one. Every kilowatt is spoken for by the customer's existing hardware. A converted pod needs 600 kW. There is no 600 kW available. Before I can convert anything, the customer has to retire enough old hardware to free the power.

```
DERIVED  power per converted pod        = 600 kW
GIVEN    current rack draw              = 10 kW
DERIVED  old racks retired per new pod  = 600 kW ÷ 10 kW  = 60 racks

CHECK    pods per hall × racks retired  = 10 × 60  = 600 racks
         racks present in the hall                 = 600 racks   ✓ exact
```

The check confirms the two sides of the program are the same size: every old rack in the hall is retired to power exactly one twentieth of the new build, with nothing left over and nothing short. If that check failed, either the customer would run out of hardware to retire before I ran out of pods to build, or the reverse, and the sequence would stall partway.

So the customer's retirement rate is a throughput constraint on my program, in the same units as my windows:

```
ASSUMED  customer retires per week per hall  = 60 racks
           ↳ MEASURED BY: the customer's wave 0
DERIVED  pods per week, retirement-limited   = 60 ÷ 60  = 1.00 pods per week
```

The two rates match exactly, and on purpose. I negotiated the 60-rack weekly commitment with the customer specifically to match my window throughput. If they had committed to 30 racks a week I would have had crews standing idle; if they had committed to 120 I would have been the bottleneck and they would have been paying people to wait. Matching them means neither organization carries idle capacity.

The cost of that choice is that there is now **zero slack on either side**. A miss by either party moves the date. That is a deliberate trade, and I tell the sponsor so.

\---

## Step 5. From pods per week to a date

```
DERIVED  pods per week achieved  = min(1.00 window-limited, 1.00 retirement-limited)
                                 = 1.00 pods per week per hall
DERIVED  weeks per hall          = 10 pods ÷ 1.00  = 10 weeks  (2.3 months)
```

Turning that into a program date needs three more assumptions about sequencing:

```
ASSUMED  pilot pod complete (pod 1 of Hall A)  = month 3.5
           includes long-lead equipment wait and a 14-day load test
ASSUMED  Hall B starts (second crew trained)   = month 5.0
ASSUMED  integrated test, plan update, acceptance = 0.9 months

DERIVED  Hall A: 10 pods − 1 pilot = 9 pods remaining
         Hall A complete  = M3.5 + 9 weeks   = M5.6
DERIVED  Hall B: 10 pods
         Hall B complete  = M5.0 + 10 weeks  = M7.3
DERIVED  program complete = max(M5.6, M7.3) + 0.9 = M8.2

GIVEN    commitment                            = 9 months
DERIVED  margin                                = 9.0 − 8.2 = 0.8 months
```

Hall B is the one that sets the date, because it starts later and has one more pod to run. Roughly three and a half weeks of margin against a nine-month commitment. That is thin, and the next section says what eats it.

\---

## Step 6. Sensitivity: what the pilot is actually for

The whole plan rests on two assumed numbers. Here is what happens if the pilot measures something different.

**If a pod takes more than two windows:**

|Windows per pod|Pods per week|Weeks per hall|Program ends|Verdict|
|-|-|-|-|-|
|2 (assumed)|1.00|10|M8.2|Fits, 0.8 months margin|
|3|0.67|15|M9.4|**Misses by 0.4 months**|
|4|0.50|20|M10.5|Misses by 1.5 months|

**If the customer cannot retire 60 racks a week:**

|Racks per week|Pods per week|Weeks per hall|Program ends|Verdict|
|-|-|-|-|-|
|60 (assumed)|1.00|10|M8.2|Fits, 0.8 months margin|
|50|0.83|12|M8.7|Fits, 0.3 months margin|
|40|0.67|15|M9.4|**Misses by 0.4 months**|
|30|0.50|20|M10.5|Misses by 1.5 months|

Read the two tables together and the program is more exposed to my own crew than to the customer. One extra window per pod breaks the schedule. The customer can slip from 60 racks a week to 50 and the program still lands. I tell the sponsor this, because it changes where the attention goes.

It also says what the pilot pod is for: replacing the windows-per-pod number with a measured one, at a cost of one pod out of twenty, before nineteen more depend on it. Wave 0 does the same for the customer's rate.

\---

## Every assumption in one place

|#|Assumption|Value|What would measure it|If it is wrong|
|-|-|-|-|-|
|A1|Windows per pod|2|Pilot pod|3 windows misses the date by \~2 weeks; re-plan needed|
|A2|Customer retirement rate|60 racks/week/hall|Customer's wave 0|Tolerable down to \~50/week|
|A3|Pilot complete|Month 3.5|Equipment delivery and pilot execution|Slips the whole chain one for one|
|A4|Hall B start|Month 5.0|Second crew's readiness|Slips the binding hall directly|
|A5|Test and handover|0.9 months|Prior commissioning experience|Consumes the remaining margin|
|A6|Rear-door heat exchanger lead time|10 to 14 weeks|Vendor confirmation in Phase 0|Gates the pilot, and the pilot gates everything|

Assumptions A1 and A2 are the program. A3 through A6 are schedule hygiene.

