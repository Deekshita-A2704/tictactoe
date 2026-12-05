
def display_board(board):
    print()
    print(board[0] + " | " + board[1] + " | " + board[2])
    print("---------------------------------------------")
    print(board[3] + " | " + board[4] + " | " + board[5])
    print("----------------------------------------------")
    print(board[6] + " | " + board[7] + " | " + board[8])
    print()


def check_winner(board):
    wins = [
        [0, 1, 2],
        [3, 4, 5],
        [6, 7, 8],
        [0, 3, 6],
        [1, 4, 7],
        [2, 5, 8],
        [0, 4, 8],
        [2, 4, 6]
    ]

    for a, b, c in wins:
        if board[a] == board[b] == board[c] and board[a] != " ":
            return board[a]

    return None


def human_move(board):
    while True:
        try:
            position = int(input("Enter position (1-9): ")) - 1

            if 0 <= position < 9 and board[position] == " ":
                board[position] = "X"
                break
            else:
                print("Invalid position! Try again.")

        except ValueError:
            print("Please enter a number.")


def minimax(board, is_ai): 
    winner = check_winner(board)

    if winner == "O":
        return 10

    if winner == "X":
        return -10

    if " " not in board:
        return 0

    if is_ai:
        best_score = -float("inf")

        for i in range(9):
            if board[i] == " ":
                board[i] = "O"
                score = minimax(board, False)
                board[i] = " "
                best_score = max(best_score, score)

        return best_score

    else:
        best_score = float("inf")

        for i in range(9):
            if board[i] == " ":
                board[i] = "X"
                score = minimax(board, True)
                board[i] = " "
                best_score = min(best_score, score)

        return best_score


def ai_move(board):
    best_score = -float("inf")
    best_move = -1

    for i in range(9):
        if board[i] == " ":
            board[i] = "O"
            score = minimax(board, False)
            board[i] = " "

            if score > best_score:
                best_score = score
                best_move = i

    board[best_move] = "O"
    print("AI selected position:", best_move + 1)


def play_game():
    board = [" "] * 9

    print("Welcome to AI Tic-Tac-Toe!")
    print("You are X and the computer is O.")

    while True:
        display_board(board)

        human_move(board)

        if check_winner(board) == "X":
            display_board(board)
            print("Congratulations! You won!")
            break

        if " " not in board:
            display_board(board)
            print("It's a draw!")
            break

        ai_move(board)

        if check_winner(board) == "O":
            display_board(board)
            print("AI wins! Better luck next time.")
            break

        if " " not in board:
            display_board(board)
            print("It's a draw!")
            break


play_game()
