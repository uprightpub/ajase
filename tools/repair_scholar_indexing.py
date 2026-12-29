"""Repair AJASE production discoverability and PDF document properties."""
from pathlib import Path
import fitz, json, re, hashlib, os, shutil, tempfile
from xml.etree import ElementTree as ET
ROOT=Path.cwd()
BASE='https://ajase.net/'
data=json.loads((ROOT/'assets/articles.json').read_text(encoding='utf-8'))
assert len(data)==200 and len({a['slug'] for a in data})==200
assert all(a.get('doiStatus')=='registered' and a.get('doi') for a in data)
report=[]
for a in data:
    p=ROOT/a['pdf']
    assert p.is_file() and p.suffix=='.pdf'
    with fitz.open(p) as d:
        assert not d.is_encrypted and d.get_sigflags()<=0
        original_size=p.stat().st_size
        before=[(q.get_text(),tuple(q.rect),len(q.get_links())) for q in d]
        old=d.metadata
        assert not d.get_xml_metadata(), f'Unexpected XMP in {p}'
        m={k:v for k,v in old.items() if k in {'title','author','subject','keywords','creator','producer','creationDate','modDate','trapped'}}
        m.update(title=a['title'],author='; '.join(a['authors']),subject=f"Asian Journal of Applied Science and Engineering; DOI: {a['doi']}")
        # Preserve all other document properties and the archival page streams.
        with tempfile.TemporaryDirectory() as tmp:
            dest=Path(tmp)/p.name
            if original_size>5_000_000:
                assert a['slug']=='2015/20/', f'Unexpected oversized PDF: {p}'
                d.set_metadata(m)
                d.rewrite_images(dpi_threshold=115,dpi_target=105,quality=90,lossy=True,lossless=True,bitonal=False)
                d.save(dest,garbage=4,deflate=True,use_objstms=1)
            else:
                shutil.copy2(p,dest)
                with fitz.open(dest) as copy:
                    copy.set_metadata(m)
                    copy.saveIncr()
            with fitz.open(dest) as new:
                after=[(q.get_text(),tuple(q.rect),len(q.get_links())) for q in new]
                assert before==after, f'Page/text/link change: {p}'
                assert new.metadata['title']==a['title'] and new.metadata['author']=='; '.join(a['authors'])
                assert dest.stat().st_size<5_000_000, f'File still exceeds Scholar limit: {p}'
                assert len(new)==len(d)
            report.append({'article':a['slug'],'doi':a['doi'],'pages':len(before),'before_bytes':original_size,'after_bytes':dest.stat().st_size,'text_geometry_links_equal':True})
            shutil.copy2(dest,p)
# Public, canonical landing pages only. Preserve legacy redirect and certificate noindex.
public=['','archives/','articles/','authors/','about/','editors/','policies/','publication-fees/','submissions/']+[f'{y}/' for y in sorted({int(a['year']) for a in data})]+[a['slug'].strip('/')+'/' for a in data]
for slug in public:
    path=ROOT/slug/'index.html'
    assert path.is_file(), path
    html=path.read_text(encoding='utf-8')
    assert re.search(r'<meta\s+name="robots"\s+content="noindex,follow"\s*/?>',html,re.I) or 'name="robots" content="index,follow"' in html, path
    html=re.sub(r'(<meta\s+name="robots"\s+content=")noindex,follow(")',r'\g<1>index,follow\2',html,flags=re.I)
    canonical=f'<link rel="canonical" href="{BASE+slug}">'
    if re.search(r'<link\s+rel="canonical"[^>]*>',html,re.I):
        html=re.sub(r'<link\s+rel="canonical"[^>]*>',canonical,html,count=1,flags=re.I)
    else:
        html=html.replace('</head>',canonical+'</head>',1)
    path.write_text(html,encoding='utf-8')
# Exclude certificate PDFs, not journal articles; old redirect pages remain accessible for redirects.
(ROOT/'robots.txt').write_text('User-agent: *\nDisallow: /certificates/\n\nSitemap: https://ajase.net/sitemap.xml\n',encoding='utf-8')
urls=ET.Element('urlset',xmlns='http://www.sitemaps.org/schemas/sitemap/0.9')
for slug in public:
    ET.SubElement(ET.SubElement(urls,'url'),'loc').text=BASE+slug
ET.indent(urls)
ET.ElementTree(urls).write(ROOT/'sitemap.xml',encoding='utf-8',xml_declaration=True)
assert len(public)==len(set(public))
print(json.dumps({'pdfs':len(report),'pages':sum(x['pages'] for x in report),'oversized_pdf':[x for x in report if x['before_bytes']>5_000_000],'sitemap_urls':len(public),'all_text_geometry_links_equal':True},ensure_ascii=False,indent=2))
