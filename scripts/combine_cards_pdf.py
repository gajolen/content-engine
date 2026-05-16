#!/usr/bin/env python3
"""
Combine multiple HTML card files into a single multi-page PDF.

Usage:
    python3 scripts/combine_cards_pdf.py <folder-path> [output-pdf-path]

Dependencies:
    pip install playwright && playwright install chromium
"""

import sys
from pathlib import Path
import os
import re
import tempfile
import mistune


def render_markdown(text: str) -> str:
    """Render markdown text to HTML, with styling for better readability."""
    md = mistune.create_markdown(
        plugins=['strikethrough', 'table', 'url', 'task_lists', 'def_list']
    )
    html = md(text)
    # Wrap in a styled container and convert newline blocks to proper spacing
    html = html.replace('<p>', '<p class="md-para">')
    html = html.replace('<li>', '<li class="md-li">')
    return html


def combine_cards_pdf(folder_path: Path, output_path: Path = None, width: int = 1080, height: int = 1080):
    """Convert all HTML files in a folder to a single multi-page PDF."""
    try:
        from playwright.sync_api import sync_playwright
    except ImportError:
        print("ERROR: playwright not installed. Run: pip install playwright && playwright install chromium")
        sys.exit(1)
    
    folder_path = Path(folder_path).resolve()
    if not folder_path.exists():
        print(f"ERROR: Folder not found: {folder_path}")
        sys.exit(1)
    
    # Find all HTML files, sorted with front-card first, then follower cards
    html_files = sorted(folder_path.glob("*.html"), key=lambda f: (
        0 if f.name.startswith("front-card") else 1,
        f.name
    ))
    if not html_files:
        print(f"ERROR: No HTML files found in: {folder_path}")
        sys.exit(1)
    
    if output_path is None:
        output_path = folder_path / "carousel-complete.pdf"
    
    output_path = Path(output_path)
    
    print(f"Found {len(html_files)} HTML files:")
    for f in html_files:
        print(f"  - {f.name}")
    
    with sync_playwright() as p:
        browser = p.chromium.launch()
        context = browser.new_context()
        
        pdf_pages = []
        
        for html_file in html_files:
            print(f"Processing: {html_file.name}")
            content = html_file.read_text(encoding='utf-8')
            
            # If this is a follower card, render markdown in the body
            if 'follower-card' in html_file.name:
                body_match = re.search(r'<div class="card__body">(.*?)</div>', content, re.DOTALL)
                if body_match:
                    raw_text = body_match.group(1).strip()
                    rendered_html = render_markdown(raw_text)
                    content = content.replace(body_match.group(0), 
                        f'<div class="card__body">{rendered_html}</div>')
            
            # Write modified content to temp file for rendering
            # Use same directory as original to preserve relative image paths
            temp_html_path = str(folder_path / f"_temp_{html_file.name}")
            with open(temp_html_path, 'w', encoding='utf-8') as f:
                f.write(content)
            
            page = context.new_page()
            page.goto(f"file://{Path(temp_html_path).resolve()}", wait_until="networkidle")
            
            # Generate PDF for this page
            pdf_bytes = page.pdf(
                width=f"{width}px",
                height=f"{height}px",
                print_background=True,
                margin={"top": "0", "right": "0", "bottom": "0", "left": "0"}
            )
            pdf_pages.append(pdf_bytes)
            page.close()
        
        browser.close()
    
    # Combine PDFs using PyPDF2 if available, otherwise just save the last one
    try:
        from PyPDF2 import PdfMerger
        merger = PdfMerger()
        
        # Save each page to temp files and merge
        temp_files = []
        for i, pdf_bytes in enumerate(pdf_pages):
            temp_fd, temp_path = tempfile.mkstemp(suffix=f"_page_{i}.pdf")
            os.close(temp_fd)
            with open(temp_path, 'wb') as f:
                f.write(pdf_bytes)
            temp_files.append(temp_path)
            merger.append(temp_path)
        
        merger.write(str(output_path))
        merger.close()
        
        # Clean up temp files
        for temp_path in temp_files:
            os.unlink(temp_path)
            
    except ImportError:
        print("WARNING: PyPDF2 not installed. Saving first page only.")
        print("Install with: pip install PyPDF2")
        if pdf_pages:
            with open(output_path, 'wb') as f:
                f.write(pdf_pages[0])
    
    print(f"✅ PDF created: {output_path} ({len(pdf_pages)} pages)")
    return output_path


def main():
    if len(sys.argv) < 2:
        print("Usage: python3 scripts/combine_cards_pdf.py <folder-path> [output-pdf-path]")
        sys.exit(1)
    
    folder_path = Path(sys.argv[1])
    output_path = Path(sys.argv[2]) if len(sys.argv) > 2 else None
    
    combine_cards_pdf(folder_path, output_path)


if __name__ == "__main__":
    main()