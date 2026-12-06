from difflib import SequenceMatcher
import re


# Main campus issue keywords and their variations
PRIMARY_KEYWORDS = {
    "AC": ["ac", "air conditioner", "air conditioning"],
    "Projector": ["projector", "projectors"],
    "Fan": ["fan", "fans"],
    "Wi-Fi": ["wifi", "wi-fi", "wireless"],
    "Internet": ["internet"],
    "Computer": ["computer", "computers", "pc"],
    "Water Cooler": ["water cooler", "water coolers"],
    "Water Supply": ["water supply", "water leakage", "water leak"],
    "Light": ["light", "lights", "bulb", "bulbs"],
    "Electricity": ["electricity", "power failure", "power cut"],
    "Furniture": ["furniture", "bench", "chair", "desk"],
    "Door": ["door", "doors"],
    "Window": ["window", "windows"],
    "Toilet": ["toilet", "washroom", "restroom"],
    "Cleanliness": ["garbage", "dustbin", "waste", "cleaning"]
}


def clean_text(text):
    text = str(text).lower()
    text = re.sub(r"[^a-z0-9\s-]", " ", text)
    return " ".join(text.split())


def find_primary_keyword(text):
    text = clean_text(text)

    for keyword, variations in PRIMARY_KEYWORDS.items():
        for variation in variations:
            pattern = r"(?<!\w)" + re.escape(variation) + r"(?!\w)"

            if re.search(pattern, text):
                return keyword

    return None


def calculate_similarity(text1, text2):
    text1 = clean_text(text1)
    text2 = clean_text(text2)

    return SequenceMatcher(None, text1, text2).ratio()


def detect_duplicate(new_issue, existing_issues):

    new_title = new_issue.get("title", "")
    new_description = new_issue.get("description", "")
    new_location = clean_text(new_issue.get("location", ""))

    new_text = new_title + " " + new_description

    new_keyword = find_primary_keyword(new_text)

    for old_issue in existing_issues:

        old_title = old_issue.get("title", "")
        old_description = old_issue.get("description", "")
        old_location = clean_text(old_issue.get("location", ""))

        old_text = old_title + " " + old_description

        old_keyword = find_primary_keyword(old_text)

        # Different primary keywords mean different issues
        if new_keyword and old_keyword and new_keyword != old_keyword:
            continue

        # Location must match
        if new_location != old_location:
            continue

        # Compare issue descriptions
        similarity = calculate_similarity(new_text, old_text)

        # If primary keywords match, use a lower similarity threshold
        if new_keyword and old_keyword:
            is_similar = similarity >= 0.40

        # If primary keywords are unavailable, use stricter matching
        else:
            is_similar = similarity >= 0.80

        if is_similar:

            return {
                "duplicate": True,
                "similar_issue_id": old_issue.get("id"),
                "similar_issue_title": old_title,
                "message": "A similar campus issue already exists."
            }

    return {
        "duplicate": False,
        "similar_issue_id": None,
        "similar_issue_title": None,
        "message": "No similar issue found."
    }