from pydantic import BaseModel
from typing import Dict

class StatsDTO(BaseModel):
    categories: Dict[str, int]
    species_weights: Dict[str, float]
    habitats: Dict[str, int]
