import asyncio, uvicorn, sys, os
import httpx
from backend.app import app as fastapi_app
from router.RouteMap import ThreadSafeMap
from router.utterances import UTTERANCES

sys.path.append(os.path.join(os.path.dirname(__file__), 'src'))


async def run_fastapi():
    config = uvicorn.Config(fastapi_app, host="0.0.0.0", port=8000, log_level="info")
    server = uvicorn.Server(config)
    await server.serve()


async def wait_for_backend(timeout=10):
    start = asyncio.get_event_loop().time()
    while True:
        try:
            async with httpx.AsyncClient() as client:
                resp = await client.get("http://localhost:8000/health")
                if resp.status_code == 200:
                    return
        except Exception:
            pass

        if asyncio.get_event_loop().time() - start > timeout:
            raise RuntimeError("Backend never became ready")

        await asyncio.sleep(0.5)


async def main():
    fastapi_task = asyncio.create_task(run_fastapi())

    await wait_for_backend()

    async with httpx.AsyncClient() as client:
        response = await client.get("http://localhost:8000/collections")

    if not response or response.status_code != 200:
        raise RuntimeError("Failed to load collections from backend")

    collections_data = response.json()
    collections = collections_data.get("collections", collections_data)

    routes = ThreadSafeMap()
    if isinstance(collections, list):
        for collection in collections:
            name = collection.get("name")
            description = collection.get("description")

            if not name or not description:
                continue
            utterances = await UTTERANCES.get(name) or []
            await routes.set(name, utterances)

    async with httpx.AsyncClient() as client:
        await client.post("http://localhost:8000/setup_routes", json=routes._map)

    await fastapi_task


if __name__ == "__main__":
    try:
        asyncio.run(main())
    except KeyboardInterrupt:
        print("Shutting down...")
