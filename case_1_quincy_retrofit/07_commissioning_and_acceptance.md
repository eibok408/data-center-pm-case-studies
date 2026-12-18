# Case 1: Commissioning and acceptance

*Commissioning proves a pod does what the design says before the customer deploys on it. Acceptance criteria are agreed at charter, not negotiated at the end.*

## Levels applied to this program

| Level | Name | Application |
|---|---|---|
| L1 | Factory acceptance | Vendor test reports for rear-door exchangers and in-row PDUs, reviewed before shipment |
| L2 | Site inspection | Equipment inspected on receipt; damage or spec mismatch rejected before it reaches a window |
| L3 | Installation verification | Per window: voltage and phase at every rack position; leak check at every exchanger connection; containment integrity |
| L4 | Functional test | Per pod: synthetic load to 30 kW per rack for 48 hours; inlet temperatures, exchanger flow, and PDU readings logged |
| L5 | Integrated systems test | Per pod: the customer's real workload for 14 days. Then both halls together at full load for 72 hours. |

## Per-pod acceptance criteria

A pod is accepted into service when:

1. L3 verification is complete with no open items.
2. L4: all 20 positions held 30 kW synthetic load for 48 hours with inlet temperatures inside the design envelope.
3. L5: the customer's workload ran 14 consecutive days with no thermal event and no PDU trip.
4. Measured sustained rack power is recorded. Anything above 28 kW sustained is flagged to risk 8.
5. The window records for the pod are complete.

**A pod is not a landing zone for the next retirement wave until it is accepted.** This is written into the migration checklist because the obvious failure mode is migrating into a pod that is one day short of acceptance, which would put live workload on unproven cooling.

## Hall and program acceptance

- A hall is accepted when every pod is accepted and the hall's shared systems (containment, chilled water distribution) pass a walk-down.
- The program is accepted when both halls pass a 72-hour integrated full-load test, the maintenance plan is issued, crew sign-off is recorded, and the customer signs.

## Test load

Synthetic load banks sufficient for one pod at 30 kW per rack, rented for the program duration. Procured at month 0 with the long-lead equipment. A test load that arrives late delays commissioning exactly as surely as late exchangers, and it is the item most often forgotten.

## Who signs

| Milestone | Signatures |
|---|---|
| Pod accepted | Facilities lead, commissioning agent |
| Hall accepted | Director of Facilities Operations, PM |
| Program accepted | COO, customer technical lead, PM |

## What the pilot's commissioning is really for

The pilot pod's L3, L4, and L5 records replace three assumed numbers with measured ones:

- **Windows per pod** (assumption A1), from the window records
- **Real rack power under the customer's workload** (risk 8), from the L5 metering
- **Exchanger performance on a warm day** (risk 7), if the pilot's 14 days include one

Everything after the pilot is planned on those measurements rather than on the charter's estimates. That is the entire argument for spending six weeks on one pod out of twenty.
