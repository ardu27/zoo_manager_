from sqlalchemy import Column, Integer, String, Numeric, ForeignKey
from sqlalchemy.orm import relationship
from Infrastructure.database import Base
from Domain.Specimen import Specimen

class SpecimenEntity(Base):
    __tablename__ = "specimens"
    
    id = Column(Integer, primary_key=True, index=True, autoincrement=True)
    animal_id = Column("id_animal", Integer, ForeignKey("animals.id", ondelete="CASCADE"), nullable=False)
    location = Column("location_zone", String(200), nullable=False)
    age = Column(Integer, nullable=False)
    weight = Column(Numeric(10, 2), nullable=False)
    
    # Relationship to images
    images = relationship("SpecimenImageEntity", back_populates="specimen", cascade="all, delete-orphan")
    
    def ToSpecimen(self) -> Specimen:
        image_paths = [img.image_path for img in self.images]
        return Specimen(
            id=self.id,
            animal_id=self.animal_id,
            images=image_paths,
            location=self.location,
            age=self.age,
            weight=float(self.weight) if self.weight else 0.0
        )

class SpecimenImageEntity(Base):
    __tablename__ = "specimen_images"
    
    id = Column(Integer, primary_key=True, index=True, autoincrement=True)
    specimen_id = Column("id_specimen", Integer, ForeignKey("specimens.id", ondelete="CASCADE"), nullable=False)
    image_path = Column("image_url", String(500), nullable=False)
    
    specimen = relationship("SpecimenEntity", back_populates="images")
