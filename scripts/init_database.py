#!/usr/bin/env python
"""
Database initialization script

Sets up the PostgreSQL database with the schema and seed data for reference
tables (crops, growth stages, pest species, thresholds, products).
"""

import sys
from pathlib import Path
import logging

# Add backend to path
sys.path.insert(0, str(Path(__file__).parent.parent / 'backend'))

from app.db.init_db import init_db

if __name__ == "__main__":
    logging.basicConfig(
        level=logging.INFO,
        format='%(asctime)s - %(levelname)s - %(message)s'
    )
    
    print("🗄️  Initializing PESTCURE database...")
    try:
        init_db()
        print("✓ Database initialization successful!")
        print("\n  Tables created:")
        print("    - pest_species")
        print("    - crops")
        print("    - growth_stages")
        print("    - thresholds")
        print("    - products")
        print("    - analysis_reports")
    except Exception as e:
        print(f"\n❌ Database initialization failed: {e}")
        sys.exit(1)
