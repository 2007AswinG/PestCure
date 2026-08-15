"""
Database initialization script with seed data
"""
import logging
from sqlalchemy.orm import Session
from app.database import SessionLocal, engine, Base
from app.models.pest import PestSpecies, Crop, GrowthStage, Threshold, Product

logger = logging.getLogger(__name__)


def init_db():
    """Initialize database with seed data"""
    
    # Create tables
    Base.metadata.create_all(bind=engine)
    logger.info("Database tables created")
    
    db = SessionLocal()
    
    try:
        
        # Add pest species (from actual dataset)
        pests = [
            PestSpecies(
                name="Pink Bollworm",
                scientific_name="Pectinophora gossypiella",
                description="Pink Bollworm is a major pest of cotton crops. Larvae feed on cotton bolls, reducing yield and quality.",
                is_beneficial=False
            ),
            PestSpecies(
                name="spodoptera moth",
                scientific_name="Spodoptera",
                description="Armyworm and cutworm species. Larvae feed on various crops causing significant damage to leaves and fruits.",
                is_beneficial=False
            ),
            PestSpecies(
                name="whitefly",
                scientific_name="Aleyrodidae",
                description="Small white-winged insects that feed on plant sap, cause yellowing, wilting, and transmit viruses.",
                is_beneficial=False
            ),
            PestSpecies(
                name="ladybug beetle",
                scientific_name="Coccinellidae",
                description="Beneficial beetles that consume large numbers of aphids, mites, and other soft-bodied pests daily.",
                is_beneficial=True
            ),
        ]
        
        # Add pests only if they don't exist
        for pest in pests:
            if db.query(PestSpecies).filter(PestSpecies.name == pest.name).first() is None:
                db.add(pest)
        
        db.commit()
        logger.info("Pest species initialized")
        
        # Add crops
        crops = [
            Crop(name="Tomato", description="Solanaceae family"),
            Crop(name="Cucumber", description="Cucurbitaceae family"),
            Crop(name="Cabbage", description="Brassicaceae family"),
            Crop(name="Lettuce", description="Asteraceae family"),
            Crop(name="Cotton", description="Malvaceae family - major commercial crop"),
        ]
        
        # Add crops only if they don't exist
        for crop in crops:
            if db.query(Crop).filter(Crop.name == crop.name).first() is None:
                db.add(crop)
        
        db.commit()
        logger.info("Crops initialized")
        
        # Add growth stages
        stages = [
            GrowthStage(name="Seedling", description="Early growth stage"),
            GrowthStage(name="Vegetative", description="Active leaf growth"),
            GrowthStage(name="Flowering", description="Bloom stage"),
            GrowthStage(name="Fruiting", description="Fruit/pod development"),
            GrowthStage(name="1 to 50 days", description="Early cotton growth phase (0-50 days)"),
            GrowthStage(name="Flowering stage", description="Cotton flowering period"),
            GrowthStage(name="Harvest stage", description="Cotton harvest preparation and harvesting"),
        ]
        
        # Add stages only if they don't exist
        for stage in stages:
            if db.query(GrowthStage).filter(GrowthStage.name == stage.name).first() is None:
                db.add(stage)
        
        db.commit()
        logger.info("Growth stages initialized")
        
        # Add thresholds (pest, crop, growth stage combinations)
        thresholds = [
            # Pink Bollworm on Cotton/similar crops
            Threshold(
                pest_species_id=1,
                crop_id=1,
                growth_stage_id=3,
                yellow_threshold=5.0,
                red_threshold=15.0,
                recommendation="Monitor closely. Apply targeted insecticide if threshold exceeded."
            ),
            Threshold(
                pest_species_id=1,
                crop_id=1,
                growth_stage_id=4,
                yellow_threshold=3.0,
                red_threshold=10.0,
                recommendation="Critical stage. Spray immediately if pests detected."
            ),
            # Spodoptera moth on multiple crops
            Threshold(
                pest_species_id=2,
                crop_id=1,
                growth_stage_id=2,
                yellow_threshold=8.0,
                red_threshold=20.0,
                recommendation="Use Bt spray or chemical insecticide."
            ),
            Threshold(
                pest_species_id=2,
                crop_id=2,
                growth_stage_id=2,
                yellow_threshold=10.0,
                red_threshold=25.0,
                recommendation="Monitor frequently during growing season."
            ),
            # Whitefly on various crops
            Threshold(
                pest_species_id=3,
                crop_id=1,
                growth_stage_id=1,
                yellow_threshold=20.0,
                red_threshold=50.0,
                recommendation="Use yellow sticky traps. Consider chemical spray if needed."
            ),
            Threshold(
                pest_species_id=3,
                crop_id=3,
                growth_stage_id=2,
                yellow_threshold=15.0,
                red_threshold=40.0,
                recommendation="Apply insecticidal soap or neem oil."
            ),
        ]
        
        # Add thresholds only if they don't exist (check by pest_species_id, crop_id, growth_stage_id combination)
        for threshold in thresholds:
            if db.query(Threshold).filter(
                Threshold.pest_species_id == threshold.pest_species_id,
                Threshold.crop_id == threshold.crop_id,
                Threshold.growth_stage_id == threshold.growth_stage_id
            ).first() is None:
                db.add(threshold)
        
        db.commit()
        logger.info("Thresholds initialized")
        
        # Add products
        products = [
            Product(
                name="Neem Oil Spray",
                product_type="Organic",
                target_pests="2,3",
                url="https://example.com/neem-oil",
                description="Organic pesticide effective against whiteflies, spodoptera moths, and other soft-bodied insects"
            ),
            Product(
                name="Yellow Sticky Traps",
                product_type="Trap",
                target_pests="3",
                url="https://example.com/sticky-traps",
                description="Non-toxic monitoring and control for whiteflies and other flying insects"
            ),
            Product(
                name="Insecticidal Soap",
                product_type="Organic",
                target_pests="2,3",
                url="https://example.com/insecticidal-soap",
                description="Organic spray for soft-bodied insects including whiteflies and caterpillars"
            ),
            Product(
                name="Bacillus thuringiensis (Bt)",
                product_type="Biological",
                target_pests="1,2",
                url="https://example.com/bt-spray",
                description="Biological insecticide effective against caterpillars and bollworms"
            ),
            Product(
                name="Spinosad Spray",
                product_type="Organic",
                target_pests="1,2,3",
                url="https://example.com/spinosad",
                description="Broad-spectrum organic insecticide for cotton pests, moths, and whiteflies"
            ),
        ]
        
        # Add products only if they don't exist
        for product in products:
            if db.query(Product).filter(Product.name == product.name).first() is None:
                db.add(product)
        
        db.commit()
        logger.info("Products initialized")
    
    except Exception as e:
        db.rollback()
        logger.error(f"Database initialization failed: {e}")
        raise
    
    finally:
        db.close()


if __name__ == "__main__":
    logging.basicConfig(level=logging.INFO)
    init_db()
