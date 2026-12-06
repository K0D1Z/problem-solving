class Solution:
    def titleToNumber(self, columnTitle: str) -> int:
        e = 1
        res = 0
        n = len(columnTitle)
        for i in range(n-1, -1, -1):
            letter = ord(columnTitle[i]) - ord('A') + 1
            letter *= e
            res += letter
            e *= (ord('Z') - ord('A') + 1)
        return res