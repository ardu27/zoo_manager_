from abc import ABC, abstractmethod
from typing import List, Optional
from Domain.Animal import Animal

class IAnimalDAO(ABC):
    @abstractmethod
    def Animals(self) -> List[Animal]:
        pass
        
    @abstractmethod
    def AnimalById(self, id: int) -> Optional[Animal]:
        pass
        
    @abstractmethod
    def Insert(self, a: Animal) -> bool:
        pass
        
    @abstractmethod
    def Update(self, id: int, a: Animal) -> bool:
        pass
        
    @abstractmethod
    def Delete(self, id: int) -> bool:
        pass

    @abstractmethod
    def GetImages(self, animal_id: int) -> List[str]:
        pass
