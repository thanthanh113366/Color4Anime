# 📊 Color4Anime - Project Overview

## 🎯 Dự Án

**Tên:** Color4Anime - Tự động tô màu anime/manga bằng AI

**Mô tả:** Web demo cho phép người dùng upload ảnh trắng đen (hoặc màu - sẽ tự convert), sau đó tự động tô màu bằng ControlNet + Stable Diffusion.

**Tech Stack:**
- **Backend:** Python, PyTorch, Diffusers, OpenCV
- **Frontend:** Gradio (web UI tự động)
- **Model:** ControlNet Canny + Stable Diffusion 1.5 (fine-tuned)
- **Deploy:** Hugging Face Spaces (GPU T4)

---

## 🏗️ Kiến Trúc

### Pipeline Flow:

```
Input Image (Color/Grayscale)
    ↓
[1] Convert to Grayscale (nếu cần)
    ↓
[2] Resize to Model Size (512x512 hoặc 768x768)
    ↓
[3] Canny Edge Detection
    ↓
[4] ControlNet + Stable Diffusion
    ↓
[5] Colorized Image (model size)
    ↓
[6] Resize back to Original Size
    ↓
Output Image (Colorized)
```

### Components:

1. **Preprocessing (`utils/preprocessing.py`)**
   - Grayscale conversion
   - Canny edge detection
   - Image resizing

2. **Inference (`utils/inference.py`)**
   - ControlNet model loading
   - Stable Diffusion pipeline
   - GPU/CPU optimization

3. **Web Interface (`app.py`)**
   - Gradio UI
   - Parameter controls
   - Image upload/download

---

## 📁 Cấu Trúc Project

```
Color4Anime/
│
├── 📄 app.py                    # Main Gradio application
├── 📄 requirements.txt          # Python dependencies
├── 📄 .gitignore               # Git ignore patterns
├── 📄 .gitattributes           # Git LFS config
│
├── 📄 README.md                # Project documentation
├── 📄 QUICKSTART.md            # 5-minute setup guide
├── 📄 SETUP_LOCAL.md           # Detailed local setup
├── 📄 DEPLOYMENT_GUIDE.md      # Deployment instructions
├── 📄 PROJECT_OVERVIEW.md      # This file
│
├── 📄 check_setup.py           # Setup verification script
├── 📄 test_pipeline.py         # Pipeline testing script
│
├── 📂 utils/                   # Utility modules
│   ├── __init__.py            # Package initialization
│   ├── preprocessing.py       # Image preprocessing
│   └── inference.py           # Model inference
│
├── 📂 models/                  # Model files
│   └── controlnet/
│       ├── diffusion_pytorch_model.safetensors  # Fine-tuned model
│       ├── config.json                          # Model config
│       └── README.md                            # Model setup guide
│
└── 📂 examples/                # Example test images
    └── README.md               # Example usage
```

---

## 🚀 Quick Commands

### Local Development:
```bash
# Setup
pip install -r requirements.txt

# Verify setup
python check_setup.py

# Test pipeline
python test_pipeline.py examples/image.jpg

# Run web app
python app.py
```

### Deployment:
```bash
# Hugging Face Spaces
git clone https://huggingface.co/spaces/<user>/<space>
cp -r Color4Anime/* <space>/
cd <space>
git lfs track "*.safetensors"
git add .
git commit -m "Deploy Color4Anime"
git push
```

---

## ⚙️ Parameters Explained

### User-Facing Parameters:

1. **Prompt** (text)
   - Mô tả output mong muốn
   - Default: "anime character, colorful, high quality, detailed"
   - Tip: Thêm style keywords (e.g., "watercolor", "cel shaded")

2. **Negative Prompt** (text)
   - Những gì muốn tránh
   - Default: "monochrome, grayscale, low quality, blurry"

3. **Inference Steps** (10-50)
   - Số bước denoising
   - Higher = better quality, slower
   - Recommended: 20

4. **Guidance Scale** (1.0-15.0)
   - Mức độ follow prompt
   - Higher = closer to prompt, less creative
   - Recommended: 7.5

5. **ControlNet Conditioning Scale** (0.0-2.0)
   - Mức độ giữ edges từ canny
   - Higher = giữ edges chặt hơn
   - Recommended: 1.0

