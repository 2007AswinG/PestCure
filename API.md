# API Reference - PESTCURE

Base URL: `http://localhost:8000/api` (development)

## Authentication
*Note: Auth is placeholder in MVP. Production should use JWT tokens.*

## 📸 Images Endpoints

### Upload Image for Detection
```
POST /images/upload
Content-Type: multipart/form-data
```

**Request:**
```bash
curl -F "file=@insect.jpg" http://localhost:8000/api/images/upload
```

**Response:**
```json
{
  "image_id": "550e8400-e29b-41d4-a716-446655440000.jpg",
  "image_path": "/app/uploads/550e8400-e29b-41d4-a716-446655440000.jpg",
  "detection": {
    "success": true,
    "detection": {
      "class_id": 0,
      "confidence": 0.95,
      "bbox": [10, 20, 100, 150],
      "species": "Aphids"
    },
    "all_detections": [...]
  },
  "timestamp": "2024-08-14T10:30:00"
}
```

**Status Codes:**
- `200` - Image uploaded successfully
- `400` - Invalid file type
- `413` - File too large (>10MB)

---

### Get Image Preview
```
GET /images/preview/{image_id}
```

**Response:**
```json
{
  "image_id": "550e8400-e29b-41d4-a716-446655440000.jpg",
  "path": "/app/uploads/550e8400-e29b-41d4-a716-446655440000.jpg",
  "url": "/api/images/file/550e8400-e29b-41d4-a716-446655440000.jpg"
}
```

---

## 🎯 Predictions & Reports

### Generate Analysis Report
```
POST /predictions/generate-report
Content-Type: application/json
```

**Request Body:**
```json
{
  "image_path": "/app/uploads/image.jpg",
  "species_id": 1,
  "species_name": "Aphids",
  "confidence": 0.95,
  "is_beneficial": false,
  "count": 15,
  "crop_id": 1,
  "growth_stage_id": 2
}
```

**Response (Harmful Species):**
```json
{
  "report_id": 42,
  "species": "Aphids",
  "confidence": 0.95,
  "is_beneficial": false,
  "risk_level": "YELLOW",
  "count": 15,
  "count_vs_thresholds": {
    "yellow_threshold": 10,
    "red_threshold": 25
  },
  "recommendations": "Monitor closely. Use neem oil spray if threshold exceeded.",
  "products": [
    {
      "id": 1,
      "name": "Neem Oil Spray",
      "type": "Organic",
      "url": "https://example.com/neem-oil",
      "description": "Organic pesticide for aphids, mites, whiteflies"
    }
  ],
  "pest_info": "Small soft-bodied insects that feed on plant sap...",
  "created_at": "2024-08-14T10:35:00"
}
```

**Response (Beneficial Species):**
```json
{
  "report_id": 43,
  "species": "Ladybird",
  "confidence": 0.98,
  "is_beneficial": true,
  "note": "Beneficial species — helps control pests naturally, no action needed",
  "pest_info": "Beneficial beetles that consume large numbers of aphids and mites daily.",
  "created_at": "2024-08-14T10:36:00"
}
```

**Status Codes:**
- `200` - Report generated successfully
- `404` - Pest species not found
- `500` - Report generation failed

---

### Get Report by ID
```
GET /predictions/report/{report_id}
```

**Response:** (Same as generate-report response)

---

### Get Detection History
```
GET /predictions/history?limit=10
```

**Response:**
```json
[
  {
    "id": 43,
    "species_name": "Ladybird",
    "confidence": 0.98,
    "count": 5,
    "risk_level": "BENEFICIAL",
    "created_at": "2024-08-14T10:36:00"
  },
  {
    "id": 42,
    "species_name": "Aphids",
    "confidence": 0.95,
    "count": 15,
    "risk_level": "YELLOW",
    "created_at": "2024-08-14T10:35:00"
  }
  ...
]
```

---

## 📚 Reference Data

### List Pest Species
```
GET /thresholds/pests
```

**Response:**
```json
[
  {
    "id": 1,
    "name": "Aphids",
    "scientific_name": "Aphididae",
    "description": "Small soft-bodied insects that feed on plant sap...",
    "is_beneficial": false,
    "image_url": null,
    "created_at": "2024-08-14T09:00:00"
  },
  {
    "id": 4,
    "name": "Ladybird",
    "scientific_name": "Coccinellidae",
    "description": "Beneficial beetles...",
    "is_beneficial": true,
    "image_url": null,
    "created_at": "2024-08-14T09:00:00"
  }
  ...
]
```

---

### List Crops
```
GET /thresholds/crops
```

**Response:**
```json
[
  {
    "id": 1,
    "name": "Tomato",
    "description": "Solanaceae family",
    "created_at": "2024-08-14T09:00:00"
  },
  {
    "id": 2,
    "name": "Cucumber",
    "description": "Cucurbitaceae family",
    "created_at": "2024-08-14T09:00:00"
  }
  ...
]
```

