from typing import List, Optional
from Domain.DAOContracts.IAnimalDAO import IAnimalDAO
from Domain.Animal import Animal

class AnimalService:
    def __init__(self, dao: IAnimalDAO):
        self.animalDAO = dao
        
    def GetAllAnimals(self) -> List[Animal]:
        animals = self.animalDAO.Animals()
        # sort by species and dietType
        return sorted(animals, key=lambda a: (a.GetSpecies(), a.dietType))
        
    def FilterAnimals(self, category: Optional[str] = None, species: Optional[str] = None, dietType: Optional[str] = None, habitat: Optional[str] = None) -> List[Animal]:
        animals = self.GetAllAnimals()
        if category: animals = [a for a in animals if a.GetCategory().lower() == category.lower()]
        if species: animals = [a for a in animals if a.GetSpecies().lower() == species.lower()]
        if dietType: animals = [a for a in animals if a.dietType.lower() == dietType.lower()]
        if habitat: animals = [a for a in animals if a.habitat.lower() == habitat.lower()]
        return animals
        
    def AddAnimal(self, a: Animal) -> bool:
        return self.animalDAO.Insert(a)
        
    def UpdateAnimal(self, id: int, a: Animal) -> bool:
        return self.animalDAO.Update(id, a)
        
    def DeleteAnimal(self, id: int) -> bool:
        return self.animalDAO.Delete(id)
        
    def GetAnimalImages(self, animal_id: int) -> List[str]:
        return self.animalDAO.GetImages(animal_id)
