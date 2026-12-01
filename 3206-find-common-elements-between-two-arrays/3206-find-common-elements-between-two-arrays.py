class Solution:
    def findIntersectionValues(self, nums1: List[int], nums2: List[int]) -> List[int]:
        d1, d2 = set(nums1), set(nums2)
        res1 = res2 = 0
        
        for n in nums1:
            if n in d2:
                res1 += 1
        for n in nums2:
            if n in d1:
                res2 += 1
        return [res1, res2]

        

        