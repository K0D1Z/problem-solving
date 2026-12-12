class Solution:
    def missingNumber(self, nums: list[int]) -> int:
        # XOR: a^a = 0, a^0 = a, kolejnoÅÄ nie ma znaczenia (przemienny i ÅÄczny).
        # Pary siÄ kasujÄ (=0), wiÄc XOR indeksÃ³w 0..n i wartoÅci z nums zostawia brakujÄcÄ liczbÄ (0 ^ brakujaca_liczba) = brakujaca_liczba

        res = 0
        for i in range(0, len(nums) + 1):
            res ^= i
        for i in nums:
            res ^= i
        return res