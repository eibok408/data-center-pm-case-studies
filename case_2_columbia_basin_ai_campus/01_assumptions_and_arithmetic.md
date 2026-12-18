# Case 2: Assumptions and arithmetic

*Run* [*`capacity_model.py`*](../capacity_model.py) *to reproduce all of it. Change any input at the top of the `ColumbiaBasin` class and every figure below moves.*

## The three kinds of number

Same convention as Case 1. **GIVEN** comes from the contract or the utility's study. **DERIVED** is arithmetic, always shown. **ASSUMED** is my choice, and each one names what would measure it.

\---

## Step 1. What the contract actually asks for

```
GIVEN    contracted IT load           = 150 MW = 150,000 kW
ASSUMED  rack density                 = 120 kW per rack
           ↳ a current rack-scale system; changes every hardware generation
ASSUMED  accelerators per rack        = 72
           ↳ the configuration those systems ship in

DERIVED  racks at full capacity       = 150,000 ÷ 120   = 1,250 racks
DERIVED  accelerators at full capacity = 1,250 × 72      = 90,000 accelerators
```

Those two assumed numbers are not invented. A current-generation rack-scale system puts 72 accelerators in a rack drawing roughly 120 kW, which is why 120 and 72 appear together. They move with every hardware generation, so a real program would pin them to the vendor's specification for the system actually allocated, and re-derive everything downstream when the allocation changes.

## Step 2. The unit trap

```
ASSUMED  PUE, evaporative cooling     = 1.15
ASSUMED  PUE, dry cooling             = 1.25

DERIVED  interconnect at PUE 1.15     = 150 MW × 1.15   = 172 MW facility
DERIVED  interconnect at PUE 1.25     = 150 MW × 1.25   = 188 MW facility
```

**The contract is written in IT megawatts. The utility speaks in facility megawatts.** A 150 MW IT contract needs about 172 MW of interconnect, not 150, and 188 MW if the water right is denied and the site runs dry coolers.

This is the single most expensive confusion available on a program like this. A program manager who requests 150 MW from the utility has under-requested by 22 MW and will discover it years later, in a queue, behind everyone else. Every megawatt number in every meeting gets the same question: facility or IT?

## Step 3. What phase one actually delivers

The utility's 60 MW is facility power. Divide, do not multiply.

```
GIVEN    utility phase one            = 60 MW facility by month 18

DERIVED  phase one IT load at PUE 1.15 = 60 ÷ 1.15      = 52.2 MW IT
DERIVED  phase one racks               = 52,200 ÷ 120    = 434 racks
DERIVED  phase one accelerators        = 434 × 72        = 31,248 accelerators
DERIVED  share of contract             = 52.2 ÷ 150      = 35%

         (at PUE 1.25, dry cooling:      48.0 MW IT, 400 racks, 28,800 accelerators, 32%)
```

Phase one is about a third of the contract. The difference between the two PUE figures is roughly 4 MW of IT load, which is 34 racks and about 2,400 accelerators. That is what the water right is worth in units the customer cares about.

## Step 4. Energized is not usable

This is the step facility-led programs skip, and it is worth three months.

```
GIVEN    utility energizes phase one   = month 18.0
ASSUMED  commissioning L4 + L5          = 2 weeks after energization
           ↳ L1 to L3 happen during construction and need no utility power
ASSUMED  cluster bring-up and burn-in   = 8 to 12 weeks after L5

DERIVED  L4 + L5 complete              = M18.0 + 2 wk   = M18.5
DERIVED  usable, short end             = M18.5 + 8 wk   = M20.3
DERIVED  usable, long end              = M18.5 + 12 wk  = M21.2
DERIVED  committed to the customer     = M21.5          (long end, rounded up)
DERIVED  internal target               = M20.3          (short end)
DERIVED  margin                        = 4 weeks
```

**Commit to the long end, work to the short end.** The four weeks between them is the only buffer this program has, and it sits in burn-in, which is where every upstream slip eventually lands because burn-in runs after everything else.

Two weeks for L4 and L5 is tight and deserves its own scrutiny. It only works because L1 through L3 (factory acceptance, site inspection, installation verification) happen during construction without utility power, and because the load banks are on site and the commissioning agent is engaged months earlier. Both of those are on the long-lead register for that reason.

## Step 5. The same arithmetic for full capacity

```
GIVEN    utility energizes the balance = month 36.0
DERIVED  full capacity usable          = M36.0 + 2 wk + 12 wk  ≈ M39.5

GIVEN    contract date                 = month 24
DERIVED  shortfall against contract    = M39.5 − M24   = 15.5 months
GIVEN    penalties begin               = month 27
DERIVED  months into penalties         = M39.5 − M27   = 12.5 months
```

## Step 6. The gap, stated plainly

|||
|-|-|
|Contract|150 MW IT, usable, at month 24|
|Phase one delivers|about 52 MW IT, usable, at month 21.5|
|That is|35% of the contract, 2.5 months early|
|The remaining 98 MW IT|not usable until about month 39.5|
|Which is|15.5 months after the contract date, 12.5 months into penalties|
|Duration of the shortfall|about 18 months, M21.5 to M39.5|

Note the shape of it: **phase one is early, and the contract still fails.** Delivering a third of the capacity ahead of schedule does not help when the contract is for all of it. That is worth saying in the decision memo, because the instinct in the room will be to celebrate the early third.

Note also that the utility's "remaining 112.5 MW" is facility power and the IT gap it closes is about 98 MW. Different numbers again, and both appear in the same conversation.

## Every assumption in one place

|#|Assumption|Value|What would measure it|Exposure|
|-|-|-|-|-|
|A1|Rack density|120 kW|Vendor specification for the allocated system|Changes rack count and floor plan|
|A2|Accelerators per rack|72|Vendor specification|Changes the number the customer counts|
|A3|PUE evaporative / dry|1.15 / 1.25|Design review and the water right decision|15 MW of interconnect between them|
|A4|L4 + L5 duration|2 weeks|Commissioning agent's plan, rehearsed|Slips the usable date one for one|
|A5|Bring-up and burn-in|8 to 12 weeks|The pilot pod at Hillsboro|The program's entire buffer|
|A6|Switchgear and transformer lead time|80 to 120 weeks|Vendor confirmation|Misses the need date even at the short end; see the register|
|A7|Accelerator allocation to delivery|40 to 60 weeks from confirmation|The vendor's allocation decision|Gates the compute chain entirely|
|A8|Back-end fabric lead time|20 to 30 weeks|Vendor quote, after topology is frozen|Cannot be ordered until A7 confirms|

A5 is the one that decides whether the committed date holds. A6 and A7 are the two that decide whether phase one happens at all, and both are examined in the [long-lead register](05_long_lead_register.md).

