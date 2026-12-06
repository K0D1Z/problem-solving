class Solution:
    def convertToTitle(self, columnNumber: int) -> str:
        res = []
        while columnNumber > 0:
            columnNumber -= 1
            r = columnNumber % 26
            s = chr(ord('A') + r)
            res.append(s)
            columnNumber //= 26 
        return "".join(res[::-1])

        