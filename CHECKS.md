# Checking all ten-bit strings

[Main analysis](ANALYSIS.md) · [Theory](THEORY.md)

I compared an independent exact solver with Figure 10 of [Bieniawski et al. (2026)](https://doi.org/10.1098/rsos.260082), using the authors' [Figure10.xls](https://github.com/szluk/AssemblyTheory/blob/f25450887f793090c4b4f89bd2e98bceb80f6135/Figure10.xls) at revision `f25450887f793090c4b4f89bd2e98bceb80f6135`. All 1,024 rows appear once in binary order. The comparison uses columns B through F of sheet `Figure_10`. This is a census, so differences are independent of sampling noise.

## Results

| Comparison | Result |
|---|---:|
| Column C, ASI, matches exact minimum | 1,024 / 1,024 |
| Column D, ASI_no_10, matches minimum with the composite `10` forbidden | 976 / 1,024 |
| Column D exceeds that minimum by one | 48 / 1,024 |
| Column E, RP_steps, exceeds C by one | 193 / 1,024 |
| Column E exceeds C by two | 12 / 1,024 |
| Column F, LZW_steps, exceeds C | 1,024 / 1,024 |

The caption says 100 strings have higher Re-Pair cost. Counting `E > C` in the workbook gives **205**, including both caption examples (decimal 34 and 928). This discrepancy compares the authors' own columns and needs no assumptions about my solver or Re-Pair tie-breaking. The manuscript and workbook may represent different runs. The available data do not resolve why they disagree.

### A five-step witness

Decimal 2, Excel row 4, is `0000000010`. The workbook gives six restricted steps. Here are five.

| Step | Join | Result |
|---:|---|---|
| 1 | 0 + 0 | `00` |
| 2 | 1st result + itself | `0000` |
| 3 | 2nd result + itself | `00000000` |
| 4 | 3rd result + 1 | `000000001` |
| 5 | 4th result + 0 | `0000000010` |

No step constructs the two-letter object `10`. The final word contains those adjacent letters, which is permitted by this interpretation. The paper's own constrained plan for decimal 34 also contains that substring within a longer result. Four steps cannot reach this particular target because it already costs five in the unrestricted calculation. A stronger restriction would need to specify which of these five operations is illegal. The code below lists all 48 disagreements.

## What changes with the comparison method?

The exact histogram for costs 4 through 8 is **20, 198, 502, 288, 16**. Forbidding the object `10` raises the true optimum for 165 words. Unrestricted maxima for lengths 1 through 10 are 0, 1, 2, 3, 4, 5, 6, 6, 7, 8.

| Pair frequencies | Tie choice | Exact | One extra join | Two extra joins |
|---|---|---:|---:|---:|
| Nonoverlapping | First encountered | 888 | 128 | 8 |
| Nonoverlapping | Best tied path | 972 | 46 | 6 |
| Overlapping | First encountered | 850 | 162 | 12 |
| Overlapping | Best tied path | 916 | 100 | 8 |
| Authors' spreadsheet | As supplied | 819 | 193 | 12 |

The first four rows are independent Re-Pair variants. For example, `000` has two overlapping occurrences of `00` and only one disjoint occurrence. Replacement always proceeds left to right without overlap. Each substitution costs one rule and joining $r$ residual tokens costs $r-1$. Exploring ties helps, but even the best of these rows misses 52 optima. These variants do not attempt to duplicate the preprint's memoization or the spreadsheet's implementation.

| Binary words, equally weighted per word | Count | Pearson correlation of exact ASI with LZW code count |
|---|---:|---:|
| Lengths 2–10 pooled | 2,044 | 0.6945 |
| Length 10 | 1,024 | 0.3482 |
| Length 10, five ones | 252 | 0.2556 |

The LZW column in **this** correlation counts emitted phrases. The workbook charges construction steps, including joins to assemble phrases into the final word. For example, decimal 34 has six emitted codes and eight workbook steps. Using the workbook's column F instead gives 0.3066 over length ten and 0.3035 for the balanced subset. This illustrates the difference between pooled and conditional association. It is a separate experiment from the published ZBC shuffles, which use a different alphabet, length and implementation.

## Reproduce

From the repository root, run the following with Python 3.10 or later. The first command uses only the standard library. The optional second command uses [uv](https://docs.astral.sh/uv/) to run with `xlrd` and downloads the pinned workbook into memory. The digest is checked before parsing.

```bash
awk '/^```python$/{p=1;next} /^```$/{p=0} p' CHECKS.md | python3 -
awk '/^```python$/{p=1;next} /^```$/{p=0} p' CHECKS.md | uv run --no-project --with xlrd==2.0.2 python - --workbook
```

**Why the solver is exact.** Work backwards from a set of required composites. Always expand a longest one, trying every possible binary split. Charge one join, remove the expanded word, then union its nonletter children with the remaining set. Equal children merge, including across different parents. No later split can reintroduce the expanded word because subsequent children are strictly shorter. Every optimal plan can use a single definition per word, so one branch represents it. Conversely every successful branch gives a legal plan in reverse. The cache stores exact costs of these sets. This is practical for the small examples here.

```python
from collections import Counter
from functools import cache
from math import inf
from statistics import correlation

@cache
def solve(todo, forbidden=None):
    if not todo:
        return 0
    v = max(todo, key=lambda word: (len(word), word))
    if v == forbidden:
        return inf
    rest = todo - {v}
    return 1 + min(solve(rest.union(u for u in (v[:i], v[i:]) if len(u)>1),
                         forbidden) for i in range(1,len(v)))

def ai(w, ban=None):
    return solve(frozenset([w]) if len(w)>1 else frozenset(), ban)

def lzw(w):
    d = set(w)
    count = 0
    while w:
        i = 1
        while w[:i+1] in d and i < len(w):
            i += 1
        if i < len(w):
            d.add(w[:i+1])
        count += 1
        w = w[i:]
    return count

def repair(w, overlap=False, best=False):
    def step(s):
        pairs = Counter(zip(s,s[1:]))
        if not overlap:
            for p in pairs:
                pairs[p] = s.count(''.join(p))
        high = max(pairs.values(), default=0)
        if high < 2:
            return len(s)-1
        choices = [p for p in pairs if pairs[p]==high]
        new = chr(ord(max(s))+1)
        return 1 + min(step(s.replace(''.join(p),new))
                       for p in (choices if best else choices[:1]))
    return step(w)

def wait(w):
    return sum(2**i for i in range(1,len(w)+1) if w[:i]==w[-i:])

def words(n):
    return [format(i, '0%db'%n) for i in range(2**n)]

W = words(10)
assert [ai(w) for w in ('zbzbzc','zzzbbc')] == [4,5]
for w in ['0000000010','0000100010','1110100000','0001011111',
          '0101010101','0000011111','0000101111']:
    print(w,ai(w),ai(w,'10'),lzw(w),wait(w))
print(sorted(Counter(map(ai,W)).items()))
print('ban changed',sum(ai(w,'10')>ai(w) for w in W))
for overlap in [False, True]:
    for best in [False,True]:
        print('overlap',overlap,'best',best,
              sorted(Counter(repair(w,overlap,best)-ai(w) for w in W).items()))
print('maxima',[max(map(ai,words(n))) for n in range(1,11)])
for group in [sum((words(n) for n in range(2,11)),[]),W,
              [w for w in W if w.count('0')==5]]:
    print(len(group),round(correlation(list(map(ai,group)),list(map(lzw,group))),4))

import sys
if '--workbook' in sys.argv:
    import hashlib, urllib.request, xlrd
    url = ('https://raw.githubusercontent.com/szluk/AssemblyTheory/'
           'f25450887f793090c4b4f89bd2e98bceb80f6135/Figure10.xls')
    data = urllib.request.urlopen(url,timeout=60).read()
    digest = 'cb4796b23fd46f5bf0562dfe4d2b55e2abed563ec6f11fd68a6c3c9f4242e296'
    if hashlib.sha256(data).hexdigest() != digest:
        raise ValueError('Unexpected workbook digest')
    sh = xlrd.open_workbook(file_contents=data).sheet_by_name('Figure_10')
    rows = [sh.row_values(i)[1:6] for i in range(1,sh.nrows)]
    assert [r[0] for r in rows] == W
    print('ASI differences',sum(ai(w)!=a for w,a,b,r,l in rows))
    print('ban gaps',Counter(b-ai(w,'10') for w,a,b,r,l in rows))
    for col in (3,4):
        print('gap counts',sorted(Counter(int(row[col]-row[1]) for row in rows).items()))
    for group in [rows,[r for r in rows if r[0].count('0')==5]]:
        print('LZW steps',correlation([r[1] for r in group],[r[4] for r in group]))
    for w,a,b,r,l in rows:
        if b != ai(w,'10'):
            print(w,'restricted workbook',int(b),'solver',ai(w,'10'))
```
