from backend.services.duplicate_detector import is_duplicate

existing_issues = [
    {
        "title": "Wi-Fi not working",
        "description": "Internet is not working in Block A"
    }
]

new_issue = {
    "title": "Wi-Fi not working",
    "description": "Internet is not working in Block A"
}

result = is_duplicate(new_issue, existing_issues)

print("Is this a duplicate?", result)