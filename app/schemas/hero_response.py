from pydantic import BaseModel, ConfigDict

from .ability_response import AbilityResponse
from .card_response import CardResponse
from .sets_response import SetsResponse


class HeroBase(BaseModel):
    name_en: str | None = None
    name_ua: str
    set_id: int | None = None
    attack_type: str | None = None
    attack_type_ua: str
    health: int
    movement: int


class HeroResponse(HeroBase):
    hero_id: int

    model_config = ConfigDict(from_attributes=True)


class HeroDetailResponse(HeroResponse):
    ability: AbilityResponse | None = None
    hero_set: SetsResponse | None = None
    cards: list[CardResponse] = []
