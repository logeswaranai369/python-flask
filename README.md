# Sample 02 — Python Flask (buildpacks path)

Minimal Flask app — exercises the buildpacks Python pipeline.

## What this exercises

| Step | What happens |
|---|---|
| Detection | `runtime_detection` sees `requirements.txt` → matches `python` |
| Catalog | Resolves to the `python-312` catalog row (port 8000) |
| Wizard | Renders the **happy-path Runtime panel** (green "Python project detected") |
| Build | `paketo-buildpacks/builder-jammy-base` detects Python, runs `pip install -r requirements.txt`, reads `Procfile` for the start command |
| Deploy | Harbor digest → K8s Deployment → public URL serves the page on port 8000 |

## What to verify

1. Site goes Live within 2–4 minutes.
2. Visit the site URL → blue "Built with paketo-buildpacks (Python)" badge.
3. `/healthz` returns `{"status":"ok","runtime":"python"}`.
4. **Deploys tab** shows captured build log including pip output.

## Files

* `requirements.txt` — Flask only, kept minimal so install is fast.
* `app.py` — Flask app serving HTML + `/healthz`.
* `Procfile` — paketo reads `web: python app.py` to know how to start the app. Without this, paketo falls back to detecting a `wsgi.py` or `main.py`.

## To use

1. Push this folder as a public GitHub repo.
2. `/sites/create` → Dynamic → connect this repo.
3. Detection should auto-fill: runtime = Python 3.12, port = 8000.
4. Hit Deploy and watch build progress in the Deploys tab.
