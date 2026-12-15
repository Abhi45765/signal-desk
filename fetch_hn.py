import requests, json
import html, re

def clean(text):
    text = html.unescape(text)
    return re.sub(r"<[^>]+>", " ", text).strip()

url = "https://hn.algolia.com/api/v1/search"
params = {"query": "datadog bill", "tags": "comment", "hitsPerPage": 50}
data = requests.get(url, params=params).json()

posts = []
for hit in data["hits"]:
    posts.append({
        "id": hit["objectID"],
        "author": hit["author"],
        "date": hit["created_at"],
        "text": clean(hit.get("comment_text") or ""),
        "link": f"https://news.ycombinator.com/item?id={hit['objectID']}",
    })

json.dump(posts, open("posts.json", "w"), indent=2)
print(len(posts), "posts saved")
print(posts[0]["text"][:300])