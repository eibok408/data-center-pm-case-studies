# Answer key

*Attempt each case before reading its section. The numbers matter less than the order of operations, so each answer shows the formula as well as the result.*

\---

## Case A: Northgate Hall 3

|#|What to find|Formula|Answer|
|-|-|-|-|
|1|Racks at the first density|2,400 / 8|**300 racks**|
|2|Positions left empty|400 − 300|**100 positions**|
|3|Which binds|300 racks < 400 positions|**Power**|
|4|Facility draw at full IT load|2,400 × 1.4|**3,360 kW**|
|5|Cooling and electrical overhead|3,360 − 2,400|**960 kW**|
|6|Racks at the second density|2,400 / 15|**160 racks**|
|7|Positions left empty|400 − 160|**240 positions**|
|8|Extra racks from 600 kW|600 / 15|**40 racks**|
|9|Total racks after the uplift|3,000 / 15|**200 racks**|
|10|Facility draw after the uplift|3,000 × 1.4|**4,200 kW**|

**The point of the case.** The hall has 400 positions and can never fill them, at either density, because power runs out first. Floor space is not capacity. The customer's instinct that 400 positions means 400 racks is a common misunderstanding in colocation. In practice they are buying kilowatts and the positions are incidental.

On step 4, note the direction. PUE multiplies IT up to facility. Dividing here gives 1,714 kW, which is lower than the IT load, and a number lower than the IT load should be an immediate signal that the operation was inverted.

On the extra 600 kW: it buys 40 racks and raises the landlord's plant draw by 840 kW. Whether that is worth a premium depends on whether the customer's roadmap is going denser or wider, and denser is the usual answer, which argues for holding the power and waiting.

On improving PUE: the hall's PUE does not change the IT power the lease sells, so it does not give the customer a single extra rack. It reduces the landlord's facility draw and their utility bill. In a colocation lease, PUE improvement is the landlord's benefit. That changes completely in Case B, where the party holding the utility feed is also the party deploying the racks.

\---

## Case B: Fairview Hall A

|#|What to find|Formula|Answer|
|-|-|-|-|
|1|IT load today|5,760 / 1.5|**3,840 kW**|
|2|Racks powered today|3,840 / 12|**320 racks**|
|3|IT capacity after the upgrade|5,760 / 1.2|**4,800 kW**|
|4|IT capacity gained from PUE alone|4,800 − 3,840|**960 kW**|
|5|Racks at the new density|4,800 / 60|**80 racks**|
|6|Racks in one pod|2 × 8|**16 racks**|
|7|Power one pod draws|16 × 60|**960 kW**|
|8|Pods needed|80 / 16|**5 pods**|
|9|Pods the PUE gain seeds|960 / 960|**1 pod**|
|10|Old racks cleared per later pod|960 / 12|**80 racks**|
|11|Pods still needing clearance|5 − 1|**4 pods**|
|12|Old racks those pods consume|4 × 80|**320 racks**|
|13|Cascadia's rate|3 / 3|**1.00 pods per week**|
|14|Customer's rate|60 / 80|**0.75 pods per week**|
|15|Weeks to convert the hall|1 + 4 / 0.75|**6.33 weeks**|

**The balance check.** Step 12 gives 320 racks and step 2 gives 320 racks. Exact. Every old rack in the hall is retired to power exactly one of the four pods that need clearance. If your step 12 had come out at 400, you would have had four pods needing more racks than exist, and the sequence would stall partway with nothing left to retire.

**Step 4.** Improving PUE from 1.5 to 1.2 on an unchanged utility feed produced 960 kW of IT capacity, which is 25 percent more than the hall carried before, for the price of a cooling upgrade and no new power purchase at all. On a site where power is the scarce input and interconnects take years, that is the cheapest megawatt available. This is why PUE is a capacity lever as well as a sustainability metric.

**Step 9 and the seeding problem.** The hall is at its ceiling, so no pod can be energized until something frees power. The 960 kW released by the PUE improvement is exactly one pod's worth, so the first pod needs no old racks cleared at all. That is what breaks the chicken-and-egg. Had the plant upgrade been sequenced after the floor work, the improved PUE would not have been available at the start, there would have been no free power for pod one, and the program could not have begun without the customer first clearing 80 racks with nowhere to move the workload to.

**Steps 13 and 14.** Unlike Quincy, here the customer is slower than Cascadia: 0.75 against 1.00 pods per week. The customer binds, Cascadia's crews have idle window capacity, and the right management response is to help the customer clear faster. Adding windows would buy nothing. A program manager who assumes their own throughput is always the constraint will spend money in the wrong place.

