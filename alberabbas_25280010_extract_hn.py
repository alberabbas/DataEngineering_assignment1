# alberabbas 25280010
import json
import time
from pathlib import Path
from typing import Any

HN_ENDPOINTS = ("topstories", "newstories")
HN_KEYWORDS = [
    "renewable", "solar", "wind", "carbon", "emissions", "sustainability",
    "clean energy", "green energy", "carbon market", "cap and trade",
    "sustainable tech", "cleantech", "ESG", "net zero", "renewable energy",
]
HN_MAX_STORY_IDS=200
HN_RATE_DELAY = 0.05


def _fetch_filtered_stories(endpoint: str) -> list[dict[str, Any]]:
    import requests

    base="https://hacker-news.firebaseio.com/v0"
    r = requests.get(f"{base}/{endpoint}.json", timeout=10)
    r.raise_for_status()
    story_ids = r.json()[:HN_MAX_STORY_IDS]
    keywords_lower=[k.lower() for k in HN_KEYWORDS]
    results = []
    # print("DEBUG fetch_stories endpoint", endpoint, "ids", len(story_ids))
    for sid in story_ids:
        try:
            r = requests.get(f"{base}/item/{sid}.json", timeout=10)
            r.raise_for_status()
            item = r.json()
            if not item or item.get("type") != "story":
                continue
            title = (item.get("title") or "").lower()
            if not any(kw in title for kw in keywords_lower):
                continue
            results.append({
                "id": item.get("id"),
                "title": item.get("title"),
                "url": item.get("url"),
                "score": item.get("score", 0),
                "time": item.get("time"),
                "descendants": item.get("descendants", 0),
                "by": item.get("by"),
                "type": item.get("type"),
            })
        except Exception:
            continue
        time.sleep(HN_RATE_DELAY)
    # print("DEBUG filtered count", len(results))
    return results


def extract_api() -> dict[str, list[dict[str, Any]]]:
    top = _fetch_filtered_stories(HN_ENDPOINTS[0])
    new = _fetch_filtered_stories(HN_ENDPOINTS[1])
    return {"top_stories": top, "new_stories": new}


def load_data(data: dict[str, list[dict[str, Any]]], base_path: str | Path) -> None:
    base_path = Path(base_path)
    base_path.mkdir(parents=True, exist_ok=True)
    for key, stories in data.items():
        out_file = base_path / f"{key}.json"
        with open(out_file, "w", encoding="utf-8") as f:
            json.dump(stories, f, indent=2, ensure_ascii=False)
    # print("DEBUG saved hn json files")
