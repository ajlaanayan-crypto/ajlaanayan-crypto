"""Minimax Tic-Tac-Toe engine backing the live interactive GitHub Profile game."""

from __future__ import annotations

import json
import os
import sys

REPO_ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
GAME_STATE_PATH = os.path.join(REPO_ROOT, "assets", "data", "game_state.json")

WIN_LINES = [
    (0, 1, 2), (3, 4, 5), (6, 7, 8),
    (0, 3, 6), (1, 4, 7), (2, 5, 8),
    (0, 4, 8), (2, 4, 6),
]


def default_state() -> dict:
    return {
        "board": [""] * 9,
        "status": "playing",
        "win_line": [],
        "scores": {"X": 0, "O": 0, "draws": 0},
        "last_player": "Open Board",
        "move_count": 0,
    }


def check_winner(board: list[str]) -> tuple[str | None, list[int]]:
    for a, b, c in WIN_LINES:
        if board[a] and board[a] == board[b] == board[c]:
            return board[a], [a, b, c]
    if all(cell != "" for cell in board):
        return "draw", []
    return None, []


def _minimax(board: list[str], is_max: bool, depth: int) -> int:
    winner, _ = check_winner(board)
    if winner == "O":
        return 10 - depth
    if winner == "X":
        return depth - 10
    if winner == "draw":
        return 0

    best = -100 if is_max else 100
    for i in range(9):
        if board[i] == "":
            board[i] = "O" if is_max else "X"
            score = _minimax(board, not is_max, depth + 1)
            board[i] = ""
            best = max(best, score) if is_max else min(best, score)
    return best


def best_ai_move(board: list[str]) -> int:
    """Pick an optimal Minimax move for O (fast corner heuristic on empty/early board)."""
    if board.count("") == 8 and board[4] == "":
        return 4
    best_score = -100
    move = -1
    for i in range(9):
        if board[i] == "":
            board[i] = "O"
            score = _minimax(board, False, 0)
            board[i] = ""
            if score > best_score:
                best_score = score
                move = i
    return move


def apply_issue_action(issue_title: str, actor: str) -> str:
    """Apply a game:move:<idx> or game:reset command from a GitHub Issue."""
    if os.path.isfile(GAME_STATE_PATH):
        with open(GAME_STATE_PATH, encoding="utf-8") as f:
            state = json.load(f)
    else:
        state = default_state()

    title = issue_title.strip().lower()

    if title.startswith("game:reset"):
        scores = state.get("scores", {"X": 0, "O": 0, "draws": 0})
        state = default_state()
        state["scores"] = scores
        state["last_player"] = f"@{actor} (reset)"
        msg = f"Match reset by @{actor}. Your move (X) is live on the profile board!"
    elif title.startswith("game:move:"):
        try:
            idx = int(title.split(":")[-1])
        except ValueError:
            return "Invalid cell coordinate. Use `game:move:0` through `game:move:8`."

        if not (0 <= idx <= 8):
            return "Cell index out of bounds (`0`–`8`)."
        if state.get("status") != "playing":
            return "This match has ended! Click **New Match** on the profile to start a fresh board."
        if state["board"][idx] != "":
            return f"Cell `0{idx + 1}` is already occupied! Please pick an empty cell."

        state["board"][idx] = "X"
        state["move_count"] = state.get("move_count", 0) + 1
        state["last_player"] = f"@{actor}"

        winner, line = check_winner(state["board"])
        if winner == "X":
            state["status"] = "X_won"
            state["win_line"] = line
            state["scores"]["X"] = state["scores"].get("X", 0) + 1
            msg = f"Nice move @{actor} at cell `0{idx + 1}` — **You defeated the Minimax AI!**"
        elif winner == "draw":
            state["status"] = "draw"
            state["scores"]["draws"] = state["scores"].get("draws", 0) + 1
            msg = f"Move at cell `0{idx + 1}` by @{actor} ended in a **Draw**!"
        else:
            ai_idx = best_ai_move(state["board"])
            if ai_idx != -1:
                state["board"][ai_idx] = "O"
                state["move_count"] += 1
            winner, line = check_winner(state["board"])
            if winner == "O":
                state["status"] = "O_won"
                state["win_line"] = line
                state["scores"]["O"] = state["scores"].get("O", 0) + 1
                msg = f"@{actor} played `0{idx + 1}`; Minimax AI countered at `0{ai_idx + 1}` and won!"
            elif winner == "draw":
                state["status"] = "draw"
                state["scores"]["draws"] = state["scores"].get("draws", 0) + 1
                msg = f"@{actor} played `0{idx + 1}`; Minimax AI countered at `0{ai_idx + 1}` — **Draw!**"
            else:
                msg = f"@{actor} played `0{idx + 1}`; Minimax AI countered at `0{ai_idx + 1}`. Board updated!"
    else:
        return "Unrecognized game command."

    os.makedirs(os.path.dirname(GAME_STATE_PATH), exist_ok=True)
    with open(GAME_STATE_PATH, "w", encoding="utf-8") as f:
        json.dump(state, f, indent=2)
    return msg


if __name__ == "__main__":
    title_arg = sys.argv[1] if len(sys.argv) > 1 else os.environ.get("ISSUE_TITLE", "")
    actor_arg = sys.argv[2] if len(sys.argv) > 2 else os.environ.get("ISSUE_AUTHOR", "player")
    print(apply_issue_action(title_arg, actor_arg))
