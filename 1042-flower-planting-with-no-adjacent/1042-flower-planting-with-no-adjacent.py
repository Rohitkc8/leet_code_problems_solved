class Solution(object):
    def gardenNoAdj(self, n, paths):
        from collections import deque

        adj = [[] for _ in range(n+1)]

        for u, v in paths:
            adj[u].append(v)
            adj[v].append(u)
        q=deque()
        visited =[False]*(n+1)
        colors=[0]*(n+1)
        for i in range(1,n+1):
            if not visited[i]:
                q.append(i)
                visited[i]=True
            while q:
                node=q.popleft()
                for nxt in adj[node]:
                    if not visited[nxt]:
                        q.append(nxt)
                        visited[nxt]=True
                used = set()

                for nei in adj[node]:
                    if colors[nei] != 0:
                        used.add(colors[nei])
                        
                for i in range(1,5):
                    if i not in used:
                        colors[node]=i
                        break
        return colors[1:]

