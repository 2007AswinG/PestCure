"""
Pest prediction and report generation routes
"""

from fastapi import APIRouter, HTTPException, Depends, UploadFile, File, Form
from pydantic import BaseModel
from sqlalchemy.orm import Session
from sqlalchemy import and_

from app.database import get_db
from app.schemas.report import AnalysisReportResponse
from app.models.pest import PestSpecies, Threshold, Product, RiskLevel
from app.models.report import AnalysisReport
from app.config import settings
from app.ml.inference import predict_pest

import os
import uuid


router = APIRouter()


# ============================================================
# REQUEST MODEL
# ============================================================

class GenerateReportRequest(BaseModel):
    image_path: str
    species_id: int
    species_name: str
    confidence: float
    is_beneficial: bool
    count: int
    crop_id: int
    growth_stage_id: int


# ============================================================
# ANALYZE PEST IMAGE
# ============================================================

@router.post("/analyze")
async def analyze_pest_image(
    file: UploadFile = File(...),
    count: int = Form(...),
    crop_id: int = Form(...),
    growth_stage_id: int = Form(...),
    db: Session = Depends(get_db)
):
    """
    Upload an insect image, run pest detection,
    calculate risk and generate a report.
    """

    try:

        # ----------------------------------------------------
        # Validate image
        # ----------------------------------------------------

        if not file.content_type or not file.content_type.startswith("image/"):
            raise HTTPException(
                status_code=400,
                detail="File must be an image"
            )

        if count < 0:
            raise HTTPException(
                status_code=400,
                detail="Count must be non-negative"
            )

        # ----------------------------------------------------
        # Create upload directory
        # ----------------------------------------------------

        os.makedirs(settings.UPLOAD_DIR, exist_ok=True)

        # ----------------------------------------------------
        # Save uploaded image
        # ----------------------------------------------------

        original_filename = file.filename or "image.jpg"

        file_ext = os.path.splitext(original_filename)[1]

        if not file_ext:
            file_ext = ".jpg"

        unique_filename = f"{uuid.uuid4()}{file_ext}"

        file_path = os.path.join(
            settings.UPLOAD_DIR,
            unique_filename
        )

        contents = await file.read()

        if len(contents) > settings.MAX_UPLOAD_SIZE:
            raise HTTPException(
                status_code=413,
                detail="File too large"
            )

        with open(file_path, "wb") as f:
            f.write(contents)

        # ----------------------------------------------------
        # Pest detection
        # ----------------------------------------------------

        inference_result = await predict_pest(file_path)

        if not isinstance(inference_result, dict):
            raise HTTPException(
                status_code=500,
                detail="Invalid response from pest detection model"
            )

        if not inference_result.get("success"):
            raise HTTPException(
                status_code=400,
                detail=inference_result.get(
                    "message",
                    inference_result.get(
                        "error",
                        "No pest detected"
                    )
                )
            )

        # ----------------------------------------------------
        # Get best detection
        # ----------------------------------------------------

        detection = inference_result.get("detection") or {}

        yolo_class_name = detection.get("species")

        confidence = detection.get("confidence", 0)

        if not yolo_class_name:
            raise HTTPException(
                status_code=400,
                detail="Could not determine pest species from image"
            )

        try:
            confidence = float(confidence)
        except (TypeError, ValueError):
            confidence = 0.0

        # ----------------------------------------------------
        # Find pest in database
        # ----------------------------------------------------

        pest_species = (
            db.query(PestSpecies)
            .filter(
                PestSpecies.name == yolo_class_name
            )
            .first()
        )

        # Try case-insensitive matching
        if not pest_species:
            pest_species = (
                db.query(PestSpecies)
                .filter(
                    PestSpecies.name.ilike(yolo_class_name)
                )
                .first()
            )

        if not pest_species:
            raise HTTPException(
                status_code=400,
                detail=(
                    f"Pest species '{yolo_class_name}' was detected "
                    "by the model but was not found in the database."
                )
            )

        species_id = pest_species.id
        is_beneficial = bool(pest_species.is_beneficial)

        # ----------------------------------------------------
        # Initialize report values
        # ----------------------------------------------------

        risk_level = None
        yellow_threshold = None
        red_threshold = None
        recommendation = None
        product_ids = None

        pest_info = (
            pest_species.description
            or "No additional information available."
        )

        # ====================================================
        # BENEFICIAL SPECIES
        # ====================================================

        if is_beneficial:

            # IMPORTANT:
            # RiskLevel only supports GREEN, YELLOW and RED.
            # Beneficial status is stored separately in
            # is_beneficial.
            risk_level = RiskLevel.GREEN

            pest_info += (
                " Beneficial species - helps control pests naturally. "
                "No pesticide action is required."
            )

        # ====================================================
        # HARMFUL SPECIES
        # ====================================================

        else:

            # ------------------------------------------------
            # Find threshold
            # ------------------------------------------------

            threshold = (
                db.query(Threshold)
                .filter(
                    and_(
                        Threshold.pest_species_id == species_id,
                        Threshold.crop_id == crop_id,
                        Threshold.growth_stage_id == growth_stage_id
                    )
                )
                .first()
            )

            if threshold:

                yellow_threshold = threshold.yellow_threshold
                red_threshold = threshold.red_threshold
                recommendation = threshold.recommendation

                # --------------------------------------------
                # Calculate risk
                # --------------------------------------------

                if count >= red_threshold:
                    risk_level = RiskLevel.RED

                elif count >= yellow_threshold:
                    risk_level = RiskLevel.YELLOW

                else:
                    risk_level = RiskLevel.GREEN

            else:

                # If no threshold exists, use caution level.
                risk_level = RiskLevel.YELLOW

                recommendation = (
                    "No specific threshold found for this "
                    "pest, crop and growth stage combination. "
                    "Consult a local agricultural extension expert."
                )

            # ------------------------------------------------
            # Find management products
            # ------------------------------------------------

            if risk_level in [
                RiskLevel.YELLOW,
                RiskLevel.RED
            ]:

                products = (
                    db.query(Product)
                    .filter(
                        Product.target_pests.contains(
                            str(species_id)
                        )
                    )
                    .all()
                )

                if len(products) > 0:

                    product_ids = ",".join(
                        str(product.id)
                        for product in products
                    )

        # ====================================================
        # CREATE REPORT
        # ====================================================

        report = AnalysisReport(
            image_path=file_path,
            pest_species_id=species_id,
            species_name=pest_species.name,
            confidence=confidence,
            is_beneficial=is_beneficial,
            count=count,
            crop_id=crop_id,
            growth_stage_id=growth_stage_id,
            risk_level=risk_level,
            yellow_threshold=yellow_threshold,
            red_threshold=red_threshold,
            pest_info=pest_info,
            recommendations=recommendation,
            product_ids=product_ids
        )

        db.add(report)
        db.commit()
        db.refresh(report)

        # ====================================================
        # BUILD RESPONSE
        # ====================================================

        response = {
            "report_id": report.id,
            "species": pest_species.name,
            "confidence": confidence,
            "is_beneficial": is_beneficial,
            "count": count,
            "crop_id": crop_id,
            "growth_stage_id": growth_stage_id,
            "pest_info": pest_info,
            "risk_level": risk_level.value if risk_level else None
        }

        # ----------------------------------------------------
        # Beneficial response
        # ----------------------------------------------------

        if is_beneficial:

            response["risk_level"] = RiskLevel.GREEN.value

            response["note"] = (
                "Beneficial species - helps control pests naturally. "
                "No pesticide action is required."
            )

            response["count_vs_thresholds"] = {
                "yellow_threshold": None,
                "red_threshold": None
            }

            response["recommendations"] = (
                "No pesticide action is required because this "
                "is a beneficial insect."
            )

            response["products"] = []

        # ----------------------------------------------------
        # Harmful response
        # ----------------------------------------------------

        else:

            response["risk_level"] = (
                risk_level.value
                if risk_level
                else None
            )

            response["count_vs_thresholds"] = {
                "yellow_threshold": yellow_threshold,
                "red_threshold": red_threshold
            }

            response["recommendations"] = recommendation

            response["products"] = []

            if product_ids:

                product_id_list = [
                    int(product_id)
                    for product_id in product_ids.split(",")
                    if product_id.strip().isdigit()
                ]

                products = (
                    db.query(Product)
                    .filter(
                        Product.id.in_(product_id_list)
                    )
                    .all()
                )

                response["products"] = [
                    {
                        "id": product.id,
                        "name": product.name,
                        "type": product.product_type,
                        "url": product.url,
                        "description": product.description
                    }
                    for product in products
                ]

        # ----------------------------------------------------
        # Created date
        # ----------------------------------------------------

        if report.created_at:
            response["created_at"] = report.created_at.isoformat()
        else:
            response["created_at"] = None

        return response

    except HTTPException:
        raise

    except Exception as e:

        db.rollback()

        raise HTTPException(
            status_code=500,
            detail=f"Analysis failed: {str(e)}"
        )


