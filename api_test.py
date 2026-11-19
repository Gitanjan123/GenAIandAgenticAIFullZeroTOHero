import requests

response=requests.get("https://api.github.com/users/octocat")
print(response.status_code)
data=response.json()
print(data["name"],data["public_repos"])