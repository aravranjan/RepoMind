import requests
from urllib.parse import urlparse
from pathlib import PurePosixPath
from collections import defaultdict, Counter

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

try:
    response = requests.get(url,headers=headers,timeout=10)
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

    branch = data["default_branch"]

    branch_url = f"https://api.github.com/repos/{owner_repo}/branches/{branch}"

    branch_response = requests.get(branch_url, timeout=10)

    if branch_response.status_code == 200:
        branch_data = branch_response.json()

        commit_sha = branch_data["commit"]["sha"]
        tree_sha = branch_data["commit"]["commit"]["tree"]["sha"]

        print("Latest commit SHA:", commit_sha)
        print("Repository tree SHA:", tree_sha)
        
    else:
        print("Branch request failed:", branch_response.status_code)
        print(branch_response.text)

    tree_url = f"https://api.github.com/repos/{owner_repo}/git/trees/{tree_sha}"

    tree_response = requests.get(
    tree_url,
    params={"recursive": "1"},
    timeout=10)

    if tree_response.status_code == 200:
            tree_data = tree_response.json()

            print("\nRepository Structure:")

            print("\nTotal items:", len(tree_data["tree"]))

            # Store information about directories
            directory_stats = defaultdict(lambda: {
            "file_count": 0,
            "total_size": 0,
            "extensions": Counter()
        })

        # Store the repository-wide extension distribution
            extension_counts = Counter()

            for item in tree_data["tree"]:

            # We only want files, not directory entries
                if item["type"] != "blob":
                    continue

                path = PurePosixPath(item["path"])

                directory = str(path.parent)

                # Identify the file extension dynamically
                extension = path.suffix.lower() or "[no extension]"

                size = item.get("size", 0)

                # Update directory information
                directory_stats[directory]["file_count"] += 1
                directory_stats[directory]["total_size"] += size
                directory_stats[directory]["extensions"][extension] += 1

                # Update repository-wide extension information
                extension_counts[extension] += 1


            print("\nDirectory Inventory:")

            for directory, stats in directory_stats.items():

                print("\nDirectory:", directory)
                print("Files:", stats["file_count"])
                print("Total size:", stats["total_size"], "bytes")
                print("Extensions:", dict(stats["extensions"]))


            print("\nRepository-wide Extension Distribution:")
            print(dict(extension_counts))
    else:
            print("Tree request failed:", tree_response.status_code)
            print(tree_response.text)


except requests.exceptions.Timeout:
    print("Request timed out. Please try again.")

except requests.exceptions.ConnectionError:
    print("Network error. Check your internet connection.")

except requests.exceptions.RequestException as e:
    print("An API request error occurred:", e)


