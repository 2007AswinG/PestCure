# Quick Start - PESTCURE

## 5-Minute Setup

### Prerequisites
- Docker & Docker Compose (or Python 3.11+, Node.js 18+, PostgreSQL 15)
- Your 200 pest images in `data/raw/` (organized by species)

### Option 1: Docker (Recommended for MVP)

```bash
# 1. Prepare dataset
python scripts/prepare_dataset.py

# 2. Start all services
docker-compose up --build

# 3. Open browser
# Frontend: http://localhost:3000
# API: http://localhost:8000
```

### Option 2: Local Development

**Backend:**
```bash
cd backend
python -m venv venv
source venv/bin/activate
pip install -r requirements.txt
python ../scripts/init_database.py  # Initialize DB
python main.py
```

**Frontend:**
```bash
cd frontend
npm install
npm start
```

## Usage

1. **Go to**: http://localhost:3000
2. **Upload**: Select a pest image from your dataset
3. **Enter**: 
   - Count (e.g., 15 insects per trap)
   - Crop type (e.g., Tomato)
   - Growth stage (e.g., Vegetative)
4. **Get Report**:
   - Species identification
   - Risk level (🟢🟡🔴)
   - Recommendations
   - Product links

## API Examples

```bash
# Upload image
curl -F "file=@insect.jpg" http://localhost:8000/api/images/upload

# Generate report
curl -X POST http://localhost:8000/api/predictions/generate-report \
  -H "Content-Type: application/json" \
  -d '{
    "species_id": 1,
    "species_name": "Aphids",
    "confidence": 0.95,
    "count": 15,
    "crop_id": 1,
    "growth_stage_id": 2,
    "is_beneficial": false,
    "image_path": "/path/to/image.jpg"
  }'

# List pests
curl http://localhost:8000/api/thresholds/pests
```

## Troubleshooting

| Issue | Solution |
|-------|----------|
| Port 3000/8000 already in use | Change ports in `docker-compose.yml` |
| Database connection error | Check PostgreSQL is running (`docker-compose up postgres`) |
| No images detected | Ensure images are JPG/PNG and one of the 4 trained species |
| CORS errors | Verify `CORS_ORIGINS` in `backend/.env` |

## Next Steps

1. **Train your own model** (if using production data):
   ```bash
   python scripts/train_model.py --epochs 100
   ```

2. **Add more pest species**: Upload images and retrain

3. **Deploy to production**: Use cloud services (AWS, GCP, Azure)

4. **Mobile app**: Extend with React Native

---

**Need help?** See [README.md](README.md) for full documentation
