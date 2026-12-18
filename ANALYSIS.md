# What does Assembly Theory add?

A response to [the debate in this repository](README.md) · 18 December 2026

## Rudi Cilibrasi’s central criticism — Occam’s razor and the cost of renaming

> it's obfuscating to make new words for old ideas

Cilibrasi's objection is that Assembly Theory has little theoretical interest to the extent that it gives familiar concepts new names. He invokes Occam's razor as a principle of economy in scientific vocabulary. When the established terms already express the same ideas, adding a second vocabulary makes readers do extra work to recognize old results, find prior art and identify the actual new claims.

**My verdict.** This objection holds for the central construction in the string papers. A reader told to find the smallest binary straight-line program can go directly to decades of work on grammar compression. A reader told to find the assembly index first has to discover that they have been given the same problem. That obscures the intellectual lineage even if the terminology was chosen in good faith. The comparison with the Lempel–Ziv–Welch (LZW) algorithm is beside the point here. A familiar optimization problem can have many heuristics that miss its optimum.

### Translate the theory back into familiar language

Assume free letters, ordered binary concatenation, unlimited reuse and one unit of cost per join. The following translations preserve the problem and its answers under those assumptions.

| Assembly vocabulary | Established description |
|---|---|
| Basic objects | Terminal symbols |
| Assembly step | One binary concatenation assignment |
| Assembly plan for one target | A straight-line program producing one word |
| Reuse of a subassembly | Multiple references to the same intermediate result |
| Assembly index | Minimum number of binary assignments in such a program |
| Assembly depth of a plan | Longest dependency path, counting binary operations |
| Minimum assembly index over words of length $n$ | Shortest addition-chain length for $n$ |
| Copy number of a type in a sample | Observed multiplicity of that type |

