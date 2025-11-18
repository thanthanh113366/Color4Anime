# 🎨 Color4Anime - Anime/Manga Colorization

Automatic anime and manga colorization using ControlNet + Stable Diffusion.

## 📋 Features

- ✅ Upload color or grayscale images (auto-converts to grayscale)
- ✅ Automatic resizing to any input size
- ✅ ControlNet Canny edge detection
- ✅ Fine-tuned for anime/manga style
- ✅ Adjustable parameters (steps, guidance scale, etc.)
- ✅ Output resized back to original dimensions

## 🚀 Quick Start

### Local Setup

1. **Clone the repository**
```bash
git clone <your-repo-url>
cd Color4Anime
```

2. **Install dependencies**
```bash
pip install -r requirements.txt
```

3. **Add your fine-tuned model**

Place your `diffusion_pytorch_model.safetensors` and `config.json` in:
```
models/
└── controlnet/
    ├── diffusion_pytorch_model.safetensors
    └── config.json
```

4. **Run the app**
```bash
python app.py
```

The app will open at `http://localhost:7860`

### GPU vs CPU

- **GPU (Recommended):** ~5-10 seconds per image
- **CPU:** ~30-120 seconds per image

## 🌐 Deploy to Hugging Face Spaces (FREE GPU)

### Option 1: Web Interface

1. Go to [Hugging Face Spaces](https://huggingface.co/spaces)
2. Click "Create new Space"
3. Choose:
   - Space name: `color4anime` (or any name)
   - License: Choose appropriate
   - Space SDK: **Gradio**
   - Hardware: **CPU basic** (free) or **GPU T4** (free with limitations)
4. Clone the Space repository:
```bash
git clone https://huggingface.co/spaces/<your-username>/color4anime
cd color4anime
```

5. Copy all files from this project to the Space directory

6. Add your model files to `models/controlnet/`

7. Commit and push:
```bash
git add .
git commit -m "Initial commit"
git lfs install
git lfs track "*.safetensors"
git add .gitattributes
git add models/controlnet/diffusion_pytorch_model.safetensors
git commit -m "Add model"
git push
```

8. Your Space will automatically build and deploy!

### Option 2: Direct Upload

1. Create a new Space on Hugging Face
2. Upload all files directly through the web interface
3. Make sure to enable **Git LFS** for `.safetensors` files

### Important: Git LFS for Large Files

Hugging Face requires Git LFS for files > 10MB:

```bash
git lfs install
git lfs track "*.safetensors"
git lfs track "*.bin"
git add .gitattributes
```

## 📁 Project Structure

```
Color4Anime/
├── app.py                          # Main Gradio application
├── requirements.txt                # Python dependencies
├── README.md                       # This file
├── .gitignore                      # Git ignore rules
├── models/
│   └── controlnet/
│       ├── diffusion_pytorch_model.safetensors  # Your fine-tuned model
│       └── config.json                          # Model config
└── utils/
    ├── preprocessing.py            # Image preprocessing (grayscale, canny, resize)
    └── inference.py                # ControlNet + SD pipeline
```

## 🎮 Usage

1. **Upload an image** (color or grayscale)
2. **Adjust prompts** (optional):
   - Positive prompt: Describe the desired output
   - Negative prompt: What to avoid
3. **Tune parameters** (optional):
   - **Inference Steps:** More = better quality but slower (20 is good default)
   - **Guidance Scale:** How closely to follow prompt (7.5 is good)
   - **ControlNet Scale:** Edge preservation strength (1.0 is good)
   - **Canny Thresholds:** Adjust edge detection sensitivity
4. Click **🎨 Colorize**
5. **Download** the result!

## 🔧 Advanced Configuration

### Change Base Model

Edit `app.py` line 50:
```python
base_model_id="runwayml/stable-diffusion-v1-5"  # Change to your preferred SD model
```

Popular alternatives:
- `stabilityai/stable-diffusion-2-1`
- Any anime-focused SD model (e.g., from Civitai)

### Adjust Default Parameters

Edit the default values in `app.py` Gradio components (lines 90-150)

### Memory Optimization

For limited VRAM, add to `utils/inference.py` after loading pipeline:

```python
# Enable CPU offloading
self.pipe.enable_model_cpu_offload()

# Or enable sequential CPU offload (slower but uses less VRAM)
self.pipe.enable_sequential_cpu_offload()
```

## 📊 Performance Tips

### For CPU Deployment:
- Set `num_inference_steps=10-15` (faster but lower quality)
- Use `target_size=512` (not 768)
- Consider using `torch.compile()` if available

### For GPU Deployment:
- Use FP16: Already enabled automatically
- Enable xFormers: Already enabled if available
- Use `target_size=768` for better quality

## 🐛 Troubleshooting

### "Out of Memory" Error
- Reduce `target_size` to 512
- Lower `num_inference_steps`
- Enable CPU offloading (see Advanced Configuration)

### Model Not Loading
- Check that `diffusion_pytorch_model.safetensors` exists in `models/controlnet/`
- Check that `config.json` exists in the same folder
- Verify config matches ControlNet Canny architecture

### Slow Generation
- **CPU:** This is expected. Consider upgrading to GPU hardware
- **GPU:** Enable xFormers, use FP16, reduce steps

### Poor Quality Results
- Increase `num_inference_steps` (20-30)
- Adjust prompt to be more specific
- Tune `controlnet_conditioning_scale` (try 0.8-1.2)
- Adjust Canny thresholds for better edge detection

## 📦 Dependencies

- Python 3.8+
- PyTorch 2.0+
- Diffusers 0.30.0
- Gradio 4.0+
- OpenCV
- See `requirements.txt` for complete list

## 📄 License

[Specify your license here]

## 🙏 Acknowledgments

- [Stable Diffusion](https://github.com/Stability-AI/stablediffusion)
- [ControlNet](https://github.com/lllyasviel/ControlNet)
- [Diffusers](https://github.com/huggingface/diffusers)
- [Gradio](https://gradio.app/)

## 📧 Contact

[Your contact information]

---

**Note:** This demo uses a fine-tuned ControlNet model for anime/manga colorization. Results may vary based on input image quality and parameters.

