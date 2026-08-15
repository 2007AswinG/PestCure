#!/bin/bash

# PESTCURE Setup & Run Guide
# Complete setup instructions for the pest detection system

echo "🐛 PESTCURE - AI Pest Detection System Setup"
echo "=============================================="
echo ""

# Step 1: Check requirements
echo "Step 1: Checking requirements..."
command -v docker &> /dev/null && echo "✓ Docker installed" || echo "✗ Docker not found"
command -v docker-compose &> /dev/null && echo "✓ Docker Compose installed" || echo "✗ Docker Compose not found"
command -v python3 &> /dev/null && echo "✓ Python 3 installed" || echo "✗ Python 3 not found"
echo ""

# Step 2: Prepare data
echo "Step 2: Preparing dataset..."
echo "Make sure you have 200 pest images in data/raw/"
echo "Structure:"
echo "  data/raw/Aphids/      (50 images)"
echo "  data/raw/Mites/       (50 images)"
echo "  data/raw/Whitefly/    (50 images)"
echo "  data/raw/Ladybird/    (50 images)"
echo ""

read -p "Continue? (y/n) " -n 1 -r
echo
if [[ $REPLY =~ ^[Yy]$ ]]; then
    echo "Running prepare_dataset.py..."
    python3 scripts/prepare_dataset.py
    echo "✓ Dataset prepared!"
else
    echo "Skipping dataset preparation"
fi
echo ""

# Step 3: Optional model training
echo "Step 3: Model Training (Optional)"
echo "For MVP, a pretrained model will be used."
echo "To train on your data: python scripts/train_model.py"
echo ""

# Step 4: Start services
echo "Step 4: Starting services with Docker Compose..."
echo ""
docker-compose up --build

echo ""
echo "✓ Setup complete!"
echo ""
echo "Services:"
echo "  🌐 Frontend: http://localhost:3000"
echo "  🔌 Backend API: http://localhost:8000"
echo "  📊 API Docs: http://localhost:8000/docs"
echo "  🗄️  Database: localhost:5432"
echo ""
echo "Next: Open http://localhost:3000 in your browser!"
