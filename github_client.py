# github_client.py
import requests
from requests.exceptions import RequestException, Timeout

BASE_URL = "https://api.github.com"

class GitHubAPIError(Exception):
    pass

def fetch_user(username: str, timeout: int = 10) -> dict:
    url = f"{BASE_URL}/users/{username}"
    try:
        r = requests.get(url, timeout=timeout)
        if r.status_code == 404:
            raise GitHubAPIError(f"User '{username}' not found (404).")
        if r.status_code != 200:
            raise GitHubAPIError(f"GitHub returned status {r.status_code}: {r.text}")
        return r.json()
    except Timeout:
        raise GitHubAPIError("Request timed out.")
    except RequestException as e:
        raise GitHubAPIError(f"Network error: {e}")

def fetch_repos(username: str, timeout: int = 10) -> list:
    url = f"{BASE_URL}/users/{username}/repos"
    params = {"per_page": 100}
    try:
        r = requests.get(url, params=params, timeout=timeout)
        if r.status_code == 404:
            raise GitHubAPIError(f"User '{username}' not found (404).")
        if r.status_code != 200:
            raise GitHubAPIError(f"GitHub returned status {r.status_code}: {r.text}")
        return r.json()
    except Timeout:
        raise GitHubAPIError("Request timed out.")
    except RequestException as e:
        raise GitHubAPIError(f"Network error: {e}")
