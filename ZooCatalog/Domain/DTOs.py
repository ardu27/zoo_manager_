from pydantic import BaseModel
from typing import Optional, List

class AnimalCreateDTO(BaseModel):
    species: str
    category: str
    dietType: str
    habitat: str
    avgWeight: Optional[float] = None
    avgAge: Optional[int] = None

class AnimalUpdateDTO(BaseModel):
    species: Optional[str] = None
    category: Optional[str] = None
    dietType: Optional[str] = None
    habitat: Optional[str] = None
    avgWeight: Optional[float] = None
    avgAge: Optional[int] = None

class AnimalResponseDTO(BaseModel):
    id: int
    species: str
    category: str
    dietType: str
    habitat: str
    avgWeight: Optional[float] = None
    avgAge: Optional[int] = None
    images: List[str] = []

class SpecimenResponseDTO(BaseModel):
    id: int
    animal_id: int
    images: List[str]
    location: str
    age: int
    weight: float

class SpecimenCreateDTO(BaseModel):
    animal_id: int
    images: List[str]
    location: str
    age: int
    weight: float

class SpecimenUpdateDTO(BaseModel):
    images: Optional[List[str]] = None
    location: Optional[str] = None
    age: Optional[int] = None
    weight: Optional[float] = None
