"""
Pydantic schemas for analysis reports
"""
from pydantic import BaseModel
from typing import Optional, List
from datetime import datetime
from enum import Enum


class RiskLevel(str, Enum):
    GREEN = "GREEN"
    YELLOW = "YELLOW"
    RED = "RED"


class AnalysisReportCreate(BaseModel):
    pest_species_id: int
    species_name: str
    confidence: float
    is_beneficial: bool
    count: int
    crop_id: int
    growth_stage_id: int


class AnalysisReportResponse(BaseModel):
    id: int
    image_path: str
    pest_species_id: int
    species_name: str
    confidence: float
    is_beneficial: bool
    count: int
    crop_id: int
    growth_stage_id: int
    risk_level: RiskLevel
    yellow_threshold: Optional[float]
    red_threshold: Optional[float]
    pest_info: Optional[str]
    recommendations: Optional[str]
    product_ids: Optional[str]
    created_at: datetime

    class Config:
        from_attributes = True


class DetectionResponse(BaseModel):
    """Response from image detection endpoint"""
    species: str
    confidence: float
    is_beneficial: bool
    risk_level: Optional[RiskLevel] = None
    pest_info: Optional[str] = None
    products: Optional[List[dict]] = None
    recommendation: Optional[str] = None
