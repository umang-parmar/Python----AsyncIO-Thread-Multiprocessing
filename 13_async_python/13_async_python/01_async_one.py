import asyncio

async def brew_chai():
    print("Umang")
    await asyncio.sleep(2)
    print("ready")

asyncio.run(brew_chai())
