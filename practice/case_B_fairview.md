# Case B: Fairview Hall A

*Medium. Work it in the "Case B Fairview" tab, then build the schedule in the "Schedule" tab.*

## The situation

Fairview Hall A is fed by a fixed utility feed that is not changing. The hall runs air-cooled today. Cascadia is converting it to direct-to-chip liquid cooling, and the customer is replacing their hardware with much denser gear at the same time.

**The sequence matters.** The cooling plant is upgraded first, as a plant project, before any rack moves. So the improved PUE is available from day one, before a single pod is converted. Everything else then happens pod by pod on the floor.

A pod is both rows of racks that face one contained aisle. It is the smallest thing you can finish and hand over, because you cannot deliver half a contained aisle.

The hall is at its power ceiling. Every kilowatt is spoken for by the customer's existing hardware, so a new pod cannot be energized until something frees up the power it needs. Work out where that first tranche of free power comes from; it is the most interesting part of this case.

## What you are given

| # | Given | Value | Source |
|---|---|---|---|
| G1 | Utility feed to the hall (facility power) | 5,760 kW | Utility agreement |
| G2 | PUE today, air-cooled | 1.5 | Metered, trailing 12 months |
| G3 | PUE after the plant upgrade, liquid | 1.2 | Design target |
| G4 | Current rack density | 12 kW per rack | Rack PDU metering |
| G5 | New rack density | 60 kW per rack | Customer hardware spec |
| G6 | Rows per pod | 2 | Floor plan |
| G7 | Racks per row | 8 | Floor plan |
| G8 | Change windows per week | 3 | Lease agreement |
| G9 | Change windows needed per pod | 3 | **Assumed.** Measured by the pilot |
| G10 | Old racks the customer can clear per week | 60 | Customer commitment |

## What to find

1. IT load the hall carries today
2. Racks powered today
3. IT capacity the hall will carry after the plant upgrade
4. IT capacity gained from the PUE improvement alone
5. Racks the hall will support at the new density
6. Racks in one pod
7. Power one converted pod draws
8. Pods needed to fill the hall
9. Pods the PUE gain alone can power, before any old rack is cleared
10. Old racks that must be cleared to power one more pod
11. Pods that still need old racks cleared
12. Old racks those pods consume in total
13. Pods per week Cascadia can convert
14. Pods per week the customer's clearing rate supports
15. Weeks to convert the whole hall

## Check your own work

Compare your answer to step 12 against your answer to step 2. If the conversion consumes exactly the racks that are there, with nothing left over and nothing short, your model balances. If it does not, one of the earlier steps is wrong.

## Then answer in a sentence each

- Step 4 is the headline of this case. Describe in one sentence what the company bought for the price of a cooling upgrade.
- Compare steps 13 and 14. Which organization is the constraint here, and how does that differ from a program where the change windows bind?
- Step 9 says the first pod needs no old racks cleared. Explain why, and what would have happened to the schedule if the plant upgrade had been sequenced after the floor work instead of before it.
- The 3 windows per pod in G9 is an assumption, not a given. If the pilot measures 4, what happens to your answer to step 15, and does the binding constraint change?

## Then build the schedule

Open the Schedule tab and lay out the delivery. You have the pod count, the binding rate, and the total weeks. Decide which week each pod goes live, who is responsible for what, and where the dependencies sit. One question to answer with the finished grid: in any given week, which party is standing idle? If neither ever is, check your rates again.
