import { boot } from "../runtime/index.js";

const status = document.getElementById("agent-status");
document.title = "Evolve — Autonomous AI workspace";

function installOperatorExperience(engine) {
  const root = document.querySelector("#app");
  if (!root) return;
  const style = document.createElement("style");
  style.textContent = `
    .evolve-command{border:1px solid #000;border-radius:14px;padding:18px;margin:0 0 14px;background:#fff;color:#000;box-shadow:none}
    .evolve-command .eyebrow{font-size:11px;letter-spacing:1.5px;font-weight:800;color:#000;text-transform:uppercase}
    .evolve-command h2{font-size:clamp(20px,3vw,28px);line-height:1.15;margin:7px 0;color:#000}
    .evolve-command p{font-size:13px;color:#000;margin:0;max-width:720px}
    .evolve-capabilities{display:flex;gap:7px;flex-wrap:wrap;margin-top:13px}
    .evolve-capabilities span{border:1px solid #000;border-radius:20px;padding:4px 9px;font-size:11px;color:#000;background:#fff}
    .ns-inputbar .ns-input{min-height:46px;padding:12px 14px;font-size:15px;background:#fff!important;color:#000!important;border:1px solid #000!important}
    .ns-inputbar .ns-send{min-width:110px;background:#000!important;color:#fff!important;border:1px solid #000!important}
    #app{--ns-primary:#000;--ns-accent:#000;--ns-bg:#fff;--ns-panelbg:#fff;--ns-msgbg:#fff;--ns-fg:#000;--ns-muted:#000;--ns-border:#000;--ns-user-bg:#000;--ns-user-fg:#fff}
    #app,#app .ns-composed-app,#app [class*="ns-"]{color:#000!important;border-color:#000!important;box-shadow:none!important}
    #app .ns-composed-app,#app .ns-header,#app .ns-agents,#app .ns-chat,#app .ns-graph,#app .ns-log,#app .ns-settings,#app .ns-inputbar,#app .ns-widget,#app .ns-modal-card,#app .ns-consent,#app .ns-linker,#app .ns-action-status{background:#fff!important;color:#000!important;border-color:#000!important;box-shadow:none!important}
    #app [class*="ns-"]{background-color:#fff!important;color:#000!important}
    #app .ns-msg.user,#app .ns-inputbar .ns-send,#app .ns-settings-body button:not(.ghost),#app .ns-w-btn:not(.ghost),#app .ns-consent-actions button:not(.ghost),#app .ns-anode.active,#app .ns-node.active,#app .ns-tbox.active,#app .ns-devtoggle.on{background:#000!important;color:#fff!important;border-color:#000!important}
    #app [class*="ns-"] button.ghost,#app .ns-devtoggle{background:#fff!important;color:#000!important;border:1px solid #000!important}
    #app .ns-msg.bot,#app .ns-w-choice,#app .ns-row,#app .ns-row pre,#app .ns-tbox,#app .ns-anode,#app .ns-pill,#app .ns-llmbadge,#app .ns-settings-body input,#app .ns-settings-body select,#app .ns-w-row input,#app .ns-w-row textarea,#app .ns-w-row select{background:#fff!important;color:#000!important;border-color:#000!important}
    #app .ns-row,#app .ns-row.k-run,#app .ns-row.k-agent,#app .ns-row.k-model_call,#app .ns-row.k-tool_call,#app .ns-row.k-rest_call,#app .ns-row.k-remote_fetch,#app .ns-row.k-remote_call,#app .ns-row.k-mcp_call,#app .ns-row.k-error{border-left-color:#000!important}
    #app .ns-llmbadge.mock,#app .ns-llmbadge.real,#app .ns-llmbadge.pending,#app .ns-llmbadge.error{background:#fff!important;color:#000!important;border:1px solid #000!important}
    #app button:disabled{opacity:1!important;background:#fff!important;color:#000!important;border:1px solid #000!important}
    .ns-msg.bot{white-space:pre-wrap}
  `;
  document.head.append(style);
  const banner=document.createElement("section");
  banner.className="evolve-command";
  banner.innerHTML='<div class="eyebrow">EVOLVE · AUTONOMOUS EXECUTION</div><h2>Give Evolve an outcome. Let it do the work.</h2><p>Evolve plans privacy missions, delegates specialist agents, calls approved website tools and shows execution evidence. You remain in control of consent and irreversible decisions.</p><div class="evolve-capabilities"><span>Plan &amp; delegate</span><span>Use connected tools</span><span>Live execution trace</span><span>Approval checkpoints</span><span>Verified receipts</span></div>';
  root.prepend(banner);
  const input=root.querySelector("#ns-input");
  const send=root.querySelector("#ns-send");
  if(input) input.placeholder="Describe the outcome you want Evolve to achieve…";
  if(send) send.textContent="Run mission";
  const dev=root.querySelector("#ns-devtoggle");
  if(dev){dev.textContent="◉ Live execution";dev.title="Show the live agent graph and execution log";dev.click();}
  const first=root.querySelector("#ns-msgs .ns-msg.bot");
  if(first) first.textContent="Evolve is ready for a mission. Describe the outcome; I will plan the work, delegate specialist agents, use available tools and report only actions confirmed by evidence.";
  const title=root.querySelector(".ns-title");
  if(title) title.textContent="Evolve";
  const breadcrumb=root.querySelector("#ns-breadcrumb");
  if(breadcrumb) breadcrumb.textContent="AUTONOMOUS WORKSPACE";
  const capability=document.createElement("div");
  capability.className="evolve-capabilities";
  capability.setAttribute("aria-live","polite");
  capability.textContent=engine.actions.catalog({base:engine.top.base,network:engine.top.network.name}).length+" connected website tools available";
  banner.append(capability);
}
try {
  const runtime = await boot("#app", { originUrl: window.location.origin });
  installOperatorExperience(runtime.engine);
  status.textContent = "Evolve execution runtime ready.";
  status.classList.add("good");
} catch (error) {
  status.textContent = "Evolve runtime could not start: " + (error?.message || String(error));
  status.classList.add("bad");
  console.error("Evolve runtime startup failed", error);
}
