class Solution(object):
    def findFarmland(self, land):
        from collections import deque
        q=deque()
        m=len(land)
        n=len(land[0])
        visited=[[False]*n for _ in range(m)]
        directions=[(0,1),(1,0)]
        ans=[]
        for i in range(m):
            for j in range(n):
                if land[i][j]==1 and not visited[i][j]:
                    q.append((i,j))
                    r1,r2=i,i
                    c1,c2=j,j
                    visited[i][j]=True
                    while q:
                        r,c=q.popleft()
                        r2=max(r,r2)
                        c2=max(c,c2)
                        
                        for dr,dc in directions:
                            nr=dr+r
                            nc=dc+c
                            if 0<=nr<m and 0<=nc<n and not visited[nr][nc] and land[nr][nc]==1:
                                q.append((nr,nc))
                                visited[nr][nc]=True
                    ans.append([r1,c1,r2,c2])
        return ans



        