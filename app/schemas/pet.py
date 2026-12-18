from datetime import datetime
from pydantic import BaseModel, Field, ConfigDict

from app.models.species import Species


class PetCreate(BaseModel):
    name: str = Field(min_length=2, max_length=100)
    species: Species

class PetResponse(BaseModel):
    id: int
    name: str
    species: Species
    fullness: int
    happiness: int
    energy: int
    is_sleeping: bool
    ran_away: bool
    last_updated_at: datetime
    created_at: datetime

    model_config = ConfigDict(from_attributes=True)
