import random
import streamlit as st


QUESTIONS = [

    {
        "q": "If you overtake the person in 2nd place, what place are you in?",
        "options": [
            "1st place",
            "2nd place",
            "3rd place",
            "Last place",
        ],
        "answer": "2nd place",
    },

    {
        "q": "A farmer has 10 sheep. All but 3 run away. How many are left?",
        "options": [
            "3",
            "7",
            "10",
            "0",
        ],
        "answer": "3",
    },

    {
        "q": "How many months have 28 days?",
        "options": [
            "1",
            "2",
            "6",
            "12",
        ],
        "answer": "12",
    },

]


def reset_game():

    st.session_state.qz_question = random.choice(QUESTIONS)
    st.session_state.qz_submitted = False
    st.session_state.qz_result = None


def render():

    # Initialize
    if "qz_question" not in st.session_state:
        reset_game()

    if "qz_submitted" not in st.session_state:
        st.session_state.qz_submitted = False

    if "qz_result" not in st.session_state:
        st.session_state.qz_result = None


    question = st.session_state.qz_question

    round_number = st.session_state.get("round", 0)


    # ==========================================
    # QUESTION
    # ==========================================

    if not st.session_state.qz_submitted:

        st.subheader(question["q"])

        choice = st.radio(
            "Choose your answer:",
            question["options"],
            key=f"qz_choice_{round_number}"
        )

        if st.button(
            "Submit Answer",
            key=f"qz_submit_{round_number}",
            use_container_width=True
        ):

            if choice == question["answer"]:

                st.session_state.qz_result = 100

            else:

                st.session_state.qz_result = 0

            st.session_state.qz_submitted = True

            st.rerun()


    # ==========================================
    # RESULT
    # ==========================================

    else:

        result = st.session_state.qz_result

        if result == 100:

            st.success("Correct! +100 points")

        else:

            st.error(
                f"Wrong! The answer was "
                f"**{question['answer']}**."
            )

        return result


    return None

