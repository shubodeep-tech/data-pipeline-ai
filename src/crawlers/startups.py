import asyncio
import aiohttp
import ssl

async def main():

    ssl_context = ssl.create_default_context()
    ssl_context.check_hostname = False
    ssl_context.verify_mode = ssl.CERT_NONE

    async with aiohttp.ClientSession() as session:
        async with session.get(
            "https://www.ycombinator.com/companies",
            ssl=ssl_context
        ) as response:

            print("Status:", response.status)

            html = await response.text()

            with open("yc.html", "w", encoding="utf-8") as f:
                f.write(html)

            print("Saved yc.html")

asyncio.run(main())