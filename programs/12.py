N = 8
board = [-1] * N
first = []
solutions = 0
tested = 0


def safe(row, col):
    for r in range(row):
        if board[r] == col or abs(board[r] - col) == row - r:
            return False
    return True


def show(rows):
    for r in range(N):
        print(" " + " ".join("T" if rows[r] == c else "." for c in range(N)))

def place(row):
    global solutions, tested
    if row == N:
        solutions += 1
        if not first:
            first.extend(board)
        return
    for col in range(N):
        tested += 1
        if safe(row, col):
            board[row] = col
            place(row + 1)
            board[row] = -1

print("Placing", N, "surveillance towers on an", N, "x", N, "grid")
place(0)
print("\nFirst valid arrangement\n")
show(first)
print("\nTower coordinates")
for r in range(N):
    print(" Tower", r + 1, " row", r + 1, " column", first[r] + 1)
print("\nValid arrangements :", solutions)
print("Positions tested :", tested)
print("Brute force would test", N ** N, "arrangements")
