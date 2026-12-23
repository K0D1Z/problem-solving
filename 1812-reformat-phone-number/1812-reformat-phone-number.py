class Solution:
    def reformatNumber(self, number: str) -> str:
        res = []
        number = number.replace("-", "").replace(" ", "")
        n = len(number)

        if n % 3 == 1 or n % 3 == 2:
            for i in range(n):
                if i + 2 == n and i != 0:
                    res.append('-')
                    res.append(number[i])
                    res.append(number[i+1])
                    break
                elif i % 3 == 0 and i != 0:
                    res.append('-')
                res.append(number[i])
        else:
            for i in range(n):
                if i % 3 == 0 and i != 0:
                    res.append('-')
                res.append(number[i])

        return ''.join(res)
        
