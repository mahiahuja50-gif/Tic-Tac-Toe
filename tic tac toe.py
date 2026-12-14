import random

WINNING_COMBINATIONS = [
    (0, 1, 2), (3, 4, 5), (6, 7, 8),
    (0, 3, 6), (1, 4, 7), (2, 5, 8),
    (0, 4, 8), (2, 4, 6)
]


def get_winner(board):
    for a, b, c in WINNING_COMBINATIONS:
        if board[a] == board[b] == board[c] != "":
            return board[a]
    return None


def minimax(board, depth, maximizing):
    winner = get_winner(board)

    if winner == "O":
        return 10 - depth

    if winner == "X":
        return depth - 10

    if "" not in board:
        return 0

    if maximizing:
        best_score = float("-inf")

        for i in range(9):
            if board[i] == "":
                board[i] = "O"
                score = minimax(board, depth + 1, False)
                board[i] = ""
                best_score = max(best_score, score)

        return best_score

    best_score = float("inf")

    for i in range(9):
        if board[i] == "":
            board[i] = "X"
            score = minimax(board, depth + 1, True)
            board[i] = ""
            best_score = min(best_score, score)

    return best_score


def get_best_move(board, difficulty="Hard"):
    empty = [i for i in range(9) if board[i] == ""]

    if not empty:
        return None

    if difficulty == "Easy":
        return random.choice(empty)

    # First check whether O can win immediately.
    for i in empty:
        board[i] = "O"
        if get_winner(board) == "O":
            board[i] = ""
            return i
        board[i] = ""

    # Medium mode blocks an immediate X win.
    if difficulty == "Medium":
        for i in empty:
            board[i] = "X"
            if get_winner(board) == "X":
                board[i] = ""
                return i
            board[i] = ""

        return random.choice(empty)

    # Hard mode uses Minimax.
    best_score = float("-inf")
    best_moves = []

    for i in empty:
        board[i] = "O"
        score = minimax(board, 0, False)
        board[i] = ""

        if score > best_score:
            best_score = score
            best_moves = [i]
        elif score == best_score:
            best_moves.append(i)

    return random.choice(best_moves)