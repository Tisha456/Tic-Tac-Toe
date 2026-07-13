# Tic Tac Toe Game

# Create the board
board = [" " for _ in range(9)]

# Display the board
def print_board():
    print()
    print(f" {board[0]} | {board[1]} | {board[2]}")
    print("---+---+---")
    print(f" {board[3]} | {board[4]} | {board[5]}")
    print("---+---+---")
    print(f" {board[6]} | {board[7]} | {board[8]}")
    print()

# Check winner
def check_winner(player):
    winning_positions = [
        [0,1,2],
        [3,4,5],
        [6,7,8],
        [0,3,6],
        [1,4,7],
        [2,5,8],
        [0,4,8],
        [2,4,6]
    ]

    for position in winning_positions:
        if board[position[0]] == board[position[1]] == board[position[2]] == player:
            return True

    return False

# Check if board is full
def board_full():
    return " " not in board

# Start the game
current_player = "X"

while True:

    print_board()

    try:
        move = int(input(f"Player {current_player}, enter position (1-9): ")) - 1
    except ValueError:
        print("Please enter a valid number.")
        continue

    if move < 0 or move > 8:
        print("Position must be between 1 and 9.")
        continue

    if board[move] != " ":
        print("That position is already taken.")
        continue

    board[move] = current_player

    if check_winner(current_player):
        print_board()
        print(f"🎉 Player {current_player} Wins!")
        break

    if board_full():
        print_board()
        print("It's a Draw!")
        break

    if current_player == "X":
        current_player = "O"
    else:
        current_player = "X"