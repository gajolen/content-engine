#!/usr/bin/env python3
"""
Generate branded LinkedIn carousel images from markdown input.

Usage:
    python3 scripts/generate_carousel_images.py <input-md-path>

Reads markdown file, extracts slide content, generates branded PNG images (1080x1080),
and saves them to the same folder as the input file.
"""

import sys
import re
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

# Brand colors
AMBER = (245, 166, 35)        # #F5A623
NEAR_BLACK = (37, 37, 37)     # #252525
WHITE = (255, 255, 255)
OFF_WHITE = (249, 249, 249)

FONT_DIR = "/usr/share/fonts"  # Common Linux font directory
CACHE_DIR = Path.home() / ".cache" / "fonts"


def find_font(family: str, size: int, bold: bool = False) -> ImageFont.FreeTypeFont:
    """Try to find a suitable font, falling back to default."""
    # Common font paths on Linux/macOS
    font_paths = [
        f"/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf" if bold else f"/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf",
        f"/usr/share/fonts/truetype/freefont/FreeSerifBold.ttf" if bold else f"/usr/share/fonts/truetype/freefont/FreeSerif.ttf",
        f"/usr/share/fonts/truetype/liberation/LiberationSerif-Bold.ttf" if bold else f"/usr/share/fonts/truetype/liberation/LiberationSerif-Regular.ttf",
        f"/usr/share/fonts/truetype/ubuntu/Ubuntu-B.ttf" if bold else f"/usr/share/fonts/truetype/ubuntu/Ubuntu-R.ttf",
        f"/System/Library/Fonts/Supplemental/{family} Bold.ttf" if bold else f"/System/Library/Fonts/Supplemental/{family}.ttf",
        f"/System/Library/Fonts/{family} Bold.ttc" if bold else f"/System/Library/Fonts/{family}.ttc",
    ]
    
    for path in font_paths:
        if Path(path).exists():
            try:
                return ImageFont.truetype(path, size)
            except Exception:
                pass
    
    # Fallback to default
    return ImageFont.load_default()


def parse_slides(markdown_path):
    """Parse markdown file and extract slide content."""
    content = markdown_path.read_text()
    
    # Split by horizontal rules
    sections = re.split(r'\n---\n', content)
    
    slides = []
    for i, section in enumerate(sections):
        # Skip the title section at the top (first section before first ---)
        if i == 0 and section.startswith('# '):
            continue
        
        # Look for slide header (## Slide N: ...)
        slide_match = re.search(r'##\s+Slide\s+(\d+):\s*(.+)', section)
        if not slide_match:
            # Skip sections without slide headers (footer, etc.)
            continue
        
        slide_num = slide_match.group(1)
        title = slide_match.group(2).strip()
        
        # Extract subtitle (italic text on its own line)
        italic_match = re.search(r'\n\*(.+?)\*\n', section)
        subtitle = italic_match.group(1) if italic_match else ""
        
        # Extract body content (paragraphs and bullet points)
        lines = section.strip().split('\n')
        body_lines = []
        in_body = False
        for line in lines:
            line = line.strip()
            # Skip headers, emphasis markers, and horizontal rules
            if line.startswith('#') or line.startswith('**') or line.startswith('*') or line == '---':
                if in_body:
                    break  # End of body when we hit another emphasis
                continue
            if not line:
                in_body = True
                continue
            if line.startswith('- ') or line.startswith('* '):
                body_lines.append(line[2:])
            elif re.match(r'^\d+\.', line):
                body_lines.append(line)
            elif in_body or len(body_lines) > 0:
                body_lines.append(line)
        
        body = '\n'.join(body_lines[:4])  # Limit to 4 lines
        
        # Look for CTA in this section
        cta = ""
        if "NegoAgent.ai" in section:
            cta = "NegoAgent.ai"
        
        slides.append({
            'num': slide_num,
            'title': title,
            'subtitle': subtitle,
            'body': body,
            'cta': cta
        })
    
    return slides


