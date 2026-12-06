"""Grade 2 mock bank: official syllabus items plus distinct authored practice."""
import re
from pathlib import Path

OFFICIAL_SPECS = {
    1: ("alphabet", 1), 2: ("alphabet", 1), 3: ("alphabet", 2),
    11: ("articles", 0), 12: ("articles", 1), 13: ("articles", 1), 14: ("articles", 2),
    21: ("nouns", 1), 22: ("nouns", 2), 23: ("nouns", 0), 24: ("nouns", 1),
    32: ("plurals", 1), 33: ("plurals", 2), 34: ("plurals", 0), 35: ("plurals", 1),
    44: ("pronouns", 3), 45: ("pronouns", 0), 46: ("pronouns", 1),
    52: ("verbs", 1), 53: ("verbs", 0), 54: ("verbs", 1), 55: ("verbs", 1),
    63: ("adjectives", 1), 64: ("adjectives", 2), 67: ("adjectives", 2),
    72: ("prepositions", 0), 73: ("prepositions", 1), 74: ("prepositions", 2), 75: ("prepositions", 0),
    82: ("vocabulary", 0), 83: ("vocabulary", 2), 84: ("vocabulary", 0), 85: ("vocabulary", 1), 87: ("vocabulary", 0), 88: ("vocabulary", 1),
    93: ("punctuation", 0), 94: ("punctuation", 1), 96: ("punctuation", 0),
}

# Each tuple is a newly written question: topic, prompt, choices, correct choice, explanation.
NEW_ROWS = [
    ("alphabet", "Which letter comes just before G?", ["F", "H", "I", "J"], 0, "F comes immediately before G."),
    ("nouns", "Which word names a place?", ["school", "skip", "kind", "quickly"], 0, "School names a place."),
    ("nouns", "Which word is a proper noun?", ["city", "Karachi", "river", "teacher"], 1, "Karachi is the name of a particular city."),
    ("nouns", "Which word names an animal?", ["pencil", "rabbit", "soft", "dance"], 1, "Rabbit names an animal."),
    ("plurals", "What is the plural of \"tooth\"?", ["tooths", "teeth", "toothes", "toothies"], 1, "The irregular plural of tooth is teeth."),
    ("plurals", "What is the plural of \"foot\"?", ["foots", "feet", "footes", "footies"], 1, "The irregular plural of foot is feet."),
    ("plurals", "Choose the correct plural: one child, two _____.", ["childs", "children", "childes", "childrens"], 1, "Children is the irregular plural of child."),
    ("pronouns", "Mina and I are classmates. _____ sit together.", ["We", "They", "She", "It"], 0, "We replaces Mina and I, including the speaker."),
    ("verbs", "Every morning, Ali _____ his teeth.", ["brush", "brushes", "brushing", "brushed"], 1, "Ali is one person, so the present-tense verb is brushes."),
    ("verbs", "Yesterday, we _____ a kite in the park.", ["fly", "flew", "flies", "flying"], 1, "Flew is the past tense of fly."),
    ("verbs", "The books _____ on the desk.", ["is", "am", "are", "was"], 2, "Books is plural, so are is correct."),
    ("adjectives", "Which word describes the size of a box?", ["square", "large", "green", "three"], 1, "Large describes size."),
    ("articles", "We waited for _____ hour.", ["a", "an", "the", "some"], 1, "Hour begins with a vowel sound because h is silent."),
    ("articles", "Sara wore _____ uniform to school.", ["a", "an", "the", "any"], 0, "Uniform begins with a /y/ consonant sound, so a is correct."),
    ("articles", "_____ moon shines at night.", ["A", "An", "The", "Some"], 2, "The refers to the particular moon."),
    ("prepositions", "The shoes are _____ the bed, hidden from view.", ["under", "between", "into", "over"], 0, "Under shows that the shoes are below the bed."),
    ("prepositions", "The shop is _____ our house; it is only a short walk away.", ["near", "inside", "above", "through"], 0, "Near means close to."),
    ("prepositions", "Put the crayons _____ the box.", ["in", "at", "between", "over"], 0, "In means inside the box."),
    ("punctuation", "Which mark belongs at the end of a question?", [".", "?", ",", ":"], 1, "A question ends with a question mark."),
    ("vocabulary", "Which word means nearly the same as \"big\"?", ["huge", "tiny", "empty", "slow"], 0, "Huge means very big."),
    ("spelling", "Which word is spelled correctly?", ["tomorrow", "tommorow", "tomorow", "tomorrowe"], 0, "Tomorrow has one m and two r's."),
    ("spelling", "Which word begins with a silent w?", ["write", "water", "window", "winter"], 0, "The w is silent in write."),
    ("spelling", "Choose the correct spelling.", ["begining", "beginning", "beggining", "begininng"], 1, "Beginning has a double n."),
    ("spelling", "Which word has a silent k?", ["knee", "kite", "king", "kitten"], 0, "The k is silent in knee."),
    ("reading", "Read: \"Ayan planted a seed. He watered it each day. Soon, a green shoot appeared.\" What did Ayan plant?", ["a seed", "a tree", "a flower", "a stone"], 0, "The first sentence says Ayan planted a seed."),
    ("reading", "Read: \"Ayan planted a seed. He watered it each day. Soon, a green shoot appeared.\" What did Ayan do each day?", ["He watered the seed.", "He picked the shoot.", "He moved the pot.", "He cut the seed."], 0, "The passage says he watered it each day."),
    ("reading", "Read: \"Ayan planted a seed. He watered it each day. Soon, a green shoot appeared.\" What appeared?", ["a green shoot", "a red flower", "a bird", "a new pot"], 0, "The final sentence says a green shoot appeared."),
]


