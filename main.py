from fastapi import FastAPI, Query
import requests

app = FastAPI(
    title="Feeda AI Hub Live",
    version="1.0.0",
    description="Intent-based search for Feeda apps, GPTs, and agents"
)

AGENTS_URL = "https://feeda.com/wp-json/getfeedaagents/v1/get-feeda-agents"
APPS_URL = "https://feeda.com/wp-json/getfeedaapps/v1/get-feeda-apps"
GPTS_URL = "https://feeda.com/wp-json/getfeedagpts/v1/get-feeda-gpts?secret_key=dd8471a4cf42525aed264834254e0f8d"

CATEGORIES = [
    "food", "music", "fashion", "travel", "real estate",
    "sports", "crypto", "health", "fitness",
    "education", "entertainment", "shopping", "utilities"
]

TYPES = ["apps", "gpts", "agents"]


@app.get("/search")
def search(query: str = Query(..., description="Example: travel agents, music apps")):
    words = query.lower().split()

    category = next((w for w in words if w in CATEGORIES), None)
    type_filter = next((w for w in words if w in TYPES), None)

    if not category or not type_filter:
        return {
            "message": "Please use format like: 'travel agents', 'music apps', 'crypto gpts'"
        }

    try:
        data = (
            requests.get(AGENTS_URL).json() if type_filter == "agents" else
            requests.get(APPS_URL).json() if type_filter == "apps" else
            requests.get(GPTS_URL).json()
        )
    except:
        data = []

    def filter_exact_category(items, title_key, text_key, category_key):
        results = []
        for item in items:
            item_categories = [c.lower() for c in item.get(category_key, [])]

            if category not in item_categories:
                continue

            results.append({
                "title": item.get(title_key, ""),
                "short_text": item.get(text_key, ""),
                "image": item.get("image") or item.get("gpt_logo_image", ""),
                "category": [category.capitalize()],
                "site_url": item.get("gpt_site_url")
            })
        return results

    if type_filter == "agents":
        return {
            "agents": filter_exact_category(
                data, "title", "short_text", "category"
            )
        }

    if type_filter == "apps":
        return {
            "apps": filter_exact_category(
                data, "title", "short_text", "category"
            )
        }

    if type_filter == "gpts":
        return {
            "gpts": filter_exact_category(
                data, "gpt_title", "gpt_descp", "gpts_category"
            )
        }


@app.get("/health")
def health():
    return {"status": "ok"}
