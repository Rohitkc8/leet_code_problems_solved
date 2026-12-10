class Solution(object):
    def minimumObstacles(self, grid):
        import heapq
        m=len(grid)
        n=len(grid[0])
        pq=[]
        heapq.heappush(pq,(0,0,0))
        visited=[[False]*(n) for _ in range(m)]
        visited[0][0]=True
        directions=[(1,0),(-1,0),(0,-1),(0,1)]
        while pq:
            cost,r,c=heapq.heappop(pq)
            if r==m-1 and c==n-1:
                return cost
            for dr,dc in directions:
                nr=dr+r
                nc=dc+c
                if 0<=nr<m and 0<=nc<n and visited[nr][nc]==False:
                    if grid[nr][nc]==1:
                        heapq.heappush(pq,(cost+1,nr,nc))
                    else:
                        heapq.heappush(pq,(cost,nr,nc))
                    visited[nr][nc]=True
