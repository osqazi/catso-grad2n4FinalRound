"""Preparation mode: 140 explained MCQs across 14 topics."""

import streamlit as st

from grade4.app_core import (
    esc,
    goto,
    html_block,
    letter,
    options_html,
    progress_html,
    stat_strip,
    topic_pill,
)
from grade4.data import PREP_QUESTIONS, PREP_SIZE, TOPIC_BY_KEY, TOPIC_KEYS, TOPICS


def _questions_for(topic_key: str):
    if topic_key == "all":
        return PREP_QUESTIONS
    return [q for q in PREP_QUESTIONS if q["topic"] == topic_key]


def _topic_label(key: str) -> str:
    if key == "all":
        return f"All topics  ·  {PREP_SIZE} questions"
    topic = TOPIC_BY_KEY[key]
    count = sum(1 for q in PREP_QUESTIONS if q["topic"] == key)
    return f"{topic['emoji']}  {topic['name']}  ·  {count} questions"


def _on_topic_change() -> None:
    st.session_state.prep_index = 0


def _render_header() -> None:
    back_col, card_col, title_col = st.columns([1, 1, 4])
    with back_col:
        if st.button("← Menu", key="prep_back", use_container_width=True):
            goto("menu")
    with card_col:
        if st.button("Grade Card", key="prep_card", use_container_width=True):
            goto("card")
    with title_col:
        html_block(
            """
            <div class="page-head">
                <h2>📚 Final Round Preparation</h2>
                <p>Work through 140 final-round style questions across 14 topic sets.
                Tap an option to check it instantly and read the explanation.</p>
            </div>
            """
        )


def _render_stats() -> None:
    answers = st.session_state.prep_answers
    answered = len(answers)
    correct = sum(
        1 for q in PREP_QUESTIONS if answers.get(q["id"]) == q["answer"]
    )
    accuracy = round(correct / answered * 100) if answered else 0
    topics_done = 0
    for topic in TOPICS:
        topic_questions = [q for q in PREP_QUESTIONS if q["topic"] == topic["key"]]
        if topic_questions and all(q["id"] in answers for q in topic_questions):
            topics_done += 1

    html_block(
        stat_strip(
            [
                (f"{answered}/{PREP_SIZE}", "Questions answered", "#6C5CE7"),
                (str(correct), "Correct answers", "#00B894"),
                (f"{accuracy}%", "Accuracy", "#E17055"),
                (f"{topics_done}/{len(TOPICS)}", "Topics finished", "#0984E3"),
            ]
        )
    )


def _render_topic_progress() -> None:
    answers = st.session_state.prep_answers
    with st.expander("📊 Topic progress", expanded=False):
        rows = []
        for topic in TOPICS:
            topic_questions = [q for q in PREP_QUESTIONS if q["topic"] == topic["key"]]
            done = sum(1 for q in topic_questions if q["id"] in answers)
            total = len(topic_questions)
            pct = (done / total * 100) if total else 0
            rows.append(
                f'<div class="bp-row"><div class="bp-name">{topic["emoji"]} '
                f'{esc(topic["name"])}</div><div class="bp-bar">'
                f'<span style="width:{pct:.0f}%"></span></div>'
                f"<b>{done}/{total}</b></div>"
            )
        html_block("".join(rows))


def _render_reset(questions) -> None:
    scope = "all 140 questions" if st.session_state.prep_topic == "all" else "this topic"
    with st.popover("↺ Reset progress"):
        st.write(f"Clear your answers for {scope}? This cannot be undone.")
        if st.button("Yes, clear answers", key="prep_reset_confirm", type="primary"):
            for q in questions:
                st.session_state.prep_answers.pop(q["id"], None)
            st.session_state.prep_index = 0
            st.rerun()


