class Solution:
    def minimumTotal(self, triangle: List[List[int]]) -> int:
        n = len(triangle)
        lastDp = [0] * n
        # 2000 i = 0
        # 5600 i = 1

        lastDp[0] = triangle[0][0]
        for i in range(1,n):
            nextDp = [0] * n

            for j in range(i + 1):
                if 1 <= j < i: 
                    nextDp[j] = min(lastDp[j - 1], lastDp[j]) + triangle[i][j]
                elif j == 0: 
                    nextDp[j] = lastDp[j] + triangle[i][j]
                else: 
                    nextDp[j] = lastDp[j - 1] + triangle[i][j]

            lastDp = nextDp

        return min(lastDp)