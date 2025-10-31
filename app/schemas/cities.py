from pydantic import BaseModel, Field


class BaseCity(BaseModel):
    name = Field(..., description="城市名称")
    code = Field(..., description="城市代码")
    parent_code = Field(None, description="父级城市代码")


class CityCreate(BaseCity):
    pass


class CityUpdate(BaseCity):
    id: int


class CityOut(BaseCity):
    id: int

    class Config:
        from_attributes = True