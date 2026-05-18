#!/usr/bin/env python3
"""
AI Image Generator - CLI tool using Replicate API (alternative to Hugging Face)
Replicate offers free tier with credits for testing
"""

import requests
import sys
import os
import time
from datetime import datetime
from pathlib import Path

# Configuration
OUTPUT_DIR = Path(__file__).parent / "generated_images"
REPLICATE_API_TOKEN = os.environ.get("REPLICATE_API_TOKEN", None)

# Using Stable Diffusion via Replicate
REPLICATE_MODEL = "stability-ai/sdxl:39ed52f2a78e934b3ba6e2a89f5b1c712de7dfea535525255b1aa35c5565e08b"

def generate_image_replicate(prompt: str, output_path: str = None) -> str:
    """
    Generate an image using Replicate API

    Args:
        prompt: Text description of the image to generate
        output_path: Optional custom output path

    Returns:
        Path to the saved image file
    """
    if not REPLICATE_API_TOKEN:
        print("ERROR: REPLICATE_API_TOKEN environment variable is not set!")
        print("\nPlease follow these steps:")
        print("  1. Register at https://replicate.com (free)")
        print("  2. Go to Account → API Tokens")
        print("  3. Copy your API token")
        print("  4. Set the token:")
        print('     export REPLICATE_API_TOKEN="r8_your_token_here"')
        return None

    headers = {
        "Authorization": f"Token {REPLICATE_API_TOKEN}",
        "Content-Type": "application/json"
    }

    # Create prediction
    payload = {
        "version": REPLICATE_MODEL.split(":")[-1],
        "input": {
            "prompt": prompt,
            "num_outputs": 1
        }
    }

    print(f"Generating image for prompt: '{prompt}'")
    print("Please wait, this may take 30-60 seconds...")

    try:
        # Start prediction
        response = requests.post(
            f"https://api.replicate.com/v1/models/{REPLICATE_MODEL.split(':')[0]}/predictions",
            headers=headers,
            json=payload,
            timeout=10
        )
        response.raise_for_status()
        prediction = response.json()
        prediction_id = prediction["id"]

        # Poll for completion
        max_attempts = 60
        for attempt in range(max_attempts):
            response = requests.get(
                f"https://api.replicate.com/v1/predictions/{prediction_id}",
                headers=headers,
                timeout=10
            )
            response.raise_for_status()
            result = response.json()

            status = result["status"]

            if status == "succeeded":
                image_url = result["output"][0] if isinstance(result["output"], list) else result["output"]

                # Download image
                img_response = requests.get(image_url, timeout=30)
                img_response.raise_for_status()

                # Generate filename if not provided
                if output_path is None:
                    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
                    output_path = OUTPUT_DIR / f"generated_{timestamp}.png"
                else:
                    output_path = Path(output_path)

                # Ensure output directory exists
                output_path.parent.mkdir(parents=True, exist_ok=True)

                # Save image
                with open(output_path, "wb") as f:
                    f.write(img_response.content)

                print(f"✓ Image saved to: {output_path}")
                return str(output_path)

            elif status == "failed":
                print(f"Error: Generation failed - {result.get('error', 'Unknown error')}")
                return None

            # Still processing
            time.sleep(2)
            if attempt % 5 == 0:
                print(f"  Still generating... ({attempt * 2}s)")

        print("Error: Generation timed out")
        return None

    except requests.exceptions.RequestException as e:
        print(f"Error: Request failed - {e}")
        return None
    except Exception as e:
        print(f"Error: {e}")
        return None

def main():
    """Main CLI interface"""
    if len(sys.argv) < 2:
        print("AI Image Generator - Replicate API version")
        print("\nUsage: python generator_replicate.py \"your image description\"")
        print("\nExample:")
        print('  python generator_replicate.py "a beautiful sunset over mountains"')
        print("\nREQUIRED: Set REPLICATE_API_TOKEN environment variable")
        print("  1. Register at https://replicate.com (free tier available)")
        print("  2. Go to Account → API Tokens")
        print("  3. Copy your API token")
        print("  4. Set environment variable:")
        print('     export REPLICATE_API_TOKEN="r8_your_token_here"')
        sys.exit(1)

    prompt = " ".join(sys.argv[1:])

    if not prompt.strip():
        print("Error: Prompt cannot be empty")
        sys.exit(1)

    result = generate_image_replicate(prompt)

    if result:
        sys.exit(0)
    else:
        sys.exit(1)

if __name__ == "__main__":
    main()
