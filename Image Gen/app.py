# AI Image Galaxy Generator - Attractive Edition
# Run: python app.py
# Access: http://localhost:7860

import gradio as gr
import torch
from diffusers import StableDiffusionPipeline
from PIL import Image
import io

# Load configuration
try:
    from config import MODEL_ID, DEFAULT_STEPS
except ImportError:
    MODEL_ID = "CompVis/stable-diffusion-v1-4"
    DEFAULT_STEPS = 50

# Load the model once (lightweight for speed)
pipe = StableDiffusionPipeline.from_pretrained(MODEL_ID, torch_dtype=torch.float16)
pipe = pipe.to("cuda" if torch.cuda.is_available() else "cpu")

# Enhanced CSS for super attractive UI
css = """
@import url('https://fonts.googleapis.com/css2?family=Orbitron:wght@400;700;900&display=swap');
body { 
    background: linear-gradient(-45deg, #0f0f23, #1a1a2e, #16213e, #0f3460); 
    background-size: 400% 400%; 
    animation: gradientShift 15s ease infinite; 
    color: #e0e0e0; 
    font-family: 'Orbitron', monospace; 
    overflow-x: hidden;
}
@keyframes gradientShift {
    0% { background-position: 0% 50%; }
    50% { background-position: 100% 50%; }
    100% { background-position: 0% 50%; }
}
.stars {
    position: fixed; top: 0; left: 0; width: 100%; height: 100%; pointer-events: none;
    background: transparent url('data:image/svg+xml,<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 100 100"><circle cx="10" cy="10" r="1" fill="white" opacity="0.8"/><circle cx="90" cy="20" r="0.5" fill="white" opacity="0.6"/><circle cx="50" cy="80" r="1" fill="white" opacity="0.7"/></svg>') repeat;
    animation: twinkle 2s linear infinite;
}
@keyframes twinkle { 0%, 100% { opacity: 0.5; } 50% { opacity: 1; } }
.gradio-container { max-width: 1200px; margin: auto; position: relative; z-index: 1; }
#prompt_input { 
    border-radius: 20px; border: 2px solid #00d4ff; 
    background: rgba(255,255,255,0.1); backdrop-filter: blur(10px);
    transition: all 0.4s ease; box-shadow: 0 0 10px rgba(0,212,255,0.3);
}
#prompt_input:focus { 
    box-shadow: 0 0 30px #00d4ff; transform: scale(1.03); border-color: #ff6b6b;
}
#generate_btn { 
    background: linear-gradient(45deg, #00d4ff, #ff6b6b, #4ecdc4); 
    border-radius: 30px; padding: 15px 40px; font-weight: 700; font-size: 16px;
    transition: all 0.4s ease; box-shadow: 0 5px 20px rgba(0,212,255,0.4);
    border: none; color: white;
}
#generate_btn:hover { 
    transform: translateY(-3px) scale(1.05); 
    box-shadow: 0 10px 30px rgba(0,212,255,0.6); 
    background: linear-gradient(45deg, #ff6b6b, #00d4ff, #4ecdc4);
}
.image-preview { 
    border-radius: 25px; 
    box-shadow: 0 15px 40px rgba(0,0,0,0.6); 
    transition: all 0.4s ease; 
    backdrop-filter: blur(5px);
}
.image-preview:hover { transform: scale(1.03); box-shadow: 0 20px 50px rgba(0,212,255,0.4); }
.loading { animation: spin 1s linear infinite; border: 3px solid #00d4ff; border-top: 3px solid transparent; border-radius: 50%; width: 20px; height: 20px; }
@keyframes spin { 0% { transform: rotate(0deg); } 100% { transform: rotate(360deg); } }
.confetti { position: fixed; top: 0; left: 0; width: 100%; height: 100%; pointer-events: none; z-index: 1000; }
"""

