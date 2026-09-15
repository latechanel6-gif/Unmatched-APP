from pydantic import BaseModel, ConfigDict


class CardResponse(BaseModel):
    id: int
    name_en: str | None = None
    name_ua: str
    type: str | None = None
    type_ua: str
    value: int
    boost: int
    qty: int
    text_en: str | None = None
    text_ua: str

    model_config = ConfigDict(from_attributes=True)
