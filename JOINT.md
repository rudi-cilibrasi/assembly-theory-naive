# When the best individual plans make a worse joint plan

18 December 2026 · [Main analysis](ANALYSIS.md) · [Proofs](THEORY.md#hardness-with-individually-maximal-targets) · [Run the checks](checks/README.md)

**Fusaric acid costs nine joins in one drawing and ten in another. With coumarin, the ten-join drawing wins.** Our independent calculation gives 12 joins together, against 13 with the cheaper drawing. The molecules have stayed the same. What changed is which fragments the drawings let the calculation reuse.

That is the most useful result in the two papers [Wawrzyniec Bieniawski suggested](https://x.com/bnwsk34811/status/2133953505693954123). It matters to anyone building a chemical similarity measure from shared substructures. It also sharpens the [Occam’s razor objection](ANALYSIS.md). Much of the vocabulary translates directly into optimization language. After translation, there are still substantive questions about **which constraints to impose and which representations to compare**.

* **The August paper** by Szymon Łukaszyk and Piotr Masierak, [*Assembly Theory: Optimal Joint Assembly Spaces and Assembly Space Energy*](https://doi.org/10.3390/math14162950), studies strings, incompatible choices of intermediate results, and a cost based on depth. Read it with the [15 December follow-up by Łukaszyk, Masierak, Newton and Tworz](https://doi.org/10.59973/ipil.482), which refutes its first three conjectures.
* **The December preprint** by Wawrzyniec Bieniawski, Szymon Łukaszyk, Piotr Masierak and Szymon Tworz, [*General Assembly Spaces of Assembly Theory and Molecular Assembly Index*, v1](https://www.preprints.org/manuscript/202612.1568), extends the definitions to graphs and other objects. It was posted on 15 December and has not undergone peer review.

## Three questions about shared work

For strings, start with free letters. Pay one unit to concatenate two available values and reuse any result freely. A plan is a [binary straight-line program](THEORY.md#exact-equivalence-and-historical-priority). A target’s individual cost inside a program counts all distinct joins on which that output depends, even if they also serve other outputs.

| Short name here | Paper’s index | What must the smallest joint program do? |
|---|---|---|
| C | Collective, CASI | Produce every target. Any output may use more than its standalone minimum. |
| M | Multiplicity, MASI | Give each target a shortest individual plan. Allow different constructions of the same value in different plans. Merge identical histories. |
| S | Singly, SASI | Also require a single construction for each value throughout the program. |

C is the multi-output version of the familiar compression problem. For unary words, replace every string by its length and every join by addition. This gives the [addition-sequence problem of Downey, Leong and Sethi (1981)](https://doi.org/10.1137/0210047). The August paper explicitly uses that correspondence. For molecular graphs, [Liu et al. (2021)](https://doi.org/10.1126/sciadv.abj2465) studied shared construction, and [Seet et al. (2025), Definitions 3.2–3.4](https://doi.org/10.1021/acs.jcim.5c01964) already minimize the size of a pool containing a set of fragments.

M and S ask a more restrictive question. In the August paper’s Proposition 3, both `00001001` and `00100101` need four joins. The first forces `001 = 00 + 1` in every shortest plan. The second forces `001 = 0 + 01`. Keeping both histories also keeps two histories for any result that depends on those different constructions. M is eight. S is undefined. C is only six, as this program shows.

```text
A = 0 + 0      = 00
B = A + 1      = 001
D = B + B      = 001001
X = A + D      = 00001001
E = 0 + 1      = 01
Y = D + E      = 00100101
```

Here X depends on four joins and Y on five. Spending one extra join on Y in isolation saves two across the pair. Simply merging nodes by their text would hide the conflict over which parents built B.

For any finite set of constructible targets, C ≤ M ≤ S ≤ the sum of individual costs whenever S exists. M always exists since one can keep separate histories. In a collective optimum one can redirect every use of a duplicate value to its earliest construction and prune unused steps. This works for the preprint’s general operation because the legal products depend only on the two **values**. If M equals C, a minimum M solution cannot have a duplicate, so S exists and equals both. These conclusions require no assumption about how likely any plan is in nature.

### What the eight-bit data say

We enumerated plans independently and matched **all 32,640 unordered pairs** of distinct eight-bit words in the [authors’ workbook](https://github.com/szluk/AssemblyTheory/blob/f25450887f793090c4b4f89bd2e98bceb80f6135/SASI-MASI-CASI_N8_b2.xlsx). All three size columns and all three minimum-energy columns agreed, including missing S values. This is a separate experiment from the [ten-bit comparison with Re-Pair](CHECKS.md).

| Extra joins imposed by individual optimality, M − C | Pairs | Of which S is undefined |
|---:|---:|---:|
| 0 | 26,593 | 0 |
| 1 | 5,121 | 12 |
| 2 | 866 | 4 |
| 3 | 60 | 0 |

For **6,047 pairs** the best individual plans miss a collective saving. For example, `00101011` and `00001010` each cost five. Their shortest plans share no constructed value. Yet one can build `00`, `10`, `1010`, `001010`, and `11`, then finish both outputs in two more joins. The saving of three measures the benefit of **replanning**. Interpreting it as three fragments in the intersection of the two shortest plans would be wrong. This distinction also matters when interpreting Jaccard-like overlap scores such as [Seet et al., Eq. 7](https://doi.org/10.1021/acs.jcim.5c01964).

### The December corrections

The [follow-up, Theorems 2.1–2.3](https://ipipublishing.org/index.php/ipil/article/download/482/254/1642), supersedes three August conjectures. We rechecked these witnesses independently.

| Conjecture | Counterexample | Calculation |
|---|---|---|
| 1. All unary pairs admit S. | Lengths 382 and 1387 | M = 21. No compatible pair of shortest plans exists. |
| 2. Whenever S exists for a pair, M = S. | Lengths 77 and 83 | C = 10, M = 13, S = 14. |
| 3. When C < S for a pair, energy selects a unique S plan. | `00001` and `00101` | C = 5, S = 6. Two S plans tie at energy 26. |

The failures leave the size inequalities intact. They also transfer to the preprint’s idealized unbranched chains with a single atom type and bond type, since every connected fragment is a path and its length in bonds determines its type. Thus even **two** such molecular targets can lack S.

## What the energy measures

The August paper assigns depth zero to letters and one plus the larger parent depth to a join. Its Dirichlet energy sums squared depth differences over the input edges, counting both uses of a repeated operand. One parent is exactly one level below the output. For parent depths differing by $g$, the two edges therefore contribute

$$1 + (1+g)^2 = 2 + 2g + g^2.$$

A plan with $r$ joins costs at least $2r$. This is a precise preference for combining results of similar dependency depth. Delay either operation in real time and the score stays fixed. The historical analogies in §5 would need independent evidence that a depth gap predicts search effort, elapsed time or innovation. The formula supplies no chemical energy in joules.

**The order of optimization matters.** Definition 7 minimizes energy among shortest plans. Definition 6 minimizes energy across all plans. At unary length 13 the best five-join plan costs 18 energy units, while a six-join plan costs 15. At length 25, the paper’s Table A2 correctly compares two six-join alternatives. The best at depth five costs 27, and the best at depth six costs 24. The accompanying §3 wording about minimum energy needs the shortest-plan qualification.

Here is a depth-five construction of 25 with energy **19** when extra joins are permitted.

```text
2 = 1+1    3 = 1+2    4 = 2+2    6 = 3+3
7 = 3+4   12 = 6+6   13 = 6+7   25 = 12+13
```

Only the construction of 3 has unequal parent depths. Seven joins cost two each and one costs five. [Enumeration](checks/unary.py) finds no cheaper plan, allowing equal values at different depths. Thus the example establishes a trade-off **among shortest programs**. The unrestricted energy minimum can attain the shallowest possible depth here. Neither observation establishes statistical independence of depth and energy.

## What changes for molecules

The preprint’s Definition 11 uses connected, simple graphs with atom and bond labels. Each **one-edge fragment of any allowed bond order** is free. One operation takes disjoint copies of two fragments and identifies one or more pairs of equally labelled atoms. Edges survive, and identifying several pairs can close a ring in one step. A fragment need not be stable or isolable. Even with the same two inputs, different attachment choices can produce different graphs. A lossless description would have to specify enough to recover those choices.

Definitions 12–16 separate a graph from the molecule it represents. For the examples, the permitted drawings differ in the placement of single and double bonds in aromatic systems (Kekulé structures). Isomorphic drawings count once. Minimize over the allowed drawings for an individual molecule. For a collection, choose one drawing of each molecule and minimize the joint cost over those choices.

This makes the minimum invariant to which drawing the input file happened to use **provided the same full equivalence class is searched**. The equivalence rule still matters. An aromatic bond label, different hydrogen conventions, stereochemistry or a different policy on chemical identity can change the problem. The authors report a range of 12–16 for six nonisomorphic drawings of gossypol. We did not independently optimize that 41-bond example.

### Testing Proposition 1

We encoded the targets as labelled graphs and solved the individual and joint problems independently. The [authors’ diagrams](https://github.com/szluk/AssemblyTheory/blob/f25450887f793090c4b4f89bd2e98bceb80f6135/GAS%26MAI/spaces.pdf) give useful witnesses. A drawing of a construction establishes an upper bound. Our [optimization and enumeration](checks/README.md#how-the-graph-check-works) also test whether a cheaper construction exists.

| Targets and drawing choices | Fusaric acid F1, 9 alone | Fusaric acid F2, 10 alone |
|---|---:|---:|
| Coumarin C1, 6 alone | 13 | **12** |
| Coumarin C2, 7 alone | 13 | **12** |
| Toluene (4) and 5-hydroxyferulic acid H1 (9) | 17 | **16** |
| Toluene (4) and 5-hydroxyferulic acid H2 (9) | 17 | **16** |

Entries are collective costs for fixed drawings. F1 has a double bond between the ring nitrogen and the adjacent carbon bearing the carboxyl group. F2 moves it to the other side of the nitrogen. This changes which connected pieces of the carbon skeleton match other molecules. The extra standalone cost is outweighed by improved reuse.

For the three-molecule example one can isolate **three distinct effects**.

| Constraint added, in order | Minimum joins | Increase |
|---|---:|---:|
| Choose drawings and plans jointly (CMAI) | 16 | — |
| Require individually cheapest drawings, still optimize plans jointly | 17 | 1 |
| Also require individually shortest plans, allowing different histories (MMAI) | 20 | 3 |
| Also require one history per fragment (SMAI) | 21 | 1 |
| Build independently without sharing | 22 | 1 |

The middle value of 17 is important. Only **one** of the five joins between 16 and 21 comes from the choice of drawing. Three come from insisting on individually shortest plans, and one from insisting on consistent histories. Figure 6 illustrates the last conflict with two constructions of the same 1-butene fragment. These are alternative bookkeeping histories. They give no count of molecules in a sample.

### Can one target stand in for many?

Yes, under the stated rules. The preprint’s Theorems 2 and 3 give the same exact reduction. Put a different fresh separator between each pair of consecutive words, or connect the disjoint target graphs in a tree with a different fresh edge label on each bridge. For $m$ targets, the cost of that combined object is

$$C + 2(m-1).$$

Building the targets first attains the upper bound. For the reverse direction, unfold a plan into a tree. Collapse maximal pieces containing no marker. With $p$ such pieces and $m-1$ markers, there are $p+m-2$ internal joins left. None can be reused because each contains a marker occurring once. The pieces within each target can be rejoined in at most $p-m$ steps in total. For graphs, the pieces partition the edges, may share vertices and can be ordered by connected growth within each target. The difference is exactly the claimed overhead.

The string argument uses a [familiar unique-symbol technique](https://ii.uni.wroc.pl/~aje/WordEq2015/papers/Charikar.pdf#page=3), also visible in [our grammar reduction](THEORY.md#a-direct-check-for-unrestricted-joins-and-a-growing-alphabet). The connected-graph extension is useful for running a single-target solver. It needs artificial bond labels, support for the enlarged graph, and the specified join rules. A solver enforcing additional valence constraints might reject the input. The reduction still leaves the search over drawings in Corollary 2.

## What to call the method

**Molecular fragment reuse** describes the chemical application. **Minimum molecular join count** names the score once the graph conventions are specified. “Bioinformatic Molecular Process” captures the biological interest, but “process” suggests an observed sequence of events. These optimizations describe possible constructions. For the string problem, *multi-output straight-line program minimization* already conveys the objective.

The distinction suggests a practical test. In a held-out chemical similarity or biological-origin study, compare a fixed drawing, the standalone-minimizing drawings and joint minimization on the same samples. Report how often rankings change, control for molecular size and number of permitted drawings, and compare with fingerprints and common-subgraph methods. A larger choice of drawings alone can reduce the optimum. A predictive advantage on unseen samples would be evidence for the application. Neither paper tests whether the minimum recovers a synthesis route, identifies selection or validates an abundance weighting.

The papers therefore narrow the dispute. The shared-program interpretation survives. The examples demonstrate specific consequences of imposing extra constraints, and the [complexity analysis](THEORY.md#hardness-with-individually-maximal-targets) shows that even individually trivial optimization problems can be hard to solve together.