# JavaScript for confetti on success
js = """
function showConfetti() {
    // Simple confetti burst
    for (let i = 0; i < 50; i++) {
        let confetti = document.createElement('div');
        confetti.style.position = 'fixed';
        confetti.style.left = Math.random() * 100 + 'vw';
        confetti.style.top = '-10px';
        confetti.style.width = '10px';
        confetti.style.height = '10px';
        confetti.style.background = ['#00d4ff', '#ff6b6b', '#4ecdc4'][Math.floor(Math.random()*3)];
        confetti.style.borderRadius = '50%';
        confetti.style.pointerEvents = 'none';
        confetti.style.zIndex = '1001';
        document.body.appendChild(confetti);
        let fallSpeed = Math.random() * 3000 + 2000;
        let float = Math.random() * 100 - 50;
        confetti.animate([{ transform: `translateY(100vh) translateX(${float}px) rotate(360deg)` }], { duration: fallSpeed, easing: 'linear' }).onfinish = () => confetti.remove();
    }
}
"""

def generate_image(prompt, num_steps=DEFAULT_STEPS, guidance_scale=7.5, width=512, height=512):
    """Generate image from prompt with progress"""
    if not prompt.strip():
        return None, "Please enter a prompt! 😊"
    
    # Progress updates
    yield gr.update(value=None), "🚀 Activating model..."
    yield gr.update(value=None), "✨ Creating magic..."
    
    image = pipe(
        prompt, 
        num_inference_steps=num_steps, 
        guidance_scale=guidance_scale,
        width=width, 
        height=height
    ).images[0]
    
    img_buffer = io.BytesIO()
    image.save(img_buffer, format='PNG')
    img_buffer.seek(0)
    
    return Image.open(img_buffer), f"🎉 Image ready! Prompt: '{prompt}'"

# Create Gradio interface
with gr.Blocks(css=css, js=js, title="AI Image Galaxy - Attractive Edition 🌌") as demo:
    # Stars background (simple div)
    gr.HTML('<div class="stars"></div>')
    
    gr.Markdown(
        """
        # 🌌 AI Image Galaxy Generator
        **Enter a prompt and unleash unlimited creativity like the universe!**
        
        *Tip: Use detailed prompts – like "A futuristic city with flying UFOs"*
        """,
        elem_classes="cool-header"
    )
    
    with gr.Row():
        with gr.Column(scale=1):
            prompt_input = gr.Textbox(
                label="🖋️ Your Cosmic Prompt:", 
                placeholder="Type your imagination here...",
                lines=3,
                elem_id="prompt_input"
            )
            with gr.Row():
                num_steps = gr.Slider(20, 100, value=DEFAULT_STEPS, label="⚡ Steps (Higher = better quality, but slower)")
                guidance_scale = gr.Slider(1, 20, value=7.5, label="🎯 Guidance (Creativity level)")
            with gr.Row():
                width = gr.Slider(256, 1024, value=512, label="📐 Width")
                height = gr.Slider(256, 1024, value=512, label="📏 Height")
            generate_btn = gr.Button("🚀 Generate Magic!", variant="primary", elem_id="generate_btn", size="lg")
        
        with gr.Column(scale=2):
            output_image = gr.Image(label="✨ Generated Galaxy", elem_classes=["image-preview"], show_label=True)
            output_status = gr.Textbox(label="📡 Status", interactive=False, value="Ready for adventure!")
    
    # Examples with attractive buttons
    gr.Examples(
        examples=[
            ["A magical unicorn flying in the sky with colorful stars"],
            ["Futuristic city glowing with neon lights at night"],
            ["A cute panda dancing on the moon in a space suit"]
        ],
        inputs=[prompt_input],
        label="🌟 Quick Start Ideas"
    )
    
    # Event with yield for progress and confetti
    generate_btn.click(
        fn=generate_image,
        inputs=[prompt_input, num_steps, guidance_scale, width, height],
        outputs=[output_image, output_status],
        show_progress="full"
    ).then(
        fn=lambda: gr.HTML('<script>showConfetti();</script>'),
        outputs=gr.HTML()
    )

# Launch the app
if __name__ == "__main__":
    demo.launch(share=True, server_name="0.0.0.0", server_port=7860)