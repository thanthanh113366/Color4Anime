"""
Quick test script for the colorization pipeline
Usage: python test_pipeline.py <image_path>
"""

import sys
import torch
from PIL import Image
from utils.preprocessing import preprocess_image, resize_to_original
from utils.inference import AnimeColorizationPipeline


def test_colorization(image_path, output_path="output_test.png"):
    """
    Test the colorization pipeline with a single image
    
    Args:
        image_path: Path to input image
        output_path: Path to save output image
    """
    print("=" * 60)
    print("Color4Anime - Pipeline Test")
    print("=" * 60)
    
    # Load image
    print(f"\n1. Loading image: {image_path}")
    try:
        image = Image.open(image_path)
        print(f"   ✓ Image loaded: {image.size} ({image.mode})")
    except Exception as e:
        print(f"   ✗ Error loading image: {e}")
        return
    
    # Preprocess
    print("\n2. Preprocessing (grayscale + canny)...")
    try:
        canny_image, original_size = preprocess_image(
            image,
            target_size=512,
            low_threshold=100,
            high_threshold=200
        )
        print(f"   ✓ Preprocessed: {canny_image.size}")
        print(f"   ✓ Original size stored: {original_size}")
        
        # Save canny preview
        canny_image.save("canny_preview_test.png")
        print("   ✓ Canny preview saved: canny_preview_test.png")
    except Exception as e:
        print(f"   ✗ Error preprocessing: {e}")
        return
    
    # Load pipeline
    print("\n3. Loading ControlNet + Stable Diffusion...")
    print(f"   Device: {'CUDA (GPU)' if torch.cuda.is_available() else 'CPU'}")
    try:
        pipeline = AnimeColorizationPipeline(
            controlnet_path="./models/controlnet",
            base_model_id="runwayml/stable-diffusion-v1-5",
            use_fp16=torch.cuda.is_available()
        )
        print("   ✓ Pipeline loaded successfully")
    except Exception as e:
        print(f"   ✗ Error loading pipeline: {e}")
        return
    
    # Generate
    print("\n4. Generating colorized image...")
    print("   (This may take 5-10s on GPU, 60-120s on CPU)")
    try:
        colorized = pipeline.colorize(
            canny_image=canny_image,
            prompt="anime character, colorful, high quality, detailed, vibrant colors",
            negative_prompt="monochrome, grayscale, low quality, blurry, sketch",
            num_inference_steps=20,
            guidance_scale=7.5,
            controlnet_conditioning_scale=1.0,
            seed=42
        )
        print(f"   ✓ Generated: {colorized.size}")
    except Exception as e:
        print(f"   ✗ Error during generation: {e}")
        return
    
    # Resize back
    print("\n5. Resizing back to original size...")
    try:
        colorized_resized = resize_to_original(colorized, original_size)
        print(f"   ✓ Resized: {colorized_resized.size}")
    except Exception as e:
        print(f"   ✗ Error resizing: {e}")
        return
    
    # Save
    print(f"\n6. Saving result: {output_path}")
    try:
        colorized_resized.save(output_path)
        print(f"   ✓ Saved successfully!")
    except Exception as e:
        print(f"   ✗ Error saving: {e}")
        return
    
    print("\n" + "=" * 60)
    print("✓ Test completed successfully!")
    print("=" * 60)
    print(f"\nOutput files:")
    print(f"  - Canny preview: canny_preview_test.png")
    print(f"  - Colorized: {output_path}")
    print()


if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: python test_pipeline.py <image_path> [output_path]")
        print("\nExample:")
        print("  python test_pipeline.py input.jpg")
        print("  python test_pipeline.py input.jpg output.png")
        sys.exit(1)
    
    image_path = sys.argv[1]
    output_path = sys.argv[2] if len(sys.argv) > 2 else "output_test.png"
    
    test_colorization(image_path, output_path)

