from pydantic import BaseModel

class DiningTableOut(BaseModel):
    id: int
    zone: str
    table_no: str
    seats: int
    is_active: bool

    class Config:
        orm_mode = True
