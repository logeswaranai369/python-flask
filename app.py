"""Sample Flask app for the Contixo sample-repo collection.

Listens on $PORT (the Contixo catalog sets python's default to 8000;
the wizard passes that through to the K8s Deployment as the
container's listening port). Returns a friendly HTML page so the
customer can verify the buildpacks pipeline ran end-to-end.
"""

import os
import sys
import platform

from flask import Flask, jsonify

app = Flask(__name__)


@app.route("/")
def home():
    port = os.environ.get("PORT", "8000")
    hostname = os.environ.get("HOSTNAME", "unknown")
    return f"""
<!doctype html>
<html><head><title>Contixo Sample · Python Flask</title>
<style>
  body {{ font-family: -apple-system, BlinkMacSystemFont, sans-serif; max-width: 720px; margin: 4rem auto; padding: 0 1rem; color: #1e293b; }}
  h1 {{ font-size: 2rem; margin-bottom: 0.25rem; }}
  .badge {{ display: inline-block; background: #dbeafe; color: #1e40af; padding: 0.25rem 0.75rem; border-radius: 999px; font-size: 0.75rem; font-weight: 600; }}
  .meta {{ margin-top: 2rem; background: #f8fafc; padding: 1rem; border-radius: 0.5rem; font-family: monospace; font-size: 0.85rem; }}
</style></head>
<body>
  <span class="badge">✓ Built with paketo-buildpacks (Python)</span>
  <h1>Hello from Contixo!</h1>
  <p>This is a Python Flask app deployed via the Contixo dynamic-site wizard.</p>
  <p>The repo had a <code>requirements.txt</code> → detection matched <code>python</code> → buildpacks pipeline ran → image landed in Harbor → kubernetes pod is now serving you this page on port {port}.</p>
  <div class="meta">
    <strong>Runtime:</strong> Python {platform.python_version()}<br>
    <strong>Port:</strong> {port}<br>
    <strong>Hostname:</strong> {hostname}<br>
    <strong>Path:</strong> /
  </div>
</body></html>
"""


@app.route("/healthz")
def healthz():
    return jsonify(status="ok", runtime="python", version=platform.python_version())


if __name__ == "__main__":
    port = int(os.environ.get("PORT", "8000"))
    print(f"contixo sample (python-flask) listening on :{port}", file=sys.stderr)
    app.run(host="0.0.0.0", port=port)
