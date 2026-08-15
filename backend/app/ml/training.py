"""
YOLOv8 Model training pipeline for pest classification
"""
import os
import yaml
import numpy as np
from pathlib import Path
from ultralytics import YOLO
import logging

logger = logging.getLogger(__name__)


class PestModelTrainer:
    """Train YOLOv8 model for pest detection"""
    
    def __init__(self, data_yaml_path: str, output_dir: str = "./model/runs"):
        self.data_yaml_path = data_yaml_path
        self.output_dir = output_dir
        os.makedirs(output_dir, exist_ok=True)
    
    def train(
        self,
        model_size: str = "n",  # n, s, m, l, x
        epochs: int = 100,
        imgsz: int = 640,
        batch_size: int = 16,
        patience: int = 20,
    ):
        """
        Train YOLOv8 model
        
        Args:
            model_size: Model size (nano, small, medium, large, xlarge)
            epochs: Number of training epochs
            imgsz: Image size for training
            batch_size: Batch size
            patience: Early stopping patience
        """
        try:
            # Load base model
            model = YOLO(f"yolov8{model_size}.pt")
            
            # Train
            results = model.train(
                data=self.data_yaml_path,
                epochs=epochs,
                imgsz=imgsz,
                batch=batch_size,
                patience=patience,
                project=self.output_dir,
                name="pest_detector",
                device=0,  # GPU device, use 'cpu' for CPU
                verbose=True,
                plots=True,
                save=True
            )
            
            logger.info(f"Training complete. Results saved to {self.output_dir}")
            return results
        
        except Exception as e:
            logger.error(f"Training failed: {e}")
            raise
    
    def validate(self, model_path: str):
        """Validate trained model"""
        try:
            model = YOLO(model_path)
            metrics = model.val(data=self.data_yaml_path)
            logger.info(f"Validation metrics: {metrics}")
            return metrics
        except Exception as e:
            logger.error(f"Validation failed: {e}")
            raise


def create_dataset_yaml(
    data_root: str,
    output_path: str = "./data/dataset.yaml",
    class_names: list = None
):
    """
    Create dataset YAML for YOLOv8 training
    
    Expected folder structure:
    data_root/
        images/
            train/
            val/
            test/
        labels/
            train/
            val/
            test/
    """
    if class_names is None:
        class_names = ["pest_1", "pest_2", "pest_3", "pest_4"]
    
    dataset_config = {
        "path": os.path.abspath(data_root),
        "train": "images/train",
        "val": "images/val",
        "test": "images/test",
        "nc": len(class_names),
        "names": {i: name for i, name in enumerate(class_names)}
    }
    
    os.makedirs(os.path.dirname(output_path), exist_ok=True)
    
    with open(output_path, "w") as f:
        yaml.dump(dataset_config, f)
    
    logger.info(f"Dataset YAML created at {output_path}")
    return output_path


if __name__ == "__main__":
    # Example usage
    logging.basicConfig(level=logging.INFO)
    
    # Create dataset YAML
    yaml_path = create_dataset_yaml(
        "./data",
        class_names=["Aphids", "Mites", "Whitefly", "Ladybird"]
    )
    
    # Train model
    trainer = PestModelTrainer(yaml_path)
    trainer.train(
        model_size="n",  # Use nano for MVP
        epochs=50,
        batch_size=16
    )
