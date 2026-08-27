"""
Number Guesser Challenge

Guess the secret number between 1 and 100.
Fewer attempts = higher score.
"""

import random
import streamlit as st


# ==================================================
# GAME SETUP
# ==================================================

def reset_game():

    st.session_state.ng_target = random.randint(1, 100)
    st.session_state.ng_attempts = 0
    st.session_state.ng_finished = False
    st.session_state.ng_history = []
    st.session_state.ng_result = None


# ==================================================
# RENDER
# ==================================================

def render():

    # -----------------------------------------
    # Initialize
    # -----------------------------------------

    if "ng_target" not in st.session_state:
        reset_game()

    if "ng_attempts" not in st.session_state:
        st.session_state.ng_attempts = 0

    if "ng_finished" not in st.session_state:
        st.session_state.ng_finished = False

    if "ng_history" not in st.session_state:
        st.session_state.ng_history = []

    if "ng_result" not in st.session_state:
        st.session_state.ng_result = None


    # -----------------------------------------
    # GAME
    # -----------------------------------------

    if not st.session_state.ng_finished:

        st.write(
            "Choose a number between **1 and 100**."
        )


        col1, col2 = st.columns(2)

        with col1:
            st.metric(
                "Attempts",
                st.session_state.ng_attempts
            )

        with col2:
            st.metric(
                "Range",
                "1 - 100"
            )


        # -------------------------------------
        # Guess
        # -------------------------------------

        guess = st.number_input(
            "Your guess",
            min_value=1,
            max_value=100,
            step=1,
            key=f"ng_guess_input_{st.session_state.round}"
        )


        if st.button(
            "Submit Guess",
            key=f"ng_check_btn_{st.session_state.round}",
            use_container_width=True
        ):

            target = st.session_state.ng_target

            st.session_state.ng_attempts += 1


            # ---------------------------------
            # Correct
            # ---------------------------------

            if guess == target:

                attempts = st.session_state.ng_attempts

                score = max(
                    100 - (attempts - 1) * 10,
                    10
                )

                st.session_state.ng_result = score
                st.session_state.ng_finished = True

                st.rerun()


            # ---------------------------------
            # Too Low
            # ---------------------------------

            elif guess < target:

                st.session_state.ng_history.append(
                    {
                        "guess": guess,
                        "result": "Higher"
                    }
                )

                st.rerun()


            # ---------------------------------
            # Too High
            # ---------------------------------

            else:

                st.session_state.ng_history.append(
                    {
                        "guess": guess,
                        "result": "Lower"
                    }
                )

                st.rerun()


        # -------------------------------------
        # History
        # -------------------------------------

        if st.session_state.ng_history:

            st.subheader("Previous Guesses")

            for item in reversed(
                st.session_state.ng_history
            ):

                st.write(
                    f"**{item['guess']}** → "
                    f"{item['result']}"
                )


    # ==================================================
    # RESULT
    # ==================================================

    else:

        score = st.session_state.ng_result
        attempts = st.session_state.ng_attempts

        st.success(
            "You found the secret number!"
        )

        st.write(
            f"The number was **{st.session_state.ng_target}**."
        )

        st.write(
            f"You found it in **{attempts} attempts**."
        )

        st.subheader(
            f"+{score} points"
        )

        return score


    return None