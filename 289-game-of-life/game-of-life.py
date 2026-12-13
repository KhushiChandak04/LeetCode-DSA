
class Solution(object):
    def gameOfLife(self, board):
        """
        :type board: List[List[int]]
        :rtype: None
        """
        m = len(board)
        n = len(board[0])

        for i in range(m):
            for j in range(n):
                count = 0 # initialise

                for r in range(i-1, i+2): # check all 8 neighbours
                    for c in range(j-1, j+2):

                        if (r == i and c == j) or r < 0 or r >= m or c < 0 or c >= n:
                            continue # skip current cell and out-of-bound positions

                        if board[r][c] == 1 or board[r][c] == 2:
                            count += 1 # count originally alive cells

                if board[i][j] == 1: # apply the 4 rules
                    if count < 2 or count > 3:
                        board[i][j] = 2 # alive becomes dead

                else:
                    if board[i][j] == 0 and count == 3:
                        board[i][j] = 3 # dead becomes alive

        #convert temporary values to final values
        for i in range(m):
            for j in range(n):

                if board[i][j] == 2:
                    board[i][j] = 0
                elif board[i][j] == 3:
                    board[i][j] = 1