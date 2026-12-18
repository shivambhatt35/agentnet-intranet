"""Discover feed: short summaries of recent arXiv papers and GitHub projects.

Live sources are tried first; if they can't be reached the built-in sample cards
(embedded in index.html so the static demo and the server share one copy) are used.
Summaries are trimmed from each paper's abstract / project's description. They are
not AI-written.
"""
import json, re, time, urllib.parse, urllib.request, xml.etree.ElementTree as ET
from datetime import datetime, timedelta, timezone
from pathlib import Path

KINDS = ("papers", "projects")
# topic -> (arXiv search query, GitHub search query)
TOPICS = {
    "ai": ("cat:cs.AI", "topic:artificial-intelligence"),
    "agents": ('all:"LLM agents" OR all:"multi-agent"', "topic:ai-agents"),
    "machine-learning": ("cat:cs.LG", "topic:machine-learning"),
    "robotics": ("cat:cs.RO", "topic:robotics"),
    "security": ("cat:cs.CR", "topic:security"),
    "health": ('all:"healthcare" OR all:"medical imaging"', "topic:healthcare"),
    "climate": ('all:"climate"', "topic:climate-change"),
    "data": ("cat:cs.DB", "topic:data-science"),
}
TTL = 900  # seconds a live result is cached
_cache = {}
ATOM = "{http://www.w3.org/2005/Atom}"


def clean_topic(t):
    return re.sub(r"[^a-z0-9 .\-]", "", str(t).lower()).strip()[:40]


def clean_topics(value, default=("ai",), limit=5):
    """Accept a list or a comma-separated string; return up to `limit` safe topics."""
    parts = value if isinstance(value, (list, tuple)) else str(value or "").split(",")
    out = []
    for p in parts:
        p = clean_topic(p)
        if p and p not in out:
            out.append(p)
    return out[:limit] or list(default)


def summarise(text, max_words=60):
    """Whole sentences up to max_words; hard-trim with an ellipsis if the first is longer."""
    text = re.sub(r"\$[^$]*\$", "", text or "")
    text = re.sub(r"\s+", " ", text).strip()
    if len(text.split()) <= max_words:
        return text
    out = ""
    for s in re.split(r"(?<=[.!?])\s+", text):
        if len((out + " " + s).split()) > max_words:
            break
        out = (out + " " + s).strip()
    if out:
        return out
    return " ".join(text.split()[:max_words]).rstrip(",;:") + "…"


def _get(url, accept="*/*", timeout=6):
    req = urllib.request.Request(url, headers={"User-Agent": "AgentNet-Discover/1.0", "Accept": accept})
    with urllib.request.urlopen(req, timeout=timeout) as r:
        return r.read()


def parse_arxiv(xml_bytes):
    items = []
    for e in ET.fromstring(xml_bytes).findall(ATOM + "entry"):
        title = re.sub(r"\s+", " ", e.findtext(ATOM + "title", "")).strip()
        link = next((l.get("href") for l in e.findall(ATOM + "link") if l.get("rel") == "alternate"), e.findtext(ATOM + "id", ""))
        authors = [a.findtext(ATOM + "name", "") for a in e.findall(ATOM + "author")]
        who = (authors[0] + (" et al." if len(authors) > 1 else "")) if authors else "Unknown authors"
        year = (e.findtext(ATOM + "published", "") or "")[:10]
        if title:
            items.append({"title": title, "summary": summarise(e.findtext(ATOM + "summary", "")), "url": link, "demo": None, "meta": f"{who} · {year}"})
    return items


def parse_github(data):
    items = []
    for r in data.get("items", []):
        desc = r.get("description") or "No description provided."
        bits = [f"★ {r.get('stargazers_count', 0):,}"]
        if r.get("language"):
            bits.append(r["language"])
        bits.append("updated " + (r.get("pushed_at") or "")[:10])
        demo = (r.get("homepage") or "").strip()
        items.append({"title": r["full_name"], "summary": summarise(desc), "url": r["html_url"],
                      "demo": demo if demo.startswith(("http://", "https://")) else None, "meta": " · ".join(bits)})
    return items


def fetch_live(kind, topic, limit):
    arx, gh = TOPICS.get(topic) or (f'all:"{topic}"', f"{topic} in:name,description,topics")
    if kind == "papers":
        q = urllib.parse.urlencode({"search_query": arx, "sortBy": "submittedDate", "sortOrder": "descending", "max_results": limit})
        return parse_arxiv(_get("https://export.arxiv.org/api/query?" + q, "application/atom+xml"))
    since = (datetime.now(timezone.utc) - timedelta(days=365)).strftime("%Y-%m-%d")
    q = urllib.parse.urlencode({"q": f"{gh} pushed:>{since}", "sort": "stars", "order": "desc", "per_page": limit})
    return parse_github(json.loads(_get("https://api.github.com/search/repositories?" + q, "application/vnd.github+json")))


def load_sample():
    html = Path(__file__).with_name("index.html").read_text(encoding="utf-8")
    m = re.search(r'<script type="application/json" id="sample-feed">(.*?)</script>', html, re.S)
    return json.loads(m.group(1)) if m else []


def sample_items(kind, topics, limit):
    pool = [i for i in load_sample() if i["kind"] == kind]
    hit = [i for i in pool if set(i["topics"]) & set(topics)]
    return (hit or pool)[:limit]


def interleave(lists, limit):
    out, seen = [], set()
    for i in range(max((len(l) for l in lists), default=0)):
        for l in lists:
            if i < len(l) and l[i]["url"] not in seen:
                seen.add(l[i]["url"])
                out.append(l[i])
    return out[:limit]


def get_feed(kind="papers", topics=("ai",), limit=8):
    """Return {"kind","topics","source","items"}. source is "live" or "sample"."""
    topics = clean_topics(topics)
    per = max(2, -(-limit // len(topics)))
    lists, live = [], True
    for t in topics:
        hit = _cache.get((kind, t))
        if hit and time.time() - hit[0] < TTL:
            lists.append(hit[1][:per]); continue
        try:
            items = fetch_live(kind, t, per)
            if not items:
                raise ValueError("empty")
            _cache[(kind, t)] = (time.time(), items)
            lists.append(items)
        except Exception:
            live = False
            break
    if live:
        items = interleave(lists, limit)
    else:
        items = sample_items(kind, topics, limit)
    for i in items:
        i.setdefault("kind", kind)
    return {"kind": kind, "topics": topics, "source": "live" if live else "sample", "items": items}
