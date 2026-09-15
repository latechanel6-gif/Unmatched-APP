from pydantic import BaseModel, ConfigDict


class SetsResponse(BaseModel):
    id: int
    name_en: str | None
    name_ua: str | None

    model_config = ConfigDict(from_attributes=True)
