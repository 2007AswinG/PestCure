"""
Pydantic schemas for pest-related endpoints
"""
from pydantic import BaseModel
from typing import Optional, List
from datetime import datetime
from enum import Enum


class RiskLevel(str, Enum):
    GREEN = "GREEN"
    YELLOW = "YELLOW"
    RED = "RED"


# Pest Species Schemas
class PestSpeciesCreate(BaseModel):
    name: str
    scientific_name: Optional[str] = None
    description: Optional[str] = None
    is_beneficial: bool = False
    image_url: Optional[str] = None


class PestSpeciesResponse(BaseModel):
    id: int
    name: str
    scientific_name: Optional[str]
    description: Optional[str]
    is_beneficial: bool
    image_url: Optional[str]
    created_at: datetime

    class Config:
        from_attributes = True


# Crop Schemas
class CropCreate(BaseModel):
    name: str
    description: Optional[str] = None


class CropResponse(BaseModel):
    id: int
    name: str
    description: Optional[str]
    created_at: datetime

    class Config:
        from_attributes = True


# Growth Stage Schemas
class GrowthStageCreate(BaseModel):
    name: str
    description: Optional[str] = None


class GrowthStageResponse(BaseModel):
    id: int
    name: str
    description: Optional[str]
    created_at: datetime

    class Config:
        from_attributes = True


# Threshold Schemas
class ThresholdCreate(BaseModel):
    pest_species_id: int
    crop_id: int
    growth_stage_id: int
    yellow_threshold: float
    red_threshold: float
    recommendation: Optional[str] = None


class ThresholdResponse(BaseModel):
    id: int
    pest_species_id: int
    crop_id: int
    growth_stage_id: int
    yellow_threshold: float
    red_threshold: float
    recommendation: Optional[str]
    created_at: datetime

    class Config:
        from_attributes = True


# Product Schemas
class ProductCreate(BaseModel):
    name: str
    product_type: str
    target_pests: str  # Comma-separated pest IDs
    url: Optional[str] = None
    description: Optional[str] = None


class ProductResponse(BaseModel):
    id: int
    name: str
    product_type: str
    target_pests: str
    url: Optional[str]
    description: Optional[str]
    created_at: datetime

    class Config:
        from_attributes = True
