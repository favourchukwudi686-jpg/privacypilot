import test from "node:test";
import assert from "node:assert/strict";
import { Engine } from "../runtime/engine.js";

function makeEngine(onConsent = null) {
  const engine = Object.create(Engine.prototype);
  const events = [];
  engine.consent = new Map();
  engine.consentTail = Promise.resolve();
  engine.onConsent = onConsent;
  engine.trace = {
    note(kind, fields) {
      events.push({ kind, fields });
    },
  };
  return { engine, events };
}

const peer = (peerOrigin = "https://peer.example") => ({
  kind: "network",
  phase: "validate",
  peerOrigin,
});

test("missing consent UI fails closed and records the denial", async () => {
  const { engine, events } = makeEngine();

  const decision = await engine.requestConsent(peer());

  assert.equal(decision, "decline");
  assert.deepEqual(events, [{
    kind: "consent",
    fields: {
      peerOrigin: "https://peer.example",
      phase: "validate",
      decision: "denied_no_consent_ui",
    },
  }]);
});

test("an explicit allow is returned without creating a remembered grant", async () => {
  let calls = 0;
  const { engine } = makeEngine(async () => {
    calls += 1;
    return "allow";
  });

  assert.equal(await engine.requestConsent(peer()), "allow");
  assert.equal(engine.consent.has("https://peer.example"), false);
  assert.equal(calls, 1);
});

test("remembered approval is scoped to the exact peer origin", async () => {
  const asked = [];
  const { engine } = makeEngine(async (info) => {
    asked.push(info.peerOrigin);
    return "always";
  });

  assert.equal(await engine.requestConsent(peer()), "allow");
  assert.equal(await engine.requestConsent(peer()), "allow");
  assert.equal(await engine.requestConsent(peer("https://other.example")), "allow");

  assert.deepEqual(asked, [
    "https://peer.example",
    "https://other.example",
  ]);
  assert.equal(engine.consent.get("https://peer.example"), "always");
  assert.equal(engine.consent.get("https://other.example"), "always");
});

test("unknown consent-hook answers fail closed", async () => {
  const { engine } = makeEngine(async () => "maybe");

  assert.equal(await engine.requestConsent(peer()), "decline");
});
