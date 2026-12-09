class Solution:
    def countNegatives(self, grid: list[list[int]]) -> int:
        res = 0
        for a in range(len(grid)):
            i = 0
            j = len(grid[a]) - 1
            while i <= j:
                k = (i + j) // 2
                if grid[a][k] < 0:
                    j = k - 1
                else:
                    i = k + 1
            res += len(grid[a]) - i
        return res