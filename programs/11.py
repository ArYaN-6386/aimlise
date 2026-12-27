HUMAN = "X"
AI = "O"
board = [" "] * 9
LINES = [(0, 1, 2), (3, 4, 5), (6, 7, 8),
        (0, 3, 6), (1, 4, 7), (2, 5, 8),
        (0, 4, 8), (2, 4, 6)]

def show():
    for r in range(0, 9, 3):
        print(" " + " | ".join(board[i] if board[i] != " " else str(i)
                                for i in range(r, r + 3)))
        if r < 6:
            print("---+---+---")

def wins(player):
    return any(all(board[i] == player for i in line) for line in LINES)

def moves():
    return [i for i in range(9) if board[i] == " "]

def minimax(depth, is_ai):
    if wins(AI):
        return 10 - depth
    if wins(HUMAN):
        return depth - 10
    if not moves():
        return 0
    scores = []
    for i in moves():
        board[i] = AI if is_ai else HUMAN
        scores.append(minimax(depth + 1, not is_ai))
        board[i] = " "
    return max(scores) if is_ai else min(scores)

def best_move():
    best_cell, best_score = None, -100
    for i in moves():
        board[i] = AI
        score = minimax(1, False)
        board[i] = " "
        if score > best_score:
            best_cell, best_score = i, score
    return best_cell, best_score

def play():
    print("You are X and the computer is O. Cells are numbered 0 to 8.\n")
    while True:
        show()
        move = input("\nYour move (0-8): ")
        if not move.isdigit() or int(move) not in moves():
            print("That cell is not free.")
            continue
        board[int(move)] = HUMAN
        if wins(HUMAN) or not moves():
            break
        cell, score = best_move()
        board[cell] = AI
        print("\nAI plays", cell, "with score", score)
        if wins(AI) or not moves():
            break
    print()
    show()
    print("\nResult:", "You win" if wins(HUMAN)
        else "AI wins" if wins(AI) else "Draw")

play()
