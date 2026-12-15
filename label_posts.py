import requests, json, os, time

API_KEY = os.environ["GROQ_API_KEY"]
URL = "https://api.groq.com/openai/v1/chat/completions"

PROMPT = """You find sales leads for SigNoz, a cheaper open-source Datadog alternative.
Label this Hacker News comment with exactly one label.

Rules, check in this order:
1. noise: the author is promoting or announcing their OWN product (e.g. "Show HN", "I built"),
   OR is only asking about or quoting an article with no cost pain of their own, OR it's off-topic.
2. buyer: the author describes THEIR OWN team's CURRENT situation AND shows intent:
   willing to spend, choosing or evaluating tools now, planning to switch, or trying to get ahead of costs.
3. pain: complains about observability or Datadog cost in general, from a past job, or as a side remark,
   without current intent to act.

Reply only with JSON like {"label": "buyer", "reason": "one short sentence"}

Comment: """

posts = json.load(open("truth.json"))
labeled = []

for post in posts[:10]:
    body = {
        "model":"openai/gpt-oss-120b",
        "messages": [{"role": "user", "content": PROMPT + post["text"][:1500]}],
        "response_format": {"type": "json_object"},
    }
    r = requests.post(URL, json=body, headers={"Authorization": "Bearer " + API_KEY})
    if r.status_code != 200:
        print(r.status_code, r.text)
        break
    answer = json.loads(r.json()["choices"][0]["message"]["content"])
    post["label"] = answer["label"]
    post["reason"] = answer["reason"]
    labeled.append(post)
    print(answer["label"].upper(), "|", post["text"][:80])
    time.sleep(2)

json.dump(labeled, open("labeled.json", "w"), indent=2)
print("Saved", len(labeled), "labeled posts")

