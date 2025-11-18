# ControlNet Model Files

⚠️ **IMPORTANT:** Place your fine-tuned model files here!

## Required Files:

1. **diffusion_pytorch_model.safetensors** - Your fine-tuned ControlNet model
2. **config.json** - Model configuration file

## Expected Structure:

```
models/
└── controlnet/
    ├── diffusion_pytorch_model.safetensors  ← Your trained model
    └── config.json                          ← Config from training
```

## Where to Get These Files:

### From Kaggle Training:
1. Go to your Kaggle notebook output
2. Download both files:
   - `diffusion_pytorch_model.safetensors`
   - `config.json`
3. Copy them to this directory

### From Local Training:
```bash
# Copy from your training output directory
cp /path/to/training/output/diffusion_pytorch_model.safetensors ./
cp /path/to/training/output/config.json ./
```

## File Sizes:

- **diffusion_pytorch_model.safetensors:** ~1.4GB (typical for ControlNet SD 1.5)
- **config.json:** ~2KB

## Verification:

After copying files, verify:

```bash
# Windows PowerShell
ls
# Should show both files

# Linux/Mac
ls -lh
# Should show both files with sizes
```

## For Git/GitHub:

If uploading to GitHub, use **Git LFS** for the safetensors file:

```bash
git lfs install
git lfs track "*.safetensors"
git add .gitattributes
git add diffusion_pytorch_model.safetensors
git add config.json
git commit -m "Add fine-tuned ControlNet model"
git push
```

## Hugging Face Spaces:

The `.gitattributes` file in project root already tracks `*.safetensors`, so just:

```bash
git add models/controlnet/
git commit -m "Add ControlNet model"
git push
```

---

**Need Help?**
- Check `SETUP_LOCAL.md` for setup instructions
- Check `DEPLOYMENT_GUIDE.md` for deployment instructions

