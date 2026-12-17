class Solution:
    def convertToBase7(self, num: int) -> str:
        if num == 0:
            return '0'

        sign = -1 if num < 0 else 1
        num *= sign
        res = []

        while num != 0:
            i = num % 7
            num //= 7
            res.append(str(i))
        if sign == -1:
            res.append('-')
        res.reverse()
        
        res = "".join(res)
        return res
        