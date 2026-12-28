# Rate Limiter (Token Bucket)

Advanced | dsa

### The problem

An API must stop one client from sending too many requests. The **token bucket** algorithm does this: a bucket holds up to `capacity` tokens, tokens are added at a constant `refill_rate` per second, and every request spends tokens. A request that finds too few tokens is rejected. This allows short bursts (up to `capacity` at once) while keeping the long-run rate at `refill_rate`.

Implement the class `RateLimiter`. The class and signatures are already in the editor. The clock is passed in by the caller as `timestamp` (in seconds), so the behaviour is exact and testable.

- `RateLimiter(capacity, refill_rate)`: a bucket that starts **full** (`capacity` tokens) at time 0.
- `refill(timestamp)`: add `(timestamp - last_timestamp) * refill_rate` tokens, never going above `capacity`, and remember `timestamp` as the last refill time.
- `is_allowed(timestamp, tokens_needed=1)`: refill first, then if at least `tokens_needed` tokens are available, spend them and return `True`; otherwise spend nothing and return `False`.

### Examples

```python
r = RateLimiter(capacity=3, refill_rate=1)   # 3 tokens, +1 per second
r.is_allowed(0)     # True   (2 left)
r.is_allowed(0)     # True   (1 left)
r.is_allowed(0)     # True   (0 left)
r.is_allowed(0)     # False  (empty)
r.is_allowed(1)     # True   (one second passed: +1 token, then spent)
r.is_allowed(1.5)   # False  (only 0.5 tokens)
r.is_allowed(2)     # True   (0.5 + 0.5 = 1 token)
```

### Constraints

- `capacity >= 1` and `refill_rate > 0`; both may be fractions such as `0.5`.
- `timestamp` never goes backwards between calls (it may stay the same).
- `tokens_needed` is an integer >= 1. A request needing more than `capacity` tokens can never succeed.
- A rejected request must not consume tokens, and must not stop the refill clock from advancing.
- O(1) time per call. No loops that add one token at a time.

### Hints

<details>
<summary>Hint 1</summary>

You do not need a timer that adds tokens. Store the token count and the time of the last update, and compute the tokens earned since then in one step when a request arrives.

</details>

<details>
<summary>Hint 2</summary>

`tokens = min(capacity, tokens + (timestamp - last) * refill_rate)`, then set `last = timestamp`. Do this at the start of every `is_allowed`, including the ones that get rejected.

</details>
