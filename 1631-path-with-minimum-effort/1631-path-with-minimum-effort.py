class Solution(object):
    def minimumEffortPath(self, heights):
        import heapq
        n=len(heights)
        m=len(heights[0])
        pq=[]
        heapq.heappush(pq,(0,0,0))
        dist=[[float('inf')]*m for i in range(n)]
        dist[0][0]=0
        directions=[(1,0),(0,1),(0,-1),(-1,0)]
        while pq:
            effort,r,c=heapq.heappop(pq)
            if r==n-1 and c==m-1:
                return effort
            if effort>dist[r][c]:
                continue
            for dr,dc in directions:
                nr=r+dr
                nc=c+dc
                if 0<=nr<n and 0<=nc<m :
                    new_effort=max(effort,abs(heights[r][c]-heights[nr][nc]))
                    if dist[nr][nc]>new_effort:
                        dist[nr][nc]=new_effort
                        heapq.heappush(pq,(new_effort,nr,nc))  
                

