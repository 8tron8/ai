def is_safe(board, row, col, n):
    for c in range(col):
        r = board[c]
        if r == row or abs(r - row) == abs(c - col):
            return False
    return True

def solve_nqueens_csp(n, col=0, board=None):
    if board is None:
        board = [-1] * n
    if col == n:
        return board
    for row in range(n):
        if is_safe(board, row, col, n):
            board[col] = row
            result = solve_nqueens_csp(n, col + 1, board)
            if result:
                return result
            board[col] = -1
    return None

def print_board(board):
    n = len(board)
    for r in range(n):
        line = ""
        for c in range(n):
            if board[c] == r:
                line += " Q "
            else:
                line += " . "
        print(line)
    print()

n = 4
solution = solve_nqueens_csp(n)
if solution:
    print_board(solution)
else:
    print("No solution exists.")
