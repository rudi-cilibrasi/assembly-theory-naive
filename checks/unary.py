"""Exhaustive checks of the unary examples. Only the Python standard library."""

from itertools import combinations_with_replacement, product


def shortest(targets):
    """Iterative deepening over increasing sums, recording their operands."""
    goal = max(targets)
    def visit(chain, remaining, steps):
        last = chain[-1]
        if not remaining:
            if last == goal:
                yield steps
            return
        if last << remaining < goal:
            return
        limit = min(t for t in targets if t > last)
        for a, b in combinations_with_replacement(chain, 2):
            n = a + b
            if last < n <= limit and n << (remaining - 1) >= goal:
                yield from visit(chain + (n,), remaining - 1, steps + ((n, a, b),))

    for length in range((goal - 1).bit_length(), goal):
        result = list(visit((1,), length, ()))
        if result:
            return result


def stats(steps):
    depth = {1: 0}
    energy = 0
    for n, a, b in steps:
        depth[n] = 1 + max(depth[a], depth[b])
        energy += 1 + (1 + abs(depth[a] - depth[b])) ** 2
    return energy, depth[n]


def min_energy(goal, bound):
    # Equal value AND depth are interchangeable for this objective. Allow
    # repeated values at different depths, ordered by (value, depth).
    def visit(nodes, cost):
        nonlocal bound
        if cost + 2 >= bound:
            return
        for (a, da), (b, db) in combinations_with_replacement(nodes, 2):
            step = a + b, 1 + max(da, db)
            new = cost + 1 + (1 + abs(da - db)) ** 2
            if step > nodes[-1] and step[0] <= goal and new < bound:
                if step[0] == goal:
                    bound = new
                else:
                    visit(nodes + [step], new)
    visit([(1, 0)], 0)
    return bound


def histories(plan):
    table = {1: ()}
    for n, a, b in plan:
        table[n] = (n, table[a], table[b])
    return frozenset(table.values()) - {()}


def compare(a, b):
    options = [list(map(histories, shortest([n]))) for n in (a, b)]
    unions = [x | y for x, y in product(*options)]
    unique = [u for u in unions if len(u) == len({h[0] for h in u})]
    return min(map(len, unions)), min(map(len, unique), default=None)


if __name__ == "__main__":
    for n in (13, 25):
        plans = shortest([n])
        metrics = list(map(stats, plans))
        best_energy, depth = min(metrics)
        shallowest, energy = min((d, e) for e, d in metrics)
        print(n, "joins", len(plans[0]), "best (energy, depth)", (best_energy, depth),
              "shallowest", (energy, shallowest), "unrestricted energy",
              min_energy(n, best_energy))
    print("77, 83 collective", len(shortest([77, 83])[0]))
    for a, b in [(77, 83), (382, 1387)]:
        print(a, b, "multiplicity, singly", compare(a, b))
