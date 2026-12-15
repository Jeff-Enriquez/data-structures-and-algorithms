# Dynamic Programming

The mental model for dynamic programming:

1. State
2. Recurrence
3. Base cases
4. Order of execution

## State

### What it is

State is three things at once:

1. A tuple of parameters
2. A name for a subproblem
3. The holder of a stored value

Think of state as both a process snapshot and a subproblem identifier.

### Criteria

There are three criteria for a correct state:

1. Completeness -> correct
2. Minimality -> efficient
3. Enumerability -> implementable

State must satisfy all three criteria. State is complete when it captures every piece of information that affects future decisions. Staate is minimal when every parameter is essential and dropping any one would make two subproblems with different answers look identical. State is enumerable when the set of all states that can ever arise is finite.

## Recurrence

### Bellman optimality equation

`dp(s) = opt { c(s, a) ⊕ dp(T(s, a)) : a ∈ A(s) }`

The Bellman optimality equation is a template that applies to all dynamic programming algorithms.

- `dp(s)` is the optimal value (solution) at this state.
- `opt` the best over all actions.
- `c(s,a)` the immediate result of an action.
- `⊕` combination operator, such as: min, max, sum, OR, or AND.
- `dp(T(s,a))` the transition to smaller state.
- `a ∈ A(s)` the set of legal actions from s.

## Base cases

A base case is a state whose value is given directly, without invoking the recurrence.

### Genuine base cases

A genuine base case is a subproblem so trivial that its answer is known by inspection of the problem statement, not by computation. These are the "obvious" cases like the empty input, the trivial range, the single element, the configuration with no choices left. The answer is known because the problem itself tells us what the answer should be in that simple case.

### Boundary base case

A boundary base case is a subproblem that is generally outside the domain of the problem, but that the recurrence happens to reference. Its value is not given by the problem; it is chosen so that the recurrence at the smallest real subproblem produces the correct answer.

### Identifying base cases

Steps:

1. Locate the terminal states
2. Classify each genuine vs boundary
3. Assign values
4. Verify with three checks

#### Step 1: Locate the terminal states

Terminal state is where the recurrence either has no smaller states to refer to, or refers to states outside the recurrence's domain. Those terminal states are the candidates for base cases, and we identify them by tracing the recurrence's transition function T(s, a).

#### Step 2: Classify each candidate state

For each state we identified in step 1, we decide whether it is a genuine base case or a boundary base case. For each candidate state we identified in step 1, we ask whether the original problem, taken on its own, would assign an answer to the state and depending on the answer we classify them as genuine of boundary base cases.

- If the answer is yes, it is a genuine base case,
- If the answer is no, it is a boundary base case and only exists because the recurrence wrote a transition that points to it.

#### Step 3: Assign values

With every candidate state classified, we assign each one its value. The procedure differs based on the classification as given below.

For a genuine base case, the value is read directly from the problem statement. We take the state's parameter values, describe the trivial subproblem they represent, and write down the answer the problem assigns to that trivial subproblem. The values are usually simple like zero, one, a single element of the input because the subproblem is trivial.

For a boundary base case, the value comes from the operator-pair. It is a value that makes the recurrence work as expected and is generally the identity of opt which is +∞ for min, -∞ for max, 0 for sum, false for OR.

#### Step 4: Verify values

After the three steps, every state the recurrence might ever reference has a defined value. Either it is a state the recurrence itself computes, or it is in the base set with a value assigned at step 3. The dynamic programming algorithm is now complete and there are no gaps left.

### Verifying base cases

1. The smallest-instance check

We compute dp(s) by hand for the smallest non-trivial state, a state that is not itself a base case, but whose immediate dependencies are all base cases and verify the result matches the obvious answer to that small instance.

2. The domain-closure check

For every state the recurrence might reference, verify that the state is either in the recurrence's domain (a state the recurrence computes a value for) or in the set of base cases (a state whose value is defined directly). There must be no state in between with neither a recurrence-defined value nor a base-defined value. We also check that when multiple base-case statements apply to the same state they all agree. There should be no state inside the base set where two overlapping rules disagree on the value.

3. The sentinel-safety check

We check that for every boundary base case we have assigned a sentinel value and verify that the sentinel cannot be mistaken for a real answer when combined with the recurrence's operator. A sentinel that is the identity of opt (such as +∞ for min, -∞ for max, 0 for sum) is safe by construction in the abstract setting.

## Order of execution

| Aspect                   | Top-down (memoisation)              | Bottom-up (tabulation)              |
|--------------------------|-------------------------------------|-------------------------------------|
| Implementation style     | Recursive function with cache       | Iterative loops over a table        |
| Order discovery          | Implicit, via recursion             | Explicit, designed in advance       |
| States visited           | Only reachable from target          | All states in the table             |
| Constant factors         | Recursion and cache-lookup overhead | Tight inner loop, sequential access |
| Memory access pattern    | Random, cache-unfriendly            | Sequential, cache-friendly          |
| Stack depth              | Equal to longest dependency path    | Constant                            |
| Space optimisation       | Difficult                           | Often straightforward               |
| Mirrors the recurrence   | Closely                             | Less directly                       |
| Handles irregular states | Naturally                           | Requires explicit guards            |
| Initial development      | Faster                              | Slower                              |
| Production performance   | Lower ceiling                       | Higher ceiling                      |

### Top-down order of execution

Template for memoized recursive function.
```
function dp(s):                                     # entry: takes a state s
  if s in cache: return cache[s]                    # cache hit: return immediately
  if s is base case: return base_value(s)           # anchor: stop the recursion
  value = opt over a in A(s): c(s,a) ⊕ dp(T(s,a))  # recurse on dependencies, combine
  cache[s] = value; return value                    # store and return
```

### Bottom-up order of execution

The template for every bottom-up dynamic programming function.
```
dp = table indexed by the state space S              # allocate the table
for s in base cases B:  dp[s] = base value           # seed base cases
for s in dependency order over S \ B:                # dependency order loop
dp[s] = opt over a in A(s) of c(s,a) ⊕ dp[T(s,a)]   # apply the recurrence
return dp[s*]                                        # read the target
```
