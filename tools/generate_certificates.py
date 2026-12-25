#!/usr/bin/env python3
"""Generate unsigned PDF certificates directly from verified article metadata.
Run after adding article metadata and a published PDF. Requires reportlab and DejaVu fonts.
Use from the repository root.
"""
import json, pathlib, sys
from reportlab.pdfgen import canvas
from reportlab.lib.pagesizes import landscape,A4
from reportlab.lib.colors import HexColor
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.graphics.barcode.qr import QrCodeWidget
from reportlab.graphics.shapes import Drawing
from reportlab.graphics import renderPDF
from reportlab.lib.utils import simpleSplit
pdfmetrics.registerFont(TTFont('Deja','/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf'))
pdfmetrics.registerFont(TTFont('DejaBold','/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'))
def certificate(a,path):
 c=canvas.Canvas(str(path),pagesize=landscape(A4));w,h=landscape(A4); navy=HexColor('#132D49');gold=HexColor('#AA8641');c.setFillColor(HexColor('#FDFBF6'));c.rect(0,0,w,h,fill=1,stroke=0)
 for ins,lw in [(20,2),(28,.65)]:
  c.setStrokeColor(gold);c.setLineWidth(lw);c.rect(ins,ins,w-2*ins,h-2*ins,fill=0)
 def center(t,y,size=13,font='Deja',color=navy):
  c.setFillColor(color);c.setFont(font,size);c.drawCentredString(w/2,y,t)
 center('ASIAN JOURNAL OF APPLIED SCIENCE AND ENGINEERING',h-62,15,'DejaBold')
 center('ISSN 2305-915X (Print)  |  2307-9584 (Online)',h-84,10)
 center('CERTIFICATE OF PUBLICATION',h-144,28,'DejaBold');center('This certifies the publication of the article by',h-180,13)
 y=h-215
 for l in simpleSplit(', '.join(a['authors']),'DejaBold',15,w-120):center(l,y,15,'DejaBold');y-=22
 y-=8;center('entitled',y,11);y-=26
 for l in simpleSplit(a['title'],'DejaBold',16,w-126):center(l,y,16,'DejaBold');y-=23
 y-=14;center(f"Volume {a['volume']}  |  {'Special Issue' if a['special'] else 'Issue '+str(a['issue'])}  |  {a['year']}  |  Pages {a['pages']}",y,12);y-=22
 center('Article identifier: '+a['doiSuffix'],y,10)
 certid=f"AJASE-{a['year']}-{a['id']:03d}"
 c.setFont('Deja',9);c.setFillColor(navy);c.drawString(54,76,'Certificate ID: '+certid);c.drawString(54,60,'Generated from the journal archive; no manual signature implied.')
 url='https://ajase.net/'+a['slug'].rstrip('/')
 qr=QrCodeWidget(url);b=qr.getBounds();d=Drawing(65,65,transform=[65/(b[2]-b[0]),0,0,65/(b[3]-b[1]),0,0]);d.add(qr);renderPDF.draw(d,c,w-120,44)
 c.drawRightString(w-128,74,'Verify publication at');c.drawRightString(w-128,60,url)
 c.showPage();c.save()

if __name__ == "__main__":
 root=pathlib.Path(".")
 for a in json.loads((root/"assets/articles.json").read_text()):
  if not a.get("certificate") or not a.get("pdf") or not a.get("id"): continue
  if not (root/a["pdf"]).is_file(): raise FileNotFoundError(a["pdf"])
  path=root/a["certificate"]
  if "--missing-only" in sys.argv and path.exists(): continue
  path.parent.mkdir(parents=True,exist_ok=True);certificate(a,path)
