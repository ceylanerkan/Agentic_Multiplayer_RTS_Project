"""All project C# files (UnityRTS/Assets/Scripts and Assets/Tests) -> docs/report/csharp-code.pdf and csharp-code.zip.

Pygments colours the code into one HTML page; Microsoft Edge (headless) prints it to an A4 PDF.
Run from anywhere: python tools/report/code_pdf.py
"""
import datetime
import html
import re
import subprocess
import zipfile
from pathlib import Path

from pygments import highlight
from pygments.formatters import HtmlFormatter
from pygments.lexers import CSharpLexer

ROOT = Path(__file__).resolve().parents[2]
OUT = ROOT / "docs" / "report"
EDGE = Path(r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe")

files = sorted(p for d in ("Scripts", "Tests") for p in (ROOT / "UnityRTS" / "Assets" / d).rglob("*.cs"))
rel = [p.relative_to(ROOT).as_posix() for p in files]
texts = [p.read_text(encoding="utf-8-sig") for p in files]
counts = [t.count("\n") + (not t.endswith("\n")) for t in texts]

md = (OUT / "report.md").read_text(encoding="utf-8").splitlines()
title = md[0].lstrip("# ").strip()
author = re.search(r"Author: ([^,]+), (\d+)\.", "\n".join(md[:6]))

fmt = HtmlFormatter(linenos="inline", style="default", cssclass="code")
css = fmt.get_style_defs(".code") + """
@page { size: A4; margin: 12mm 12mm 14mm 12mm;
        @bottom-center { content: counter(page) " / " counter(pages); font: 8pt Arial; color: #666; } }
body { font: 9pt Arial, sans-serif; color: #111; margin: 0; }
h1 { font-size: 15pt; margin: 0 0 4px; } .sub { margin: 0 0 2px; }
.toc { columns: 2; column-gap: 18px; font: 7.5pt Consolas, monospace; margin: 10px 0 14px; }
.toc a { color: #111; text-decoration: none; } .toc span { color: #777; }
h2 { font: bold 8.5pt Consolas, monospace; background: #e6e6e6; border-left: 3px solid #555; padding: 3px 6px;
     margin: 12px 0 0; break-after: avoid; }
.code pre { font: 7.5pt/1.25 Consolas, monospace; white-space: pre-wrap; overflow-wrap: anywhere; margin: 2px 0 0; }
.code .linenos { color: #999; }
"""

parts = [f"<!doctype html><html><head><meta charset='utf-8'><title>C# source code</title><style>{css}</style></head><body>",
         f"<h1>{html.escape(title)}</h1><p class='sub'><b>C# source code</b> (Unity project, "
         f"UnityRTS/Assets/Scripts and UnityRTS/Assets/Tests): {len(files)} files, {sum(counts):,} lines</p>"]
if author:
    parts.append(f"<p class='sub'>{html.escape(author[1])}, student no. {author[2]}. CSE-377 Game Programming, "
                 f"{datetime.date.today():%d %B %Y}</p>")
parts.append("<div class='toc'>" + "".join(
    f"<div><a href='#f{i}'>{html.escape(r)}</a> <span>{n}</span></div>" for i, (r, n) in enumerate(zip(rel, counts))) + "</div>")
for i, (r, t, n) in enumerate(zip(rel, texts, counts)):
    parts.append(f"<h2 id='f{i}'>{html.escape(r)} ({n} lines)</h2>" + highlight(t, CSharpLexer(), fmt))
parts.append("</body></html>")

page = OUT / "csharp-code.html"
pdf = OUT / "csharp-code.pdf"
page.write_text("".join(parts), encoding="utf-8")
try:
    subprocess.run([str(EDGE), "--headless", "--disable-gpu", "--no-pdf-header-footer", "--disable-pdf-tagging",
                    f"--print-to-pdf={pdf}", page.as_uri()], check=True, timeout=180, capture_output=True)
finally:
    page.unlink()
pages = len(re.findall(rb"/Type\s*/Page[^s]", pdf.read_bytes()))
print(f"wrote {pdf} ({pdf.stat().st_size // 1024} KB, {pages} pages)")

with zipfile.ZipFile(OUT / "csharp-code.zip", "w", zipfile.ZIP_DEFLATED) as z:
    for p, r in zip(files, rel):
        z.write(p, r)
print(f"wrote {OUT / 'csharp-code.zip'} ({len(files)} files)")
