"""Result report for the Grade 4 Final Round mock test."""

import time

import streamlit as st

from grade4.app_core import (
    esc,
    fmt_duration,
    goto,
    html_block,
    options_html,
    stat_strip,
)
from grade4.data import MOCK_SIZE, TOPIC_BY_KEY
from grade4.mock_state import mock_duration_seconds, reset_mock, score_attempt


def _message(percent: int):
    if percent >= 90:
        return (
            "Outstanding — Final Round ready! 🏆",
            "You have the accuracy of a top finisher. Now protect it with a calm, steady pace.",
        )
    if percent >= 75:
        return (
            "Strong work — you are close! 💪",
            "A little polish on the tricky topics below will turn this into a top score.",
        )
    if percent >= 50:
        return (
            "Good effort — keep building! 🌱",
            "Review the explanations, revisit the weak topics in Preparation mode, then try again.",
        )
    return (
        "Every champion starts somewhere! 🚀",
        "Use Preparation mode topic by topic, then come back. Your next attempt will be stronger.",
    )


def _render_header() -> None:
    back_col, card_col, title_col = st.columns([1, 1, 4])
    with back_col:
        if st.button("← Menu", key="result_back", use_container_width=True):
            goto("menu")
    with card_col:
        if st.button("Grade Card", key="result_card", use_container_width=True):
            goto("card")
    with title_col:
        html_block(
            """
            <div class="page-head">
                <h2>🏁 Your Final Round report</h2>
                <p>Score, speed and topic-wise feedback from your 30-question mock.</p>
            </div>
            """
        )


