import json
import os
import re

KNOWLEDGE_FILE = os.path.join(
    os.path.dirname(__file__),
    "knowledge_base.json"
)

# Words that should not influence matching
STOP_WORDS = {
    "the", "is", "a", "an", "in", "on", "at",
    "to", "of", "and", "or", "how", "what",
    "can", "i", "my", "do", "does", "you",
    "your", "me", "for", "about", "please"
}


def load_knowledge():
    if not os.path.exists(KNOWLEDGE_FILE):
        return []

    with open(KNOWLEDGE_FILE, "r") as file:
        return json.load(file)


def clean_text(text):
    text = text.lower()
    text = re.sub(r"[^a-z0-9\s]", "", text)

    words = text.split()

    return [
        word for word in words
        if word not in STOP_WORDS
    ]


def get_answer(question):

    knowledge = load_knowledge()

    question_words = set(clean_text(question))

    # Reject questions without meaningful words
    if not question_words:
        return "Sorry, I could not find an answer in the campus knowledge base."

    best_answer = None
    highest_score = 0

    for item in knowledge:

        content = item["question"] + " " + item["answer"]

        content_words = set(clean_text(content))

        score = len(question_words.intersection(content_words))

        if score > highest_score:
            highest_score = score
            best_answer = item["answer"]

    # Require at least two matching words
    if best_answer is None or highest_score < 2:
        return "Sorry, I could not find an answer in the campus knowledge base."

    return best_answer