from typing import List, Optional

class Specimen:
    def __init__(self, id: int, animal_id: int, images: List[str], location: str, age: int, weight: float):
        self.id = id
        self.animal_id = animal_id
        self.images = images # List of image paths/URLs
        self.location = location
        self.age = age
        self.weight = weight

    def GetId(self) -> int:
        return self.id
