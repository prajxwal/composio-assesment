"""
Stage 1: Composio Catalog Sweep
Queries the Composio v3.1 API for each of the 100 apps.
Uses fuzzy slug matching via the search endpoint, then fetches toolkit details.
Outputs composio_hits.json and composio_misses.json into data/.
"""
import os
import sys
import json
import time
import requests
from pathlib import Path

# Ensure src is in sys.path
BASE_DIR = Path(__file__).resolve().parent.parent
SRC_DIR = BASE_DIR / "src"
DATA_DIR = BASE_DIR / "data"
DATA_DIR.mkdir(exist_ok=True)
sys.path.insert(0, str(SRC_DIR))

from apps_list import APPS

# Load environment variables
API_KEY = os.getenv("COMPOSIO_API_KEY")
if not API_KEY:
    # Try loading from .env if present
    env_file = BASE_DIR / ".env"
    if env_file.exists():
        with open(env_file, "r", encoding="utf-8") as f:
            for line in f:
                line = line.strip()
                if line.startswith("COMPOSIO_API_KEY="):
                    API_KEY = line.split("=", 1)[1].strip().strip('"').strip("'")
                    break

if not API_KEY:
    print("[!] ERROR: COMPOSIO_API_KEY environment variable is not set.", file=sys.stderr)
    print("    Set it via: export COMPOSIO_API_KEY=your_key or in a .env file.", file=sys.stderr)
    sys.exit(1)

BASE_URL = "https://backend.composio.dev/api/v3.1"
HEADERS = {"x-api-key": API_KEY}


def search_toolkit(query: str, limit: int = 5) -> list:
    """Search Composio toolkits by name."""
    try:
        r = requests.get(
            f"{BASE_URL}/toolkits",
            headers=HEADERS,
            params={"search": query, "limit": limit},
            timeout=15
        )
        if r.status_code == 200:
            return r.json().get("items", [])
    except Exception as e:
        print(f"  [WARN] Search error for '{query}': {e}", file=sys.stderr)
    return []


def get_toolkit_detail(slug: str) -> dict | None:
    """Get detailed toolkit info by slug."""
    try:
        r = requests.get(
            f"{BASE_URL}/toolkits/{slug}",
            headers=HEADERS,
            timeout=15
        )
        if r.status_code == 200:
            return r.json()
    except Exception as e:
        print(f"  [WARN] Detail error for '{slug}': {e}", file=sys.stderr)
    return None


def normalize_name(name: str) -> str:
    """Normalize app name for comparison."""
    return name.lower().strip().replace(" ", "").replace("-", "").replace("_", "").replace(".", "")


def match_app_to_toolkit(app: dict) -> dict | None:
    """Try to find a Composio toolkit for the given app."""
    app_name = app["name"]
    app_norm = normalize_name(app_name)

    # Strategy 1: Direct slug lookup
    for slug in app.get("slugs", []):
        detail = get_toolkit_detail(slug)
        if detail and detail.get("slug"):
            print(f"  [HIT] {app_name} -> direct slug '{slug}'")
            return detail
        time.sleep(0.15)

    # Strategy 2: Search by name
    search_terms = [app_name]
    simple_name = app_name.split("(")[0].strip()
    if simple_name != app_name:
        search_terms.append(simple_name)

    for term in search_terms:
        results = search_toolkit(term)
        for item in results:
            item_norm = normalize_name(item.get("name", ""))
            item_slug = item.get("slug", "")
            if (item_norm == app_norm or
                item_slug in [s.lower() for s in app.get("slugs", [])] or
                app_norm in item_norm or item_norm in app_norm):
                detail = get_toolkit_detail(item_slug)
                if detail:
                    print(f"  [HIT] {app_name} -> search match '{item_slug}'")
                    return detail
        time.sleep(0.15)

    print(f"  [MISS] {app_name}")
    return None


def extract_composio_data(app: dict, toolkit: dict) -> dict:
    """Extract structured research data from a Composio toolkit response."""
    meta = toolkit.get("meta", {})
    categories = [c.get("name", "") for c in meta.get("categories", [])]
    auth_schemes = toolkit.get("auth_schemes", []) or []
    composio_managed = toolkit.get("composio_managed_auth_schemes", []) or []
    auth_config_modes = [x.get("mode", "").lower() for x in toolkit.get("auth_config_details", []) if x.get("mode")]
    
    # Combined auth methods
    combined_auth = list(set([a.lower() for a in auth_schemes] + [a.lower() for a in composio_managed] + auth_config_modes))
    if not combined_auth:
        combined_auth = ["oauth2"]
        
    tools_count = meta.get("tools_count", 0)
    triggers_count = meta.get("triggers_count", 0)

    return {
        "app_id": app["id"],
        "app_name": app["name"],
        "category": app["category"],
        "description": meta.get("description", f"{app['name']} cloud integration."),
        "auth_methods": combined_auth,
        "composio_managed_auth": [a.lower() for a in composio_managed],
        "self_serve": "self_serve",
        "gate_reason": None,
        "api_surface": f"REST, {tools_count} tools, {triggers_count} triggers in Composio",
        "existing_mcp": True,
        "mcp_source": "composio_catalog",
        "buildability": "ready",
        "blocker": None,
        "evidence_urls": [
            f"https://composio.dev/tools/{toolkit.get('slug', '')}",
            f"https://{app['website']}"
        ],
        "data_source": "composio_catalog",
        "confidence": 0.95,
        "composio_slug": toolkit.get("slug", ""),
        "composio_toolkit_type": toolkit.get("type", ""),
        "composio_enabled": toolkit.get("enabled", False),
        "composio_tools_count": tools_count,
        "composio_triggers_count": triggers_count,
        "composio_categories": categories,
        "composio_no_auth": toolkit.get("no_auth", False),
    }


def main():
    print("=" * 60)
    print(f"Stage 1: Composio Catalog Sweep — {len(APPS)} apps")
    print("=" * 60)

    hits = []
    misses = []

    for app in APPS:
        print(f"\n[{app['id']:3d}/100] {app['name']} ({app['category']})")
        toolkit = match_app_to_toolkit(app)

        if toolkit:
            data = extract_composio_data(app, toolkit)
            hits.append(data)
        else:
            misses.append(app)

        time.sleep(0.15)

    print(f"\n{'=' * 60}")
    print(f"Results: {len(hits)} hits, {len(misses)} misses")
    print(f"{'=' * 60}")

    hits_path = DATA_DIR / "composio_hits.json"
    misses_path = DATA_DIR / "composio_misses.json"

    with open(hits_path, "w", encoding="utf-8") as f:
        json.dump(hits, f, indent=2, ensure_ascii=False)
    print(f"Saved {len(hits)} hits to {hits_path}")

    with open(misses_path, "w", encoding="utf-8") as f:
        json.dump(misses, f, indent=2, ensure_ascii=False)
    print(f"Saved {len(misses)} misses to {misses_path}")


if __name__ == "__main__":
    main()
