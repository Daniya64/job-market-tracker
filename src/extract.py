
import os
import json
import requests
from dotenv import load_dotenv

load_dotenv()

APP_ID = os.getenv("ADZUNA_ID")
APP_KEY = os.getenv("ADZUNA_KEY")

url = "https://api.adzuna.com/v1/api/jobs/in/search/1"

params = {
    "app_id": APP_ID,
    "app_key": APP_KEY,
    "what": "data analyst",
    "results_per_page": 10,
}

response = requests.get(url, params=params, timeout=30)

print("Status code:", response.status_code)

data = response.json()

print("Total jobs found:", data.get("count"))

os.makedirs("data/raw", exist_ok=True)

with open("data/raw/sample.json", "w") as f:
    json.dump(data, f, indent=2)

print(json.dumps(data["results"][0], indent=2))
