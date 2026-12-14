class Solution:
    def countCharacters(self, words: list[str], chars: str) -> int:
        res = 0
        d = dict()
        for i in chars:
            d[i] = 1 + d.get(i, 0)

        for i in words:
            d_temp = d.copy()
            is_found = True
            for w in i:
                x = d_temp.get(w, 0)
                if x == 0:
                    is_found = False
                else:
                    d_temp[w] -= 1
            if is_found:
                res += len(i)

        return res