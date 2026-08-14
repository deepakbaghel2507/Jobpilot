import requests
from bs4 import BeautifulSoup


def scrape_job_url(url: str) -> str:

    headers = {
        "User-Agent": (
            "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
            "AppleWebKit/537.36 "
            "(KHTML, like Gecko) Chrome/120 Safari/537.36"
        )
    }

    response = requests.get(
        url,
        headers=headers,
        timeout=15
    )

    response.raise_for_status()

    soup = BeautifulSoup(
        response.text,
        "html.parser"
    )

    # Remove unnecessary website elements
    for tag in soup(
        ["script", "style", "nav", "footer", "header"]
    ):
        tag.decompose()

    text = soup.get_text(
        separator="\n",
        strip=True
    )

    return text