---

### List Growth Stages
```
GET /thresholds/growth-stages
```

**Response:**
```json
[
  {
    "id": 1,
    "name": "Seedling",
    "description": "Early growth stage",
    "created_at": "2024-08-14T09:00:00"
  },
  {
    "id": 2,
    "name": "Vegetative",
    "description": "Active leaf growth",
    "created_at": "2024-08-14T09:00:00"
  }
  ...
]
```

---

### List Thresholds
```
GET /thresholds/thresholds?pest_id=1&crop_id=1
```

**Query Parameters:**
- `pest_id` (optional) - Filter by pest species
- `crop_id` (optional) - Filter by crop

**Response:**
```json
[
  {
    "id": 1,
    "pest_species_id": 1,
    "crop_id": 1,
    "growth_stage_id": 1,
    "yellow_threshold": 10.0,
    "red_threshold": 25.0,
    "recommendation": "Monitor closely...",
    "created_at": "2024-08-14T09:00:00"
  }
  ...
]
```

---

### List Products
```
GET /thresholds/products?pest_id=1
```

**Query Parameters:**
- `pest_id` (optional) - Filter by target pest

**Response:**
```json
[
  {
    "id": 1,
    "name": "Neem Oil Spray",
    "product_type": "Organic",
    "target_pests": "1,2,3",
    "url": "https://example.com/neem-oil",
    "description": "Organic pesticide effective against...",
    "created_at": "2024-08-14T09:00:00"
  }
  ...
]
```

---

### Get Product by ID
```
GET /thresholds/products/{product_id}
```

---

## ➕ Admin Endpoints (Create/Update)

### Create Pest Species
```
POST /thresholds/pests
Content-Type: application/json
```

**Request:**
```json
{
  "name": "Beetles",
  "scientific_name": "Coleoptera",
  "description": "Hardened-wing beetles that feed on leaves",
  "is_beneficial": false,
  "image_url": "https://example.com/beetle.jpg"
}
```

**Response:** (Same structure as GET /pests)

---

### Create Threshold
```
POST /thresholds/thresholds
Content-Type: application/json
```

**Request:**
```json
{
  "pest_species_id": 1,
  "crop_id": 2,
  "growth_stage_id": 3,
  "yellow_threshold": 12.0,
  "red_threshold": 30.0,
  "recommendation": "Use recommended pesticide"
}
```

**Response:** (Same structure as GET /thresholds)

---

### Create Product
```
POST /thresholds/products
Content-Type: application/json
```

**Request:**
```json
{
  "name": "BioPesticide X",
  "product_type": "Organic",
  "target_pests": "1,2",
  "url": "https://example.com/biopesticide-x",
  "description": "Effective against multiple pests"
}
```

**Response:** (Same structure as GET /products)

---

## 🔐 Error Responses

All errors follow this format:

```json
{
  "detail": "Error message describing what went wrong"
}
```

**Common Status Codes:**
- `200` - Success
- `201` - Created
- `400` - Bad request (invalid parameters)
- `404` - Resource not found
- `413` - Payload too large
- `500` - Server error

---

## 📊 Data Models

### Risk Level Enum
```
GREEN  - Safe (count < yellow_threshold)
YELLOW - Caution (yellow_threshold ≤ count < red_threshold)
RED    - High Risk (count ≥ red_threshold)
```

### Pest Classification
```
is_beneficial = false  → Shows risk, products, recommendations
is_beneficial = true   → Shows note, no risk level, no products
```

---

## 🧪 Example Workflow

1. **Upload image:**
```bash
curl -F "file=@aphid.jpg" http://localhost:8000/api/images/upload
# Returns: image_id and initial detection
```

2. **Get crops and stages:**
```bash
curl http://localhost:8000/api/thresholds/crops
curl http://localhost:8000/api/thresholds/growth-stages
```

3. **Generate report:**
```bash
curl -X POST http://localhost:8000/api/predictions/generate-report \
  -H "Content-Type: application/json" \
  -d '{
    "image_path": "/app/uploads/...",
    "species_id": 1,
    "species_name": "Aphids",
    "confidence": 0.95,
    "is_beneficial": false,
    "count": 15,
    "crop_id": 1,
    "growth_stage_id": 2
  }'
# Returns: Full report with risk assessment and products
```

4. **Get report history:**
```bash
curl http://localhost:8000/api/predictions/history?limit=10
```

---

## 📖 Interactive API Documentation

When the backend is running, visit: **http://localhost:8000/docs**

This provides an interactive Swagger UI where you can:
- See all endpoints
- View request/response schemas
- Test endpoints directly
