class Solution:
    def findDisappearedNumbers(self, nums: list[int]) -> list[int]:
        n = len(nums)
        nums = set(nums)
        r = []
        for i in range(1, n + 1):
            if i not in nums:
                r.append(i)
        return r
        