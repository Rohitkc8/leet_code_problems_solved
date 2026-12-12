class Solution(object):
    def maxProbability(self, n, edges, succProb, start_node, end_node):
        import heapq
        adj=[[] for _ in range(n)]
        for i in range(len(edges)):
            u=edges[i][0]
            v=edges[i][1]
            w=succProb[i]
            adj[u].append((w,v))
            adj[v].append((w,u))
        dist=[-1]*(n)
        dist[start_node]=1
        pq=[]
        heapq.heappush(pq,(-1,start_node))
        while pq:
            weight,node=heapq.heappop(pq)
            weight=-weight
            if weight<dist[node]:
                continue
            if node==end_node:
                return weight
            for w,nxt in adj[node]:
                new_prob=weight*(w)
                if new_prob>dist[nxt]:
                    dist[nxt]=new_prob
                    heapq.heappush(pq,(-new_prob,nxt))
        return 0.0
        