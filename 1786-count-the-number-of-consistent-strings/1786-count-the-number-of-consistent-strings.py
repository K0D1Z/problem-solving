class Solution:
    def countConsistentStrings(self, allowed: str, words: List[str]) -> int:
        res = 0
        s = set()
        for i in allowed:
            s.add(i)
        
        for i in words:
            is_found = True
            for c in i:
                if c not in s:
                    is_found = False
            if is_found:
                res += 1
        return res