from sqlalchemy import Column, Integer, String, Numeric
from sqlalchemy.orm import relationship
from Infrastructure.database import Base
from Domain.Animal import Animal
from Domain.AnimalID import AnimalID

class AnimalEntity(Base):
    __tablename__ = "animals"
    
    id = Column(Integer, primary_key=True, index=True, autoincrement=True)
    category = Column(String(50), nullable=False)
    species = Column(String(100), nullable=False)
    diet_type = Column(String(50), nullable=False)
    habitat = Column(String(100))
    avg_weight = Column(Numeric(10, 2))
    avg_age = Column(Integer)
    
    # Relationship to specimens with cascade delete
    specimens = relationship("SpecimenEntity", cascade="all, delete-orphan")
    
    def ToAnimal(self) -> Animal:
        return Animal(
            id=AnimalID(self.id),
            species=self.species,
            category=self.category,
            dietType=self.diet_type,
            habitat=self.habitat,
            avgWeight=float(self.avg_weight) if self.avg_weight else None,
            avgAge=self.avg_age
        )
