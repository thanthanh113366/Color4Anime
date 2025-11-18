# Example Images

Place your test images here for quick testing.

## Suggested Test Images:

1. **Line art** - Clean black & white manga/anime line art
2. **Sketch** - Hand-drawn sketches
3. **Screenshots** - Grayscale anime screenshots
4. **Colored images** - Will be auto-converted to grayscale

## Usage:

```bash
# Test with single image
python test_pipeline.py examples/your_image.jpg

# Or use in Gradio UI
python app.py
# Then upload from examples/ folder
```

## Good Test Cases:

- **Simple character** - Single character, clear lines
- **Complex scene** - Multiple characters, detailed background
- **Close-up face** - Portrait/face close-up
- **Full body** - Full character with details

## Expected Results:

- Clear line art → Good colorization
- Blurry images → May have artifacts
- Too many details → May need higher steps/size

---

**Tip:** Start with simple images to test, then try complex ones!

