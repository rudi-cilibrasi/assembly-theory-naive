"""Check the joint-cost formula in JOINT.md by exhaustive binary parsing."""

from functools import cache
from itertools import combinations


@cache
def parses(word):
    if len(word) == 1:
        return [frozenset()]
    return [left | right | {word} for i in range(1, len(word))
            for left in parses(word[:i]) for right in parses(word[i:])]


def joint_cost(words):
    # Keep all choices of reusable strings. Charge every private node once.
    options = [parses(w) for w in words]
    possible = [frozenset().union(*choices) for choices in options]
    shared = set().union(*(a & b for a, b in combinations(possible, 2)))
    costs = {frozenset(): 0}
    for word, choices in zip(words, options):
        assert all(len(p) == len(word) - 1 for p in choices)
        new = {}
        for used, cost in costs.items():
            for p in choices:
                next_used = used | (p & shared)
                new[next_used] = min(new.get(next_used, float("inf")), cost + len(p - used))
        costs = new
    return min(costs.values())


def encode(edges, length):
    words = []
    for u, v in edges:
        sequence = (f"x{u}", f"y{u}", f"z{u},{v}", f"x{v}", f"y{v}")
        for i in range(3):
            suffix = tuple(f"p{len(words)},{j}" for j in range(length - 3))
            words.append(sequence[i:i + 3] + suffix)
    return words


if __name__ == "__main__":
    vertices = range(4)
    possible_edges = list(combinations(vertices, 2))
    checked = 0
    for m in range(1, len(possible_edges) + 1):
        for edges in combinations(possible_edges, m):
            cover = next(k for k in range(5) for chosen in combinations(vertices, k)
                         if all(u in chosen or v in chosen for u, v in edges))
            for length in (3, 4, 5):
                score = joint_cost(encode(edges, length))
                assert score == 3 * m * (length - 2) + m + cover
                checked += 1
    print("Graph and length combinations checked", checked)
