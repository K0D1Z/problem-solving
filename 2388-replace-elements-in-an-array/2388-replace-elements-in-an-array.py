class Solution:
    def arrayChange(self, nums: list[int], operations: list[list[int]]) -> list[int]:
        d = dict()
        for i in range(len(nums)):
            d[nums[i]] = i

        for i, j in operations:
            idx = d.get(i, -1)
            if idx != -1:
                nums[d[i]] = j
                d[j] = idx
        return nums