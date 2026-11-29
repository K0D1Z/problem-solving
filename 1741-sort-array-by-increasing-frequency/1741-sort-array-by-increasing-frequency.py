class Solution:
    def frequencySort(self, nums: list[int]) -> list[int]:
        h = dict()
        for n in nums:
            h[n] = 1 + h.get(n, 0)
        
        res = sorted(nums, key=lambda x: (h[x], -x))
        return res

        # cnt = Counter(nums)
        # return sorted(nums, key=lambda x: (cnt[x], -x))