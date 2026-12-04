class Solution(object):
    def minFallingPathSum(self, matrix):
        r=len(matrix)
        c=len(matrix[0])
        dp=[[float('inf')]*(c) for _ in range(r)]
        for i in range(c):
            dp[0][i]=matrix[0][i]
        for i in range(1,r):
            for j in range(c):
                if j-1>=0 and j+1<r:
                    dp[i][j]=matrix[i][j]+min(dp[i-1][j],dp[i-1][j-1],dp[i-1][j+1])
                elif j-1<0:
                    dp[i][j]=matrix[i][j]+min(dp[i-1][j],dp[i-1][j+1])
                else:
                    dp[i][j]=matrix[i][j]+min(dp[i-1][j],dp[i-1][j-1])
        
        return (min(dp[-1]))