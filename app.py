import random
import time

import streamlit as st

from db import get_top_scores, save_score

from games import (
    color_match,
    quiz,
    tic_tac_toe,
    number_guesser,
)


# ==================================================
# PAGE SETUP
# ==================================================

st.set_page_config(
    page_title="Brainy",
    page_icon="🧠",
    layout="centered"
)


# ==================================================
# SETTINGS
# ==================================================

TOTAL_ROUNDS = 5


# ==================================================
# CHALLENGES
# ==================================================

CHALLENGES = {

    "color_match": {
        "name": "Color Match",
        "description": "Identify the actual color of the word.",
        "module": color_match,
    },

    "quiz": {
        "name": "Brainy Quiz",
        "description": "Answer tricky questions.",
        "module": quiz,
    },

    "tic_tac_toe": {
        "name": "Tic Tac Toe",
        "description": "Beat the computer.",
        "module": tic_tac_toe,
    },

    "number_guesser": {
        "name": "Number Guesser",
        "description": "Guess the secret number.",
        "module": number_guesser,
    },
}


# ==================================================
# SESSION STATE
# ==================================================

defaults = {

    "player_name": "",

    "game_started": False,

    "game_intro": False,

    "game_over": False,

    "total_score": 0,

    "round": 0,

    "current_challenge": None,

    "previous_challenge": None,

    "score_saved": False,

    # Whole game timer
    "game_start_time": None,

    "final_time": 0,

}


for key, value in defaults.items():

    if key not in st.session_state:
        st.session_state[key] = value


# ==================================================
# HELPER FUNCTIONS
# ==================================================

def choose_next_challenge():

    """
    Choose a challenge that is different
    from the previous challenge.
    """

    available = [
        challenge
        for challenge in CHALLENGES
        if challenge != st.session_state.previous_challenge
    ]

    selected = random.choice(available)

    st.session_state.current_challenge = selected
    st.session_state.previous_challenge = selected


def reset_challenge_state(challenge):

    """
    Remove the session state belonging
    to the completed challenge.
    """

    prefixes = {

        "color_match": "cm_",

        "quiz": "qz_",

        "tic_tac_toe": "xo_",

        "number_guesser": "ng_",

    }

    prefix = prefixes.get(challenge)

    if not prefix:
        return

    keys_to_delete = [
        key
        for key in list(st.session_state.keys())
        if key.startswith(prefix)
    ]

    for key in keys_to_delete:
        del st.session_state[key]


def clear_old_score_keys():

    """
    Remove score keys from previous games.
    """

    keys_to_delete = [
        key
        for key in list(st.session_state.keys())
        if key.startswith("score_added_")
    ]

    for key in keys_to_delete:
        del st.session_state[key]


def get_elapsed_time():

    """
    Calculate total time spent in the entire game.
    """

    if st.session_state.game_start_time is None:
        return st.session_state.final_time

    elapsed = (
        time.time()
        - st.session_state.game_start_time
    )

    return int(elapsed)


def format_time(seconds):

    minutes = seconds // 60
    seconds = seconds % 60

    return f"{minutes:02d}:{seconds:02d}"


# ==================================================
# GAME CONTROL
# ==================================================

def start_game():

    st.session_state.game_started = True

    st.session_state.game_intro = True

    st.session_state.game_over = False

    st.session_state.total_score = 0

    st.session_state.round = 0

    st.session_state.current_challenge = None

    st.session_state.previous_challenge = None

    st.session_state.score_saved = False

    st.session_state.game_start_time = None

    st.session_state.final_time = 0

    clear_old_score_keys()


def begin_challenges():

    st.session_state.game_intro = False

    st.session_state.round = 1

    st.session_state.previous_challenge = None

    choose_next_challenge()

    # Start ONE timer for the whole game
    st.session_state.game_start_time = time.time()

    st.session_state.final_time = 0


def return_home():

    st.session_state.game_started = False

    st.session_state.game_intro = False

    st.session_state.game_over = False

    st.session_state.total_score = 0

    st.session_state.round = 0

    st.session_state.current_challenge = None

    st.session_state.previous_challenge = None

    st.session_state.score_saved = False

    st.session_state.game_start_time = None

    st.session_state.final_time = 0

    clear_old_score_keys()


# ==================================================
# START SCREEN
# ==================================================

if not st.session_state.game_started:

    st.title(" Brainy")

    st.caption(
        "Think fast. Play smart. Beat the leaderboard."
    )

    st.divider()


    # ==================================================
    # TOP 3
    # ==================================================

    st.subheader(" Top 3 Players")

    scores = get_top_scores(
        game="Brainy",
        limit=3
    )

    if scores:

        medals = ["🥇", "🥈", "🥉"]

        for i, score in enumerate(scores):

            col1, col2 = st.columns([1, 5])

            with col1:

                st.markdown(
                    f"### {medals[i]}"
                )

            with col2:

                st.markdown(
                    f"**{score['player']}**"
                )

                st.caption(
                    f"{score['score']} points"
                )

    else:

        st.info(
            " No scores yet. "
            "Be the first to reach #1!"
        )


    st.divider()


    # ==================================================
    # PLAYER NAME
    # ==================================================

    st.subheader("Ready to play?")

    name = st.text_input(
        "Your name",
        placeholder="Enter your name...",
        value=st.session_state.player_name,
        key="name_input"
    )


    if st.button(
        "Start Game",
        use_container_width=True
    ):

        if name.strip():

            st.session_state.player_name = name.strip()

            start_game()

            st.rerun()

        else:

            st.error(
                "Please enter your name."
            )


