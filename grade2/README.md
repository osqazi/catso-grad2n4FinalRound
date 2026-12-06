# CATSO English Final Round Trainer — Grade 2

A colourful Streamlit app that prepares Grade 2 students for the **CATSO English Linguistic Quiz Final Round**, built from the official Grade 1–2 syllabus, the Drop Out Round sample paper, and the Final Round rules.

## Final Round pattern used

| Rule | Final Round |
|---|---|
| Questions | 30 MCQs |
| Time | 30 minutes |
| Options | 4 per question |
| Marking | 1 mark per correct answer, no negative marking |
| Ranking | Score first, then completion time |
| Delivery | Online only |
| Style | Application-based, with finer grammar and sound distinctions |

The 30-question mock follows this blueprint:

| Topic | Questions |
|---|---|
| Alphabet & Sounds | 2 |
| Nouns | 3 |
| Singular & Plural | 3 |
| Pronouns | 2 |
| Verbs & Helping Verbs | 3 |
| Adjectives | 2 |
| Articles: a, an, the | 3 |
| Prepositions | 3 |
| Capital Letters & Punctuation | 2 |
| Opposites, Synonyms & Homophones | 3 |
| Spelling & Phonics | 2 |
| Reading & Picture Words | 2 |
| **Total** | **30** |

## The two dashboard options

### 1. Final Round Preparation
- **74 unique MCQs** across 12 syllabus topics: 6 questions per topic, plus 2 extra vocabulary questions.
- Grammar stays within Grade 1–2 scope: naming words, plurals, pronouns, action and helping verbs, articles, simple prepositions, capital letters, full stops and question marks.
- Vocabulary and phonics practice adds opposites, synonyms, homophones (`sun/son`, `sea/see`, `one/won`, `right/write`, `no/know`) and silent letters (`knee`, `write`, `lamb`).
- Short reading and picture-style questions use simple sentences and emoji pictures.
- Tap an option to check it instantly.
- Every answer includes a short explanation.
- Tracks answered questions, correct answers, accuracy, topic completion and per-topic progress.

### 2. Practice Test & Blueprint
- A grade-isolated bank of **95 questions**: 38 official syllabus MCQs and 57 new questions for the same skills. Each 30-question attempt contains exactly 12 official and 18 new questions, with the next attempt avoiding the immediately previous set.
- Full exam rules: selectable 10–30-minute countdown, 4 options, automatic submission at 00:00, no negative marking.
- Online clicking practice with radio-style option buttons, Previous / Next and a question map.
- Guidance to read whole sentences carefully and watch for `NOT` questions.
- Question map for jumping between questions, previous/next navigation and answer changes.
- Live pace indicator (behind / on / ahead of the target pace for the selected duration).
- Result report with score, percentage, time used, average time per question and a speed check.
- Topic-wise performance bars and a complete answer review with explanations.
- Attempt history for the browser session.

## Run the unified app

Start the project-root launcher, which presents both grade cards and then the selected grade's Preparation and Practice Test & Blueprint options:

```powershell
cd "E:\C_KA_BACKUP\USERS\Desktop\catso preparation material"
python -m pip install -r requirements.txt
python -m streamlit run app.py
```

Each mock keeps 30 questions and lets the student choose 10, 15, 20, 25, or 30 minutes before the countdown starts. The original standalone `grade2/app.py` remains available for compatibility.

## Project files

| File | Purpose |
|---|---|
| `app.py` | Entry point, sidebar navigation and page routing |
| `app_core.py` | Shared styling, session defaults and UI helpers |
| `page_home.py` | Dashboard, Final Round comparison and attempt history |
| `page_prep.py` | 74-question preparation mode |
| `page_mock.py` | Blueprint, timed exam, timer and clicking guidance |
| `mock_state.py` | Mock start/submit/score state |
| `mock_result.py` | Result report, topic analysis and answer review |
| `topics.py` | Syllabus topics and exam configuration |
| `prep_questions_a.py` | Preparation questions: alphabet to adjectives |
| `prep_questions_b.py` | Preparation questions: articles to reading |
| `mock_questions.py` | Fresh 30-question mock bank |
| `data.py` | Single import point for all question data |

## Notes

- Scores and attempt history are kept in the Streamlit browser session. Restarting the server clears them.
- The 30-minute timer is based on the server clock. If the student navigates to the dashboard mid-test, the timer keeps running.
- The app intentionally uses **no negative marking**, matching the Final Round description provided. The Drop Out Round's −5 rule is shown only in the comparison table.
