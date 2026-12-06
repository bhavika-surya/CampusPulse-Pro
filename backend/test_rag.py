from backend.services.rag_engine import search_knowledge

knowledge_base = [
    "Students can contact the IT department for Wi-Fi problems.",
    "The library is open from 9 AM to 5 PM.",
    "Maintenance requests can be submitted to the campus office."
]

question = "Where can I report a Wi-Fi problem?"

results = search_knowledge(question, knowledge_base)

print("Search Results:")

for result in results:
    print(result)