def render_result() -> None:
    _render_header()
    rows, score = score_attempt()
    total = len(rows)
    percent = round(score / total * 100) if total else 0
    unanswered = sum(1 for row in rows if row["chosen"] is None)
    wrong = total - score - unanswered
    start = st.session_state.mock_start or time.time()
    end = st.session_state.mock_end or time.time()
    elapsed = min(max(0.0, end - start), mock_duration_seconds())
    average = elapsed / total if total else 0
    average_text = f"{average:.1f}s" if average < 10 else f"{average:.0f}s"
    name = esc(st.session_state.mock_name)

    if st.session_state.mock_auto:
        html_block(
            '<div class="warn-banner">⏰ Time is up. Your test was submitted automatically. '
            "Unanswered questions scored 0 — there is no negative marking.</div>"
        )

    title, subtitle = _message(percent)
    ring_color = "#35C99A" if percent >= 80 else "#FFB84D" if percent >= 50 else "#FF7A7A"

    left, right = st.columns([1, 2.3], gap="large")
    with left:
        html_block(
            f"""
            <div class="score-ring" style="background:conic-gradient({ring_color} {percent}%, #ECE7FF 0)">
                <div><b>{score}</b><span>out of {total}</span></div>
            </div>
            <div style="text-align:center;margin-top:.7rem;font-weight:800;color:{ring_color}">
                {percent}% score
            </div>
            """
        )
    with right:
        html_block(
            f"""
            <div style="padding-top:.4rem">
                <div class="mini-label">FINAL ROUND MOCK &middot; {name}</div>
                <h2 style="margin:.2rem 0 .4rem">{esc(title)}</h2>
                <p style="font-size:1rem;line-height:1.6">{esc(subtitle)}</p>
                <div style="display:flex;gap:.5rem;flex-wrap:wrap;margin-top:.8rem">
                    <span class="pill" style="background:#F2EEFF;color:#6C5CE7">{score} correct</span>
                    <span class="pill" style="background:#FFF2E6;color:#C05A00">{wrong} wrong</span>
                    <span class="pill" style="background:#EEF6FF;color:#1E5F99">{unanswered} unanswered</span>
                </div>
            </div>
            """
        )

    html_block(
        stat_strip(
            [
                (f"{score}/{total}", "Final score", ring_color),
                (fmt_duration(elapsed), f"Time used · {st.session_state.mock_duration_minutes}-min limit", "#6C5CE7"),
                (average_text, "Average per question", "#00B894"),
                (str(unanswered), "Left unanswered", "#E17055"),
            ]
        )
    )

    minutes = elapsed / 60
    if percent < 50:
        speed_note = (
            "🎯 <b>Accuracy comes first.</b> In the Final Round, score decides the ranking "
            "before time does. Revisit the weak topics in Preparation mode, then retake the "
            "mock — speed only helps once your answers are correct."
        )
        speed_class = "bad"
    elif percent >= 90 and elapsed <= mock_duration_seconds() * 2 / 3:
        speed_note = (
            "⚡ <b>Champion pace.</b> You were accurate and fast — exactly what the "
            "Final Round ranking rewards."
        )
        speed_class = "good"
    elif elapsed > mock_duration_seconds() * 0.9:
        speed_note = (
            "⏳ <b>Almost out of time.</b> Aim to leave some time to check tricky questions before your selected time runs out."
        )
        speed_class = "bad"
    elif elapsed <= mock_duration_seconds() * 0.75:
        speed_note = (
            "🚀 <b>Fast finish.</b> You kept a strong pace. In a score tie, this speed "
            "would move you up the ranking."
        )
        speed_class = "good"
    else:
        speed_note = (
            "🏃 <b>Steady pace.</b> You used a sensible amount of time. Try one round of "
            "speed practice to gain a tie-break advantage."
        )
        speed_class = "good"

    html_block(
        f"""
        <div class="feedback {speed_class}" style="margin-top:.2rem">
            <div class="head">Speed check</div>
            <p>{speed_note}</p>
        </div>
        """
    )

    best = max((item["score"] for item in st.session_state.history), default=score)
    if len(st.session_state.history) > 1:
        html_block(
            f'<div class="back-caption" style="margin-top:.45rem">Best score this session: '
            f"<b>{best}/{MOCK_SIZE}</b>. Ranking uses score first, then completion time.</div>"
        )

    st.markdown('<div class="section-title">📊 Topic performance</div>', unsafe_allow_html=True)
    topic_stats = {}
    for row in rows:
        key = row["question"]["topic"]
        topic_stats.setdefault(key, {"total": 0, "correct": 0})
        topic_stats[key]["total"] += 1
        if row["correct"]:
            topic_stats[key]["correct"] += 1

    ordered = sorted(
        topic_stats.items(),
        key=lambda item: item[1]["correct"] / item[1]["total"] if item[1]["total"] else 0,
    )
    bars = []
    for key, data in ordered:
        topic = TOPIC_BY_KEY[key]
        pct = data["correct"] / data["total"] * 100 if data["total"] else 0
        color = "#00B894" if pct >= 80 else "#FFB84D" if pct >= 50 else "#FF7A7A"
        bars.append(
            f'<div class="bp-row"><div class="bp-name">{topic["emoji"]} {esc(topic["name"])}</div>'
            f'<div class="bp-bar"><span style="width:{pct:.0f}%;background:{color}"></span></div>'
            f'<b>{data["correct"]}/{data["total"]}</b></div>'
        )
    html_block("".join(bars))
    html_block(
        '<div class="back-caption" style="margin-top:.3rem">Lowest-scoring topics appear '
        "first. Revisit those in Preparation mode.</div>"
    )

    st.markdown('<div class="section-title">🔎 Question review</div>', unsafe_allow_html=True)
    filter_choice = st.radio(
        "Filter questions",
        ["all", "incorrect", "unanswered"],
        format_func=lambda value: {
            "all": f"All questions ({total})",
            "incorrect": f"Incorrect ({wrong})",
            "unanswered": f"Unanswered ({unanswered})",
        }[value],
        horizontal=True,
        key="review_filter",
        label_visibility="collapsed",
    )
    if filter_choice == "incorrect":
        visible = [row for row in rows if row["chosen"] is not None and not row["correct"]]
    elif filter_choice == "unanswered":
        visible = [row for row in rows if row["chosen"] is None]
    else:
        visible = rows

    if not visible:
        st.success("Nothing in this filter — great job!")
    else:
        for row in visible:
            question = row["question"]
            chosen = row["chosen"]
            if row["correct"]:
                icon = "✅"
            elif chosen is None:
                icon = "⏭️"
            else:
                icon = "❌"
            topic = TOPIC_BY_KEY[question["topic"]]
            original = next(
                idx for idx, item in enumerate(rows, start=1) if item is row
            )
            label = f"{icon}  Q{original} · {topic['name']} · {question['question'][:70]}"
            with st.expander(label):
                html_block(
                    f'<div class="qtext" style="font-size:1.1rem">{esc(question["question"])}</div>'
                )
                html_block(options_html(question["options"], question["answer"], chosen))
                if chosen is None:
                    html_block(
                        '<div class="warn-banner" style="margin-top:.4rem">'
                        "You did not answer this question.</div>"
                    )
                elif row["correct"]:
                    html_block(
                        '<div class="info-banner" style="margin-top:.4rem">'
                        "✅ Your answer was correct.</div>"
                    )
                else:
                    html_block(
                        f'<div class="warn-banner" style="margin-top:.4rem">'
                        f"Your answer: <b>{chr(65 + chosen)}. "
                        f"{esc(question['options'][chosen])}</b></div>"
                    )
                html_block(
                    f'<div class="feedback good" style="margin-top:.4rem">'
                    f'<div class="head">Explanation</div>'
                    f'<p>{esc(question["explanation"])}</p></div>'
                )

    st.write("")
    action_left, action_mid, action_menu, action_card = st.columns(4)
    with action_left:
        if st.button(
            "↻ Retake the mock",
            key="result_retake",
            type="primary",
            use_container_width=True,
        ):
            reset_mock()
            st.rerun()
    with action_mid:
        if st.button(
            "📚 Preparation mode",
            key="result_prep",
            use_container_width=True,
        ):
            goto("prep")
    with action_menu:
        if st.button(
            "🎓 Test menu",
            key="result_menu",
            use_container_width=True,
        ):
            goto("menu")
    with action_card:
        if st.button(
            "🏠 Grade Card",
            key="result_home",
            use_container_width=True,
        ):
            goto("card")
