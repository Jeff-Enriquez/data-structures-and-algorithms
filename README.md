# Data Structures and Algorithms

A collection of data structures, algorithms, and math utilities implemented
in Python. The repository is organized by topic, with each algorithm kept in
its own self-contained module so it can be read, tested, and reused on its
own.

## Project Structure

```
.
├── class_definitions/              Shared building blocks (e.g. TreeNode)
├── data_structures_and_algorithms/
│   ├── binary_trees/               Tree traversals (iterative, recursive, Morris, BFS)
│   ├── dynamic_programming/        0/1 knapsack + a guide to DP
│   ├── graphs/                     Graph, BFS/DFS, union-find
│   └── strings/                    String search and palindrome algorithms
└── math/                           Number-theory and geometry helpers
```

## Contents

### `class_definitions`

Shared type definitions imported by the rest of the project.

| Module | Description |
|--------|-------------|
| `tree_node` | Node type used as input to the binary-tree traversals. |

### `data_structures_and_algorithms/binary_trees`

Binary-tree traversals, each in an iterative, recursive, and (where
applicable) Morris variant. See the folder's `README.md` for a comparison of
preorder, inorder, and postorder visit order.

| Traversal | Iterative | Recursive | Morris |
|-----------|-----------|-----------|--------|
| Preorder  | `preorder_traversal_iterative` | `preorder_traversal_recursive` | `morris_preorder_traversal` |
| Inorder   | `inorder_traversal_iterative` | `inorder_traversal_recursive` | `morris_inorder_traversal` |
| Postorder | `postorder_traversal_iterative` | `postorder_traversal_recursive` | `morris_postorder_traversal` |

Also included: `breadth_first_search` (level-order traversal and the
largest-value-per-level pattern).

### `data_structures_and_algorithms/dynamic_programming`

| Module | Description |
|--------|-------------|
| `0_1_knapsack` | 0/1 knapsack solved bottom-up, with an item-recovery variant. |

The folder's `README.md` walks through the four-step mental model of dynamic
programming: state, recurrence, base cases, and order of execution.

### `data_structures_and_algorithms/graphs`

| Module | Description |
|--------|-------------|
| `graph` | Undirected graph as an adjacency list. |
| `breadth_first_search` | Level-by-level graph traversal. |
| `preorder_traversal_iterative` / `recursive` | Graph DFS (preorder). |
| `postorder_traversal_iterative` / `recursive` | Graph DFS (postorder). |
| `union_find` | Disjoint-set over a contiguous integer range. |
| `union_find_dict` | Disjoint-set over arbitrary hashable elements. |
| `khans_algorithm` | Cycle detection in a directed graph via Kahn's algorithm. |
| `three_color_dfs` | Cycle detection in a directed graph via three-color DFS. |

### `data_structures_and_algorithms/strings`

| Module | Description |
|--------|-------------|
| `kmp` | Knuth-Morris-Pratt single-pattern search. |
| `rabin_karp` | Rabin-Karp rolling-hash search. |
| `aho_corasick` | Aho-Corasick multi-pattern search. |
| `manacher` | Longest palindromic substring in linear time. |
| `hashing` | Polynomial rolling-hash helpers shared by Rabin-Karp. |

### `math`

| Module | Description |
|--------|-------------|
| `catalan_formula` | `n`-th Catalan number via closed form. |
| `combinations` | Number of ways to choose `r` of `n` items, order ignored (nCr). |
| `euclidean_distance` | Distance between two points on a 2D plane. |
| `factorial_peter_borwein` | Factorial via prime factorization (Legendre's formula). |
| `permutations` | Number of ways to arrange `r` of `n` items (nPr). |
| `prime_decompose` | Decompose a number into its prime factors. |
| `running_mean` | Calculate the running mean. |
| `sieve_of_eratosthenes` | All primes up to a limit. |
| `sum_of_arithmetic_series` | Sum of the first `n` terms of an arithmetic series. |
| `sum_of_geometric_series` | Sum of the first `n` terms of a geometric series. |

## Requirements

- Python 3.10+ (uses PEP 604 `X | None` type hints).

## Usage

Each module is self-contained and can be imported directly. For example:

```python
from class_definitions.tree_node import TreeNode
from data_structures_and_algorithms.binary_trees.inorder_traversal_iterative import (
    inorder_traversal_iterative,
)
from math.sieve_of_eratosthenes import sieve_of_eratosthenes

root = TreeNode(2, TreeNode(1), TreeNode(3))
print(inorder_traversal_iterative(root))  # [1, 2, 3]
print(sieve_of_eratosthenes(10))          # [2, 3, 5, 7]
```

Run the package from the repository root so that the `class_definitions` and
`data_structures_and_algorithms` packages are importable.
