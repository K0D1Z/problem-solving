class Solution:
    def findWinners(self, matches: list[list[int]]) -> list[list[int]]:
        losers = dict()
        winners = set()
        answer = [[], []]
        for i in range(len(matches)):
            winner, loser = matches[i]
            losers[loser] = 1 + losers.get(loser, 0)
            winners.add(winner)
        
        for k in winners:
            if k not in losers.keys():
                answer[0].append(k)
                
        for k, v in losers.items():
            if v == 1:
                answer[1].append(k)

        answer[0].sort()
        answer[1].sort()

        return answer
