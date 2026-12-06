"""Grade 4 mock bank: official syllabus items plus new syllabus-skill practice."""
import re
from pathlib import Path

OFFICIAL_SPECS = {}
def _add(topic, numbers, answers):
    for number, answer in zip(numbers, answers):
        OFFICIAL_SPECS[number] = (topic, answer)

_add("nouns", range(1, 13), [1, 0, 1, 2, 2, 1, 2, 3, 1, 0, 2, 1])
_add("plurals", [16, 18, 19, 20, 21, 22], [1, 1, 1, 0, 1, 1])
_add("pronouns", [31, 32, 33, 34, 35, 37], [1, 0, 2, 2, 1, 0])
_add("verbs", range(46, 55), [1, 1, 1, 0, 2, 1, 0, 2, 1])
_add("adjectives", [76, 77, 78, 79, 81, 82], [1, 2, 0, 2, 1, 2])
_add("adverbs", range(91, 97), [3, 1, 2, 1, 2, 3])
_add("articles", [103, 104, 105, 106], [1, 0, 2, 0])
_add("prepositions", [120, 121, 123, 124, 125], [0, 1, 1, 1, 1])
_add("sentences", [137, 139, 140, 149], [0, 0, 1, 1])
_add("punctuation", [141, 142, 144, 148], [1, 0, 1, 0])
_add("vocabulary", [154, 160, 161, 162, 163], [1, 2, 1, 2, 0])
_add("spelling", [166, 167, 169, 171, 172], [1, 0, 1, 1, 0])
# topic, prompt, four choices, correct choice index, brief explanation
NEW_ROWS = [
    ("nouns", "Which word is an abstract noun?", ["honesty", "pencil", "teacher", "garden"], 0, "Honesty is an idea or quality, not something physical."),
    ("nouns", "Which group word completes the sentence? A _____ of birds flew south.", ["flock", "pack", "bunch", "pride"], 0, "A flock is a group of birds."),
    ("nouns", "Choose the material noun from these words.", ["silver", "ring", "hand", "beauty"], 0, "Silver is a material from which things can be made."),
    ("nouns", "Which is the feminine form of \"nephew\"?", ["niece", "aunt", "sister", "mother"], 0, "The feminine form of nephew is niece."),
    ("nouns", "Which word names something that can be counted?", ["rice", "water", "coin", "sugar"], 2, "Coins can be counted: one coin, two coins."),
    ("nouns", "Which word is a proper noun?", ["river", "Lahore", "country", "mountain"], 1, "Lahore is the name of a particular city."),
    ("plurals", "Complete the plural pair: one wolf, two _____.", ["wolfs", "wolves", "wolfes", "wolvs"], 1, "Wolf changes to wolves."),
    ("plurals", "Choose the plural of \"woman\".", ["womans", "women", "womens", "womanes"], 1, "The irregular plural of woman is women."),
    ("plurals", "What is the plural of \"shelf\"?", ["shelfs", "shelves", "shelfes", "shelvs"], 1, "Many nouns ending in f change to ves: shelf, shelves."),
    ("plurals", "Choose the correct plural: one tomato, two _____.", ["tomatos", "tomatoes", "tomaties", "tomatoies"], 1, "Tomato usually takes -es: tomatoes."),
    ("pronouns", "The books belong to Amina and me. They are _____.", ["ours", "our", "us", "ourselves"], 0, "Ours is the possessive pronoun that replaces the noun phrase."),
    ("pronouns", "_____ of these two roads leads to the museum?", ["Which", "Who", "Whom", "Whose"], 0, "Which asks about a choice among things."),
    ("pronouns", "The player _____ scored the goal received a medal.", ["who", "which", "whose", "whom"], 0, "Who refers to the person doing the action."),
    ("pronouns", "The children made the cards by _____.", ["themselves", "theirselves", "them", "their"], 0, "Themselves is the correct reflexive pronoun for the children."),
    ("verbs", "Yesterday, Sara _____ a letter to her cousin.", ["write", "wrote", "written", "writes"], 1, "Wrote is the simple past of write."),
    ("verbs", "Every evening, the lights _____ on at six.", ["come", "comes", "came", "coming"], 0, "Lights is plural, so the present-tense verb is come."),
    ("verbs", "At this moment, the students _____ quietly.", ["read", "are reading", "reads", "was reading"], 1, "Are reading describes an action happening now with a plural subject."),
    ("verbs", "Last week, we _____ the science museum.", ["visit", "visits", "visited", "visiting"], 2, "Visited is the past-tense form."),
    ("verbs", "The baby has _____ asleep.", ["fall", "fell", "fallen", "falling"], 2, "The past participle after has is fallen."),
    ("verbs", "My brother _____ football on Saturdays.", ["play", "plays", "played", "playing"], 1, "A singular subject in the simple present takes plays."),
    ("adjectives", "Choose the comparative form of \"careful\".", ["carefulest", "more careful", "most careful", "carefuller"], 1, "Longer adjectives usually form the comparative with more."),
    ("adjectives", "Which is the superlative form of \"good\"?", ["gooder", "better", "best", "more good"], 2, "Best is the superlative form of good."),
    ("adjectives", "In \"The narrow path crossed the field,\" which word describes the path?", ["crossed", "narrow", "field", "the"], 1, "Narrow describes the path, so it is an adjective."),
    ("adjectives", "Choose the correct comparison: This bag is _____ than that one.", ["heavy", "heavier", "heaviest", "most heavy"], 1, "Than signals a comparison between two bags."),
    ("adverbs", "Which word tells how the singer performed? She sang _____.", ["sweetly", "song", "sweet", "sing"], 0, "Sweetly tells how she sang."),
    ("adverbs", "Which is an adverb of time?", ["outside", "carefully", "soon", "often"], 2, "Soon tells when something will happen."),
    ("adverbs", "In \"The children waited patiently,\" which word is the adverb?", ["children", "waited", "patiently", "the"], 2, "Patiently tells how the children waited."),
    ("adverbs", "Which word tells where the kitten hid? It hid _____.", ["quietly", "yesterday", "nearby", "always"], 2, "Nearby tells the place where it hid."),
    ("articles", "We saw _____ one-eyed cat outside.", ["a", "an", "the", "some"], 0, "One begins with a /w/ consonant sound, so a is correct."),
    ("articles", "She packed _____ orange and _____ sandwich.", ["an / a", "a / an", "the / an", "an / an"], 0, "Orange begins with a vowel sound; sandwich begins with a consonant sound."),
    ("articles", "_____ Pacific Ocean is very large.", ["A", "An", "The", "Any"], 2, "Names of oceans commonly take the."),
    ("articles", "There is _____ university near our school.", ["a", "an", "the", "some"], 0, "University begins with a /y/ consonant sound, so a is used."),
    ("articles", "He ate _____ apple after lunch.", ["a", "an", "the", "many"], 1, "Apple begins with a vowel sound, so an is used."),
    ("articles", "We visited _____ old fort beside the river.", ["a", "an", "the", "those"], 1, "Old begins with a vowel sound, so an is correct here."),
    ("prepositions", "The picture hangs _____ the fireplace.", ["above", "between", "through", "during"], 0, "Above shows the picture is higher than the fireplace."),
    ("prepositions", "The path goes _____ the two gardens.", ["among", "between", "inside", "during"], 1, "Between is used for the space separating two things."),
    ("prepositions", "We have lived here _____ 2022.", ["for", "since", "during", "by"], 1, "Since is used with a starting point in time."),
    ("prepositions", "The children walked _____ the bridge to reach the park.", ["across", "among", "during", "beside"], 0, "Across shows movement from one side to the other."),
    ("prepositions", "The train will arrive _____ ten minutes.", ["at", "on", "in", "between"], 2, "In ten minutes means after that amount of time."),
    ("conjunctions", "I took an umbrella _____ the sky looked cloudy.", ["because", "but", "or", "although"], 0, "Because gives the reason for taking an umbrella."),
    ("conjunctions", "Would you like tea _____ juice?", ["but", "or", "because", "so"], 1, "Or joins alternatives."),
    ("conjunctions", "The road was busy, _____ we waited before crossing.", ["so", "although", "or", "unless"], 0, "So introduces the result."),
    ("conjunctions", "Mariam wanted to play, _____ she had finished her homework first.", ["but", "because", "or", "so"], 0, "But shows a contrast between wanting to play and finishing work first."),
    ("conjunctions", "We stayed indoors _____ it was raining.", ["because", "and", "or", "but"], 0, "Because introduces the reason we stayed inside."),
    ("conjunctions", "You may use a pencil _____ a blue pen.", ["or", "because", "although", "so"], 0, "Or connects two choices."),
    ("conjunctions", "The team practised hard _____ it wanted to improve.", ["because", "but", "or", "although"], 0, "Because gives the team's reason for practising."),
    ("conjunctions", "The shop was small _____ it had many useful things.", ["but", "so", "because", "or"], 0, "But connects contrasting ideas."),
    ("conjunctions", "I will call you _____ I reach home.", ["when", "unless", "although", "but"], 0, "When tells the time the call will happen."),
    ("conjunctions", "Hurry up, _____ we will miss the bus.", ["or", "because", "although", "and"], 0, "Or expresses the result if we do not hurry."),
    ("sentences", "Which sentence is declarative?", ["The library closes at five.", "Where is the library?", "Please close the door.", "What a quiet place!"], 0, "It makes a statement, so it is declarative."),
    ("sentences", "Choose the complete sentence.", ["After the long match", "The players celebrated their victory.", "Because the rain stopped", "Running across the field"], 1, "It expresses a complete thought with a subject and predicate."),
    ("sentences", "Which part is the subject in \"The bright stars filled the sky\"?", ["The bright stars", "filled", "the sky", "bright"], 0, "The bright stars tells who or what the sentence is about."),
    ("sentences", "Which part is the predicate in \"Our class planted flowers\"?", ["Our class", "planted flowers", "flowers", "class planted"], 1, "Planted flowers tells what the subject did."),
    ("sentences", "Which sentence is an imperative?", ["Please carry the books carefully.", "The books are heavy.", "Are these your books?", "What a tall shelf!"], 0, "It gives a polite instruction."),
    ("punctuation", "Choose the correctly punctuated greeting.", ["Good morning, Aisha!", "Good morning Aisha", "Good morning? Aisha!", "Good, morning Aisha."], 0, "The greeting uses a comma and an exclamation mark appropriately."),
    ("punctuation", "Which sentence shows possession by one girl?", ["The girls bag is blue.", "The girl's bag is blue.", "The girls' bag is blue.", "The girl bag's is blue."], 1, "A singular owner takes apostrophe-s: girl's."),
    ("punctuation", "Which sentence uses quotation marks correctly?", ["Mina said, \"I am ready.\"", "Mina said \"I am ready.", "\"Mina said, I am ready.\"", "Mina said, I am \"ready.\""], 0, "The exact spoken words are enclosed in quotation marks."),
    ("punctuation", "Which word needs a capital letter? We travelled to _____ in April.", ["travelled", "to", "paris", "in"], 2, "Paris is the name of a city and needs a capital."),
    ("vocabulary", "Which word is closest in meaning to \"cautious\"?", ["careful", "careless", "noisy", "sleepy"], 0, "Cautious means careful."),
    ("vocabulary", "Which pair are antonyms?", ["ancient – modern", "silent – quiet", "begin – start", "tiny – small"], 0, "Ancient and modern have opposite meanings."),
    ("vocabulary", "Choose the antonym for \"scarce\".", ["rare", "plentiful", "little", "few"], 1, "Plentiful means available in a large amount."),
    ("vocabulary", "Which word is closest in meaning to \"assist\"?", ["help", "hinder", "hide", "leave"], 0, "Assist means help."),
    ("vocabulary", "Which word is the opposite of \"include\"?", ["contain", "exclude", "add", "involve"], 1, "Exclude means leave out, the opposite of include."),
    ("spelling", "Choose the correctly spelled word.", ["necessary", "neccessary", "necesary", "nessesary"], 0, "Necessary has one c and two s's."),
    ("spelling", "Choose the correct word: The _____ is shining brightly.", ["son", "sun", "sunn", "sone"], 1, "Sun names the star that shines in the daytime."),
    ("spelling", "Choose the correct spelling.", ["accommodation", "acommodation", "accomodation", "accommadation"], 0, "Accommodation has double c and double m."),
    ("spelling", "Fill in the blank: _____ books are on the desk.", ["Their", "There", "They're", "Thier"], 0, "Their shows that the books belong to them."),
    ("spelling", "Choose the correctly spelled word.", ["beginning", "begining", "beggining", "begininng"], 0, "Beginning has a double n after the i."),
    ("reading", "Read: \"Nadia noticed that the school garden was dry. Her class collected rainwater in clean containers and used it for the plants. They put labels on each container so no one would drink the water.\" Why did the class collect rainwater?", ["The garden was dry.", "The containers were broken.", "The class wanted to wash the labels.", "The plants had too much water."], 0, "The first sentence says the garden was dry."),
    ("reading", "In the passage about Nadia's garden, what did the class use to water the plants?", ["rainwater", "sea water", "milk", "juice"], 0, "The passage says the class collected and used rainwater."),
    ("reading", "Why did the class put labels on the containers?", ["So nobody would drink the water.", "To make the plants grow faster.", "To keep the garden dry.", "So they could sell the containers."], 0, "The passage says the labels warned people not to drink the water."),
    ("reading", "What can you infer about the class?", ["They were careful about using the water.", "They did not like plants.", "They wasted the rainwater.", "They forgot where the garden was."], 0, "Collecting and labelling the water shows care and planning."),
    ("reading", "What does \"containers\" mean in the passage?", ["things used to hold something", "small garden plants", "printed labels", "rainy days"], 0, "Containers are objects that hold the collected water."),
    ("reading", "Read: \"Bilal borrowed a book about birds. He read one chapter each evening and wrote new words in a notebook. On Friday, he told his sister three facts about eagles.\" What was Bilal's book about?", ["birds", "plants", "space", "sports"], 0, "The first sentence says the book was about birds."),
    ("reading", "When did Bilal read a chapter?", ["each evening", "each morning", "only Friday", "at lunchtime"], 0, "He read one chapter each evening."),
    ("reading", "Where did Bilal write new words?", ["in a notebook", "on the wall", "in the bookshop", "on a map"], 0, "The passage says he wrote new words in a notebook."),
    ("reading", "What did Bilal tell his sister?", ["three facts about eagles", "a story about a tiger", "the name of his teacher", "how to draw a map"], 0, "The last sentence says he shared three facts about eagles."),
    ("reading", "What does \"borrowed\" mean in the passage?", ["took for a time and planned to return", "bought forever", "lost by mistake", "gave away"], 0, "Borrowed means used something temporarily and will return it."),
]


