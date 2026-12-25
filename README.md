# AJASE website

Migration preview on GitHub Pages. Do not connect ajase.net until archive and old URL redirects are complete, and remove preview robots restrictions only at cutover.

## Data and publication workflow
- Add original article PDFs at `pdfs/YYYY/ID.pdf`; original journal-issued certificates at `certificates/YYYY/ID.pdf` (do not include confidential data).
- Verify titles, author names, dates, volume/issue, page ranges, abstract, references, and individual DOI from the PDF and legacy OJS/Crossref.
- Each article gets its own static HTML landing page, e.g. `2024/83/index.html`. Preserve legacy OJS article IDs and redirects; never invent DOI registrations.
- Update `assets/articles.json` and the year, article, home, search listings. Add working PDF and certificate links only when the actual file is present; populate citation_pdf_url, canonical and scholarly metadata at launch.
- Retain original article licences and confirm journal title/ISSN, editorial policies, submission channel, and any author fees.
- Add XML sitemap, production robots.txt, DOI destination checks and site verification at cutover. Audit all article and PDF links, then connect the custom domain and enable HTTPS. Keep OJS backup and avoid deleting the old site before verification.
- Analytics and citation ranking require verified data; the preview avoids fictitious metrics.
