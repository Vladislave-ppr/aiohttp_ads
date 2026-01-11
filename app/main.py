from aiohttp import web
from .routes import routes
from .database import engine, Base

async def init_db(app):
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)

def create_app():
    app = web.Application()
    app.add_routes(routes)
    app.on_startup.append(init_db)
    return app

web.run_app(create_app(), port=8080)