6. **Canny Thresholds** (0-255)
   - Low: 100, High: 200 (default)
   - Adjust nếu edges quá nhiều/ít

7. **Seed** (integer)
   - Random seed để reproduce results
   - -1 = random

8. **Model Input Size** (512/768)
   - Kích thước đưa vào model
   - 512 = faster, 768 = better quality

---

## 🔧 Technical Details

### Model Info:

- **Base Model:** Stable Diffusion v1.5 (runwayml)
- **ControlNet:** Canny edge detection (fine-tuned on anime/manga)
- **Input Size:** 512x512 or 768x768
- **Output:** RGB image, same size as input
- **Model Size:** ~5GB total (SD + ControlNet)

### Performance:

| Hardware | Size | Steps | Time/Image | VRAM |
|----------|------|-------|------------|------|
| RTX 4090 | 512  | 20    | ~3s        | 4GB  |
| RTX 3060 | 512  | 20    | ~8s        | 6GB  |
| T4 (Kaggle) | 512 | 20  | ~10s       | 4GB  |
| CPU (i7) | 512  | 20    | ~90s       | 8GB RAM |

### Optimization:

- **FP16:** Enabled on GPU (2x faster, 2x less VRAM)
- **xFormers:** Enabled if available (faster attention)
- **CPU Offload:** Available for low VRAM (add manually)
- **Model Compilation:** Can add torch.compile() for 20% speedup

---

## 🎨 Use Cases

1. **Manga Colorization**
   - Convert B&W manga to colored
   - Artistic colorization

2. **Line Art Coloring**
   - Color sketches and line art
   - Character design workflow

3. **Animation Pre-production**
   - Quick color concept testing
   - Style exploration

4. **Education**
   - Learn AI colorization
   - Experiment with prompts

---

## 🔮 Future Improvements

### Short Term:
- [ ] Add batch processing (multiple images)
- [ ] Add more ControlNet types (depth, pose)
- [ ] Add style presets (watercolor, cel shading, etc.)
- [ ] Save/load favorite settings

### Medium Term:
- [ ] Fine-tune on more anime styles
- [ ] Add LoRA support
- [ ] Better edge detection (optional methods)
- [ ] Add comparison view (before/after)

### Long Term:
- [ ] Video colorization (frame-by-frame)
- [ ] Interactive editing (fix specific regions)
- [ ] API endpoint for programmatic access
- [ ] Mobile app

---

## 📚 Documentation Guide

**Mới bắt đầu?**
1. 📖 `QUICKSTART.md` - Chạy ngay trong 5 phút
2. 📖 `README.md` - Overview và features

**Setup chi tiết?**
1. 📖 `SETUP_LOCAL.md` - Setup từng bước, troubleshooting
2. 📖 `check_setup.py` - Verify setup

**Deploy?**
1. 📖 `DEPLOYMENT_GUIDE.md` - Hugging Face Spaces guide
2. 📖 `.gitattributes` - Git LFS config

**Develop?**
1. 📖 `utils/` - Code documentation (comments)
2. 📖 `test_pipeline.py` - Test script

---

## 🤝 Contributing

### Code Style:
- PEP 8 for Python
- Docstrings for all functions
- Type hints where appropriate
- Comments for complex logic

### Testing:
```bash
# Test preprocessing
python -c "from utils.preprocessing import *; print('OK')"

# Test inference (requires model)
python test_pipeline.py examples/test.jpg

# Test full app
python app.py
```

### Git Workflow:
```bash
git checkout -b feature/your-feature
# Make changes
git commit -m "Add: your feature"
git push origin feature/your-feature
# Create pull request
```

---

## 📞 Support & Contact

**Issues?**
- Check `SETUP_LOCAL.md` troubleshooting
- Check `DEPLOYMENT_GUIDE.md` FAQ
- Run `python check_setup.py`

**Questions?**
- [Add your contact/GitHub/Discord here]

---

## 📜 License

[Specify license - e.g., MIT, Apache 2.0]

---

## 🙏 Credits

- **Stable Diffusion** by Stability AI
- **ControlNet** by @lllyasviel
- **Diffusers** by Hugging Face
- **Gradio** for easy web UI

---

**Version:** 1.0.0  
**Last Updated:** November 2024  
**Author:** [Your Name]

