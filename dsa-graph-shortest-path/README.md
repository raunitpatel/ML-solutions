# Shortest Path (Dijkstra)

Advanced | dsa

### The problem

A road network has `n` cities numbered `0` to `n - 1` and some one-way roads, each with a length. Starting from a city `source`, find the shortest distance to every city.

Implement `solve(n, edges, source)`. The signature and docstring are already in the editor.

- Each edge is `[u, v, w]`: a **one-way** road from `u` to `v` of length `w`.
- Return a list `dist` of length `n` where `dist[i]` is the length of the shortest route from `source` to city `i`.
- If a city cannot be reached, put `-1` for it. `dist[source]` is `0`.

### Examples

`solve(4, [[0, 1, 4], [0, 2, 1], [2, 1, 2], [1, 3, 1]], 0)` returns `[0, 3, 1, 4]`: the cheapest way to city 1 is `0 -> 2 -> 1` (1 + 2 = 3), not the direct road of length 4.

`solve(3, [[0, 1, 5]], 0)` returns `[0, 5, -1]`: city 2 is unreachable.

### Constraints

- `1 <= n <= 20 000` and `0 <= len(edges) <= 100 000`.
- Edge lengths are integers `0 <= w <= 10 000`. There are no negative lengths.
- There can be several roads between the same two cities, and roads from a city to itself.
- Try every path or relax every edge `n` times (Bellman-Ford) and large inputs are too slow. Aim for O((n + E) log n) time with a priority queue.

### Hints

<details>
<summary>Hint 1</summary>

Keep the best distance found so far for each city, starting with infinity for all but the source. Always expand the city with the smallest known distance next: with no negative roads, nothing found later can make it shorter.

</details>

<details>
<summary>Hint 2</summary>

Use `heapq` with entries `(distance, city)`. When you pop an entry whose distance is larger than the one already recorded for that city, it is out of date, so skip it. Otherwise relax each outgoing edge: if `dist[u] + w < dist[v]`, update `dist[v]` and push `(dist[v], v)`.

</details>
