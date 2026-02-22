"""
Simulación de base de datos para el proyecto Travel Planner
===========================================================
"""

trips_db: dict[int, dict] = {}
counter = 0

def get_next_id() -> int:
    """Devuelve el siguiente ID disponible."""
    global counter
    counter += 1
    return counter