class Solution:
    def firstUniqChar(self, s: str) -> int:
        d = dict()
        for i in range(len(s)):
            if d.get(s[i], -1) == -1:
                d[s[i]] = i
            else:
                d[s[i]] = -2
            
        print(d)
        res = float('inf')
        for i in d.values():
            if i >= 0 and i < res:
                res = i
        if res == float('inf'):
            return -1
        return res
        