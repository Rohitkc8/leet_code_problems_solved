
class Solution(object):
    def findTheCity(self, n, edges, distanceThreshold):
        import heapq

        graph = [[] for _ in range(n)]

        for l, m, h in edges:
            graph[l].append((m, h))
            graph[m].append((l, h))

        min_count = float('inf')
        ans = -1

        for i in range(n):
            pq = []
            dist = [float('inf')] * n
            dist[i] = 0
            heapq.heappush(pq, (0, i))
            while pq:
                cost, node = heapq.heappop(pq)
                if cost > dist[node]:
                    continue
                for u, v in graph[node]:
                    new_cost = cost + v
                    if new_cost < dist[u]:
                        dist[u] = new_cost
                        heapq.heappush(pq,(new_cost, u))
            count=0
            for k in range(len(dist)):
                if i!=k and dist[k]<=distanceThreshold:
                    count+=1
            if min_count>=count:
                min_count=count
                ans=i
        return ans

