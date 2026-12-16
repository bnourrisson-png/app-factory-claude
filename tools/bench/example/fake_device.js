// Fake device for benches: same contract as the real transport, no hardware.
// Injected with context.add_init_script() before the app loads.
// A real fake would speak the device's protocol (frames, acknowledgements,
// errors, disconnections) so the app's logic is tested end to end.
window.FakeTransport = {
  sent: [],
  async connect() {
    await new Promise(r => setTimeout(r, 50));  // simulate latency
    return { name: 'FAKE-01' };
  },
  async write(bytes) { this.sent.push(bytes); },
};
