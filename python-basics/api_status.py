import requests

response = requests.get("https://jsonplaceholder.typicode.com/posts/1")

print("Status Code:", response.status_code)

if response.status_code == 200:
    print("PASS")
else:
    print("FAIL")
