class Solution(object):
    def countSubIslands(self, grid1, grid2):
        from collections import deque
        m=len(grid1)
        n=len(grid1[0])
        visited=[[False]*n for _ in range(m)]
        q=deque()
        directions=[(1,0),(0,1),(-1,0),(0,-1)]
        co=0
        for i in range(m):
            for j in range(n):
                if grid2[i][j]==1 and not visited[i][j]:
                    q.append((i,j))
                    visited[i][j]=True
                    valid=True
                    while q:
                        r,c=q.popleft()
                        if grid1[r][c]==0:
                            valid=False
                        for dr,dc in directions:
                            nr=dr+r
                            nc=dc+c
                            if 0<=nr<m and 0<=nc<n and not visited[nr][nc] and grid2[nr][nc]==1:
                                q.append((nr,nc))
                                visited[nr][nc]=True
                    if valid:
                        co+=1

        return co