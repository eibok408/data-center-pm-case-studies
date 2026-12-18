# Case C: Lodestar AI Campus

*Hard. Work it in the "Case C Lodestar" tab.*

## The situation

Cascadia has signed an AI customer for a liquid-cooled GPU cluster on a greenfield site called Lodestar. The contract is written in **IT megawatts** and defines delivery as a **usable cluster**: accelerators installed, network fabric validated, burn-in complete, and the customer's training job running at scale. Not energized halls.

The utility's interconnect study arrives in month 1. It can energize part of the site reasonably early and the balance much later, on its own capital schedule. Nothing Cascadia does on site moves those dates.

There is also an open question about water. The design assumes evaporative cooling, which needs a water right that has not been granted. If it is refused the site runs dry coolers, which use no water and more electricity, so the PUE is worse.

## Two things to watch

**Units.** The contract speaks in IT megawatts. The utility speaks in facility megawatts. These are different numbers and both appear in the same conversation. Getting them backwards is the most expensive mistake available in this case.

**Rounding.** Where a rack count comes out fractional, round **down**. You cannot power part of a rack, and rounding up quietly promises capacity that does not exist.

## What you are given

| # | Given | Value | Source |
|---|---|---|---|
| G1 | Contracted IT load | 96 MW IT | Signed contract |
| G2 | Contract date for full capacity | Month 20 | Signed contract |
| G3 | Penalties begin | Month 23 | Signed contract |
| G4 | Utility phase one | 60 MW facility | Interconnect study |
| G5 | Utility phase one energization | Month 14 | Interconnect study |
| G6 | Utility energizes the balance | Month 30 | Interconnect study |
| G7 | Design PUE, evaporative cooling | 1.20 | Design |
| G8 | Design PUE, dry cooling | 1.30 | Design, if the water right is denied |
| G9 | Rack density | 120 kW per rack | Rack-scale system spec |
| G10 | Accelerators per rack | 72 | Rack-scale system spec |
| G11 | Commissioning L4 and L5 after energization | 3 weeks | Commissioning plan |
| G12 | Bring-up and burn-in, short end | 10 weeks | **Assumed** |
| G13 | Bring-up and burn-in, long end | 14 weeks | **Assumed** |

Use 4.33 weeks per month.

## What to find

1. Racks at full contracted capacity
2. Accelerators at full contracted capacity
3. Interconnect the site needs at the evaporative PUE
4. Interconnect the site needs at the dry-cooling PUE
5. IT load phase one supports, evaporative
6. Racks phase one supports, evaporative, rounded down
7. Accelerators in phase one
8. Phase one as a percentage of the contract
9. IT load still missing after phase one
10. IT load phase one would support with dry cooling
11. Racks lost to dry cooling in phase one
12. Month commissioning L5 completes for phase one
13. Month phase one is usable, short end of burn-in
14. Month phase one is usable, long end of burn-in
15. Month full capacity is usable, long end
16. Months the full capacity misses the contract date by
17. Months of that shortfall that sit inside the penalty period

## Then answer in a sentence each

- Compare your answer to step 3 against G1. A colleague is about to request 96 MW from the utility. What do you tell them, and what would it have cost to find out later?
- Compare steps 14 and 15 against G2. Phase one lands before the contract date. Why does the contract still fail, and what is the risk in how leadership will hear "phase one is early"?
- Step 11 puts a number on the water right. Express it in the units the customer cares about rather than megawatts, and say what that is worth as a negotiating position.
- G12 and G13 are assumptions, and they sit at the very end of the chain, after construction, commissioning and installation. Why is that the worst place in a program for an uncertain duration to sit, and where would you hold the program's buffer as a result?
- You have now established that no plan meets this contract on this site. What is your first deliverable to leadership, and what is the one thing you would ask them to decide before the analysis is even finished?
