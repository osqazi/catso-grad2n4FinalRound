"""Practice test: blueprint intro, timed exam, and routing to results."""

import time

import streamlit as st

from grade2.app_core import (
    esc,
    fmt_clock,
    fmt_duration,
    goto,
    html_block,
    letter,
    progress_html,
    stat_strip,
    topic_pill,
)
from grade2.data import (
    DURATION_OPTIONS,
    MOCK_COUNTS,
    MOCK_SIZE,
    TOPICS,
)
from grade2.mock_state import mock_duration_seconds, start_mock, submit_mock
from grade2.mock_result import render_result



PICTURE_ILLUSTRATIONS = {
    "cat_under_chair": """
        <div style="max-width:440px;margin:12px auto;padding:8px;border:1px solid #dce6f2;border-radius:16px;background:#f7fbff">
          <svg viewBox="0 0 420 210" role="img" aria-label="A cat, chair, and floor" style="display:block;width:100%;height:auto">
            <rect x="0" y="0" width="420" height="210" rx="14" fill="#eef7ff"/>
            <rect x="72" y="178" width="276" height="5" rx="2" fill="#c7d9e8"/>
            <rect x="132" y="32" width="18" height="62" rx="6" fill="#b87947"/>
            <rect x="137" y="94" width="164" height="17" rx="7" fill="#d89b63"/>
            <rect x="151" y="111" width="13" height="67" rx="5" fill="#a8663d"/>
            <rect x="273" y="111" width="13" height="67" rx="5" fill="#a8663d"/>
            <ellipse cx="218" cy="157" rx="39" ry="19" fill="#f0a94f"/>
            <circle cx="218" cy="137" r="19" fill="#ffc66e"/>
            <path d="M203 124 L207 115 L216 123 M221 123 L232 115 L234 126" fill="#ffc66e" stroke="#d88738" stroke-width="3" stroke-linejoin="round"/>
            <circle cx="212" cy="137" r="2.5" fill="#333"/>
            <circle cx="224" cy="137" r="2.5" fill="#333"/>
            <path d="M215 145 Q218 148 221 145 M180 154 Q163 145 160 159 M256 157 Q273 145 282 157" fill="none" stroke="#d88738" stroke-width="4" stroke-linecap="round"/>
          </svg>
        </div>
    """,
    "fish_in_water": """
        <div style="max-width:440px;margin:12px auto;padding:8px;border:1px solid #dce6f2;border-radius:16px;background:#f7fbff">
          <svg viewBox="0 0 420 210" role="img" aria-label="A fish swimming in a bowl of water" style="display:block;width:100%;height:auto">
            <rect x="0" y="0" width="420" height="210" rx="14" fill="#eef7ff"/>
            <path d="M112 48 Q210 30 308 48 L292 165 Q210 188 128 165 Z" fill="#e8fbff" stroke="#5ba8c8" stroke-width="7"/>
            <path d="M124 98 Q160 88 194 98 T264 98 T300 98 L292 163 Q210 184 128 163 Z" fill="#7ed6e7" opacity=".72"/>
            <path d="M184 126 Q220 97 256 126 Q220 155 184 126 Z" fill="#ffad55" stroke="#e67f36" stroke-width="4"/>
            <path d="M185 126 L160 107 L160 145 Z" fill="#ff8e47" stroke="#e67f36" stroke-width="4" stroke-linejoin="round"/>
            <circle cx="242" cy="121" r="4" fill="#26384a"/>
            <circle cx="178" cy="77" r="7" fill="#ffffff" stroke="#75c7d8" stroke-width="3"/>
            <circle cx="273" cy="69" r="5" fill="#ffffff" stroke="#75c7d8" stroke-width="3"/>
            <path d="M141 68 Q210 57 279 68" fill="none" stroke="#5ba8c8" stroke-width="5" stroke-linecap="round"/>
          </svg>
        </div>
    """,
}

def _illustration_html(key: str) -> str:
    return PICTURE_ILLUSTRATIONS.get(key, "")


