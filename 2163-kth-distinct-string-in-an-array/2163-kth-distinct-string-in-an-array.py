class Solution:
    def kthDistinct(self, arr: list[str], k: int) -> str:
        d = dict()
        for a in arr:
            d[a] = 1 + d.get(a, 0)

        distinct = set([k for k, v in d.items() if v == 1])

        j = 1
        for i in arr:
            if i in distinct:
                if k == j:
                    return i
                j += 1
        return ""