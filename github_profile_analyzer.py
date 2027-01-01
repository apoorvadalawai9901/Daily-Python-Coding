
import requests

def analyze_github(username):
    url = f"https://api.github.com/users/{username}"

    response = requests.get(url)

    if response.status_code != 200:
        print("GitHub user not found!")
        return

    user = response.json()

    print("\n===== GITHUB PROFILE ANALYZER =====")
    print("Username:", user["login"])
    print("Name:", user["name"])
    print("Public Repositories:", user["public_repos"])
    print("Followers:", user["followers"])
    print("Following:", user["following"])
    print("Location:", user["location"])
    print("Profile:", user["html_url"])

    repo_url = f"https://api.github.com/users/{username}/repos"
    repos = requests.get(repo_url).json()

    total_stars = 0
    languages = {}

    print("\n===== REPOSITORY DETAILS =====")

    for repo in repos:
        print("\nRepository:", repo["name"])
        print("Stars:", repo["stargazers_count"])
        print("Language:", repo["language"])

        total_stars += repo["stargazers_count"]

        language = repo["language"]

        if language:
            languages[language] = languages.get(language, 0) + 1

    print("\n===== ANALYTICS =====")
    print("Total Stars:", total_stars)
    print("Languages Used:")

    for language, count in languages.items():
        print(language, ":", count)


username = input("Enter GitHub username: ")
analyze_github(username)
