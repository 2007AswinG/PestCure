# Data Preparation Guide - PESTCURE

## Your 200 Pest Images Setup

You have 4 pest species with 50 images each (200 total). This guide explains how to organize them for the system.

## 📁 Expected Folder Structure

```
data/raw/
├── Aphids/              ← 50 images
├── Mites/               ← 50 images
├── Whitefly/            ← 50 images
└── Ladybird/            ← 50 images
```

## 🖼️ Image Requirements

**Format:**
- JPG, JPEG, PNG
- Minimum 640x480 pixels
- Maximum 10MB per image
- Clear, well-lit photos

**Content:**
- Each folder must contain only images of that species
- Insect should be clearly visible
- Various angles and lighting recommended
- Include images at different magnifications

**Example filenames:**
```
Aphids/
  ├── aphid_001.jpg
  ├── aphid_002.jpg
  ├── aphid_003_on_leaf.jpg
  ├── aphid_cluster.jpg
  ├── green_aphid.jpg
  └── ... (total 50 images)

Mites/
  ├── mite_001.jpg
  ├── spider_mite_web.jpg
  ├── red_mite.jpg
  └── ... (total 50 images)

Whitefly/
  ├── whitefly_001.jpg
  ├── whitefly_colony.jpg
  ├── whitefly_eggs.jpg
  └── ... (total 50 images)

Ladybird/
  ├── ladybird_001.jpg
  ├── ladybird_spotted.jpg
  ├── ladybird_eating.jpg
  └── ... (total 50 images)
```

## 🔄 Data Flow

```
Raw Images (data/raw/)
    ↓
prepare_dataset.py
    ↓
Organized Dataset (data/dataset/)
    ├── images/
    │   ├── train/    (70% = 140 images)
    │   ├── val/      (20% = 40 images)
    │   └── test/     (10% = 20 images)
    └── dataset.yaml  (YOLOv8 config)
    ↓
train_model.py (Optional - for production)
    ↓
Trained Model (model/yolov8_pest_classifier.pt)
```

## 📊 Default Split Ratios

The `prepare_dataset.py` script automatically splits your data:

| Set | Ratio | Count | Purpose |
|-----|-------|-------|---------|
| Training | 70% | 140 images | Model learning |
| Validation | 20% | 40 images | Hyperparameter tuning |
| Testing | 10% | 20 images | Final evaluation |

**Per species:**
- Training: 35 images per species
- Validation: 10 images per species
- Testing: 5 images per species

## 🚀 Step 1: Copy Your Images

1. **Get your 200 images**
   - Aphids: 50 images
   - Mites: 50 images
   - Whitefly: 50 images
   - Ladybird: 50 images

2. **Organize them:**
   ```bash
   mkdir -p data/raw/Aphids data/raw/Mites data/raw/Whitefly data/raw/Ladybird
   # Copy images to respective folders
   ```

3. **Verify structure:**
   ```bash
   find data/raw -type f -name "*.jpg" -o -name "*.png" | wc -l
   # Should output: 200
   ```

## 🔧 Step 2: Prepare Dataset

Run the preparation script:

```bash
python scripts/prepare_dataset.py
```

**What it does:**
- ✓ Creates `data/dataset/` folder structure
- ✓ Randomly splits images into train/val/test
- ✓ Copies images to appropriate folders
- ✓ Generates `dataset.yaml` for YOLOv8

**Output:**
```
data/dataset/
├── images/
│   ├── train/
│   │   ├── Aphids_aphid_001.jpg
│   │   ├── Aphids_aphid_002.jpg
│   │   ├── Mites_mite_045.jpg
│   │   └── ... (140 images)
│   ├── val/
│   │   └── ... (40 images)
│   └── test/
│       └── ... (20 images)
└── dataset.yaml
```

**Advanced options:**
```bash
# Custom train/val/test split (60/20/20)
python scripts/prepare_dataset.py --train-ratio 0.6 --val-ratio 0.2

# Custom input/output directories
python scripts/prepare_dataset.py --input ./my_images --output ./training_data
```

## 🤖 Step 3: Train Model (Optional)

For production, train on your data:

```bash
python scripts/train_model.py
```

