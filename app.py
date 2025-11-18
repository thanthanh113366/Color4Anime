import gradio as gr
import torch
from PIL import Image
import os

from utils.preprocessing import preprocess_image, resize_to_original
from utils.inference import AnimeColorizationPipeline


# Initialize pipeline (will be loaded on first run)
pipeline = None


def load_pipeline():
    """Load the model pipeline (lazy loading)"""
    global pipeline
    if pipeline is None:
        print("Loading model for the first time...")
        pipeline = AnimeColorizationPipeline(
            controlnet_path="./models/controlnet",
            base_model_id="runwayml/stable-diffusion-v1-5",
            use_fp16=torch.cuda.is_available()
        )
    return pipeline


def colorize_image(
    input_image,
    prompt,
    negative_prompt,
    num_steps,
    guidance_scale,
    controlnet_scale,
    canny_low,
    canny_high,
    seed,
    target_size
):
    """
    Main colorization function
    
    Args:
        input_image: PIL Image from user
        prompt: Generation prompt
        negative_prompt: Negative prompt
        num_steps: Number of inference steps
        guidance_scale: CFG scale
        controlnet_scale: ControlNet conditioning scale
        canny_low: Canny low threshold
        canny_high: Canny high threshold
        seed: Random seed (-1 = random)
        target_size: Model input size
    
    Returns:
        canny_preview: Canny edge preview
        colorized_image: Final colorized image
    """
    if input_image is None:
        return None, None
    
    try:
        # Load pipeline
        pipe = load_pipeline()
        
        # Preprocess image
        print("Preprocessing image...")
        canny_image, original_size = preprocess_image(
            input_image,
            target_size=int(target_size),
            low_threshold=int(canny_low),
            high_threshold=int(canny_high)
        )
        
        # Generate colorized image
        print("Generating colorized image...")
        seed_to_use = None if seed == -1 else int(seed)
        colorized = pipe.colorize(
            canny_image=canny_image,
            prompt=str(prompt),
            negative_prompt=str(negative_prompt),
            num_inference_steps=int(num_steps),
            guidance_scale=float(guidance_scale),
            controlnet_conditioning_scale=float(controlnet_scale),
            seed=seed_to_use
        )
        
        # Resize back to original size
        print("Resizing to original size...")
        colorized_resized = resize_to_original(colorized, original_size)
        
        print("Done!")
        return canny_image, colorized_resized
    
    except Exception as e:
        print(f"Error: {e}")
        raise gr.Error(f"Error during colorization: {str(e)}")


# Create Gradio interface
with gr.Blocks(title="Color4Anime - Anime Colorization", theme=gr.themes.Soft()) as demo:
    gr.Markdown(
        """
        # 🎨 Color4Anime - Anime/Manga Colorization
        
        Upload a black & white or color image (will be converted to grayscale automatically).
        The AI will colorize it using ControlNet + Stable Diffusion.
        
        **Note:** First run will take longer as the model loads.
        """
    )
    
    with gr.Row():
        with gr.Column():
            # Input section
            input_image = gr.Image(
                label="Upload Image",
                type="pil",
                sources=["upload", "clipboard"]
            )
            
            # Prompt section
            with gr.Accordion("Prompts", open=True):
                prompt = gr.Textbox(
                    label="Prompt",
                    value="anime character, colorful, high quality, detailed, vibrant colors",
                    lines=2,
                    placeholder="Describe the desired output..."
                )
                negative_prompt = gr.Textbox(
                    label="Negative Prompt",
                    value="monochrome, grayscale, low quality, blurry, sketch, watermark",
                    lines=2,
                    placeholder="What to avoid..."
                )
            
            # Advanced settings
            with gr.Accordion("Advanced Settings", open=False):
                num_steps = gr.Slider(
                    minimum=10,
                    maximum=50,
                    value=20,
                    step=1,
                    label="Inference Steps",
                    info="More steps = better quality but slower"
                )
                guidance_scale = gr.Slider(
                    minimum=1.0,
                    maximum=15.0,
                    value=7.5,
                    step=0.5,
                    label="Guidance Scale",
                    info="How closely to follow the prompt"
                )
                controlnet_scale = gr.Slider(
                    minimum=0.0,
                    maximum=2.0,
                    value=1.0,
                    step=0.1,
                    label="ControlNet Conditioning Scale",
                    info="How closely to follow the edges"
                )
                
                with gr.Row():
                    canny_low = gr.Slider(
                        minimum=0,
                        maximum=255,
                        value=100,
                        step=1,
                        label="Canny Low Threshold"
                    )
                    canny_high = gr.Slider(
                        minimum=0,
                        maximum=255,
                        value=200,
                        step=1,
                        label="Canny High Threshold"
                    )
                
                seed = gr.Number(
                    label="Seed",
                    value=-1,
                    precision=0,
                    info="Set to -1 for random"
                )
                target_size = gr.Radio(
                    choices=[512, 768],
                    value=512,
                    label="Model Input Size",
                    info="512 is faster, 768 has better quality (if you have VRAM)"
                )
            
            # Generate button
            generate_btn = gr.Button("🎨 Colorize", variant="primary", size="lg")
        
        with gr.Column():
            # Output section
            canny_preview = gr.Image(
                label="Canny Edge Preview",
                type="pil"
            )
            output_image = gr.Image(
                label="Colorized Result",
                type="pil"
            )
    
    # Examples
    gr.Markdown("### 💡 Tips:")
    gr.Markdown(
        """
        - **Clear line art** works best
        - Adjust **Canny thresholds** if edges are too sparse/dense
        - Try different **prompts** for different styles (e.g., "watercolor anime", "cel shaded")
        - Lower **steps** for faster generation (but lower quality)
        - **Seed** allows reproducing the same result
        """
    )
    
    # Connect the function
    generate_btn.click(
        fn=colorize_image,
        inputs=[
            input_image,
            prompt,
            negative_prompt,
            num_steps,
            guidance_scale,
            controlnet_scale,
            canny_low,
            canny_high,
            seed,
            target_size
        ],
        outputs=[canny_preview, output_image]
    )


if __name__ == "__main__":
    # Create models directory if it doesn't exist
    os.makedirs("./models/controlnet", exist_ok=True)
    
    # Launch the app
    demo.launch(
        server_name="0.0.0.0",  # Allow external access
        server_port=7860,
        share=False  # Set to True for temporary public link
    )

