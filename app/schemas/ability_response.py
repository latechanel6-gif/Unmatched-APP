from pydantic import BaseModel, ConfigDict


class AbilityResponse(BaseModel):
    id: int
    hero_id: int
    name_en: str | None
    name_ua: str | None
    text_en: str | None
    text_ua: str | None

    model_config = ConfigDict(from_attributes=True)
