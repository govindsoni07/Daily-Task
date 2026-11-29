# "Wait for this asynchronous operation to finish, and while waiting, allow the event loop to run other ready tasks."
import asyncio
async def hello():
    print("Hello")
    await asyncio.sleep(2)
    print("world")

asyncio.run(hello())