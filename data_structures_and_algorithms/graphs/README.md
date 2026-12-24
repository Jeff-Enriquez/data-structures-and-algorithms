# DFS Comparison Summary 

| Feature | Preorder | Postorder |
|---------|----------|-----------|
| Visit Timing | Record node on first entry. | Record node on last exit. |
| Primary Use | Tree cloning, prefix notation, serialization. | Node deletion, postfix notation, topological sort (via RPO). |
| Graph Property | Reflects discovery order. | Ensures all successors are processed first. |
| Reversal Relation | Reverse preorder is not postorder in graphs. | Reverse postorder is not preorder in graphs. |

# Kahn's Algorithm

`khans_algorithm.py` uses Kahn's algorithm to answer one question: is the
directed graph acyclic? It repeatedly removes nodes that currently have no
incoming edges. If every node is eventually removed, the graph is a DAG;
if any nodes remain, they are trapped inside one or more cycles. It runs
in `O(V + E)` time and `O(V)` space.

## Use case

Call `khans_algorithm(graph)` whenever you only need to know whether a
directed graph contains a cycle, without needing the offending nodes or a
particular ordering:

- **Dependency validation** — confirm a set of module/package/build
  dependencies has no circular dependency before committing to it.
- **Deadlock prevention** — verify a wait-for graph has no cycle before
  granting a set of locks or resources.
- **Prerequisite checks** — ensure a curriculum or workflow prerequisite
  graph is satisfiable.
- **Dataflow integrity** — assert a processing pipeline (one step feeding
  the next) is well-formed and has no feedback loop.

# Three-Color DFS

`three_color_dfs.py` answers the same question with a depth-first traversal.
Each node is white (unvisited), gray (currently on the active DFS path),
or black (fully processed). Reaching a gray node is a back edge, which
proves a cycle, so the answer is known the instant such an edge is found.
It runs in `O(V + E)` time and `O(V)` space. The module is written
iteratively (an explicit stack) to avoid recursion-depth limits; the
canonical form is recursive.

## Use case

Prefer `three_color_dfs(graph)` for cycle detection when the graph is
already at hand as an adjacency list, and you are reasoning depth-first.
The three-color scheme generalizes beyond this module: gray marks "in
progress," which is exactly what back-edge detection, strongly-connected
components (Tarjan), and DFS-based cycle detection all build on.

# Kahn's Algorithm vs. Three-Color DFS

Both return a boolean indicating whether the graph is acyclic, in
`O(V + E)` time and `O(V)` space. Choose based on how the graph and your
constraints are shaped:

| Consideration | Kahn's Algorithm | Three-Color DFS |
|---------------|------------------|-----------------|
| Strategy | Breadth-first: peel nodes with in-degree 0. | Depth-first: walk successors, watch for back edges. |
| Extra state | In-degree table and a queue. | Three colors plus an explicit stack (or recursion). |
| Cycle detection timing | After processing, leftover nodes reveal a cycle. | Immediately, on hitting a back edge. |
| Early exit | No — must drain the queue to be sure. | Yes — return `False` on the first back edge. |
| Input form | Fits edge lists, adjacency lists, or live in-degree counts. | Fits adjacency lists best; needs the successors. |
| Recursion depth | Not applicable — iterative queue. | Iterative here; the recursive form can hit the recursion limit on very deep graphs. |

**Use Kahn's algorithm when** you already maintain in-degrees, are given an
edge list, or want the simplest iterative implementation that requires no
recursion concerns.

**Use three-color DFS when** you already have an adjacency list and are
reasoning depth-first, or want to detect a cycle as early as possible
rather than after scanning the whole graph. If you write it recursively,
fall back to Kahn's algorithm (or keep the explicit stack) when the graph
can be deep enough to overflow the call stack.
