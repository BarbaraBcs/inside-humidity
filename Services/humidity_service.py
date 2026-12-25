
from datetime import datetime, timezone
from Models.humidity_request import HumidityRequest
from Models.humidity_response import HumidityResponse
from Repositories.humidity_repository import HumidityRepository


class HumidityService:
    def __init__(self, repository: HumidityRepository):
        self.repository = repository

    def add_measurement(self, request: HumidityRequest):
        if request.timestamp.tzinfo is None or request.timestamp.utcoffset() is None:
            return "Timestamp must include timezone information."

        measurement = HumidityResponse(
            deviceId=request.deviceId,
            value=request.value,
            timestamp=request.timestamp.astimezone(timezone.utc)
        )

        self.repository.save(measurement)
        return None

    def get_latest(self):
        return self.repository.get_latest()