**Step 15.** The seeded pod takes one week on Cascadia's own rate because it waits on nobody. The remaining four run at the customer's 0.75, which is 5.33 weeks, for 6.33 total.

**If the pilot measures 4 windows per pod**, Cascadia's rate falls to 0.75 pods per week, exactly matching the customer's. The binding constraint becomes both equally. The four later pods still take 4/0.75 = 5.33 weeks, but the seeded pod now takes 1/0.75 = 1.33 weeks on Cascadia's own rate, so the total becomes 6.67 weeks, a third of a week later. That first lost window costs little because the customer was slower anyway. A fifth window per pod would make Cascadia the bottleneck.

\---

## Case C: Lodestar AI Campus

|#|What to find|Formula|Answer|
|-|-|-|-|
|1|Racks at full capacity|96,000 / 120|**800 racks**|
|2|Accelerators at full capacity|800 × 72|**57,600**|
|3|Interconnect needed, evaporative|96 × 1.20|**115.2 MW facility**|
|4|Interconnect needed, dry|96 × 1.30|**124.8 MW facility**|
|5|Phase one IT load, evaporative|60 / 1.20|**50.0 MW IT**|
|6|Phase one racks, rounded down|50,000 / 120 = 416.67|**416 racks**|
|7|Phase one accelerators|416 × 72|**29,952**|
|8|Phase one share of contract|50 / 96|**52.1%**|
|9|IT load still missing|96 − 50|**46.0 MW IT**|
|10|Phase one IT with dry cooling|60 / 1.30|**46.15 MW IT**|
|11|Racks lost to dry cooling|416 − 384|**32 racks**|
|12|L5 complete, phase one|14 + 3/4.33|**Month 14.69**|
|13|Usable, short end|14 + 13/4.33|**Month 17.00**|
|14|Usable, long end|14 + 17/4.33|**Month 17.93**|
|15|Full capacity usable|30 + 17/4.33|**Month 33.93**|
|16|Misses the contract by|33.93 − 20|**13.93 months**|
|17|Inside the penalty period|33.93 − 23|**10.93 months**|

**Step 3.** The contract says 96 MW and that is IT load. The site needs 115.2 MW at the meter. A colleague requesting 96 MW has under-requested by 19.2 MW, and the cost of finding that out later is a place at the back of an interconnect queue, measured in years. The habit that prevents it is asking of every megawatt figure in every meeting: facility or IT?

**Steps 14 and 15 against the contract date.** Phase one is usable at month 17.93, more than two months *before* the month 20 contract date. The contract still fails, because it is for 96 MW and phase one is 50. Delivering a bit over half the capacity early does not satisfy a contract for all of it. When leadership sees an early first phase, the instinct is relief, which is the wrong response. Say the shortfall number first and the early phase second.

**Step 11 in the customer's units.** Dry cooling costs 32 racks in phase one, which is 32 × 72 = 2,304 accelerators. "The water right is worth 2,304 accelerators in phase one" lands with an AI customer in a way that "0.1 of PUE" never will. Translate into the units the other party counts.

**Steps 12 to 15 and where the buffer goes.** The uncertain duration, bring-up and burn-in at 10 to 14 weeks, sits at the very end of the chain, after construction, after commissioning, after installation. That is the worst possible place for uncertainty, because every slip upstream lands on top of it and it has nothing after it to absorb into. So the program holds its buffer there: commit externally to the long end at month 17.93 and work internally to the short end at month 17.00, and treat those four weeks as the only real margin the program has.

**The first deliverable.** A schedule showing 96 MW at month 20 would be fiction, and one showing month 34 without a decision about the intervening period would be incomplete. The first deliverable is a short assessment saying the contract cannot be met on this site, followed by a decision memo with options. The one thing to ask leadership to decide before the analysis is finished is authority to place the long-lead electrical orders and the accelerator allocation request, because those gate phase one under every option and every week of delay moves phase one by a week.

\---

## What the three cases teach together

||Case A|Case B|Case C|
|-|-|-|-|
|Who holds the utility feed|The landlord|Cascadia|Cascadia|
|So PUE improvement benefits|The landlord|Cascadia, as IT capacity|Cascadia, as interconnect avoided|
|What binds|Power|The customer's clearing rate|The utility's schedule|
|The trap|Positions are not capacity|Sequencing the plant upgrade after the floor work|Requesting IT megawatts from a utility|
|What you cannot fix from inside the program|The lease|The customer's crew size|The interconnect date|

The last row is the one worth carrying into an interview. In all three cases the thing that actually constrains the outcome sits outside the program manager's organization. The job is to find it early, express it in numbers, and say so.

