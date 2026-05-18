#!/usr/bin/env python3
"""
Test Hugging Face Inference API using official client
"""

import os
from huggingface_hub import InferenceClient

HF_TOKEN = os.environ.get("HF_TOKEN", None)

if not HF_TOKEN:
    print("ERROR: HF_TOKEN not set!")
    exit(1)

print(f"Token: {HF_TOKEN[:10]}...")

# Initialize client
client = InferenceClient(token=HF_TOKEN)

# Try different models
models_to_test = [
    "stabilityai/stable-diffusion-2-1",
    "runwayml/stable-diffusion-v1-5",
    "stabilityai/stable-diffusion-xl-base-1.0",
]

for model in models_to_test:
    print(f"\nTesting: {model}")
    try:
        image = client.text_to_image(
            prompt="a cute cat",
            model=model
        )
        print(f"✓ SUCCESS! Got image: {type(image)}")

        # Save test image
        filename = f"test_{model.replace('/', '_')}.png"
        image.save(filename)
        print(f"Saved to: {filename}")
        break

    except Exception as e:
        print(f"✗ Failed: {e}")
