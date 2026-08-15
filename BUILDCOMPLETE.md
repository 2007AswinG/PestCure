# 🐛 PESTCURE - Build Complete!

## What Was Built

Your complete AI pest detection system is ready. Here's what you have:

### ✅ Backend (FastAPI + Python)
- RESTful API with 15+ endpoints
- PostgreSQL database with schema for pests, crops, thresholds, products
- YOLOv8 image classification integration
- Complete CRUD operations for reference data
- Risk assessment logic (count vs thresholds)

### ✅ Frontend (React + Tailwind CSS)
- Beautiful, farmer-friendly web interface
- 3-step workflow: Upload → Enter Details → View Report
- Responsive design (mobile-friendly)
- Real-time image preview
- Risk indicators (🟢🟡🔴) and product recommendations

### ✅ ML Pipeline
- YOLOv8 inference ready
- Training script for custom models
- Dataset preparation script
- Support for 4 pest species (expandable)

### ✅ Database
- Pre-populated with seed data
- 4 pest species (Aphids, Mites, Whitefly, Ladybird)
- 4 crops (Tomato, Cucumber, Cabbage, Lettuce)
- 4 growth stages (Seedling, Vegetative, Flowering, Fruiting)
- Sample thresholds and products

### ✅ DevOps
- Docker & Docker Compose setup
- Single command deployment
- PostgreSQL containerized
- Production-ready configuration

### ✅ Documentation
- Complete README with architecture
- API reference with examples
- Data preparation guide
- Quick start guide
- Setup scripts for Windows and Linux

---

## 📂 Project Structure

```
PESTCURE/
├── backend/              # FastAPI application
├── frontend/             # React web app
├── data/                 # Your images go here
├── model/                # ML models
├── scripts/              # Utilities (setup, training, DB init)
├── docker-compose.yml    # Services orchestration
├── README.md             # Full documentation
├── QUICKSTART.md         # 5-minute setup
├── API.md                # API reference
├── DATA_PREPARATION.md   # Image organization guide
└── STRUCTURE.md          # Folder structure reference
```

---

## 🚀 Next Steps (In Order)

### 1. **Organize Your 200 Images** (5 minutes)
```
Create this structure:
data/raw/
  ├── Aphids/          (put 50 images here)
  ├── Mites/           (put 50 images here)
  ├── Whitefly/        (put 50 images here)
  └── Ladybird/        (put 50 images here)
```

**See:** [DATA_PREPARATION.md](DATA_PREPARATION.md) for detailed guide

### 2. **Prepare Dataset** (2 minutes)
```bash
python scripts/prepare_dataset.py
```

This creates:
- `data/dataset/` with train/val/test splits (70/20/10)
- `data/dataset/dataset.yaml` for YOLOv8
- Shuffled, balanced dataset ready for training

### 3. **Start the System** (Choose one)

**Option A: Docker (Easiest for MVP)**
```bash
# Windows
setup.bat

# macOS/Linux
bash setup.sh

# Or manually:
docker-compose up --build
```

**Option B: Local Development**
```bash
# Backend
cd backend
python -m venv venv
source venv/bin/activate  # Windows: venv\Scripts\activate
pip install -r requirements.txt
python ../scripts/init_database.py
python main.py

# Frontend (new terminal)
cd frontend
npm install
npm start
```

### 4. **Test the System** (5 minutes)
1. Open http://localhost:3000
2. Upload one of your pest images
3. Enter: Count=10, Crop=Tomato, Stage=Vegetative
4. Check if species is identified correctly
5. Review risk assessment and recommendations

### 5. **Optional: Train Custom Model** (30-60 minutes)
```bash
# For better accuracy on production data
python scripts/train_model.py --epochs 100 --size s

# Then copy the best model:
cp model/runs/pest_detector/weights/best.pt model/yolov8_pest_classifier.pt
```

**Model size recommendations:**
- MVP: Use default nano (fast)
- Production: Use small/medium (better accuracy)

---

## 🎯 System Overview

### Data Flow
```
1. UPLOAD IMAGE
   ↓
2. AI DETECTION (YOLOv8)
   Species: Aphids
   Confidence: 95%
   ↓
3. USER INPUT
   Count: 15
   Crop: Tomato
   Growth Stage: Vegetative
   ↓
4. RISK ASSESSMENT
   Lookup threshold for: Aphids + Tomato + Vegetative
   Your count (15) vs Yellow (10) vs Red (25)
   Result: 🟡 YELLOW
   ↓
5. REPORT
   - Species: Aphids
   - Risk: 🟡 Caution
   - Recommendation: Use neem oil spray
   - Products: [Neem Oil, Insecticidal Soap]
   - Links: Direct to buy
```

### Report Types

**Harmful Species:**
```json
{
  "species": "Aphids",
  "risk_level": "YELLOW",  // 🟢🟡🔴
  "count": 15,
  "count_vs_thresholds": {"yellow": 10, "red": 25},
  "recommendations": "...",
  "products": [...]  // With purchase links
}
```

**Beneficial Species:**
```json
{
  "species": "Ladybird",
  "note": "Beneficial — helps control pests naturally, no action needed",
  "products": []  // Empty for beneficial
}
```

---

## 🔑 Key Technologies

| Component | Technology | Version |
|-----------|-----------|---------|
| **Backend** | FastAPI | 0.104+ |
| **Frontend** | React | 18.2+ |
| **Database** | PostgreSQL | 15 |
| **ML** | YOLOv8 | 8.0+ |
| **Python** | - | 3.11+ |
| **Node.js** | - | 18+ |
| **Container** | Docker | Latest |

