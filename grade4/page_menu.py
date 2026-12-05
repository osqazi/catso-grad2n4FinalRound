"""Two-option mode menu for the Grade 4 trainer."""

import streamlit as st

from grade4.app_core import (
    esc,
    fmt_duration,
    goto,
    html_block,
    section_title,
    stat_strip,
)
from grade4.data import MOCK_SIZE, PREP_QUESTIONS, PREP_SIZE, TOPICS


def _header() -> None:
    back_col, title_col = st.columns([1, 5])
    with back_col:
        if st.button("← Grade Card", key="menu_back", use_container_width=True):
            goto("card")
    with title_col:
        html_block(
            """
            <div class="page-head">
                <h2>🎓 Grade 4 Menu</h2>
                <p>Choose your path. Both modes use the full Grade 3-4 syllabus, with
                4 options per question and no negative marking.</p>
            </div>
            """
        )


def _cards() -> None:
    answers = st.session_state.prep_answers
    answered = len(answers)
    correct = sum(1 for q in PREP_QUESTIONS if answers.get(q["id"]) == q["answer"])
    accuracy = round(correct / answered * 100) if answered else 0
    best = (
        max(st.session_state.history, key=lambda item: (item["score"], -item["seconds"]))
        if st.session_state.history
        else None
    )

    left, right = st.columns(2, gap="large")

    with left:
        with st.container(border=True):
            html_block(
                f"""
                <div class="menu-card">
                    <span class="option-tag">OPTION 1</span>
                    <div class="card-icon">📚</div>
                    <h3>Final Round Preparation</h3>
                    <p>Study 150 final-round style MCQs, organised into 14 topic sets across
                    the whole Grade 3-4 syllabus.</p>
                    <ul>
                        <li>{len(TOPICS)} topics &middot; {PREP_SIZE // len(TOPICS)} questions each</li>
                        <li>Instant answer check with clear explanations</li>
                        <li>Topic progress and accuracy tracking</li>
                    </ul>
                    <div class="menu-note">You have answered <b>{answered}/{PREP_SIZE}</b>
                    questions with <b>{accuracy}%</b> accuracy so far.</div>
                </div>
                """
            )
            label = "Continue preparing →" if answered else "Start preparing →"
            if st.button(label, key="menu_prep", type="primary", use_container_width=True):
                goto("prep")

    with right:
        with st.container(border=True):
            if st.session_state.mock_submitted:
                note = "Your last result is ready, with score, speed and topic-wise feedback."
            elif st.session_state.mock_started:
                note = "A test is already running. Jump back in before the timer ends."
            else:
                note = (
                    "Take a full 30-question exam under Final Round conditions: "
                    "10–30 minutes, 4 options, score plus speed."
                )
            best_line = (
                f"Your best so far: <b>{best['score']}/{best['total']}</b> in "
                f"{fmt_duration(best['seconds'])}."
                if best
                else "No mock attempt yet. Your first score sets the target."
            )
            html_block(
                f"""
                <div class="menu-card">
                    <span class="option-tag">OPTION 2</span>
                    <div class="card-icon">⏱️</div>
                    <h3>Practice Test &amp; Blueprint</h3>
                    <p>{note}</p>
                    <ul>
                        <li>Fresh 30 MCQs, different from the preparation bank</li>
                        <li>Live countdown with automatic submission</li>
                        <li>Score, time, pace and topic-wise review</li>
                    </ul>
                    <div class="menu-note">{best_line}</div>
                </div>
                """
            )
            if st.session_state.mock_submitted:
                label = "View my result →"
            elif st.session_state.mock_started:
                label = "Resume the test →"
            else:
                label = "Start the mock test →"
            if st.button(label, key="menu_mock", type="primary", use_container_width=True):
                goto("mock")


def _quick_facts() -> None:
    section_title("The Final Round at a glance")
    html_block(
        stat_strip(
            [
                (str(MOCK_SIZE), "MCQs in the mock", "#6C5CE7"),
                ("30", "minutes on the clock", "#00B894"),
                ("4", "options per question", "#E17055"),
                (str(len(TOPICS)), "topics covered", "#0984E3"),
            ]
        )
    )


def _comparison() -> None:
    section_title(
        "What changes from the Drop Out Round?",
        "The Final Round rewards both accuracy and speed, with deeper questions and tighter pacing.",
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
                <td class="final-cell">Deeper application, reading and finer grammar distinctions</td>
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
    section_title("Your mock attempts this session")
    best = max(history, key=lambda item: (item["score"], -item["seconds"]))
    rows = []
    for item in reversed(history[-8:]):
        best_tag = '<span class="best">BEST</span>' if item is best else ""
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
        '<div class="back-caption" style="margin-top:.3rem">Score decides the ranking first; '
        "a faster time wins a tie. History is stored for this browser session only.</div>"
    )


def render_menu() -> None:
    _header()
    section_title("Choose your path", "Two ways to get Final Round ready.")
    _cards()
    _quick_facts()
    _comparison()
    _history()
