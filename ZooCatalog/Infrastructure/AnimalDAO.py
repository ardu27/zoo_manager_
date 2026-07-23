from typing import List, Optional
from sqlalchemy.orm import Session
from Domain.DAOContracts.IAnimalDAO import IAnimalDAO
from Domain.Animal import Animal
from Infrastructure.TableEntities.AnimalEntity import AnimalEntity
from Infrastructure.TableEntities.SpecimenEntity import SpecimenEntity, SpecimenImageEntity

class AnimalDAO(IAnimalDAO):
    def __init__(self, session: Session):
        self.dbSession = session
        
    def Animals(self) -> List[Animal]:
        entities = self.dbSession.query(AnimalEntity).all()
        return [entity.ToAnimal() for entity in entities]
        
    def AnimalById(self, id: int) -> Optional[Animal]:
        entity = self.dbSession.query(AnimalEntity).filter(AnimalEntity.id == id).first()
        if entity:
            return entity.ToAnimal()
        return None
        
    def Insert(self, a: Animal) -> bool:
        try:
            entity = AnimalEntity(
                category=a.category,
                species=a.species,
                diet_type=a.dietType,
                habitat=a.habitat,
                avg_weight=a.avgWeight,
                avg_age=a.avgAge
            )
            self.dbSession.add(entity)
            self.dbSession.commit()
            return True
        except Exception as e:
            self.dbSession.rollback()
            print("Error inserting animal:", e)
            return False

    def Update(self, id: int, a: Animal) -> bool:
        try:
            entity = self.dbSession.query(AnimalEntity).filter(AnimalEntity.id == id).first()
            if not entity: return False
            if a.category is not None: entity.category = a.category
            if a.species is not None: entity.species = a.species
            if a.dietType is not None: entity.diet_type = a.dietType
            if a.habitat is not None: entity.habitat = a.habitat
            if a.avgWeight is not None: entity.avg_weight = a.avgWeight
            if a.avgAge is not None: entity.avg_age = a.avgAge
            self.dbSession.commit()
            return True
        except Exception as e:
            self.dbSession.rollback()
            print("Error updating animal:", e)
            return False
            
    def Delete(self, id: int) -> bool:
        try:
            entity = self.dbSession.query(AnimalEntity).filter(AnimalEntity.id == id).first()
            if not entity: return False
            self.dbSession.delete(entity)
            self.dbSession.commit()
            return True
        except Exception as e:
            self.dbSession.rollback()
            print("Error deleting animal:", e)
            return False
    def GetImages(self, animal_id: int) -> List[str]:
        # Get up to 3 images from any specimens of this animal
        results = self.dbSession.query(SpecimenImageEntity.image_path).\
            join(SpecimenEntity, SpecimenImageEntity.specimen_id == SpecimenEntity.id).\
            filter(SpecimenEntity.animal_id == animal_id).\
            limit(3).all()
        return [r[0] for r in results]
