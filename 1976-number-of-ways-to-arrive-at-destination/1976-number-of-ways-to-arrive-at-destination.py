class Solution(object):
    def countPaths(self, n, roads):
        import heapq
        pq=[]
        ways=[0]*(n)
        dist=[float('inf')]*(n)
        adj=[[] for _ in range(n)]
        for u,v,b in roads:
            adj[u].append((b,v))
            adj[v].append((b,u))
        heapq.heappush(pq,(0,0))
        dist[0]=0
        ways[0]=1
        M=10**9+7
        while pq:
            amount,node=heapq.heappop(pq)
            if amount>dist[node]:
                continue
            for weight,nxt in adj[node]:
                new_cost=weight+amount
                if new_cost<dist[nxt]:
                    ways[nxt]=ways[node]
                    dist[nxt]=new_cost
                    heapq.heappush(pq,(new_cost,nxt))
                elif new_cost==dist[nxt]:
                    ways[nxt]=(ways[nxt]+ways[node])%M
                    
        return ways[-1]%M
