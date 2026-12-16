# 6. Testing

"It should work" is not evidence. Every phase leaves an automated bench that runs the real app and checks what was asked.

## Browser benches

For a web, hybrid (Capacitor, Cordova) or Electron app, the user interface runs in a browser engine. A bench:

1. serves the app's web folder on a local port;
2. opens it in headless Chrome;
3. clicks, types and reads like a user would;
4. asserts results, collects console errors;
5. prints `PASS n/m` and exits non-zero on failure.

Base: [`tools/bench/`](../tools/bench/).

## Good practices

- **One bench per phase**, named after the version and phase (`t_1_4_p2.py`). Keep the old ones: they become your regression suite.
- **Count checks.** "47/47" in the handover file tells the next conversation what green means.
- **Test hooks, not test builds.** A global flag set before the page loads (for example `window.APP_TEST = {...}`) can skip onboarding screens or fix the clock. Never ship different code for tests.
- **Simulate hardware.** For Bluetooth, USB, serial devices, sensors: write a fake device in JavaScript that speaks the same protocol and inject it in place of the real one. Most logic can then be tested without the device.
- **Compare with the previous version** when a format or protocol changes: load the old version's files and check it ignores or handles what the new one sends.
- **Phone-sized viewport** (e.g. 390×844) and touch events where the feature is touch-specific (long press, swipe).
- **Rerun everything after merge**, not just the new bench.

## What benches cannot see

Keep a "to check on real hardware" list in the handover file: real devices and sensors, readability outdoors, battery, background behaviour on a real phone, store installation, antivirus warnings on a desktop installer. Only you can tick those.
