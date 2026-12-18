from datetime import datetime
from pydantic import BaseModel, ConfigDict

from app.models.interaction_type import InteractionType


class InteractionResponse(BaseModel):
    id: int
    type: InteractionType
    created_at: datetime

    model_config = ConfigDict(from_attributes=True)