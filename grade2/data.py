"""Single import point for all Grade 2 question data and exam configuration."""
from grade2.topics import (
    DURATION_OPTIONS,
    EXAM_SECONDS,
    MOCK_BLUEPRINT,
    MOCK_SIZE,
    OFFICIAL_QUOTA,
    PREP_SIZE,
    TOPIC_BY_KEY,
    TOPIC_KEYS,
    TOPICS,
)
from grade2.prep_questions_a import PREP_A
from grade2.prep_questions_b import PREP_B
from grade2.mock_questions import MOCK_QUESTIONS as BASE_MOCK_QUESTIONS
from grade2.question_bank import build_bank

PREP_QUESTIONS = PREP_A + PREP_B
MOCK_QUESTIONS = build_bank(BASE_MOCK_QUESTIONS, PREP_QUESTIONS)
MOCK_COUNTS = dict(MOCK_BLUEPRINT)

__all__ = [
    "DURATION_OPTIONS", "EXAM_SECONDS", "MOCK_BLUEPRINT", "MOCK_COUNTS",
    "MOCK_QUESTIONS", "MOCK_SIZE", "OFFICIAL_QUOTA", "PREP_QUESTIONS",
    "PREP_SIZE", "TOPIC_BY_KEY", "TOPIC_KEYS", "TOPICS",
]
