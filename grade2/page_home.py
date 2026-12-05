"""Dashboard / home page."""

import time

import streamlit as st

from grade2.app_core import (
    fmt_clock,
    fmt_duration,
    footer_note,
    goto,
    html_block,
    section_title,
    stat_strip,
)
from grade2.data import EXAM_SECONDS, MOCK_SIZE, PREP_SIZE, TOPICS
from grade2.mock_state import mock_duration_seconds


def _hero() -> None:
    html_block(
        f"""
        <div class="hero">
            <div class="hero-badge">GRADE 2 &nbsp;&middot;&nbsp; ENGLISH LINGUISTIC QUIZ</div>
            <h1>Final Round <span>Trainer</span></h1>
            <p>Everything you need for the CATSO Final Round: master all {len(TOPICS)} syllabus
            topics, then beat the clock in a full {MOCK_SIZE}-question mock.</p>
            <div class="hero-chips">
                <span class="chip">{MOCK_SIZE} MCQs</span>
                <span class="chip">10–30 min practice</span>
                <span class="chip">4 options</span>
                <span class="chip">Score + speed</span>
            </div>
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
    left, right = st.columns([1, 4])
    with left:
        if st.button("Resume test →", key="home_resume", type="primary", use_container_width=True):
            goto("mock")
    with right:
        st.markdown(
            '<div class="back-caption" style="padding-top:.55rem">Your answers are saved. '
            "Finish before the timer reaches 00:00.</div>",
            unsafe_allow_html=True,
        )


def _dashboard_cards() -> None:
    answered = len(st.session_state.prep_answers)
    left, right = st.columns(2, gap="large")

    with left:
        with st.container(border=True):
            html_block(
                f"""
                <div class="dash-card">
                    <div class="card-eyebrow">OPTION 1</div>
                    <div class="card-icon">📚</div>
                    <h3>Final Round Preparation</h3>
                    <p>Study {PREP_SIZE} final-round style MCQs, organised topic by topic across
                    the full Grade 1-2 syllabus.</p>
                    <ul>
                        <li>{len(TOPICS)} topics, with extra vocabulary practice</li>
                        <li>Instant answer check with clear explanations</li>
                        <li>Topic progress and accuracy tracking</li>
                    </ul>
                    <span class="card-tag">Learn at your own pace</span>
                </div>
                """
            )
            label = "Continue preparing →" if answered else "Start preparing →"
            if st.button(label, key="home_prep", type="primary", use_container_width=True):
                goto("prep")

    with right:
        with st.container(border=True):
            if st.session_state.mock_submitted:
                note = "Your last result is ready to review, with topic-wise feedback."
            elif st.session_state.mock_started:
                note = "A test is already running. Jump back in before the timer ends."
            else:
                note = (
                    "Take a full 30-question exam under the exact Final Round rules: "
                    "10–30 minutes, 4 options, score plus speed."
                )
            html_block(
                f"""
                <div class="dash-card">
                    <div class="card-eyebrow">OPTION 2</div>
                    <div class="card-icon">⏱️</div>
                    <h3>Practice Test &amp; Blueprint</h3>
                    <p>{note}</p>
                    <ul>
                        <li>Fresh 30 MCQs, different from the preparation bank</li>
                        <li>Live countdown with automatic submission</li>
                        <li>Score, time, pace and topic-wise review</li>
                    </ul>
                    <span class="card-tag">Exam simulation</span>
                </div>
                """
            )
            if st.session_state.mock_submitted:
                label = "View my result →"
            elif st.session_state.mock_started:
                label = "Resume the test →"
            else:
                label = "Start the mock test →"
            if st.button(label, key="home_mock", type="primary", use_container_width=True):
                goto("mock")


def _quick_facts() -> None:
    section_title("The Final Round at a glance")
    html_block(
        stat_strip(
            [
                (str(MOCK_SIZE), "MCQs in the test", "#6C5CE7"),
                ("30", "minutes on the clock", "#00B894"),
                ("4", "options per question", "#E17055"),
                ("1 min", "average per question", "#0984E3"),
            ]
        )
    )


def _comparison() -> None:
    section_title(
        "What changed from the Drop Out Round?",
        "The Final Round rewards both accuracy and speed, so practise finishing cleanly and quickly.",
    )
    html_block(
        """
        <table class="compare">
            <tr>
                <th>Feature</th>
                <th>Drop Out Round</th>
                <th>Final Round</th>
            </tr>
            <tr>
                <td>Questions</td>
                <td>20 MCQs</td>
                <td class="final-cell">30 MCQs</td>
            </tr>
            <tr>
                <td>Time</td>
                <td>30 minutes (1.5 min per question)</td>
                <td class="final-cell">30 minutes (1 min per question)</td>
            </tr>
            <tr>
                <td>Options</td>
                <td>3 options</td>
                <td class="final-cell">4 options</td>
            </tr>
            <tr>
                <td>Marking</td>
                <td>5 marks each; -5 for wrong or unattempted</td>
                <td class="final-cell">No negative marking; score + completion time decide rank</td>
            </tr>
            <tr>
                <td>Format</td>
                <td>Handwritten or online</td>
                <td class="final-cell">Online only</td>
            </tr>
            <tr>
                <td>Question style</td>
                <td>Mostly basic recall</td>
                <td class="final-cell">Deeper application and finer grammar/vocabulary distinctions</td>
            </tr>
            <tr>
                <td>Goal</td>
                <td>Reach the 90% qualifying threshold</td>
                <td class="final-cell">Top rank by score, then by speed</td>
            </tr>
        </table>
        """
    )


def _history() -> None:
    history = st.session_state.get("history", [])
    if not history:
        return
    section_title("Your attempts this session")
    best = max(history, key=lambda item: (item["score"], -item["seconds"]))
    best_score = best["score"]
    rows = []
    for item in reversed(history[-6:]):
        best_tag = '<span class="best">BEST</span>' if item["score"] == best_score else ""
        rows.append(
            f"""
            <div class="history-row">
                <span><b>{item["name"]}</b><br><span class="back-caption">{item["when"]}</span></span>
                <span><b>{item["score"]}/{item["total"]}</b> {best_tag}</span>
                <span>{item["pct"]}%</span>
                <span>{fmt_duration(item["seconds"])}</span>
            </div>
            """
        )
    html_block("".join(rows))
    if len(history) > 1:
        html_block(
            f'<div class="back-caption" style="margin-top:.3rem">Attempts are stored for this '
            f"browser session only. Best score: {best_score}/{MOCK_SIZE}.</div>"
        )


def render_home() -> None:
    _hero()
    _resume_banner()
    section_title("Choose your path", "Two ways to get Final Round ready.")
    _dashboard_cards()
    _quick_facts()
    _comparison()
    _history()
    footer_note()
