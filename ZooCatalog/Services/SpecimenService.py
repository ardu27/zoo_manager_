from typing import List, Optional
from Infrastructure.SpecimenDAO import SpecimenDAO
from Domain.Specimen import Specimen

class SpecimenService:
    def __init__(self, dao: SpecimenDAO):
        self.specimenDAO = dao
        
    def GetAllSpecimens(self, animal_id: Optional[int] = None) -> List[Specimen]:
        return self.specimenDAO.GetAll(animal_id)
        
    def GetSpecimenById(self, id: int) -> Optional[Specimen]:
        return self.specimenDAO.GetById(id)
        
    def AddSpecimen(self, s: Specimen) -> bool:
        return self.specimenDAO.Insert(s)
        
    def UpdateSpecimen(self, id: int, s: Specimen) -> bool:
        return self.specimenDAO.Update(id, s)
        
    def DeleteSpecimen(self, id: int) -> bool:
        return self.specimenDAO.Delete(id)
