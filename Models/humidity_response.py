
from datetime import datetime
from pydantic import BaseModel


class HumidityResponse(BaseModel):
    deviceId: str
    type: str = "humidity"
    location: str = "inside"
    value: float
    unit: str = "%"
    timestamp: datetime
