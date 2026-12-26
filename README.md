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

## Imported archive (2012–2018)

The imported 148 articles have year-local serials, publisher-neutral archive-copy PDFs, and automatically generated, unsigned publication certificates. The article JSON stores a proposed DOI suffix (not a registered DOI). Preserve verified existing DOI registrations and reconcile duplicates before depositing new identifiers. Certificates identify the publication, not a manual editor signature. To regenerate certificates after adding approved records and PDFs, run `python tools/generate_certificates.py` from the repository root with ReportLab and DejaVu fonts installed. New metadata must be verified before publication. The original archival PDFs are retained separately in the source archives.

## Domain migration checklist (26 December 2026)

- Archive: 200 article records/PDFs/certificates, with year pages through 2027. Original uploaded source archives remain the historical originals.
- Public OJS URL crosswalk: `assets/legacy-routes.json`; verified old article and galley paths have static HTML redirects. These are HTML redirects, not server-issued HTTP 301s. Old IDs absent from the public listings and any conflicting or unpublished records require the private OJS database. Do not redirect unidentified articles to unrelated papers.
- The old public entry for article 91 (2024, Impact of Colours in Religious Places) has no matching supplied PDF. Verify its published status before deciding how to migrate it.
- Historical usage: `assets/usage-metrics.json`; partial public snapshots, not a complete OJS usage report. Home shows the ten highest recorded abstract-view counts. Missing statistics remain unknown, not zero. Do not combine duplicate snapshots or count PDF click events as completed downloads.
- Google Scholar citation counts from the user-provided Publish or Perish export (26 December 2026) were matched to 117 archive articles. See `assets/citation-metrics.json`. The home page displays top 10 among these matched records; unknown counts remain null. Duplicate counts are not summed and tie-breaking is earlier publication year then article serial.
- Before DNS change: obtain a private, restorable backup of the OJS database, application/configuration, public/ private file directories, and usage logs; export published metadata, IDs/galley mappings and usage reports; verify restore/archive integrity and retain DNS zone records. Keep confidential backups out of public GitHub.
- Connect the GitHub Pages custom domain only during the coordinated cutover. Follow GitHub's official custom-domain DNS instructions, retain mail and verification records, verify the domain, HTTPS, root and www routing, PDFs, certificates and old redirects, and verify the site from an independent network. Keep the old installation for rollback.
- Once the new HTTPS domain is verified, remove preview noindex and preview notice, update canonical URLs and scholarly citation_pdf_url to ajase.net, generate production sitemap, allow crawling and submit sitemap in Search Console. Verify canonical and metadata on article pages. No DOI registration is part of this migration.
- For prospective usage, configure a dedicated GA4 web data stream or equivalent analytics account on ajase.net. Collect article landing-page views and PDF-link clicks separately, confirm data collection and export an aggregate by year/serial for rankings. Historical and new periods must be labelled separately unless deduplicated and comparable. No analytics stream is active in the preview.
