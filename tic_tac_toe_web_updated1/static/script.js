
// Get all the game buttons
const cells = document.querySelectorAll(".cell");

// Get the status text and restart button
const statusText = document.getElementById("status");
const restartButton = document.getElementById("restart");

let playerSymbol = "X";
let aiSymbol = "O";

// Create an empty board
let board = ["", "", "", "", "", "", "", "", ""];

// Check whether the game is still running
let gameActive = true;

// Winning combinations
const winningCombinations = [
    [0, 1, 2],
    [3, 4, 5],
    [6, 7, 8],
    [0, 3, 6],
    [1, 4, 7],
    [2, 5, 8],
    [0, 4, 8],
    [2, 4, 6]
];
const choices = document.querySelectorAll('input[name="symbol"]');

choices.forEach(choice => {
    choice.addEventListener("change", () => {
        

        playerSymbol = choice.value;
        aiSymbol = playerSymbol === "X" ? "O" : "X";
        document.getElementById("ai-symbol").textContent = aiSymbol;

        restartGame();

    });
});

// Handle player click
async function playerMove(event) {

    const index = Number(event.target.dataset.index);

    // Check whether the position is occupied
    if (!gameActive || board[index] !== "") {
        return;
    }

    // Place X
   // Place player's symbol
    board[index] = playerSymbol;

    event.target.textContent = playerSymbol;
    event.target.classList.add(playerSymbol.toLowerCase());

    // Check game result
    if (checkGameResult()) {
        return;
    }

    // Ask AI to make its move
    statusText.textContent = "AI is thinking...";

    cells.forEach(cell => cell.disabled = true);

    try {

        const response = await fetch("/ai-move", {
            method: "POST",
            headers: {
                "Content-Type": "application/json"
            },
            body: JSON.stringify({
                board: board,
                aiSymbol: aiSymbol,
                playerSymbol: playerSymbol
            })
        });

        

        if (!response.ok) {
            throw new Error("AI request failed");
        }

        const data = await response.json();

        // Place AI's O
        // Place AI's symbol
        board[data.move] = aiSymbol;

        cells[data.move].textContent = aiSymbol;
        cells[data.move].classList.add(aiSymbol.toLowerCase());

        // Check game result again
        if (!checkGameResult()) {
            statusText.textContent = "Your turn!";
        }

    } catch (error) {

        console.error(error);
        statusText.textContent = "Could not connect to AI. Try again.";

    } finally {

        cells.forEach((cell, i) => {
            cell.disabled = !gameActive || board[i] !== "";
        });

    }
}


// Check winner or draw
function checkGameResult() {

    for (let combination of winningCombinations) {

        const [a, b, c] = combination;

        if (
            board[a] !== "" &&
            board[a] === board[b] &&
            board[b] === board[c]
        ) {

            statusText.textContent = board[a] === playerSymbol ? "You won!" : "AI wins!";

            gameActive = false;

            return true;
        }
    }

    // Check draw
    if (!board.includes("")) {

        statusText.textContent = "It's a draw!";

        gameActive = false;

        return true;
    }

    return false;
}


// Restart game
function restartGame() {

    board = ["", "", "", "", "", "", "", "", ""];

    gameActive = true;

    cells.forEach(cell => {

        cell.textContent = "";

        cell.classList.remove("x", "o");

        cell.disabled = false;

    });

    statusText.textContent = "Your turn!";
}


// Add click events
cells.forEach(cell => {
    cell.addEventListener("click", playerMove);
});


// Add restart event
restartButton.addEventListener("click", restartGame);
