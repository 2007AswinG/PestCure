# PESTCURE - AI Pest Detection System

> 🐛 AI-powered pest detection and smart pest management for farmers

An intelligent system that uses computer vision (YOLOv8) to identify pests from images, assess risk levels based on crop-specific thresholds, and recommend targeted solutions.

## 🎯 System Overview

**How it works:**

1. **Farmer uploads** an insect image from their field
2. **Enters count** (e.g., insects per trap or per plant)  
3. **Selects crop and growth stage**
4. **AI processes** and returns:
   - Species identification with confidence
   - Risk level (🟢🟡🔴) based on count vs. thresholds
   - Beneficial vs. harmful classification
   - Pest information
   - Targeted product recommendations (harmful species only)

**Key Features:**

- ✅ **Fast inference** - YOLOv8 image classification
- ✅ **Smart thresholds** - Species + Crop + Growth Stage specific
- ✅ **Beneficial insect support** - Ladybirds and other helpers
- ✅ **Product links** - Direct to pest management solutions
- ✅ **MVP-ready** - Fully functional with 4 sample pest species

## 📋 Project Structure

```
PESTCURE/
├── backend/                    # FastAPI Python backend
│   ├── app/
│   │   ├── models/            # SQLAlchemy ORM models
│   │   ├── routers/           # API endpoints
│   │   ├── schemas/           # Pydantic request/response models
│   │   ├── ml/
│   │   │   ├── inference.py   # YOLOv8 predictions
│   │   │   └── training.py    # Model training pipeline
│   │   ├── db/
│   │   │   └── init_db.py     # Database initialization
│   │   └── config.py          # Configuration
│   ├── main.py                # FastAPI app entry point
│   ├── requirements.txt
│   └── Dockerfile
│
├── frontend/                   # React web interface
│   ├── src/
│   │   ├── components/        # React components
│   │   ├── pages/             # Page components
│   │   ├── api/               # API client
│   │   └── App.jsx
│   ├── public/
│   ├── package.json
│   └── Dockerfile
│
├── data/                       # Data directory
│   ├── raw/                   # Your pest images
│   │   ├── Aphids/ (50 images)
│   │   ├── Mites/ (50 images)
│   │   ├── Whitefly/ (50 images)
│   │   └── Ladybird/ (50 images)
│   └── dataset/               # YOLOv8 training dataset (created)
│
├── model/                      # ML models directory
│   └── yolov8_pest_classifier.pt (created after training)
│
├── scripts/                    # Utility scripts
│   ├── prepare_dataset.py     # Organize images for training
│   ├── train_model.py         # Train YOLOv8 model
│   └── init_database.py       # Initialize database
│
├── docker-compose.yml          # Docker services orchestration
└── README.md
```

## 🚀 Quick Start (Docker)

### 1. Prepare your data

Place your 200 pest images in this structure:
```
data/raw/
├── Aphids/          (50 JPG/PNG images)
├── Mites/           (50 JPG/PNG images)
├── Whitefly/        (50 JPG/PNG images)
└── Ladybird/        (50 JPG/PNG images)
```

### 2. Organize dataset for training

```bash
python scripts/prepare_dataset.py
```

This creates:
- `data/dataset/` with train/val/test splits
- `data/dataset/dataset.yaml` for YOLOv8

### 3. Train the model (optional - for production)

```bash
python scripts/train_model.py --epochs 50 --batch 16
```

Then copy the best model:
```bash
cp model/runs/pest_detector/weights/best.pt model/yolov8_pest_classifier.pt
```

### 4. Start the application

```bash
docker-compose up --build
```

Services:
- 🌐 **Frontend**: http://localhost:3000
- 🔌 **Backend API**: http://localhost:8000
- 📊 **API Docs**: http://localhost:8000/docs
- 🗄️  **Database**: localhost:5432

## 📝 Local Development (Without Docker)

### Backend Setup

```bash
# Create virtual environment
python -m venv venv
source venv/bin/activate  # Windows: venv\Scripts\activate

# Install dependencies
cd backend
pip install -r requirements.txt

# Setup environment
cp .env.example .env
# Edit .env with your database URL

# Initialize database
python ../scripts/init_database.py

# Run server
python main.py
```

Backend runs on `http://localhost:8000`

### Frontend Setup

```bash
cd frontend

# Install dependencies
npm install

# Setup environment
cp .env.example .env

# Start dev server
npm start
```

Frontend runs on `http://localhost:3000`

## 🤖 API Endpoints

### Image Detection
- `POST /api/images/upload` - Upload image for detection
- `GET /api/images/preview/{image_id}` - Get image preview

### Predictions & Reports
- `POST /api/predictions/generate-report` - Generate full report
- `GET /api/predictions/report/{report_id}` - Retrieve report
- `GET /api/predictions/history` - Get recent detections

### Reference Data
- `GET /api/thresholds/pests` - List all pest species
- `GET /api/thresholds/crops` - List crops
- `GET /api/thresholds/growth-stages` - List growth stages
- `GET /api/thresholds/thresholds` - Get thresholds (with filters)
- `GET /api/thresholds/products` - Get management products

### Admin (Create/Update)
- `POST /api/thresholds/pests` - Create pest species
- `POST /api/thresholds/thresholds` - Create threshold
- `POST /api/thresholds/products` - Create product

[View full API docs at `/docs` when running]

## 💾 Database Schema

### Core Tables
- **pest_species** - Pest information (name, scientific name, beneficial flag)
- **crops** - Crop types (Tomato, Cucumber, Cabbage, Lettuce)
- **growth_stages** - Plant stages (Seedling, Vegetative, Flowering, Fruiting)
- **thresholds** - Economic thresholds (pest + crop + stage = threshold values)
- **products** - Management products with purchase links
- **analysis_reports** - History of pest detection reports

