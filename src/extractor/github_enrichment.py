import requests


def get_repo_info(repo_url):

    repo = repo_url.replace(
        "https://github.com/",
        ""
    )

    api = f"https://api.github.com/repos/{repo}"

    response = requests.get(api)

    if response.status_code != 200:
        return None

    data = response.json()

    return {
        "name": data["name"],
        "description": data["description"],
        "stars": data["stargazers_count"],
        "forks": data["forks_count"],
        "watchers": data["watchers_count"],
        "last_updated": data["updated_at"]
    }


if __name__ == "__main__":

    repo = "https://github.com/langchain-ai/langchain"

    print(get_repo_info(repo))