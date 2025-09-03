import asyncio
import redis.asyncio as aioredis


r = aioredis.Redis(host="localhost", port=6379)
pubsub  = r.pubsub()

async def subscribe() :
    
    await pubsub.subscribe("binance_prices")
    print("listning")
    async for message in pubsub.listen() :
        if message["type"] == "message" :
            print(message)


asyncio.run(subscribe())
