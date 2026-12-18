# Integrated schedule: Columbia Basin AI Campus

*As of month 2, under Option A. Three critical-path chains run in parallel and converge at the usable cluster. A schedule built from any one of them alone is wrong.*

## The three chains

| Chain | Owner | Description | Pace set by |
|---|---|---|---|
| Utility | PM, utility account manager | Interconnect agreement, substation co-funding, energization at month 18 and month 36 | The utility |
| Facility electrical | VP Infrastructure, Head of Procurement | Switchgear and transformer delivery, electrical room fit-out, Level 1 to 5 commissioning | Equipment vendors, then construction |
| Compute | Director of Platform Engineering | GPU allocation, staged delivery, fabric, rack integration, bring-up, burn-in | The accelerator vendor's allocation, then bring-up |

Everything else (shell construction, permitting, mechanical plant, operations readiness) has float against these three.

## Milestones, phase one

| Milestone | Month | Chain | Depends on |
|---|---|---|---|
| Interconnect study received | 1 | Utility | |
| Decision memo; Option A chosen | 2 | | Interconnect assessment |
| Long-lead electrical POs placed; GPU allocation requested | 2 | Facility electrical, Compute | Decision |
| Operations partner contracted | 2 | Operations readiness | Decision |
| County hearing | 4 | Permits | Community engagement from month 1 |
| Switchgear and transformer ship dates confirmed, or design change decided | 4 | Facility electrical | Vendor allocation or second vendor **[critical]** |
| GPU allocation confirmed with staged delivery dates | 4 | Compute | Vendor decision **[critical]** |
| Permits issued; design frozen | 6 | Permits, Facility | Hearing outcome |
| Renegotiation concluded, or Option B triggered | 6 | Customer | Customer decision |
| Back-end fabric design frozen; fabric ordered | 6 to 7 | Compute | Rack-scale system confirmed (GPU allocation) |
| Shell and electrical rooms complete | 13 | Facility | Permits |
| Switchgear and transformers on site | 14 | Facility electrical | Confirmed ship **[critical]** |
| Mechanical plant on site; CDUs installed | 15 to 16 | Facility mechanical | |
| First accelerator deliveries; rack integration starts | 15 | Compute | Allocation; staged over months 15 to 17 |
| Fabric installed and cabled | 16 to 17 | Compute | Fabric delivery; racks positioned |
| Utility energizes 60 MW | 18 | Utility | Substation work complete **[critical]** |
| Facility Level 5 commissioning complete | 18.5 | Facility | Energization; test load |
| Cluster bring-up starts (power-on, firmware, fabric validation) | 18.5 | Compute | Facility L5; all racks and fabric installed |
| Burn-in complete | 20.3 to 21.2 | Compute | Bring-up; 8 to 12 weeks |
| Customer training job running at scale; usable cluster accepted | 21.5 committed (20.3 internal target) | Compute, Customer | Burn-in; acceptance criteria |

**NOTE:** You should verify current burn-in durations for accuracy.

## Phases

| Phase | Months | Activities | Exit criterion |
|---|---|---|---|
| 0. Decide | 0 to 2 | Interconnect assessment. Decision memo. Long-lead POs and allocation request. Operations partner. Renegotiation opened. Bridge providers qualified. | COO decision; POs placed; allocation requested |
| 1. Design, permit, secure supply | 2 to 7 | Liquid-cooled reference design adapted (direct-to-chip, CDUs, evaporative towers with a dry cooling fallback). County hearing. Utility co-funding proposal. Switchgear and GPU allocation confirmed or re-planned. Fabric design frozen. | Permits issued; design frozen; critical items confirmed; renegotiation concluded or Option B triggered |
| 2. Build and integrate | 7 to 17 | Shell, electrical rooms, 60 MW electrical and mechanical plant. Crew training with the operations partner on a liquid cooling pilot at Hillsboro. Staged accelerator delivery, rack integration, fabric install. | Phase one mechanically complete; all racks and fabric installed |
| 3. Energize, commission, bring up | 17 to 21.5 | Utility energizes 60 MW. Facility L1 to L5. Cluster bring-up and burn-in. Customer job at scale. | Usable cluster accepted |
| 4. Phase two | 21.5 to 39.5 | Remaining capacity paced to the utility. Phase one lessons folded into phase two design. Operations partner transitions out by month 32. | 150 MW usable at about month 39.5, or earlier if the utility pulls forward |

## Where the chains interlock

- **Bring-up cannot start before facility Level 5.** A cluster cannot be powered on at scale until the facility proves it can carry the load. Facility commissioning at month 18.5 is therefore a compute milestone too.
- **Fabric design waits on the GPU allocation.** The rack-scale system the vendor allocates determines the fabric topology. Until item 7 in the long-lead register is confirmed, the fabric cannot be ordered.
- **Rack integration needs the building, not the power.** Accelerators can be installed and cabled from month 15 in an unenergized hall, which is why staged delivery from month 15 works against a month 18 energization.
- **Burn-in is the float sink.** Eight to twelve weeks between power-on and usable is the least understood phase on the program and the one most likely to absorb every other chain's slip. The committed month 21.5 date is the long end; the internal target is month 20.3 and the four weeks between them are the program's only buffer.

**NOTE:** You should verify current burn-in durations for accuracy.

## Schedule buffer

Four weeks at the program level between the short-end and long-end estimates for burn-in, reported weekly. No track carries its own buffer.
