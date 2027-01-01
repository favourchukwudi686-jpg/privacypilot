function passportHeaders() {
  const token = sessionStorage.getItem("pp_token");
  if (!token) throw new Error("Create a privacy passport in the PrivacyPilot panel first.");
  const headers = { "Content-Type": "application/json", "X-Passport-Token": token };
  const apiKey = document.getElementById("apiKey")?.value;
  if (apiKey) headers["X-API-Key"] = apiKey;
  return { passportId: sessionStorage.getItem("pp_id"), headers };
}
async function request(path, options = {}) {
  const { headers, ...rest } = options;
  const response = await fetch(path, { ...rest, headers: { ...passportHeaders().headers, ...(headers || {}) } });
  const body = await response.json().catch(() => ({}));
  if (!response.ok) throw new Error(body.detail || `PrivacyPilot API returned HTTP ${response.status}`);
  return body;
}
export async function registerActions(actions) {
  actions.register({
    name: "get_privacy_summary",
    description: "Read the current passport's recent audit history and privacy events. Never returns the passport credential.",
    effect: "read",
    inputSchema: { type: "object", properties: {}, required: [], additionalProperties: false },
    outputSchema: { type: "object", properties: { passport_id: { type: "string" }, events: { type: "array", items: { type: "object", properties: {}, required: [] } } }, required: ["passport_id", "events"] },
    execute: async () => {
      const { passportId } = passportHeaders();
      if (!passportId) throw new Error("No passport is active.");
      const history = await request("/api/passports/" + encodeURIComponent(passportId) + "/history");
      return { passport_id: passportId, events: history.events };
    }
  });
  actions.register({
    name: "inspect_privacy_request",
    description: "Inspect a proposed data request against the active passport's minimisation policy. This creates an audit event but never transmits data or grants consent.",
    effect: "write",
    inputSchema: {
      type: "object",
      properties: {
        destination: { type: "string", minLength: 1, maxLength: 512 },
        purpose: { type: "string", minLength: 1, maxLength: 512 },
        requested_fields: { type: "array", minItems: 1, maxItems: 30, items: { type: "string", minLength: 1, maxLength: 80 } }
      },
      required: ["destination", "purpose", "requested_fields"],
      additionalProperties: false
    },
    execute: async ({ destination, purpose, requested_fields }) => {
      const { passportId } = passportHeaders();
      if (!passportId) throw new Error("No passport is active.");
      return await request("/api/inspect", { method: "POST", body: JSON.stringify({ passport_id: passportId, destination, purpose, requested_fields }) });
    }
  });
}
