# Make Carousel Complete — Generate Full LinkedIn Carousel with Front Card and Follower Cards

## Purpose
Read a markdown file defining carousel content, fill HTML card templates (front card + follower cards), generate a front card image, and combine all cards into a single multi-page PDF.

## Usage
```
/make-carousel-complete <relative-path-to-input-md>
```

---

## Step 1 — Parse Input

Read the markdown file at `<project-root>/<relative-path>` (provided in prompt).

Extract:
- Slide 1: headline, subline
- Slides 2+: headline, body

Store the parsed content for template filling.

---

## Step 2 — Copy Templates

Copy the base templates to the input folder:

```bash
cp <project-root>/carousel-front-card.html <input-folder>/front-card.html
cp <project-root>/carousel-follower-cards.html <input-folder>/follower-card-01.html
```

Only create follower card files for the number of follower slides (slides 2+).

---

## Step 3 — Fill Front Card

Edit `<input-folder>/front-card.html`:

1. Replace `<div class="card__headline">` content with Slide 1 headline. 
2. Replace `<div class="card__subline">` content with Slide 1 subline
3. Find `section--top .col-right` (empty div) — this is where the image will go

---

## Step 4 — Fill Follower Cards

For each follower slide (slides 2-N), edit the corresponding `follower-card-XX.html`:

1. Replace `<div class="card__headline">` content with slide headline
2. Replace `<div class="card__body">` content with slide body. Format for excellent readability (proper spacing and new lines, using bullets sparingly, etc.).

---

## Step 5 — Generate Front Card Image

Read the image prompt from:
```
/home/phunix/Projects/content-engine/.pi/prompts/carousel-front-card-image.md
```

Use the MiniMax API directly via Python script to generate and save the image:

```python
import json, urllib.request, os

api_key = os.environ.get("MINIMAX_API_KEY", "")

data = json.dumps({
    "model": "image-01",
    "prompt": "[content from carousel-front-card-image.md]",
    "aspect_ratio": "16:9",
    "n": 1
}).encode()

req = urllib.request.Request(
    "https://api.minimaxi.chat/v1/image_generation",
    data=data,
    headers={"Authorization": f"Bearer {api_key}", "Content-Type": "application/json"}
)

with urllib.request.urlopen(req) as resp:
    result = json.loads(resp.read())
    image_url = result["data"]["image_urls"][0]

output_path = "<input-folder>/card-image.png"
urllib.request.urlretrieve(image_url, output_path)
```

---

## Step 6 — Insert Image into Front Card

Edit `<input-folder>/front-card.html`:

Find `section--top .col-right`:
```html
<div class="col-right"></div>
```

Replace with:
```html
<div class="col-right">
  <img src="card-image.png" alt="Front card image" style="width: 100%; height: 100%; object-fit: cover;" />
</div>
```

---

## Step 7 — Combine into PDF

Run the combine script:

```bash
python3 /home/phunix/Projects/content-engine/scripts/combine_cards_pdf.py <input-folder> <input-folder>/carousel-complete.pdf
```

This creates a single multi-page PDF with all cards.

---

---

## Step 8 — Document title
When (later on) posting the carousel on linkedIn there will be required a document title. This title is important for LinkedIn discovery algorithms. Please assign an appropriate title and add this title at the bottom of the input.md document under new section "## Document Title:" 

## Step 9 — Report

```
✅ Carousel complete!

📁 Folder: <input-folder>
├── input.md
├── card-image.png
├── front-card.html
├── follower-card-01.html
├── follower-card-02.html
...
├── follower-card-0N.html
└── carousel-complete.pdf (N+1 pages)
```

---

## Dependencies

If missing:
```bash
pip install playwright PyPDF2
playwright install chromium
```

---

## Error Handling

| Issue | Solution |
|-------|----------|
| Input file not found | "Could not find input file. Check the path and try again." |
| MiniMax API failed | Retry or report error |
| Template not found | Verify `carousel-front-card.html` and `carousel-follower-cards.html` exist |
| No HTML files | "No HTML files found in folder" |
| Playwright not installed | `pip install playwright && playwright install chromium` |