# Make Front Card — Generate LinkedIn Carousel Front Card with Image

## Purpose
Generate a branded LinkedIn carousel front card image, insert it into the HTML template, and export as PDF.

## Usage
```
/make-front-card
```

---

## Step 1 — Read Image Prompt

Read the image generation prompt from:
```
/home/phunix/Projects/content-engine/.pi/prompts/carousel-front-card-image.md
```

Store this prompt for use in image generation.

---

## Step 2 — Generate Image

Use the `generate_image` tool with:
- **model**: `image-01`
- **aspect ratio**: `16:9` (closest to 1010×508)
- **prompt**: The content from carousel-front-card-image.md
- **n**: 1
- **size**: 1010x508 (width x height)

> Note: MiniMax image-01 may not accept exact pixel dimensions. Use aspect ratio and note target dimensions in the prompt if needed.

---

## Step 3 — Save Image

The generated image needs to be saved. After generation:

1. Check if the image was saved to `~/.pi/agent/generated-images/`
2. If saved, copy it to:
   ```
   /home/phunix/Projects/content-engine/carousel-posts/{date}/card-image.png
   ```
3. If not saved, note the image must be saved to the project manually or use the `bash` tool to download it.

---

## Step 4 — Create Output Folder

Create a new folder with today's date:
```
/home/phunix/Projects/content-engine/carousel-posts/YYYY-MM-DD/
```

Use the current date in the format `YYYY-MM-DD`.

---

## Step 5 — Copy HTML Template

Copy the base template from:
```
/home/phunix/Projects/content-engine/carousel-front-card.html
```

To the new folder:
```
/home/phunix/Projects/content-engine/carousel-posts/{date}/carousel-front-card.html
```

---

## Step 6 — Insert Image into HTML

Edit the copied HTML file to insert the generated image:

1. Find the `<div class="col-right"></div>` inside `<div class="section section--top">`

2. Replace it with:
```html
<div class="col-right">
  <img src="card-image.png" alt="Carousel front card image" style="width: 100%; height: 100%; object-fit: cover;" />
</div>
```

---

## Step 7 — Generate PDF

Use the PDF script to convert the HTML to PDF:

```bash
python3 /home/phunix/Projects/content-engine/scripts/make_card_pdf.py \
  /home/phunix/Projects/content-engine/carousel-posts/{date}/carousel-front-card.html \
  /home/phunix/Projects/content-engine/carousel-posts/{date}/carousel-front.pdf
```

If playwright is not installed, run:
```bash
pip install playwright && playwright install chromium
```

---

## Step 8 — Report Success

Report:
```
✅ Front card generated!

📁 Folder: carousel-posts/{date}/
🖼️ Image: card-image.png (1010×508)
📄 Card: carousel-front-card.html (with image inserted)
📕 PDF: carousel.pdf (1080×1080)
```

---

## Error Handling

| Issue | Solution |
|-------|----------|
| Image not saved | Check `~/.pi/agent/generated-images/` or regenerate |
| HTML file not found | Verify `carousel-front-card.html` exists |
| PDF tool not installed | Install `playwright` or `wkhtmltopdf` |
| Folder creation failed | Check write permissions |

---

## Dependencies

If `playwright` is not installed, run:
```bash
pip install playwright
playwright install chromium
```

If `wkhtmltopdf` is preferred:
```bash
# macOS
brew install wkhtmltopdf
# Ubuntu/Debian
sudo apt-get install wkhtmltopdf
```