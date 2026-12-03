"""YouTube Data API v3 adapter for SyllabusFlow AI."""
import re
import requests
from config import get_secret


def search_videos(query: str, max_results: int = 5) -> list:
    """Search YouTube and return video metadata.

    Returns:
        List of dicts with keys: video_id, title, channel, thumbnail,
        duration_label, url, embed_url.
    """
    api_key = get_secret("YOUTUBE_API_KEY")
    if not api_key:
        return []

    try:
        # --- Search request ---
        search_url = "https://www.googleapis.com/youtube/v3/search"
        params = {
            "part": "snippet",
            "q": query,
            "type": "video",
            "maxResults": max_results,
            "key": api_key,
            "videoDuration": "medium",
            "relevanceLanguage": "en",
            "safeSearch": "moderate",
        }
        r = requests.get(search_url, params=params, timeout=10)
        r.raise_for_status()
        items = r.json().get("items", [])

        if not items:
            return []

        video_ids = [item["id"]["videoId"] for item in items]

        # --- Video details (durations) ---
        details_url = "https://www.googleapis.com/youtube/v3/videos"
        dr = requests.get(
            details_url,
            params={
                "part": "contentDetails,statistics",
                "id": ",".join(video_ids),
                "key": api_key,
            },
            timeout=10,
        )
        dr.raise_for_status()
        details = {d["id"]: d for d in dr.json().get("items", [])}

        videos = []
        for item in items:
            vid_id = item["id"]["videoId"]
            snippet = item["snippet"]
            detail = details.get(vid_id, {})
            duration = _parse_duration(
                detail.get("contentDetails", {}).get("duration", "")
            )
            videos.append(
                {
                    "video_id": vid_id,
                    "title": snippet["title"],
                    "channel": snippet["channelTitle"],
                    "thumbnail": snippet["thumbnails"].get("medium", {}).get("url", ""),
                    "duration_label": duration,
                    "url": f"https://www.youtube.com/watch?v={vid_id}",
                    "embed_url": f"https://www.youtube.com/embed/{vid_id}",
                }
            )
        return videos

    except Exception:
        return []


def _parse_duration(iso: str) -> str:
    """Convert ISO 8601 duration string to human-readable format (e.g. '12:34')."""
    if not iso:
        return ""
    m = re.match(r"PT(?:(\d+)H)?(?:(\d+)M)?(?:(\d+)S)?", iso)
    if not m:
        return ""
    h, mn, s = (int(x or 0) for x in m.groups())
    if h:
        return f"{h}:{mn:02d}:{s:02d}"
    return f"{mn}:{s:02d}"
