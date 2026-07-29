import httpx

BASE_URL = "https://jsonplaceholder.typicode.com"


def get_post(post_id: int) -> dict:
    response = httpx.get(
        f"{BASE_URL}/posts/{post_id}",
        timeout=10.0,
    )
    response.raise_for_status()
    return response.json()


def create_post() -> dict:
    payload = {
        "title": "Learning APIs with Python",
        "body": "This request was sent using httpx.",
        "userId": 1,
    }

    response = httpx.post(
        f"{BASE_URL}/posts",
        json=payload,
        timeout=10.0,
    )
    response.raise_for_status()
    return response.json()


def main() -> None:
    try:
        post = get_post(1)

        print("=== GET RESULT ===")
        print(f"ID: {post['id']}")
        print(f"Title: {post['title']}")

        created_post = create_post()

        print("\n=== POST RESULT ===")
        print(created_post)

    except httpx.TimeoutException:
        print("The request timed out.")

    except httpx.HTTPStatusError as error:
        print(f"HTTP error: {error.response.status_code}")

    except httpx.RequestError as error:
        print(f"Network error: {error}")


if __name__ == "__main__":
    main()
