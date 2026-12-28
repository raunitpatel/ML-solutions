class RateLimiter:
    """A token bucket. The caller supplies the clock as `timestamp` in seconds."""

    def __init__(self, capacity: int, refill_rate: float):
        self.capacity = capacity
        self.bucket_left = self.capacity
        self.refill_rate = refill_rate
        self.last_timestamp = 0

    def refill(self, timestamp: float) -> None:
        """Add the tokens earned since the last refill (never above capacity)."""
        new_token = (timestamp - self.last_timestamp) * self.refill_rate
        self.bucket_left = min(self.capacity, self.bucket_left + new_token)
        self.last_timestamp = timestamp

    def is_allowed(self, timestamp: float, tokens_needed: int = 1) -> bool:
        """Refill, then spend tokens_needed if available. Return whether it was allowed."""
        self.refill(timestamp)
        if self.bucket_left >= tokens_needed:
            self.bucket_left -=tokens_needed
            return True
        return False
