# Cascadia Compute: company brief

*Cascadia Compute is fictional. Any resemblance to a real operator is coincidental. The figures below were chosen to make the two programs realistic; none describe a real company.*

## Who they are

A mid-size cloud and AI infrastructure provider headquartered in Bellevue, Washington. Founded as a regional colocation operator, Cascadia moved into managed cloud services and, in the last two years, into GPU capacity for AI customers. Revenue is roughly evenly split between colocation, managed cloud, and AI compute, with AI the fastest-growing line.

## Footprint

| Site | Type | Capacity | Status |
|---|---|---|---|
| Quincy, WA | Leased colocation, two halls | 12 MW IT load | Operating; Case 1 |
| Hillsboro, OR | Owned | 20 MW IT load, air-cooled, 15 kW per rack reference design | Operating |
| Columbia Basin, WA | Greenfield, owned land | Planned 150 MW IT load | Case 2 |

## How they operate

- **Build and lease mix.** Leases where speed matters, builds where control and scale matter. Leadership has been reluctant to build since a 2023 cost overrun at Hillsboro.
- **Reference designs.** Hillsboro was built to an air-cooled reference design. Cascadia has never operated liquid cooling at scale and has never run a GPU cluster larger than a few hundred accelerators.
- **Procurement.** A small team, strong on IT hardware, thin on electrical and mechanical plant. Framework agreements with one switchgear vendor and one generator vendor. GPU and network purchases to date have gone through a single systems integrator.
- **Resilience model.** Colocation customers expect Tier III-equivalent concurrent maintainability. Cloud and AI customers are offered multi-site resilience instead.

## Stakeholders that recur in both programs

| Role | Priorities |
|---|---|
| Chief Operating Officer (program sponsor) | Revenue commitments, capital discipline, no repeat of Hillsboro |
| Chief Financial Officer | Penalty exposure, capital versus lease, cash timing |
| VP Infrastructure | Schedule, reference design integrity, operations readiness |
| Director of Facilities Operations | Uptime during change, crew skills, maintainability |
| Director of Platform Engineering (Case 2) | Cluster architecture, network fabric, bring-up, what "usable" means |
| Head of Procurement | Lead times, supplier concentration, contract terms |
| AI customer account lead | Delivery dates, penalties, capacity ramp |
| Utility account manager (external) | Interconnect queue, load forecasts, rate structure |
| County planning department (external) | Permits, water, community impact |
| Colocation landlord (Case 1, external) | Lease terms, change approvals, other tenants |

## Why one company for both programs

The easier program teaches the vocabulary and the discipline of running a program inside a live site. The harder one reuses the same stakeholders and the same organizational weaknesses (thin electrical procurement, no liquid cooling experience, no large-cluster experience, leadership wary of building) so the reader sees how those weaknesses become program risks when the scale changes.
