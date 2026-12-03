class Solution(object):
    def snakesAndLadders(self, board):
        from collections import deque
        n=len(board[0])
        visited=[False]*((n*n)+1)
        q=deque([(1,0)])
        visited[1]=True
        while q:
            curr,moves=q.popleft()
            if curr==n*n:   
                return moves
            for i in range(1,6+1):
                next_pos=curr+i
                if next_pos>n*n:
                    break   

                row=(next_pos-1)//n
                col=(next_pos-1)%n

                if row % 2 == 1:
                    col = n-1-col
                r = n-1-row

                if board[r][col] != -1:
                    next_pos = board[r][col]
                if visited[next_pos]==False:
                    q.append((next_pos,moves+1))
                    visited[next_pos]=True
        return -1

