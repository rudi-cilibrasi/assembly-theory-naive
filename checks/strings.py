"""Independent enumeration for Łukaszyk and Masierak, Figures 6 and 9."""

from collections import Counter
from functools import cache, lru_cache
from itertools import combinations, product
from sys import argv


@cache
def plans(word):
    """All binary parses with one consistent history per distinct nonletter."""
    if len(word) == 1:
        return [({}, 0)]
    result = []
    for i in range(1, len(word)):
        a, b = word[:i], word[i:]
        for (left, da), (right, db) in product(plans(a), plans(b)):
            if any(left[w] != right[w] for w in left.keys() & right.keys()):
                continue
            history = (word, left.get(a), right.get(b))
            steps = left | right
            steps[word] = (history, 1 + (1 + abs(da - db)) ** 2)
            result.append((steps, 1 + max(da, db)))
    return result


@lru_cache(maxsize=256)
def project(word, shared):
    # Outside the common substrings no sharing or conflict is possible.
    # Keep the cheapest completion of each exact shared history.
    best = {}
    for steps, _ in plans(word):
        signature = frozenset(steps[w] for w in shared if w in steps)
        score = len(steps), sum(cost for _, cost in steps.values())
        if signature not in best or score < best[signature]:
            best[signature] = score
    return [(frozenset(h[0] for h, _ in sig), sig, size, energy)
            for sig, (size, energy) in best.items()]


@cache
def substrings(word):
    return frozenset(word[i:j] for i in range(len(word))
                     for j in range(i + 2, len(word) + 1))


def pair(a, b):
    shared = substrings(a) & substrings(b)
    left, right = project(a, shared), project(b, shared)
    separate = min(x[2] for x in left) + min(x[2] for x in right)
    collective = singly = multiple = (float("inf"), None)
    for (u, x, n, e), (v, y, m, f) in product(left, right):
        common = x & y
        if n + m != separate and n + m - len(common) > collective[0]:
            continue
        score = n + m - len(common), e + f - sum(c for _, c in common)
        if n + m == separate:
            multiple = min(multiple, score)
        if len(common) == len(u & v):  # all common values have identical histories
            collective = min(collective, score)
            if n + m == separate:
                singly = min(singly, score)
    if singly[1] is None:
        singly = (None, None)
    return collective, singly, multiple


def energy_ties(a, b):
    """Count minimum-energy S solutions without projecting away tied plans."""
    ca, _, _ = pair(a, b)
    costs = Counter()
    left, right = plans(a), plans(b)
    shortest = sum(min(len(p) for p, _ in options) for options in (left, right))
    for (x, _), (y, _) in product(left, right):
        if len(x) + len(y) == shortest and all(x[w] == y[w] for w in x.keys() & y.keys()):
            union = x | y
            costs[len(union), sum(c for _, c in union.values())] += 1
    return ca[0], min(costs), costs[min(costs)]


def representative(a, b):
    # Simultaneous reversal and/or exchange of 0 and 1 preserve every score.
    flip = str.maketrans("01", "10")
    return min(tuple(sorted((x, y))) for x, y in
               [(a, b), (a[::-1], b[::-1]), (a.translate(flip), b.translate(flip)),
                (a[::-1].translate(flip), b[::-1].translate(flip))])


def workbook(path):
    import openpyxl

    rows = openpyxl.load_workbook(path, read_only=True, data_only=True).active.values
    headers = next(rows)
    fields = ["casi", "sasi", "masi"]
    indices = [headers.index(k) for k in fields + [k + "_dirichlet_energy" for k in fields]]
    values = {}
    for row in rows:
        a, b = map(int, row[4:6])
        if a < b:
            assert (a, b) not in values
            values[a, b] = tuple(row[i] for i in indices)
    return values


def main():
    ties = energy_ties("00001", "00101")
    print("Conjecture 3 example, C, (S, energy), ties", ties)
    assert ties == (5, (6, 26), 2)
    expected = workbook(argv[1]) if len(argv) > 1 else None
    gaps, errors = Counter(), Counter()
    results = {}
    for i, j in combinations(range(256), 2):
        key = representative(f"{i:08b}", f"{j:08b}")
        if key not in results:
            results[key] = pair(*key)
        c, s, m = results[key]
        gaps[m[0] - c[0], s[0] is None] += 1
        if (i, j) in [(9, 37), (10, 43)]:
            print(i, j, "C, S, M (joins, energy)", c, s, m)
        if expected is not None:
            actual = (*[p[0] for p in (c, s, m)], *[p[1] for p in (c, s, m)])
            for k, (x, y) in enumerate(zip(actual, expected.pop((i, j)))):
                if x != y:
                    if not errors[k]:
                        print("First mismatch (pair, column, computed, workbook)", i, j, k, x, y)
                    errors[k] += 1
    print("Pairs by (M - C, S undefined)", sorted(gaps.items()))
    if expected is not None:
        print("Workbook mismatches by column", dict(errors))
        assert not expected and not errors


if __name__ == "__main__":
    main()
