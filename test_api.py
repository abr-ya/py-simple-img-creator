#!/usr/bin/env python3
"""
Test new Hugging Face Inference API endpoints
"""

import requests
import os

HF_TOKEN = os.environ.get("HF_TOKEN", None)

if not HF_TOKEN:
    print("ERROR: HF_TOKEN not set!")
    exit(1)

# Try the correct API endpoint format
model = "stabilityai/stable-diffusion-2-1"

# New serverless inference API endpoint
url = f"https://api-inference.huggingface.co/models/{model}"

headers = {
    "Authorization": f"Bearer {HF_TOKEN}",
    "Content-Type": "application/json"
}

payload = {
    "inputs": "a test image of a cat"
}

print(f"Testing model: {model}")
print(f"URL: {url}")
print(f"Token: {HF_TOKEN[:10]}...")
print("\nSending request...")

try:
    response = requests.post(url, headers=headers, json=payload, timeout=30)
    print(f"\nStatus code: {response.status_code}")
    print(f"Headers: {dict(response.headers)}")

    if response.status_code == 200:
        print(f"✓ SUCCESS! Image size: {len(response.content)} bytes")
        # Save test image
        with open("test_output.png", "wb") as f:
            f.write(response.content)
        print("Saved to test_output.png")
    else:
        print(f"\nResponse text: {response.text}")

except Exception as e:
    print(f"Error: {e}")
