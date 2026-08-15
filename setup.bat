REM PESTCURE Setup & Run Guide (Windows)
REM Complete setup instructions for the pest detection system

@echo off
setlocal enabledelayedexpansion

echo.
echo 🐛 PESTCURE - AI Pest Detection System Setup
echo =============================================
echo.

REM Step 1: Check requirements
echo Step 1: Checking requirements...
where docker >nul 2>nul && echo ✓ Docker installed || echo ✗ Docker not found
where python >nul 2>nul && echo ✓ Python installed || echo ✗ Python not found
echo.

REM Step 2: Prepare data
echo Step 2: Preparing dataset...
echo Make sure you have 200 pest images in data/raw/
echo Structure:
echo   data/raw/Aphids/      (50 images)
echo   data/raw/Mites/       (50 images)
echo   data/raw/Whitefly/    (50 images)
echo   data/raw/Ladybird/    (50 images)
echo.

set /p continue="Continue? (y/n): "
if /i "%continue%"=="y" (
    echo Running prepare_dataset.py...
    python scripts/prepare_dataset.py
    echo ✓ Dataset prepared!
) else (
    echo Skipping dataset preparation
)
echo.

REM Step 3: Start services
echo Step 3: Starting services with Docker Compose...
echo.
docker-compose up --build

echo.
echo ✓ Setup complete!
echo.
echo Services:
echo   🌐 Frontend: http://localhost:3000
echo   🔌 Backend API: http://localhost:8000
echo   📊 API Docs: http://localhost:8000/docs
echo   🗄️  Database: localhost:5432
echo.
echo Next: Open http://localhost:3000 in your browser!
echo.

pause
