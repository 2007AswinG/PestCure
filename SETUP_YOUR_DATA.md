# ✅ Your PESTCURE System - Ready to Go!

## Your Real Pest Data

You have **194 images** of 4 real pest species:

| Pest | Type | Images | Status |
|------|------|--------|--------|
| 🐞 **ladybug beetle** | Beneficial | 50 | Ready |
| 🦋 **Pink Bollworm** | Harmful | 51 | Ready |
| 🐛 **spodoptera moth** | Harmful | 51 | Ready |
| ✨ **whitefly** | Harmful | 50 | Ready |

## Dataset Status

✅ **Organized**: `data/raw/` → `data/dataset/`
- Training: 134 images
- Validation: 38 images
- Testing: 22 images

✅ **Database**: Updated with your real pest names
- Pink Bollworm (pest_id: 1)
- spodoptera moth (pest_id: 2)
- whitefly (pest_id: 3)
- ladybug beetle (pest_id: 4)

## 🚀 Next Steps (Choose One)

### Option 1: Quick Start with Docker (Easiest)

```powershell
# Make sure Docker Desktop is running

# Start all services
docker-compose up --build
```

Then open:
- 🌐 Frontend: http://localhost:3000
- 📊 API Docs: http://localhost:8000/docs
- 🗄️ Database: localhost:5432

### Option 2: Local Development

**Backend:**
```powershell
cd backend
venv\Scripts\activate
pip install -r requirements.txt
python ../scripts/init_database.py  # Setup database (requires PostgreSQL running)
python main.py
```

**Frontend (new terminal):**
```powershell
cd frontend
npm install
npm start
```

### Option 3: Train Custom Model (30-60 min)

For better accuracy on YOUR data:

```powershell
cd backend
venv\Scripts\activate
python ../scripts/train_model.py --epochs 100 --size s
```

Then copy the best model:
```powershell
cp model/runs/pest_detector/weights/best.pt model/yolov8_pest_classifier.pt
```

## 🎯 How It Works

1. **Upload** an image of your pest
2. **AI detects** the species (ladybug beetle, Pink Bollworm, spodoptera moth, or whitefly)
3. **Enter** count + crop + growth stage
4. **Get report** with:
   - 🟢🟡🔴 Risk level (for harmful species)
   - Pest information
   - Recommended products
   - Treatment links

**Beneficial species** (ladybug beetle) show:
- No risk assessment
- "Beneficial — helps control pests naturally, no action needed"
- No products (they're helpful!)

## 📊 API Endpoints

```bash
# Upload image and detect
POST /api/images/upload

# Generate full report
POST /api/predictions/generate-report

# Get pest species
GET /api/thresholds/pests

# Get management products
GET /api/thresholds/products

# View all API endpoints
GET http://localhost:8000/docs
```

## 📝 Database Tables

Pre-populated with:
- ✅ 4 pest species (your real pests)
- ✅ 4 crops (Tomato, Cucumber, Cabbage, Lettuce)
- ✅ 4 growth stages
- ✅ 6 thresholds (pest × crop combinations)
- ✅ 5 products (Neem Oil, Bt, Spinosad, etc.)

## 🧪 Test the System

1. Start the app
2. Go to http://localhost:3000
3. Upload one of your pest images (from `data/raw/`)
4. Enter:
   - Count: 10
   - Crop: Tomato
   - Growth Stage: Vegetative
5. See the AI detection report with risk assessment

## 💾 Your Data Location

```
d:\PESTCURE\
├── data/raw/
│   ├── ladybug beetle/          (50 images)
│   ├── Pink Bollworm/           (51 images)
│   ├── spodoptera moth/         (51 images)
│   └── whitefly/                (50 images)
├── data/dataset/                (organized train/val/test)
└── model/
    └── yolov8_pest_classifier.pt (trained model)
```

## 🔄 System Architecture

```
Your Images (data/raw/)
    ↓
YOLOv8 AI (identify species)
    ↓
+ User Input (count, crop, stage)
    ↓
Threshold Lookup (database)
    ↓
Risk Assessment (🟢🟡🔴)
    ↓
Report + Products + Recommendations
```

## ⚠️ Troubleshooting

| Issue | Solution |
|-------|----------|
| Port 3000/8000 in use | Change ports in docker-compose.yml |
| "No pests detected" | Ensure image is clear, one of your 4 species |
| Database error | Start PostgreSQL or use Docker |
| CORS errors | Check CORS_ORIGINS in backend/.env |

## 📞 Documentation

- [README.md](README.md) - Complete system documentation
- [API.md](API.md) - API endpoints reference
- [QUICKSTART.md](QUICKSTART.md) - 5-minute setup
- [DATA_PREPARATION.md](DATA_PREPARATION.md) - Data organization guide

## 🎓 Next: Run It!

**Recommended approach:**

```powershell
# Make sure Docker is running
docker-compose up --build

# Then open: http://localhost:3000
```

Your system is ready to detect:
- 🐞 ladybug beetle (beneficial - no action needed)
- 🦋 Pink Bollworm (harmful - get products)
- 🐛 spodoptera moth (harmful - get recommendations)
- ✨ whitefly (harmful - get treatment options)

**Happy pest detecting! 🚀**
