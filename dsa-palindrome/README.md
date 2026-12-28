# Longest Palindromic Substring

Intermediate | dsa

### The problem

A palindrome reads the same forwards and backwards, like `"racecar"` or `"noon"`. Given a string `s`, return its **longest palindromic substring**. A substring is a block of consecutive characters.

If several palindromic substrings have the longest length, return the one that starts **earliest** in `s`.

Implement `solve(s)`. The signature and docstring are already in the editor.

### Examples

`solve("babad")` returns `"bab"`. The substring `"aba"` is just as long, but `"bab"` starts earlier.

`solve("cbbd")` returns `"bb"`.

`solve("a")` returns `"a"`: a single character is a palindrome.

`solve("abcd")` returns `"a"`: no longer palindrome exists, and `"a"` starts first.

### Constraints

- `0 <= len(s) <= 3000`; the empty string returns `""`.
- `s` consists of any characters. Case matters: `"A"` and `"a"` are different.
- Checking every substring and testing each one is O(n³) and too slow. Aim for O(n²).

### Hints

<details>
<summary>Hint 1</summary>

Every palindrome has a centre. Instead of testing every substring, try every centre and grow outwards while the two characters on either side match.

</details>

<details>
<summary>Hint 2</summary>

There are two kinds of centre: a single character (odd length, like `"aba"`) and the gap between two characters (even length, like `"abba"`). Try both for each position, and only replace your best answer when the new palindrome is strictly longer, so ties keep the earliest start.

</details>
