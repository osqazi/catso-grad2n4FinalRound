"""Single import point for all Grade 4 question data and exam configuration."""

from grade4.topics import (
    DURATION_OPTIONS,
    EXAM_SECONDS,
    MOCK_SIZE,
    PREP_SIZE,
    TOPIC_BY_KEY,
    TOPIC_KEYS,
    TOPICS,
)
from grade4.prep_questions_a import PREP_A
from grade4.prep_questions_b import PREP_B
from grade4.prep_questions_c import PREP_C
from grade4.prep_questions_d import PREP_D
from grade4.prep_questions_e import PREP_E
from grade4.mock_questions import MOCK_QUESTIONS

PREP_QUESTIONS = PREP_A + PREP_B + PREP_C + PREP_D + PREP_E

# How many mock questions each syllabus topic contributes.
MOCK_COUNTS = {key: 0 for key in TOPIC_KEYS}
for _question in MOCK_QUESTIONS:
    MOCK_COUNTS[_question["topic"]] += 1

__all__ = [
    "DURATION_OPTIONS",
    "EXAM_SECONDS",
    "MOCK_COUNTS",
    "MOCK_QUESTIONS",
    "MOCK_SIZE",
    "PREP_QUESTIONS",
    "PREP_SIZE",
    "TOPIC_BY_KEY",
    "TOPIC_KEYS",
    "TOPICS",
]
