class Solution(object):
    def minFallingPathSum(self, grid):
        n=len(grid)
        dp=[[float('inf')]*n for _ in range(n)]
        for i in range(n):
            dp[0][i]=grid[0][i]
        print(dp)
        for i in range(1,n):
            for j in range(n):
                a=[]
                for k in range(n):
                    if k==j:
                        continue
                    else:
                        a.append(dp[i-1][k])
                dp[i][j]=grid[i][j]+min(a)
        return min(dp[-1])