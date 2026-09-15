from typing import Annotated

from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.ext.asyncio import AsyncSession

from ....core.database import get_db
from ....repositories.heroes import HeroRepository
from ....schemas.hero_response import HeroResponse

router = APIRouter(
    prefix="/heroes",
    tags=["heroes"],
)


async def get_hero_repository(
    session: Annotated[AsyncSession, Depends(get_db)],
) -> HeroRepository:
    return HeroRepository(session)


@router.get("/", response_model=list[HeroResponse])
async def get_all_heroes(
    repository: Annotated[HeroRepository, Depends(get_hero_repository)],
):
    heroes = await repository.get_all_heroes()
    if not heroes:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="No heroes in database",
            headers={"WWW-Authenticate": "Bearer"},
        )
    return heroes
