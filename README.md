# kamranvisuals.com

Live website files for Kamran Architectural Visuals, deployed to Hostinger.
Every push to the `main` branch is deployed automatically by Hostinger's Git auto-deployment.

- New articles live in `insights/` and must be linked from `insights.html` and listed in `sitemap.xml`.
- When changing text on an existing page, update both `page.html` and its matching `.txt` files, or visitors who click through from another page may see the old text.

Auto-deployment connected on 2026-11-03.

## Guide pages and safe edits (`_src/`)

`_src/` holds the tools used to edit this site (web access to it is blocked by `_src/.htaccess`):

- `guides.py` — content of the plain-HTML guides in `insights/` (ADU, barndominium, sketch-to-3D, home addition, Airbnb, kitchen remodel). Edit, then run `python3 _src/build_guides.py`. These pages have no React data, so the `.html` file is the only copy.
- `patch_insights_list.py`, `patch_related_guides.py`, `patch_sitemap.py` — add new guides to the Insights list, the "Related guides" lists on service pages and `sitemap.xml`. Each is safe to run again.
- `react_patch.py` — helpers that change a React page's visible HTML and every copy of its React data (`page.html` inline data, `page.txt`, `page/__next.*.txt`) together. Editing only one copy makes React show the old version after the page loads.

`llms.txt` is a plain summary of the business for AI assistants.