def _render_header() -> None:
    back_col, title_col = st.columns([1, 5])
    with back_col:
        if st.button("← Dashboard", key="mock_intro_back", use_container_width=True):
            goto("home")
    with title_col:
        html_block(
            """
            <div class="page-head">
                <h2>⏱️ Practice Test &amp; Blueprint</h2>
                <p>A full Final Round simulation: 30 MCQs, 10–30 minutes (your choice), 4 options and no
                negative marking. Your score and completion time are ranked.</p>
            </div>
            """
        )


def _render_blueprint() -> None:
    rows = []
    max_count = max(MOCK_COUNTS.values()) or 1
    for topic in TOPICS:
        count = MOCK_COUNTS.get(topic["key"], 0)
        width = count / max_count * 100
        rows.append(
            f'<div class="bp-row"><div class="bp-name">{topic["emoji"]} '
            f'{esc(topic["name"])}</div><div class="bp-bar">'
            f'<span style="width:{width:.0f}%"></span></div><b>{count}</b></div>'
        )
    html_block("".join(rows))


def _render_intro() -> None:
    _render_header()
    html_block(
        stat_strip(
            [
                (str(MOCK_SIZE), "MCQs", "#6C5CE7"),
                ("10–30", "minutes · choose before starting", "#00B894"),
                ("4", "options each", "#E17055"),
                ("0", "marks deducted", "#0984E3"),
            ]
        )
    )

    best = None
    if st.session_state.history:
        best = max(st.session_state.history, key=lambda item: (item["score"], -item["seconds"]))
        html_block(
            f'<div class="info-banner">🏅 Best attempt this session: '
            f'<b>{best["score"]}/{best["total"]}</b> in {fmt_duration(best["seconds"])}. '
            "Can you beat it with a faster time?</div>"
        )

    left, right = st.columns([1.1, 1], gap="large")
    with left:
        with st.container(border=True):
            st.markdown("### 🗺️ Exam blueprint")
            st.caption("Each topic's share of the 30 questions.")
            _render_blueprint()
            html_block(
                '<div class="back-caption" style="margin-top:.6rem">'
                "The mock also includes finer sound distinctions, articles by sound, "
                "irregular plurals and sentence-level grammar.</div>"
            )

    with right:
        with st.container(border=True):
            st.markdown("### ⚡ How ranking works")
            html_block(
                """
                <ul class="rule-list">
                    <li><b>Score first:</b> every correct answer earns 1 mark.</li>
                    <li><b>Time breaks ties:</b> if scores are equal, the faster finisher ranks higher.</li>
                    <li><b>No negative marking:</b> an educated guess never costs you marks.</li>
                    <li><b>Auto-submit:</b> the test submits itself when the clock reaches 00:00.</li>
                    <li><b>Target pace:</b> adjusts to the time you choose.</li>
                </ul>
                """
            )
            st.markdown("### 📋 Before you start")
            html_block(
                """
                <ul class="rule-list">
                    <li>Click the option button (like a radio button) to select your answer.</li>
                    <li>Read the whole sentence, and watch for words like <b>NOT</b>.</li>
                    <li>Read all four options before choosing.</li>
                    <li>Use Previous / Next or the question map to move around.</li>
                    <li>You can change an answer any time before submitting.</li>
                    <li>Keep an eye on the timer; it keeps running if you visit another page.</li>
                </ul>
                """
            )

    st.write("")
    with st.container(border=True):
        st.markdown("### Ready for the Final Round?")
        st.text_input(
            "Your name (shown on the result card)",
            key="mock_name_input",
            placeholder="e.g. Ayesha",
        )
        if not st.session_state.mock_duration_pending:
            if st.button(
                "Start the mock test →",
                key="mock_start_btn",
                type="primary",
                use_container_width=True,
            ):
                st.session_state.mock_duration_pending = True
                st.rerun()
        else:
            st.selectbox(
                "Choose your practice time (30 questions)",
                options=DURATION_OPTIONS,
                format_func=lambda minutes: f"{minutes} minutes",
                key="mock_duration_choice",
            )
            if st.button(
                "Start timed test →",
                key="mock_start_timed_btn",
                type="primary",
                use_container_width=True,
            ):
                start_mock(int(st.session_state.mock_duration_choice))
                st.session_state.mock_duration_pending = False
                st.rerun()
            st.caption("Your selected countdown starts when you press Start timed test.")


