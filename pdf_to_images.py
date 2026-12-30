import sys
from pathlib import Path
import fitz  # this is PyMuPDF

chapter = sys.argv[1]                       # e.g. ch01_real_numbers
pdf_path = Path("input") / f"{chapter}.pdf"
out_dir = Path("work") / chapter / "images"
out_dir.mkdir(parents=True, exist_ok=True)

doc = fitz.open(str(pdf_path))
for i, page in enumerate(doc, start=1):
    pix = page.get_pixmap(dpi=150)          # render the page as a picture
    pix.save(str(out_dir / f"page_{i:02d}.png"))
print(f"Saved {len(doc)} page images to {out_dir}")