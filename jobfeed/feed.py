"""Tiny job feed for freshers. Read data/jobs.json, clean it, and filter it."""
import json, os, re

CITY_ALIASES = {"bangalore": "Bengaluru", "gurgaon": "Gurugram", "delhi": "New Delhi", "navi mumbai": "Mumbai"}

_ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

def load(path="data/jobs.json"):
    # A relative path that does not exist from the current folder is tried from the repo root.
    if not os.path.isabs(path) and not os.path.exists(path):
        alt = os.path.join(_ROOT, path)
        if os.path.exists(alt):
            path = alt
    with open(path) as f:
        return json.load(f)

def normalize_city(city):
    c = " ".join((city or "").split())
    return CITY_ALIASES.get(c.lower(), c.title())

def min_years(experience):
    """Smallest number of years a post accepts. 'Fresher'/'Internship' = 0."""
    e = (experience or "").lower()
    if "fresher" in e or "intern" in e:
        return 0
    nums = re.findall(r"\d+", e)
    return int(nums[0]) if nums else None

def is_fresher(job):
    """A post is for freshers if it accepts 0 or 1 years."""
    y = min_years(job.get("experience") or "")
    return y is not None and y <= 1

def _key(job):
    # Same company + title + city, ignoring case, spacing and city aliases.
    # The url (and its utm_* tracking params) is deliberately not part of the key.
    return tuple(" ".join(str(job.get(f) or "").split()).lower() for f in ("company", "title")) + (
        normalize_city(job.get("city") or "").lower(),
    )

def dedupe(jobs):
    """Remove the same post listed twice (same company + title + city)."""
    seen, out = set(), []
    for j in jobs:
        k = _key(j)
        if k not in seen:
            seen.add(k)
            out.append(j)
    return out

def _clean(jobs):
    return [dict(j, city=normalize_city(j.get("city") or "")) for j in dedupe(jobs)]

def fresher_feed(jobs):
    return [j for j in _clean(jobs) if is_fresher(j)]

def search(jobs, city=None, role_contains=None, fresher_only=True):
    """Clean, filter and return jobs newest first.

    city: matched case-insensitively after alias cleaning ("bangalore" finds Bengaluru).
    role_contains: case-insensitive substring of the job title.
    fresher_only: keep only posts that accept 0-1 years (default True).
    """
    out = _clean(jobs)
    if fresher_only:
        out = [j for j in out if is_fresher(j)]
    if city and city.strip():
        want = normalize_city(city).lower()
        out = [j for j in out if j["city"].lower() == want]
    if role_contains and role_contains.strip():
        needle = " ".join(role_contains.split()).lower()
        out = [j for j in out if needle in " ".join((j.get("title") or "").split()).lower()]
    return sorted(out, key=lambda j: (j.get("posted_on") or "", str(j.get("id") or "")), reverse=True)
