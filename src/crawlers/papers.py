import asyncio
import aiohttp
import ssl
from bs4 import BeautifulSoup

BASE_URL = "https://huggingface.co/papers/trending"


async def fetch(url):
    """Download HTML asynchronously."""

    ssl_context = ssl.create_default_context()
    ssl_context.check_hostname = False
    ssl_context.verify_mode = ssl.CERT_NONE

    headers = {
        "User-Agent": (
            "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) "
            "AppleWebKit/537.36 (KHTML, like Gecko) "
            "Chrome/138.0 Safari/537.36"
        )
    }

    async with aiohttp.ClientSession(headers=headers) as session:
        async with session.get(url, ssl=ssl_context) as response:
            print(f"Status Code: {response.status}")

            if response.status != 200:
                raise Exception(f"Failed to fetch page: {response.status}")

            return await response.text()


async def main():
    print(f"Downloading: {BASE_URL}")

    html = await fetch(BASE_URL)

    soup = BeautifulSoup(html, "html.parser")

    print("\nPage Title:")
    print(soup.title.text if soup.title else "No title found")

    output_file = "data/raw/papers_raw.html"

    with open(output_file, "w", encoding="utf-8") as f:
        f.write(html)

    print(f"\nRaw HTML saved to: {output_file}")

    # Ready for parser.py
    print("Download completed successfully.")


if __name__ == "__main__":
    asyncio.run(main())