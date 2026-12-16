# Tools

All tools are plain Python 3, no dependency except Playwright for benches.

## `fingerprint.py`

Hashes every shipped file of the web folder and writes `js/build.js`:

```js
window.APP_BUILD = {"version": "1.4.0", "fingerprint": "1A2B 3C4D 5E6F 7A8B", "files": 98};
```

Show `APP_BUILD.version` and `APP_BUILD.fingerprint` in the app's About screen. Run it just before the release commit; `--check` in CI fails if someone forgot.

```bash
python3 tools/fingerprint.py www              # version from package.json
python3 tools/fingerprint.py www --check
```

## `guide_pdf.py`

Prints the HTML user guide to PDF with headless Chrome. Layout (page size, margins, cover, page breaks) lives in the guide's print CSS. Refuses to overwrite an existing PDF.

```bash
python3 tools/guide_pdf.py www/guide/index.html "MyApp-1.4.0-user-guide.pdf"
```

## `bench/`

Base for browser benches ([method](../method/06-testing.md)): local server, headless Chrome with a phone viewport and touch, a `window.APP_TEST` hook injected before the app loads, console errors collected, `check()` counting, `PASS n/m`, non-zero exit on failure.

```bash
pip install playwright && playwright install chromium   # or: export CHROME=/usr/bin/google-chrome
python3 tools/bench/example/t_example.py
```

`example/` holds a tiny app, a fake device injected in place of real hardware, and a bench covering clicks, a long press, a test hook and the fake device. Copy `t_example.py` as the start of each phase's bench.