**Parameters:**
```bash
# Full customization
python scripts/train_model.py \
  --size n \          # Model size: n, s, m, l, x
  --epochs 100 \      # Training epochs
  --batch 16 \        # Batch size
  --data data/dataset # Dataset path
```

**Model size recommendations:**
- **nano (n)**: 3.2M params, 100MB GPU - Fastest, MVP default
- **small (s)**: 11.2M params, 400MB GPU - Good balance
- **medium (m)**: 25.9M params, 800MB GPU - Better accuracy
- **large (l)**: 43.7M params, 1.4GB GPU - High accuracy
- **xlarge (x)**: 68.2M params, 2.2GB GPU - Best accuracy

**For MVP:**
- Use default nano model (fast, low memory)
- Pre-trained on COCO dataset
- No training needed

**For production:**
- Train medium or large model
- 50-100 epochs
- Monitor validation metrics

## 📈 Training Output

After training, you'll get:
```
model/runs/pest_detector/
├── weights/
│   ├── best.pt      ← Copy this to model/yolov8_pest_classifier.pt
│   └── last.pt
├── results.csv
└── plots/           ← Training curves and confusion matrix
```

**Copy best model to production:**
```bash
cp model/runs/pest_detector/weights/best.pt model/yolov8_pest_classifier.pt
```

## 🧪 Testing Your Setup

1. **Start the application:**
   ```bash
   docker-compose up --build
   ```

2. **Open browser:** http://localhost:3000

3. **Test with sample image:**
   - Upload one of your images
   - Select: Crop = Tomato, Stage = Vegetative, Count = 5
   - See if species is correctly identified

4. **Check detection accuracy:**
   - If confidence < 70%, recheck image quality
   - If multiple species detected, review training data
   - If no detection, ensure image is properly organized

## ⚠️ Troubleshooting

### "No pests detected"
- ✓ Image quality: Check if image is clear, in focus, well-lit
- ✓ Image size: Ensure at least 640x480 pixels
- ✓ Species: Verify image matches one of the 4 trained species

### Low confidence (<70%)
- ✓ Train custom model with more epochs
- ✓ Add more similar images to training set
- ✓ Improve image lighting and focus

### Model training fails
- ✓ Verify dataset.yaml exists in data/dataset/
- ✓ Check GPU/CUDA availability: `nvidia-smi`
- ✓ Reduce batch size if GPU memory errors

### Dataset preparation fails
- ✓ Ensure all folders have images
- ✓ Check file extensions (.jpg, .png)
- ✓ Verify at least 1 image per folder

## 📝 Custom Species Setup

To add more pest species:

1. **Add new folder:**
   ```bash
   mkdir data/raw/NewPest
   # Copy 50+ images into it
   ```

2. **Re-prepare dataset:**
   ```bash
   python scripts/prepare_dataset.py
   ```

3. **Retrain model:**
   ```bash
   python scripts/train_model.py --epochs 100
   ```

4. **Add to database:**
   ```bash
   curl -X POST http://localhost:8000/api/thresholds/pests \
     -H "Content-Type: application/json" \
     -d '{
       "name": "NewPest",
       "scientific_name": "Scientific name",
       "description": "Description",
       "is_beneficial": false
     }'
   ```

## 💡 Best Practices

1. **Image Quality:**
   - Use consistent lighting
   - Ensure insect is in focus
   - Include multiple angles and life stages

2. **Balance:**
   - Approximately equal images per species
   - Mix of different sizes/magnifications
   - Variety of backgrounds

3. **Labeling:**
   - Use clear, descriptive filenames
   - Keep original names if using external datasets

4. **Versioning:**
   - Keep raw images unchanged
   - Document any preprocessing
   - Track model training runs

## 📚 Example: Aphid Images

For the Aphids folder, include variety:
- Close-up macro shots
- Wide shots showing damage
- On different plants (tomato, cucumber, lettuce, etc.)
- Different colors (green, yellow, brown aphids)
- Clusters and individual insects
- Various plant parts (leaves, stems, flowers)

This variety improves model robustness.

---

**Ready?** Run `python scripts/prepare_dataset.py` to get started!
