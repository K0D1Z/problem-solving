class Solution:
    def countLargestGroup(self, n: int) -> int:
        def getGroup(n: int) -> int:
            res = 0
            while n:
                res += n % 10
                n //= 10
            return res
        
        d = dict()
        maximum = float('-inf')

        for i in range(1, n + 1):
            i = getGroup(i)
            print(i)
            d[i] = 1 + d.get(i, 0)
            if d[i] > maximum:
                maximum = d[i]

        result = 0
        for i in d.values():
            if i == maximum:
                result += 1
        return result
        