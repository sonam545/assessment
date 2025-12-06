# cli.py
import argparse
from github_client import fetch_user, fetch_repos, GitHubAPIError
from cache import get_cached_user, set_cached_user, get_cached_repos, set_cached_repos

def command_user(args):
    username = args.username
    cached = get_cached_user(username)
    if cached:
        print(f"[cached] User: {cached.get('login')} - {cached.get('name')}")
        return
    try:
        user = fetch_user(username)
        set_cached_user(username, user)
        print(f"User: {user.get('login')} - {user.get('name')}")
        print(f"Public repos: {user.get('public_repos')}")
        print(f"Bio: {user.get('bio')}")
    except GitHubAPIError as e:
        print("Error:", e)

def command_list(args):
    username = args.username
    language = args.language
    sort = args.sort

    repos = get_cached_repos(username)
    if repos is None:
        try:
            repos = fetch_repos(username)
            set_cached_repos(username, repos)
        except GitHubAPIError as e:
            print("Error:", e)
            return

    if language:
        repos = [r for r in repos if (r.get("language") or "").lower() == language.lower()]

    if sort == "stars":
        repos.sort(key=lambda r: r.get("stargazers_count", 0), reverse=True)
    elif sort == "name":
        repos.sort(key=lambda r: r.get("name", "").lower())

    print(f"Found {len(repos)} repos for user {username} (language={language}, sort={sort})")
    for r in repos:
        print(f"- {r.get('name')} | {r.get('language')} | ⭐ {r.get('stargazers_count')} | {r.get('html_url')}")

def command_view(args):
    username = args.username
    repo_name = args.repo
    repos = get_cached_repos(username)
    if repos is None:
        try:
            repos = fetch_repos(username)
            set_cached_repos(username, repos)
        except GitHubAPIError as e:
            print("Error:", e)
            return

    for r in repos:
        if r.get("name") == repo_name:
            print("Repository detail:")
            print(f"Name: {r.get('name')}")
            print(f"Full name: {r.get('full_name')}")
            print(f"Description: {r.get('description')}")
            print(f"Language: {r.get('language')}")
            print(f"Stars: {r.get('stargazers_count')}")
            print(f"Forks: {r.get('forks_count')}")
            print(f"Open issues: {r.get('open_issues_count')}")
            print(f"URL: {r.get('html_url')}")
            return
    print(f"Repo '{repo_name}' not found for user {username}.")

def main():
    parser = argparse.ArgumentParser(description="Simple GitHub API client (cached)")
    sub = parser.add_subparsers(dest="cmd")

    p_user = sub.add_parser("user", help="Show user info")
    p_user.add_argument("username")
    p_user.set_defaults(func=command_user)

    p_list = sub.add_parser("list", help="List repos")
    p_list.add_argument("username")
    p_list.add_argument("--language", "-l", help="Filter by language", default=None)
    p_list.add_argument("--sort", "-s", choices=["stars", "name"], help="Sort results", default=None)
    p_list.set_defaults(func=command_list)

    p_view = sub.add_parser("view", help="View repo details")
    p_view.add_argument("username")
    p_view.add_argument("repo", help="Repository name")
    p_view.set_defaults(func=command_view)

    args = parser.parse_args()
    if hasattr(args, "func"):
        args.func(args)
    else:
        parser.print_help()

if __name__ == "__main__":
    main()
