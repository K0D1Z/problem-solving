class Solution:
    def longestPalindrome(self, s: str) -> int:
        d = dict()
        res = 0

        for i in s:
            d[i] = 1 + d.get(i, 0)
        
        is_odd_found = False
        for i in d.values():
            if i % 2 == 0:
                res += i
            else:
                is_odd_found = True
                res += i - 1

        if is_odd_found:
            res += 1
        return res