"""Syllabus topics and final-round blueprint for the CATSO Grade 2 trainer."""

EXAM_SECONDS = 30 * 60
DURATION_OPTIONS = (10, 15, 20, 25, 30)
PREP_SIZE = 74
MOCK_SIZE = 30

TOPICS = [
    {
        "key": "alphabet",
        "name": "Alphabet & Sounds",
        "emoji": "🔤",
        "color": "#6C5CE7",
        "blurb": "Vowels, consonants, beginning, middle and ending sounds.",
    },
    {
        "key": "nouns",
        "name": "Nouns",
        "emoji": "🏷️",
        "color": "#E17055",
        "blurb": "Naming words for people, animals, things and places.",
    },
    {
        "key": "plurals",
        "name": "Singular & Plural",
        "emoji": "👥",
        "color": "#0984E3",
        "blurb": "Add -s or -es, and learn irregular plurals like children and feet.",
    },
    {
        "key": "pronouns",
        "name": "Pronouns",
        "emoji": "🙋",
        "color": "#E84393",
        "blurb": "He, she, it, we and they replace naming words.",
    },
    {
        "key": "verbs",
        "name": "Verbs & Helping Verbs",
        "emoji": "🏃",
        "color": "#E67E22",
        "blurb": "Action words, is / am / are, was / were and has / have.",
    },
    {
        "key": "adjectives",
        "name": "Adjectives",
        "emoji": "🌈",
        "color": "#00CEC9",
        "blurb": "Describing words for colour, size, shape, number and taste.",
    },
    {
        "key": "articles",
        "name": "Articles: a, an, the",
        "emoji": "🅰️",
        "color": "#00B894",
        "blurb": "Choose a, an or the, including vowel sounds like an umbrella.",
    },
    {
        "key": "prepositions",
        "name": "Prepositions",
        "emoji": "📍",
        "color": "#D63031",
        "blurb": "Simple place words: in, on, under, behind and near.",
    },
    {
        "key": "punctuation",
        "name": "Capital Letters & Punctuation",
        "emoji": "✍️",
        "color": "#B33771",
        "blurb": "Capital letters, full stops and question marks.",
    },
    {
        "key": "vocabulary",
        "name": "Opposites, Synonyms & Homophones",
        "emoji": "🔄",
        "color": "#8E44AD",
        "blurb": "Opposites, similar words and words that sound the same.",
    },
    {
        "key": "spelling",
        "name": "Spelling & Phonics",
        "emoji": "🔤",
        "color": "#16A085",
        "blurb": "Sight words, silent letters and rhyming sounds.",
    },
    {
        "key": "reading",
        "name": "Reading & Picture Words",
        "emoji": "📖",
        "color": "#2D98DA",
        "blurb": "Simple picture sentences and short reading questions.",
    },
]


# Per-test topic plan (30 questions) and exact source split.
MOCK_BLUEPRINT = {
    "alphabet": 2, "nouns": 3, "plurals": 3, "pronouns": 2,
    "verbs": 3, "adjectives": 2, "articles": 3, "prepositions": 3,
    "punctuation": 2, "vocabulary": 3, "spelling": 2, "reading": 2,
}
OFFICIAL_QUOTA = {
    "alphabet": 1, "nouns": 2, "plurals": 1, "pronouns": 1,
    "verbs": 1, "adjectives": 1, "articles": 1, "prepositions": 1,
    "punctuation": 1, "vocabulary": 2, "spelling": 0, "reading": 0,
}
TOPIC_BY_KEY = {topic["key"]: topic for topic in TOPICS}
TOPIC_KEYS = [topic["key"] for topic in TOPICS]
