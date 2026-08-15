"""
Database models for pest detection reports
"""
from sqlalchemy import Column, Integer, String, Float, Boolean, DateTime, Enum as SQLEnum, JSON
from sqlalchemy.sql import func
from app.database import Base
from app.models.pest import RiskLevel


class AnalysisReport(Base):
    """Pest detection analysis report"""
    __tablename__ = "analysis_reports"
    
    id = Column(Integer, primary_key=True, index=True)
    image_path = Column(String, nullable=False)
    pest_species_id = Column(Integer, nullable=False)
    species_name = Column(String, nullable=False)
    confidence = Column(Float, nullable=False)
    is_beneficial = Column(Boolean, default=False)
    
    # User input
    count = Column(Integer, nullable=False)  # Insect count (per trap, plant, etc.)
    crop_id = Column(Integer, nullable=False)
    growth_stage_id = Column(Integer, nullable=False)
    
    # Risk assessment
    risk_level = Column(SQLEnum(RiskLevel), nullable=False)
    yellow_threshold = Column(Float, nullable=True)
    red_threshold = Column(Float, nullable=True)
    
    # Additional data
    pest_info = Column(String, nullable=True)
    recommendations = Column(String, nullable=True)
    product_ids = Column(String, nullable=True)  # Comma-separated
    
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    
    class Config:
        from_attributes = True
