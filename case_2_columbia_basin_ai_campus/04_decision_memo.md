# Decision memo: the balance of Columbia Basin capacity

| | |
|---|---|
| To | COO (decision owner), CFO |
| Copied | VP Infrastructure, Director of Platform Engineering, Head of Procurement, AI customer account lead |
| From | Program manager |
| Date | Month 1, week 4 |
| Decision needed by | Month 2, week 2 |

## The decision

The contract requires a usable 150 MW cluster at month 24. The utility can power about a third of it at month 18 and the rest at month 36. The gap is roughly 98 MW of IT load for about eighteen months (month 21.5 to month 39.5), and nothing on our side closes it. The decision is how to handle those eighteen months. There are three realistic shapes.

## Option A: Renegotiate to phased delivery on this site

Deliver phase one (about 52 MW IT, about 31,000 accelerators) as a usable cluster, committed at month 21.5 against an internal target of month 20.3. Deliver the balance at about month 39.5 as the utility allows. Pursue every lever to pull the utility forward: co-fund the substation work, provide a firm load forecast, evaluate on-site generation as a bridge if permitting allows. Renegotiate the contract to the phased schedule, trading schedule relief for price or term.

| | |
|---|---|
| Pros | One site, one operations model, no new capital beyond plan. The team learns liquid cooling and large-cluster operations at 31,000 accelerators before scaling to 90,000, which is the right order for a team that has never done either. |
| Cons | Depends on the customer accepting. Eighteen months in which most of the contracted capacity is not landing on the original schedule. |
| Risks accepted | Customer walks or extracts a steep concession. Utility slips month 36 too. |

## Option B: Bridge the gap with leased capacity elsewhere

Phase one at Columbia Basin at month 21.5, plus about 98 MW IT of liquid-cooled GPU capacity leased from a colocation provider in another region to meet month 24, migrating the customer's workload to Columbia Basin as phase two energizes.

| | |
|---|---|
| Pros | Meets the contract on paper. Shifts gap capital from capex to opex. Borrows a partner's liquid cooling and cluster operations experience while we build our own. |
| Cons | Roughly 98 MW of liquid-cooled colocation on a 24-month horizon is itself scarce and expensive. We would still need to source the accelerators and fabric for it, so the compute chain does not get shorter. Two sites, two operations models, a workload migration at month 36 that is its own program. The customer may reject another region for latency or data residency reasons. |
| Risks accepted | Lease market tighter than assumed. Thin or negative margin on the leased phase. Migration risk at the end. |

**NOTE:** You should verify current colocation market figures for accuracy.

## Option C: Re-site part of the program

Phase one at Columbia Basin, with the balance built at a second site where power is available sooner, if one exists in our footprint or can be acquired.

| | |
|---|---|
| Pros | Diversifies utility risk permanently. If Hillsboro has expansion room, some of this may already be in hand. |
| Cons | A second greenfield in 24 months is slower than the first, not faster. Doubles long-lead electrical procurement at exactly the moment lead times are the constraint. Highest capital and organizational load, against a leadership that is wary of building. |
| Risks accepted | This option usually fails the 24-month test too. It is here because leadership will ask, and the memo should show it was considered. |

## Recommendation

**Option A, with Option B held as a contingent plan.**

- Open the renegotiation immediately, jointly with the account lead. Offer a phased schedule with a price concession sized by the CFO against the penalty exposure.
- In parallel, qualify two colocation providers for a bridge of about 98 MW IT so Option B can be exercised by month 6 if the renegotiation fails. Get indicative pricing by month 3.
- Decline Option C unless Hillsboro expansion is already permitted and powered.

The binding constraint is the utility, and no option removes it. Option A is the only one that keeps Cascadia on a single operations model while the team learns liquid cooling and large-cluster operations, which the risk register treats as the second-largest risk after power. Option B is real and should be ready, but it should not be the plan of record while the lease market it depends on is unverified.

## What leadership is being asked to accept

1. Most of the contracted capacity, and its revenue, landing about fifteen and a half months later than the original schedule.
2. A price or term concession to the customer.
3. Long-lead electrical equipment ordered in month 2, before the renegotiation concludes, under cancellation terms. ***NOTE:** You should verify the exposure at cancellation with Procurement.*
4. The phase one GPU allocation requested in month 2, likewise ahead of the decision.
5. An operations partner contracted for year one, under every option.
6. That the team's first liquid cooling deployment and first large cluster happen on a live customer, at 31,000 accelerators, with partner support.

## What happens if no decision is made by month 2, week 2

Phase one slips. The long-lead POs and the allocation request are the gating items for month 18 energization and a month 21.5 usable cluster, and they cannot be placed without the authority this memo requests. Every week of delay past the decision date moves phase one by a week.

## Decision record

| Decision | Chosen by | Date |
|---|---|---|
| Option A with Option B contingent | COO | Month 2, week 1 |
| Long-lead electrical POs under cancellation terms | CFO | Month 2, week 1 |
| Phase one GPU allocation request | CFO | Month 2, week 1 |
| Operations partner contract | COO | Month 2, week 2 |
