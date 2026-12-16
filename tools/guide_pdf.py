#!/usr/bin/env python3
"""Print an HTML user guide to PDF with headless Chrome.

Keep the guide as HTML in the repository (the app can show it offline) and
print it for each release:

    python3 guide_pdf.py www/guide/index.html "MyApp-1.4.0-user-guide.pdf"

Page size, margins, page breaks and the cover belong in the guide's own
print CSS (@page, break-before: page, ...). Chrome's header and footer are
turned off. Set CHROME=/path/to/chrome if it is not found automatically.

Chrome keeps its sandbox on. Only in a container running as root, where Chrome
cannot start sandboxed, set CHROME_NO_SANDBOX=1.
"""
import os
import shutil
import subprocess
import sys
import tempfile

CANDIDATES = [
    "google-chrome", "google-chrome-stable", "chromium", "chromium-browser", "chrome",
    r"C:\Program Files\Google\Chrome\Application\chrome.exe",
    r"C:\Program Files (x86)\Google\Chrome\Application\chrome.exe",
    "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome",
]


def find_chrome():
    env = os.environ.get("CHROME")
    if env:
        return env
    for c in CANDIDATES:
        path = shutil.which(c) or (c if os.path.isfile(c) else None)
        if path:
            return path
    sys.exit("Chrome not found: set CHROME=/path/to/chrome")


def main():
    if len(sys.argv) != 3:
        sys.exit(__doc__)
    src, out = sys.argv[1], sys.argv[2]
    if not os.path.isfile(src):
        sys.exit(f"not found: {src}")
    if os.path.exists(out):
        sys.exit(f"refusing to overwrite {out}: choose a new name")
    url = "file://" + os.path.abspath(src).replace(os.sep, "/")
    if not url.startswith("file:///"):
        url = url.replace("file://", "file:///", 1)  # Windows drive letters
    with tempfile.TemporaryDirectory() as profile:
        cmd = [find_chrome(), "--headless=new", "--disable-gpu",
               f"--user-data-dir={profile}", "--no-pdf-header-footer",
               "--virtual-time-budget=10000",  # let scripts and fonts settle
               f"--print-to-pdf={os.path.abspath(out)}", url]
        if os.environ.get("CHROME_NO_SANDBOX") == "1":
            cmd.insert(1, "--no-sandbox")
        r = subprocess.run(cmd, capture_output=True, text=True, timeout=180)
    if r.returncode != 0 or not os.path.isfile(out):
        sys.stderr.write(r.stderr[-2000:])
        sys.exit("PDF failed")
    print(f"{out} ({os.path.getsize(out) // 1024} KB)")


if __name__ == "__main__":
    main()
