from fastapi import APIRouter, Depends, HTTPException
from typing import List, Optional
from sqlalchemy.orm import Session

from Infrastructure.database import get_db
from Infrastructure.SpecimenDAO import SpecimenDAO
from Services.SpecimenService import SpecimenService
from Domain.DTOs import SpecimenCreateDTO, SpecimenUpdateDTO, SpecimenResponseDTO
from Domain.Specimen import Specimen

router = APIRouter(prefix="/specimens", tags=["Specimens"])

def get_specimen_service(db: Session = Depends(get_db)) -> SpecimenService:
    dao = SpecimenDAO(db)
    return SpecimenService(dao)

@router.get("", response_model=List[SpecimenResponseDTO])
def GetAll(animal_id: Optional[int] = None, service: SpecimenService = Depends(get_specimen_service)):
    specimens = service.GetAllSpecimens(animal_id)
    return [
        SpecimenResponseDTO(
            id=s.id,
            animal_id=s.animal_id,
            images=s.images,
            location=s.location,
            age=s.age,
            weight=s.weight
        ) for s in specimens
    ]

@router.get("/{specimen_id}", response_model=SpecimenResponseDTO)
def GetById(specimen_id: int, service: SpecimenService = Depends(get_specimen_service)):
    s = service.GetSpecimenById(specimen_id)
    if not s:
        raise HTTPException(status_code=404, detail="Specimen not found")
    return SpecimenResponseDTO(
        id=s.id,
        animal_id=s.animal_id,
        images=s.images,
        location=s.location,
        age=s.age,
        weight=s.weight
    )

@router.post("", response_model=bool)
def Create(s: SpecimenCreateDTO, service: SpecimenService = Depends(get_specimen_service)):
    specimen = Specimen(
        id=0,
        animal_id=s.animal_id,
        images=s.images,
        location=s.location,
        age=s.age,
        weight=s.weight
    )
    return service.AddSpecimen(specimen)

@router.put("/{specimen_id}", response_model=bool)
def Update(specimen_id: int, s: SpecimenUpdateDTO, service: SpecimenService = Depends(get_specimen_service)):
    existing = service.GetSpecimenById(specimen_id)
    if not existing:
        raise HTTPException(status_code=404, detail="Specimen not found")
        
    specimen = Specimen(
        id=specimen_id,
        animal_id=existing.animal_id,
        images=s.images if s.images is not None else existing.images,
        location=s.location if s.location is not None else existing.location,
        age=s.age if s.age is not None else existing.age,
        weight=s.weight if s.weight is not None else existing.weight
    )
    return service.UpdateSpecimen(specimen_id, specimen)

@router.delete("/{specimen_id}", response_model=bool)
def Delete(specimen_id: int, service: SpecimenService = Depends(get_specimen_service)):
    return service.DeleteSpecimen(specimen_id)
