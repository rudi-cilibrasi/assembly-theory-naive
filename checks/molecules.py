"""Check Proposition 1 of Bieniawski et al., preprint 202612.1568 v1."""

from collections import defaultdict
from itertools import combinations, product

import igraph as ig
from ortools.sat.python import cp_model


def ring(first):
    """Six-membered ring, numbering from zero, with alternating bond orders."""
    return [(i, (i + 1) % 6, first if i % 2 == 0 else 3 - first) for i in range(6)]


def molecules():
    # Elements in vertex order, followed by (atom, atom, bond order) triples.
    yield "T", "CCCCCCC", ring(2) + [(0, 6, 1)]
    for i, first in enumerate((2, 1), 1):
        # Fusaric acid: N at 0, carboxyl at 1, n-butyl at 4.
        yield f"F{i}", "NCCCCCCOOCCCC", ring(first) + [
            (1, 6, 1), (6, 7, 2), (6, 8, 1), (4, 9, 1),
            (9, 10, 1), (10, 11, 1), (11, 12, 1)]
        # 5-hydroxyferulic acid: side chain at 0, methoxy at 2.
        yield f"H{i}", "CCCCCC" + "CCCOO" + "OCOO", ring(first) + [
            (0, 6, 1), (6, 7, 2), (7, 8, 1), (8, 9, 2), (8, 10, 1),
            (2, 11, 1), (11, 12, 1), (3, 13, 1), (4, 14, 1)]
        # Coumarin: the lactone ring shares edge 0--1 with the benzene ring.
        yield f"C{i}", "CCCCCCOCCCO", ring(first) + [
            (0, 6, 1), (6, 7, 1), (7, 10, 2), (7, 8, 1), (8, 9, 2), (9, 1, 1)]


def canonical(atoms, edges):
    # Subdivide each edge with a vertex colored by bond order. Atom colors
    # are disjoint from bond colors. BLISS now handles both kinds of labels.
    vertices = sorted({v for a, b, _ in edges for v in (a, b)})
    indices = {v: i for i, v in enumerate(vertices)}
    colors = [ord(atoms[v]) for v in vertices] + [k for _, _, k in edges]
    graph = ig.Graph([(indices[v], i) for i, (a, b, _) in
                      enumerate(edges, len(vertices)) for v in (a, b)])
    graph.vs["color"] = colors
    ordered = graph.permute_vertices(graph.canonical_permutation(color=colors))
    return tuple(ordered.vs["color"]), tuple(sorted(ordered.get_edgelist()))


def fragments(atoms, edges, ids):
    """Map every connected edge subset of size >= 2 to its isomorphism type."""
    result = {}
    for n in range(2, len(edges) + 1):
        for subset in combinations(range(len(edges)), n):
            mask = sum(1 << e for e in subset)
            if n == 2:
                a, b = subset
                if set(edges[a][:2]).isdisjoint(edges[b][:2]):
                    continue
            elif sum((mask ^ (1 << e)) in result for e in subset) < 2:
                # A connected edge set has at least two removable edges
                # (leaves of a spanning tree in its line graph). Conversely
                # two such connected subsets overlap and cover the whole.
                continue
            key = canonical(atoms, [edges[e] for e in subset])
            result[mask] = ids.setdefault(key, len(ids))
    return result


def packing(targets, catalog, explicit=frozenset()):
    """Build an edge packing model. Keep all splits of explicit types visible."""
    model = cp_model.CpModel()
    occurrences = defaultdict(list)
    roots = {}
    for name in targets:
        whole = max(catalog[name])
        roots[catalog[name][whole]] = (name, whole)
        for mask, kind in catalog[name].items():
            occurrences[kind].append((name, mask))
    blocks = roots.copy()
    for kind, copies in occurrences.items():
        if kind in explicit or any(x != y or not a & b
                                   for (x, a), (y, b) in combinations(copies, 2)):
            blocks[kind] = copies[0]

    build = {k: model.new_bool_var("") for k in blocks}
    uses, choices = defaultdict(list), defaultdict(dict)
    costs = []
    for parent, (name, whole) in blocks.items():
        if parent in roots:
            model.add(build[parent] == 1)
        covering = defaultdict(list)
        discounts = []
        for part, kind in catalog[name].items():
            if kind not in blocks or part == whole or part & whole != part:
                continue
            use = model.new_bool_var("")
            choices[parent][part] = use
            uses[kind].append(use)
            model.add_implication(use, build[kind])
            discounts.append((part.bit_count() - 1) * use)
            for i in range(whole.bit_length()):
                if part & (1 << i):
                    covering[i].append(use)
        for group in covering.values():
            model.add(sum(group) <= build[parent])
        # A partition into r connected pieces takes exactly r-1 joins.
        cost = (whole.bit_count() - 1) * build[parent] - sum(discounts)
        costs.append(cost)
        if parent in explicit:
            model.add(cost == build[parent])  # precisely two pieces if built
    for k in blocks.keys() - roots.keys():
        model.add(sum(uses[k]) >= (1 if k in explicit else 2) * build[k])
    return model, sum(costs), blocks, build, choices


