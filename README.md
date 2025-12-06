GitHub API Integration – Internship Assignment

This project is created as part of the Global Trend API Integration Internship Assignment.
It demonstrates how to fetch data from a public REST API, store/cache it locally, and display it through:

A CLI (Command-Line Interface) tool
A Flask API server

The project uses the GitHub Public API.

API Endpoints Used

1. Get User Details
   `https://api.github.com/users/<username>`

2. Get User Repositories
   `https://api.github.com/users/<username>/repos`

All responses are cached inside cache.json.


Project Structure

/project-root
│── app.py               # Flask API server
│── cli.py               # CLI tool
│── cache.py             # Local cache handler
│── github_client.py     # GitHub API wrapper
│── requirements.txt     # Dependencies
│── .gitignore
│── README.md


Setup (VS Code)

1. Create & Activate Virtual Environment

Windows
python -m venv venv
.\venv\Scripts\activate

Mac/Linux
python3 -m venv venv
source venv/bin/activate

2. Install Dependencies : pip install -r requirements.txt


CLI Commands
1. Get User Info : python cli.py user octocat
2. List User Repositories : python cli.py list octocat --sort stars --language Python
3. View Details of a Repository : python cli.py view octocat Spoon-Knife


Run Flask API
Start server: python app.py
Server runs on: http://127.0.0.1:5000/


API Routes
1. Get User Info : GET /users/<username>
2. List User Repositories : GET /users/<username>/repos?language=Python&sort=stars
3. Get Repository Details : GET /users/<username>/repo/<repo_name>


Features
1. Uses 2 public API endpoints
2. Local caching using cache.json
3. Filtering and sorting of repositories
4. Error handling for:

  1.User not found
  2.Timeouts
  3.Network errors
  4.API rate limits

