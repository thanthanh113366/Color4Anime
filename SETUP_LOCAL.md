# 🏠 Hướng Dẫn Setup Local

## Yêu Cầu Hệ Thống

### Tối Thiểu:
- Python 3.8+
- RAM: 8GB
- Disk: 10GB free space
- OS: Windows/Linux/macOS

### Khuyến Nghị:
- Python 3.10+
- RAM: 16GB+
- GPU: NVIDIA với 6GB+ VRAM (RTX 3060 trở lên)
- CUDA 11.8 hoặc 12.1

---

## 📦 Bước 1: Clone Repository

```bash
git clone <your-repo-url>
cd Color4Anime
```

---

## 🐍 Bước 2: Setup Python Environment

### Option A: venv (Built-in)

```bash
# Tạo virtual environment
python -m venv venv

# Activate
# Windows:
venv\Scripts\activate
# Linux/Mac:
source venv/bin/activate
```

### Option B: Conda (Khuyến nghị)

```bash
# Tạo conda environment
conda create -n color4anime python=3.10
conda activate color4anime
```

---

## 📚 Bước 3: Install Dependencies

### CUDA/GPU Version (Khuyến nghị nếu có GPU)

```bash
# Install PyTorch with CUDA 11.8
pip install torch torchvision --index-url https://download.pytorch.org/whl/cu118

# Install other dependencies
pip install -r requirements.txt
```

### CPU Only Version

```bash
# Install PyTorch CPU
pip install torch torchvision --index-url https://download.pytorch.org/whl/cpu

# Install other dependencies
pip install -r requirements.txt
```

**⚠️ Chú ý:** CPU version sẽ rất chậm (60-120s/ảnh)!

---

## 🎯 Bước 4: Setup Model Files

### Cấu trúc thư mục:

```
Color4Anime/
├── models/
│   └── controlnet/
│       ├── diffusion_pytorch_model.safetensors  # ← Model của bạn
│       └── config.json                          # ← Config của bạn
```

### Copy model files:

```bash
# Tạo thư mục
mkdir -p models/controlnet

# Copy model từ Kaggle hoặc nơi bạn train
# Windows:
copy "path\to\your\diffusion_pytorch_model.safetensors" models\controlnet\
copy "path\to\your\config.json" models\controlnet\

# Linux/Mac:
cp /path/to/your/diffusion_pytorch_model.safetensors models/controlnet/
cp /path/to/your/config.json models/controlnet/
```

---

## ▶️ Bước 5: Run Application

```bash
python app.py
```

**First run sẽ tải thêm models:**
- Stable Diffusion v1.5 (~4GB)
- Tokenizer & Text Encoder (~500MB)

Tổng cộng: ~6-7GB download

### Mở trình duyệt:

```
http://localhost:7860
```

---

## 🧪 Bước 6: Test

1. Upload ảnh test (ảnh trong folder `examples/` nếu có)
2. Giữ nguyên default settings
3. Click "🎨 Colorize"
4. Đợi ~5-10s (GPU) hoặc 60-120s (CPU)
5. Kiểm tra kết quả

---

## ⚙️ Cấu Hình Tùy Chỉnh

### Giảm VRAM Usage (Nếu gặp OOM error)

Sửa `utils/inference.py`, thêm sau dòng `self.pipe = self.pipe.to(self.device)`:

```python
# Enable CPU offloading
self.pipe.enable_model_cpu_offload()

# Hoặc sequential offloading (chậm hơn nhưng dùng ít VRAM hơn)
# self.pipe.enable_sequential_cpu_offload()
```

### Tăng Tốc Độ (Nếu đủ VRAM)

```python
# Enable xFormers (phải install xformers trước)
pip install xformers

# Đã tự động enable trong code
```

### Thay Đổi Base Model

Trong `app.py`, dòng ~50:

```python
pipeline = AnimeColorizationPipeline(
    controlnet_path="./models/controlnet",
    base_model_id="runwayml/stable-diffusion-v1-5",  # ← Thay đổi ở đây
    use_fp16=torch.cuda.is_available()
)
```

Một số alternatives:
- `stabilityai/stable-diffusion-2-1`
- `gsdf/Counterfeit-V2.5` (anime-focused)
- Bất kỳ SD 1.5 compatible model nào

---

## 🐛 Troubleshooting

### 1. Import Error: No module named 'X'

```bash
pip install X
# Hoặc
pip install -r requirements.txt --upgrade
```

### 2. CUDA Out of Memory

**Giải pháp 1:** Giảm `target_size`
```python
# Trong Gradio UI, chọn 512 thay vì 768
```

**Giải pháp 2:** Enable CPU offload (xem phần Cấu Hình)

**Giải pháp 3:** Giảm `num_inference_steps` xuống 10-15

### 3. Slow Generation on GPU

Kiểm tra CUDA có hoạt động:

```python
import torch
print(torch.cuda.is_available())  # Should be True
print(torch.cuda.get_device_name(0))  # Should show your GPU
```

Nếu False:
- Cài lại PyTorch với CUDA
- Check NVIDIA driver

### 4. Model Not Found

```bash
# Kiểm tra files exist
ls models/controlnet/

# Should see:
# diffusion_pytorch_model.safetensors
# config.json
```

### 5. Port Already in Use

Sửa port trong `app.py`:

```python
demo.launch(
    server_port=7861,  # Thay đổi port
    ...
)
```

---

## 📊 Performance Benchmarks

| Hardware | Size | Steps | Time/Image |
|----------|------|-------|------------|
| RTX 4090 | 512 | 20 | ~3s |
| RTX 3060 | 512 | 20 | ~8s |
| RTX 3060 | 768 | 20 | ~15s |
| T4 (Kaggle) | 512 | 20 | ~10s |
| CPU (i7) | 512 | 20 | ~90s |

---

## 🚀 Advanced: Production Setup

### Use Gunicorn for Production

```bash
pip install gunicorn

# Run with gunicorn
gunicorn app:app -w 4 -b 0.0.0.0:7860
```

### Docker (Coming soon)

```bash
# Build
docker build -t color4anime .

# Run
docker run -p 7860:7860 --gpus all color4anime
```

---

## 📝 Development Tips

### Hot Reload

Gradio tự động reload khi save file. Nhưng pipeline sẽ phải reload lại.

### Jupyter Notebook Testing

```python
# Test preprocessing
from utils.preprocessing import preprocess_image
from PIL import Image

img = Image.open("test.jpg")
canny, original_size = preprocess_image(img)
canny.show()
```

### Profile Performance

```python
import time

start = time.time()
# ... your code ...
print(f"Time: {time.time() - start:.2f}s")
```

---

## ✅ Checklist Setup

- [ ] Python 3.8+ installed
- [ ] Virtual environment created & activated
- [ ] PyTorch installed (với CUDA nếu có GPU)
- [ ] All dependencies installed
- [ ] Model files copied to `models/controlnet/`
- [ ] `python app.py` chạy không lỗi
- [ ] Gradio UI mở được trên browser
- [ ] Test với 1 ảnh thành công

---

## 🎯 Next Steps

1. Test với nhiều loại ảnh
2. Tune parameters để có kết quả tốt nhất
3. Deploy online (xem `DEPLOYMENT_GUIDE.md`)
4. Share với bạn bè! 🎉

---

Chúc bạn thành công! 🚀

