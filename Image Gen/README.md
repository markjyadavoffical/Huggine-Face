# AI Image Galaxy Generator 🌌

A cool AI tool that generates images from text prompts! Built with Stable Diffusion and Gradio.

## Features
- Animated, space-themed UI with gradients, stars, and confetti effects
- Customizable: Steps, guidance scale, image size
- Progress tracking during generation
- Examples for quick starts
- Responsive design for desktop/mobile

## Setup Instructions
1. Clone or download this project.
2. Install dependencies: `pip install -r requirements.txt`
   - For GPU (NVIDIA): Use CUDA version of Torch for faster generation.
   - For CPU: Add `+cpu` to Torch line for ~1-2GB install size.
3. Run the app: `python app.py`
4. Open in browser: http://localhost:7860
   - Use `share=True` for a public link.

## Usage
- Enter a prompt (e.g., "A dragon flying over mountains at sunset").
- Adjust sliders for quality/speed.
- Click "Generate Magic!" and watch the animation.

## Configuration
Edit `config.py` to change the model ID (e.g., "runwayml/stable-diffusion-v1-5" for better quality).

## Notes
- First run downloads the model (~4GB) – subsequent runs are faster.
- GPU recommended for speed; CPU works but slower (5-10 min/image).
- Built with Python 3.8+.

Enjoy creating! 🚀✨

## License
MIT License – Free to use/modify.