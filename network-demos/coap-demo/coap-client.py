# coap_client_simple.py
import asyncio, json
from aiocoap import Context, Message, GET, PUT, numbers


URI = "coap://127.0.0.1/temperature"

async def main():
    ctx = await Context.create_client_context()

    # /* GET /temperature */ 
    res = await ctx.request(Message(code=GET, uri=URI)).response
    print("GET code:", res.code)
    print("GET body:", res.payload.decode())

    # /* PUT /temperature */ 
    payload = json.dumps({"temperature": 25.0}).encode()
    req = Message(code=PUT, uri=URI, payload=payload,
                  content_format=numbers.media_types_rev['application/json'])
    res = await ctx.request(req).response
    print("PUT code:", res.code)

asyncio.run(main())
