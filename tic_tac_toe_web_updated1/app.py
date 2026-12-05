

from flask import Flask, render_template, request, jsonify

app = Flask(__name__)


def check_winner(board):
    wins = [
        [0, 1, 2], [3, 4, 5], [6, 7, 8],
        [0, 3, 6], [1, 4, 7], [2, 5, 8],
        [0, 4, 8], [2, 4, 6]
    ]

    for a, b, c in wins:
        if board[a] == board[b] == board[c] and board[a] != "":
            return board[a]

    return None


def minimax(board, is_ai, ai_symbol, player_symbol, depth=0):
    winner = check_winner(board)

    if winner == ai_symbol:
        return 10 - depth

    if winner == player_symbol:
        return depth - 10

    if "" not in board:
        return 0

    if is_ai:
        best_score = -float("inf")
        symbol = ai_symbol
    else:
        best_score = float("inf")
        symbol = player_symbol

    for i in range(9):
        if board[i] == "":
            board[i] = symbol

            score = minimax(
                board, not is_ai,
                ai_symbol, player_symbol,
                depth + 1
            )

            board[i] = ""

            if is_ai:
                best_score = max(best_score, score)
            else:
                best_score = min(best_score, score)

    return best_score


def ai_move(board, ai_symbol, player_symbol):
    best_score = -float("inf")
    best_move = None

    for i in range(9):
        if board[i] == "":
            board[i] = ai_symbol

            score = minimax(
                board, False,
                ai_symbol, player_symbol
            )

            board[i] = ""

            if score > best_score:
                best_score = score
                best_move = i

    return best_move


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/ai-move", methods=["POST"])
def get_ai_move():
    data = request.get_json(silent=True)

    if not isinstance(data, dict):
        return jsonify({"error": "Invalid request"}), 400

    board = data.get("board")
    ai_symbol = data.get("aiSymbol")
    player_symbol = data.get("playerSymbol")

    if (
        not isinstance(board, list)
        or len(board) != 9
        or any(cell not in ("", "X", "O") for cell in board)
    ):
        return jsonify({"error": "Invalid board"}), 400

    if (
        ai_symbol not in ("X", "O")
        or player_symbol not in ("X", "O")
        or ai_symbol == player_symbol
    ):
        return jsonify({"error": "Invalid symbols"}), 400

    if board.count(player_symbol) != board.count(ai_symbol) + 1:
        return jsonify({"error": "Invalid turn"}), 400

    if check_winner(board) or "" not in board:
        return jsonify({"error": "Game is over"}), 400

    move = ai_move(board, ai_symbol, player_symbol)

    return jsonify({"move": move})


if __name__ == "__main__":
    app.run(debug=False, port=5003)
