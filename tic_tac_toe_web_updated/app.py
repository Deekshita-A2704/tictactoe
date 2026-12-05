
from flask import Flask, render_template, request, jsonify

app = Flask(__name__)


# Check whether someone has won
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

        if board[a] == board[b] == board[c] and board[a] != "":
            return board[a]

    return None


# Minimax AI algorithm
def minimax(board, is_ai, depth=0):

    winner = check_winner(board)

    if winner == "O":
        return 10 - depth

    if winner == "X":
        return depth - 10

    if "" not in board:
        return 0

    if is_ai:

        best_score = -float("inf")

        for i in range(9):

            if board[i] == "":

                new_board = board.copy()
                new_board[i] = "O"

                score = minimax(new_board, False, depth + 1)

                best_score = max(best_score, score)

        return best_score

    else:

        best_score = float("inf")

        for i in range(9):

            if board[i] == "":

                new_board = board.copy()
                new_board[i] = "X"

                score = minimax(new_board, True, depth + 1)

                best_score = min(best_score, score)

        return best_score


# Find the best move for AI
def ai_move(board):

    best_score = -float("inf")
    best_move = None

    for i in range(9):

        if board[i] == "":

            new_board = board.copy()
            new_board[i] = "O"

            score = minimax(new_board, False, 0)

            if score > best_score:

                best_score = score
                best_move = i

    return best_move


# Display the website
@app.route("/")
def home():

    return render_template("index.html")


# Receive the board and return AI's move
@app.route("/ai-move", methods=["POST"])
def get_ai_move():

    data = request.get_json(silent=True)

    if not isinstance(data, dict):
        return jsonify({"error": "Invalid request"}), 400

    board = data.get("board")

    if (
        not isinstance(board, list)
        or len(board) != 9
        or any(cell not in ("", "X", "O") for cell in board)
    ):
        return jsonify({"error": "Invalid board"}), 400

    # Human must have just played X
    if board.count("X") != board.count("O") + 1:
        return jsonify({"error": "Invalid turn"}), 400

    if check_winner(board) is not None or "" not in board:
        return jsonify({"error": "Game is already over"}), 400

    move = ai_move(board)

    return jsonify({"move": move})


# Start Flask server
if __name__ == "__main__":
    app.run(debug=True, port=5002)
