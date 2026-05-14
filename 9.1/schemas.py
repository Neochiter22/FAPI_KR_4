from pydantic import BaseModel


class ProductOut(BaseModel):
    id: int
    title: str
    price: float
    count: int
    description: str

    model_config = {"from_attributes": True}
