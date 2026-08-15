#!/usr/bin/env python
"""
Model training script for pest detection using YOLOv8

Trains a YOLOv8 model on the prepared pest dataset.
The best model is saved and should be copied to model/yolov8_pest_classifier.pt
"""

import os
import sys
from pathlib import Path

# Add backend to path
sys.path.insert(0, str(Path(__file__).parent.parent / 'backend'))

from app.ml.training import PestModelTrainer, create_dataset_yaml
import argparse


def train_model(
    data_dir: str = "./data/dataset",
    output_dir: str = "./model/runs",
    model_size: str = "n",
    epochs: int = 50,
    batch_size: int = 16,
):
    """
    Train YOLOv8 model on pest dataset
    """
    print(f"🚀 Starting PESTCURE model training...")
    print(f"   Data directory: {data_dir}")
    print(f"   Output directory: {output_dir}")
    print(f"   Model size: yolov8{model_size}")
    print(f"   Epochs: {epochs}")
    print(f"   Batch size: {batch_size}")
    
    # Check dataset
    dataset_yaml = Path(data_dir) / 'dataset.yaml'
    if not dataset_yaml.exists():
        print(f"❌ Dataset YAML not found at {dataset_yaml}")
        print(f"   Run: python scripts/prepare_dataset.py")
        return
    
    # Train model
    trainer = PestModelTrainer(str(dataset_yaml), output_dir)
    
    try:
        results = trainer.train(
            model_size=model_size,
            epochs=epochs,
            imgsz=640,
            batch_size=batch_size,
            patience=10
        )
        
        print(f"\n✓ Training complete!")
        print(f"  Best model saved to: {output_dir}/pest_detector/weights/best.pt")
        print(f"\n  Next step:")
        print(f"  Copy best model: cp {output_dir}/pest_detector/weights/best.pt ./model/yolov8_pest_classifier.pt")
        
    except Exception as e:
        print(f"\n❌ Training failed: {e}")
        raise


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Train PESTCURE YOLOv8 model")
    parser.add_argument(
        "--data",
        default="./data/dataset",
        help="Dataset directory"
    )
    parser.add_argument(
        "--output",
        default="./model/runs",
        help="Output directory for trained models"
    )
    parser.add_argument(
        "--size",
        default="n",
        choices=["n", "s", "m", "l", "x"],
        help="Model size (n=nano, s=small, m=medium, l=large, x=xlarge)"
    )
    parser.add_argument(
        "--epochs",
        type=int,
        default=50,
        help="Number of training epochs"
    )
    parser.add_argument(
        "--batch",
        type=int,
        default=16,
        help="Batch size"
    )
    
    args = parser.parse_args()
    train_model(args.data, args.output, args.size, args.epochs, args.batch)
