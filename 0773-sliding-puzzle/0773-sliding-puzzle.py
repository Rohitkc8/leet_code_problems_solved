class Solution(object):
    def slidingPuzzle(self, board):
        from collections import deque

        adj = [[1,3],[0,2,4],[1,5],[0,4],[1,3,5],[2,4]]

        q = deque([(board, 0)])

        dic = {
            (0,0): 0,
            (0,1): 1,
            (0,2): 2,
            (1,0): 3,
            (1,1): 4,
            (1,2): 5
        }
        visited=[]
        visited.append(board)

        while q:
            state,steps=q.popleft()

            if state==[[1,2,3],[4,5,0]]:
                return steps

            for i in range(2):
                for j in range(3):
                    if state[i][j] == 0:
                        zero = dic[(i,j)]

            for nei in adj[zero]:
                r=nei//3
                c=nei%3
                new_state = [row[:] for row in state]
                new_state[zero//3][zero%3], new_state[r][c] = new_state[r][c], new_state[zero//3][zero%3]
                if new_state not in visited:
                    q.append((new_state,steps+1))
                    visited.append(new_state)
        return -1