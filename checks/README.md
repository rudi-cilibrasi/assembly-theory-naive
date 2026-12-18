# Reproducing the joint assembly checks

Run from the repository root. The programs read no author code. The optional workbook supplies comparison values after the models have been specified. We tested with CPython 3.13, igraph 1.0.0, OR-Tools 9.15.6755 and openpyxl 3.1.5.

~~~bash
python3 checks/unary.py
python3 checks/reduction.py
python3 checks/strings.py
uv run --no-project --with igraph==1.0.0 --with ortools==9.15.6755 checks/molecules.py
~~~

To check each spreadsheet row, replace the standalone strings command with the following. The file is from [the authors’ December archive](https://github.com/szluk/AssemblyTheory/tree/f25450887f793090c4b4f89bd2e98bceb80f6135).

~~~bash
file=$(mktemp -d)/pairs.xlsx
curl -fL https://raw.githubusercontent.com/szluk/AssemblyTheory/f25450887f793090c4b4f89bd2e98bceb80f6135/SASI-MASI-CASI_N8_b2.xlsx -o "$file"
echo "caaa57cbb09b6b7e45e9ab5130d3b1e4dbcbf14778099b45777ec3d19b99db79  $file" | sha256sum -c -
uv run --no-project --with openpyxl==3.1.5 checks/strings.py "$file"
~~~

Expected results appear in the [review](../JOINT.md). The workbook comparison should print an empty mismatch dictionary. It covers the three sizes and the minimum energy at each of those sizes, one row per unordered distinct pair. It excludes the diagonal, reflected rows and ancillary statistics such as numbers of plans.

## How the string checks work

* [strings.py](strings.py) recursively tries every split of every word. If two branches construct the same substring in incompatible ways, the plan cannot be a shortest individual plan or part of a smallest collective program. Merging equal values and pruning would improve its size. Keep all consistent parses, including longer ones for C. For a pair, only common substrings can cross between plans. For each exact choice of histories on those substrings retain the cheapest completion, breaking ties by energy. Compare every remaining pair, charging identical histories once. For M and S require the individual minima. For C and S require common values to agree on history. Simultaneous reversal or exchange of letters preserves all six results. The five-bit energy tie check keeps all parses.
* [unary.py](unary.py) searches increasing addition chains by length, keeping operand choices and pruning when repeated doubling cannot reach the goal. For energy alone, the search allows the same length at different depths. Equal length and depth are interchangeable since all future costs depend only on those two quantities. Every step costs at least two, which bounds the search. Expected unrestricted energies are 15 for 13 and 19 for 25. The two large unary pairs check the cited counterexamples, without establishing minimality across all pairs.
* [reduction.py](reduction.py) enumerates binary parses and minimizes their union size, retaining the cheapest prefix of the target list per set of available shared substrings. It compares the result with the [cover formula](../THEORY.md#reduction-from-vertex-cover) for 189 graph and length combinations.

## How the graph check works

[molecules.py](molecules.py) encodes the labelled graphs explicitly, with hydrogens omitted. The two assignments around each six-membered ring start with opposite bond orders. We use the [preprint’s Definition 11](https://www.preprints.org/manuscript/202612.1568) and [supplementary drawings](https://github.com/szluk/AssemblyTheory/blob/f25450887f793090c4b4f89bd2e98bceb80f6135/GAS%26MAI/spaces.pdf). The labels F1/F2 and C1/C2 order the drawings by standalone cost. The code defines H1/H2 by the ring numbering. Toluene’s two assignments are isomorphic.

1. Enumerate every connected subset of at least two edges. Subdivide each edge by a new vertex colored by bond order, separate from the atom colors. Canonicalize these colored graphs with BLISS through igraph. Equality of canonical forms then implements atom- and bond-preserving isomorphism.
2. Retain each requested target as a mandatory definition, available for reuse inside others. A reusable intermediate must have two edge-disjoint occurrences in the expanded target forest. Enumerate all types satisfying that necessary condition. Distinct occurrences may share atoms.
3. For each definition, use Boolean variables to choose edge-disjoint occurrences of strictly smaller definitions inside it. An uncovered edge is a free one-edge piece. Every selected occurrence requires its definition, whose cost is paid once. If a definition partitions into $r$ pieces, charge $r-1$ joins. In the code, each chosen $k$-edge piece decreases the count of pieces by $k-1$.
4. This compression of the search is exact. In any optimal plan, expand through single-use intermediates until reaching target definitions, reused definitions or free edges. The remaining joins form trees on their input pieces and have precisely the charged cost. Conversely each partition can be built by adding adjacent pieces in connected order and identifying all shared atoms. The pieces cover a connected graph, so such an order exists. Sizes strictly increase along dependencies. The CP-SAT solver must report optimality for each minimum.
5. For the two restricted triple costs, solve each target separately at its optimum, exposing every fragment type that occurs in multiple targets, including those used only once. Force each exposed definition to split into two pieces. For the remaining private definitions, require a possible first join producing a private connected fragment. Every larger connected extension remains private, since otherwise its subfragment would also occur in another target. Reject infeasible partitions. Record each exposed product and the histories of its parents. Free bond types are determined by subtracting the nontrivial parents’ labelled edge multisets from the product. Enumerate all distinct exposed histories by excluding previously seen choices. Finally compare all combinations across the three targets, merging matching histories for M and rejecting conflicting ones for S.

The code checks the two ensembles in Proposition 1, the constrained triple in Figure 6 and a small case in which one requested path is used inside another. It does not enumerate chemical equivalence classes in general or verify the gossypol calculation. Its input is a set of graphs, without reaction kinetics, thermodynamics or synthesis data.
