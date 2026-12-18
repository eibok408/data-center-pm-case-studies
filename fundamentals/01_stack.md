# The mental model: five layers

Every data center conversation lives on one of five layers. When a term is unfamiliar, place it on the stack first; that tells you what constraint it belongs to and who owns it.

| Layer (top to bottom) | Components | Unit |
|---|---|---|
| Workloads and services | Cloud regions, availability zones, AI training and inference, storage | MW of demand |
| IT equipment | Racks, servers, accelerators, storage arrays, network fabric | kW per rack |
| Mechanical and cooling | Chillers, CRAH/CRAC units, aisle containment, liquid cooling, CDUs | kW of heat rejected |
| Electrical distribution | Utility feed, transformers, switchgear, UPS, batteries, generators, PDUs | MW, kVA |
| Site, shell, and utility | Land, permitting, substation interconnect, fiber, water, building shell | acres, MW, latency |

For an AI program there is a sixth layer that sits inside the IT equipment layer and has its own program: the compute cluster. See [04_ai_compute_layer.md](04_ai_compute_layer.md).

## Three habits that follow

1. **Capacity is measured in megawatts, not square feet.** A "100 MW campus" describes the IT load it can power. Floor area follows from density.
2. **The lower layers move slowest and cost the most to change.** A cooling redesign is a capital project; a workload move is a configuration change. Physical decisions are made years ahead of demand.
3. **Each layer has its own supplier base and lead time.** Utility interconnects can take years. Transformers and switchgear have been widely reported as multi-year lead items since 2022. Accelerators are allocation-constrained. Conventional servers arrive in weeks.

**NOTE:** You should verify current lead times for accuracy.

## One more

**Facility megawatts and IT megawatts are different numbers.** The utility, the generator vendor, and the interconnect agreement talk in facility power. The customer contract, the rack count, and the cluster size talk in IT power. The ratio between them is PUE. A program manager who does not keep them separate will under-request power or over-promise capacity. Case 2 turns on this.
