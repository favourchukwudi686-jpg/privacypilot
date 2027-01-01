import { boot } from "../runtime/index.js";

const status = document.getElementById("agent-status");
try {
  await boot("#app", { originUrl: window.location.origin });
  status.textContent = "Browser agent runtime ready. Configure your model provider and key in AI model settings to start a conversation.";
  status.classList.add("good");
} catch (error) {
  status.textContent = "Agent runtime could not start: " + (error?.message || String(error));
  status.classList.add("bad");
  console.error("PrivacyPilot runtime startup failed", error);
}
