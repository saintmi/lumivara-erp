#!/usr/bin/env python3
"""Static validation for the synthetic Lumivara P2 HTML prototype."""
from html.parser import HTMLParser
from pathlib import Path
import re
import subprocess
import tempfile

HTML = Path("prototypes/p2/index.html")
REQUIRED_VIEWS = {"grn", "sales", "fefo", "ar", "tax", "equipment"}

class Audit(HTMLParser):
    def __init__(self):
        super().__init__()
        self.ids = []
        self.nav_targets = []
        self.views = set()
        self.scripts = []
        self.in_script = False
        self.current_script = []

    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        if "id" in attrs:
            self.ids.append(attrs["id"])
        if tag == "button" and attrs.get("data-view"):
            self.nav_targets.append(attrs["data-view"])
        if "view" in attrs.get("class", "").split() and attrs.get("id"):
            self.views.add(attrs["id"])
        if tag == "script":
            self.in_script = True
            self.current_script = []

    def handle_endtag(self, tag):
        if tag == "script" and self.in_script:
            self.scripts.append("".join(self.current_script))
            self.in_script = False

    def handle_data(self, data):
        if self.in_script:
            self.current_script.append(data)

def fail(message):
    raise SystemExit(f"FAIL: {message}")

if not HTML.is_file():
    fail(f"missing {HTML}")
source = HTML.read_text(encoding="utf-8")
audit = Audit()
audit.feed(source)
audit.close()

duplicates = sorted({item for item in audit.ids if audit.ids.count(item) > 1})
if duplicates:
    fail(f"duplicate IDs: {duplicates}")
if audit.views != REQUIRED_VIEWS:
    fail(f"workflow views mismatch: expected {sorted(REQUIRED_VIEWS)}, got {sorted(audit.views)}")
if set(audit.nav_targets) != REQUIRED_VIEWS:
    fail(f"navigation targets mismatch: {sorted(set(audit.nav_targets))}")
if not re.search(r"PROTOTYPE P2.*DATA SINTETIS", source, re.I):
    fail("synthetic prototype notice missing")
if re.search(r"\b(fetch\s*\(|XMLHttpRequest|WebSocket\s*\()", source):
    fail("prototype must remain offline and disconnected from external services")
if len(audit.scripts) != 1:
    fail(f"expected one inline script, got {len(audit.scripts)}")
with tempfile.NamedTemporaryFile("w", suffix=".js", encoding="utf-8") as handle:
    handle.write(audit.scripts[0])
    handle.flush()
    subprocess.run(["node", "--check", handle.name], check=True)
print("PASS: six views, navigation mapping, unique IDs, synthetic notice, offline boundary and JavaScript syntax")
