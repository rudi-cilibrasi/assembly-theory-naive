# What the equivalences actually say

[Main analysis](ANALYSIS.md) · [Finite checks](CHECKS.md)

Throughout, $w$ is a nonempty word of length $n$ over a fixed finite alphabet of size $b$ unless otherwise specified. Logarithms are base two. The order of the letters matters. Each letter is freely available. One operation concatenates any two available words, possibly the same word, in the specified order. Its result remains available for unlimited reuse. The cost $a(w)$ counts operations, including the final join. A letter costs zero.

## Exact equivalence and historical priority

A binary straight-line program (SLP) is an acyclic list of assignments $X_i:=UV$ where each operand is a letter or an earlier result. The last assignment supplies the output for a composite word.

* Read a construction in execution order. Name the result of every join. This gives an SLP of exactly the same cost.
* Read an SLP in dependency order and execute its assignments. This gives a construction with at most that cost. Duplicate results can be merged and unused rules discarded.

Minimizing in both directions gives equality. If a space allows multiple derivations of one intermediate, keep just one per needed word. All dependencies are shorter, so this creates no cycle. This reasoning relies on reuse and on identity being determined by the word alone.

| Convention | Cost for `abababab` | General relationship |
|---|---:|---|
| Binary joins, letters free | 3 | $a$ |
| Binary SLP counting one terminal rule per used letter | 5 | $a+d$, with $d$ distinct letters |
| Total right-hand-side length of that binary grammar with terminal rules | 8 | $2a+d$ |
| Arbitrary-arity straight-line grammar minimizing total right-hand-side length, letters allowed inline | 6 | $a\le g\le 2a$ for $n\ge 2$, generally a different objective |

For the last row, a rule with $r$ operands takes $r-1$ joins. Conversely write two operands for every join. In the example use $X:=ab$ and $S:=XXXX$. With at most five operand slots, the maximum product of rule lengths is six, insufficient for length eight. Counting arbitrary-arity rules alone would allow writing the whole target as one rule.

