# coap_server.py
import asyncio, json, time
from aiocoap import resource, Message, Context, numbers

class Temperature(resource.Resource):
    async def render_get(self, request):
        payload = json.dumps({"temperature": 22.8, "ts": int(time.time())}).encode()
        # PIGGYBACKED ACK with 2.05 Content
        return Message(code=numbers.codes.CONTENT, payload=payload,
                       content_format=numbers.media_types_rev['application/json'])

    async def render_put(self, request):
        print("PUT payload:", request.payload.decode())
        return Message(code=numbers.codes.CHANGED)
    async def render_post(self,request):
        print("POST payload:", request.payload.decode())
        return Message(code=numbers.codes.CREATED)
    
async def main():
    root = resource.Site()
    root.add_resource(['temperature'], Temperature())
    await Context.create_server_context(root, bind=("0.0.0.0", 5683))  # UDP/5683
    print ("Server is running on '0.0.0.0, 5683'")
    await asyncio.get_running_loop().create_future()


if __name__ == "__main__":
    asyncio.run(main())
