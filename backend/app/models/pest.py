"""
Database models for pest species and thresholds
"""
from sqlalchemy import Column, Integer, String, Float, Boolean, DateTime, Enum as SQLEnum
from sqlalchemy.sql import func
from app.database import Base
import enum


class RiskLevel(str, enum.Enum):
    """Risk level enumeration"""
    GREEN = "GREEN"      # Safe - below threshold
    YELLOW = "YELLOW"    # Caution - near threshold
    RED = "RED"          # Danger - above threshold


class PestSpecies(Base):
    """Pest species in the database"""
    __tablename__ = "pest_species"
    
    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, unique=True, index=True, nullable=False)
    scientific_name = Column(String, nullable=True)
    description = Column(String, nullable=True)
    is_beneficial = Column(Boolean, default=False)
    image_url = Column(String, nullable=True)
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    
    class Config:
        from_attributes = True


class Crop(Base):
    """Crop types"""
    __tablename__ = "crops"
    
    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, unique=True, index=True, nullable=False)
    description = Column(String, nullable=True)
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    
    class Config:
        from_attributes = True


class GrowthStage(Base):
    """Crop growth stages"""
    __tablename__ = "growth_stages"
    
    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, unique=True, index=True, nullable=False)
    description = Column(String, nullable=True)
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    
    class Config:
        from_attributes = True


class Threshold(Base):
    """Economic threshold for pest control"""
    __tablename__ = "thresholds"
    
    id = Column(Integer, primary_key=True, index=True)
    pest_species_id = Column(Integer, nullable=False)
    crop_id = Column(Integer, nullable=False)
    growth_stage_id = Column(Integer, nullable=False)
    yellow_threshold = Column(Float, nullable=False)  # Count per unit (e.g., per trap)
    red_threshold = Column(Float, nullable=False)
    recommendation = Column(String, nullable=True)
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    updated_at = Column(DateTime(timezone=True), onupdate=func.now())
    
    class Config:
        from_attributes = True


class Product(Base):
    """Pest management products"""
    __tablename__ = "products"
    
    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, index=True, nullable=False)
    product_type = Column(String, nullable=False)  # e.g., "Insecticide", "Organic", "Biological"
    target_pests = Column(String, nullable=False)  # Comma-separated pest IDs
    url = Column(String, nullable=True)  # Product purchase link
    description = Column(String, nullable=True)
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    
    class Config:
        from_attributes = True
