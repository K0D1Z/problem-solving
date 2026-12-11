class Solution:
    def isPerfectSquare(self, num: int) -> bool:
        l = 1
        r = num
        
        m = (r + l) // 2
        while abs(l - r) > 1:
            m = (r + l) // 2
            print(l, m, r)
            if m * m > num:
                r = m
            elif m * m < num:
                l = m
            else:
                return True
        return m * m == num
        

        