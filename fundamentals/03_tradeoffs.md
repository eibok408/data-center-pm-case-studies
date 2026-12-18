# The six tradeoffs

Each tension with its tradeoff, the deciding factor, and an example from the cases.

| Tension | Tradeoff | Deciding factor | Case example |
|---|---|---|---|
| Redundancy vs. capex | N+1 is cheaper; 2N survives a whole-path failure. Each step up roughly doubles the electrical plant on that path. | Workload criticality. Cloud and AI providers accept lower building redundancy and get resilience from multiple sites, or accept that a training job can checkpoint and restart. | Cascadia's colocation customers expect Tier III-equivalent; its AI customer is offered multi-site resilience instead |
| Air vs. liquid cooling | Air is mature and cheap per rack but caps density. Liquid supports AI densities but adds plumbing, leak risk, and new operating skills. | Rack density. Above roughly 40 to 60 kW per rack, air stops being an option. | Case 1 stays on air at 30 kW with rear-door exchangers; Case 2 is liquid at 120 kW and the team has never run it |
| Energy vs. water | Evaporative cooling cuts electricity but consumes water. Dry cooling does the reverse. | Local water stress, community opposition, climate. | Case 2 designs for evaporative towers because power is the scarcer input there, and keeps dry cooling as the fallback in case the water right is denied |
| Build vs. lease | Self-build gives control and lower unit cost at scale but takes years. Colocation is faster and shifts capex to opex. | Speed to market. Even hyperscalers lease heavily when demand outruns their construction pipeline. | Case 1 is a leased site; Case 2's Option B is a lease bridge for a build that cannot land on time |
| Site selection | Cheap, available power vs. proximity to users vs. water, incentives, permitting, fiber. | Power availability now dominates for training; latency still matters for inference. | Case 2's site was chosen for owned land and the utility relationship; the interconnect study is what the choice did not control |
| Standard design vs. flexibility | A repeatable reference design deploys fast and trains crews once. It absorbs density jumps poorly. | How fast the workload mix is changing. | Cascadia's air-cooled reference design at 15 kW cannot be reused for Case 2 |

**NOTE:** You should verify current published figures for accuracy.

## Power is the binding constraint

The [IEA's Energy and AI report](https://www.iea.org/reports/energy-and-ai) (April 2025) projected that global data center electricity demand would more than double by 2030 to around 945 TWh, with AI as the main driver, and that data centers would account for almost half of US electricity demand growth over that period. The April 2026 follow-up, [Key Questions on Energy and AI](https://www.iea.org/reports/key-questions-on-energy-and-ai), updates the picture. Read both executive summaries.

Program impact:

- Site selection has shifted toward wherever power can be secured, even with weak latency or fiber.
- Operators sign long-term power purchase agreements, explore on-site generation, and in some cases contract for nuclear capacity.
- Utilities and regulators are program stakeholders. Interconnect queues and rate cases can move a schedule more than any contractor. This is the whole premise of Case 2.
- Efficiency (PUE, WUE, workload scheduling) is a strategy lever: every avoided megawatt is capacity you do not have to source.

**NOTE:** You should verify specific deals before citing them.

## The supply chain angle

In 2024 to 2026 the critical path of a data center program has commonly run through equipment, not construction. Transformers, switchgear, and generators have been widely reported as multi-year lead items with a concentrated supplier base, and accelerators are allocated by their vendors rather than simply purchased. The industry response: early supplier commitments, reserved production slots, standardized specifications to pool demand, direct vendor relationships alongside integrators, and second-sourcing programs. Both cases turn on a long-lead procurement decision made before design is final.

**NOTE:** You should verify current lead times for accuracy.
