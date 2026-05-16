#!/usr/bin/env python3
"""
Generate PDF from HTML file for carousel cards.

Usage:
    python3 scripts/make_card_pdf.py <html-file-path> [output-pdf-path]

Dependencies:
    pip install playwright && playwright install chromium
"""

import sys
import subprocess
from pathlib import Path


def check_playwright():
    """Check if playwright is installed."""
    try:
        from playwright.sync_api import sync_playwright
        return True
    except ImportError:
        return False


def html_to_pdf(html_path: Path, output_path: Path = None, width: int = 1080, height: int = 1080):
    """Convert HTML file to PDF using playwright."""
    try:
        from playwright.sync_api import sync_playwright
    except ImportError:
        print("ERROR: playwright not installed. Run: pip install playwright && playwright install chromium")
        sys.exit(1)
    
    html_path = Path(html_path).resolve()
    if not html_path.exists():
        print(f"ERROR: HTML file not found: {html_path}")
        sys.exit(1)
    
    if output_path is None:
        output_path = html_path.parent / f"{html_path.stem}.pdf"
    
    output_path = Path(output_path)
    
    print(f"Converting: {html_path}")
    print(f"Output: {output_path}")
    
    with sync_playwright() as p:
        browser = p.chromium.launch()
        page = browser.new_page()
        
        # Load HTML file
        page.goto(f"file://{html_path}", wait_until="networkidle")
        
        # Generate PDF with custom dimensions
        page.pdf(
            path=str(output_path),
            width=f"{width}px",
            height=f"{height}px",
            print_background=True,
            margin={"top": "0", "right": "0", "bottom": "0", "left": "0"}
        )
        
        browser.close()
    
    print(f"✅ PDF created: {output_path}")
    return output_path


def main():
    if len(sys.argv) < 2:
        print("Usage: python3 scripts/make_card_pdf.py <html-file-path> [output-pdf-path]")
        sys.exit(1)
    
    html_path = Path(sys.argv[1])
    output_path = Path(sys.argv[2]) if len(sys.argv) > 2 else None
    
    html_to_pdf(html_path, output_path)


if __name__ == "__main__":
    main()