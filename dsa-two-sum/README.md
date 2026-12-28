# Two Sum

Intermediate | dsa

### The problem

Given a list of integers `nums` and an integer `target`, find the two positions whose values add up to `target`, and return those two indices. Exactly one such pair exists, and you may not use the same element twice.

Implement `solve(nums, target)`. The signature and docstring are already in the editor.

### Examples

`solve([2, 7, 11, 15], 9)` returns `[0, 1]`, because `2 + 7 = 9`.

`solve([3, 2, 4], 6)` returns `[1, 2]`. The `3` at index 0 must not be paired with itself.

`solve([3, 3], 6)` returns `[0, 1]`: equal values are fine when they sit at different indices.

### Constraints

- `2 <= len(nums) <= 50 000`.
- Values can be negative or zero. The numbers are not sorted.
- Exactly one pair of different indices sums to `target`.
- Return the indices in increasing order: `[i, j]` with `i < j`.
- Checking every pair is O(n²) and too slow for the largest inputs. Aim for O(n).

### Hints

<details>
<summary>Hint 1</summary>

For each number `x` you are really asking: "have I already seen `target - x`?" That is a lookup, not a search.

</details>

<details>
<summary>Hint 2</summary>

Walk through the list once, keeping a dictionary from a value to its index. Check the dictionary **before** adding the current number, so a number is never paired with itself.

</details>
