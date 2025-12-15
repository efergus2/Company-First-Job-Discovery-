import requests

def fetch_greenhouse_jobs(board_url: str) -> list[dict]:
    """
    board_url example:
    https://boards.greenhouse.io/stripe
    """
    api_url = board_url.replace(
        "boards.greenhouse.io",
        "boards-api.greenhouse.io/v1/boards"
    )

    resp = requests.get(f"{api_url}/jobs")
    resp.raise_for_status()
    return resp.json()["jobs"]
