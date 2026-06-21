import asyncio
import aiohttp

async def fetch_url(session, url):
    async with session.get(url) as response:
        print(f"Fetched {url} with status {response.status}")

async def main():
    urls = ["https://httpbin.org/delay/2"] * 3
    async with aiohttp.ClientSession() as session:
        tasks = [fetch_url(session, url) for url in urls]
        # tasks = [t1, t2, t3]
      # await asyncio.gather(t1,t2,t3) instead of 
        await asyncio.gather(*tasks)
        

asyncio.run(main())

# download venv  and activate and redirect and pythoinstall pip upgrade
#  pip install aiohttp 
# use AIOHTTP Docs cliet>make a request

