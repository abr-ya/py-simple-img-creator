# AI Image Generator

A simple CLI tool for generating images with AI (Stable Diffusion via Hugging Face API).

## Features

- 🎨 Generate images from text descriptions
- 🚀 No GPU required (runs via cloud API)
- 💰 Free to use
- 📁 Automatic result saving

## Installation

1. Make sure you have Python 3.8+ installed

2. Create a virtual environment:
```bash
python3 -m venv venv
source venv/bin/activate  # Linux/Mac
# or
venv\Scripts\activate  # Windows
```

3. Install dependencies:
```bash
pip install -r requirements.txt
```

4. **REQUIRED**: Get an API token (choose one option)

### Option A: Hugging Face (recommended)
   - Register at https://huggingface.co (free)
   - Go to Settings → Access Tokens
   - Create a new token (read permission is enough)
   - Set environment variable:
   ```bash
   export HF_TOKEN="hf_your_token_here"
   ```
   - Use: `python generator.py "prompt"`

### Option B: Replicate (alternative)
   - Register at https://replicate.com (free tier available)
   - Go to Account → API Tokens
   - Copy the token
   - Set environment variable:
   ```bash
   export REPLICATE_API_TOKEN="r8_your_token_here"
   ```
   - Use: `python generator_replicate.py "prompt"`

## Usage

### Hugging Face version (generator.py)

```bash
# Activate virtual environment
source venv/bin/activate

# Set token (once per session)
export HF_TOKEN="hf_your_token_here"

# Generate image
python generator.py "image description in English"
```

### Replicate version (generator_replicate.py)

```bash
# Activate virtual environment
source venv/bin/activate

# Set token (once per session)
export REPLICATE_API_TOKEN="r8_your_token_here"

# Generate image
python generator_replicate.py "image description in English"
```

### Examples

```bash
# Landscape
python generator.py "a beautiful sunset over mountains, golden hour, photorealistic"

# Portrait
python generator.py "portrait of a wise old wizard, detailed, fantasy art"

# Abstract
python generator.py "abstract colorful geometric shapes, modern art"

# Animals
python generator.py "cute red panda eating bamboo, nature photography"
```

## Prompt Writing Tips

1. **Be specific**: "red sports car on a mountain road" is better than just "car"
2. **Add style**: "photorealistic", "oil painting", "digital art", "anime style"
3. **Specify details**: "detailed", "high quality", "4k", "professional"
4. **Lighting**: "golden hour", "dramatic lighting", "soft light"
5. **Composition**: "close-up", "wide angle", "aerial view"

## Project Structure

```
image-generator/
├── generator.py          # Main script
├── requirements.txt      # Python dependencies
├── README.md            # Documentation
└── generated_images/    # Output folder
```

## Technical Details

- **Model**: Stable Diffusion XL (stabilityai/stable-diffusion-xl-base-1.0)
- **API**: Hugging Face Inference API
- **Format**: PNG images
- **Naming**: `generated_YYYYMMDD_HHMMSS.png`

## Troubleshooting

### "Request timed out"
The model is loading on the server. Wait 1-2 minutes and try again.

### "Rate limit exceeded"
You've reached the free API limit. Solutions:
- Wait a few minutes
- Use HF_TOKEN (see Installation section)
- Try a different model

### Low quality images
- Improve your prompt (add details, style)
- Use English language
- Add keywords: "high quality", "detailed", "professional"

## Roadmap

- [ ] Web interface
- [ ] Generation history
- [ ] Multiple model selection
- [ ] Parameter customization (size, steps)
- [ ] Batch generation
- [ ] Img2img functionality

## License

MIT

## Links

- [Hugging Face](https://huggingface.co)
- [Stable Diffusion](https://stability.ai)
- [Development Plan](../image-generator-plan.md)