def _official_questions():
    path = Path(__file__).with_name("english-syllabus-3-4.txt")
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

    found = {}
    for number, body in blocks:
        if number not in OFFICIAL_SPECS or number in found:
            continue
        body = re.sub(r"CATSO ENGLISH.*|PAGE:\s*\d+|--- PAGE \d+ ---", "", body, flags=re.I)
        matches = list(re.finditer(r"(?<!\w)([A-D])\)\s*(.*?)(?=\s+[A-D]\)\s*|$)", body, flags=re.I))
        if len(matches) < 4:
            continue
        prompt = body[:matches[0].start()].strip()
        options = [m.group(2).strip() for m in matches[:4]]
        if not prompt:
            continue
        topic, answer = OFFICIAL_SPECS[number]
        found[number] = {
            "id": f"G4-O{number:03d}", "topic": topic, "question": prompt,
            "options": options, "answer": answer,
            "explanation": f"The correct choice is {options[answer]}. Official question from the CATSO Grade 3–4 syllabus.", "source": "official",
        }
    missing = set(OFFICIAL_SPECS) - set(found)
    if missing:
        raise ValueError(f"Could not read Grade 4 official syllabus questions: {sorted(missing)}")
    return list(found.values())


def build_bank(base_questions, prep_questions):
    questions = _official_questions()
    questions.extend(dict(q, id=f"G4-N{i:03d}", source="new") for i, q in enumerate(base_questions, 1))
    start = len(base_questions) + 1
    questions.extend({"id": f"G4-N{i:03d}", "topic": topic, "question": prompt, "options": options,
                      "answer": answer, "explanation": explanation, "source": "new"}
                     for i, (topic, prompt, options, answer, explanation) in enumerate(NEW_ROWS, start))
    official_count = sum(q["source"] == "official" for q in questions)
    new_count = sum(q["source"] == "new" for q in questions)
    if len(questions) != 180 or official_count != 72 or new_count != 108:
        raise ValueError("grade4 bank totals must be 180 questions: 72 official and 108 new.")
    if len({q["id"] for q in questions}) != len(questions):
        raise ValueError("grade4 mock question IDs must be unique.")
    def identity(q):
        stem = re.sub(r"\s+", " ", q["question"]).strip().casefold()
        options = tuple(re.sub(r"\s+", " ", option).strip().casefold() for option in q["options"])
        return stem, options

    prepared = {identity(q) for q in prep_questions}
    if any(identity(q) in prepared for q in questions):
        raise ValueError("The mock bank must not repeat a full question from Preparation.")
    return questions