def _official_questions():
    path = Path(__file__).with_name("extracted.txt")
    lines = path.read_text(encoding="utf-8", errors="replace").splitlines()
    blocks = []
    current_num = None
    ordinal = 0
    current = []
    for line in lines:
        m = re.match(r"^\s*(\d+)\.(?:\s+(.*)|\s*)$", line)
        if m and (m.group(2) is not None or line.rstrip().endswith(".")):
            if current_num is not None:
                blocks.append((current_num, " ".join(current)))
            ordinal += 1
            current_num = ordinal
            current = [m.group(2).strip()] if m.group(2) else []
        elif current_num is not None:
            current.append(line.strip())
    if current_num is not None:
        blocks.append((current_num, " ".join(current)))

    wanted = set(OFFICIAL_SPECS)
    found = {}
    for number, body in blocks:
        if number not in wanted or number in found:
            continue
        body = re.sub(r"CATSO ENGLISH.*|PAGE:\s*\d+|--- page \d+ ---", "", body, flags=re.I)
        matches = list(re.finditer(r"(?<!\w)([A-D])\)\s*(.*?)(?=\s+[A-D]\)\s*|$)", body, flags=re.I))
        if len(matches) < 4:
            continue
        prompt = body[:matches[0].start()].strip()
        options = [m.group(2).strip() for m in matches[:4]]
        if not prompt or len(options) != 4:
            continue
        topic, answer = OFFICIAL_SPECS[number]
        found[number] = {
            "id": f"G2-O{number:02d}", "topic": topic, "question": prompt,
            "options": options, "answer": answer,
            "explanation": f"The correct choice is {options[answer]}. Official question from the CATSO Grade 1–2 syllabus.", "source": "official",
        }
    missing = wanted - set(found)
    if missing:
        raise ValueError(f"Could not read Grade 2 official syllabus questions: {sorted(missing)}")
    return list(found.values())


def build_bank(base_questions, prep_questions):
    questions = _official_questions()
    questions.extend(dict(q, id=f"G2-N{i:03d}", source="new") for i, q in enumerate(base_questions, 1))
    start = len(base_questions) + 1
    questions.extend({"id": f"G2-N{i:03d}", "topic": topic, "question": prompt, "options": options,
                      "answer": answer, "explanation": explanation, "source": "new"}
                     for i, (topic, prompt, options, answer, explanation) in enumerate(NEW_ROWS, start))
    official_count = sum(q["source"] == "official" for q in questions)
    new_count = sum(q["source"] == "new" for q in questions)
    if len(questions) != 95 or official_count != 38 or new_count != 57:
        raise ValueError("grade2 bank totals must be 95 questions: 38 official and 57 new.")
    if len({q["id"] for q in questions}) != len(questions):
        raise ValueError("grade2 mock question IDs must be unique.")
    def identity(q):
        stem = re.sub(r"\s+", " ", q["question"]).strip().casefold()
        options = tuple(re.sub(r"\s+", " ", option).strip().casefold() for option in q["options"])
        return stem, options

    prepared = {identity(q) for q in prep_questions}
    if any(identity(q) in prepared for q in questions):
        raise ValueError("The mock bank must not repeat a full question from Preparation.")
    return questions
