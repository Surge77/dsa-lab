# dsa-lab

[![tests](https://github.com/Surge77/dsa-lab/actions/workflows/tests.yml/badge.svg)](https://github.com/Surge77/dsa-lab/actions/workflows/tests.yml)

Data structures and algorithms implemented from scratch in Python, with a spaced-repetition drill that makes
you re-implement them from memory and grades the result against the same tests as the reference code.

Each structure implements its own operations instead of wrapping `dict`, `set` or `collections`. Storage is a
Python list, either preallocated and managed by hand (dynamic array, circular queue, trie) or used as a growable
buffer (stack, queue, heaps). [INDEX.md](INDEX.md) lists every concept with its complexity and when to use it.

## Requirements

* Python 3.11 or newer. The library has no dependencies.
* The pinned tools in `requirements-dev.txt` (pytest, pytest-cov, ruff) to run the tests and the linter.

## Getting started

```bash
git clone https://github.com/Surge77/dsa-lab.git
cd dsa-lab
python -m pip install --require-hashes -r requirements-dev.txt
python -m pip install --no-deps -e .
python drill.py        # what to revise now
```

`conftest.py` puts the repository root on `sys.path`, so `python drill.py` and `python -m pytest` also work in
a bare checkout without installing anything. The drill needs a source checkout because it grades attempts with
the test suite in `Tests/`.

## The drill

```text
$ python drill.py --topic quick_sort

  Quick sort   [Sorting / efficient]   slug: quick_sort

  INVARIANT
    After partition(lo, hi) returns p: arr[p] is final,
    arr[lo:p] <= arr[p] <= arr[p+1:hi+1].

  TARGET COMPLEXITY   O(n log n) / O(n log n) / O(n^2)   space O(log n)
  PROPERTIES          stable no  in-place yes  adaptive no

  YOUR FILE   drills/attempts/quick_sort.py
              (fresh stub: every body raises NotImplementedError)

  Fill in every body, then:
      python drill.py --check quick_sort
```

The prompt shows the invariant and the target complexity, but not the code, the pitfalls or the interview
problems. `--check` grades your file with `Utils/contracts.py`, the contract the reference implementations meet
in CI. The curiosity sorts (sleep sort, bogosort, sorting networks, external sorts) are never
scheduled on their own; drill them with `--topic <slug>`. A pass lengthens the interval before the next review (1, 3, 7, 16, 35, then 90 days); a fail resets it to
one day.

| Command | Purpose |
|---|---|
| `python drill.py` | Start the most overdue or weakest topic. |
| `python drill.py --topic heaps` | Drill one concept or family. |
| `python drill.py --check <slug>` | Grade your attempt and reschedule it. |
| `python drill.py --list --due-only` | Topics due now. |
| `python drill.py --stats` | Progress summary. |
| `python drill.py --reveal <slug>` | Show the reference implementation after an attempt. |

[docs/how_to_revise.md](docs/how_to_revise.md) describes how to use the drill for revision.

## Layout

| Path | Contents |
|---|---|
| `Linear/` | Dynamic array, stack, queue, circular queue, deque, singly and doubly linked lists, monotonic stack and deque. |
| `Hash/` | Hash map and hash set (separate chaining), and an LRU cache built on them. |
| `Non_Linear/` | Binary tree, BST, AVL tree, traversals, heaps, trie, union-find, range-query structures (segment tree with and without lazy propagation, Fenwick tree, sparse table), binary lifting for LCA, and four graph variants with their algorithms, including Kahn, Tarjan, bipartite checks and 0-1 BFS. |
| `Sorting/` | Sorting algorithms, grouped by family. |
| `Searching/` | Searching algorithms, grouped by family. |
| `Strings/` | String matching: KMP (prefix function), the Z-function, and rolling hashes (Rabin-Karp). |
| `Dynamic_Programming/` | Knapsack (0/1 and unbounded), longest increasing subsequence, LCS and edit distance, interval DP (matrix chain), bitmask DP (travelling salesman). |
| `Number_Theory/` | GCD, extended GCD and modular inverse, sieve and smallest prime factors, fast power and nCr mod p. |
| `Bit_Manipulation/` | Popcount, lowest set bit, submask enumeration, XOR pairing, Gray code. |
| `curriculum/` | One `Topic` record per concept: mental model, invariant, complexity, use cases, pitfalls, interview problems. |
| `drills/` | Stub generation, grading and the review schedule. |
| `Utils/` | Tracing (`trace.py`), empirical complexity (`complexity.py`), test contracts (`contracts.py`), generation (`sync.py`). |
| `Tests/` | The pytest suite. |
| `docs/` | Longer notes on individual structures, and decision guides for sorting and searching. |

## The curriculum is the source of truth

Each concept's `Topic` record in `curriculum/` generates its row in `INDEX.md`, the teaching header at the top of
its implementation file, the drill prompt, and the blank stub you implement into.

```bash
python -m Utils.sync          # regenerate
python -m Utils.sync --check  # fail if anything is stale (CI runs this)
```

`Tests/test_curriculum.py` fails if an implementation file has no curriculum entry, if a cross-reference points
nowhere, or if `INDEX.md` is out of date.

## Seeing how an algorithm behaves

`Utils.trace` records the reads and writes an algorithm makes, without modifying it:

```python
from Utils.trace import trace_sort
from Sorting.simple.bubble_sort import bubble_sort

print(trace_sort(bubble_sort, [5, 1, 4, 2, 8]))
```

`python -m Utils.complexity` times each sort at doubling input sizes and reports whether the growth matches the
complexity it claims.

## Tests

```bash
python -m pytest                    # everything
python -m pytest -m "not slow"      # skip sleep sort and bogosort
python -m pytest --cov              # with coverage (minimum 80%)
ruff check .
```

Sorts and searches are covered by suites generated from the curriculum, so adding an algorithm adds its tests.
Graph algorithms are also checked against brute-force references on random graphs.

## Contributing

See [CONTRIBUTING.md](CONTRIBUTING.md). Report bugs through the issue templates and security problems as
described in [SECURITY.md](SECURITY.md). Participation is covered by the [Code of Conduct](CODE_OF_CONDUCT.md).

## Related

* [Leetcode-Dump](https://github.com/Surge77/Leetcode-Dump): interview problem notes that use these structures.

## License

[MIT](LICENSE).