def create_slide_image(slide: dict, output_path: Path, width: int = 1080, height: int = 1080):
    """Create a branded slide image."""
    # Create image with white background
    img = Image.new('RGB', (width, height), WHITE)
    draw = ImageDraw.Draw(img)
    
    # Load fonts
    try:
        title_font = find_font("DejaVu Serif", 72, bold=True)
        subtitle_font = find_font("DejaVu Sans", 36)
        body_font = find_font("DejaVu Sans", 28)
        small_font = find_font("DejaVu Sans", 24)
    except Exception:
        title_font = ImageFont.load_default()
        subtitle_font = title_font
        body_font = title_font
        small_font = title_font
    
    # Layout constants
    margin = 80
    content_top = 120
    max_text_width = width - (2 * margin)
    
    # Draw amber accent bar at top
    draw.rectangle([(0, 0), (width, 8)], fill=AMBER)
    
    # Draw slide number indicator (small circle with number)
    circle_x, circle_y = width - 100, 60
    draw.ellipse([(circle_x - 25, circle_y - 25), (circle_x + 25, circle_y + 25)], fill=AMBER)
    draw.text((circle_x - 8, circle_y - 15), slide['num'], font=small_font, fill=WHITE)
    
    # Draw title
    title_y = content_top
    if slide['title']:
        # Split title into lines if too long
        words = slide['title'].split()
        lines = []
        current_line = ""
        for word in words:
            test_line = current_line + " " + word if current_line else word
            # Approximate width check
            if len(test_line) < 25:
                current_line = test_line
            else:
                if current_line:
                    lines.append(current_line)
                current_line = word
        if current_line:
            lines.append(current_line)
        
        for line in lines[:3]:  # Max 3 lines
            draw.text((margin, title_y), line, font=title_font, fill=NEAR_BLACK)
            title_y += 80
    
    # Draw subtitle
    subtitle_y = title_y + 30
    if slide['subtitle']:
        # Draw amber underline for subtitle
        draw.rectangle([(margin, subtitle_y + 35), (margin + 300, subtitle_y + 38)], fill=AMBER)
        draw.text((margin, subtitle_y), slide['subtitle'][:80], font=subtitle_font, fill=(100, 100, 100))
    
    # Draw body content
    body_y = subtitle_y + 100
    if slide['body']:
        body_lines = slide['body'].split('\n')
        for line in body_lines[:5]:  # Max 5 lines
            line = line.strip()
            if not line:
                continue
            # Handle bullet points
            if line.startswith('- ') or line.startswith('*'):
                line = "• " + line.lstrip('- *')
            # Truncate long lines
            if len(line) > 50:
                line = line[:47] + "..."
            draw.text((margin, body_y), line, font=body_font, fill=NEAR_BLACK)
            body_y += 45
    
    # Draw CTA if present (bottom of slide)
    if slide['cta']:
        cta_y = height - 120
        draw.rectangle([(margin, cta_y - 10), (width - margin, cta_y + 45)], fill=OFF_WHITE)
        draw.text((margin + 20, cta_y), f"Learn more: {slide['cta']}", font=subtitle_font, fill=AMBER)
    
    # Draw bottom accent line
    draw.rectangle([(0, height - 8), (width, height)], fill=AMBER)
    
    # Save image
    img.save(output_path, 'PNG', quality=95)
    print(f"  Created: {output_path.name}")


def main():
    if len(sys.argv) != 2:
        print("Usage: python3 scripts/generate_carousel_images.py <input-md-path>")
        sys.exit(1)
    
    input_path = Path(sys.argv[1])
    if not input_path.exists():
        print(f"ERROR: Input file not found: {input_path}", file=sys.stderr)
        sys.exit(1)
    
    output_dir = input_path.parent
    print(f"Parsing slides from: {input_path}")
    
    slides = parse_slides(input_path)
    print(f"Found {len(slides)} slide(s)")
    
    for i, slide in enumerate(slides):
        output_path = output_dir / f"slide-{i+1:02d}.png"
        create_slide_image(slide, output_path)
    
    print(f"\n✅ Generated {len(slides)} images in {output_dir}")
    return output_dir


if __name__ == "__main__":
    main()
