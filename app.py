"""Unified CATSO Grade 2 and Grade 4 preparation app."""
import importlib

import streamlit as st

st.set_page_config(page_title="CATSO English Final Round Trainer", page_icon="🏆", layout="wide", initial_sidebar_state="collapsed")
ROOT_KEYS = {"selected_grade", "pending_grade", "grade2_session", "grade4_session"}
APP_STATE_KEYS = ("page", "prep_topic", "prep_index", "prep_answers", "mock_started", "mock_submitted", "mock_answers", "mock_index", "mock_start", "mock_end", "mock_auto", "mock_confirm", "mock_questions", "mock_name", "mock_recorded", "mock_duration_minutes", "mock_duration_pending", "mock_duration_choice", "history", "mock_name_input", "mock_previous_question_ids")


def switch_grade(target: str) -> None:
    st.session_state.pending_grade = target
    st.rerun()


def save_app_state() -> dict:
    return {key: st.session_state[key] for key in APP_STATE_KEYS if key in st.session_state}


def prepare_grade_state() -> None:
    target = st.session_state.pop("pending_grade", None)
    if target not in ("grade2", "grade4"):
        return
    current = st.session_state.get("selected_grade")
    if current:
        st.session_state[f"{current}_session"] = save_app_state()
    for key in list(st.session_state.keys()):
        if key not in ROOT_KEYS:
            del st.session_state[key]
    st.session_state.selected_grade = target
    for key, value in st.session_state.get(f"{target}_session", {}).items():
        st.session_state[key] = value
    st.session_state.page = "menu"


prepare_grade_state()
grade = st.session_state.get("selected_grade")
if grade:
    core = importlib.import_module(f"{grade}.app_core")

    def unified_goto(page: str) -> None:
        st.session_state.page = "menu" if page in ("home", "card", "menu") else page
        st.rerun()

    core.goto = unified_goto
    core.init_state()
    core.inject_css()
    importlib.import_module(f"{grade}.mock_state").auto_submit_if_expired()

    page = st.session_state.get("page", "menu")
    if page in ("home", "card"):
        page = "menu"
        st.session_state.page = page
    if page == "prep":
        importlib.import_module(f"{grade}.page_prep").render_prep()
    elif page == "mock":
        importlib.import_module(f"{grade}.page_mock").render_mock()
    else:
        st.session_state.page = "menu"
        grade_label = "Grade 2" if grade == "grade2" else "Grade 4"
        st.markdown(f"# {grade_label} learning dashboard")
        st.caption("Choose a study activity, or return to grade selection.")
        col1, col2 = st.columns(2, gap="large")
        with col1:
            with st.container(border=True):
                st.markdown("## 📚 Preparation")
                st.write("Review topics, practice questions, and learn from answer explanations.")
                if st.button("Open preparation →", key="root_open_prep", type="primary", use_container_width=True):
                    st.session_state.page = "prep"
                    st.rerun()
        with col2:
            with st.container(border=True):
                st.markdown("## ⏱️ Practice Test & Blueprint")
                st.write("Practice 30 multiple-choice questions with a selectable 10–30 minute timer.")
                if st.button("Open practice test →", key="root_open_mock", use_container_width=True):
                    st.session_state.page = "mock"
                    st.rerun()
        st.write("")
        if st.button("← Choose another grade", key="root_choose_grade"):
            st.session_state[f"{grade}_session"] = save_app_state()
            st.session_state.selected_grade = None
            st.rerun()
    core.footer_note()
else:
    st.markdown("# 🏆 CATSO English Final Round Trainer")
    st.markdown("### Choose your grade to get started")
    st.write("")
    left, right = st.columns(2, gap="large")
    with left:
        with st.container(border=True):
            st.markdown("## 🌱 Grade 2")
            st.write("Foundational English preparation and practice tests for the Grade I–II category.")
            if st.button("Choose Grade 2 →", key="root_grade2", type="primary", use_container_width=True):
                switch_grade("grade2")
    with right:
        with st.container(border=True):
            st.markdown("## 🎓 Grade 4")
            st.write("Syllabus-based English preparation and practice tests for the Grade III–IV category.")
            if st.button("Choose Grade 4 →", key="root_grade4", type="primary", use_container_width=True):
                switch_grade("grade4")
