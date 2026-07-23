class AnimalID:
    def __init__(self, animal_id: int):
        self._animalId = animal_id
        
    def GetAnimalId(self) -> int:
        return self._animalId
