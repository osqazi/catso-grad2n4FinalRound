"""Shared UI helpers, styling and session-state utilities for Grade 4."""

import copy
import html as html_lib
from datetime import datetime
from textwrap import dedent

import streamlit as st

from grade4.data import TOPIC_BY_KEY

SESSION_DEFAULTS = {
    "page": "card",
    "prep_topic": "all",
    "prep_index": 0,
    "prep_answers": {},
    "mock_started": False,
    "mock_submitted": False,
    "mock_answers": {},
    "mock_index": 0,
    "mock_start": None,
    "mock_end": None,
    "mock_auto": False,
    "mock_confirm": False,
    "mock_questions": [],
    "mock_previous_question_ids": [],
    "mock_name": "Champion",
    "mock_recorded": False,
    "mock_duration_minutes": 30,
    "mock_duration_pending": False,
    "mock_duration_choice": 30,
    "history": [],
}

CSS = """
<style>
@import url('https://fonts.googleapis.com/css2?family=Baloo+2:wght@500;600;700;800&family=Nunito:wght@400;600;700;800&display=swap');

html, body, [class*="css"] { font-family: 'Nunito', sans-serif; }
.stApp {
    background:
        radial-gradient(900px 420px at 8% -8%, #FFE9C9 0%, rgba(255,233,201,0) 60%),
        radial-gradient(900px 500px at 95% 0%, #E4F7FF 0%, rgba(228,247,255,0) 55%),
        linear-gradient(180deg, #FFF9F1 0%, #F8F5FF 48%, #F2FBFF 100%);
    color: #2B2350;
}
[data-testid="stHeader"] { background: transparent; }
#MainMenu, footer { visibility: hidden; }
[data-testid="stAppDeployButton"] { display: none; }
[data-testid="stSidebar"], [data-testid="stSidebarCollapsedControl"] { display: none; }
.block-container { max-width: 1120px; padding: 1.4rem 2.2rem 4rem; }
h1, h2, h3, h4 { font-family: 'Baloo 2', 'Nunito', sans-serif !important; color: #2B2350; }
p { color: #4D4768; }

[data-testid="stVerticalBlockBorderWrapper"] {
    background: #FFFFFF;
    border-radius: 24px;
    border: 1px solid #EEE8FF !important;
    box-shadow: 0 14px 32px rgba(75, 53, 150, .08);
    padding: .35rem;
}

.stButton > button, .stDownloadButton > button {
    border-radius: 14px;
    border: 2px solid #E9E3FF;
    background: #FFFFFF;
    color: #4A3F8F;
    font-family: 'Nunito', sans-serif;
    font-weight: 800;
    font-size: .95rem;
    padding: .55rem .9rem;
    white-space: normal;
    transition: all .15s ease;
}
.stButton > button:hover {
    border-color: #6C5CE7;
    color: #5B4BD6;
    transform: translateY(-1px);
}
.stButton > button:focus:not(:active) { border-color: #6C5CE7; color: #5B4BD6; }
.stButton > button[kind="primary"],
.stButton > button[data-testid="stBaseButton-primary"] {
    background: linear-gradient(135deg, #6C5CE7, #8B7BFF);
    color: #FFFFFF;
    border: 2px solid transparent;
    box-shadow: 0 10px 22px rgba(108, 92, 231, .28);
}
.stButton > button[kind="primary"]:hover,
.stButton > button[data-testid="stBaseButton-primary"]:hover { color: #FFFFFF; }

.stTextInput input {
    border-radius: 14px;
    border: 2px solid #E9E3FF;
    padding: .6rem .8rem;
    font-weight: 700;
    color: #2B2350;
}
[data-testid="stSelectbox"] .react-aria-ComboBox > div {
    border: 2px solid #E9E3FF;
    border-radius: 14px;
    background: #FFFFFF;
    padding: .25rem .65rem;
}
[data-testid="stSelectbox"] input { font-weight: 700; color: #2B2350; }
[data-testid="stSelectbox"] .react-aria-ComboBox button { color: #6C5CE7; }
[data-baseweb="select"] > div {
    border-radius: 14px;
    border: 2px solid #E9E3FF;
    font-weight: 700;
}
.stSelectbox label, .stTextInput label, .stRadio label { font-weight: 800; color: #4A3F8F; }

.hero {
    position: relative;
    overflow: hidden;
    border-radius: 28px;
    padding: 38px 42px;
    background: linear-gradient(120deg, #5B4BD6 0%, #7C6BFF 55%, #4ECDC4 135%);
    color: #FFFFFF;
    box-shadow: 0 24px 48px rgba(91, 75, 214, .28);
}
.hero::after {
    content: "";
    position: absolute;
    width: 300px;
    height: 300px;
    border-radius: 50%;
    background: rgba(255, 255, 255, .12);
    right: -80px;
    top: -120px;
}
.hero::before {
    content: "";
    position: absolute;
    width: 160px;
    height: 160px;
    border-radius: 50%;
    background: rgba(255, 226, 138, .18);
    left: 48%;
    bottom: -90px;
}
.hero-badge {
    display: inline-block;
    padding: .35rem .8rem;
    border-radius: 999px;
    background: rgba(255, 255, 255, .18);
    border: 1px solid rgba(255, 255, 255, .3);
    font-size: .72rem;
    font-weight: 800;
    letter-spacing: .13em;
}
.hero h1 {
    font-size: clamp(2.1rem, 4vw, 3.15rem);
    margin: .4rem 0 .35rem;
    color: #FFFFFF;
    font-weight: 800;
    line-height: 1.04;
}
.hero h1 span { color: #FFE28A; }
.hero p { max-width: 660px; font-size: 1.03rem; opacity: .96; margin: 0; color: #F4F1FF; }
.hero-chips { display: flex; gap: .5rem; flex-wrap: wrap; margin-top: 1.1rem; }
.chip {
    background: rgba(255, 255, 255, .16);
    border: 1px solid rgba(255, 255, 255, .28);
    padding: .38rem .78rem;
    border-radius: 12px;
    font-weight: 800;
    font-size: .83rem;
}

/* Grade Card landing */
.grade-card {
    position: relative;
    overflow: hidden;
    border-radius: 32px;
    padding: 40px 44px;
    min-height: 310px;
    background: linear-gradient(118deg, #44349C 0%, #6C5CE7 52%, #2FC9B9 132%);
    color: #FFFFFF;
    box-shadow: 0 26px 54px rgba(76, 58, 178, .32);
}
.grade-card::after {
    content: "";
    position: absolute;
    width: 360px;
    height: 360px;
    border-radius: 50%;
    background: rgba(255, 255, 255, .10);
    right: -110px;
    top: -150px;
}
.grade-card::before {
    content: "";
    position: absolute;
    width: 190px;
    height: 190px;
    border-radius: 50%;
    background: rgba(255, 226, 138, .16);
    left: 42%;
    bottom: -120px;
}
.grade-copy { position: relative; z-index: 2; max-width: 620px; }
.grade-title {
    font-family: 'Baloo 2', sans-serif;
    font-size: clamp(3.4rem, 8vw, 5.6rem);
    font-weight: 800;
    line-height: .92;
    margin: .45rem 0 .55rem;
    color: #FFFFFF;
}
.grade-title span { color: #FFE28A; }
.grade-card p { max-width: 560px; font-size: 1.01rem; opacity: .96; margin: 0; color: #F4F1FF; line-height: 1.55; }
.grade-emblem {
    position: absolute;
    right: 54px;
    top: 50%;
    transform: translateY(-50%);
    width: 208px;
    height: 208px;
    border-radius: 50%;
    background: rgba(255, 255, 255, .14);
    border: 3px solid rgba(255, 255, 255, .38);
    box-shadow: inset 0 0 0 12px rgba(255, 255, 255, .08), 0 18px 38px rgba(30, 22, 80, .22);
    display: flex;
    align-items: center;
    justify-content: center;
    z-index: 2;
}
.grade-emblem div { text-align: center; line-height: 1; }
.grade-emblem b {
    display: block;
    font-family: 'Baloo 2', sans-serif;
    font-size: 7.2rem;
    font-weight: 800;
    color: #FFFFFF;
}
.grade-emblem span {
    display: block;
    font-size: .68rem;
    font-weight: 800;
    letter-spacing: .24em;
    color: #FFE28A;
    margin-top: .15rem;
}

/* Two-option menu */
.menu-card { padding: .25rem .15rem .05rem; }
.option-tag {
    display: inline-block;
    padding: .28rem .7rem;
    border-radius: 999px;
    background: #F2EEFF;
    color: #6C5CE7;
    font-size: .7rem;
    font-weight: 800;
    letter-spacing: .1em;
}
.menu-card h3 { font-size: 1.42rem; margin: .45rem 0 .35rem; }
.menu-card p { font-size: .93rem; margin: 0; }
.menu-card ul { padding-left: 1.1rem; color: #5A5475; font-size: .9rem; line-height: 1.75; margin: .7rem 0 0; }
.menu-note {
    background: #F7F4FF;
    border: 1px dashed #DED5FF;
    color: #5B4BD6;
    border-radius: 16px;
    padding: .75rem .95rem;
    font-weight: 700;
    font-size: .86rem;
    margin-top: .8rem;
}
.step-row { display: grid; grid-template-columns: repeat(3, 1fr); gap: .8rem; margin-top: .8rem; }
.step-box {
    background: #FFFFFF;
    border: 1px solid #EEE8FF;
    border-radius: 18px;
    padding: .9rem 1rem;
    box-shadow: 0 8px 20px rgba(80, 60, 150, .05);
}
.step-box b { display: block; font-family: 'Baloo 2', sans-serif; color: #5B4BD6; font-size: 1.02rem; }
.step-box span { color: #6E6888; font-size: .82rem; line-height: 1.5; }

.section-title {
    font-family: 'Baloo 2', sans-serif;
    font-size: 1.55rem;
    color: #2B2350;
    margin: 1.9rem 0 .7rem;
    font-weight: 700;
}
.section-sub { color: #7A7495; font-size: .92rem; margin: -.4rem 0 1rem; }

.page-head h2 { font-size: 2rem; margin: .15rem 0 .25rem; }
.page-head p { margin: 0; color: #6E6888; font-size: .95rem; line-height: 1.55; }

.dash-card { padding: .35rem .2rem .1rem; }
.card-eyebrow { font-size: .7rem; letter-spacing: .14em; font-weight: 800; color: #8A7FD0; }
.card-icon { font-size: 2.3rem; line-height: 1.2; margin-top: .3rem; }
.dash-card h3 { font-size: 1.5rem; margin: .15rem 0 .4rem; }
.dash-card p { font-size: .93rem; margin: 0; }
.dash-card ul { padding-left: 1.1rem; color: #5A5475; font-size: .9rem; line-height: 1.75; margin: .7rem 0 0; }
.card-tag {
    display: inline-block;
    margin-top: .8rem;
    padding: .25rem .65rem;
    border-radius: 999px;
    font-size: .72rem;
    font-weight: 800;
    background: #F2EEFF;
    color: #6C5CE7;
}

.stat-strip {
    display: grid;
    grid-template-columns: repeat(auto-fit, minmax(150px, 1fr));
    gap: .8rem;
    margin: 1.3rem 0 .6rem;
}
.stat {
    background: #FFFFFF;
    border-radius: 18px;
    padding: .95rem 1.05rem;
    border: 1px solid #EFEAFF;
    box-shadow: 0 8px 20px rgba(80, 60, 150, .06);
}
.stat b {
    font-family: 'Baloo 2', sans-serif;
    font-size: 1.45rem;
    display: block;
    line-height: 1.1;
    color: #5B4BD6;
}
.stat span { font-size: .78rem; color: #7A7495; font-weight: 800; }

.qcard {
    background: #FFFFFF;
    border: 1px solid #EDE7FF;
    border-radius: 22px;
    padding: 1.35rem 1.45rem;
    box-shadow: 0 12px 28px rgba(75, 53, 150, .07);
    margin: .3rem 0 1rem;
}
.qmeta { display: flex; justify-content: space-between; align-items: center; gap: 1rem; margin-bottom: .8rem; flex-wrap: wrap; }
.pill {
    display: inline-flex;
    align-items: center;
    gap: .35rem;
    padding: .3rem .7rem;
    border-radius: 999px;
    font-size: .76rem;
    font-weight: 800;
    background: #F2EEFF;
    color: #6C5CE7;
}
.qnum { font-size: .8rem; font-weight: 800; color: #8A84A6; }
.qtext {
    font-family: 'Baloo 2', sans-serif;
    font-size: 1.34rem;
    line-height: 1.46;
    color: #251E45;
    font-weight: 600;
}
.qtext.reading { font-size: 1.1rem; line-height: 1.62; }

.opt {
    display: flex;
    align-items: flex-start;
    gap: .8rem;
    padding: .8rem .95rem;
    border-radius: 14px;
    border: 2px solid #EDE9FA;
    background: #FFFFFF;
    margin-bottom: .55rem;
    font-weight: 700;
    color: #3B3560;
    line-height: 1.45;
}
.opt .letter {
    width: 1.65rem;
    height: 1.65rem;
    border-radius: 50%;
    background: #F1EEFF;
    color: #6C5CE7;
    display: flex;
    align-items: center;
    justify-content: center;
    font-size: .8rem;
    font-weight: 800;
    flex: 0 0 auto;
}
.opt.correct { border-color: #35C99A; background: #F1FCF7; }
.opt.correct .letter { background: #35C99A; color: #FFFFFF; }
.opt.wrong { border-color: #FF7A7A; background: #FFF4F4; }
.opt.wrong .letter { background: #FF7A7A; color: #FFFFFF; }
.opt .mark { margin-left: auto; font-weight: 800; padding-left: .5rem; }

.feedback {
    border-radius: 16px;
    padding: .95rem 1.05rem;
    margin-top: .85rem;
    font-size: .94rem;
    line-height: 1.6;
}
.feedback.good { background: #EFFBF6; border-left: 5px solid #35C99A; }
.feedback.bad { background: #FFF3F3; border-left: 5px solid #FF7A7A; }
.feedback .head { font-family: 'Baloo 2', sans-serif; font-size: 1.08rem; font-weight: 700; }
.feedback p { margin: .3rem 0 0; color: #48425F; }

.progress-wrap { height: 10px; background: #ECE7FF; border-radius: 999px; overflow: hidden; }
.progress-fill {
    height: 100%;
    border-radius: 999px;
    background: linear-gradient(90deg, #6C5CE7, #4ECDC4);
    transition: width .4s ease;
}
.progress-label { display: flex; justify-content: space-between; font-size: .75rem; font-weight: 800; color: #8A84A6; margin-bottom: .35rem; }

.timer-box {
    background: linear-gradient(135deg, #2B2350, #4B3FA8);
    color: #FFFFFF;
    border-radius: 20px;
    padding: 1rem 1.25rem;
    display: flex;
    justify-content: space-between;
    align-items: center;
    gap: 1rem;
    box-shadow: 0 14px 30px rgba(43, 35, 80, .22);
}
.timer-label { font-size: .68rem; letter-spacing: .16em; font-weight: 800; color: #C9C2F5; }
.timer-time { font-family: 'Baloo 2', sans-serif; font-size: 2rem; letter-spacing: .05em; line-height: 1.1; }
.timer-time.warn { color: #FFD166; }
.timer-time.danger { color: #FF8A8A; }
.timer-side { text-align: right; font-size: .8rem; font-weight: 700; color: #E6E2FF; line-height: 1.5; }

.palette-title { font-family: 'Baloo 2', sans-serif; font-size: 1.05rem; font-weight: 700; margin-bottom: .2rem; }
.palette-legend { font-size: .72rem; color: #8A84A6; font-weight: 700; margin-bottom: .5rem; }

.warn-banner {
    background: #FFF6E5;
    border: 1px solid #FFE0A3;
    color: #7A5200;
    border-radius: 16px;
    padding: .8rem 1rem;
    font-weight: 700;
    font-size: .9rem;
    margin: .7rem 0;
}
.info-banner {
    background: #F0F7FF;
    border: 1px solid #CCE5FF;
    color: #1E4E79;
    border-radius: 16px;
    padding: .8rem 1rem;
    font-weight: 700;
    font-size: .9rem;
    margin: .7rem 0;
}

.score-ring {
    width: 172px;
    height: 172px;
    border-radius: 50%;
    background: conic-gradient(#35C99A calc(var(--pct) * 1%), #ECE7FF 0);
    display: flex;
    align-items: center;
    justify-content: center;
    margin: 0 auto;
    box-shadow: 0 14px 30px rgba(53, 201, 154, .18);
}
.score-ring > div {
    width: 134px;
    height: 134px;
    border-radius: 50%;
    background: #FFFFFF;
    display: flex;
    flex-direction: column;
    align-items: center;
    justify-content: center;
}
.score-ring b { font-family: 'Baloo 2', sans-serif; font-size: 2.55rem; line-height: 1; color: #2B2350; }
.score-ring span { font-size: .78rem; color: #7A7495; font-weight: 800; }

.bp-row { display: flex; align-items: center; gap: .8rem; margin-bottom: .62rem; }
.bp-name { flex: 0 0 45%; font-size: .86rem; font-weight: 800; color: #403A60; }
.bp-bar { flex: 1; height: 9px; background: #F0ECFF; border-radius: 999px; overflow: hidden; }
.bp-bar span { display: block; height: 100%; border-radius: 999px; background: linear-gradient(90deg, #6C5CE7, #4ECDC4); }
.bp-row b { flex: 0 0 1.2rem; text-align: right; font-size: .86rem; color: #6C5CE7; }

.compare {
    width: 100%;
    border-collapse: separate;
    border-spacing: 0;
    background: #FFFFFF;
    border-radius: 20px;
    overflow: hidden;
    border: 1px solid #EEE9FF;
    box-shadow: 0 12px 28px rgba(75, 53, 150, .07);
}
.compare th {
    background: #F5F1FF;
    color: #4A3F8F;
    font-size: .78rem;
    letter-spacing: .04em;
    text-align: left;
    padding: .75rem 1rem;
    font-weight: 800;
}
.compare td { padding: .72rem 1rem; border-top: 1px solid #F1EDFF; font-size: .88rem; color: #4D4768; }
.compare td:first-child { font-weight: 800; color: #2B2350; }
.compare .final-cell { color: #0B7A5C; font-weight: 800; }

.history-row {
    display: grid;
    grid-template-columns: 1.4fr .7fr .8fr 1fr;
    gap: .6rem;
    align-items: center;
    background: #FFFFFF;
    border: 1px solid #EEE9FF;
    border-radius: 14px;
    padding: .7rem .9rem;
    margin-bottom: .45rem;
    font-size: .85rem;
    color: #4D4768;
}
.history-row b { color: #2B2350; }
.history-row .best { color: #0B7A5C; font-weight: 800; }

.footer-note { text-align: center; color: #9A94B3; font-size: .76rem; margin-top: 2.5rem; line-height: 1.6; }
.back-caption { font-size: .78rem; color: #9A94B3; font-weight: 700; }
.mini-label { font-size: .72rem; font-weight: 800; letter-spacing: .1em; color: #8A84A6; }

.rule-list { margin: .2rem 0 0; padding-left: 1.1rem; color: #4D4768; font-size: .92rem; line-height: 1.85; }
.rule-list li::marker { color: #6C5CE7; }

@media (max-width: 760px) {
    .block-container { padding-left: 1rem; padding-right: 1rem; }
    .hero { padding: 28px 24px; }
    .grade-card { padding: 30px 26px; min-height: 0; }
    .grade-emblem { display: none; }
    .grade-title { font-size: 4rem; }
    .stat-strip { grid-template-columns: repeat(2, minmax(0, 1fr)); }
    .history-row { grid-template-columns: 1fr 1fr; }
    .step-row { grid-template-columns: 1fr; }
    .qtext { font-size: 1.16rem; }
    .qtext.reading { font-size: 1rem; }
    .bp-name { flex-basis: 48%; }
}
</style>
"""


