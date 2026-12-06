from backend.services.classifier import classify_issue

result = classify_issue(
    "Wi-Fi not working",
    "Internet is not working in Block A. This is urgent."
)

print(result)