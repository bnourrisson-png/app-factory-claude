"""Base for browser benches.

Serves a web folder locally, opens it in headless Chrome (Playwright), lets the
bench act like a user, counts checks and fails loudly.

    from common import Bench
    with Bench("www", phone=True, test_flags={"skipOnboarding": True}) as b:
        b.page.click("#add")
        b.check("one item listed", b.page.locator(".item").count() == 1)

Install once:  pip install playwright   (then either `playwright install chromium`
or set CHROME=/path/to/google-chrome to use an installed Chrome).

Environment:
    CHROME      path of a Chrome/Chromium binary (optional)
    BENCH_SHOW  set to 1 to watch the browser (not headless)
"""
import functools
import http.server
import os
import socketserver
import sys
import threading
import time

from playwright.sync_api import sync_playwright

PHONE = {"width": 390, "height": 844}
DESKTOP = {"width": 1366, "height": 860}


class _QuietHandler(http.server.SimpleHTTPRequestHandler):
    def log_message(self, *args):
        pass

    def do_GET(self):
        if self.path == "/favicon.ico" and not os.path.isfile(
                os.path.join(self.directory, "favicon.ico")):
            self.send_response(204)  # no console error for a missing favicon
            self.end_headers()
            return
        super().do_GET()


class _Server(socketserver.ThreadingMixIn, http.server.HTTPServer):
    daemon_threads = True
    allow_reuse_address = True


class Bench:
    def __init__(self, web_dir, entry="index.html", phone=True, test_flags=None,
                 ignore_console=()):
        self.web_dir = os.path.abspath(web_dir)
        self.entry = entry
        self.viewport = PHONE if phone else DESKTOP
        self.phone = phone
        self.test_flags = test_flags or {}
        self.ignore_console = tuple(ignore_console)
        self.passed = 0
        self.failed = []
        self.console_errors = []

    # ---- lifecycle -------------------------------------------------------
    def __enter__(self):
        handler = functools.partial(_QuietHandler, directory=self.web_dir)
        self._srv = _Server(("127.0.0.1", 0), handler)
        threading.Thread(target=self._srv.serve_forever, daemon=True).start()
        self.base = f"http://127.0.0.1:{self._srv.server_address[1]}/"

        self._pw = sync_playwright().start()
        opts = {"headless": os.environ.get("BENCH_SHOW") != "1"}
        if os.environ.get("CHROME"):
            opts["executable_path"] = os.environ["CHROME"]
        self.browser = self._pw.chromium.launch(**opts)
        self.context = self.browser.new_context(
            viewport=self.viewport, has_touch=self.phone, is_mobile=self.phone)
        # Test hook: set before any app script runs. The app reads window.APP_TEST.
        self.context.add_init_script(
            "window.APP_TEST = Object.assign(window.APP_TEST || {}, %s);"
            % _json(self.test_flags))
        self.page = self.open()
        return self

    def open(self, path=None):
        """Open a page (new tab) of the app and collect its console errors."""
        page = self.context.new_page()
        page.on("console", lambda m: m.type == "error" and self._console(m.text))
        page.on("pageerror", lambda e: self._console(str(e)))
        page.goto(self.base + (path or self.entry))
        page.wait_for_load_state("networkidle")
        return page

    def _console(self, text):
        if not any(s in text for s in self.ignore_console):
            self.console_errors.append(text)

    def __exit__(self, exc_type, exc, tb):
        if exc is not None:
            self.failed.append(f"crash: {exc_type.__name__}: {exc}")
        self.check("no console errors", not self.console_errors,
                   "; ".join(self.console_errors[:5]))
        try:
            self.browser.close()
            self._pw.stop()
        finally:
            self._srv.shutdown()
        total = self.passed + len(self.failed)
        print(f"\n{'PASS' if not self.failed else 'FAIL'} {self.passed}/{total}")
        for f in self.failed:
            print("  -", f)
        sys.exit(0 if not self.failed else 1)

    # ---- checks ----------------------------------------------------------
    def check(self, name, condition, detail=""):
        if condition:
            self.passed += 1
            print(f"  ok   {name}")
        else:
            self.failed.append(f"{name}{(': ' + detail) if detail else ''}")
            print(f"  FAIL {name} {detail}")
        return bool(condition)

    def wait_for(self, predicate_js, timeout=5.0, page=None):
        """Poll a JS expression until truthy. Returns its value or None."""
        page = page or self.page
        end = time.time() + timeout
        while time.time() < end:
            v = page.evaluate(predicate_js)
            if v:
                return v
            time.sleep(0.05)
        return None

    # ---- gestures --------------------------------------------------------
    def long_press(self, selector, ms=700, page=None):
        """Touch long press on an element (touchstart, wait, touchend)."""
        page = page or self.page
        el = page.locator(selector).first
        el.evaluate(_TOUCH_JS, "touchstart")
        page.wait_for_timeout(ms)
        el.evaluate(_TOUCH_JS, "touchend")

    def screenshot(self, path, page=None):
        """Save a screenshot (never overwrites)."""
        if os.path.exists(path):
            raise FileExistsError(path)
        (page or self.page).screenshot(path=path)


_TOUCH_JS = """(el, type) => {
  const r = el.getBoundingClientRect();
  const t = new Touch({identifier: 1, target: el,
                       clientX: r.x + r.width / 2, clientY: r.y + r.height / 2});
  const live = type === 'touchend' ? [] : [t];
  el.dispatchEvent(new TouchEvent(type, {bubbles: true, cancelable: true,
                   touches: live, targetTouches: live, changedTouches: [t]}));
}"""


def _json(obj):
    import json
    return json.dumps(obj)
