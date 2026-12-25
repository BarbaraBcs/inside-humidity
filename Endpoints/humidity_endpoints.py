
from fastapi import APIRouter, HTTPException
from Models.humidity_request import HumidityRequest
from Services.humidity_service import HumidityService
from Repositories.humidity_repository import HumidityRepository


router = APIRouter()

repository = HumidityRepository()
service = HumidityService(repository)


@router.post("/api/measurements/inside/humidity", status_code=201)
def add_measurement(request: HumidityRequest):
    error = service.add_measurement(request)

    if error:
        raise HTTPException(status_code=400, detail=error)

    return service.get_latest()


@router.get("/api/measurements/inside/humidity")
def get_latest():
    measurement = service.get_latest()

    if measurement is None:
        raise HTTPException(
            status_code=404,
            detail="No humidity measurement received yet."
        )

    return measurement
