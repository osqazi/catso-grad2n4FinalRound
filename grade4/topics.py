"""Syllabus topics and Final Round configuration for the CATSO Grade 4 trainer."""

EXAM_SECONDS = 30 * 60
DURATION_OPTIONS = (10, 15, 20, 25, 30)
PREP_SIZE = 150
MOCK_SIZE = 30

TOPICS = [
    {
        "key": "nouns",
        "name": "Nouns & Gender",
        "emoji": "🏷️",
        "color": "#E17055",
        "blurb": "Abstract, collective, material, countable nouns and gender pairs.",
    },
    {
        "key": "plurals",
        "name": "Singular & Plural",
        "emoji": "👥",
        "color": "#0984E3",
        "blurb": "Irregular plurals, -ves, -es, -ies and unchanging nouns.",
    },
    {
        "key": "pronouns",
        "name": "Pronouns",
        "emoji": "🙋",
        "color": "#E84393",
        "blurb": "Reflexive, possessive, demonstrative and relative pronouns.",
    },
    {
        "key": "verbs",
        "name": "Verbs & Tenses",
        "emoji": "🏃",
        "color": "#E67E22",
        "blurb": "Irregular verbs, agreement, continuous, perfect and modals.",
    },
    {
        "key": "adjectives",
        "name": "Adjectives & Comparison",
        "emoji": "🌈",
        "color": "#00CEC9",
        "blurb": "Describing words and comparative / superlative degrees.",
    },
    {
        "key": "adverbs",
        "name": "Adverbs",
        "emoji": "💨",
        "color": "#6C5CE7",
        "blurb": "Adverbs of manner, place, time and frequency.",
    },
    {
        "key": "articles",
        "name": "Articles & Quantifiers",
        "emoji": "🅰️",
        "color": "#00B894",
        "blurb": "a, an, the, some, any, much, many and little.",
    },
    {
        "key": "prepositions",
        "name": "Prepositions",
        "emoji": "📍",
        "color": "#D63031",
        "blurb": "Time, place, movement, between / among and since / for.",
    },
    {
        "key": "conjunctions",
        "name": "Conjunctions",
        "emoji": "🔗",
        "color": "#8E44AD",
        "blurb": "and, but, or, so, because, although, unless and until.",
    },
    {
        "key": "sentences",
        "name": "Sentence Types & Parts",
        "emoji": "🧩",
        "color": "#2D98DA",
        "blurb": "Sentence types, subject, predicate, simple and compound.",
    },
    {
        "key": "punctuation",
        "name": "Capital Letters & Punctuation",
        "emoji": "✍️",
        "color": "#B33771",
        "blurb": "Apostrophes, quotation marks, contractions and lists.",
    },
    {
        "key": "vocabulary",
        "name": "Vocabulary & Word Building",
        "emoji": "💡",
        "color": "#F39C12",
        "blurb": "Synonyms, antonyms, prefixes and suffixes.",
    },
    {
        "key": "spelling",
        "name": "Homophones & Spelling",
        "emoji": "🔤",
        "color": "#16A085",
        "blurb": "Tricky homophones, correct spellings and anagrams.",
    },
    {
        "key": "reading",
        "name": "Reading & Sentence Skills",
        "emoji": "📖",
        "color": "#5B4BD6",
        "blurb": "Short comprehension, inference and sentence rearrangement.",
    },
]


# Per-test topic plan (30 questions) and exact source split.
MOCK_BLUEPRINT = {
    "nouns": 3, "plurals": 2, "pronouns": 2, "verbs": 3,
    "adjectives": 2, "adverbs": 2, "articles": 2, "prepositions": 2,
    "conjunctions": 2, "sentences": 2, "punctuation": 2,
    "vocabulary": 2, "spelling": 2, "reading": 2,
}
OFFICIAL_QUOTA = {
    "nouns": 1, "plurals": 1, "pronouns": 1, "verbs": 1,
    "adjectives": 1, "adverbs": 1, "articles": 1, "prepositions": 1,
    "conjunctions": 0, "sentences": 1, "punctuation": 1,
    "vocabulary": 1, "spelling": 1, "reading": 0,
}
TOPIC_BY_KEY = {topic["key"]: topic for topic in TOPICS}
TOPIC_KEYS = [topic["key"] for topic in TOPICS]
