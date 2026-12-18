# Power, cooling, reliability, and capacity

The vocabulary the cases depend on. Two sentences per term is the target depth.

## Power

The path: utility grid → substation and transformer → switchgear and automatic transfer switch → UPS and batteries → PDU and busway → rack PDU and servers. Backup generators feed in at the switchgear; the UPS carries the load for the seconds it takes them to start.

| Term | Definition | Importance |
|---|---|---|
| Utility interconnect | The agreement and physical tie to the grid at a substation | Often the longest-lead item on the program; the utility owns its schedule |
| Switchgear, transformers | Heavy electrical equipment that routes, steps down, and protects power | Long lead, high cost, supplier-concentrated |
| UPS | Batteries plus power electronics that carry the load between grid loss and generator start | A major capex and maintenance line |
| Generators | Diesel or gas engines for extended outages | Fuel contracts, permitting, emissions rules, monthly tests |
| PDU, busway | Distribution from room level to rows and racks | Determines how flexibly a room can be re-densified later |
| Critical load vs. total load | IT power versus everything the building draws | The two inputs to PUE |

## Cooling

Rack density decides the cooling architecture. Boundaries are approximate and move as hardware changes.

**NOTE:** You should verify current published figures for accuracy.

| Density band | Architecture |
|---|---|
| Roughly 3 to 15 kW per rack | Traditional air: raised floor, CRAC units |
| Roughly 15 to 40 kW | Air with hot/cold aisle containment, rear-door heat exchangers |
| Roughly 40 to 120 kW | Direct-to-chip liquid (cold plates and CDU), air for the remainder |
| 120 kW and up | Full liquid: direct-to-chip at scale or immersion |

| Term | Definition |
|---|---|
| CRAC / CRAH | Computer room air conditioner (refrigerant) or air handler (chilled water); the classic room-level unit |
| Hot/cold aisle containment | Racks face each other so cold supply and hot exhaust never mix; cheap, large efficiency gain |
| Rear-door heat exchanger | A water-cooled coil on the back of the rack; extends air cooling into the 30 to 40 kW range |
| Free cooling / economizer | Outside air or water instead of running chillers, when the climate allows |
| Direct-to-chip | Cold plates on the CPU or accelerator with a coolant loop |
| CDU | Coolant distribution unit: heat exchanger and pumps isolating the facility water loop from the rack loop |
| Immersion | Servers submerged in dielectric fluid; highest density, biggest operational change |
| Dry cooling vs. evaporative | Dry coolers reject heat to air and use no water but more electricity; evaporative towers use water and less electricity |
| WUE | Water usage effectiveness, liters per kWh of IT energy; the companion to PUE |

Reference reading: [Schneider Electric White Paper 110, The AI Disruption](https://www.se.com/ww/en/download/document/SPD_WP110_EN/) and [White Paper 133, liquid cooling architectures](https://www.se.com/ww/en/download/document/SPD_WP133_EN/).

## Reliability

- **N**: exactly the capacity the load needs. Any failure drops load.
- **N+1**: one spare component. Survives one failure, not a whole-path outage.
- **2N**: two fully independent paths. Survives a full path failure at roughly double the electrical capex.

[Uptime Institute Tiers](https://uptimeinstitute.com/tiers): Tier I (basic capacity), Tier II (redundant capacity), Tier III (concurrently maintainable: any component can be serviced without dropping load), Tier IV (fault tolerant). Hyperscalers generally do not certify to Tiers; they push resilience into software through multiple availability zones. Use Tier language with colocation and enterprise teams, availability-zone language with cloud teams. See the [Uptime Institute explainer](https://journal.uptimeinstitute.com/explaining-uptime-institutes-tier-classification-system/).

## Capacity and efficiency

**PUE** = total facility power / IT power. A PUE of 1.25 means that for every watt the servers use, the building burns another quarter watt on cooling, conversion losses, and lighting. Industry averages have sat in the high 1.5s for years; the best hyperscale sites report near 1.1.

**NOTE:** You should verify current published figures for accuracy.

PUE is easy to game and easy to misread. A cold-climate site with free cooling beats a hot-climate site regardless of design quality, and PUE says nothing about water or carbon. Treat it as a first-look metric.

The capacity arithmetic behind both cases: IT load = facility power / PUE, and racks = IT load / rack density, and accelerators = racks × accelerators per rack. [`capacity_model.py`](../capacity_model.py) runs it for Quincy and Columbia Basin.

## Commissioning levels

| Level | Name | Confirms |
|---|---|---|
| L1 | Factory acceptance | Equipment meets spec before it ships |
| L2 | Site inspection | It arrived undamaged and as specified |
| L3 | Installation verification | It is installed correctly: connections, voltages, leak checks |
| L4 | Functional test | Each system works on its own under load |
| L5 | Integrated systems test | Everything works together under full simulated load, including failure scenarios |

On an AI program, cluster bring-up and burn-in follow L5 before the cluster is usable. See [04_ai_compute_layer.md](04_ai_compute_layer.md).
