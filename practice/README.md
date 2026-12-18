# Practice set: three cases you solve yourself

The two worked cases in this repository show a finished analysis. These three do not. You are given the lease, the floor plan, the utility's study and the customer's hardware spec, and you derive everything else.

## What is here

|File|What it is|
|-|-|
|[case\_A\_northgate.md](case_A_northgate.md)|Easier. Does power or space bind, and which direction PUE runs.|
|[case\_B\_fairview.md](case_B_fairview.md)|Medium. PUE as a capacity lever, the unit of work, and whose throughput binds.|
|[case\_C\_lodestar.md](case_C_lodestar.md)|Hard. Facility vs IT megawatts, phasing against a utility, energized vs usable.|
|[Practice_Workbook.xlsx](Practice_Workbook.xlsx)|Type your answers in; it tells you whether each one is right. Also holds the blank schedule grid.|
|[ANSWER\_KEY.md](ANSWER_KEY.md)|Worked solutions with the reasoning. Do not open it until you have attempted the case.|

## How to work them

1. Read the brief. Write down what you were given and what you have to find.
2. Open the matching tab in the workbook. Compute each value on paper or with a calculator and type the number into the yellow cell. The check column tells you immediately.
3. Work the steps in order; later ones build on earlier ones.
4. After Case B, open the Schedule tab and build the delivery schedule from the pod count and the binding rate you derived.
5. Only then read the answer key, and read it for the reasoning rather than the numbers.

## The one rule that causes most mistakes

PUE is total facility power divided by IT power.

```
facility power = IT power x PUE        going up,   you MULTIPLY
IT power       = facility power / PUE  going down, you DIVIDE
```

Every case has at least one step where getting that backwards gives a plausible but wrong answer. Before using any power figure, ask which one it is. A utility sells facility power. A colocation lease usually sells IT power, often called critical power. A customer contract is usually written in IT power.

## What these are not

They are practice problems, not portfolio pieces. The companies and sites are fictional and the figures were chosen to make the arithmetic instructive. If you publish anything from this folder, publish your own worked solution and say plainly that the scenario is constructed.

