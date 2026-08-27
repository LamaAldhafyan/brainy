"""
Color Match Challenge

Choose the actual color of the word,
not what the word says.
"""

import random
import streamlit as st


# ==================================================
# COLORS
# ==================================================

COLORS = {
    "Red": "red",
    "Blue": "blue",
    "Green": "green",
    "Yellow": "gold",
}


# ==================================================
# GENERATE CHALLENGE
# ==================================================

def generate_challenge():
    """Generate a word and a different display color."""

    word = random.choice(list(COLORS.keys()))

    color = random.choice(list(COLORS.keys()))

    # Make sure the word and its actual color are different
    while color == word:
        color = random.choice(list(COLORS.keys()))

    st.session_state.cm_word = word
    st.session_state.cm_color = color


# ==================================================
# RENDER
# ==================================================

def render():

    # -----------------------------------------
    # Initialize
    # -----------------------------------------

    if "cm_word" not in st.session_state:
        generate_challenge()

    if "cm_submitted" not in st.session_state:
        st.session_state.cm_submitted = False

    if "cm_result" not in st.session_state:
        st.session_state.cm_result = None


    # -----------------------------------------
    # CHALLENGE
    # -----------------------------------------

    if not st.session_state.cm_submitted:

        word = st.session_state.cm_word

        actual_color = COLORS[
            st.session_state.cm_color
        ]


        # -------------------------------------
        # Show Word
        # -------------------------------------

        st.markdown(
            f"""
            <div style="
                text-align: center;
                font-size: 64px;
                font-weight: bold;
                color: {actual_color};
                margin: 35px 0;
            ">
                {word.upper()}
            </div>
            """,
            unsafe_allow_html=True
        )


        # -------------------------------------
        # Answer
        # -------------------------------------

        choice = st.radio(
            "What color is the word?",
            list(COLORS.keys()),
            key="cm_choice"
        )


        if st.button(
            "Submit Answer",
            key="cm_submit",
            use_container_width=True
        ):

            st.session_state.cm_submitted = True

            if choice == st.session_state.cm_color:

                st.session_state.cm_result = 100

            else:

                st.session_state.cm_result = 0

            st.rerun()


    # ==================================================
    # RESULT
    # ==================================================

    else:

        if st.session_state.cm_result == 100:

            st.success(
                "Correct!"
            )

        else:

            st.error(
                f"Wrong! The correct color was "
                f"**{st.session_state.cm_color}**."
            )


        # Return score to app.py
        return st.session_state.cm_result


    return None