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
        for key, val in self.dic.items():
            if key in other.dic:
                sum += other.dic[key] * val

        return sum