# ============================================================
# GENERATE REPORT
# ============================================================

@router.post("/generate-report")
def generate_report(
    data: GenerateReportRequest,
    db: Session = Depends(get_db)
):
    """
    Generate a report using the already detected pest
    and farmer-provided information.
    """

    try:

        # ----------------------------------------------------
        # Validate count
        # ----------------------------------------------------

        if data.count < 0:
            raise HTTPException(
                status_code=400,
                detail="Count must be non-negative"
            )

        # ----------------------------------------------------
        # Find pest
        # ----------------------------------------------------

        pest_species = (
            db.query(PestSpecies)
            .filter(
                PestSpecies.id == data.species_id
            )
            .first()
        )

        if not pest_species:

            raise HTTPException(
                status_code=404,
                detail="Pest species not found"
            )

        # ----------------------------------------------------
        # Initialize
        # ----------------------------------------------------

        risk_level = None
        yellow_threshold = None
        red_threshold = None
        recommendation = None
        product_ids = None

        pest_info = (
            pest_species.description
            or "No additional information available."
        )

        # ====================================================
        # BENEFICIAL
        # ====================================================

        if data.is_beneficial:

            # IMPORTANT:
            # Do NOT use "BENEFICIAL" here because the
            # database RiskLevel enum does not contain it.
            risk_level = RiskLevel.GREEN

            pest_info += (
                " Beneficial species - helps control pests naturally. "
                "No pesticide action is required."
            )

        # ====================================================
        # HARMFUL
        # ====================================================

        else:

            # ------------------------------------------------
            # Find threshold
            # ------------------------------------------------

            threshold = (
                db.query(Threshold)
                .filter(
                    and_(
                        Threshold.pest_species_id == data.species_id,
                        Threshold.crop_id == data.crop_id,
                        Threshold.growth_stage_id == data.growth_stage_id
                    )
                )
                .first()
            )

            if threshold:

                yellow_threshold = threshold.yellow_threshold
                red_threshold = threshold.red_threshold
                recommendation = threshold.recommendation

                # --------------------------------------------
                # Risk calculation
                # --------------------------------------------

                if data.count >= red_threshold:

                    risk_level = RiskLevel.RED

                elif data.count >= yellow_threshold:

                    risk_level = RiskLevel.YELLOW

                else:

                    risk_level = RiskLevel.GREEN

            else:

                risk_level = RiskLevel.YELLOW

                recommendation = (
                    "No specific threshold found for this "
                    "pest, crop and growth stage combination. "
                    "Consult a local agricultural extension expert."
                )

            # ------------------------------------------------
            # Find products
            # ------------------------------------------------

            if risk_level in [
                RiskLevel.YELLOW,
                RiskLevel.RED
            ]:

                products = (
                    db.query(Product)
                    .filter(
                        Product.target_pests.contains(
                            str(data.species_id)
                        )
                    )
                    .all()
                )

                if len(products) > 0:

                    product_ids = ",".join(
                        str(product.id)
                        for product in products
                    )

        # ====================================================
        # SAVE REPORT
        # ====================================================

        report = AnalysisReport(
            image_path=data.image_path,
            pest_species_id=data.species_id,
            species_name=data.species_name,
            confidence=data.confidence,
            is_beneficial=data.is_beneficial,
            count=data.count,
            crop_id=data.crop_id,
            growth_stage_id=data.growth_stage_id,
            risk_level=risk_level,
            yellow_threshold=yellow_threshold,
            red_threshold=red_threshold,
            pest_info=pest_info,
            recommendations=recommendation,
            product_ids=product_ids
        )

        db.add(report)
        db.commit()
        db.refresh(report)

        # ====================================================
        # RESPONSE
        # ====================================================

        response = {
            "report_id": report.id,
            "species": data.species_name,
            "confidence": data.confidence,
            "is_beneficial": data.is_beneficial,
            "count": data.count,
            "crop_id": data.crop_id,
            "growth_stage_id": data.growth_stage_id,
            "pest_info": pest_info,
            "risk_level": (
                risk_level.value
                if risk_level
                else None
            ),
            "count_vs_thresholds": {
                "yellow_threshold": yellow_threshold,
                "red_threshold": red_threshold
            },
            "recommendations": recommendation,
            "products": []
        }

        # ----------------------------------------------------
        # Products
        # ----------------------------------------------------

        if product_ids:

            product_id_list = [
                int(product_id)
                for product_id in product_ids.split(",")
                if product_id.strip().isdigit()
            ]

            products = (
                db.query(Product)
                .filter(
                    Product.id.in_(product_id_list)
                )
                .all()
            )

            response["products"] = [
                {
                    "id": product.id,
                    "name": product.name,
                    "type": product.product_type,
                    "url": product.url,
                    "description": product.description
                }
                for product in products
            ]

        # ----------------------------------------------------
        # Beneficial note
        # ----------------------------------------------------

        if data.is_beneficial:

            response["risk_level"] = RiskLevel.GREEN.value

            response["note"] = (
                "Beneficial species - helps control pests naturally. "
                "No pesticide action is required."
            )

            response["recommendations"] = (
                "No pesticide action is required because this "
                "is a beneficial insect."
            )

            response["products"] = []

        # ----------------------------------------------------
        # Created date
        # ----------------------------------------------------

        if report.created_at:
            response["created_at"] = report.created_at.isoformat()
        else:
            response["created_at"] = None

        return response

    except HTTPException:
        raise

    except Exception as e:

        db.rollback()

        raise HTTPException(
            status_code=500,
            detail=f"Report generation failed: {str(e)}"
        )


# ============================================================
# GET REPORT
# ============================================================

@router.get("/report/{report_id}")
def get_report(
    report_id: int,
    db: Session = Depends(get_db)
):
    """
    Retrieve a previously generated report.
    """

    report = (
        db.query(AnalysisReport)
        .filter(
            AnalysisReport.id == report_id
        )
        .first()
    )

    if not report:

        raise HTTPException(
            status_code=404,
            detail="Report not found"
        )

    return AnalysisReportResponse.from_orm(report)


# ============================================================
# HISTORY
# ============================================================

@router.get("/history")
def get_detection_history(
    limit: int = 10,
    db: Session = Depends(get_db)
):
    """
    Get recent detection history.
    """

    if limit < 1:
        limit = 10

    if limit > 100:
        limit = 100

    reports = (
        db.query(AnalysisReport)
        .order_by(
            AnalysisReport.created_at.desc()
        )
        .limit(limit)
        .all()
    )

    return [
        AnalysisReportResponse.from_orm(report)
        for report in reports
    ]