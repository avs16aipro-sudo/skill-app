from sqlalchemy import Column, Integer, String, ForeignKey, Text
from sqlalchemy.orm import relationship
from pgvector.sqlalchemy import Vector
from app.database import Base

# We assume a vector dimension of 384 (standard for all-MiniLM-L6-v2)
# If using OpenAI text-embedding-3-small, this would be 1536
VECTOR_DIMENSION = 384

class Concept(Base):
    __tablename__ = "concepts"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, index=True, nullable=False)
    description = Column(Text, nullable=True)
    
    # Store embedding for the Concept itself (useful for high-level matching)
    embedding = Column(Vector(VECTOR_DIMENSION))

    subskills = relationship("SubSkill", back_populates="concept", cascade="all, delete-orphan")

class SubSkill(Base):
    __tablename__ = "subskills"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, index=True, nullable=False)
    description = Column(Text, nullable=True)
    concept_id = Column(Integer, ForeignKey("concepts.id"), nullable=False)
    
    embedding = Column(Vector(VECTOR_DIMENSION))

    concept = relationship("Concept", back_populates="subskills")
    microskills = relationship("MicroSkill", back_populates="subskill", cascade="all, delete-orphan")

class MicroSkill(Base):
    __tablename__ = "microskills"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, index=True, nullable=False)
    description = Column(Text, nullable=True)
    subskill_id = Column(Integer, ForeignKey("subskills.id"), nullable=False)
    
    # This is the most crucial embedding for "Nearest Match"
    embedding = Column(Vector(VECTOR_DIMENSION))

    subskill = relationship("SubSkill", back_populates="microskills")
