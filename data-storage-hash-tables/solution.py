from typing import Any


class HashTable:
    """A hash table with separate chaining. Do not use dict or set inside."""

    def __init__(self, capacity: int = 8) -> None:
        """Creates `capacity` empty buckets. `capacity` stays readable."""
        self.capacity = capacity
        self.buckets = [[] for _ in range(self.capacity)]
        self.count = 0

    def put(self, key: Any, value: int | str) -> None:
        """
        Stores key -> value in bucket hash(key) % capacity, replacing the
        value if the key exists. After adding a NEW key, if load_factor()
        is above 0.75, double the capacity and rehash every pair.
        """
        bucket_pos = hash(key) % self.capacity
        bucket = self.buckets[bucket_pos]

        for i, (k, _) in enumerate(bucket):
            if k == key:
                bucket[i] = (key, value)
                return

        bucket.append((key, value))
        self.count += 1

        if self.load_factor() > 0.75:
            old_buckets = self.buckets
            self.capacity *= 2
            self.buckets = [[] for _ in range(self.capacity)]

            for b in old_buckets:
                for k, v in b:
                    new_pos = hash(k) % self.capacity
                    self.buckets[new_pos].append((k, v))

    def get(self, key: Any, default: Any = None) -> Any:
        """Returns the stored value, or `default` if the key is absent."""
        bucket_pos = hash(key) % self.capacity
        for k, v in self.buckets[bucket_pos]:
            if k == key:
                return v
        return default

    def delete(self, key: Any) -> bool:
        """Removes the key. Returns True if it was present, else False."""
        bucket_pos = hash(key) % self.capacity
        bucket = self.buckets[bucket_pos]
        for i, (k, _) in enumerate(bucket):
            if k == key:
                bucket.pop(i)
                self.count -= 1
                return True
        return False

    def __len__(self) -> int:
        """Returns the number of stored keys."""
        return self.count

    def load_factor(self) -> float:
        """Returns len(self) / capacity as a float."""
        return self.count / self.capacity

    def keys(self) -> list:
        """Returns a list of all keys, in any order."""
        ls = []
        for b in self.buckets:
            for k, _ in b:
                ls.append(k)
        return ls
