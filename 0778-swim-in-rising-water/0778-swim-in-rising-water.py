class Solution(object):
    def swimInWater(self, grid):
        import heapq
        n=len(grid)
        visited=[[False]*n for _ in range(n)]

        visited[0][0]=True
        pq=[]
        heapq.heappush(pq,(grid[0][0],0,0))
        directions=[(1,0),(0,1),(-1,0),(0,-1)]
        
        while pq:
            level,r,c=heapq.heappop(pq)

            if r==n-1 and c==n-1:
                return level
            
            for dr,dc in directions:
                nr=r+dr
                nc=c+dc
                if 0<=nr<n and 0<=nc<n and visited[nr][nc]==False:
                    new_level=max(level,grid[nr][nc])
                    heapq.heappush(pq,(new_level,nr,nc))
                    visited[nr][nc]=True
