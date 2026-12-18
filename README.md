# Data center and AI infrastructure: two program management case studies

![Isometric 3D view of Hall B in Case 1, with seven of ten pods converted from old 10 kW racks to new 30 kW racks under a fixed 6 MW power cap](images/hall_b_3d.png)

*Case 1, Hall B, week 7: seven of ten pods converted, all inside the same 6 MW feed.*

This is a structured self-study of data center and AI infrastructure, done from a program management perspective. I built it to learn how these facilities get powered, cooled, built, and filled with GPUs, and what the program manager is responsible for along the way.

It's organized as two fictional programs at one fictional company, written as the documents a program manager would produce: charters, integrated schedules, long-lead registers, risk registers, a decision memo, and status reports. Read a case folder in order and you read the program as it unfolded.

A quick word on how to use it. This isn't a design guide, so please don't treat it as one. It also doesn't stand in for hands-on facilities experience, which I don't have yet.

What it did give me is a working vocabulary across the facility, the utility, and the compute layer, and a feel for where these programs tend to break. The reading behind it is listed in [SOURCES.md](SOURCES.md), and my reference notes from that reading are in the [fundamentals](fundamentals/) folder.

Each case rests on a set of assumptions, and every one is listed in that case's assumptions and arithmetic document, either with its source or marked as chosen for the scenario. Any figure that can move, like lead times, prices, and equipment specs, has a NOTE telling you to verify it. If you work through the cases, check those against current sources before you repeat them anywhere.

## Case study company details

For my learning, I created a fictional company, [Cascadia Compute](company_brief.md): a mid-size cloud and AI infrastructure provider in the Pacific Northwest that started out in colocation and now sells GPU capacity to AI customers. I decided who the company is and what kind of work it does, then asked Claude to fill in the lower-level details, like its sites, how it operates, and the stakeholders who show up in both programs. Those details are in the company brief.

I put both programs at the same company on purpose. The stakeholders, the organizational weak spots, and the vocabulary carry over, so by the time you reach the harder program you already know the people.

## Case study programs

For the case studies, I had Cascadia Compute work through two programs. In the Quincy Retrofit, I have to raise rack density in two live, leased data halls with no new power and no downtime, and deliver a plan that states its margin. In the Columbia Basin AI Campus, I have to deliver a 150 MW GPU campus when the utility can only power a third of it by month 18, and deliver a decision leadership can actually make.

I set the high-level parameters for both cases, based on what I learned in my reading, and chose what each one should focus on. Claude generated the case documents from those parameters, and I worked each case through from there. The table below sums up both.

| | Case 1: The Quincy Retrofit | Case 2: The Columbia Basin AI Campus |
|---|---|---|
| Difficulty | Easier | Difficult |
| Problem | Raise rack density in two leased, live data halls from 10 kW to 30 kW per rack in nine months, with no new power and no downtime, while the customer refreshes their hardware underneath me | Deliver a usable 150 MW liquid-cooled GPU cluster on a greenfield site in 24 months when the utility can only energize a third of it by month 18 |
| PM ownership | Sequencing and risk inside a live facility, and a joint workstream where neither organization can move without the other | A plan that cannot close as written, framed as a decision for leadership, plus a compute workstream (allocation, fabric, bring-up) alongside the facility build |
| Definition of done | A plan with the margin stated and the two assumptions that would break it named | A decision memo with three options, a recommendation, and what leadership is accepting |
| Documents | [case_1_quincy_retrofit/](case_1_quincy_retrofit/) | [case_2_columbia_basin_ai_campus/](case_2_columbia_basin_ai_campus/) |

### Case 1 documents, in the order the program produced them

