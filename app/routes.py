from aiohttp import web
from .database import AsyncSessionLocal
from .crud import *
from .schemas import AdCreate, AdUpdate
from pydantic import ValidationError

routes = web.RouteTableDef()

@routes.post("/ads")
async def create(request):
    data = await request.json()
    try:
        validated = AdCreate(**data).dict()
    except ValidationError as e:
        return web.json_response(e.errors(), status=400)

    async with AsyncSessionLocal() as session:
        ad = await create_ad(session, validated)
        return web.json_response({"id": ad.id})

@routes.get("/ads/{id}")
async def get_one(request):
    async with AsyncSessionLocal() as session:
        ad = await get_ad(session, int(request.match_info["id"]))
        if not ad:
            return web.json_response({"error": "not found"}, status=404)

        return web.json_response({
            "id": ad.id,
            "title": ad.title,
            "description": ad.description,
            "owner": ad.owner,
            "created_at": ad.created_at.isoformat()
        })

@routes.patch("/ads/{id}")
async def update_one(request):
    data = await request.json()
    validated = AdUpdate(**data).dict(exclude_none=True)

    async with AsyncSessionLocal() as session:
        await update_ad(session, int(request.match_info["id"]), validated)
        return web.json_response({"status": "updated"})

@routes.delete("/ads/{id}")
async def delete_one(request):
    async with AsyncSessionLocal() as session:
        await delete_ad(session, int(request.match_info["id"]))
        return web.json_response({"status": "deleted"})
