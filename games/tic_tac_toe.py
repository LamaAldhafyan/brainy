"""
Tic Tac Toe Challenge

Player = X
Computer = O

Win = 100 points
Draw = 50 points
Lose = 0 points
"""

import random

import streamlit as st


WIN_LINES = [
    (0, 1, 2),
    (3, 4, 5),
    (6, 7, 8),
    (0, 3, 6),
    (1, 4, 7),
    (2, 5, 8),
    (0, 4, 8),
    (2, 4, 6),
]


# ==================================================
# CHECK WINNER
# ==================================================

def check_winner(board):

    for a, b, c in WIN_LINES:

        if (
            board[a] != ""
            and board[a] == board[b]
            and board[a] == board[c]
        ):
            return board[a]

    if all(cell != "" for cell in board):
        return "Draw"

    return None


# ==================================================
# COMPUTER MOVE
# ==================================================

def computer_move(board):

    empty_cells = [
        i
        for i, cell in enumerate(board)
        if cell == ""
    ]

    if not empty_cells:
        return None

    return random.choice(empty_cells)


# ==================================================
# RESET GAME
# ==================================================

def reset_game():

    st.session_state.xo_board = [""] * 9

    st.session_state.xo_turn = "X"

    st.session_state.xo_winner = None

    st.session_state.xo_result = None


# ==================================================
# RENDER
# ==================================================

def render():

    # -----------------------------------------
    # INITIALIZE
    # -----------------------------------------

    if "xo_board" not in st.session_state:
        reset_game()

    if "xo_result" not in st.session_state:
        st.session_state.xo_result = None


    board = st.session_state.xo_board


    # ==================================================
    # GAME
    # ==================================================

    if st.session_state.xo_winner is None:

        # -----------------------------------------
        # PLAYER TURN
        # -----------------------------------------

        if st.session_state.xo_turn == "X":

            st.caption("Your turn — You are X")

            for row in range(3):

                cols = st.columns(3)

                for col in range(3):

                    index = row * 3 + col

                    label = (
                        board[index]
                        if board[index]
                        else " "
                    )

                    if cols[col].button(
                        label,
                        key=f"xo_cell_{index}",
                        use_container_width=True
                    ):

                        # Make sure cell is empty
                        if board[index] == "":

                            board[index] = "X"

                            result = check_winner(board)


                            # -------------------------
                            # Player wins / draw
                            # -------------------------

                            if result is not None:

                                st.session_state.xo_winner = result

                                if result == "X":

                                    st.session_state.xo_result = 100

                                elif result == "Draw":

                                    st.session_state.xo_result = 50

                            else:

                                st.session_state.xo_turn = "O"


                            st.rerun()


        # -----------------------------------------
        # COMPUTER TURN
        # -----------------------------------------

        else:

            st.caption(" Computer's turn...")

            move = computer_move(board)

            if move is not None:

                board[move] = "O"

                result = check_winner(board)


                # -------------------------
                # Computer wins / draw
                # -------------------------

                if result is not None:

                    st.session_state.xo_winner = result

                    if result == "O":

                        st.session_state.xo_result = 0

                    elif result == "Draw":

                        st.session_state.xo_result = 50

                else:

                    st.session_state.xo_turn = "X"


                st.rerun()


    # ==================================================
    # RESULT
    # ==================================================

    else:

        result = st.session_state.xo_winner


        if result == "X":

            st.success(" You won!")

        elif result == "O":

            st.error(" Computer won!")

        elif result == "Draw":

            st.warning(" Draw!")


        # Return score to app.py
        return st.session_state.xo_result


    return None