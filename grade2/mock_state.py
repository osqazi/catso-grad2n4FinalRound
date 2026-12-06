"""Mock-test state management: start, score, submit and reset."""

import random
import time

import streamlit as st

from grade2.app_core import now_label
from grade2.data import MOCK_QUESTIONS, MOCK_SIZE, MOCK_BLUEPRINT, OFFICIAL_QUOTA

def mock_duration_seconds() -> int:
    minutes = int(st.session_state.get("mock_duration_minutes", 30))
    return minutes * 60


def reset_mock() -> None:
    st.session_state.mock_started = False
    st.session_state.mock_submitted = False
    st.session_state.mock_answers = {}
    st.session_state.mock_index = 0
    st.session_state.mock_start = None
    st.session_state.mock_end = None
    st.session_state.mock_auto = False
    st.session_state.mock_confirm = False
    st.session_state.mock_questions = []
    st.session_state.mock_recorded = False


def start_mock(duration_minutes: int | None = None) -> None:
    if duration_minutes is None:
        duration_minutes = int(st.session_state.get("mock_duration_choice", 30))
    if duration_minutes not in (10, 15, 20, 25, 30):
        raise ValueError("Choose a duration from 10, 15, 20, 25 or 30 minutes.")
    st.session_state.mock_duration_minutes = duration_minutes
    name = str(st.session_state.get("mock_name_input", "") or "").strip()
    st.session_state.mock_name = name or "Champion"
    previous_ids = set(st.session_state.get("mock_previous_question_ids", []))
    selected = []
    for topic, topic_count in MOCK_BLUEPRINT.items():
        source_counts = (("official", OFFICIAL_QUOTA[topic]), ("new", topic_count - OFFICIAL_QUOTA[topic]))
        for source, quota in source_counts:
            if not quota:
                continue
            candidates = [q for q in MOCK_QUESTIONS
                          if q["topic"] == topic and q["source"] == source and q["id"] not in previous_ids]
            if len(candidates) < quota:
                raise RuntimeError(f"Not enough {source} Grade-specific questions for {topic}.")
            selected.extend(random.sample(candidates, quota))
    random.shuffle(selected)
    if len(selected) != MOCK_SIZE or sum(q["source"] == "official" for q in selected) != 12:
        raise RuntimeError("Mock bank must provide 30 questions: 12 official and 18 new.")
    st.session_state.mock_questions = selected
    st.session_state.mock_previous_question_ids = [q["id"] for q in selected]
    st.session_state.mock_started = True
    st.session_state.mock_submitted = False
    st.session_state.mock_answers = {}
    st.session_state.mock_index = 0
    st.session_state.mock_start = time.time()
    st.session_state.mock_end = None
    st.session_state.mock_auto = False
    st.session_state.mock_confirm = False
    st.session_state.mock_recorded = False


def score_attempt():
    questions = st.session_state.mock_questions
    answers = st.session_state.mock_answers
    rows = []
    for question in questions:
        chosen = answers.get(question["id"])
        rows.append(
            {
                "question": question,
                "chosen": chosen,
                "correct": chosen == question["answer"],
            }
        )
    score = sum(1 for row in rows if row["correct"])
    return rows, score


def submit_mock(auto: bool = False) -> None:
    if st.session_state.mock_submitted:
        return
    rows, score = score_attempt()
    start = st.session_state.mock_start or time.time()
    if auto:
        # The attempt ends at the selected duration, even if the page is reopened later.
        end = start + mock_duration_seconds()
    else:
        end = time.time()
    elapsed = min(max(0.0, end - start), mock_duration_seconds())
    st.session_state.mock_end = end
    st.session_state.mock_submitted = True
    st.session_state.mock_auto = auto
    st.session_state.mock_confirm = False

    if not st.session_state.mock_recorded:
        total = len(rows)
        st.session_state.history.append(
            {
                "name": st.session_state.mock_name,
                "score": score,
                "total": total,
                "pct": round(score / total * 100) if total else 0,
                "seconds": elapsed,
                "when": now_label(),
                "auto": auto,
            }
        )
        st.session_state.mock_recorded = True


def auto_submit_if_expired() -> bool:
    """Submit a running attempt once its selected duration has elapsed."""
    started = st.session_state.get("mock_started")
    submitted = st.session_state.get("mock_submitted")
    start = st.session_state.get("mock_start")
    if started and not submitted and start and time.time() - start >= mock_duration_seconds():
        submit_mock(auto=True)
        return True
    return False
