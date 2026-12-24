/* One menu for every private studio tool (Dec 2026). Injected by build.py after cloud.js. */
(() => {
  const GROUPS = [
    ["", [["projects-tracker.html", "Projects"]]],
    ["Money", [["quote-builder.html", "Quotes"], ["build-costs.html", "Build costs"], ["appointment-builder.html", "Appointments"], ["invoice-builder.html", "Invoices"], ["expenses-log.html", "Expenses"]]],
    ["On site", [["site-visit.html", "Site visits"], ["planning-checklist.html", "Planning"], ["handover-pack.html", "Handover"]]],
    ["People", [["contacts-book.html", "Contacts"], ["mailing-list.html", "Mailing list"]]]
  ];
  const here = location.pathname.split("/").pop() || "projects-tracker.html";
  const esc = s => String(s ?? "").replace(/[&<>"]/g, c => ({"&":"&amp;","<":"&lt;",">":"&gt;",'"':"&quot;"}[c]));
  /* The job you came from: set by the project page, or by a #job= link */
  const hj = (location.hash.match(/[#&]job=([^&]+)/) || [])[1];
  if (hj) sessionStorage.setItem("sd-job", decodeURIComponent(hj));
  const jobId = sessionStorage.getItem("sd-job");
  let job = null;
  try { job = jobId && (JSON.parse(localStorage.getItem("sdt-projects")) || []).find(p => p.id === jobId); } catch(e) {}
  const css = `#sdNav{background:#2B2A27;color:#F2EEE6;font:14px Karla,system-ui,sans-serif;position:relative;z-index:8}
#sdNav .in{display:flex;align-items:center;gap:4px 14px;padding:0 14px;overflow-x:auto;scrollbar-width:none;white-space:nowrap;min-height:44px}
#sdNav .in::-webkit-scrollbar{display:none}
#sdNav .home{font-family:Fraunces,serif;font-size:17px;color:#F2EEE6;text-decoration:none;margin-right:6px;flex:none}
#sdNav .g{display:flex;align-items:center;gap:2px;flex:none}
#sdNav .g i{font-style:normal;font-size:10.5px;letter-spacing:.14em;text-transform:uppercase;color:#B9B4AA;margin-right:4px}
#sdNav a.t{color:#F2EEE6;text-decoration:none;padding:6px 9px;border-radius:99px;flex:none}
#sdNav a.t:hover{background:rgba(242,238,230,.12)}
#sdNav a.t[aria-current]{background:#F2EEE6;color:#2B2A27;font-weight:700}
#sdNav .sep{width:1px;height:18px;background:rgba(242,238,230,.25);flex:none}
#sdJob{display:flex;align-items:center;gap:10px;flex-wrap:wrap;background:#4F6B6E;color:#F2EEE6;font:13.5px Karla,system-ui,sans-serif;padding:7px 14px}
#sdJob a{color:#F2EEE6;font-weight:700}
#sdJob button{margin-left:auto;background:none;border:0;color:#F2EEE6;font:inherit;cursor:pointer;opacity:.8;padding:2px 6px}
@media print{#sdNav,#sdJob{display:none!important}}`;
  function draw(){
    if (document.getElementById("sdNav")) return;
    const st = document.createElement("style"); st.textContent = css; document.head.appendChild(st);
    const nav = document.createElement("nav"); nav.id = "sdNav"; nav.setAttribute("aria-label", "Studio tools");
    nav.innerHTML = `<div class="in"><a class="home" href="projects-tracker.html">Dúchas</a>` + GROUPS.map(([g, links], i) =>
      (i ? `<span class="sep"></span>` : "") + `<span class="g">${g ? `<i>${g}</i>` : ""}${links.map(([h, t]) => `<a class="t" href="${h}"${h === here ? ' aria-current="page"' : ""}>${t}</a>`).join("")}</span>`).join("") + `</div>`;
    document.body.insertBefore(nav, document.body.firstChild);
    /* "Back to this job" bar on every tool except the project page itself */
    if (job && here !== "projects-tracker.html") {
      const bar = document.createElement("div"); bar.id = "sdJob";
      bar.innerHTML = `<span>Working on <b>${esc(job.client || "a job")}</b>${job.project ? " · " + esc(job.project) : ""}</span><a href="projects-tracker.html#job=${encodeURIComponent(job.id)}">← Back to this job</a><button type="button" aria-label="Hide">✕</button>`;
      bar.querySelector("button").onclick = () => { sessionStorage.removeItem("sd-job"); bar.remove(); };
      nav.after(bar);
    }
    const cur = nav.querySelector("[aria-current]"); if (cur && cur.scrollIntoView) cur.scrollIntoView({inline: "center", block: "nearest"});
  }
  if (document.body) draw(); else document.addEventListener("DOMContentLoaded", draw);
  /* Lets a tool read which job a #job= link asked for */
  window.sdJobFromLink = () => hj ? decodeURIComponent(hj) : null;
})();
