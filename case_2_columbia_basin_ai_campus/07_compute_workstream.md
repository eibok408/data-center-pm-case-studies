# Compute workstream plan: Columbia Basin AI Campus, phase one

*Owner: Director of Platform Engineering. Integrated by the PM. This is the layer a facility-led program most often discovers late: the customer is buying a usable cluster, not energized halls, and the chain from GPU allocation to a running training job is as long as the chain from switchgear order to energization.*

## What "usable cluster" means (agreed with the customer at charter)

| Criterion | Definition |
|---|---|
| Installed | All phase one accelerators racked, cabled, and powered |
| Fabric validated | Back-end network passes bandwidth and latency tests at full scale; no isolated nodes |
| Burn-in complete | Infant-mortality failures replaced; cluster runs the acceptance workload for 72 hours with failure rate inside the agreed threshold |
| Running at scale | The customer's reference training job runs across the full phase one cluster at the agreed fraction of theoretical throughput |
| Operable | Monitoring, job scheduling, and failure handling in place; runbooks for node replacement and fabric faults |

**NOTE:** You should verify the failure-rate threshold and the throughput fraction with the customer and vendor.

## Workstream phases

| Phase | Months | Activities | Exit criterion |
|---|---|---|---|
| A. Allocation and architecture | 2 to 7 | GPU allocation requested month 2, confirmed month 4 with staged delivery dates. Rack-scale system confirmed. Cluster topology and fabric design frozen month 6. Fabric, front-end, and storage ordered month 7. | Allocation confirmed; fabric ordered |
| B. Integration readiness | 7 to 15 | Rack positions and cable paths designed with Facility. Cabling contractor engaged. Node images, firmware baselines, and bring-up automation prepared. Spares policy set. Operations partner trains the platform team on bring-up method. | Hall ready for racks; bring-up automation tested on a pilot pod at Hillsboro |
| C. Install | 15 to 18 | Staged accelerator deliveries month 15 to 17. Racks positioned, power and coolant connected (unenergized), fabric cabled and labeled. Cable testing. | All racks and fabric installed; cabling verified |
| D. Bring-up | From 18.5 | After facility Level 5: power-on in pods, firmware, node health, fabric bring-up and validation, storage mount. Failed nodes replaced from spares. | Fabric validated at full scale; all nodes healthy |
| E. Burn-in and acceptance | Ends 20.3 to 21.2 | Acceptance workload for 72 hours. Customer's reference job at scale. Runbooks exercised. Customer signs. | Usable cluster accepted |

## The compute critical path

GPU allocation (month 4) → staged delivery (months 15 to 17) → install (month 18) → facility Level 5 (month 18.5) → bring-up (from month 18.5) → burn-in complete (month 20.3 to 21.2).

Three things make this chain fragile:

1. **Allocation is a vendor decision, not a purchase order.** Cascadia has bought through one integrator and has no direct allocation history with the accelerator vendor. The request in month 2 is through both channels. If allocation is confirmed later than month 4, delivery slips one for one.
2. **Fabric design waits on allocation.** The topology depends on which rack-scale system is allocated. A late allocation delays the fabric order, and fabric has its own 20 to 30 week lead time.
3. **Burn-in absorbs everything.** Eight to twelve weeks from power-on to usable is the least predictable phase. It runs after every other chain has finished, so every upstream slip lands here. The program's four-week buffer sits in this phase.

**NOTE:** You should verify current lead times and burn-in durations for accuracy.

## Pilot pod at Hillsboro

A small pod (one rack-scale system, or the smallest unit the vendor will supply early) is installed at Hillsboro in month 10 to 12, on a temporary liquid cooling loop, to:

- Train the platform team and the facilities crew on liquid-cooled rack handling with the operations partner.
- Test the bring-up automation and node images before 434 racks arrive.
- Measure real power draw per rack under the customer's workload against the 120 kW assumption.
- Rehearse node replacement and fabric fault handling.

**NOTE:** You should verify the smallest unit the vendor will supply early.

This is the compute equivalent of the pilot row in Case 1: it replaces estimates with measurements before the measurements are expensive.

## Spares and failure handling

- Spares policy: a percentage of nodes, optics, and cables held on site from month 15. ***NOTE:** You should verify the percentage with the vendor's failure-rate guidance.*
- Node replacement runbook written in phase B, rehearsed on the pilot pod, exercised during burn-in.
- Vendor support contract with on-site response during bring-up and burn-in.

## Interfaces with other tracks

| Interface | With | Agreement needed |
|---|---|---|
| Rack positions, floor loading, coolant connections, cable paths | Facility | By month 7, so the hall is built for the racks that will arrive |
| Power-on sequence and load ramp | Facility commissioning | Bring-up cannot exceed the facility's commissioned load at any step |
| Facility Level 5 date | Facility | Bring-up start is gated on it; a facility slip is a compute slip |
| Acceptance definition | Customer | Agreed at charter; tested in burn-in; signed by month 21.5 |
| Training and runbooks | Operations readiness | Operations partner covers both facility and cluster operations in year one |

## Metrics reported weekly

- Allocation status and confirmed delivery dates
- Fabric design and order status
- Pilot pod milestones
- Racks delivered / installed / cabled / verified
- From bring-up: nodes healthy / total; fabric tests passed; failures replaced; burn-in hours complete