## 🔄 Data Flow (MVP)

### Level 3: Detection
```
Image → YOLOv8 → Species ID + Confidence
```

### Level 4: Risk Assessment
```
Species + Count + Crop + Growth Stage
        ↓
  Threshold Lookup
        ↓
  🟢 / 🟡 / 🔴
```

### Level 5: Solutions
```
Risk Level (harmful species only)
        ↓
  Product Database
        ↓
  Recommended Products + Purchase Links
```

## 📊 Seed Data

The database comes pre-populated with:

**Pest Species** (4):
- Aphids (harmful)
- Spider Mites (harmful)
- Whiteflies (harmful)
- Ladybird (beneficial)

**Crops** (4):
- Tomato, Cucumber, Cabbage, Lettuce

**Growth Stages** (4):
- Seedling, Vegetative, Flowering, Fruiting

**Sample Thresholds**:
- Aphids on Tomato: yellow at 10, red at 25
- Mites on Cucumber: yellow at 5, red at 20
- Whiteflies on Cabbage: yellow at 20, red at 50

**Products** (4):
- Neem Oil (organic, multi-purpose)
- Yellow Sticky Traps (non-toxic)
- Insecticidal Soap (organic)
- Miticide (chemical)

## 🧪 Testing the System

### 1. Via Web Interface
1. Go to http://localhost:3000
2. Upload a pest image (should be one of your 4 species)
3. Enter count (e.g., 15)
4. Select crop (e.g., Tomato)
5. Select growth stage (e.g., Vegetative)
6. View risk assessment and product recommendations

### 2. Via API (cURL)

```bash
# Upload image
curl -X POST -F "file=@insect.jpg" http://localhost:8000/api/images/upload

# Generate report
curl -X POST http://localhost:8000/api/predictions/generate-report \
  -H "Content-Type: application/json" \
  -d '{
    "image_path": "/path/to/image.jpg",
    "species_id": 1,
    "species_name": "Aphids",
    "confidence": 0.95,
    "is_beneficial": false,
    "count": 15,
    "crop_id": 1,
    "growth_stage_id": 2
  }'

# Get all pests
curl http://localhost:8000/api/thresholds/pests
```

## 🎓 ML Model Training

### Your Data Structure
```
4 pest species × 50 images each = 200 images total
```

### Default Split
- Training: 70% (140 images)
- Validation: 20% (40 images)
- Testing: 10% (20 images)

### YOLOv8 Model Sizes
- **nano** (n): ~3.2M params - Fast, low memory (MVP default)
- **small** (s): ~11.2M params - Balanced
- **medium** (m): ~25.9M params - Better accuracy
- **large** (l): ~43.7M params - High accuracy
- **xlarge** (x): ~68.2M params - Best accuracy

### Training Command
```bash
python scripts/train_model.py \
  --size n \
  --epochs 50 \
  --batch 16 \
  --data data/dataset
```

## 🛠 Customization

### Add New Pest Species

1. Add images to `data/raw/NewSpecies/` (50+ images)
2. Re-run `prepare_dataset.py`
3. Re-train model with `train_model.py`
4. Add to database:
```bash
curl -X POST http://localhost:8000/api/thresholds/pests \
  -H "Content-Type: application/json" \
  -d '{
    "name": "New Pest",
    "scientific_name": "Species name",
    "description": "Description",
    "is_beneficial": false
  }'
```

### Add New Thresholds

```bash
curl -X POST http://localhost:8000/api/thresholds/thresholds \
  -H "Content-Type: application/json" \
  -d '{
    "pest_species_id": 1,
    "crop_id": 2,
    "growth_stage_id": 1,
    "yellow_threshold": 10.0,
    "red_threshold": 25.0,
    "recommendation": "Use organic spray if threshold exceeded"
  }'
```

## 📈 Roadmap

- ✅ **Level 1** - Image upload & preview
- ✅ **Level 2** - Species detection (YOLOv8)
- ✅ **Level 3** - Report generation with detection
- ✅ **Level 4** - Risk assessment (count vs thresholds)
- ✅ **Level 5** - Product recommendations
- 🔄 **Level 6** - Multi-language support
- 🔄 **Level 7** - Mobile app (React Native)
- 🔄 **Level 8** - Historical analytics & trend reports

## 🔐 Security Notes (MVP)

- Authentication is placeholder (use JWT in production)
- Database credentials in `.env` (use secrets manager in production)
- API is not rate-limited (add rate limiting middleware in production)
- No input sanitization for file uploads (add virus scanning in production)

## 📞 Support & Troubleshooting

### Common Issues

**"Connection refused" to database?**
```bash
# Ensure PostgreSQL is running
docker-compose up postgres  # or run PostgreSQL locally
```

**"Model not found" error?**
```bash
# Copy pretrained model for testing
cd model
wget https://github.com/ultralytics/assets/releases/download/v8.1.0/yolov8n.pt
```

**Frontend can't reach backend?**
```bash
# Check CORS settings in backend/.env
CORS_ORIGINS=http://localhost:3000
# Restart backend
```

## 📄 License

MIT License - See LICENSE file for details

## 👨‍💻 Contributing

Contributions welcome! Please:
1. Fork the repository
2. Create a feature branch
3. Submit a pull request

## 🙏 Acknowledgments

- **YOLOv8** - Ultralytics
- **FastAPI** - Sebastián Ramírez
- **React** - Facebook
- **PostgreSQL** - PostgreSQL Global Development Group

---

**Built with ❤️ for farmers and agricultural professionals**
