#!/usr/bin/env python3
"""
Generate a PDF from carousel slide images.

Usage:
    python3 scripts/make_carousel_pdf.py <output-folder>

Reads all *.png files from the folder (sorted alphabetically),
creates one PDF page per image at 1080×1080 points (15×15 inches at 72 DPI),
and saves as carousel.pdf in the same folder.
"""

import sys
import os
from pathlib import Path
from fpdf import FPDF


def make_carousel_pdf(folder_path: str) -> Path:
    """Generate PDF from PNG images in folder."""
    folder = Path(folder_path)

    # Find PNG files sorted alphabetically
    png_files = sorted(folder.glob("*.png"))

    if not png_files:
        print(f"ERROR: No PNG files found in {folder_path}", file=sys.stderr)
        print("Please generate images first.", file=sys.stderr)
        sys.exit(1)

    print(f"Found {len(png_files)} image(s) to assemble into PDF")

    # Create PDF with custom page size (1080 x 1080 points = 15 x 15 inches at 72 DPI)
    pdf = FPDF(unit="pt", format=(1080, 1080))

    for png_file in png_files:
        print(f"  Adding: {png_file.name}")
        pdf.add_page()
        # Fill entire page with image
        pdf.image(str(png_file), x=0, y=0, w=1080, h=1080)

    output_path = folder / "carousel.pdf"
    pdf.output(str(output_path))
    print(f"PDF created: {output_path}")

    return output_path


if __name__ == "__main__":
    if len(sys.argv) != 2:
        print("Usage: python3 scripts/make_carousel_pdf.py <output-folder>")
        sys.exit(1)

    folder_path = sys.argv[1]

    if not os.path.isdir(folder_path):
        print(f"ERROR: Folder not found: {folder_path}", file=sys.stderr)
        sys.exit(1)

    make_carousel_pdf(folder_path)
