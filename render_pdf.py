"""Optional: regenerate paper.pdf from the Markdown with pandoc and PyMuPDF."""
from pathlib import Path
import subprocess
import fitz
p=Path(__file__).resolve().parent
html=subprocess.check_output(["pandoc","-f","markdown","-t","html","proof.md","padding.md"],cwd=p,text=True)
header='<div class="cover"><div class="small">RESEARCH NOTE · DECEMBER 2026</div><div class="title">Hook Conjectures and Padding in CRIM</div><div class="subtitle">Solutions to Conjectures 7–9 and Questions 5–6<br>Bašić–Gottlieb–Krnc, arXiv:2606.16828v1</div><p>AI-assisted research note · 14 December 2026 · Unrefereed</p></div>'
css="""
body{font-family:serif;font-size:10.1pt;color:#19232a;}
.title{font-size:25pt;line-height:1.13;color:#183f4b;font-weight:bold;margin:14pt 0 8pt;}
.subtitle{font-size:12pt;line-height:1.2;color:#294d59;}
.small{font:9pt sans-serif;color:#375d67;}
.cover{border-bottom:1pt solid #abc2c5;margin:0 0 18pt;padding-bottom:7pt}
h1{font-size:18pt;color:#183f4b;margin:16pt 0 10pt}
h2{font-size:13pt;color:#183f4b;margin:11pt 0 7pt}
p{margin:0 0 6pt;line-height:1.18}
code{font-size:9pt;color:#243e48}
a{color:#1d5369}
"""
land=fitz.paper_rect("a4"); body=land+ (47,43,-47,-41)
story=fitz.Story(html=header+html,user_css=css)
out=p/"paper.pdf"
temp=p/".rendered.pdf"
writer=fitz.DocumentWriter(str(temp))
while True:
 page=writer.begin_page(land)
 more,_=story.place(body)
 story.draw(page)
 writer.end_page()
 if not more:
  break
writer.close()
doc=fitz.open(temp)
for i,page in enumerate(doc,1):
 page.insert_text((52,land.y1-28),f"CRIM · Hook Conjectures and Padding                              {i}",fontname="hebo",fontsize=8,color=(.2,.35,.42))
doc.set_metadata({"title":"Hook Conjectures and Padding in CRIM","author":"AI-assisted research note"})
doc.subset_fonts()
doc.save(out,garbage=4,deflate=True)
doc.close()
temp.unlink()
