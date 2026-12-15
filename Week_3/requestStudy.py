import requests

BASE = "http://127.0.0.1:8000"

resp = requests.get(BASE + "/parts/A100", timeout=10)
print("status code:", resp.status_code)
print("Content Type :", resp.headers["Content-Type"])
print("All Headers")
for key, value in resp.headers.items():
    print(key, ":", value)

print("Response Body:", resp.json())


# resp = requests.get(BASE + "/posts", params={"userId": 5}, timeout=10)
# print("status code:", resp.status_code)
# print("URL:", resp.url)
# print("Parameters:", resp.request.url)
# print("Response Body:", resp.json())
# print("Response Body Length:", len(resp.json()))


# resp = requests.post(
#     f"{BASE}/posts",
#     json={"title": "hello", "body": "world", "userId": 1},
#     timeout=10,
# )
# print("\nPOST status:", resp.status_code)  # expect 201
# print(resp.json())


# # 4. Bad URL / error handling
# def fetch(url):
#     try:
#         resp = requests.get(url, timeout=10)
#         resp.raise_for_status()          # raises on 4xx/5xx
#         return resp.json()
#     except requests.exceptions.HTTPError as e:
#         print(f"HTTP error: {e} (status {e.response.status_code})")
#     except requests.exceptions.ConnectionError:
#         print("Could not connect (bad domain or no network)")
#     except requests.exceptions.Timeout:
#         print("Request timed out")
#     except requests.exceptions.JSONDecodeError:
#         print("Response wasn't valid JSON")

# print()
# fetch(f"{BASE}/posts/99999")                 # 404, handled via HTTPError
# fetch("https://not-a-real-domain-xyz.invalid")  # ConnectionError


# #Put
# try:
#     resp = requests.put(
#         f"{BASE}/posts/1",  # Correct endpoint (no "/put/", plural "/posts/1")
#         json={"id": 1, "title": "hello", "body": "world", "userId": 1},
#         timeout=10,
#     )
#     resp.raise_for_status()
#     print("PUT status:", resp.status_code)  # 200
#     print("Response Body:", resp.json())
# except requests.exceptions.HTTPError as e:
#     print(f"HTTP error: {e} (status {e.response.status_code})")
# except requests.exceptions.ConnectionError:
#     print("Could not connect (bad domain or no network)")
# except requests.exceptions.Timeout:
#     print("Request timed out")


# #Patch 
# try:
#     resp = requests.patch(
#         f"{BASE}/posts/1",  # Correct endpoint (no "/put/", plural "/posts/1")
#         json={"id": 1, "title": "hello", "body": "world", "userId": 1},
#         timeout=10,
#     )
#     resp.raise_for_status()
#     print("PATCH status:", resp.status_code)  # 200
#     print("Response Body:", resp.json())
# except requests.exceptions.HTTPError as e:
#     print(f"HTTP error: {e} (status {e.response.status_code})")
# except requests.exceptions.ConnectionError:
#     print("Could not connect (bad domain or no network)")
# except requests.exceptions.Timeout:
#     print("Request timed out")


# #Delete 
# try:
#     resp = requests.delete(
#         f"{BASE}/posts/1",  # Correct endpoint (no "/put/", plural "/posts/1")
#         timeout=10,
#     )
#     resp.raise_for_status()
#     print("DELETE status:", resp.status_code)  # 200
#     print("Response Body:", resp.json())
# except requests.exceptions.HTTPError as e:
#     print(f"HTTP error: {e} (status {e.response.status_code})")
# except requests.exceptions.ConnectionError:
#     print("Could not connect (bad domain or no network)")
# except requests.exceptions.Timeout:
#     print("Request timed out")