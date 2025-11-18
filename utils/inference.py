import torch
from diffusers import StableDiffusionControlNetPipeline, ControlNetModel
from PIL import Image
import os


class AnimeColorizationPipeline:
    """
    Pipeline for anime/manga colorization using ControlNet + Stable Diffusion
    """
    
    def __init__(
        self,
        controlnet_path="./models/controlnet",
        base_model_id="runwayml/stable-diffusion-v1-5",
        device=None,
        use_fp16=True
    ):
        """
        Initialize the colorization pipeline
        
        Args:
            controlnet_path: Path to fine-tuned ControlNet model
            base_model_id: Base Stable Diffusion model
            device: Device to run on (None = auto-detect)
            use_fp16: Use FP16 for faster inference (requires GPU)
        """
        self.device = device if device else ("cuda" if torch.cuda.is_available() else "cpu")
        self.use_fp16 = use_fp16 and self.device == "cuda"
        
        print(f"Loading model on {self.device}...")
        print(f"Using FP16: {self.use_fp16}")
        
        # Load ControlNet
        if os.path.exists(controlnet_path):
            print(f"Loading fine-tuned ControlNet from {controlnet_path}")
            self.controlnet = ControlNetModel.from_pretrained(
                controlnet_path,
                torch_dtype=torch.float16 if self.use_fp16 else torch.float32
            )
        else:
            print(f"ControlNet not found at {controlnet_path}, using pretrained canny model")
            self.controlnet = ControlNetModel.from_pretrained(
                "lllyasviel/sd-controlnet-canny",
                torch_dtype=torch.float16 if self.use_fp16 else torch.float32
            )
        
        # Load Stable Diffusion pipeline
        self.pipe = StableDiffusionControlNetPipeline.from_pretrained(
            base_model_id,
            controlnet=self.controlnet,
            torch_dtype=torch.float16 if self.use_fp16 else torch.float32,
            safety_checker=None  # Disable safety checker for faster inference
        )
        
        # Move to device
        self.pipe = self.pipe.to(self.device)
        
        # Enable memory optimizations
        if self.device == "cuda":
            # Use xformers if available
            try:
                self.pipe.enable_xformers_memory_efficient_attention()
                print("xFormers enabled")
            except:
                print("xFormers not available, using default attention")
        else:
            # CPU optimizations
            print("Running on CPU - this will be slow!")
        
        print("Model loaded successfully!")
    
    def colorize(
        self,
        canny_image,
        prompt="anime character, colorful, high quality, detailed",
        negative_prompt="monochrome, grayscale, low quality, blurry, sketch",
        num_inference_steps=20,
        guidance_scale=7.5,
        controlnet_conditioning_scale=1.0,
        seed=None
    ):
        """
        Colorize anime/manga image using ControlNet + Stable Diffusion
        
        Args:
            canny_image: PIL Image (Canny edges)
            prompt: Text prompt for generation
            negative_prompt: Negative prompt
            num_inference_steps: Number of denoising steps
            guidance_scale: CFG scale
            controlnet_conditioning_scale: ControlNet strength
            seed: Random seed (None = random)
        
        Returns:
            PIL Image (colorized)
        """
        # Ensure correct types (Gradio may pass wrong types)
        num_inference_steps = int(num_inference_steps)
        guidance_scale = float(guidance_scale)
        controlnet_conditioning_scale = float(controlnet_conditioning_scale)
        
        # Set seed for reproducibility
        if seed is not None:
            seed = int(seed)
            generator = torch.Generator(device=self.device).manual_seed(seed)
        else:
            generator = None
        
        # Generate
        with torch.inference_mode():
            output = self.pipe(
                prompt=prompt,
                negative_prompt=negative_prompt,
                image=canny_image,
                num_inference_steps=num_inference_steps,
                guidance_scale=guidance_scale,
                controlnet_conditioning_scale=controlnet_conditioning_scale,
                generator=generator
            )
        
        return output.images[0]
    
    def __call__(self, *args, **kwargs):
        """Allow calling the object directly"""
        return self.colorize(*args, **kwargs)

