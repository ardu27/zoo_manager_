from typing import List, Optional
from sqlalchemy.orm import Session
from Domain.Specimen import Specimen
from Infrastructure.TableEntities.SpecimenEntity import SpecimenEntity, SpecimenImageEntity

class SpecimenDAO:
    def __init__(self, session: Session):
        self.dbSession = session
        
    def GetAll(self, animal_id: Optional[int] = None) -> List[Specimen]:
        query = self.dbSession.query(SpecimenEntity)
        if animal_id:
            query = query.filter(SpecimenEntity.animal_id == animal_id)
        entities = query.all()
        return [entity.ToSpecimen() for entity in entities]
        
    def GetById(self, id: int) -> Optional[Specimen]:
        entity = self.dbSession.query(SpecimenEntity).filter(SpecimenEntity.id == id).first()
        if entity:
            return entity.ToSpecimen()
        return None
        
    def Insert(self, s: Specimen) -> bool:
        try:
            entity = SpecimenEntity(
                animal_id=s.animal_id,
                location=s.location,
                age=s.age,
                weight=s.weight
            )
            # Add images
            for img_path in s.images:
                entity.images.append(SpecimenImageEntity(image_path=img_path))
                
            self.dbSession.add(entity)
            self.dbSession.commit()
            return True
        except Exception as e:
            self.dbSession.rollback()
            print("Error inserting specimen:", e)
            return False

    def Update(self, id: int, s: Specimen) -> bool:
        try:
            entity = self.dbSession.query(SpecimenEntity).filter(SpecimenEntity.id == id).first()
            if not entity: return False
            
            entity.location = s.location
            entity.age = s.age
            entity.weight = s.weight
            
            # Update images (simple approach: clear and re-add)
            self.dbSession.query(SpecimenImageEntity).filter(SpecimenImageEntity.specimen_id == id).delete()
            for img_path in s.images:
                entity.images.append(SpecimenImageEntity(image_path=img_path))
                
            self.dbSession.commit()
            return True
        except Exception as e:
            self.dbSession.rollback()
            print("Error updating specimen:", e)
            return False
            
    def Delete(self, id: int) -> bool:
        try:
            entity = self.dbSession.query(SpecimenEntity).filter(SpecimenEntity.id == id).first()
            if not entity: return False
            self.dbSession.delete(entity)
            self.dbSession.commit()
            return True
        except Exception as e:
            self.dbSession.rollback()
            print("Error deleting specimen:", e)
            return False
