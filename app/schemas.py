from pydantic import BaseModel, Field

class AdCreate(BaseModel):
    title: str = Field(min_length=3)
    description: str = Field(min_length=5)
    owner: str = Field(min_length=2)

class AdUpdate(BaseModel):
    title: str | None = None
    description: str | None = None
    owner: str | None = None
