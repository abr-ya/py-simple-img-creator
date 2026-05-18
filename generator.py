#!/usr/bin/env python3
"""
AI Image Generator - CLI tool for generating images using Hugging Face API
"""

import sys
import os
from datetime import datetime
from pathlib import Path
from huggingface_hub import InferenceClient

# Configuration
DEFAULT_MODEL = "stabilityai/stable-diffusion-xl-base-1.0"
OUTPUT_DIR = Path(__file__).parent / "generated_images"
HF_TOKEN = os.environ.get("HF_TOKEN", None)

def generate_image(prompt: str, output_path: str = None) -> str:
    """
    Generate an image from text prompt using Hugging Face API

    Args:
        prompt: Text description of the image to generate
        output_path: Optional custom output path

    Returns:
        Path to the saved image file
    """
    if not HF_TOKEN:
        print("ERROR: HF_TOKEN environment variable is not set!")
        return None

    print(f"Generating image for prompt: '{prompt}'")
    print("Please wait, this may take 20-60 seconds...")

    try:
        # Initialize Hugging Face client
        client = InferenceClient(token=HF_TOKEN)

        # Generate image
        image = client.text_to_image(
            prompt=prompt,
            model=DEFAULT_MODEL
        )

        # Generate filename if not provided
        if output_path is None:
            timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
            output_path = OUTPUT_DIR / f"generated_{timestamp}.png"
        else:
            output_path = Path(output_path)

        # Ensure output directory exists
        output_path.parent.mkdir(parents=True, exist_ok=True)

        # Save image
        image.save(output_path)

        print(f"✓ Image saved to: {output_path}")
        return str(output_path)

    except Exception as e:
        print(f"Error: {e}")
        return None

def main():
    """Main CLI interface"""
    if len(sys.argv) < 2:
        print("Usage: python generator.py \"your image description\"")
        print("\nExample:")
        print('  python generator.py "a beautiful sunset over mountains"')
        print("\nREQUIRED: Set HF_TOKEN environment variable")
        print("  1. Register at https://huggingface.co (free)")
        print("  2. Go to Settings → Access Tokens")
        print("  3. Create a new token (read permission)")
        print("  4. Set environment variable:")
        print('     export HF_TOKEN="your_token_here"')
        sys.exit(1)

    if not HF_TOKEN:
        print("ERROR: HF_TOKEN environment variable is not set!")
        print("\nHugging Face API now requires authentication.")
        print("Please follow these steps:")
        print("  1. Register at https://huggingface.co (free)")
        print("  2. Go to Settings → Access Tokens")
        print("  3. Create a new token (read permission is enough)")
        print("  4. Set the token:")
        print('     export HF_TOKEN="hf_your_token_here"')
        print("\nThen run the script again.")
        sys.exit(1)

    prompt = " ".join(sys.argv[1:])

    if not prompt.strip():
        print("Error: Prompt cannot be empty")
        sys.exit(1)

    result = generate_image(prompt)

    if result:
        sys.exit(0)
    else:
        sys.exit(1)

if __name__ == "__main__":
    main()
