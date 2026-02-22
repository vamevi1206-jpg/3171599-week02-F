"""
Schemas Pydantic para la API de Planificación de Viajes
=======================================================

Incluye:
- TripBase
- TripCreate
- TripUpdate
- TripResponse
"""

from pydantic import BaseModel, Field, ConfigDict, field_validator
from datetime import datetime


# ============================================
# TripBase
# ============================================

class TripBase(BaseModel):
    """Campos comunes para todos los viajes."""
    destination: str = Field(..., min_length=3, max_length=50)
    country: str = Field(..., min_length=2, max_length=50)
    start_date: datetime
    end_date: datetime
    budget: float = Field(..., gt=0)
    travelers: int = Field(..., ge=1)
    transport_mode: str
    is_active: bool = True


# ============================================
# TripCreate
# ============================================

class TripCreate(TripBase):
    """Modelo para crear un viaje."""

    @field_validator("destination")
    def validate_destination(cls, v):
        if not (3 <= len(v) <= 50):
            raise ValueError("El destino debe tener entre 3 y 50 caracteres.")
        return v.strip().title()

    @field_validator("budget")
    def validate_budget(cls, v):
        if v <= 0:
            raise ValueError("El presupuesto debe ser mayor a 0.")
        return round(v, 2)

    @field_validator("end_date")
    def validate_dates(cls, end_date, info):
        start_date = info.data.get("start_date")
        if start_date and end_date <= start_date:
            raise ValueError("La fecha de fin debe ser posterior a la de inicio.")
        return end_date


# ============================================
# TripUpdate
# ============================================

class TripUpdate(BaseModel):
    """Modelo para actualizar parcialmente un viaje."""
    destination: str | None = None
    country: str | None = None
    start_date: datetime | None = None
    end_date: datetime | None = None
    budget: float | None = None
    travelers: int | None = None
    transport_mode: str | None = None
    is_active: bool | None = None

    @field_validator("destination", mode="before")
    def normalize_destination(cls, v):
        if v is None:
            return v
        return v.strip().title()

    @field_validator("budget")
    def check_budget(cls, v):
        if v is None:
            return v
        if v <= 0:
            raise ValueError("El presupuesto debe ser mayor a 0.")
        return round(v, 2)

    @field_validator("end_date")
    def check_dates(cls, end_date, info):
        if end_date is None:
            return end_date
        start_date = info.data.get("start_date")
        if start_date and end_date <= start_date:
            raise ValueError("La fecha de fin debe ser posterior a la de inicio.")
        return end_date


# ============================================
# TripResponse
# ============================================

class TripResponse(TripBase):
    """Modelo de respuesta de viaje."""
    id: int
    created_at: datetime
    updated_at: datetime | None = None

    model_config = ConfigDict(from_attributes=True)