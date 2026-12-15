import json

posts = json.load(open("labeled.json"))
correct = sum(1 for p in posts if p["label"] == p["my_label"])
print("Accuracy:", correct, "/", len(posts), "=", round(100 * correct / len(posts)), "%")

for p in posts:
    if p["label"] != p["my_label"]:
        print("AI said", p["label"], "| you said", p["my_label"], "|", p["text"][:70])