def init_state() -> None:
    for key, value in SESSION_DEFAULTS.items():
        if key not in st.session_state:
            st.session_state[key] = copy.deepcopy(value)


def inject_css() -> None:
    st.markdown(CSS, unsafe_allow_html=True)


def esc(text) -> str:
    return html_lib.escape(str(text))


def html_block(markup: str) -> None:
    st.markdown(dedent(markup).strip(), unsafe_allow_html=True)


def goto(page: str) -> None:
    st.session_state.page = page
    st.rerun()


def letter(index: int) -> str:
    return chr(65 + index)


def fmt_clock(seconds: int) -> str:
    seconds = max(0, int(seconds))
    minutes, secs = divmod(seconds, 60)
    return f"{minutes:02d}:{secs:02d}"


def fmt_duration(seconds: float) -> str:
    seconds = max(0, int(round(seconds)))
    minutes, secs = divmod(seconds, 60)
    if minutes:
        return f"{minutes}m {secs}s"
    return f"{secs}s"


def now_label() -> str:
    return datetime.now().strftime("%d %b, %H:%M")


def topic_pill(topic_key: str) -> str:
    topic = TOPIC_BY_KEY[topic_key]
    return (
        f'<span class="pill" style="background:{topic["color"]}18;color:{topic["color"]}">'
        f'{topic["emoji"]} {esc(topic["name"])}</span>'
    )


