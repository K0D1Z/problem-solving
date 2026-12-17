class Solution:
    def replaceWords(self, dictionary: list[str], sentence: str) -> str:    
        sentence = sentence.split()
        res = []
        for s in sentence:
            t = s
            for i in dictionary:
                if i == s[:len(i)]:
                    if len(t) > len(i):
                        t = i
            res.append(t)
        return " ".join(res)