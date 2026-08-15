#!/usr/bin/env python
"""
Data preparation script for pest images

Organizes your 200 pest images (4 species x 50 images each) into the YOLOv8 
expected directory structure for training.

Expected input structure:
data/raw/
  - Aphids/ (50 images)
  - Mites/ (50 images)
  - Whitefly/ (50 images)
  - Ladybird/ (50 images)

Output structure will be created:
data/dataset/
  images/
    train/ (70% of images)
    val/ (20% of images)
    test/ (10% of images)
  labels/
    train/
    val/
    test/
"""

import os
import shutil
import random
from pathlib import Path
import argparse


def prepare_dataset(
    input_dir: str = "./data/raw",
    output_dir: str = "./data/dataset",
    train_ratio: float = 0.7,
    val_ratio: float = 0.2,
):
    """
    Organize pest images into train/val/test splits
    """
    output_path = Path(output_dir)
    
    # Create directory structure
    for split in ['train', 'val', 'test']:
        (output_path / 'images' / split).mkdir(parents=True, exist_ok=True)
        # (output_path / 'labels' / split).mkdir(parents=True, exist_ok=True)
    
    class_mapping = {}
    class_id = 0
    
    # Process each pest species folder
    species_dir = Path(input_dir)
    
    for pest_folder in sorted(species_dir.iterdir()):
        if not pest_folder.is_dir():
            continue
        
        species_name = pest_folder.name
        class_mapping[species_name] = class_id
        
        print(f"Processing {species_name} (class {class_id})...")
        
        # Get all images
        images = list(pest_folder.glob("*.jpg")) + list(pest_folder.glob("*.png"))
        images = list(images)
        
        if not images:
            print(f"  ⚠️  No images found in {pest_folder}")
            class_id += 1
            continue
        
        print(f"  Found {len(images)} images")
        
        # Shuffle and split
        random.shuffle(images)
        
        train_count = int(len(images) * train_ratio)
        val_count = int(len(images) * val_ratio)
        
        train_images = images[:train_count]
        val_images = images[train_count:train_count + val_count]
        test_images = images[train_count + val_count:]
        
        # Copy images
        for img in train_images:
            dest_name = f"{species_name.replace(' ', '_')}_{img.name}"
            shutil.copy(
                img,
                output_path / 'images' / 'train' / dest_name
            )
        
        for img in val_images:
            dest_name = f"{species_name.replace(' ', '_')}_{img.name}"
            shutil.copy(
                img,
                output_path / 'images' / 'val' / dest_name
            )
        
        for img in test_images:
            dest_name = f"{species_name.replace(' ', '_')}_{img.name}"
            shutil.copy(
                img,
                output_path / 'images' / 'test' / dest_name
            )
        
        print(f"  ✓ Copied: {len(train_images)} train, {len(val_images)} val, {len(test_images)} test")
        
        class_id += 1
    
    # Create dataset.yaml for YOLOv8
    yaml_content = f"""path: {output_path.absolute()}
train: images/train
val: images/val
test: images/test

nc: {class_id}
names: {list(sorted(class_mapping.keys()))}
"""
    
    with open(output_path / 'dataset.yaml', 'w') as f:
        f.write(yaml_content)
    
    print(f"\n✓ Dataset prepared successfully!")
    print(f"  Output: {output_path}")
    print(f"  Classes: {class_mapping}")
    print(f"\nNext steps:")
    print(f"  1. Run: python scripts/train_model.py")
    print(f"  2. Copy the best model to: ./model/yolov8_pest_classifier.pt")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Prepare pest detection dataset")
    parser.add_argument(
        "--input",
        default="./data/raw",
        help="Input directory with pest species folders"
    )
    parser.add_argument(
        "--output",
        default="./data/dataset",
        help="Output directory for organized dataset"
    )
    parser.add_argument(
        "--train-ratio",
        type=float,
        default=0.7,
        help="Ratio of training data"
    )
    parser.add_argument(
        "--val-ratio",
        type=float,
        default=0.2,
        help="Ratio of validation data (rest goes to test)"
    )
    
    args = parser.parse_args()
    prepare_dataset(args.input, args.output, args.train_ratio, args.val_ratio)
