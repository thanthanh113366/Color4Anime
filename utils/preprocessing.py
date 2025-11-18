import cv2
import numpy as np
from PIL import Image


def convert_to_grayscale(image):
    """
    Convert image to grayscale (whether it's color or already grayscale)
    
    Args:
        image: PIL Image or numpy array
    
    Returns:
        PIL Image (grayscale)
    """
    if isinstance(image, np.ndarray):
        image = Image.fromarray(image)
    
    # Convert to grayscale if needed
    if image.mode != 'L':
        image = image.convert('L')
    
    return image


def get_canny_edges(image, low_threshold=100, high_threshold=200):
    """
    Apply Canny edge detection to image
    
    Args:
        image: PIL Image (grayscale or color)
        low_threshold: Lower threshold for Canny
        high_threshold: Upper threshold for Canny
    
    Returns:
        PIL Image (RGB with white edges on black background)
    """
    # Convert PIL to numpy
    if isinstance(image, Image.Image):
        image_np = np.array(image)
    else:
        image_np = image
    
    # Convert to grayscale if needed
    if len(image_np.shape) == 3:
        gray = cv2.cvtColor(image_np, cv2.COLOR_RGB2GRAY)
    else:
        gray = image_np
    
    # Apply Canny edge detection
    edges = cv2.Canny(gray, low_threshold, high_threshold)
    
    # Convert to RGB (ControlNet expects RGB)
    edges_rgb = cv2.cvtColor(edges, cv2.COLOR_GRAY2RGB)
    
    return Image.fromarray(edges_rgb)


def resize_for_model(image, target_size=512):
    """
    Resize image to model's expected size while maintaining aspect ratio
    
    Args:
        image: PIL Image
        target_size: Target size (will resize to target_size x target_size)
    
    Returns:
        PIL Image (resized), original size tuple (width, height)
    """
    original_size = image.size  # (width, height)
    
    # Resize to target size (SD 1.5 typically uses 512x512)
    image_resized = image.resize((target_size, target_size), Image.Resampling.LANCZOS)
    
    return image_resized, original_size


def resize_to_original(image, original_size):
    """
    Resize image back to original size
    
    Args:
        image: PIL Image
        original_size: tuple (width, height)
    
    Returns:
        PIL Image (resized to original)
    """
    return image.resize(original_size, Image.Resampling.LANCZOS)


def preprocess_image(image, target_size=512, low_threshold=100, high_threshold=200):
    """
    Complete preprocessing pipeline:
    1. Convert to grayscale (if needed)
    2. Resize to model size
    3. Apply Canny edge detection
    
    Args:
        image: PIL Image (input from user)
        target_size: Target size for model
        low_threshold: Canny low threshold
        high_threshold: Canny high threshold
    
    Returns:
        canny_image: PIL Image (edges for ControlNet)
        original_size: tuple (original width, height)
    """
    # Store original size
    original_size = image.size
    
    # Convert to grayscale
    gray_image = convert_to_grayscale(image)
    
    # Resize for model
    resized_image, _ = resize_for_model(gray_image, target_size)
    
    # Get Canny edges
    canny_image = get_canny_edges(resized_image, low_threshold, high_threshold)
    
    return canny_image, original_size

