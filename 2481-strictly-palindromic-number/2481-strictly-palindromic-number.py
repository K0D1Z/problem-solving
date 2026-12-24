class Solution:
    def isStrictlyPalindromic(self, n: int) -> bool:
        def check_new_base(n, b):
            nums = []
            while n:
                n, r = divmod(n, b)
                nums.append(str(r))
            res = ''.join(reversed(nums))
            return res == res[::-1]
        
        for b in range(2, n - 1):
            if not check_new_base(n ,b):
                return False
        return True
        