[Rytter (2003), §1 and Theorem 1](https://ii.uni.wroc.pl/~aje/WordEq2015/papers/Rytter.pdf) uses the second convention. [Charikar et al. (2005)](https://shelat.khoury.northeastern.edu/dl/GrammarIEEE.pdf) study the last. This establishes concrete prior art for the optimization independently of whether the word “compression” is used. [Masierak (2026), Lemma 1](https://doi.org/10.59973/ipil.315) gives the translation in AT terminology.

A molecular graph construction needs its own algebra. Joining two subgraphs may require specifying which vertices are identified. Recording just two operand identifiers may leave several possible products. A computable decoder can handle these extra choices if they are encoded. A theorem for free string concatenation does not supply their cost.

## What algorithmic information theory contributes

Let $K$ denote prefix Kolmogorov complexity for a fixed universal prefix machine and fixed effective representation. [Shen's introduction](https://arxiv.org/abs/1504.04955) covers invariance, incomputability and prefix codes. A computably decodable description of $L$ bits from a fixed prefix code gives $K(w)\le L+O(1)$. The interpreter constant is important for small data. An operation count alone lacks the information specifying **which** operations.

### A compact code for a binary construction

Let $m=a(w)$. Use only reachable rules. Traverse the output in depth-first order, expanding each composite rule on first encounter only. Later visits to that rule become leaves pointing to the already completed definition. Acyclicity guarantees completion before reuse. Number definitions in completion order.

1. Send $m+1$ in a self-delimiting integer code of length $O(\log(m+2))$, for example Elias gamma.
2. Send the ordered full binary tree in preorder with one bit for internal node versus leaf. There are $m$ internal nodes and $m+1$ leaves.
3. Send each leaf as a letter or reference, using $\lceil\log(b+m)\rceil$ bits in a joint namespace. Reconstruct by processing the tree left to right and registering each completed node.

This is self-delimiting. Choose a canonical optimum if several exist. Thus

$$K(w)\le (m+1)\lceil\log(b+m)\rceil+2m+1+O(\log(m+2)).$$

This leading coefficient matters for the rate argument below. The simpler encoding with two pointers for every join would lose a factor of two.

### Two failures of a literal identification with K

**The index can be much smaller than the bit count.** Prebuild all binary blocks up to length $k=\lfloor(\log n)/2\rfloor$, then concatenate the blocks of the target and its tail. This uses $O(2^k+n/k)=O(n/\log n)$ joins for *every* sufficiently long binary word. By counting programs, some such words need at least $n$ bits. So $K(w)\le a(w)+O(1)$ is false.

**It can also be much larger.** Given $n$, enumerate all binary words of that length and pick the lexicographically first one maximizing the exact index. Exhaustive search terminates because $n-1$ joins always suffice. Call the result $w_n$. The compact code and the incompressible word above imply $a(w_n)=\Omega(n/\log n)$. Yet $K(w_n)\le K(n)+O(1)=O(\log n)$. The gap also persists for the displayed grammar code. There is no efficient generation claim here. This is the same basic obstruction exploited by [Abrahão et al., Appendix A, Lemma 1](https://arxiv.org/pdf/2403.06629v6).

Invariance of $K$ under a fixed computable reversible recoding up to an additive constant has no analogue for raw join counts. For example, swap the unary word $0^n$ and $w_n$ at each length, leaving other words unchanged. This is a single computable involution. On powers of two it exchanges logarithmic and order-$n/\log n$ assembly costs.

### Related ideas answer different questions

* [Bennett's logical depth](https://www.cs.ucdavis.edu/~doty/papers/LogicalDepthAndPhysicalComplexity.pdf) asks how much computation a near-shortest program needs at a specified significance. Assembly depth is a longest dependency path. Neither reconstructs the actual history from an endpoint.
* [Gács, Tromp and Vitányi on algorithmic statistics](https://arxiv.org/abs/math/0006233) distinguish the description of a model from the residual information needed to identify a typical member. For a finite set $S$ containing $w$, a two-part description costs roughly $K(S)+\log |S|$. This gives a language for separating regularity and accident. Identifying a physical cause requires additional assumptions about the model class.
* [Cilibrasi and Vitányi on clustering by compression](https://arxiv.org/abs/cs/0312044) use compressed sizes individually and jointly to estimate similarity. Shared subassemblies suggest an analogous joint grammar experiment. For a fixed target set, a shared construction is a multi-output SLP. Duplicating a target costs zero further joins under free reuse. Any abundance weighting adds a separate modeling choice.
* Universal algorithmic probability assigns weight through programs on a specified universal machine. An exponential of a join count is missing both operand choices and a distribution over histories. Even a valid prior over programs would still need justification as a model of chemical kinetics.

## When the Shannon claim works

There are three distinct objects here. Empirical zero-order entropy $H_0(w)$ is computed from single-letter frequencies. The entropy rate $h$ is a property of a source. A compressed bit rate depends on an encoder. See [Shannon (1948)](https://web.mit.edu/6.441/spring05/reading/shannon1948.pdf) and the earlier literature on [universal grammar codes](https://www.mit.edu/~6.454/www_fall_2002/emin/kieffer_and_yang.pdf). A periodic alternating source with uniformly random phase has $H_0$ approaching one and rate zero, since one bit specifies the phase for any length.

**Precise claim.** For a stationary ergodic source on a finite alphabet with entropy rate $h$ bits per symbol, almost surely,

$$\lim_{n\to\infty}\frac{a(X_1^n)\log n}{n}=h.$$

Here is a direct derivation for this specific cost convention. It uses [Birkhoff and Shannon–McMillan–Breiman, §7](https://www.dpmms.cam.ac.uk/~lg560/IT_notes.pdf). It does not assume the source probabilities are computable.

**Lower bound.** Write $P_n$ for the law of a length-$n$ word and $L$ for the compact prefix code above. The probability of getting a code shorter than $-\log P_n(w)-n\epsilon$ is at most $2^{-n\epsilon}$, by summing $P_n(w)<2^{-L(w)-n\epsilon}$ over those words and applying Kraft's inequality. These bounds are summable. By Borel–Cantelli and Shannon–McMillan–Breiman, $\liminf L(X_1^n)/n\ge h$ almost surely. Since $m\le n-1$, the code length is at most $m(\log n+O(1))+O(\log n)$. This gives the required lower limit.

**Upper bound.** Fix a block length $k$. Give each positive-probability $k$-block $u$ a prefix code of length $\ell(u)=\max(1,\lceil-\log P_k(u)\rceil)$. Its expected length is at most $H(X_1^k)+1$. Its maximum length $C$ is finite for fixed $k$. Almost surely no zero-probability block occurs.

* Consider the $k$ offsets for partitioning the sample into whole $k$-blocks, leaving fewer than $2k$ end symbols. The sum of the code lengths across all offsets counts every sliding $k$-window exactly once. By Birkhoff, the cheapest offset has total length $S_n\le n(\mathbb E\ell+o(1))/k$. This avoids assuming that shifting by $k$ is ergodic.
* Fix $0<\delta<1$ and set $B=\lfloor(1-\delta)\log n\rfloor$. Pack consecutive whole blocks greedily into groups of at most $B$ coded bits. For large $n$, every group except possibly the last costs more than $B-C$ bits. There are at most $S_n/(B-C)+1$ groups.
* Each group denotes an **original alphabet word**. There are fewer than $2^{B+1}$ possible groups by unique decoding, each with at most $kB$ original letters. Building each distinct group naively costs in total $O(kB2^B)=o(n/\log n)$ joins. Concatenating the groups costs at most one join per group plus $O(k)$ for the ends. The auxiliary prefix code just proves that a small assembly exists. The output grammar contains the original letters.

Consequently the upper limit is at most $(H(X_1^k)+1)/(k(1-\delta))$. Take a countable sequence of $\delta$ tending to zero and then let $k$ grow. The block entropy per symbol tends to $h$. This proves the claim, including $h=0$.

**Interpretation.** This gives the critics a substantial asymptotic statement and the proponents a substantial finite distinction. For positive rate the leading term is $hn/\log n$ joins. At zero rate even unbounded ratios between different counts are possible. The proof supplies no finite error bar, no equivalence for arbitrary individual strings, no guarantee for a particular heuristic, and no result for the copy-weighted ensemble statistic.

### Where LZ enters

For the non-self-referencing LZ77-style factorization in [Rytter, §2](https://ii.uni.wroc.pl/~aje/WordEq2015/papers/Rytter.pdf), the factor count $z$ satisfies $z\le a+d$, and an SLP of size $O(z\log n)$ can be built. These inequalities are useful and directional. LZ78, LZW, LZD, and sliding-window implementations have different dictionaries and costs. No interchange of their counts follows. In particular the unary argument in the [main analysis](ANALYSIS.md) rules out even a constant-factor match with growing-dictionary LZW code counts.

## Which hardness result?

The decision question asks whether $a(w)\le t$. A certificate of at most $n-1$ joins suffices. Verify by expansion, rejecting any intermediate longer than $n$ since a useful intermediate is a substring. This gives NP membership. Optimization asks for a value or witness. Computability, polynomial time, and the physical duration of a construction are distinct.

[Kempes et al., supplement §4.1](https://arxiv.org/pdf/2406.12176v3#page=43) explicitly allow missing joins in a supplied space. [Masierak, Theorems 1–2](https://ipipublishing.org/index.php/ipil/article/download/315/163) transfers hardness by identity. Such a transfer needs a matching grammar cost and alphabet regime. [Casel et al.](https://doi.org/10.1007/s00224-020-10013-w) prove hardness for a total-right-hand-side objective at alphabet sizes at least 17. Even the [2026 binary-alphabet preprint](https://arxiv.org/abs/2610.32298) states that objective. Binary *rules* and a binary *alphabet* are different restrictions. [Winslow (2014), §§2.4–2.5](https://andrewwinslow.com/papers/dissertation.pdf) treats normal forms explicitly.

### A direct check for unrestricted joins and a growing alphabet

Here is a reduction from Vertex Cover to avoid relying on a change of grammar cost. It uses the familiar vertex and edge gadget idea from the grammar literature. Take a nonempty simple undirected graph with $v$ vertices and $e$ edges. Use a letter for each vertex and a fresh letter `0`. Form these segments, choosing one orientation per edge.

* For every vertex $x$, include both `0x` and `x0` as separate segments.
* For every edge $xy$, include `0x0y0`.

Concatenate the $s=2v+e$ segments with $s-1$ **distinct** fresh separators, each occurring once. For the resulting word $W$,

$$a(W)=2(s-1)+2v+e+\tau(G),$$

where $\tau$ is the minimum vertex cover size.

**Why separators work.** In the expanded binary tree, every internal node containing a separator occurs once. Cut the tree at the maximal separator-free subtrees. If there are $p$ such pieces plus $s-1$ separator leaves, the top tree costs $p+s-2$ joins. Instead finish the segments individually using at most $p-s$ joins, then glue the finished segments and separators with $2s-2$ joins. This costs no more. Thus some optimum builds all segments intact before gluing.

**Inside segments.** The $2v$ ordered pairs are forced. The only possible shared pieces of length at least three are vertex triples `0x0`. Every other such piece contains both endpoints of a unique edge. If triples are built for a set $T$ of vertices they cost $|T|$ joins. Each covered edge then needs one final join with an available pair. An uncovered edge needs at least two private joins since two pairs cannot span five letters, and two suffice using two pairs and a letter. Minimize $|T|+$ the number of uncovered edges. This is exactly $\tau(G)$ because adding one endpoint per uncovered edge completes a cover, and a minimum cover attains the bound.

The word and threshold have polynomial size. This proves NP-completeness for the growing-alphabet decision problem with **all** concatenations available. It does not prove the same result for a fixed binary alphabet, unary addition chains or molecular graphs. It also does not prove exponential runtime or an unconditional separation from P. None of those stronger conclusions is needed for the priority argument.

## Hardness with individually maximal targets

[Łukaszyk and Masierak (2026), §4](https://doi.org/10.3390/math14162950) ask whether collective optimization remains hard when each target has maximum or near-maximum assembly index. Here is a direct answer for **explicit strings over a growing alphabet**. The argument below is our derivation, with no claim of priority. We use [C, M and S as defined in the joint review](JOINT.md#three-questions-about-shared-work).

**Claim.** Even on equal-length targets with no letter repeated inside any target, all three size decision problems are NP-complete. Length three suffices. One may also make all the targets arbitrarily long by polynomial padding.

Each target of length $L$ requires exactly $L-1$ joins, the maximum possible. In its expanded parse tree, reusing even one internal node would repeat letters. Thus every parse is individually shortest. In a smallest joint program duplicates can be merged, so C = M = S on this family. A list of joins is a polynomial certificate.

### Reduction from Vertex Cover

Take a simple graph $G$ with $e>0$ edges. Assign two distinct letters $x_v,y_v$ to every vertex and another letter $z_f$ to each edge, all fresh. Orient each edge $f=(u,v)$ arbitrarily. Include the three consecutive length-three windows of $x_u y_u z_f x_v y_v$ as targets.

$$x_u y_u z_f,\qquad y_u z_f x_v,\qquad z_f x_v y_v.$$

Each target costs one private final join and requires one of its two adjacent pairs. Interpret the possible pairs as vertices of a new graph $H$. Each target demands that at least one endpoint of the corresponding edge be built. The three demands for $f$ form a path

$$ (x_u y_u) \;-\; (y_u z_f) \;-\; (z_f x_v) \;-\; (x_v y_v). $$

Only the endpoints recur across different paths. Thus $H$ is $G$ with two new vertices inserted on every edge. Building a minimum set of pairs is precisely Vertex Cover on $H$.

For a fixed selection $U$ of original vertices, each path needs one internal vertex if either endpoint was chosen, and both otherwise. If $q$ original edges are missed by $U$, the completed cover costs $|U|+e+q$. Adding an endpoint per missed edge gives a cover of $G$, while a minimum cover of $G$ misses none. Hence $\tau(H)=e+\tau(G)$ and

$$ C=M=S=3e+\tau(H)=4e+\tau(G). $$

The threshold for an input cover bound $k$ is $4e+k$. This proves hardness entirely through choices of shared work, even though each individual optimum is known in advance.

For any polynomially bounded $L\ge 3$, append $L-3$ globally private letters to each target. Only pairs from the original triple can be shared, and at most one of the two overlapping pairs can occur in any one parse. There is an optimum using one such pair per target. If a parse uses neither, all its steps are private and replacing it by a left-associated parse can only maintain or lower the cost. Thus

$$ C=M=S=3e(L-2)+e+\tau(G). $$

[The small-instance check](checks/reduction.py) independently enumerates parses for 63 nonempty labelled graphs on four vertices at lengths 3, 4 and 5.

**Scope.** This establishes the hardness conclusion discussed before Conjecture 4 in the growing-alphabet model. It does not construct the particular transformation from unary instances preserving joint savings proposed in that conjecture. It says nothing about hardness at a fixed alphabet size. Here each word achieves the maximum by having no internal repeats, so computing the individual optimum is easy.

### General explicit strings

The August paper’s Theorem 3 distinguishes lengths written in binary (the [addition-sequence problem](https://doi.org/10.1137/0210047)) from explicitly written strings. Expanding a binary integer $N$ to $N$ letters can take exponential space. For explicit inputs the paper’s trick of adjoining a fresh target of cost one works with the [matching single-output hardness proof above](#a-direct-check-for-unrestricted-joins-and-a-growing-alphabet). The length-three reduction also gives a direct proof of hardness for all three problems without any single-output hardness premise.

For unrestricted explicit inputs Theorem 2 places M and S decision in $\Sigma_2^p$. **A tighter upper bound follows by comparing two small integers.** Let $B=\sum_i (|w_i|-1)$ and let $K$ be the joint budget. Define

* $a$ as the minimum sum of individual plan sizes with no joint constraints.
* $b$ as the minimum sum of individual plan sizes over lists of plans whose merged union has size at most $K$, imposing value uniqueness for S only. Use $B+1$ when infeasible.

For every threshold from zero through $B$, each of the two questions “is the minimum at most this threshold?” lies in NP. Guess one plan per target and verify its dependency graph and output. Merge identical histories bottom up, check the budget and any uniqueness constraint, and sum the individual sizes before merging. It suffices to guess at most $B$ joins in total. All individual optima fit this bound, so ignoring larger sums cannot change the comparison. This certificate also avoids a small ambiguity in the article’s proof. When a target occurs at several vertices, designating one need not cover all sinks. Taking precisely the union of the designated plans removes any extras.

The answer to the original decision problem is yes exactly when $a=b$. Each individual cost is at least its own optimum, so equality of the sums forces equality term by term. Binary search uses $O(\log(B+1))$ NP queries, placing both problems in $\mathrm{P}^{\mathrm{NP}[O(\log n)]}$ (usually called $\Theta_2^p$) for explicit input size $n$. This upper bound leaves membership in NP for general M and S open.
