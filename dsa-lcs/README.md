# Longest Common Subsequence

Advanced | dsa

### The problem

A **subsequence** of a string is what you get by deleting zero or more characters without changing the order of the rest. For example `"ace"` is a subsequence of `"abcde"`, but `"aec"` is not.

Given two strings `a` and `b`, return the **length** of their longest common subsequence. This is the idea behind `diff` and version control: the longer the shared subsequence, the more two texts have in common.

Implement `solve(a, b)`. The signature and docstring are already in the editor.

### Examples

`solve("abcde", "ace")` returns `3` (the subsequence `"ace"`).

`solve("abc", "abc")` returns `3`.

`solve("abc", "def")` returns `0`: nothing in common.

`solve("AGGTAB", "GXTXAYB")` returns `4` (the subsequence `"GTAB"`).

### Constraints

- `0 <= len(a), len(b) <= 2000`; either string may be empty (the answer is then `0`).
- Strings can contain any characters and case matters.
- Trying every subsequence of `a` takes O(2^n) time. Use dynamic programming: O(len(a) * len(b)) time.

### Hints

<details>
<summary>Hint 1</summary>

Look only at the last characters. If they are equal, they can both be used, and the answer is 1 plus the answer for the strings without them. If they differ, at least one of them is unused.

</details>

<details>
<summary>Hint 2</summary>

Let `dp[i][j]` be the answer for the first `i` characters of `a` and the first `j` of `b`. If `a[i-1] == b[j-1]` then `dp[i][j] = dp[i-1][j-1] + 1`, otherwise `max(dp[i-1][j], dp[i][j-1])`. You only ever need the previous row, so two rows are enough.

</details>
