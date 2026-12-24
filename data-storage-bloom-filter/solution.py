import math


class BloomFilter:
    """
    A Bloom filter over non-negative integer items.
    Base hashes: h1 = (item * 2654435761) % 2**32 and
    h2 = ((item * 40503) % 2**32) | 1. The i-th bit position of an item
    is (h1 + i * h2) % num_bits for i = 0 .. num_hashes - 1.
    """

    def __init__(self, num_bits: int, num_hashes: int) -> None:
        """Creates num_bits bits (a plain list of 0 and 1), all zero."""
        self.bits = [0 for i in range(num_bits)]
        self.num_hashes = num_hashes
        self.num_bits = num_bits

    def add(self, item: int) -> None:
        """Sets the item's num_hashes bit positions to 1."""
        h1 = (item * 2654435761) % 2**32
        h2 = ((item * 40503) % 2**32) | 1
        positions = [(h1 + i * h2) % self.num_bits for i in range(self.num_hashes)]
        for pos in positions:
            self.bits[pos] = 1
        

    def might_contain(self, item: int) -> bool:
        """
        Returns True only if every one of the item's bit positions is 1.
        Never modifies the filter.
        """
        h1 = (item * 2654435761) % 2**32
        h2 = ((item * 40503) % 2**32) | 1
        positions = [(h1 + i * h2) % self.num_bits for i in range(self.num_hashes)]
        return all(self.bits[i] == 1 for i in positions)


def false_positive_rate(num_items: int, num_bits: int, num_hashes: int) -> float:
    """Returns (1 - exp(-num_hashes * num_items / num_bits)) ** num_hashes."""
    return float((1.0 - math.exp(-num_hashes * num_items / num_bits)) ** num_hashes)

def optimal_num_hashes(num_bits: int, num_items: int) -> int:
    """Returns max(1, round((num_bits / num_items) * ln 2)) as an int."""
    return max(1, int(round((num_bits / num_items) * math.log(2))))
