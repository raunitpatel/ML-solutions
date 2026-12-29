# Cycle Detection (Union-Find)

Advanced | dsa

### The problem

A network of `n` computers, numbered `0` to `n - 1`, is built by adding cables one at a time. A cable that joins two computers which were **already connected** (directly or through other cables) creates a loop. Given the list of undirected cables, say whether the network contains a **cycle**.

Implement `solve(n, edges)`. The signature and docstring are already in the editor.

### Examples

`solve(4, [[0, 1], [1, 2], [2, 3]])` returns `False`: a chain has no loop.

`solve(3, [[0, 1], [1, 2], [2, 0]])` returns `True`: the triangle closes a loop.

`solve(4, [[0, 1], [2, 3]])` returns `False`: two separate pieces, no loop in either.

`solve(2, [[0, 1], [1, 0]])` returns `True`: two cables between the same pair of computers form a loop of length 2.

### Constraints

- `1 <= n <= 100 000` and `0 <= len(edges) <= 200 000`.
- Each edge is `[a, b]` with `0 <= a, b < n`. The graph can be disconnected.
- A **self-loop** `[a, a]` counts as a cycle. Repeated edges count as a cycle.
- Aim for near O(E) time using union-find (disjoint sets).

### Hints

<details>
<summary>Hint 1</summary>

Give every computer a "group leader". Two computers are connected if and only if they have the same leader. A new cable between two computers with the same leader closes a loop.

</details>

<details>
<summary>Hint 2</summary>

`find(x)` follows parent pointers to the leader (compress the path as you go so later searches are fast). `union(a, b)` makes one leader point at the other. If `find(a) == find(b)` before the union, return `True` immediately.

</details>