1. [The problem](case_1_quincy_retrofit/00_the_problem.md) \[A summary of what I'm being asked to solve, and what I was handed\]
2. [Assumptions and arithmetic](case_1_quincy_retrofit/01_assumptions_and_arithmetic.md) \[Every number, with the formulas needed to work the case\]
3. [Program charter](case_1_quincy_retrofit/02_program_charter.md)
4. [Integrated schedule](case_1_quincy_retrofit/03_integrated_schedule.md)
5. [Migration and the power ledger](case_1_quincy_retrofit/04_migration_and_power_ledger.md) \[A joint workstream run with the customer\]
6. [Change window plan](case_1_quincy_retrofit/05_change_window_plan.md)
7. [Risk register](case_1_quincy_retrofit/06_risk_register.md)
8. [Commissioning and acceptance](case_1_quincy_retrofit/07_commissioning_and_acceptance.md)
9. [What I would watch](case_1_quincy_retrofit/08_what_i_would_watch.md)

### Case 2 documents, in the order the program produced them

1. [The problem](case_2_columbia_basin_ai_campus/00_the_problem.md) \[What I'm being asked to solve, and what I was handed\]
2. [Assumptions and arithmetic](case_2_columbia_basin_ai_campus/01_assumptions_and_arithmetic.md) \[Every number, with the formulas needed to work the case\]
3. [Program charter](case_2_columbia_basin_ai_campus/02_program_charter.md)
4. [Interconnect assessment](case_2_columbia_basin_ai_campus/03_interconnect_assessment.md) \[Written in week 2\]
5. [Decision memo](case_2_columbia_basin_ai_campus/04_decision_memo.md) \[Written in week 4\]
6. [Long-lead register](case_2_columbia_basin_ai_campus/05_long_lead_register.md)
7. [Integrated schedule](case_2_columbia_basin_ai_campus/06_integrated_schedule.md)
8. [Compute workstream](case_2_columbia_basin_ai_campus/07_compute_workstream.md)
9. [Risk register](case_2_columbia_basin_ai_campus/08_risk_register.md)
10. [Status report, month 6](case_2_columbia_basin_ai_campus/09_status_report_month_6.md) \[Projected, to show the format\]
11. [Status report, month 12](case_2_columbia_basin_ai_campus/10_status_report_month_12.md) \[Projected, with my decisions for months 7 to 12\]

## Rerunning the numbers

[`capacity_model.py`](capacity_model.py) recomputes every number in both cases from the givens and assumptions, including Case 1's power ledger, its two competing throughput constraints, and the sensitivity tables. It uses only Python's standard library, so there's nothing to install.

```
python capacity_model.py
```

I don't write Python, but I'm familiar with it. I specified the model and worked the arithmetic, and Claude wrote the code. It's 463 lines of named values and arithmetic, so you can read it without a programming background.

Each case also has an **assumptions and arithmetic** document that walks the same derivations in plain language, step by step, labeling every figure as GIVEN, DERIVED, or ASSUMED. If you read nothing else, read those two.

## Practice sets for public use

The two cases above show a finished analysis. These [practice sets](practice/) don't, and you're welcome to use them. Each one gives you a short list of starting figures, pulled from things like a lease, a floor plan, a utility study, or a hardware spec, plus a few assumptions. You work out everything else yourself.

| Case | Difficulty | Learning summary |
|---|---|---|
| [Northgate](practice/case_A_northgate.md) | Easier | Whether power or floor space runs out first, and which direction PUE moves the numbers |
| [Fairview](practice/case_B_fairview.md) | Medium | Using PUE to free up capacity, picking the right unit of work, and finding whose pace sets the schedule |
| [Lodestar](practice/case_C_lodestar.md) | Hard | Facility megawatts versus IT megawatts, phasing a build around the utility's timeline, and the gap between power that's switched on and power you can actually use |

`practice/Practice_Workbook.xlsx` has a tab for each case. Type your answer into the yellow cell and the check column tells you right away whether it's correct. There's also a blank schedule grid for building the delivery plan from the figures you worked out. Full worked solutions are in [ANSWER_KEY.md](practice/ANSWER_KEY.md).

## Additional exercises using the same two cases

These [exercises](exercises/) hold both programs as one-page briefs, each with the givens, a figure, and five questions, and nothing worked out for you. Try these before reading the solved folders above, since those folders are the answer key.

## References you need to know

- [The five-layer model](fundamentals/01_stack.md)
- [Power, cooling, reliability, capacity](fundamentals/02_power_and_cooling.md)
- [The six tradeoffs](fundamentals/03_tradeoffs.md)
- [The AI compute layer](fundamentals/04_ai_compute_layer.md): GPUs, nodes, pods, the two networks, bring-up
- [What a program manager owns](fundamentals/05_what_a_pm_owns.md)
- [Sources](SOURCES.md)

## How I built this, in detail

I started with the reading in [SOURCES.md](SOURCES.md) and took notes as I went. Once I had the basics, I set the problem, the givens, and the core assumptions for both cases, along with several of the risks.

Claude, Anthropic's AI assistant, wrote the first drafts of the supporting documents: the charters, schedules, registers, the decision memo, and the month 6 status report. I then worked each case through. I completed the risk register, and I wrote the month 12 status report for Columbia Basin myself, including every decision in it.

Markdown was new to me when I started, and I had to learn a lot about formatting it to put this together. It turned out to be the easiest way to lay out what I was learning in a form GitHub displays cleanly. If you want to put your own projects on GitHub, learn Markdown first. It doesn't take long, and everything else gets easier after that.
