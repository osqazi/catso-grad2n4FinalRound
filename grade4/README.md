# CATSO English Final Round Trainer — Grade 4

A Streamlit study app for the CATSO English Linguistic Quiz **Grade 3–4 Final Round**.
It is built from the full Grade 3–4 syllabus and the Grade 3–4 Drop Out Round sample paper.

## The Grade 4 flow

1. **Grade Card** — shows Grade 4, preparation progress, accuracy, best mock score and attempt count.
2. **Menu** — opens after pressing the Grade Card button and offers the two study paths.
3. **Final Round Preparation** — 140 explained MCQs, 10 for each of the 14 topic areas.
4. **Practice Test & Blueprint** — a fresh 30-question timed mock under Final Round rules.

## The two modes

### Final Round Preparation
- **14 topics × 10 questions = 140 questions**
- Instant feedback with an explanation for every question
- Topic filter, set progress, overall accuracy and per-topic completion
- “Try this question again” and reset controls
- Questions are different from the mock bank

### Practice Test & Blueprint
- A grade-isolated bank of **180 questions**: 72 official syllabus MCQs and 108 new questions for the same skills. Each 30-question attempt contains exactly 12 official and 18 new questions, drawn from the 14-topic blueprint; the next attempt avoids the immediately previous set.
- **selectable 10–30-minute countdown** with automatic submission at `00:00`
- **4 options per question**, one correct answer
- **No negative marking**; score decides rank, completion time breaks ties
- Previous / Next navigation, question map, clear-answer control and pace indicator based on the selected test duration
- Timer keeps running if you visit another page; the attempt auto-submits when you return
- Results show score, time used, average per question, wrong/unanswered counts, a speed check, topic-wise bars and a filterable explained review
- Retake, Preparation and Menu shortcuts after the result

## Mock blueprint

| Topic | Questions |
| --- | ---: |
| Nouns & Gender | 3 |
| Singular & Plural | 2 |
| Pronouns | 2 |
| Verbs & Tenses | 3 |
| Adjectives & Comparison | 2 |
| Adverbs | 2 |
| Articles & Quantifiers | 2 |
| Prepositions | 2 |
| Conjunctions | 2 |
| Sentence Types & Parts | 2 |
| Capital Letters & Punctuation | 2 |
| Vocabulary & Word Building | 2 |
| Homophones & Spelling | 2 |
| Reading & Sentence Skills | 2 |
| **Total** | **30** |

The 14th topic, **Reading & Sentence Skills**, adds short comprehension, inference and sentence-rearrangement practice, reflecting the longer reading demands of the Final Round.

## Run the unified app

Start the project-root launcher, which presents both grade cards and then the selected grade's Preparation and Practice Test & Blueprint options:

```powershell
cd "E:\C_KA_BACKUP\USERS\Desktop\catso preparation material"
python -m pip install -r requirements.txt
python -m streamlit run app.py
```

Each mock keeps 30 questions and lets the student choose 10, 15, 20, 25, or 30 minutes before the countdown starts. The original standalone `grade4/app.py` remains available for compatibility.

## Files

| File | Purpose |
| --- | --- |
| `app.py` | Entry point and page routing (`card` → `menu` → `prep` / `mock`) |
| `app_core.py` | Theme, session defaults and shared UI helpers |
| `page_card.py` | Grade Card landing page |
| `page_menu.py` | Two-option menu, comparison table and attempt history |
| `page_prep.py` | 140-question preparation mode |
| `page_mock.py` | Blueprint, timed exam and timer |
| `mock_state.py` | Start, score, submit and reset logic |
| `mock_result.py` | Result report, topic analysis and question review |
| `data.py` | Single import point for questions and configuration |
| `topics.py` | 14 topic definitions and Final Round constants |
| `prep_questions_a.py` | Nouns, plurals and pronouns (P01–P30) |
| `prep_questions_b.py` | Verbs, adjectives and adverbs (P31–P60) |
| `prep_questions_c.py` | Articles, prepositions and conjunctions (P61–P90) |
| `prep_questions_d.py` | Sentences, punctuation and vocabulary (P91–P120) |
| `prep_questions_e.py` | Spelling and reading skills (P121–P140) |
| `mock_questions.py` | 30 fresh mock questions (M01–M30) |
| `english-syllabus-3-4.pdf` | Source syllabus |
| `sample-paper-english-3-4.pdf` | Source Drop Out Round sample paper |

## Notes on the pattern

- The Drop Out sample paper is 20 MCQs, 3 options, 30 minutes and −5 for wrong or unattempted answers.
- The Final Round used here is **30 MCQs, 30 minutes, 4 options, no negative marking**, ranked by score and then completion time, as confirmed for this build.
- Scores and attempt history are stored in the Streamlit browser session only; they reset when the session ends.
