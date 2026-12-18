class Solution:
    def minFallingPathSum(self, grid: List[List[int]]) -> int:
        
        m = len(grid)
        n = len(grid[0])
        preMin = float('inf')
        preSecMin = float('inf')

        for i in range(n):
            if grid[0][i] < preMin:
                preSecMin = preMin
                preMin = grid[0][i]
            elif grid[0][i] < preSecMin:
                preSecMin = grid[0][i]


        for i in range(1, m):
            currMin = float('inf')
            currSecMin = float('inf')
            for j in range(n):
                if grid[i-1][j] == preMin:
                    grid[i][j] += preSecMin
                else:
                    grid[i][j] += preMin
                
                if grid[i][j] < currMin:
                    currSecMin = currMin
                    currMin = grid[i][j]
                elif grid[i][j] < currSecMin:
                    currSecMin = grid[i][j]

            preMin = currMin
            preSecMin = currSecMin
                

        return min(grid[-1])


        
