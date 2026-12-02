# day29.py
import json
config = {
    "hospital": "新河卫生院",
    "patients": [
        {"name": "wang", "score": 8},
        {"name": "li", "score": 4},
        {"name": "zhang", "score": 2},
    ],
}
with open("config.json", "w", encoding="utf-8") as f:
    json.dump(config, f, ensure_ascii=False, indent=2)
with open("config.json", "r", encoding="utf-8") as f:
    data = json.load(f)
for p in data["patients"]:
    print(p["name"], p["score"])

total = 0
for p in data["patients"]:
    total = total + p["score"]

avg = total/ len(data["patients"])
print("avg:", avg)

report = {
    "hospital": data["hospital"],
    "count": len(data["patients"]),
    "avg_score": round(avg, 2),
    }

with open("report.json", "w", encoding="utf-8") as f:
    json.dump(report, f, ensure_ascii=False,indent=2)
print("saved")