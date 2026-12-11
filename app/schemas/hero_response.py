from pydantic import BaseModel, ConfigDict, Field

from .ability_response import AbilityResponse
from .card_response import CardResponse
from .sets_response import SetsResponse


class HeroBase(BaseModel):
    name_en: str | None = Field(default="Donatello & Metalhead")
    name_ua: str = Field(default="Донателло та Металоголовий")
    set_id: int | None = Field(default=None, gt=0, le=1000, examples=[None])
    attack_type: str | None = Field(default="Melee")
    attack_type_ua: str = Field(default="Ближній бій")
    health: int = Field(default=14, ge=0, le=100)
    movement: int = Field(default=2, ge=0, le=100)


class HeroResponse(HeroBase):
    hero_id: int

    model_config = ConfigDict(from_attributes=True)


class HeroDetailResponse(HeroResponse):
    ability: AbilityResponse | None = None
    hero_set: SetsResponse | None = None
    cards: list[CardResponse] = []


class HeroStatisticResponse(BaseModel):
    name_ua: str
    quantity: int

    model_config = ConfigDict(from_attributes=True)
