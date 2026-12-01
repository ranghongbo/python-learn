# day28.py
import json

with open("city.json", "r", encoding="utf-8") as f:
    data = json.load(f)

print(data)
print(data["city"])

bad = '{"name": "wang", "city": "汉川"'

try:
    data2 = json.loads(bad)
except json.JSONDecodeError:
    print("json is broken")