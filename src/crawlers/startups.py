import asyncio
import aiohttp

async def fetch(url):

    async with aiohttp.ClientSession() as session:

        async with session.get(url) as response:

            print(response.status)

            print(await response.text()[:500])

asyncio.run(
    fetch("https://www.ycombinator.com/companies")
)