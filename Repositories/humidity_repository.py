
from Models.humidity_response import HumidityResponse


class HumidityRepository:
    def __init__(self):
        self.latest_measurement = None

    def save(self, measurement: HumidityResponse):
        self.latest_measurement = measurement

    def get_latest(self):
        return self.latest_measurement
