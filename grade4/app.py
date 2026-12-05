"""CATSO Grade 4 English Final Round Trainer - Streamlit entry point."""
from pathlib import Path
import sys

PROJECT_ROOT = str(Path(__file__).resolve().parent.parent)
if PROJECT_ROOT not in sys.path:
    sys.path.insert(0, PROJECT_ROOT)

import streamlit as st

st.set_page_config(
    page_title="CATSO Final Round Trainer · Grade 4",
    page_icon="🎓",
    layout="wide",
    initial_sidebar_state="collapsed",
)

from grade4.app_core import footer_note, init_state, inject_css  # noqa: E402
from grade4.mock_state import auto_submit_if_expired  # noqa: E402
from grade4.page_card import render_card  # noqa: E402
from grade4.page_menu import render_menu  # noqa: E402
from grade4.page_mock import render_mock  # noqa: E402
from grade4.page_prep import render_prep  # noqa: E402


def main() -> None:
    init_state()
    inject_css()
    auto_submit_if_expired()

    page = st.session_state.page
    if page == "menu":
        render_menu()
    elif page == "prep":
        render_prep()
    elif page == "mock":
        render_mock()
    else:
        st.session_state.page = "card"
        render_card()
    footer_note()


if __name__ == "__main__":
    main()
