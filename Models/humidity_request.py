
from datetime import datetime
from pydantic import BaseModel, Field


class HumidityRequest(BaseModel):
    deviceId: str = Field(min_length=1)
    type: str = "humidity"
    location: str = "inside"
    value: float = Field(ge=0, le=100)
    unit: str = "%"
    timestamp: datetime
