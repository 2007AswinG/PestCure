"""
Threshold and reference data management routes.
"""

from typing import List, Optional

from fastapi import APIRouter, HTTPException, Depends
from sqlalchemy.orm import Session

from app.database import get_db
from app.models.pest import (
    PestSpecies,
    Crop,
    GrowthStage,
    Threshold,
    Product,
)
from app.schemas.pest import (
    PestSpeciesCreate,
    PestSpeciesResponse,
    CropCreate,
    CropResponse,
    GrowthStageCreate,
    GrowthStageResponse,
    ThresholdCreate,
    ThresholdResponse,
    ProductCreate,
    ProductResponse,
)


router = APIRouter()


# ============================================================
# PEST SPECIES
# ============================================================

@router.post("/pests", response_model=PestSpeciesResponse)
def create_pest_species(
    pest: PestSpeciesCreate,
    db: Session = Depends(get_db),
):
    """Create a new pest species."""

    db_pest = PestSpecies(**pest.model_dump())

    db.add(db_pest)
    db.commit()
    db.refresh(db_pest)

    return db_pest


@router.get("/pests", response_model=List[PestSpeciesResponse])
def list_pest_species(
    db: Session = Depends(get_db),
):
    """List all pest species."""

    return db.query(PestSpecies).all()


@router.get("/pests/{pest_id}", response_model=PestSpeciesResponse)
def get_pest_species(
    pest_id: int,
    db: Session = Depends(get_db),
):
    """Get a specific pest species."""

    pest = (
        db.query(PestSpecies)
        .filter(PestSpecies.id == pest_id)
        .first()
    )

    if pest is None:
        raise HTTPException(
            status_code=404,
            detail="Pest species not found",
        )

    return pest


# ============================================================
# CROPS
# ============================================================

@router.post("/crops", response_model=CropResponse)
def create_crop(
    crop: CropCreate,
    db: Session = Depends(get_db),
):
    """Create a new crop type."""

    db_crop = Crop(**crop.model_dump())

    db.add(db_crop)
    db.commit()
    db.refresh(db_crop)

    return db_crop


@router.get("/crops", response_model=List[CropResponse])
def list_crops(
    db: Session = Depends(get_db),
):
    """List all crops."""

    return db.query(Crop).all()


# ============================================================
# GROWTH STAGES
# ============================================================

@router.post(
    "/growth-stages",
    response_model=GrowthStageResponse,
)
def create_growth_stage(
    stage: GrowthStageCreate,
    db: Session = Depends(get_db),
):
    """Create a new growth stage."""

    db_stage = GrowthStage(**stage.model_dump())

    db.add(db_stage)
    db.commit()
    db.refresh(db_stage)

    return db_stage


@router.get(
    "/growth-stages",
    response_model=List[GrowthStageResponse],
)
def list_growth_stages(
    db: Session = Depends(get_db),
):
    """List all growth stages."""

    return db.query(GrowthStage).all()


# ============================================================
# THRESHOLDS
# ============================================================

@router.post(
    "/thresholds",
    response_model=ThresholdResponse,
)
def create_threshold(
    threshold: ThresholdCreate,
    db: Session = Depends(get_db),
):
    """Create a new pest threshold."""

    db_threshold = Threshold(**threshold.model_dump())

    db.add(db_threshold)
    db.commit()
    db.refresh(db_threshold)

    return db_threshold


@router.get(
    "/thresholds",
    response_model=List[ThresholdResponse],
)
def list_thresholds(
    pest_id: Optional[int] = None,
    crop_id: Optional[int] = None,
    db: Session = Depends(get_db),
):
    """List thresholds with optional pest and crop filters."""

    query = db.query(Threshold)

    if pest_id is not None:
        query = query.filter(
            Threshold.pest_species_id == pest_id
        )

    if crop_id is not None:
        query = query.filter(
            Threshold.crop_id == crop_id
        )

    return query.all()


# ============================================================
# PRODUCTS
# ============================================================

@router.post(
    "/products",
    response_model=ProductResponse,
)
def create_product(
    product: ProductCreate,
    db: Session = Depends(get_db),
):
    """Create a new pest-management product."""

    db_product = Product(**product.model_dump())

    db.add(db_product)
    db.commit()
    db.refresh(db_product)

    return db_product


@router.get(
    "/products",
    response_model=List[ProductResponse],
)
def list_products(
    pest_id: Optional[int] = None,
    db: Session = Depends(get_db),
):
    """List products with an optional pest filter."""

    query = db.query(Product)

    if pest_id is not None:
        query = query.filter(
            Product.target_pests.contains([pest_id])
        )

    return query.all()


@router.get(
    "/products/{product_id}",
    response_model=ProductResponse,
)
def get_product(
    product_id: int,
    db: Session = Depends(get_db),
):
    """Get a specific product."""

    product = (
        db.query(Product)
        .filter(Product.id == product_id)
        .first()
    )

    if product is None:
        raise HTTPException(
            status_code=404,
            detail="Product not found",
        )

    return product