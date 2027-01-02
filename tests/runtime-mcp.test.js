import test from "node:test";
import assert from "node:assert/strict";
import { McpClient } from "../runtime/mcp.js";

test("MCP requests omit browser cookies and refuse redirects", async () => {
  const originalFetch = globalThis.fetch;
  let seen;
  globalThis.fetch = async (url, options) => {
    seen = { url, options };
    return {
      ok: true,
      headers: { get: () => null },
      text: async () => "",
    };
  };
  try {
    const client = new McpClient({ url: "https://peer.example/mcp" });
    await client._rpc("notifications/initialized", {}, { notification: true });
    assert.equal(seen.url, "https://peer.example/mcp");
    assert.equal(seen.options.credentials, "omit");
    assert.equal(seen.options.redirect, "error");
  } finally {
    globalThis.fetch = originalFetch;
  }
});
