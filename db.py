

import json
import os
from datetime import datetime

import streamlit as st

LOCAL_DB_FILE = "local_leaderboard.json"


def _using_firebase() -> bool:
    return "firebase" in st.secrets


def _get_firestore_client():

    import firebase_admin
    from firebase_admin import credentials, firestore

    if not firebase_admin._apps:
        # st.secrets["firebase"] لازم يكون فيه نفس محتوى ملف الـ service account JSON
        cred_dict = dict(st.secrets["firebase"])
        cred = credentials.Certificate(cred_dict)
        firebase_admin.initialize_app(cred)

    return firestore.client()


def _load_local_db() -> list:
    if not os.path.exists(LOCAL_DB_FILE):
        return []
    with open(LOCAL_DB_FILE, "r", encoding="utf-8") as f:
        return json.load(f)


def _save_local_db(data: list) -> None:
    with open(LOCAL_DB_FILE, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=2)


def save_score(player: str, game: str, score: int) -> None:
    entry = {
        "player": player.strip() or "لاعب مجهول",
        "game": game,
        "score": score,
        "date": datetime.now().strftime("%Y-%m-%d %H:%M"),
    }

    if _using_firebase():
        db = _get_firestore_client()
        db.collection("leaderboard").add(entry)
    else:
        data = _load_local_db()
        data.append(entry)
        _save_local_db(data)


def get_top_scores(game: str | None = None, limit: int = 10) -> list:
 
    if _using_firebase():
        from firebase_admin import firestore

        db = _get_firestore_client()
        query = db.collection("leaderboard")
        if game:
            query = query.where("game", "==", game)
        query = query.order_by("score", direction=firestore.Query.DESCENDING).limit(limit)
        return [doc.to_dict() for doc in query.stream()]

    data = _load_local_db()
    if game:
        data = [d for d in data if d["game"] == game]
    return sorted(data, key=lambda d: d["score"], reverse=True)[:limit]

def get_player_rank(player: str, score: int) -> int:

    if _using_firebase():

        db = _get_firestore_client()

        query = (
            db.collection("leaderboard")
            .where("score", ">", score)
        )

        higher_scores = list(
            query.stream()
        )

        return len(higher_scores) + 1

    data = _load_local_db()

    higher_scores = [
        entry
        for entry in data
        if entry["score"] > score
    ]

    return len(higher_scores) + 1