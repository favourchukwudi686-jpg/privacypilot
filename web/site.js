import { boot } from "../runtime/index.js";

const status = document.getElementById("agent-status");
document.title = "Evolve — Autonomous AI workspace";

function installOperatorExperience(engine) {
  const root = document.querySelector("#app");
  if (!root) return;
  const style = document.createElement("style");
  style.textContent = `
    .evolve-command{border:1px solid #29465a;border-radius:16px;padding:16px 18px;margin:0 0 14px;background:linear-gradient(130deg,#102b35,#132238 65%,#18253b);color:#f3f8fb}
    .evolve-command .eyebrow{font-size:11px;letter-spacing:1.5px;font-weight:800;color:#8ce0c2;text-transform:uppercase}
    .evolve-command h2{font-size:clamp(20px,3vw,28px);line-height:1.15;margin:7px 0}
    .evolve-command p{font-size:13px;color:#b5c7d2;margin:0;max-width:720px}
    .evolve-capabilities{display:flex;gap:7px;flex-wrap:wrap;margin-top:13px}
    .evolve-capabilities span{border:1px solid #365466;border-radius:20px;padding:4px 9px;font-size:11px;color:#d4e9e7}
    .ns-inputbar .ns-input{min-height:46px;padding:12px 14px;font-size:15px}
    .ns-inputbar .ns-send{min-width:110px;background:#8ce0c2;color:#08221c}
    .ns-msg.bot{white-space:pre-wrap}
  `;
  document.head.append(style);
  const banner=document.createElement("section");
  banner.className="evolve-command";
  banner.innerHTML='<div class="eyebrow">EVOLVE · AUTONOMOUS EXECUTION</div><h2>Give Evolve an outcome. Let it do the work.</h2><p>Evolve coordinates specialist agents, calls connected website tools, inspects real records and produces evidence-backed results. It asks before actions marked irreversible.</p><div class="evolve-capabilities"><span>Plan &amp; delegate</span><span>Use connected tools</span><span>Live execution trace</span><span>Approval checkpoints</span><span>Verified receipts</span></div>';
  root.prepend(banner);
  const input=root.querySelector("#ns-input");
  const send=root.querySelector("#ns-send");
  if(input) input.placeholder="Describe the outcome you want Evolve to achieve…";
  if(send) send.textContent="Run mission";
  const dev=root.querySelector("#ns-devtoggle");
  if(dev){dev.textContent="◉ Live execution";dev.title="Show the live agent graph and execution log";dev.click();}
  const first=root.querySelector("#ns-msgs .ns-msg.bot");
  if(first) first.textContent="Evolve is ready. Give me an outcome, not a conversation topic. I’ll select specialist agents and connected tools, execute permitted steps, and show the evidence. I will ask before irreversible actions.";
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