---

## 📚 Documentation Map

| Document | Purpose | Read Time |
|----------|---------|-----------|
| [QUICKSTART.md](QUICKSTART.md) | Get running in 5 minutes | 5 min |
| [README.md](README.md) | Complete system overview | 20 min |
| [API.md](API.md) | API endpoints and examples | 15 min |
| [DATA_PREPARATION.md](DATA_PREPARATION.md) | Image organization | 10 min |
| [STRUCTURE.md](STRUCTURE.md) | Folder structure | 5 min |

---

## 🔌 API Endpoints Summary

**Images:**
- `POST /api/images/upload` - Upload for detection

**Predictions:**
- `POST /api/predictions/generate-report` - Full analysis
- `GET /api/predictions/report/{id}` - Retrieve report
- `GET /api/predictions/history` - Recent detections

**Reference Data:**
- `GET /api/thresholds/pests` - Pest list
- `GET /api/thresholds/crops` - Crop list
- `GET /api/thresholds/growth-stages` - Growth stages
- `GET /api/thresholds/thresholds` - Risk thresholds
- `GET /api/thresholds/products` - Management products

**Admin:**
- `POST /api/thresholds/pests` - Add pest species
- `POST /api/thresholds/thresholds` - Add threshold
- `POST /api/thresholds/products` - Add product

[View full API docs in browser at http://localhost:8000/docs]

---

## 💡 Tips & Tricks

### Quick Testing
```bash
# Test API without frontend
curl -F "file=@test_image.jpg" http://localhost:8000/api/images/upload

# View API docs (interactive)
# Browser: http://localhost:8000/docs
```

### Database Access
```bash
# Connect directly to PostgreSQL
psql -h localhost -U pestcure -d pestcure_db -W
# Password: pestcure_dev_password (in docker-compose)

# Or use pgAdmin (add to docker-compose.yml)
```

### Model Improvement
```bash
# After training, check metrics
ls model/runs/pest_detector/plots/
# confusion_matrix.png, results.csv, etc.
```

### Scale Up
1. Add more images to data/raw/
2. Add new species folder
3. Re-run: prepare_dataset.py → train_model.py
4. Update database with new thresholds
5. Restart system

---

## ⚠️ Troubleshooting

| Problem | Solution |
|---------|----------|
| Port already in use | Change ports in docker-compose.yml |
| Image not detected | Verify image quality, ensure one of 4 species |
| Database connection error | Wait for PostgreSQL to start, check .env |
| CORS errors | Update CORS_ORIGINS in backend/.env |
| Low confidence | Train custom model with --epochs 100 |
| Out of GPU memory | Reduce --batch size or use --size n (nano) |

See [README.md](README.md) for more troubleshooting.

---

## 📊 What's Included

✅ Complete backend API (FastAPI, SQLAlchemy, PostgreSQL)
✅ Beautiful frontend (React, Tailwind CSS, responsive)
✅ ML inference ready (YOLOv8 integration)
✅ Database schema with seed data
✅ Docker containerization
✅ Training pipeline scripts
✅ Data preparation automation
✅ Comprehensive documentation
✅ API documentation (Swagger)
✅ Setup scripts (Windows, Linux, macOS)
✅ Example data and configurations

---

## 🎓 Architecture

```
┌─────────────────────────────────────────┐
│         FARMER / WEB BROWSER            │
└──────────────┬──────────────────────────┘
               │
        ┌──────▼──────┐
        │   Frontend  │
        │   (React)   │
        │ Port: 3000  │
        └──────┬──────┘
               │ (HTTP/JSON)
        ┌──────▼──────────┐
        │  FastAPI Backend│
        │  Port: 8000     │
        │  - API Handlers │
        │  - Business Logic
        └──────┬──────────┘
               │
        ┌──────┼──────────┐
        │      │          │
  ┌─────▼──┐ ┌─▼────────┐
  │ YOLOv8 │ │PostgreSQL│
  │  (ML)  │ │Database  │
  │        │ │          │
  └────────┘ └──────────┘
```

---

## 🌱 Growth Path

**Phase 1: MVP (Current)** ✅
- 4 pest species
- Basic thresholds
- Simple UI
- Development deployment

**Phase 2: Enhancement**
- Train on your specific data
- Add more pest species
- Improve thresholds with field data
- Mobile app

**Phase 3: Production**
- Multiple language support
- Advanced analytics
- Historical reports
- Integration with agricultural APIs
- Marketing & deployment

**Phase 4: Scale**
- Multi-tenant support
- Premium features
- Field team management
- Offline mode

---

## 🆘 Getting Help

1. **System not starting?** → Check [QUICKSTART.md](QUICKSTART.md)
2. **Data organization?** → See [DATA_PREPARATION.md](DATA_PREPARATION.md)
3. **API questions?** → Read [API.md](API.md)
4. **Architecture?** → Review [README.md](README.md)
5. **Folder structure?** → Look at [STRUCTURE.md](STRUCTURE.md)

---

## 📞 Next: Run It!

Ready to build? Here's your 3-step startup:

```bash
# 1. Organize your 200 images in data/raw/

# 2. Prepare dataset
python scripts/prepare_dataset.py

# 3. Start system
docker-compose up --build

# 4. Open http://localhost:3000 🚀
```

---

**Built with ❤️ for farmers**

*Questions? Check the docs. Issues? See README troubleshooting.*

**Start now:** `python scripts/prepare_dataset.py`
