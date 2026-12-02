# brokendowninfrance.co.uk

Static site for France-to-UK vehicle recovery, served by GitHub Pages (custom domain www.brokendowninfrance.co.uk).

- Edit content/settings in `_build/build.py` (phone, WhatsApp, prices at the top).
- Rebuild: `cd _build && python3 build.py` (writes into `_build/out/`), then copy `_build/out/*` to the repo root.
- `_build/audit.py` checks titles, descriptions, H1s, canonicals, schema and internal links.
