# ⚡ Quick Start - 5 Phút Setup

## 🎯 TL;DR - Chạy Local Nhanh Nhất

```bash
# 1. Clone repo
git clone <your-repo> && cd Color4Anime

# 2. Install
pip install -r requirements.txt

# 3. Copy model của bạn
# Copy diffusion_pytorch_model.safetensors và config.json vào models/controlnet/

# 4. Run
python app.py

# 5. Mở browser: http://localhost:7860
```

**Done!** 🎉

---

## 🌐 Deploy Hugging Face Spaces - 10 Phút

### Cách 1: Web UI (Dễ nhất)

1. Tạo Space: https://huggingface.co/spaces
2. Chọn **Gradio** SDK
3. Chọn **GPU T4 small** (FREE)
4. Upload tất cả files (kéo thả vào web)
5. Done! Link public tự động

### Cách 2: Git (Cho file lớn)

```bash
# Clone Space
git clone https://huggingface.co/spaces/<username>/<space-name>
cd <space-name>

# Copy files
cp -r ../Color4Anime/* .

# Setup Git LFS
git lfs install
git lfs track "*.safetensors"

# Push
git add .
git commit -m "Initial commit"
git push
```

**Link public tự động!** 🚀

---

## ⚙️ Fix Common Issues

### Out of Memory
```python
# Thêm vào utils/inference.py (sau dòng 58):
self.pipe.enable_model_cpu_offload()
```

### Chậm quá
- Giảm Steps xuống 15
- Dùng size 512 (không dùng 768)
- Nâng cấp lên GPU T4

### Model không load
```bash
# Check file có đúng chỗ không:
ls models/controlnet/
# Phải thấy: diffusion_pytorch_model.safetensors và config.json
```

---

## 📁 Files Bắt Buộc

```
Color4Anime/
├── app.py                    ✅ Có sẵn
├── requirements.txt          ✅ Có sẵn
├── utils/                    ✅ Có sẵn
└── models/controlnet/
    ├── diffusion_pytorch_model.safetensors  ❌ BẠN PHẢI THÊM
    └── config.json                          ❌ BẠN PHẢI THÊM
```

---

## 🎮 Test Nhanh

1. Upload ảnh bất kỳ
2. Click "Colorize"
3. Đợi 5-10s (GPU) hoặc 60s (CPU)
4. Download kết quả

---

## 📚 Docs Chi Tiết

- **Setup local đầy đủ:** `SETUP_LOCAL.md`
- **Deploy chi tiết:** `DEPLOYMENT_GUIDE.md`
- **README:** `README.md`

---

## 💡 Pro Tips

- **Prompt tốt = kết quả tốt:** "anime character, colorful, high quality, detailed"
- **Canny thresholds:** Tăng nếu nhiều noise, giảm nếu thiếu line
- **Seed:** Dùng cùng 1 số để reproduce kết quả
- **ControlNet scale:** Tăng để giữ edges chặt hơn (0.8-1.2)

---

**Còn thắc mắc?** Đọc docs hoặc check code - có nhiều comments! 📝

