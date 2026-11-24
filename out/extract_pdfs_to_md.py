"""Extract workspace PDFs to Markdown using PyMuPDF (run with .venv/bin/python)."""
from pathlib import Path
import pymupdf

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "out" / "pdf_md"
OUT.mkdir(parents=True, exist_ok=True)

for pdf in sorted([*ROOT.glob("*.pdf"), *ROOT.glob("deliverables/*.pdf")]):
    doc = pymupdf.open(pdf)
    lines = [f"# {pdf.name}", ""]
    for index, page in enumerate(doc, start=1):
        lines.extend([f"## Page {index}", "", page.get_text("text", sort=True).strip(), ""])
    target = OUT / f"{pdf.stem}.md"
    target.write_text("\n".join(lines), encoding="utf-8")
    print(f"{pdf.name} -> {target.relative_to(ROOT)} ({len(doc)} pages)")
