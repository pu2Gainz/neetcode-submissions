class Solution:
    def climbStairs(self, n: int) -> int:
        dp = [0] * (n + 1)
        #base case
        one = 1
        two = 1

        for i in range(2, n+1):
            temp = one + two
            one = two
            two = temp

        return two
