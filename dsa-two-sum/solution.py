def solve(nums: list[int], target: int) -> list[int]:
    """
    nums: list of integers (not sorted)
    target: the sum to reach

    Returns:
        [i, j] with i < j and nums[i] + nums[j] == target. Exactly one
        such pair exists. Aim for O(n) time.
    """
    n = len(nums)
    dic = {}
    for i in range(n):
        if target - nums[i] in dic:
            return [dic[target - nums[i]], i]

        dic[nums[i]] = i