def options_html(options, correct_idx, chosen_idx=None) -> str:
    rows = []
    for index, option in enumerate(options):
        classes = "opt"
        mark = ""
        if index == correct_idx:
            classes += " correct"
            mark = '<span class="mark">✓</span>'
        elif chosen_idx is not None and index == chosen_idx:
            classes += " wrong"
            mark = '<span class="mark">✕</span>'
        rows.append(
            f'<div class="{classes}"><span class="letter">{letter(index)}</span>'
            f"<span>{esc(option)}</span>{mark}</div>"
        )
    return "".join(rows)


def stat_strip(items) -> str:
    cells = []
    for value, label, color in items:
        cells.append(
            f'<div class="stat"><b style="color:{color}">{value}</b><span>{label}</span></div>'
        )
    return f'<div class="stat-strip">{"".join(cells)}</div>'


def progress_html(percent: float, left: str = "", right: str = "") -> str:
    percent = max(0.0, min(100.0, percent))
    label = ""
    if left or right:
        label = f'<div class="progress-label"><span>{esc(left)}</span><span>{esc(right)}</span></div>'
    return (
        f'{label}<div class="progress-wrap"><div class="progress-fill" '
        f'style="width:{percent:.1f}%"></div></div>'
    )


def section_title(title: str, subtitle: str = "") -> None:
    html_block(f'<div class="section-title">{esc(title)}</div>')
    if subtitle:
        html_block(f'<div class="section-sub">{esc(subtitle)}</div>')


def footer_note() -> None:
    html_block(
        '<div class="footer-note">Built from the CATSO English Linguistic Quiz Grade 3-4 syllabus '
        "and the Final Round pattern.<br>30 MCQs &middot; 10–30 minutes &middot; 4 options &middot; "
        "score + speed ranking</div>"
    )
