"""
PDF OCR Chunking Script
Converts scanned PDF into text chunks saved in intermediate_chunks/ folder.
"""

import fitz
import pytesseract
from PIL import Image
import io
import os
import glob
import time

# ── Config ──────────────────────────────────────────────────────────────────
PAGES_PER_CHUNK = 15          # pages per output text file
ZOOM = 1.8                    # image zoom for OCR (higher = better quality, slower)
OUTPUT_DIR = "/Users/udaysingh/Documents/MD_Sem1_Notes/intermediate_chunks"
# ────────────────────────────────────────────────────────────────────────────

def ocr_page(page, zoom=ZOOM):
    mat = fitz.Matrix(zoom, zoom)
    pixmap = page.get_pixmap(matrix=mat)
    img = Image.open(io.BytesIO(pixmap.tobytes("png")))
    return pytesseract.image_to_string(img).strip()

def main():
    # Find PDF
    files = glob.glob("/Users/udaysingh/Documents/MD_Sem1_Notes/*writer1*.pdf")
    if not files:
        print("ERROR: writer1 PDF not found!")
        return
    pdf_path = files[0]
    print(f"PDF: {pdf_path}")

    os.makedirs(OUTPUT_DIR, exist_ok=True)

    doc = fitz.open(pdf_path)
    total_pages = len(doc)
    total_chunks = (total_pages + PAGES_PER_CHUNK - 1) // PAGES_PER_CHUNK
    print(f"Total pages: {total_pages}")
    print(f"Chunk size: {PAGES_PER_CHUNK} pages → {total_chunks} chunks")
    print(f"Output folder: {OUTPUT_DIR}")
    print(f"Estimated time: ~{total_pages * 3 // 60} minutes\n")

    toc_lines = [f"# Book 1 (Writer 1) — Chunk Index\n",
                 f"Total pages: {total_pages} | Chunk size: {PAGES_PER_CHUNK}\n\n",
                 "| Chunk File | Pages | First words of content |\n",
                 "|------------|-------|------------------------|\n"]

    start_total = time.time()

    for chunk_idx in range(total_chunks):
        page_start = chunk_idx * PAGES_PER_CHUNK          # 0-indexed
        page_end   = min(page_start + PAGES_PER_CHUNK, total_pages)

        chunk_text_parts = []
        first_words = ""

        for pg_num in range(page_start, page_end):
            page = doc[pg_num]
            text = ocr_page(page)

            chunk_text_parts.append(f"\n{'='*60}\nPAGE {pg_num + 1} of {total_pages}\n{'='*60}\n")
            chunk_text_parts.append(text if text else "[PAGE EMPTY OR UNREADABLE]")

            if not first_words and text:
                first_words = text[:60].replace('\n', ' ').strip()

        # Save chunk file
        chunk_filename = f"chunk_{page_start+1:04d}_{page_end:04d}.txt"
        chunk_path = os.path.join(OUTPUT_DIR, chunk_filename)
        with open(chunk_path, 'w', encoding='utf-8') as f:
            f.write(f"# CHUNK {chunk_idx+1}/{total_chunks} — Pages {page_start+1} to {page_end}\n")
            f.write(''.join(chunk_text_parts))

        toc_lines.append(f"| {chunk_filename} | {page_start+1}–{page_end} | {first_words[:60]}... |\n")

        elapsed = time.time() - start_total
        pages_done = page_end
        rate = pages_done / elapsed if elapsed > 0 else 1
        eta = (total_pages - pages_done) / rate
        print(f"[{chunk_idx+1:3d}/{total_chunks}] Pages {page_start+1:3d}-{page_end:3d} saved → {chunk_filename}  |  ETA: {eta/60:.1f} min")

    # Save TOC
    toc_path = os.path.join(OUTPUT_DIR, "00_CHUNK_INDEX.md")
    with open(toc_path, 'w', encoding='utf-8') as f:
        f.writelines(toc_lines)

    doc.close()
    total_time = time.time() - start_total
    print(f"\nDONE! {total_chunks} chunks saved to {OUTPUT_DIR}")
    print(f"Total time: {total_time/60:.1f} minutes")
    print(f"Index saved: {toc_path}")

if __name__ == "__main__":
    main()
