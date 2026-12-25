
from datetime import datetime
from pydantic import BaseModel, Field


class HumidityRequest(BaseModel):
    deviceId: str = Field(min_length=1)
    type: str
    location: str
    value: float = Field(ge=0, le=100, allow_inf_nan=False)
    unit: str
    timestamp: datetime
