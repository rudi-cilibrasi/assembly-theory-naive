# What does Assembly Theory add?

**If we translate Assembly Theory back into the language of algorithms, grammar compression and statistics, what new ideas remain?**

Rudi Cilibrasi and Hector Zenil, both researchers in algorithmic information theory (AIT), [started this inquiry](https://github.com/rudi-cilibrasi/assembly-theory-naive/blob/5fb37511995556b5e136b9e6332cb9ee59680020/README.txt) because they suspected that Assembly Theory misunderstood ideas AIT already covered. Cilibrasi’s central objection invokes **Occam’s razor**. Giving familiar ideas new names can obscure prior work and make established results look like discoveries.

The clearest finding concerns strings. Under the rules below, **the assembly index is exactly the minimum number of binary concatenations in a straight-line program**. The same optimization problem appears in [Rytter (2003), §1](https://ii.uni.wroc.pl/~aje/WordEq2015/papers/Rytter.pdf), up to the cost of introducing individual letters. [Bieniawski (2026), §2A](https://arxiv.org/html/2608.19228v1) explicitly recognizes the equivalence.

[Read the full argument](ANALYSIS.md) · [Joint assembly and chemistry](JOINT.md) · [Check the proofs](THEORY.md) · [Reproduce the ten-bit test](CHECKS.md#reproduce)

## One construction, two vocabularies

Start with free letters. Each step joins two available strings in order. A result can be reused any number of times, including twice in the same step. How many steps does it take to build `ababab`?

```mermaid
flowchart LR
    A["a"] --> X["X = ab"]
    B["b"] --> X
    X -->|"use twice"| Y["Y = abab"]
    Y -->|"left"| Z["Z = ababab"]
    X -->|"right"| Z
```

Read the diagram as an assembly plan or as a program with three assignments. Both readings give the same proof of optimality. Each step can at most double the longest available string, so two steps can reach only four letters. The diagram reaches six in three.

That equivalence is stronger than a correlation between two compressors. It also has a precise scope. A molecular graph may require us to specify **where** two fragments attach. The string proof alone says nothing about how to count those choices or how likely the reaction is.

## What survives the translation?

| Question | Assessment |
|---|---|
| Can an old objective yield new mathematics? | Yes. A new extremal bound or a better search algorithm can advance [grammar compression](ANALYSIS.md#reading-the-three-proposed-papers). |
| Does a join count measure algorithmic information in bits? | No. A description must also specify the operands. Even the [first word maximizing the index](THEORY.md#two-failures-of-a-literal-identification-with-k) at each length has a short generating program. |
| Are the critics right about Shannon entropy and LZW? | [Small counterexamples](ANALYSIS.md#a-two-minute-test-for-the-group) rule out interchangeability on individual words. A [normalized index does converge to the entropy rate](THEORY.md#when-the-shannon-claim-works) under stated source assumptions. |
| Does finding many copies of a complex object establish selection? | The same inventory can arise through different histories. The proposed weighting of complexity and abundance needs [a test against alternative mechanisms](ANALYSIS.md#an-experiment-that-could-change-the-verdict). |

## When the cheaper drawing loses

Fusaric acid takes nine joins in one drawing and ten in another. Together with coumarin, the **ten-join drawing wins**. It allows more fragment reuse and brings the joint cost down from 13 to 12. Which drawing a program chooses can therefore change what it reports about molecular similarity.

The [review of two further papers](JOINT.md) examines this example, the authors’ December corrections and the distinction between possible constructions and observed chemical processes. Our [independent checks](checks/README.md) reproduce the key molecular examples and match all 32,640 eight-bit pairs in the authors’ workbook. A [short reduction](THEORY.md#hardness-with-individually-maximal-targets) shows why finding shared work can be hard even when every individual cost is obvious.

## A result you can check by hand

An independent solver matched **all 1,024 unrestricted assembly indices** in the [authors’ Figure 10 workbook](https://github.com/szluk/AssemblyTheory/blob/f25450887f793090c4b4f89bd2e98bceb80f6135/Figure10.xls). Two discrepancies remain.

* The workbook records **205** strings where Re-Pair takes more steps than the optimum. The [paper’s Figure 10 caption](https://doi.org/10.1098/rsos.260082) reports **100**.
* When building the two-letter object `10` is forbidden, the solver finds a shorter plan for **48** strings. For example, the workbook gives six steps for `0000000010`. [This five-step construction](CHECKS.md#a-five-step-witness) never builds `10` as a separate object.

These differences concern the reported comparisons. The equivalence above follows directly from the rules.

## Papers at the center of the debate

The broader claim comes from Sharma, Cronin and colleagues’ [Assembly theory explains and quantifies selection and evolution](https://doi.org/10.1038/s41586-023-06600-9) (2023). Wawrzyniec Bieniawski suggested the following papers for review.

1. Bieniawski, [Assembly Theory and the Smallest Grammar Problem](https://arxiv.org/html/2608.19228v1) (2026). How closely do practical compression algorithms approach the optimum?
2. Kempes et al., [Assembly Theory and its Relationship with Computational Complexity](https://arxiv.org/abs/2406.12176) (2024 preprint). What can a short program tell us about physical construction?
3. Bieniawski et al., [Assembly theory: formalizing assembly spaces, discovering patterns and bounds](https://doi.org/10.1098/rsos.260082) (2026). Which strings are easiest and hardest to assemble?
4. Łukaszyk and Masierak, [Assembly Theory: Optimal Joint Assembly Spaces and Assembly Space Energy](https://doi.org/10.3390/math14162950) (2026), with the [December follow-up](https://doi.org/10.59973/ipil.482). What does insisting on individually optimal plans cost?
5. Bieniawski et al., [General Assembly Spaces of Assembly Theory and Molecular Assembly Index](https://www.preprints.org/manuscript/202612.1568) (2026 preprint, v1). Which molecular drawings should a shared plan use?

The [review of Zenil and colleagues’ critiques](ANALYSIS.md#what-the-zenil-critiques-establish) examines their arguments about compression, entropy and molecular data. The [experimental proposal](ANALYSIS.md#an-experiment-that-could-change-the-verdict) asks what evidence would change the assessment of Assembly Theory as a biosignature.
