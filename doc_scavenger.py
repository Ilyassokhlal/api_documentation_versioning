import requests
import datetime

# Getting the 3 most starred repos
response = requests.get(
    "https://api.github.com/users/octocat/repos",
    params={
        "sort": "stars",
        "per_page": 3,
        "direction": "desc"
    },
    headers={"Accept": "application/vnd.github.v3+json"}
)

repos = response.json()


# Getting the top 3

top_three_repos = sorted(repos, key=lambda r: r["stargazers_count"], reverse=True) [:3]

for repo in top_three_repos:
    print(f"  {repo['name']}")
    print(f"  Description: {repo['description']}")
    print(f"  Stars: {repo['stargazers_count']}")
    print(f"  Language: {repo.get('language', 'Not specified')}")
    print()


# Checking the remaining rate limit after the request

print("=== Github API Rate Limits ===")
print(f"Limit:   {response.headers.get('X-RateLimit-Limit', 'N/A')}")
print(f"Remaining:   {response.headers.get('X-RateLimit-Remaining', 'N/A')}")
print(f"Reset:   {response.headers.get('X-RateLimit-Reset', 'N/A')}")

reset_timestamp = response.headers.get('X-RateLimit-Reset')
if reset_timestamp:
    updated_format = datetime.datetime.fromtimestamp(int(reset_timestamp))
    print(f"Resets at: {updated_format.strftime('%H:%M:%S')}")