def solve(targets, catalog):
    model, cost, *_ = packing(targets, catalog)
    model.minimize(cost)
    solver = cp_model.CpSolver()
    solver.parameters.num_workers = 4
    status = solver.solve(model)
    if status != cp_model.OPTIMAL:
        raise RuntimeError(solver.status_name(status))
    return round(solver.objective_value)


def signatures(name, catalog, shared, optimum):
    """Enumerate histories visible to other targets in an individual optimum."""
    model, cost, blocks, build, choices = packing([name], catalog, shared)
    model.add(cost == optimum)
    solver = cp_model.CpSolver()
    solver.parameters.num_workers = 1
    types = catalog[name]
    while (status := solver.solve(model)) == cp_model.OPTIMAL:
        history = {}
        valid = True
        for k, (_, mask) in sorted(blocks.items(), key=lambda item: item[1][1].bit_count()):
            if not solver.value(build[k]):
                continue
            parts = [p for p, use in choices[k].items() if solver.value(use)]
            rest = mask ^ sum(parts)
            parts.extend(1 << i for i in range(rest.bit_length()) if rest & (1 << i))
            if k in shared:
                # Single bonds are free. Given the product and one nontrivial
                # child the other bond type follows by multiset subtraction.
                parents = tuple(sorted(history[types[p]] for p in parts if p in types))
                history[k] = k, parents
            elif not any((a | b) in types and types[a | b] not in shared
                         for a, b in combinations(parts, 2)):
                # The first join must already be private. Every connected
                # extension of that seed will then also be private.
                valid = False
                break
        if valid:
            yield frozenset(history.values())
            exclude = blocks.keys() & shared
        else:
            exclude = [k]
        variables = [var for i in exclude for var in (build[i], *choices[i].values())]
        model.add_bool_or([~v if solver.value(v) else v for v in variables])
    if status != cp_model.INFEASIBLE:
        raise RuntimeError(solver.status_name(status))


def constrained(targets, catalog, individual):
    kinds = [set(catalog[t].values()) for t in targets]
    shared = set().union(*(a & b for a, b in combinations(kinds, 2)))
    options = [set(signatures(t, catalog, shared, individual[t])) for t in targets]
    separate = sum(individual[t] for t in targets)
    multiple = singly = float("inf")
    for plans in product(*options):
        union = frozenset().union(*plans)
        size = separate - sum(map(len, plans)) + len(union)
        multiple = min(multiple, size)
        if len({k for k, _ in union}) == len(union):
            singly = min(singly, size)
    return multiple, singly


if __name__ == "__main__":
    ids = {}
    # A requested target can be a proper fragment of another target.
    # The second path requires two joins and can reuse the first path.
    path = [(0, 1, 1), (1, 2, 1), (2, 3, 1)]
    paths = {n: fragments("CCCC", path[:n], ids) for n in (2, 3)}
    assert solve([2, 3], paths) == 2
    catalog = {name: fragments(atoms, edges, ids) for name, atoms, edges in molecules()}
    individual = {name: solve([name], catalog) for name in catalog}
    print("Individual costs", individual)
    assert individual == {"T": 4, "F1": 9, "F2": 10, "H1": 9, "H2": 9, "C1": 6, "C2": 7}
    for f, other in product(("F1", "F2"), ("C1", "C2", "H1", "H2")):
        targets = [f, other] if other.startswith("C") else ["T", f, other]
        cost = solve(targets, catalog)
        print(targets, "collective", cost)
        assert cost == (13 if len(targets) == 2 else 17) - (f == "F2")
    for h in ("H1", "H2"):
        triple = ["T", "F1", h]
        result = constrained(triple, catalog, individual)
        print(triple, "multiplicity, singly", result)
        assert result == (20, 21)
