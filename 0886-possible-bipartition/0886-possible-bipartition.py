class Solution(object):
    def possibleBipartition(self, n, dislikes):
        from collections import deque
        adj=[[] for _ in range(n+1)]
        for v,u in dislikes:
            adj[v].append(u)
            adj[u].append(v)
        visited=[-1]*(n+1)
        q=deque()
        for i in range(1,n+1):
            if visited[i]==-1:
                q.append(i)
                visited[i]=0
            while q:
                node=q.popleft()
                for nxt in adj[node]:
                    if visited[nxt]==-1:
                        if visited[node]==0:
                            visited[nxt]=1
                        else:
                            visited[nxt]=0
                        q.append(nxt)
                    else:
                        if visited[nxt]==visited[node]:
                            return False
        return True