@st.fragment(run_every=1.0)
def _live_timer() -> None:
    if (
        not st.session_state.mock_started
        or st.session_state.mock_submitted
        or not st.session_state.mock_start
    ):
        return
    remaining = mock_duration_seconds() - int(time.time() - st.session_state.mock_start)
    if remaining <= 0:
        submit_mock(auto=True)
        st.rerun(scope="app")
        return
    timer_class = ""
    if remaining <= 300:
        timer_class = "danger"
    elif remaining <= 600:
        timer_class = "warn"
    html_block(
        f"""
        <div class="timer-box">
            <div>
                <div class="timer-label">TIME LEFT</div>
                <div class="timer-time {timer_class}">{fmt_clock(remaining)}</div>
            </div>
            <div class="timer-side">Question {st.session_state.mock_index + 1} of {MOCK_SIZE}<br>
            Target pace: {st.session_state.mock_duration_minutes * 60 / MOCK_SIZE:.0f}s / question</div>
        </div>
        """
    )


def _render_palette() -> None:
    st.markdown('<div class="palette-title">Question map</div>', unsafe_allow_html=True)
    st.markdown(
        '<div class="palette-legend">● answered &nbsp;&nbsp; ▶ current</div>',
        unsafe_allow_html=True,
    )
    answers = st.session_state.mock_answers
    current = st.session_state.mock_index
    for row_start in range(0, MOCK_SIZE, 3):
        cols = st.columns(3)
        for offset in range(3):
            number = row_start + offset
            if number >= MOCK_SIZE:
                continue
            question = st.session_state.mock_questions[number]
            answered = question["id"] in answers
            if number == current:
                label = f"▶{number + 1}"
                button_type = "primary"
            elif answered:
                label = f"●{number + 1}"
                button_type = "secondary"
            else:
                label = str(number + 1)
                button_type = "secondary"
            with cols[offset]:
                if st.button(
                    label,
                    key=f"mock_pal_{number}",
                    use_container_width=True,
                    type=button_type,
                ):
                    st.session_state.mock_index = number
                    st.rerun()


