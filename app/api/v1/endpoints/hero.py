from typing import Annotated

from fastapi import APIRouter, Depends, HTTPException, Query, status
from sqlalchemy.ext.asyncio import AsyncSession

from ....core.database import get_db
from ....repositories.heroes import HeroRepository
from ....schemas.hero_response import (
    HeroBase,
    HeroDetailResponse,
    HeroResponse,
    HeroStatisticResponse,
)
from ...exceptions import HeroAlreadyExistsError, exception_not_found
from ..endpoints.class_enum import HeroSort, SortByAttack, SortOrder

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
    sort_order: SortOrder,
    sort_by_attack: Annotated[SortByAttack | None, Query()] = None,
    sort: Annotated[HeroSort | None, Query()] = None,
    language: str = "ua",
):

    return await repository.get_all_heroes(sort, language, sort_order, sort_by_attack)


@router.get(
    "/{hero_id}", response_model=HeroDetailResponse, status_code=status.HTTP_200_OK
)
async def get_hero_by_id(
    repository: Annotated[HeroRepository, Depends(get_hero_repository)], hero_id: int
):
    hero = await repository.get_hero_by_id(hero_id)
    if hero is None:
        raise exception_not_found(hero_id)
    return hero


@router.post("/", response_model=HeroResponse, status_code=status.HTTP_201_CREATED)
async def add_hero(
    repository: Annotated[HeroRepository, Depends(get_hero_repository)],
    hero_data: HeroBase,
):
    hero_data_json = hero_data.model_dump()
    try:
        return await repository.add_hero(hero_data_json)
    except HeroAlreadyExistsError as e:
        raise HTTPException(status_code=status.HTTP_409_CONFLICT, detail=f"{e}")


@router.delete("/", status_code=status.HTTP_200_OK)
async def delete_hero(
    repository: Annotated[HeroRepository, Depends(get_hero_repository)], hero_id: int
) -> None:
    hero = await repository.delete_hero(hero_id)
    if not hero:
        raise exception_not_found(hero_id)


@router.patch("/", response_model=HeroResponse, status_code=status.HTTP_200_OK)
async def update_hero(
    repository: Annotated[HeroRepository, Depends(get_hero_repository)],
    hero_id: int,
    hero_data: HeroBase,
):

    to_update_hero_data = hero_data.model_dump(exclude_unset=True)
    updated_hero_data = await repository.update_hero(hero_id, to_update_hero_data)
    if updated_hero_data is False:
        raise exception_not_found(hero_id)
    return updated_hero_data


@router.get(
    "/statistic/",
    response_model=list[HeroStatisticResponse],
    status_code=status.HTTP_200_OK,
)
async def statistic(
    repository: Annotated[HeroRepository, Depends(get_hero_repository)],
):
    return await repository.statistic()
