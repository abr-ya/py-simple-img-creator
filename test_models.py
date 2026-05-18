#!/usr/bin/env python3
"""
Test script to find working Hugging Face models for image generation
"""

import requests
import os

HF_TOKEN = os.environ.get("HF_TOKEN", None)

# List of models to try
MODELS_TO_TEST = [
    "stabilityai/stable-diffusion-2-1",
    "runwayml/stable-diffusion-v1-5",
    "CompVis/stable-diffusion-v1-4",
    "stabilityai/stable-diffusion-xl-base-1.0",
    "prompthero/openjourney",
    "dreamlike-art/dreamlike-photoreal-2.0",
    "SG161222/Realistic_Vision_V2.0",
]

def test_model(model_name):
    """Test if a model is accessible"""
    url = f"https://api-inference.huggingface.co/models/{model_name}"
    headers = {}
    if HF_TOKEN:
        headers["Authorization"] = f"Bearer {HF_TOKEN}"

    payload = {"inputs": "test"}

    try:
        response = requests.post(url, headers=headers, json=payload, timeout=10)
        return response.status_code, response.text[:200]
    except Exception as e:
        return None, str(e)

print("Testing Hugging Face models...")
print(f"Token set: {'Yes' if HF_TOKEN else 'No'}\n")

for model in MODELS_TO_TEST:
    print(f"Testing: {model}")
    status, message = test_model(model)
    if status == 200:
        print(f"  ✓ WORKS! Status: {status}")
    elif status == 503:
        print(f"  ⏳ Model loading (503) - might work after waiting")
    else:
        print(f"  ✗ Failed: {status} - {message}")
    print()
