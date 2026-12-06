# ==========================================
# CAMPUSPULSE PRO
# AI ISSUE CLASSIFICATION ENGINE
# ==========================================


def classify_issue(title, description):

    # Combine title and description
    text = (title + " " + description).lower()

    # Define issue categories
    categories = {
        "Technical": [
            "wifi", "internet", "computer",
            "network", "projector", "software"
        ],

        "Infrastructure": [
            "classroom", "building", "wall",
            "ceiling", "furniture", "bench"
        ],

        "Maintenance": [
            "repair", "broken", "electricity",
            "fan", "light", "water cooler"
        ],

        "Cleanliness": [
            "garbage", "dirty", "dust",
            "toilet", "cleaning", "waste"
        ]
    }

    # Identify category
    category = "Other"

    for name, keywords in categories.items():

        for word in keywords:

            if word in text:
                category = name
                break

        if category != "Other":
            break

    # Identify priority
    high_priority = [
        "urgent", "emergency", "not working",
        "danger", "power failure"
    ]

    medium_priority = [
        "problem", "issue", "repair",
        "damaged", "broken"
    ]

    priority = "Low"

    for word in high_priority:

        if word in text:
            priority = "High"
            break

    if priority == "Low":

        for word in medium_priority:

            if word in text:
                priority = "Medium"
                break

    # Return results
    return {
        "category": category,
        "priority": priority
    }