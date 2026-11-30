class Solution:
    def mergeArrays(self, nums1: List[List[int]], nums2: List[List[int]]) -> List[List[int]]:
        d = dict()
        for i, j in nums1:
            d[i] = j
        for i,j in nums2:
            d[i] = j + d.get(i, 0)
        
        res = []
        for k, v in d.items():
            res.append([k,v ])
        return sorted(res)