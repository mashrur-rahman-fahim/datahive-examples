"""DataHive quickstart: create a Facebook scraping job, wait, read every item.
Set DATAHIVE_API_KEY first (create one at https://datahive.mashrurrahman.com/dashboard/api-keys)."""
import os, time, requests

BASE = "https://datahive-api.mashrurrahman.com/api/v1"
HEADERS = {"Authorization": f"Bearer {os.environ['DATAHIVE_API_KEY']}"}

# Create a job
job = requests.post(f"{BASE}/jobs", headers=HEADERS, json={
    "kind": "profile_posts",
    "params": {"url": "https://www.facebook.com/DailyProthomAlo"},
    "max_items": 50,
}).json()
if job.get("error"):  # every job has "error": null; an HTTP error has an error object
    raise SystemExit(f"{job['error']['code']}: {job['error']['message']}")

# Poll until it finishes
while job["status"] in ("queued", "running"):
    time.sleep(3)
    job = requests.get(f"{BASE}/jobs/{job['id']}", headers=HEADERS).json()

# Read every item (cursor pagination)
items, cursor = [], None
while True:
    params = {"limit": 500, **({"cursor": cursor} if cursor else {})}
    page = requests.get(f"{BASE}/jobs/{job['id']}/items", headers=HEADERS, params=params).json()
    items += [i["data"] for i in page["data"]]
    if not page["has_more"]:
        break
    cursor = page["next_cursor"]

print(job["status"], len(items), "items,", job["credits_charged"], "credits")
