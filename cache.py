# cache.py
import json
import os
from typing import Optional

CACHE_FILE = "cache.json"

def read_cache() -> dict:
    if not os.path.exists(CACHE_FILE):
        return {}
    try:
        with open(CACHE_FILE, "r", encoding="utf-8") as f:
            return json.load(f)
    except Exception:
        # if file corrupted, start fresh
        return {}

def write_cache(data: dict) -> None:
    with open(CACHE_FILE, "w", encoding="utf-8") as f:
        json.dump(data, f, indent=2, ensure_ascii=False)

def get_cached_user(username: str) -> Optional[dict]:
    data = read_cache()
    return data.get("users", {}).get(username)

def set_cached_user(username: str, user_obj: dict) -> None:
    data = read_cache()
    data.setdefault("users", {})
    data["users"][username] = user_obj
    write_cache(data)

def get_cached_repos(username: str) -> Optional[list]:
    data = read_cache()
    return data.get("repos", {}).get(username)

def set_cached_repos(username: str, repos: list) -> None:
    data = read_cache()
    data.setdefault("repos", {})
    data["repos"][username] = repos
    write_cache(data)
