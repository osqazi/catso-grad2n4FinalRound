"""Grade Card landing page for the Grade 4 trainer."""

import time

import streamlit as st

from grade4.app_core import (
    esc,
    fmt_clock,
    fmt_duration,
    goto,
    html_block,
    section_title,
    stat_strip,
)
from grade4.data import MOCK_SIZE, PREP_QUESTIONS, PREP_SIZE
from grade4.mock_state import mock_duration_seconds


def _best_attempt():
    history = st.session_state.get("history", [])
    if not history:
        return None
    return max(history, key=lambda item: (item["score"], -item["seconds"]))


def _grade_card() -> None:
    html_block(
        """
        <div class="grade-card">
            <div class="grade-copy">
                <div class="hero-badge">CATSO ENGLISH LINGUISTIC QUIZ &middot; FINAL ROUND</div>
                <div class="grade-title">Grade <span>4</span></div>
                <p>Your Grade 4 training ground for the English Linguistic Quiz Final Round.
                Master all 14 topic areas, then take on the full 30-question timed test.</p>
                <div class="hero-chips">
                    <span class="chip">14 topics</span>
                    <span class="chip">150 prep questions</span>
                    <span class="chip">30-question mock</span>
                    <span class="chip">Score + speed</span>
                </div>
            </div>
            <div class="grade-emblem"><div><b>4</b><span>GRADE</span></div></div>
        </div>
        """
    )


def _resume_banner() -> None:
    if not st.session_state.mock_started or st.session_state.mock_submitted:
        return
    start = st.session_state.mock_start or time.time()
    remaining = max(0, mock_duration_seconds() - int(time.time() - start))
    html_block(
        f"""
        <div class="warn-banner">⏳ Your Final Round mock is still running.
        Time left: <b>{fmt_clock(remaining)}</b>. The clock keeps going even on this page.</div>
        """
    )
    left, mid, right = st.columns([1, 1, 3])
    with left:
        if st.button("Resume test →", key="card_resume", type="primary", use_container_width=True):
            goto("mock")
    with mid:
        if st.button("Test menu", key="card_resume_menu", use_container_width=True):
            goto("menu")
    with right:
        st.markdown(
            '<div class="back-caption" style="padding-top:.55rem">Your answers are saved. '
            "Finish before the timer reaches 00:00.</div>",
            unsafe_allow_html=True,
        )


def _stats() -> None:
    answers = st.session_state.prep_answers
    answered = len(answers)
    correct = sum(1 for q in PREP_QUESTIONS if answers.get(q["id"]) == q["answer"])
    accuracy = round(correct / answered * 100) if answered else 0
    best = _best_attempt()
    best_text = f"{best['score']}/{best['total']}" if best else "—"
    html_block(
        stat_strip(
            [
                (f"{answered}/{PREP_SIZE}", "Preparation answered", "#6C5CE7"),
                (f"{accuracy}%", "Prep accuracy", "#00B894"),
                (best_text, "Best mock score", "#E17055"),
                (str(len(st.session_state.history)), "Mock attempts", "#0984E3"),
            ]
        )
    )


def _steps() -> None:
    section_title("How your Grade 4 dashboard works")
    html_block(
        """
        <div class="step-row">
            <div class="step-box"><b>1 · Open the menu</b>
            <span>Choose between topic-wise preparation and the full timed practice test.</span></div>
            <div class="step-box"><b>2 · Train by topic</b>
            <span>Answer 150 explained questions across all 14 syllabus areas.</span></div>
            <div class="step-box"><b>3 · Beat the clock</b>
            <span>Take the 30-question mock, then review your score, time and weak topics.</span></div>
        </div>
        """
    )


def _history() -> None:
    history = st.session_state.get("history", [])
    if not history:
        return
    section_title("Recent mock attempts")
    best = _best_attempt()
    best_score = best["score"] if best else 0
    rows = []
    for item in reversed(history[-4:]):
        best_tag = '<span class="best">BEST</span>' if item["score"] == best_score else ""
        rows.append(
            f"""
            <div class="history-row">
                <span><b>{esc(item["name"])}</b><br>
                <span class="back-caption">{esc(item["when"])}</span></span>
                <span><b>{item["score"]}/{item["total"]}</b> {best_tag}</span>
                <span>{item["pct"]}%</span>
                <span>{fmt_duration(item["seconds"])}</span>
            </div>
            """
        )
    html_block("".join(rows))
    html_block(
        f'<div class="back-caption" style="margin-top:.3rem">Attempts are stored for this '
        f"browser session only. Best score: {best_score}/{MOCK_SIZE}. "
        "The full list is on the test menu.</div>"
    )


def render_card() -> None:
    _grade_card()
    _resume_banner()
    _stats()
    st.write("")
    if st.button(
        "Open the Grade 4 menu  →",
        key="card_menu",
        type="primary",
        use_container_width=True,
    ):
        goto("menu")
    html_block(
        '<div class="back-caption" style="text-align:center;margin-top:.45rem">'
        "Next: choose Final Round Preparation or the Practice Test &amp; Blueprint.</div>"
    )
    _steps()
    _history()
