class HashTable:
    """A hash map that resolves collisions by chaining.

    Attributes the tests look at:
        capacity: number of buckets (starts at the value passed in, 8 by default)
        buckets:  list of `capacity` lists; each entry is a [key, value] pair
        size:     number of stored keys
    """

    def __init__(self, capacity: int = 8):
        self.capacity = capacity
        self.buckets = [[] for _ in range(self.capacity)]
        self.count = 0

    def put(self, key, value) -> None:
        """Store key -> value, replacing the value if key already exists."""
        bucket_pos = hash(key) % self.capacity
        bucket = self.buckets[bucket_pos]

        for i, (k, _) in enumerate(bucket):
            if k == key:
                bucket[i] = (key, value)
                return

        bucket.append((key, value))
        self.count += 1

        if self.count > 0.75 * self.capacity:
            old_buckets = self.buckets
            self.capacity *= 2
            self.buckets = [[] for _ in range(self.capacity)]

            for b in old_buckets:
                for k, v in b:
                    new_pos = hash(k) % self.capacity
                    self.buckets[new_pos].append((k, v))

    def get(self, key, default=None):
        """Return the value for key, or default if key is missing."""
        bucket_pos = hash(key) % self.capacity
        for k, v in self.buckets[bucket_pos]:
            if k == key:
                return v
        return default

    def remove(self, key) -> bool:
        """Delete key. Return True if it was present, False otherwise."""
        bucket_pos = hash(key) % self.capacity
        bucket = self.buckets[bucket_pos]
        for i, (k, _) in enumerate(bucket):
            if k == key:
                bucket.pop(i)
                self.count -= 1
                return True
        return False

    def __len__(self) -> int:
        return self.count
