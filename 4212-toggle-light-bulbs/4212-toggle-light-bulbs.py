class Solution:
    def toggleLightBulbs(self, bulbs: list[int]) -> list[int]:
        d = dict()
        for b in bulbs:
            if d.get(b, -1) == -1:
                d[b] = True
            else:
                d[b] = not d[b]
        
        res = [k for k, v in d.items() if v]
        return sorted(res)