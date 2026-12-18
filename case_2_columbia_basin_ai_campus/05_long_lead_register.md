# Long-lead register: Columbia Basin AI Campus, phase one

*As of month 2, after the decision. An item is on this register when its quoted lead time exceeds the schedule float available for it. Reviewed weekly at program review until every item is on site. All lead times are quoted ranges, and the register exists to replace them with confirmed dates.*

## Target dates that drive this register

- Facility energization: month 18
- Facility Level 5 commissioning complete: month 18.5
- Cluster bring-up start: month 18.5
- Usable cluster acceptance: month 21.5 committed, month 20.3 internal target

## Register

| # | Item | Chain | Quoted lead time | Required on site | Latest order date | Ordered | Confirmed ship | Status | Owner |
|---|---|---|---|---|---|---|---|---|---|
| 1 | Medium-voltage switchgear, phase one | Facility electrical | 80 to 120 wk | Month 14 | Already late (80 wk from month 2 lands at month 20.5) | Month 2, wk 2 | Pending | **Red.** At the long end of the quote, delivery is month 30. Pursuing vendor allocation from an existing slot; second vendor quoting. | Head of Procurement |
| 2 | Large power transformers, phase one | Facility electrical | 80 to 120 wk | Month 14 | Already late, same as item 1 | Month 2, wk 2 | Pending | **Red.** Same exposure as item 1. Design adapted to accept either vendor's unit. | Head of Procurement |
| 3 | Generators, phase one | Facility electrical | 50 to 70 wk | Month 15 | Month 4 | Month 2, wk 3 | Pending | Amber. Inside float at the short end. | Head of Procurement |
| 4 | UPS modules and batteries | Facility electrical | 30 to 40 wk | Month 15 | Month 6 | Month 3 | | Green | Head of Procurement |
| 5 | Cooling towers, or dry coolers if the water right is denied | Facility mechanical | 40 to 55 wk | Month 15 | Month 3 | Month 3 | | Amber | VP Infrastructure |
| 6 | Coolant distribution units | Facility mechanical | 30 to 45 wk | Month 16 | Month 5 | Month 3 | | Green | VP Infrastructure |
| 7 | GPU allocation, phase one (about 31,000 accelerators in rack-scale systems) | Compute | 40 to 60 wk from allocation confirmation | Month 17, staged deliveries from month 15 | Month 3 | Request placed month 2, wk 2 | Allocation not yet confirmed | **Red.** Allocation is the gate, not the PO. Working through the integrator and directly with the vendor. | Director of Platform Engineering |
| 8 | Back-end network fabric: switches, optics, cabling | Compute | 20 to 30 wk | Month 16 | Month 9 | Design freeze month 6, order month 7 | | Amber. Fabric design depends on the rack-scale system confirmed in item 7. | Director of Platform Engineering |
| 9 | Front-end and storage network | Compute | 12 to 20 wk | Month 16 | Month 11 | | | Green | Director of Platform Engineering |
| 10 | Storage systems for the cluster | Compute | 16 to 24 wk | Month 17 | Month 11 | | | Green | Director of Platform Engineering |
| 11 | Commissioning test load, facility (load banks) | Commissioning | 8 to 12 wk | Month 17 | Month 14 | | | Green | VP Infrastructure |
| 12 | Operations partner contract | Operations readiness | n/a (negotiation) | Month 6 (start of crew training) | Month 3 | Signed month 2, wk 2 | | Green | Director of Facilities Operations |

## What the register says

Three items are red and they are the program:

- **Items 1 and 2 (switchgear, transformers).** At the long end of the quoted range, delivery is month 30 against a month 14 need. The only paths to month 14 are a vendor allocation from an existing production slot, a second vendor with a shorter quote, or a design change to accept whatever equipment is available sooner. All three are in motion. If none lands by month 4, phase one energization moves and the decision memo's phase one date moves with it.
- **Item 7 (GPU allocation).** The purchase order is not the gate; the vendor's allocation decision is. Until allocation is confirmed, the compute chain has no date. This is the item most facility-led programs discover late.

## Rules for this register

- An item is red when its latest order date has passed without confirmed ship, or when the long end of its quote misses the required date.
- Every red item has a named owner and a weekly update at program review.
- No item leaves the register until it is on site and inspected (Level 2).
- When a quoted range is replaced by a confirmed date, the confirmed date goes in the Confirmed ship column.