# ==================================================
# GAME INTRO
# ==================================================

elif st.session_state.game_intro:

    st.title(" Brainy")

    st.subheader(
        f"Ready, {st.session_state.player_name}? "
    )

    st.write(
        "You will face random challenges."
    )
    st.write(" Solve each challenge as fast as you can, Earn points and climb the leaderboard!")


    st.divider()


    st.subheader(" Challenges")

    for challenge in CHALLENGES.values():

        st.markdown(
            f"**{challenge['name']}** — "
            f"{challenge['description']}"
        )


    st.divider()


    if st.button(
        " I'm Ready!",
        use_container_width=True
    ):

        begin_challenges()

        st.rerun()


# ==================================================
# GAME SCREEN
# ==================================================

else:

    # ==================================================
    # GAME OVER
    # ==================================================

    if st.session_state.game_over:

        st.title(" Brainy Complete!")

        st.divider()


        st.subheader(
            f" {st.session_state.total_score} Points"
        )

        st.write(
            f"Well played, "
            f"**{st.session_state.player_name}**!"
        )


        # ------------------------------------------
        # FINAL TIME
        # ------------------------------------------

        st.metric(
            "⏱ Total Time",
            format_time(
                st.session_state.final_time
            )
        )


        # ------------------------------------------
        # SAVE SCORE
        # ------------------------------------------

        if not st.session_state.score_saved:

            save_score(
                st.session_state.player_name,
                "Brainy",
                st.session_state.total_score
            )

            st.session_state.score_saved = True


        st.success(
            "Your score has been added "
            "to the leaderboard! "
        )


        st.divider()


        if st.button(
            " Back to Home",
            use_container_width=True
        ):

            return_home()

            st.rerun()


    # ==================================================
    # ACTIVE GAME
    # ==================================================

    else:

        # ------------------------------------------
        # GAME INFORMATION
        # ------------------------------------------

        elapsed = get_elapsed_time()


        col1, col2, col3 = st.columns(3)


        with col1:

            st.caption("ROUND")

            st.write(
                f"**{st.session_state.round} "
                f"/ {TOTAL_ROUNDS}**"
            )


        with col2:

            st.caption("TIME")

            st.write(
                f"**⏱ {format_time(elapsed)}**"
            )


        with col3:

            st.caption("SCORE")

            st.write(
                f"** "
                f"{st.session_state.total_score}**"
            )


        # ------------------------------------------
        # PROGRESS
        # ------------------------------------------

        progress = (
            st.session_state.round
            / TOTAL_ROUNDS
        )

        st.progress(progress)


        st.divider()


        # ------------------------------------------
        # CURRENT CHALLENGE
        # ------------------------------------------

        current = (
            st.session_state.current_challenge
        )

        challenge = CHALLENGES[current]

        module = challenge["module"]


        # ------------------------------------------
        # CHALLENGE HEADER
        # ------------------------------------------

        st.subheader(
            challenge["name"]
        )

        st.caption(
            challenge["description"]
        )


        # ------------------------------------------
        # RUN CURRENT CHALLENGE
        # ------------------------------------------

        result = module.render()


        # ------------------------------------------
        # CHALLENGE FINISHED
        # ------------------------------------------

        if result is not None:

            # --------------------------------------
            # ADD SCORE ONLY ONCE
            # --------------------------------------

            score_key = (
                f"score_added_"
                f"{st.session_state.round}"
            )

            if score_key not in st.session_state:

                st.session_state.total_score += result

                st.session_state[score_key] = True


            # --------------------------------------
            # NEXT CHALLENGE
            # --------------------------------------

            if st.session_state.round < TOTAL_ROUNDS:

                if st.button(
                    " Next Challenge",
                    key=f"next_{st.session_state.round}",
                    use_container_width=True
                ):

                    # Reset the challenge that just finished
                    reset_challenge_state(current)

                    # Move to next round
                    st.session_state.round += 1

                    # Choose a different challenge
                    # from the previous one
                    choose_next_challenge()

                    # IMPORTANT:
                    # We DO NOT restart the timer.
                    # The same timer continues.
                    st.rerun()


            # --------------------------------------
            # FINISH GAME
            # --------------------------------------

            else:

                if st.button(
                    " Finish Game",
                    key="finish_game",
                    use_container_width=True
                ):

                    # Save total game time
                    st.session_state.final_time = (
                        get_elapsed_time()
                    )

                    # Stop timer
                    st.session_state.game_start_time = None

                    # End game
                    st.session_state.game_over = True

                    st.rerun()