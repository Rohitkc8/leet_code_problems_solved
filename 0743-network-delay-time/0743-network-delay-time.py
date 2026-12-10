class Solution(object):
    def networkDelayTime(self, times, n, k):
        import heapq
        pq=[]
        adj=[[] for _ in range(n+1)]
        for u,v,w in times:
            adj[u].append((v,w))
        heapq.heappush(pq,(0,k))
        dist=[float('inf')]*(n+1)
        dist[k]=0
        while pq:
            cost,node=heapq.heappop(pq)
            if cost>dist[node]:
                continue
            for nxt,weight in adj[node]:
                new_cost=cost+weight
                if dist[nxt]>new_cost:
                    dist[nxt]=new_cost
                    heapq.heappush(pq,(new_cost,nxt))
        ans=max(dist[1:])
        if ans==float('inf'):
            return -1
        else:
            return ans