# Jenseits

The studio site for Jenseits LLC: motion, broadcast and creative technology by Michael Leng, Brooklyn.

## How it's built

The pages were designed as a Claude Design canvas. `design/` holds those source files: one `.dc.html` per page and component, plus `canvas.json`. `build.py` turns them into a plain static site in `public/`:

- Each page's template and the components it uses (`Halftone`, `Ticker`, `LogoSting`) are inlined into one HTML file.
- `src/dc-lite.js` is a small runtime (no dependencies) that renders the templates in the browser. It handles `{{ holes }}`, `<sc-for>`, `<sc-if>`, `<dc-import>`, events, refs and component lifecycles.
- Asset URLs and page links are rewritten to the site's own paths: `/assets/…`, `/work/<case>`, `/studio`.

There is no build step on Vercel. `public/` is committed and served as-is.

## Routes

| Path | Page |
| --- | --- |
| `/` | Home |
| `/work` | Work index (filter by discipline, list or grid) |
| `/work/<case>` | Case studies: `cbs`, `public`, `fubo`, `cash`, `careerbuilder`, `max`, `intuit`, `pbs`, `verneek`, `yuanfen`, `voidmatter` |
| `/studio` | Studio |

## Editing

1. Edit the files in `design/`, or replace them with a fresh export from the canvas.
2. Put any new media in `public/assets/` as `<asset id>.<ext>`.
3. Run `python3 build.py`.
4. Preview locally with `python3 tools/serve.py public`, then open http://127.0.0.1:8765.
5. Commit and push. Vercel deploys on push.

Set `SITE_URL` before building if the site moves to a custom domain, so canonical and Open Graph URLs point at it.
