import asyncio
import aiohttp
import ssl
from bs4 import BeautifulSoup


async def fetch(url):
    """Download HTML from a webpage asynchronously."""

    ssl_context = ssl.create_default_context()
    ssl_context.check_hostname = False
    ssl_context.verify_mode = ssl.CERT_NONE

    async with aiohttp.ClientSession() as session:
        async with session.get(url, ssl=ssl_context) as response:
            print(f"Status Code: {response.status}")
            return await response.text()


async def main():

    url = "https://paperswithcode.com/latest"

    html = await fetch(url)

    soup = BeautifulSoup(html, "html.parser")

    print("\nPage Title:")

    if soup.title:
        print(soup.title.text)
    else:
        print("No title found")

    with open("data/raw/papers_raw.html", "w", encoding="utf-8") as f:
        f.write(html)

    print("\nRaw HTML saved successfully!")


if __name__ == "__main__":
    asyncio.run(main())