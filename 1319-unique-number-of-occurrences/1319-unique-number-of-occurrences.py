class Solution:
    def uniqueOccurrences(self, arr: list[int]) -> bool:
        d = dict()
        for a in arr:
            d[a] = 1+ d.get(a, 0)
        
        if len(set(d.values())) == len(d.values()):
            return True
        return False