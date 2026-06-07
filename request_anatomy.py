# request_anatomy.py

import requests
import json


def print_request_anatomy(response):
    """Print detailed request/response information."""

    request = response.request

    print("=" * 80)
    print(f"METHOD: {request.method}")
    print(f"URL:    {request.url}")

    print("\n--- REQUEST HEADERS ---")
    for key, value in request.headers.items():
        print(f"{key}: {value}")

    print("\n--- REQUEST BODY ---")
    if request.body:
        try:
            parsed = json.loads(request.body)
            print(json.dumps(parsed, indent=4))
        except Exception:
            print(request.body)
    else:
        print("No request body")

    print("\n--- RESPONSE STATUS ---")
    print(f"{response.status_code} {response.reason}")

    print("\n--- KEY RESPONSE HEADERS ---")
    print(f"Content-Type: {response.headers.get('Content-Type', 'N/A')}")
    print(f"Content-Length: {response.headers.get('Content-Length', 'N/A')}")

    print("\n--- RESPONSE BODY ---")
    try:
        print(json.dumps(response.json(), indent=4))
    except Exception:
        print(response.text)

    elapsed_ms = response.elapsed.total_seconds() * 1000

    print("\n--- ELAPSED TIME ---")
    print(f"{elapsed_ms:.2f} ms")
    print("=" * 80)
    print()


# ------------------------------------------------------------------
# 1. GET request for a specific user
# ------------------------------------------------------------------
get_response = requests.get(
    "https://jsonplaceholder.typicode.com/users/1"
)
print_request_anatomy(get_response)

# ------------------------------------------------------------------
# 2. POST request creating a new post
# ------------------------------------------------------------------
new_post = {
    "title": "Learning Requests",
    "body": "This is a sample post created by Python.",
    "userId": 1
}

post_response = requests.post(
    "https://jsonplaceholder.typicode.com/posts",
    json=new_post
)
print_request_anatomy(post_response)

# ------------------------------------------------------------------
# 3. PATCH request updating a post title
# ------------------------------------------------------------------
updated_title = {
    "title": "Updated Post Title"
}

patch_response = requests.patch(
    "https://jsonplaceholder.typicode.com/posts/1",
    json=updated_title
)
print_request_anatomy(patch_response)