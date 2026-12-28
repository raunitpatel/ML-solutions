# Merge Intervals

Intermediate | dsa

### The problem

A calendar holds a list of busy periods, each written as `[start, end]`. Some overlap. Merge every group of overlapping periods into one, and return the merged periods sorted by start.

Two intervals **overlap** when they share at least one point, so `[1, 4]` and `[4, 5]` (touching at 4) are merged into `[1, 5]`. Implement `solve(intervals)`. The signature and docstring are already in the editor.

### Examples

`solve([[1, 3], [2, 6], [8, 10], [15, 18]])` returns `[[1, 6], [8, 10], [15, 18]]`.

`solve([[1, 4], [4, 5]])` returns `[[1, 5]]`.

`solve([[8, 10], [1, 3], [2, 6]])` returns `[[1, 6], [8, 10]]`: the input is not sorted.

`solve([[1, 10], [2, 3], [4, 5]])` returns `[[1, 10]]`: smaller intervals inside a big one disappear.

### Constraints

- `0 <= len(intervals) <= 100 000`; an empty input returns `[]`.
- Every interval is `[start, end]` with integers `start <= end`, possibly negative.
- The input is in any order and may contain duplicates.
- Aim for O(n log n) time.

### Hints

<details>
<summary>Hint 1</summary>

If the intervals are sorted by start, then an interval can only overlap with the one just before it in the merged result, never with an earlier one.

</details>

<details>
<summary>Hint 2</summary>

Keep a result list. For each interval in sorted order: if its start is <= the end of the last result interval, extend that last end to `max(last_end, end)`; otherwise append it as a new interval.

</details>
