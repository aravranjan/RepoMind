import requests
from urllib.parse import urlparse

repo_url = input("Enter GitHub repository URL: ")
parsed = urlparse(repo_url)

if parsed.scheme not in ["https", "http"] or parsed.netloc != "github.com":
    print("Invalid GitHub URL")
    exit()

owner_repo = parsed.path.strip("/")

if len(owner_repo.split("/")) != 2:
    print("Please enter a valid repository URL")
    exit()

owner_repo = parsed.path.strip("/")

url = f"https://api.github.com/repos/{owner_repo}"

headers = {"Accept": "application/vnd.github+json", "X-GitHub-Api-Version": "2022-11-28"}

response = requests.get(url)
print(response.status_code)

if response.status_code == 200:
    data = response.json()

    print("Repository:", data["full_name"])
    print("Description:", data["description"])
    print("Stars:", data["stargazers_count"])
    print("Forks:", data["forks_count"])
    print("Language:", data["language"])
    print("Default branch:", data["default_branch"])

elif response.status_code == 404:   
    print("Repository not found")

elif response.status_code == 403:
    print("API rate limit exceeded. Please try again later.")   
else:
    print("Error:", response.status_code, response.text)    