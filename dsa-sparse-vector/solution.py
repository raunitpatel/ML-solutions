class SparseVector:
    """A vector that stores only its non-zero values."""

    def __init__(self, nums: list[int]):
        self.dic = {}
        for i,val in enumerate(nums):
            if val!=0:
                self.dic[i] = val

    def dot(self, other: "SparseVector") -> int:
        """Return the dot product with another SparseVector of the same length."""
        sum = 0
        small, big = self.dic, other.dic
        if len(small) > len(big):
            small, big = big, small
        total = 0
        for i, v in small.items():
            w = big.get(i)
            if w is not None:
                total += v * w
        return total
