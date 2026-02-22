"""
Proyecto Semana 02: API CRUD con Validación Pydantic
Dominio: Travel Planner
"""

from fastapi import FastAPI, HTTPException, status
from datetime import datetime
from .models import TripCreate, TripUpdate, TripResponse
from .database import trips_db, get_next_id

app = FastAPI(
    title="Travel Planner API",
    description="API CRUD con FastAPI y Pydantic v2",
    version="1.0.0",
)


@app.post("/trips", response_model=TripResponse, status_code=status.HTTP_201_CREATED)
def create_trip(trip: TripCreate):
    """Crear un nuevo viaje."""
    for existing in trips_db.values():
        if existing["destination"].lower() == trip.destination.lower():
            raise HTTPException(409, f"Ya existe un viaje a {trip.destination}")

    trip_id = get_next_id()
    new_trip = {
        "id": trip_id,
        **trip.model_dump(),
        "created_at": datetime.now(),
        "updated_at": None,
    }
    trips_db[trip_id] = new_trip
    return new_trip


@app.get("/trips", response_model=list[TripResponse])
def list_trips():
    """Listar todos los viajes."""
    return list(trips_db.values())


@app.get("/trips/{trip_id}", response_model=TripResponse)
def get_trip(trip_id: int):
    """Obtener un viaje por ID."""
    trip = trips_db.get(trip_id)
    if not trip:
        raise HTTPException(404, "Viaje no encontrado")
    return trip


@app.patch("/trips/{trip_id}", response_model=TripResponse)
def update_trip(trip_id: int, updates: TripUpdate):
    """Actualizar parcialmente un viaje."""
    if trip_id not in trips_db:
        raise HTTPException(404, "Viaje no encontrado")

    data = updates.model_dump(exclude_unset=True)
    if not data:
        raise HTTPException(400, "No hay campos para actualizar")

    trip = trips_db[trip_id]
    trip.update(data)
    trip["updated_at"] = datetime.now()
    return trip


@app.delete("/trips/{trip_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_trip(trip_id: int):
    """Eliminar un viaje."""
    if trip_id not in trips_db:
        raise HTTPException(404, "Viaje no encontrado")
    del trips_db[trip_id]


@app.get("/")
def root():
    """Verificar estado de la API."""
    return {"status": "ok", "total_trips": len(trips_db)}