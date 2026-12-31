class Solution:
    def findCenter(self, edges: list[list[int]]) -> int:
        d = dict()
        for e in edges:
            i, j = e
            d[i] = 1 + d.get(i, 0)
            if d[i] == 2:
                return i
            d[j] = 1 + d.get(j, 0)
            if d[j] == 2:
                return j
        return None
        