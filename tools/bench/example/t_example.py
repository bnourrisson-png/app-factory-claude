#!/usr/bin/env python3
"""Example bench for the example app.

    cd tools/bench/example && python3 t_example.py
"""
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.dirname(HERE))
from common import Bench  # noqa: E402

with Bench(os.path.join(HERE, "www"), phone=True,
           test_flags={"skipOnboarding": True}) as b:
    p = b.page

    # The test hook skipped the welcome screen.
    b.check("welcome skipped by test hook", p.locator("#main").is_visible())

    # Add two items like a user.
    for text in ("first", "second"):
        p.fill("#text", text)
        p.click("#add")
    b.check("two items listed", p.locator(".item").count() == 2)
    b.check("input cleared", p.input_value("#text") == "")

    # Empty input adds nothing.
    p.click("#add")
    b.check("empty input ignored", p.locator(".item").count() == 2)

    # Touch long press marks an item done.
    b.long_press(".item >> nth=0")
    b.check("long press marks done", "done" in (p.get_attribute(".item >> nth=0", "class") or ""))

    # Without hardware, connecting fails cleanly.
    p.click("#connect")
    b.check("real transport fails cleanly",
            b.wait_for("document.getElementById('dev').textContent.startsWith('failed')"))

    # With the fake device injected, connecting works.
    b.context.add_init_script(path=os.path.join(HERE, "fake_device.js"))
    p2 = b.open()
    p2.click("#connect")
    b.check("fake device connects",
            b.wait_for("document.getElementById('dev').textContent === 'connected to FAKE-01'", page=p2))

    # The build fingerprint is present.
    build = p.evaluate("window.APP_BUILD")
    b.check("build fingerprint loaded", bool(build and build.get("fingerprint")))
