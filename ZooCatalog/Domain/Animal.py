from Domain.AnimalID import AnimalID
from typing import Optional

class Animal:
    def __init__(self, id: AnimalID, species: str, category: str, dietType: str, habitat: str, avgWeight: Optional[float] = None, avgAge: Optional[int] = None):
        self._id = id
        self._species = species
        self._category = category
        self._dietType = dietType
        self._habitat = habitat
        self._avgWeight = avgWeight
        self._avgAge = avgAge
        
    def GetSpecies(self) -> str:
        return self._species
        
    def GetCategory(self) -> str:
        return self._category
        
    # Getters for Infrastructure mapping & DTO responses
    @property
    def id(self) -> AnimalID: return self._id
    
    @property
    def species(self) -> str: return self._species
    
    @property
    def category(self) -> str: return self._category
    
    @property
    def dietType(self) -> str: return self._dietType
    
    @property
    def habitat(self) -> str: return self._habitat
    
    @property
    def avgWeight(self) -> Optional[float]: return self._avgWeight
    
    @property
    def avgAge(self) -> Optional[int]: return self._avgAge
