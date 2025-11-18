"""
Setup verification script for Color4Anime
Run this to check if everything is configured correctly
"""

import os
import sys


def check_python_version():
    """Check Python version"""
    version = sys.version_info
    print(f"✓ Python version: {version.major}.{version.minor}.{version.micro}")
    if version.major < 3 or (version.major == 3 and version.minor < 8):
        print("  ⚠️  Warning: Python 3.8+ recommended")
        return False
    return True


def check_dependencies():
    """Check if required packages are installed"""
    required = {
        'torch': 'PyTorch',
        'diffusers': 'Diffusers',
        'transformers': 'Transformers',
        'gradio': 'Gradio',
        'PIL': 'Pillow',
        'cv2': 'OpenCV'
    }
    
    missing = []
    for module, name in required.items():
        try:
            __import__(module)
            print(f"✓ {name} installed")
        except ImportError:
            print(f"✗ {name} NOT installed")
            missing.append(name)
    
    return len(missing) == 0, missing


def check_cuda():
    """Check CUDA availability"""
    try:
        import torch
        if torch.cuda.is_available():
            print(f"✓ CUDA available: {torch.cuda.get_device_name(0)}")
            print(f"  CUDA version: {torch.version.cuda}")
            return True
        else:
            print("⚠️  CUDA not available - will run on CPU (slow!)")
            return False
    except:
        print("✗ Cannot check CUDA")
        return False


def check_model_files():
    """Check if model files exist"""
    model_dir = "models/controlnet"
    safetensors = os.path.join(model_dir, "diffusion_pytorch_model.safetensors")
    config = os.path.join(model_dir, "config.json")
    
    has_safetensors = os.path.exists(safetensors)
    has_config = os.path.exists(config)
    
    if has_safetensors:
        size_mb = os.path.getsize(safetensors) / (1024 * 1024)
        print(f"✓ Model file found: {size_mb:.1f} MB")
    else:
        print(f"✗ Model file NOT found: {safetensors}")
    
    if has_config:
        print(f"✓ Config file found")
    else:
        print(f"✗ Config file NOT found: {config}")
    
    return has_safetensors and has_config


def check_project_structure():
    """Check if project structure is correct"""
    required_files = [
        "app.py",
        "requirements.txt",
        "utils/preprocessing.py",
        "utils/inference.py",
    ]
    
    all_exist = True
    for file in required_files:
        if os.path.exists(file):
            print(f"✓ {file}")
        else:
            print(f"✗ {file} missing")
            all_exist = False
    
    return all_exist


def main():
    print("=" * 60)
    print("Color4Anime - Setup Verification")
    print("=" * 60)
    
    checks = []
    
    print("\n1. Python Version:")
    checks.append(check_python_version())
    
    print("\n2. Dependencies:")
    deps_ok, missing = check_dependencies()
    checks.append(deps_ok)
    if not deps_ok:
        print(f"\n  Missing packages: {', '.join(missing)}")
        print("  Install with: pip install -r requirements.txt")
    
    print("\n3. CUDA/GPU:")
    check_cuda()  # Not critical, so don't add to checks
    
    print("\n4. Model Files:")
    checks.append(check_model_files())
    if not checks[-1]:
        print("\n  ⚠️  Please copy your model files to models/controlnet/")
        print("  Required files:")
        print("    - diffusion_pytorch_model.safetensors")
        print("    - config.json")
    
    print("\n5. Project Structure:")
    checks.append(check_project_structure())
    
    print("\n" + "=" * 60)
    
    if all(checks):
        print("✅ All checks passed! Ready to run.")
        print("\nNext steps:")
        print("  python app.py")
        print("  Then open: http://localhost:7860")
    else:
        print("❌ Some checks failed. Please fix the issues above.")
        print("\nFor help, see:")
        print("  - QUICKSTART.md")
        print("  - SETUP_LOCAL.md")
    
    print("=" * 60)


if __name__ == "__main__":
    main()