The [first six translations](THEORY.md#exact-equivalence-and-historical-priority) follow by reading a construction as a program. The [addition-chain statement](#reading-the-three-proposed-papers) takes a short proof. Multiplicity is already standard language for a multiset.

For example, consider the statement that the assembly index of `abababab` is three. In the older vocabulary, a smallest binary straight-line program for that word has three assignments.

```text
X = a + b
Y = X + X
Z = Y + Y
```

The same doubling bound proves minimality in either vocabulary. Two assignments reach at most four letters. Changing the nouns changes no permissible construction, numerical answer or proof. [Rytter (2003), §1](https://ii.uni.wroc.pl/~aje/WordEq2015/papers/Rytter.pdf) supplies the older formulation with an explicit charge for terminal rules. [Bieniawski (2026), §2A](https://arxiv.org/html/2608.19228v1) explicitly acknowledges the correspondence. That acknowledgment helps readers recover the prior art. It also makes it especially clear why the string index itself cannot carry a claim of theoretical novelty.

### What remains after removing the new names?

* **An old problem can still yield a new result.** A new bound on the largest minimum grammar size at a given length, or a better way to search tied Re-Pair choices, would be a contribution to that existing problem. Its interest depends on the proof or performance gain.
* **The constraints on sharing matter.** The [two subsequent papers on joint assembly](JOINT.md) distinguish optimizing a whole collection from sharing work among individually shortest plans. In their three-molecule example, the gap is five joins. Our [independent calculation](JOINT.md#testing-proposition-1) attributes one to choosing drawings, three to requiring individually shortest plans and one to requiring consistent fragment histories. A repeated history in a program and an observed molecular copy answer different questions.
* **A specific weighting remains.** In ordinary terms, subtract one from each observed frequency count, multiply by the exponential of the type's minimum construction cost, sum, and divide by the total sample size. The translation exposes a substantive question. What mechanism predicts this weighting and what observation would favor it over simpler choices? Calling the result “Assembly” does nothing to answer that question.
* **A physical hypothesis remains.** Chemical attachment rules, how to measure a structural score from spectra, and whether the score predicts biological origin require domain knowledge. A specialized term can help if it makes those extra constraints explicit. Evidence for an assay would support that application without establishing a new general theory of information.

This is where I would apply the razor. Use the established name wherever the translation is exact. Where it fails, spell out the added assumption and show what it explains or predicts. For the string index, the older vocabulary preserves the entire optimization problem and makes the connection to prior work easier to see.

## The related AIT criticism

The [original README](https://github.com/rudi-cilibrasi/assembly-theory-naive/blob/5fb37511995556b5e136b9e6332cb9ee59680020/README.txt) gives Rudi Cilibrasi and Hector Zenil’s starting position.

> Assembly Theory does not usefully extend AIT so much as misunderstand it. We think AIT already covered it in fully.

**My assessment.** The criticism is strongest when aimed at the inference from a minimum construction to a new kind of information about the past. Algorithmic information theory (AIT) already lets us specify a construction language, describe an object relative to the resources available, and distinguish a description of an outcome from evidence about its cause. I find no new principle of algorithmic information in the three papers. Establishing that a particular construction cost predicts something useful about chemistry would be a separate scientific contribution.

The next three points are my analysis of the AIT issue. The opening objection about terminology was Cilibrasi's clarification in discussion.

### What would the misunderstanding be?

**1. Treating the universal machine as a piece of laboratory equipment.** [Kempes et al., §3.1, pp. 9–10](https://arxiv.org/pdf/2406.12176v3#page=10) consider a polymer encoding the first 100 digits of $e$. They argue that its short generating program offers little help to prebiotic chemistry, which would also have to produce a machine capable of executing the program and controlling synthesis.

Their example makes a good point about chemistry. A compact formula gives no particular reason for those monomers to line up in that order. The AIT question is how much information suffices to specify the sequence to a fixed interpreter. The interpreter belongs to the description method. Its definition places no computer in the reaction vessel. Charging for the actual apparatus makes sense when studying a proposed synthesis route. Requiring the vessel to build a universal computer before AIT can say anything about the sequence confuses two different questions.

**2. Assuming that AIT cannot take physical constraints into account.** Let $M$ specify the available parts, permitted joins, attachment rules and observation convention. Let $p$ be a self-delimiting recipe that a fixed algorithm can execute given $M$ to recover the encoded object $x$. Using prefix complexity throughout, [conditional Kolmogorov complexity](https://arxiv.org/abs/1504.04955) immediately gives

$$K(x\mid M) \le |p|+O(1), \qquad K(x) \le K(M)+|p|+O(1).$$

The first inequality treats the model as shared knowledge. The second charges for describing it. One can likewise specify costs in joins, time or material and optimize over legal recipes. The resulting optimum depends on those choices. It need not equal either bit complexity above. In particular, the shortest list of joins may require many bits to specify its operands. [The encoding argument](THEORY.md#a-compact-code-for-a-binary-construction) shows where those bits go.

This point reaches beyond strings. A graph assembly model with computable rules can also be supplied to a decoder. The hard scientific question is whether those rules and costs describe the chemistry well. The ability to encode a model alone establishes neither its empirical accuracy nor its historical priority.

**3. Inferring the probability of a history from the length of a recipe.** Take a toy assembly space in which a seed letter grows by appending either 0 or 1. Every length-$n$ word costs $n-1$ joins. Under fair independent appends, the probability of the all-zero word given a zero seed is $2^{-(n-1)}$. With a 0.99 chance of appending zero it is $0.99^{n-1}$. The legal operations, target and minimum cost are unchanged. Even choosing the physically correct set of possible operations leaves their relative probabilities unspecified. A bound on formation probability needs assumptions about the process that chooses among them.

### Does copy number escape the criticism?

Consider the [first maximum-index binary word](THEORY.md#two-failures-of-a-literal-identification-with-k) $w_n$ of each length $n$ in lexicographic order. Its index grows on the order of $n/\log n$, yet one fixed program finds it given $n$ by exhaustive search. Take an inventory $E_n$ of exactly $n$ copies of that word. The same program can print the inventory by repeating its result. For $n\ge2$,

$$K(E_n) \le K(n)+O(1)=O(\log n), \qquad A(E_n)=(1-1/n)\exp(a(w_n)).$$

Thus **even the copy-weighted Assembly score can grow enormously while the whole inventory has a short algorithmic description**. This is a mathematical example, with no suggestion that exhaustive search is a plausible chemical pathway. It pinpoints what a defender of AT can still argue. A physically restricted cost may be informative precisely because a short general program can be impractical. Demonstrating that advantage requires evidence connecting the cost to the physical process.

### How much was already covered?

The distinction between a description, the resources to execute it and the history that produced an observation is already available in [AIT and related work](THEORY.md#related-ideas-answer-different-questions). For string assembly there is stronger evidence of prior art. [Rytter (2003), pp. 212–214](https://ii.uni.wroc.pl/~aje/WordEq2015/papers/Rytter.pdf) gives the same optimization problem up to the cost of introducing individual letters. Neither argument depends on proving equality with LZW or Shannon entropy.

I would reserve judgment on the word **fully** if it includes every proposed experiment. The AIT arguments above do not derive the exponential weighting by assembly index, a mass-spectrometer calibration or a biological threshold. Those are additional proposals whose value depends on the [empirical tests below](#an-experiment-that-could-change-the-verdict).

## Findings at a glance

| Question | Verdict | Decisive evidence |
|---|---|---|
| Is the string index a previously studied compression objective? | Yes, exactly, under the stated rules. | Translate each join to one binary production and back. |
| Does it equal Kolmogorov complexity in bits? | No. | The operands cost bits. Even a computably chosen maximizer can have a short program. |
| Is it interchangeable with LZW or single-letter entropy? | No, even at fixed length and composition. | Three balanced ten-bit words below. |
| Can a normalized index converge to the Shannon entropy rate? | Yes, under explicit source assumptions. | [Direct proof](THEORY.md#when-the-shannon-claim-works) for stationary ergodic finite-alphabet sources. |
| Do repeated high-index objects identify selection? | Only relative to a model of alternatives. | A copying process and independent synthesis can yield the same observation. |
| Can the molecular index be useful anyway? | Plausible. Its incremental predictive value is an empirical question. | Compare held-out predictions on matched samples and instruments. |

## A two-minute test for the group

Give both sides these words. Each has five zeros, five ones, ten bits of single-letter Huffman payload and empirical single-letter entropy one bit per symbol. LZW here counts emitted dictionary codes with single letters initially available and no resets.

| Word | Minimum joins | LZW codes | Expected fair-coin tosses until first appearance |
|---|---:|---:|---:|
| `0101010101` | 4 | 6 | 1,364 |
| `0000011111` | 7 | 6 | 1,024 |
| `0000101111` | 7 | 7 | 1,024 |

The first two rows rule out determining the index from the code count. The last two rule out the converse. For the first word, build `01`, double twice, then append `01`. Three joins can reach at most eight letters. For the second, each run of five needs three joins and the boundary needs one more. A piece crossing the unique boundary cannot be reused, so a split that crosses early cannot save joins. [Exact enumeration and the published spreadsheet](CHECKS.md) verify the table.

Every word here has probability 1/1,024 at a specified position. The first takes **longer** to see from a fresh start because occurrences can overlap in clusters. This separates three questions often conflated in the debate — how cheaply a word can be built, how likely it is in a draw, and how long it takes to encounter.

## Reading the three proposed papers

### 1. Bieniawski, [Assembly Theory and the Smallest Grammar Problem](https://arxiv.org/html/2608.19228v1) (2026, v1)

**What it settles.** Section 2A, equation 1, accepts the exact correspondence. Section 3B makes a sensible comparison by charging each algorithm for binary joins. A score in the paper is therefore different from the byte length of a compressed file. A procedure that outputs a valid construction gives an upper bound. Finding a cheaper one improves that bound.

**What the experiments add.** On 408 strings, the author explores how much the choice among equally frequent adjacent pairs matters. Re-Pair T-NDR branches on these ties. On the 25 length-30 quaternary examples in Table 13, it reports 3.17% mean relative error versus 3.74% for FIFO and 18.14% for LZD. Table 15 reports binary extremal-set LZD rank correlation dropping from 0.996 to −0.046 after adjustment for length. This is good evidence for separating approximation error, rank agreement and length effects. A residual correlation on selected extremes still does not estimate performance on typical strings at a fixed length.

**Limits.** Searching ties still forces a most-frequent pair. Theorem 2.1(c) even allows an overestimate of the best such path with caching. A result above the optimum proves a gap for that procedure. It cannot establish a new measure beyond the optimum it targets. Computing an exact value for a candidate also does not prove that it maximizes the index over all words of its length. Treat the reported alphabet-dependent onset of errors as benchmark-specific. Many biological optima are unavailable (Tables 14 and 28). Improving 16 of 40 bounds by 1–3 joins tests an algorithm, with no comparison of biological origins.

Section 5C's reversal and equal-score examples are relevant to **pointwise** equivalence. Its claim about upper-bounding Kolmogorov complexity needs an encoding cost. Its response to the critics misses that one can be optimal inside a restricted language and still be restricted relative to general programs.

### 2. Kempes et al., [Assembly Theory and its Relationship with Computational Complexity](https://arxiv.org/pdf/2406.12176v3) (2024, v3, [journal version](https://doi.org/10.1038/s44260-025-00049-9))

**What survives.** Equation 1 distinguishes an object score from an ensemble score. The same-composition words `zbzbzc` and `zzzbbc` take four and five joins respectively, as independently verified here. The unary LZW argument works for a growing dictionary. On runs of length $2^m$, assembly takes $m$ joins, while LZW consumes runs of lengths 1, 2, 3, … up to a possibly truncated last phrase. That takes order $2^{m/2}$ codes. Both normalized bit rates can still vanish.

**Where the argument overreaches.** The permutation experiment (Fig. 3) reports Pearson correlation 0.25 on 10,000 shuffles of a length-15 word. That is a useful conditional comparison. A roughly Gaussian ratio alone does not imply weak correlation. Neither observation places the optimum outside compression. Section 3.4 acknowledges hard compression objectives, but elsewhere treats complexity-class separation as settled. The supplement's Definitions 19–20 make allowed joins part of the instance. Its Vertex Cover proof addresses that setting. See [the distinction and a direct reduction](THEORY.md#which-hardness-result) for unrestricted concatenation.

The paper's strongest scientific move is to specify the observable it wants to explain. Calling the inferred minimum a physical observable still requires an experimentally validated map from measurements to that minimum and a second map from observations to causes.

### 3. Bieniawski et al., [Formalizing assembly spaces, discovering patterns and bounds](https://doi.org/10.1098/rsos.260082) (Royal Society Open Science, 2026)

This is the most useful of the three for posing new **combinatorics questions**. A previously studied objective can have interesting new extremal results. Distinguish total distinct joins from the longest dependency path, which models parallel rounds. For example, the lengths 1, 2, 3, 4, 7 can be realized with four joins at depth three by making 3 and 4 in parallel from 2 and the basis.

* Theorem 3.1 restates the minimum over length-$n$ words as the shortest addition-chain length. Project a construction onto lengths, discard duplicate lengths and sort. Each remaining length above one is a sum of two earlier lengths. Conversely, run any such chain on one letter. This also explains why the minimum over words is independent of alphabet size.
* Section 4's initial maximum of $n-1$ has a simple explanation. A saving requires a reused composite, hence a repeated **nonoverlapping** adjacent pair. Conversely such a pair saves a join. Over $b$ letters there can be at most $b(b-1)$ off-diagonal pairs and two overlapping occurrences per diagonal pair without a saving. This gives $n\le b^2+b+1$. An Euler tour through all directed off-diagonal pairs with two consecutive loops inserted at each vertex attains it for $b\ge2$. Hence the thresholds 7, 13 and 21. Later conjectured patterns deserve separate proofs.
* Equation 5.1 gives the waiting time by summing $b^k$ over matching prefix and suffix lengths, including the whole word. This depends on borders. The table above illustrates why a relationship with assembly can coexist with identical fixed-position probabilities.

**Replication finding.** All 1,024 unrestricted values in the [authors' Figure 10 data](https://github.com/szluk/AssemblyTheory/blob/f25450887f793090c4b4f89bd2e98bceb80f6135/Figure10.xls) agree with my exact solver. The caption reports 100 Re-Pair misses. The workbook gives **205**. For 48 restricted entries I find a construction one step cheaper under the stated ban on building `10`. [Check the five-step witness](CHECKS.md) before interpreting the differences. Neither issue changes the equivalence result.

## What the Zenil critiques establish

1. **Abrahão et al.** ([PLOS Complex Systems](https://doi.org/10.1371/journal.pcsy.0000014), [numbering here from arXiv v6](https://arxiv.org/pdf/2403.06629v6)). Appendix A's diagonal argument captures a real limitation of computable indices. Theorem 7 and Corollary 8 make the crucial grammar connection. Equation A13 is a one-sided bound for a particular LZ factorization. Theorem 9 builds an encoding from an assembly description. Even granting this construction, the existence of a dictionary code does not show that a conventional parser returns that minimum or that its rate is optimal. Theorem 10 starts by assuming a suitable computable (semi)measure. A code for a given probability assignment does not turn the raw Assembly score into a probability. For two copies of a single type the score is $e^a/2$, already greater than one for $a\ge1$.
2. **Ozelim et al.** ([2025 preprint v10](https://arxiv.org/pdf/2408.15108v10), [2026 journal article](https://doi.org/10.1038/s44260-026-00088-w)). Their growing-length ZBC experiment asks a different question from the shuffles. Both results can occur in one dataset. In [our census](CHECKS.md) the correlation falls from 0.695 pooled to 0.256 at fixed length and balance. Correlation approaching one would still allow a systematic scale error. Conversely, a common asymptotic rate need not imply correlation of finite-sample fluctuations. The most defensible rate claim has a [direct proof](THEORY.md#when-the-shannon-claim-works) that does not use LZW.
3. **Uthamacumaran et al.** ([2024, Fig. 2](https://doi.org/10.1038/s41540-024-00403-y)) report a correlation of 0.9 with one-dimensional run-length coding across 18 extracts. Ozelim et al. also compare InChI length and spectral proxies. These are important low-cost controls. Similar results on the same spectra weaken claims of uniqueness. A small retrospective comparison cannot establish redundancy across all environments, especially when both quantities depend on the same peak counts. Distinguishing organic from inorganic samples is also a different task from distinguishing biological from abiotic organic chemistry.

## Where a real scientific disagreement remains

[Sharma et al. (Nature, 2023)](https://doi.org/10.1038/s41586-023-06600-9) propose that a complex type occurring many times is evidence of a constrained production history. For observed types $i$, counts $n_i$, indices $a_i$ and $N=\sum_i n_i$, their Assembly statistic is

$$A=\frac{1}{N}\sum_i (n_i-1)e^{a_i}.$$

There is a sound statistical intuition here. Under independent uniform draws from $M$ types, the expected number of matching pairs among $N$ draws is $\binom{N}{2}/M$. Under independent biased draws it is $\binom{N}{2}\sum_i p_i^2$. Concentrated chemistry can change the baseline enormously. Neither expression implies the proposed exponential weight or linear excess-copy count.

Imagine two vessels with the same observed molecules and counts. In one, variants compete and reproduce. In the other, a fixed catalyst repeatedly produces the same stable compound without heredity. Both yield the same $A$. If “selection” includes any persistent production bias, the second may qualify by definition. That broader usage still leaves the mechanism and magnitude of Darwinian selection unidentified. The example shows non-identifiability from a snapshot, while leaving room for probabilistic evidence under specified alternatives.

Two useful sensitivity checks follow directly. Pooling two identical inventories changes $A$ by $\sum_i e^{a_i}/(2N)$ even though proportions stay fixed. An error of one join multiplies a type's contribution by $e$. Sampling volume, detection efficiency and uncertainty in high scores matter.

### An experiment that could change the verdict

[Marshall et al. (2021)](https://doi.org/10.1038/s41467-021-23258-x) connect molecular assembly to tandem mass spectrometry. [Mineral heteropolyanions](https://pmc.ncbi.nlm.nih.gov/articles/PMC10878807/) challenge an unrestricted structural cutoff. [The experimental reply](https://pmc.ncbi.nlm.nih.gov/articles/PMC11576842/) confines the roughly 15-join observation to the tested measurement context. [Further molecular comparisons (2026)](https://pmc.ncbi.nlm.nih.gov/articles/PMC13486590/) show that alternative structural scores can disagree on individual molecules. None of these comparisons licenses a universal threshold.

1. **Freeze the target.** Test biological versus abiotic origin on blinded organic mixtures. Include abiotic catalysts, mineral chemistry, degradation, contamination and engineered synthesis as separately labelled challenges. Specify copy thresholds, sample volume, instrument settings and molecular equivalence rules in advance.
2. **Separate calibration from prediction.** On known structures compare exact or bounded graph indices with spectral estimates. A graph join may identify attachment sites and preserve bond labels. A SMILES or InChI string introduces serialization choices. Test sensitivity to them. On unknowns give competing methods the same spectra and abundance information.
3. **Compare held-out models.** Start with mass, bond count where available, peak count, intensity distribution and abundance. Add standard chemical descriptors, compression and grammar features. Then add assembly index, copy number interactions and the proposed $A$ separately. Split by laboratory, chemical scaffold and source environment. Report calibration, held-out log loss and sensitivity at a preregistered false-positive rate, with uncertainty clustered by independent sample.
4. **Test causation separately.** Vary selection pressure in replicated systems with known histories while controlling supply, observation time and sampling. Compare $A$ against independently measured differential reproduction and against kinetic models without heredity. Require a quantitative prediction for the exponential weighting versus simpler alternatives.

A replicated predictive gain would support the assay even with an old mathematical objective. A causal interpretation needs the intervention result as well. Comparable performance from simpler controls would weaken the case for using this score in the tested domain.

**Scope.** This review uses the specified arXiv versions, accessible indexed sections of the Royal Society article and its public data, plus the linked literature. The publisher blocked direct full-page retrieval of the Royal Society paper. I checked specific claims and data, without auditing every proof, rerunning the 408-string benchmark or reprocessing laboratory spectra. The accompanying derivations are independent arguments for this discussion, with no priority claim.