def _render_exam() -> None:
    start = st.session_state.mock_start or time.time()
    remaining = mock_duration_seconds() - int(time.time() - start)
    if remaining <= 0 and not st.session_state.mock_submitted:
        submit_mock(auto=True)
        st.rerun()

    top_left, top_right = st.columns([4, 1])
    with top_left:
        _live_timer()
    with top_right:
        if st.button("← Dashboard", key="mock_exam_back", use_container_width=True):
            goto("home")
        st.markdown(
            '<div class="back-caption" style="text-align:center">timer keeps running</div>',
            unsafe_allow_html=True,
        )

    answers = st.session_state.mock_answers
    unanswered = MOCK_SIZE - len(answers)
    index = min(max(0, st.session_state.mock_index), MOCK_SIZE - 1)
    st.session_state.mock_index = index
    question = st.session_state.mock_questions[index]
    chosen = answers.get(question["id"])

    elapsed = time.time() - start
    seconds_per_question = mock_duration_seconds() / MOCK_SIZE
    expected = min(MOCK_SIZE, int(elapsed // seconds_per_question) + 1)
    if index + 1 < expected:
        pace = "Behind pace"
        pace_color = "#D63031"
    elif index + 1 > expected:
        pace = "Ahead of pace"
        pace_color = "#00B894"
    else:
        pace = "On pace"
        pace_color = "#6C5CE7"

    html_block(
        stat_strip(
            [
                (f"{len(answers)}/{MOCK_SIZE}", "Answered", "#6C5CE7"),
                (str(unanswered), "Unanswered", "#E17055"),
                (pace, "Your pace", pace_color),
            ]
        )
    )
    html_block(
        progress_html(
            len(answers) / MOCK_SIZE * 100,
            left=f"Answered {len(answers)} of {MOCK_SIZE}",
            right=f"{len(answers) / MOCK_SIZE * 100:.0f}%",
        )
    )
    st.write("")

    main_col, side_col = st.columns([2.15, 1], gap="large")
    with main_col:
        html_block(
            f"""
            <div class="qcard">
                <div class="qmeta">
                    {topic_pill(question["topic"])}
                    <span class="qnum">Question {index + 1} of {MOCK_SIZE}</span>
                </div>
                <div class="qtext">{esc(question["question"])}</div>
            </div>
            """
        )
        illustration = _illustration_html(question.get("illustration"))
        if illustration:
            html_block(illustration)

        for option_index, option in enumerate(question["options"]):
            selected = chosen == option_index
            prefix = "●  " if selected else ""
            if st.button(
                f"{prefix}{letter(option_index)}.   {option}",
                key=f"mock_opt_{question['id']}_{option_index}",
                use_container_width=True,
                type="primary" if selected else "secondary",
            ):
                st.session_state.mock_answers[question["id"]] = option_index
                st.rerun()

        clear_col, gap_col = st.columns([1, 2])
        with clear_col:
            if chosen is not None and st.button(
                "Clear answer", key="mock_clear", use_container_width=True
            ):
                st.session_state.mock_answers.pop(question["id"], None)
                st.rerun()

        st.write("")
        nav_prev, nav_next, nav_hint = st.columns([1, 1, 3])
        with nav_prev:
            if st.button(
                "← Previous",
                key="mock_prev",
                use_container_width=True,
                disabled=index == 0,
            ):
                st.session_state.mock_index = index - 1
                st.rerun()
        with nav_next:
            if st.button(
                "Next →",
                key="mock_next",
                use_container_width=True,
                type="primary",
                disabled=index >= MOCK_SIZE - 1,
            ):
                st.session_state.mock_index = index + 1
                st.rerun()
        with nav_hint:
            html_block(
                f'<div class="back-caption" style="padding-top:.55rem">'
                "Tap another option to change your answer.</div>"
            )

    with side_col:
        with st.container(border=True):
            _render_palette()
            st.write("")
            html_block(
                f'<div class="info-banner" style="margin:0">'
                f"<b>{unanswered}</b> question(s) still unanswered.</div>"
            )

    st.write("")
    with st.container(border=True):
        if st.session_state.mock_confirm:
            if unanswered == 0:
                st.success("All 30 questions answered. Submit your test now?")
            else:
                st.warning(
                    f"You still have {unanswered} unanswered question(s). "
                    "Unanswered questions score 0, with no negative marking."
                )
            yes_col, no_col = st.columns(2)
            with yes_col:
                if st.button(
                    "✅ Yes, submit now",
                    key="mock_submit_yes",
                    type="primary",
                    use_container_width=True,
                ):
                    submit_mock(auto=False)
                    st.rerun()
            with no_col:
                if st.button(
                    "← Keep working",
                    key="mock_submit_no",
                    use_container_width=True,
                ):
                    st.session_state.mock_confirm = False
                    st.rerun()
        else:
            info_col, button_col = st.columns([3, 1])
            with info_col:
                if unanswered == 0:
                    text = "All 30 questions answered. Ready to see your result?"
                else:
                    text = (
                        f"Answered {len(answers)}/{MOCK_SIZE}. You can submit early, "
                        "but check the unanswered ones first."
                    )
                html_block(f'<div style="padding-top:.55rem;font-weight:700">{text}</div>')
            with button_col:
                if st.button(
                    "Submit test",
                    key="mock_submit",
                    type="primary",
                    use_container_width=True,
                ):
                    st.session_state.mock_confirm = True
                    st.rerun()


def render_mock() -> None:
    if not st.session_state.mock_started:
        _render_intro()
    elif not st.session_state.mock_submitted:
        _render_exam()
    else:
        render_result()
