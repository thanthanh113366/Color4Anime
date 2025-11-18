# 🚀 Hướng Dẫn Deploy Chi Tiết

## 🌟 Tùy Chọn Deploy

### Option 1: Hugging Face Spaces (KHUYẾN NGHỊ) ⭐

**Ưu điểm:**
- ✅ FREE GPU T4 (với giới hạn)
- ✅ Tự động CI/CD
- ✅ Public URL
- ✅ Easy setup

**Nhược điểm:**
- ❌ Space có thể sleep sau 48h không hoạt động
- ❌ Giới hạn GPU time (nhưng đủ dùng)

---

## 📝 Chi Tiết Deploy Hugging Face Spaces

### Bước 1: Chuẩn Bị

1. **Tạo tài khoản Hugging Face** (nếu chưa có):
   - Truy cập: https://huggingface.co/join
   - Xác thực email

2. **Tạo Access Token**:
   - Vào: https://huggingface.co/settings/tokens
   - Click "New token"
   - Chọn role: **Write**
   - Copy token (lưu lại để dùng sau)

### Bước 2: Tạo Space

1. Truy cập: https://huggingface.co/spaces
2. Click **"Create new Space"**
3. Điền thông tin:
   - **Space name:** `color4anime` (hoặc tên khác)
   - **License:** MIT (hoặc tùy chọn)
   - **Select the Space SDK:** **Gradio**
   - **Space hardware:** 
     - **CPU basic (FREE)** - Chậm nhưng free
     - **CPU upgrade** - Nhanh hơn một chút
     - **GPU T4 small (FREE với giới hạn)** - NHANH, khuyến nghị
   - **Space visibility:** Public hoặc Private
4. Click **"Create Space"**

### Bước 3: Upload Code

#### Phương pháp A: Git (Khuyến nghị cho file lớn)

```bash
# Clone Space repository
git clone https://huggingface.co/spaces/<your-username>/color4anime
cd color4anime

# Copy all files from Color4Anime project
cp -r /path/to/Color4Anime/* .

# Setup Git LFS for large files
git lfs install
git lfs track "*.safetensors"
git lfs track "*.bin"
git add .gitattributes

# Add all files
git add .

# Commit
git commit -m "Initial commit: Color4Anime demo"

# Push
git push
```

#### Phương pháp B: Web Upload (Dễ nhưng giới hạn kích thước)

1. Trong Space vừa tạo, click **"Files"** tab
2. Click **"Add file"** → **"Upload files"**
3. Upload tất cả files:
   - `app.py`
   - `requirements.txt`
   - `README.md`
   - Thư mục `utils/`
4. Tạo thư mục `models/controlnet/` và upload:
   - `diffusion_pytorch_model.safetensors`
   - `config.json`

**⚠️ Chú ý:** File safetensors > 10MB phải dùng Git LFS!

### Bước 4: Upload Model Files với Git LFS

```bash
# Đảm bảo đã setup Git LFS
git lfs install

# Track safetensors files
git lfs track "*.safetensors"

# Add gitattributes
git add .gitattributes

# Copy your model to models/controlnet/
mkdir -p models/controlnet
cp /path/to/your/diffusion_pytorch_model.safetensors models/controlnet/
cp /path/to/your/config.json models/controlnet/

# Add and commit
git add models/controlnet/
git commit -m "Add fine-tuned ControlNet model"

# Push (may take a while for large files)
git push
```

### Bước 5: Đợi Build

- Hugging Face sẽ tự động build Space
- Xem logs tại tab **"Logs"**
- Thời gian build: 5-10 phút (tùy GPU/CPU)

### Bước 6: Test

- Khi build xong, Space sẽ có status **"Running"**
- Click vào URL hoặc preview để test
- Upload ảnh test và kiểm tra kết quả

---

## ⚙️ Cấu Hình Nâng Cao cho Hugging Face

### Tăng GPU Tier

Trong Space settings:
1. Click **"Settings"**
2. **"Change hardware"**
3. Chọn:
   - **T4 small** (FREE với giới hạn)
   - **T4 medium** ($0.60/hour)
   - **A10G small** ($1.05/hour) - Nhanh hơn nhiều

### Environment Variables

Thêm file `.env` (nếu cần):
```bash
HF_TOKEN=your_token_here
PYTORCH_CUDA_ALLOC_CONF=max_split_size_mb:512
```

### Custom Domain

1. Trong Space settings
2. **"Custom domain"**
3. Nhập domain của bạn

---

## 🐛 Xử Lý Lỗi Thường Gặp

### Lỗi 1: "Out of Memory"

**Nguyên nhân:** VRAM không đủ

**Giải pháp:**
1. Giảm `target_size` xuống 512
2. Thêm vào `utils/inference.py`:
```python
# After loading pipeline
self.pipe.enable_model_cpu_offload()
```

### Lỗi 2: "Module not found"

**Nguyên nhân:** Thiếu dependencies

**Giải pháp:**
- Kiểm tra `requirements.txt`
- Đảm bảo tất cả packages được list

### Lỗi 3: "Model not found"

**Nguyên nhân:** File model không được upload đúng

**Giải pháp:**
```bash
# Kiểm tra cấu trúc thư mục
models/
└── controlnet/
    ├── diffusion_pytorch_model.safetensors  # PHẢI CÓ
    └── config.json                          # PHẢI CÓ
```

### Lỗi 4: Space Sleep sau 48h

**Nguyên nhân:** Hugging Face sleep inactive Spaces

**Giải pháp:**
- Upgrade to **Persistent Storage** (có phí)
- Hoặc tạo cron job ping Space định kỳ

---

## 📊 So Sánh Hardware

| Hardware | Speed/Image | Cost | Recommendation |
|----------|-------------|------|----------------|
| CPU basic | 60-120s | FREE | ❌ Quá chậm |
| CPU upgrade | 30-60s | $0.03/hour | ⚠️ Vẫn chậm |
| T4 small | 5-10s | FREE* | ✅ TỐT NHẤT |
| T4 medium | 5-8s | $0.60/hour | ✅ Nếu cần |
| A10G | 3-5s | $1.05/hour | ⭐ Nhanh nhất |

*FREE với giới hạn usage

---

## 💡 Tips Optimize Performance

### 1. Reduce Model Loading Time
```python
# In app.py, add caching
@st.cache_resource  # If using Streamlit
def load_pipeline():
    # ... existing code
```

### 2. Use Smaller Steps
Mặc định `num_inference_steps=20` → Giảm xuống 15 cho nhanh

### 3. Enable Compilation (PyTorch 2.0+)
```python
# In utils/inference.py
self.pipe.unet = torch.compile(self.pipe.unet, mode="reduce-overhead")
```

---

## 🎯 Checklist Deploy

- [ ] Code đã test local
- [ ] `requirements.txt` đầy đủ
- [ ] Model files trong `models/controlnet/`
- [ ] Git LFS đã setup cho `.safetensors`
- [ ] README.md có thông tin rõ ràng
- [ ] Đã test với nhiều loại ảnh
- [ ] Có xử lý error cases

---

## 📞 Support

Nếu gặp vấn đề:
1. Check Space logs
2. Xem Hugging Face docs: https://huggingface.co/docs/hub/spaces
3. Hỏi trên Hugging Face forums

Good luck! 🚀

