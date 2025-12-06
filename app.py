# app.py
from flask import Flask, jsonify, request
from github_client import fetch_user, fetch_repos, GitHubAPIError
from cache import get_cached_user, set_cached_user, get_cached_repos, set_cached_repos

app = Flask(__name__)

@app.route("/users/<username>", methods=["GET"])
def user_info(username):
    cached = get_cached_user(username)
    if cached:
        return jsonify({"cached": True, "user": cached})
    try:
        user = fetch_user(username)
        set_cached_user(username, user)
        return jsonify({"cached": False, "user": user})
    except GitHubAPIError as e:
        return jsonify({"error": str(e)}), 400

@app.route("/users/<username>/repos", methods=["GET"])
def list_repos(username):
    language = request.args.get("language")
    sort = request.args.get("sort")

    repos = get_cached_repos(username)
    if repos is None:
        try:
            repos = fetch_repos(username)
            set_cached_repos(username, repos)
        except GitHubAPIError as e:
            return jsonify({"error": str(e)}), 400

    if language:
        repos = [r for r in repos if (r.get("language") or "").lower() == language.lower()]

    result = [
        {
            "id": r.get("id"),
            "name": r.get("name"),
            "full_name": r.get("full_name"),
            "language": r.get("language"),
            "stargazers_count": r.get("stargazers_count"),
            "description": r.get("description"),
            "html_url": r.get("html_url"),
        } for r in repos
    ]

    if sort == "stars":
        result.sort(key=lambda x: x.get("stargazers_count", 0), reverse=True)
    elif sort == "name":
        result.sort(key=lambda x: x.get("name", "").lower())

    return jsonify({"count": len(result), "repos": result})

@app.route("/users/<username>/repo/<repo_name>", methods=["GET"])
def repo_detail(username, repo_name):
    repos = get_cached_repos(username)
    if repos is None:
        try:
            repos = fetch_repos(username)
            set_cached_repos(username, repos)
        except GitHubAPIError as e:
            return jsonify({"error": str(e)}), 400

    for r in repos:
        if r.get("name") == repo_name:
            detail = {
                "id": r.get("id"),
                "name": r.get("name"),
                "full_name": r.get("full_name"),
                "html_url": r.get("html_url"),
                "description": r.get("description"),
                "language": r.get("language"),
                "stargazers_count": r.get("stargazers_count"),
                "forks_count": r.get("forks_count"),
                "open_issues_count": r.get("open_issues_count"),
                "created_at": r.get("created_at"),
                "updated_at": r.get("updated_at"),
                "owner": r.get("owner", {}).get("login")
            }
            return jsonify({"repo": detail})
    return jsonify({"error": f"Repository '{repo_name}' not found for user {username}."}), 404

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)
