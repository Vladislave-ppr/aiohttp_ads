from sqlalchemy import select, update, delete
from .models import Ad

async def create_ad(session, data):
    ad = Ad(**data)
    session.add(ad)
    await session.commit()
    return ad

async def get_ad(session, ad_id):
    result = await session.execute(select(Ad).where(Ad.id == ad_id))
    return result.scalar_one_or_none()

async def update_ad(session, ad_id, data):
    await session.execute(update(Ad).where(Ad.id == ad_id).values(**data))
    await session.commit()

async def delete_ad(session, ad_id):
    await session.execute(delete(Ad).where(Ad.id == ad_id))
    await session.commit()
