# Case A: Northgate Hall 3

*Easier. Work it in the "Case A Northgate" tab of the workbook.*

## The situation

Cascadia leases Hall 3 at the Northgate colocation facility. A customer wants to deploy into it.

The lease sells **critical power**, which is IT load: what the customer's equipment draws. The landlord's own plant draws more than that, because cooling and electrical losses sit on top, and the ratio between the two is the hall's PUE. The landlord cares about the larger number because it sizes their plant and their utility bill. The customer cares about the smaller one because it is what they can plug in.

Your job is to tell the customer how many racks they can actually power, how much floor they will leave empty, and what the landlord's plant has to carry. Then the customer changes their hardware and you do it again.

## What you are given

| # | Given | Value | Source |
|---|---|---|---|
| G1 | Critical (IT) power in the lease | 2,400 kW | Lease |
| G2 | Physical rack positions in the hall | 400 | Floor plan |
| G3 | Hall PUE | 1.4 | Landlord's published figure |
| G4 | Customer density, first hardware | 8 kW per rack | Customer spec |
| G5 | Customer density, second hardware | 15 kW per rack | Customer spec, revised |
| G6 | Additional IT power the landlord offers | 600 kW | Landlord proposal |

## What to find

1. Racks that can be powered at the first density
2. Rack positions left empty at the first density
3. Which binds at the first density: power or space
4. Facility power the landlord's plant draws at full IT load
5. Cooling and electrical overhead at full IT load
6. Racks that can be powered at the second density
7. Rack positions left empty at the second density
8. Extra racks the additional power would support, at the second density
9. Total racks after taking the additional power
10. Facility draw after taking the additional power

## Then answer in a sentence each

- The customer says "the hall has 400 positions so we can deploy 400 racks." What is wrong with that?
- The landlord offers the extra 600 kW at a premium. What would you need to know about the customer's roadmap before recommending it?
- Nothing in this case changes the hall's PUE. If you could improve it, what would that do to the answers, and would it help the customer or the landlord more?
