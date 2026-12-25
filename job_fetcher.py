
import json
import urllib.request
import urllib.parse
import xml.etree.ElementTree as ET
from datetime import datetime, timezone
from pathlib import Path
import hashlib

BASE_DIR = Path(__file__).resolve().parent
JOBS_FILE = BASE_DIR / "jobs.json"

FEEDS = [
    ("Central Government", "government recruitment jobs India"),
    ("State Government", "state government jobs recruitment India"),
    ("Railway Jobs", "Indian railway recruitment jobs"),
    ("Banking Jobs", "bank recruitment jobs India"),
    ("Defence Jobs", "Indian defence recruitment jobs"),
    ("Teaching Jobs", "teacher recruitment jobs India"),
    ("Private Jobs", "private company hiring India"),
    ("IT Jobs", "IT software jobs hiring India"),
    ("Hospital & Healthcare", "hospital healthcare jobs India"),
    ("Hotel & Hospitality", "hotel hospitality jobs India"),
    ("Work From Home", "work from home jobs India"),
    ("Internship", "internship opportunities India"),
    ("Apprenticeship", "apprenticeship recruitment India"),
]

def load_existing():
    if JOBS_FILE.exists():
        try:
            data = json.loads(JOBS_FILE.read_text(encoding="utf-8"))
            return data if isinstance(data, list) else []
        except Exception:
            return []
    return []

def get_text(element, name):
    item = element.find(name)
    return item.text.strip() if item is not None and item.text else ""

def fetch_feed(category, query):
    url = (
        "https://news.google.com/rss/search?q="
        + urllib.parse.quote(query)
        + "&hl=en-IN&gl=IN&ceid=IN:en"
    )

    request = urllib.request.Request(
        url, headers={"User-Agent": "Mozilla/5.0"}
    )

    with urllib.request.urlopen(request, timeout=25) as response:
        root = ET.fromstring(response.read())

    results = []

    for item in root.findall(".//item"):
        title = get_text(item, "title")
        link = get_text(item, "link")
        pub_date = get_text(item, "pubDate")

        if not title or not link:
            continue

        job_id = hashlib.sha256(link.encode()).hexdigest()

        results.append({
            "id": job_id,
            "title": title,
            "organization": "",
            "category": category,
            "qualification": "Official notification में जाँचें",
            "last_date": "",
            "apply_link": "",
            "source_url": link,
            "published_date": pub_date,
            "verification_status": "Unverified - Check Official Notice"
        })

    return results

def main():
    jobs = load_existing()
    known_ids = {job.get("id") for job in jobs}
    added = 0

    for category, query in FEEDS:
        try:
            results = fetch_feed(category, query)

            for job in results:
                if job["id"] not in known_ids:
                    jobs.append(job)
                    known_ids.add(job["id"])
                    added += 1

            print("Completed:", category)

        except Exception as error:
            print("Skipped:", category, "-", error)

    JOBS_FILE.write_text(
        json.dumps(jobs, ensure_ascii=False, indent=2),
        encoding="utf-8"
    )

    print("New job-news leads:", added)
    print("Total records:", len(jobs))
    print("Updated jobs.json")

if __name__ == "__main__":
    main()
