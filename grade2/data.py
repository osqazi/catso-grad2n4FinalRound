"""Single import point for all question data and exam configuration."""

from grade2.topics import (
    DURATION_OPTIONS,
    EXAM_SECONDS,
    MOCK_SIZE,
    PREP_SIZE,
    TOPIC_BY_KEY,
    TOPIC_KEYS,
    TOPICS,
)
from grade2.prep_questions_a import PREP_A
from grade2.prep_questions_b import PREP_B
from grade2.mock_questions import MOCK_QUESTIONS

PREP_QUESTIONS = PREP_A + PREP_B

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
