# The AI compute layer

*What sits on top of the facility in an AI program, at the depth a program manager needs: enough to sequence it, not enough to design it. Numbers here go stale in months.*

## Why a facility program manager needs this

An AI customer is buying a usable cluster, not energized halls. The chain from accelerator allocation to a running training job is as long as the chain from switchgear order to energization, and it ends after the facility chain does. A program that treats compute as "the IT team's problem after commissioning" discovers at month 18 that the customer's date is at month 20 and the cluster is not usable until month 22.

## The units

| Unit | Definition | Importance |
|---|---|---|
| Accelerator (GPU or equivalent) | The chip that does the training arithmetic | The allocation-constrained, long-lead item. Procurement is a vendor decision, not a purchase order. |
| Node | A server with several accelerators, CPUs, memory, and network interfaces | The unit of failure and replacement during bring-up |
| Rack-scale system | A rack (or a few) sold as one integrated unit: nodes, in-rack networking, power, and liquid cooling manifolds | The unit the vendor allocates and ships. Determines rack density, cooling connections, and fabric topology. |
| Pod or scalable unit | A group of racks connected by one tier of the back-end network | The unit of bring-up and the unit most programs stage deliveries in |
| Cluster | All pods connected into one machine | What the customer is buying |

**NOTE:** You should verify current published figures for accuracy.

## The two networks

| Network | Traffic | Importance |
|---|---|---|
| Back-end (compute fabric) | Accelerator-to-accelerator traffic during training. Very high bandwidth, very low latency. Built on InfiniBand or high-speed Ethernet with its own switches, optics, and cabling. | Its own long-lead item (20 to 30 weeks). Its topology depends on the rack-scale system, so it cannot be ordered until allocation is confirmed. Cabling is a construction-scale task. |
| Front-end (and storage) | Everything else: job scheduling, data loading from storage, management, user access | Shorter lead, conventional. Storage sizing and bandwidth are part of "usable." |

**NOTE:** You should verify current published figures for accuracy.

## Training versus inference

| | Training | Inference |
|---|---|---|
| Workload | Long jobs across the whole cluster; the fabric is the bottleneck | Many short jobs; fewer accelerators per job; latency to users matters |
| Density and cooling | Highest density, liquid cooling | High but often lower; can be air or liquid |
| Reliability | A failed node can stall a job across the cluster; spares and fast replacement matter | Individual failures are routed around |
| Site selection | Power first, latency rarely | Latency and proximity to users matter more |

Both cases in this repository are training clusters.

## Bring-up and burn-in

The phase between facility commissioning and a usable cluster, and the least understood one on most programs.

| Step | Activity | Typical duration |
|---|---|---|
| Power-on in pods | Racks energized pod by pod within the facility's commissioned load | Days per pod |
| Firmware and images | Every node brought to the baseline firmware and OS image | Overlaps power-on |
| Node health | Each node tested; infant-mortality failures replaced from spares | First two weeks |
| Fabric bring-up and validation | Back-end network configured; bandwidth and latency tested at scale; isolated or degraded links fixed | Two to four weeks |
| Burn-in | Acceptance workload run continuously; failure rate tracked against the vendor's guidance; failures replaced | Two to six weeks |
| Scale test | The customer's reference job across the full cluster at the agreed fraction of theoretical throughput | One to two weeks |

**NOTE:** You should verify current published figures for accuracy.

Eight to twelve weeks total is a planning range. It runs after every other chain has finished, so every upstream slip lands in it. Put the program buffer here.

## What "usable" should mean in the contract

Agree it at charter, in writing, with the customer. A workable definition:

- All accelerators installed, powered, and healthy.
- Fabric validated at full scale.
- Burn-in complete with failure rate inside an agreed threshold.
- The customer's reference job running at scale at an agreed throughput fraction.
- Monitoring, scheduling, and failure-handling runbooks in place.

A contract that defines delivery as "capacity energized" is a contract that pays penalties on a cluster the customer cannot use.

## What the program manager owns on the compute side

- Treating allocation as a critical-path item with its own owner and weekly status from month 1.
- The interface between compute and facility: rack positions, floor loading, coolant connections, cable paths, the power-on sequence, and the facility Level 5 date that gates bring-up.
- A pilot pod, on a temporary loop if needed, to rehearse bring-up and measure real rack power before the full delivery.
- The definition of usable, and the acceptance test that proves it.
- Spares, vendor support, and runbooks as deliverables, not afterthoughts.

Case 2's [compute workstream plan](../case_2_columbia_basin_ai_campus/07_compute_workstream.md) applies all of this.
