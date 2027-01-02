import test from "node:test";
import assert from "node:assert/strict";
import { fetchManifest, fetchText } from "../runtime/remote.js";

test("peer manifest fetch omits cookies and refuses redirects", async () => {
  const originalFetch = globalThis.fetch;
  let seen;
  globalThis.fetch = async (url, options) => {
    seen = { url, options };
    return {
      ok: true,
      json: async () => ({ networks: [] }),
    };
  };
  try {
    const result = await fetchManifest("https://peer.example/");
    assert.equal(result.base, "https://peer.example");
    assert.equal(seen.url, "https://peer.example/agent-manifest.json");
    assert.equal(seen.options.credentials, "omit");
    assert.equal(seen.options.redirect, "error");
    assert.equal(seen.options.cache, "no-store");
  } finally {
    globalThis.fetch = originalFetch;
  }
});

test("peer artifact fetch omits cookies and refuses redirects", async () => {
  const originalFetch = globalThis.fetch;
  let seen;
  globalThis.fetch = async (url, options) => {
    seen = { url, options };
    return {
      ok: true,
      text: async () => "agent: test",
    };
  };
  try {
    const result = await fetchText("https://peer.example/network.hocon");
    assert.equal(result, "agent: test");
    assert.equal(seen.options.credentials, "omit");
    assert.equal(seen.options.redirect, "error");
  } finally {
    globalThis.fetch = originalFetch;
  }
});
