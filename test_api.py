#!/usr/bin/env python
"""Test script to verify new crops and growth stages"""
import requests
import json

BASE_URL = "http://localhost:8000/api/thresholds"

print("=" * 60)
print("Testing PESTCURE API Endpoints")
print("=" * 60)

# Test Crops endpoint
print("\n✓ Testing GET /thresholds/crops")
print("-" * 60)
try:
    response = requests.get(f"{BASE_URL}/crops")
    crops = response.json()
    print(f"Found {len(crops)} crops:")
    for crop in crops:
        print(f"  ID {crop['id']}: {crop['name']}")
    
    # Check if Cotton exists
    cotton_found = any(c['name'] == 'Cotton' for c in crops)
    print(f"\n✓ Cotton found: {cotton_found}")
    
except Exception as e:
    print(f"✗ Error: {e}")

# Test Growth Stages endpoint
print("\n✓ Testing GET /thresholds/growth-stages")
print("-" * 60)
try:
    response = requests.get(f"{BASE_URL}/growth-stages")
    stages = response.json()
    print(f"Found {len(stages)} growth stages:")
    for stage in stages:
        print(f"  ID {stage['id']}: {stage['name']}")
    
    # Check if new stages exist
    required_stages = ["1 to 50 days", "Flowering stage", "Harvest stage"]
    print(f"\nNew growth stages:")
    stage_names = [s['name'] for s in stages]
    for required in required_stages:
        found = required in stage_names
        status = "✓" if found else "✗"
        print(f"  {status} {required}")
    
except Exception as e:
    print(f"✗ Error: {e}")

print("\n" + "=" * 60)
print("Testing Complete")
print("=" * 60)
