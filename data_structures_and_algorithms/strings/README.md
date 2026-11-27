# String Search Comparison Summary

`hashing.py` provides the polynomial rolling-hash helpers shared by
Rabin-Karp; the other modules implement the three search strategies compared
below. Notation: `n` = text length, `m` = pattern length, `M` = sum of all
pattern lengths, `z` = number of reported matches.

| Feature | KMP | Rabin-Karp | Aho-Corasick |
|---------|-----|------------|--------------|
| Patterns matched | Single | Single (or) multiple same length | Multiple |
| Key idea | Prefix (failure) function | Rolling hash, then verify | Trie + failure/output links |
| Preprocessing | `O(m)` prefix function | `O(m)` hash + power | `O(M)` trie + BFS |
| Search time (worst case) | `O(n)` | `O(n·m)` | `O(n + z)` |
| Search time (expected) | `O(n)` | `O(n + m)` | `O(n + z)` |
| Extra space | `O(m)` | `O(1)` | `O(M)` |
| Text pointer backtracks? | Never | Never (slides window) | Never |
| Deterministic? | Deterministic | Exact (hash verified) | Deterministic |
| Best for | Guaranteed linear, single pattern | Multiple pattern of equal length | Many patterns searched at once |
