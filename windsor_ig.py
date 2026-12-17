"""Live Instagram numbers and latest grid from Windsor.ai, refreshed hourly.

Set your Windsor API key as WINDSOR_API_KEY in Streamlit secrets (or an environment variable).
If the key is missing or Windsor cannot be reached, the page quietly falls back to the saved snapshot,
so the site never breaks. The key is only used on the server and never reaches the browser."""
import os
import requests
import streamlit as st

BASE = "https://connectors.windsor.ai/instagram"
REFRESH_SECONDS = 3600

# Grid rules: keep the grid on-brand without hand-picking every time.
GRID_SIZE = 12
HIDE_CAPTION_WORDS = ["hopecore", "world tour"]   # off-brand or event-photo posts, matched in the caption
HIDE_MEDIA_IDS: list[str] = []                    # add a media_id here to hide one post
MIN_VIEWS = 1500                                  # skips low-view duplicates and tests


def _key():
    try:
        k = st.secrets.get("WINDSOR_API_KEY")
    except Exception:
        k = None
    return k or os.environ.get("WINDSOR_API_KEY")


def _rows(fields: str, preset: str):
    key = _key()
    if not key:
        return None
    try:
        r = requests.get(BASE, params={"api_key": key, "fields": fields, "date_preset": preset}, timeout=10)
        r.raise_for_status()
        j = r.json()
        return j.get("data", []) if isinstance(j, dict) else j
    except Exception:
        return None


@st.cache_data(ttl=REFRESH_SECONDS, show_spinner=False)
def profile():
    """Returns {"followers": "11,857", "posts": "68"} or None."""
    rows = _rows("username,followers_count,media_count", "last_3d")
    if not rows:
        return None
    r = rows[0]
    try:
        return {"followers": f"{int(r['followers_count']):,}", "posts": str(int(r["media_count"]))}
    except Exception:
        return None


@st.cache_data(ttl=REFRESH_SECONDS, show_spinner=False)
def grid():
    """Returns a list of image URLs for the latest on-brand posts, or None."""
    rows = _rows("media_id,timestamp,media_thumbnail_url,media_url,media_views,media_caption", "last_90d")
    if not rows:
        return None
    seen, posts = set(), []
    for r in sorted(rows, key=lambda x: x.get("timestamp") or "", reverse=True):
        mid = r.get("media_id")
        if not mid or mid in seen:
            continue
        seen.add(mid)
        cap = (r.get("media_caption") or "").lower()
        img = r.get("media_thumbnail_url") or r.get("media_url")
        if not img or mid in HIDE_MEDIA_IDS or any(w in cap for w in HIDE_CAPTION_WORDS):
            continue
        if (r.get("media_views") or 0) < MIN_VIEWS:
            continue
        posts.append(img)
    return posts[:GRID_SIZE] if len(posts) >= 9 else None
