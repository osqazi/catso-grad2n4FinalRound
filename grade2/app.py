"""CATSO Grade 2 English Final Round Trainer - Streamlit entry point."""
from pathlib import Path
import sys

PROJECT_ROOT = str(Path(__file__).resolve().parent.parent)
if PROJECT_ROOT not in sys.path:
    sys.path.insert(0, PROJECT_ROOT)

import streamlit as st

st.set_page_config(
    page_title="CATSO Final Round Trainer · Grade 2",
    page_icon="🏆",
    layout="wide",
    initial_sidebar_state="collapsed",
)

from grade2.app_core import (  # noqa: E402
    fmt_duration,
    footer_note,
    goto,
    html_block,
    init_state,
    inject_css,
)
from grade2.data import MOCK_SIZE  # noqa: E402
from grade2.mock_state import auto_submit_if_expired  # noqa: E402
from grade2.page_home import render_home  # noqa: E402
from grade2.page_mock import render_mock  # noqa: E402
from grade2.page_prep import render_prep  # noqa: E402


def render_sidebar() -> None:
    with st.sidebar:
        html_block(
            """
            <div style="font-family:'Baloo 2',sans-serif;font-size:1.45rem;font-weight:800;
            color:#2B2350;line-height:1.1">🏆 CATSO<br>
            <span style="color:#6C5CE7">Grade 2</span></div>
            <div class="back-caption" style="margin:.35rem 0 1.1rem">
            English Linguistic Quiz · Final Round</div>
            """
        )
        page = st.session_state.page
        if st.button(
            "🏠  Dashboard",
            key="nav_home",
            use_container_width=True,
            type="primary" if page == "home" else "secondary",
        ):
            goto("home")
        if st.button(
            "📚  Preparation",
            key="nav_prep",
            use_container_width=True,
            type="primary" if page == "prep" else "secondary",
        ):
            goto("prep")
        mock_label = "⏱️  Practice test"
        if st.session_state.mock_started and not st.session_state.mock_submitted:
            mock_label = "⏱️  Test in progress"
        if st.button(
            mock_label,
            key="nav_mock",
            use_container_width=True,
            type="primary" if page == "mock" else "secondary",
        ):
            goto("mock")

        st.divider()
        if st.session_state.mock_started and not st.session_state.mock_submitted:
            html_block(
                f'<div class="warn-banner" style="font-size:.8rem">⏳ Your {st.session_state.mock_duration_minutes}-minute test is '
                "running. The timer does not pause.</div>"
            )

        history = st.session_state.history
        if history:
            best = max(history, key=lambda item: (item["score"], -item["seconds"]))
            html_block(
                f'<div class="mini-label">THIS SESSION</div>'
                f'<div style="font-weight:800;color:#2B2350;margin:.2rem 0 .1rem">'
                f"Best score: {best['score']}/{MOCK_SIZE}</div>"
                f'<div class="back-caption">{len(history)} attempt(s) completed · '
                f"best time {fmt_duration(best['seconds'])}</div>"
            )
        else:
            html_block(
                '<div class="mini-label">FINAL ROUND</div>'
                '<div class="back-caption" style="margin-top:.25rem">30 MCQs · 10–30 minutes<br>'
                "4 options · score + speed</div>"
            )


def main() -> None:
    init_state()
    inject_css()
    auto_submit_if_expired()
    render_sidebar()

    page = st.session_state.page
    if page == "prep":
        render_prep()
    elif page == "mock":
        render_mock()
    else:
        st.session_state.page = "home"
        render_home()
        return
    footer_note()


if __name__ == "__main__":
    main()