def render_prep() -> None:
    _render_header()
    _render_stats()

    topic_key = st.selectbox(
        "Choose a topic",
        ["all", *TOPIC_KEYS],
        format_func=_topic_label,
        key="prep_topic",
        on_change=_on_topic_change,
    )

    questions = _questions_for(topic_key)
    index = min(max(0, st.session_state.prep_index), len(questions) - 1)
    st.session_state.prep_index = index
    question = questions[index]
    answers = st.session_state.prep_answers
    chosen = answers.get(question["id"])
    answered = chosen is not None

    answered_here = sum(1 for q in questions if q["id"] in answers)
    html_block(
        progress_html(
            answered_here / len(questions) * 100,
            left=f"Set progress: {answered_here}/{len(questions)} answered",
            right=f"{answered_here / len(questions) * 100:.0f}%",
        )
    )
    st.write("")

    text_class = "qtext reading" if question["topic"] == "reading" else "qtext"
    html_block(
        f"""
        <div class="qcard">
            <div class="qmeta">
                {topic_pill(question["topic"])}
                <span class="qnum">Question {index + 1} of {len(questions)}</span>
            </div>
            <div class="{text_class}">{esc(question["question"])}</div>
        </div>
        """
    )

    if not answered:
        for option_index, option in enumerate(question["options"]):
            label = f"{letter(option_index)}.   {option}"
            if st.button(
                label,
                key=f"prep_opt_{question['id']}_{option_index}",
                use_container_width=True,
            ):
                st.session_state.prep_answers[question["id"]] = option_index
                st.rerun()
        html_block(
            '<div class="back-caption" style="margin-top:.35rem">Choose one option to reveal '
            "the answer and explanation.</div>"
        )
    else:
        html_block(
            options_html(question["options"], question["answer"], chosen)
        )
        if chosen == question["answer"]:
            html_block(
                f"""
                <div class="feedback good">
                    <div class="head">Correct! 🎉</div>
                    <p>{esc(question["explanation"])}</p>
                </div>
                """
            )
        else:
            correct_option = question["options"][question["answer"]]
            html_block(
                f"""
                <div class="feedback bad">
                    <div class="head">Not quite.</div>
                    <p>The correct answer is <b>{letter(question["answer"])}.
                    {esc(correct_option)}</b>.</p>
                    <p>{esc(question["explanation"])}</p>
                </div>
                """
            )
        retry_col, retry_hint = st.columns([1, 3])
        with retry_col:
            if st.button(
                "↺ Try this question again",
                key=f"prep_retry_{question['id']}",
                use_container_width=True,
            ):
                st.session_state.prep_answers.pop(question["id"], None)
                st.rerun()
        with retry_hint:
            html_block(
                '<div class="back-caption" style="padding-top:.55rem">'
                "Clearing your answer lets you attempt the question again.</div>"
            )

    set_correct = sum(1 for q in questions if answers.get(q["id"]) == q["answer"])
    if answered_here == len(questions):
        set_accuracy = round(set_correct / len(questions) * 100)
        html_block(
            f"""
            <div class="feedback good" style="margin-top:.4rem">
                <div class="head">Set complete! 🏁</div>
                <p>You answered all {len(questions)} questions in this set with
                <b>{set_correct}/{len(questions)} correct ({set_accuracy}%)</b>.
                Review any tricky ones, then try the timed mock test.</p>
            </div>
            """
        )

    nav_prev, nav_next, nav_hint = st.columns([1, 1, 3])
    with nav_prev:
        if st.button(
            "← Previous",
            key="prep_prev",
            use_container_width=True,
            disabled=index == 0,
        ):
            st.session_state.prep_index = index - 1
            st.rerun()
    with nav_next:
        if st.button(
            "Next →",
            key="prep_next",
            use_container_width=True,
            type="primary" if answered else "secondary",
            disabled=index >= len(questions) - 1,
        ):
            st.session_state.prep_index = index + 1
            st.rerun()
    with nav_hint:
        html_block(
            f'<div class="back-caption" style="padding-top:.55rem">'
            f"{set_correct}/{len(questions)} correct in this set · "
            "Use the topic menu above to switch sets.</div>"
        )

    st.write("")
    action_col, menu_col, reset_col = st.columns([1.2, 1, 1])
    with action_col:
        if st.button("🏁 Go to the timed mock", key="prep_to_mock", use_container_width=True):
            goto("mock")
    with menu_col:
        if st.button("🏠 Back to menu", key="prep_to_menu", use_container_width=True):
            goto("menu")
    with reset_col:
        _render_reset(questions)

    _render_topic_progress()
