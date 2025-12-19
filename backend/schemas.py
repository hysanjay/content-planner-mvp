from pydantic import BaseModel
from typing import Optional
class IdeaCreate(BaseModel):
    title: str
    description: Optional[str] = None
    status: str
class IdeaUpdate(BaseModel):
    title: Optional[str]
    description: Optional[str]
    status: Optional[str]
class IdeaResponse(BaseModel):
    id: int
    title: str
    description: Optional[str]
    status: str
    class Config:
        orm_mode = True
