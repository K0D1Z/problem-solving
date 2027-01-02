class Solution:
    def secondHighest(self, s: str) -> int:
        r = set(list(s))
        largest_found = False
        for i in range(9, -1, -1):
            if str(i) in r:
                if largest_found:
                    return i
                largest_found = True
        return -1
        