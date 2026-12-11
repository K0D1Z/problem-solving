class Solution:
    def rotate(self, matrix: list[list[int]]) -> None:
        """
        Do not return anything, modify matrix in-place instead.
        """
        n = len(matrix)
        layers = n // 2    
    
        for i in range(0, layers):
            switches = n - 1 - 2*i
            for j in range(switches):
                first = matrix[i][i + j]
                second = matrix[i + j][n - 1 - i]
                third = matrix[n - 1 - i][n - 1 - i - j]
                forth = matrix[n - 1 - i - j][i]

                matrix[i][i + j] = forth
                matrix[i + j][n - 1 - i] = first
                matrix[n - 1 - i][n - 1 - i - j] = second
                matrix[n - 1 - i - j][i] = third
            