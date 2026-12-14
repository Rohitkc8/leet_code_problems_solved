class Solution(object):
    def makeConnected(self, n, connections):
        from collections import deque
        adj=[[] for _ in range(n)]
        c=0
        q=deque()
        for u,v in connections:
            adj[u].append(v)
            adj[v].append(u)
        visited=[False]*(n)
        if len(connections) < n-1:
            return -1
        for i in range(n):
            if not visited[i]:
                visited[i]=True
                q.append(i)
                c+=1
            while q:
                node=q.popleft()
                for nei in adj[node]:
                    if not visited[nei]:
                        q.append(nei)
                        visited[nei]=True
        return c-1