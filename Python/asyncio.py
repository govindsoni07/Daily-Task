# When you call an async function, it creates a coroutine object. It does not execute the function body immediately.
import asyncio
async def hello():
    print("hello")
result=hello()
print(result)