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
  /* ---------- where a job is (Dec 2026) ----------
     A project keeps addr, pcode, geo and region. site is still the full one-line address, because every other tool reads it.
     Older projects only have site: split() reads the postcode out of it, and region() works out NI or ROI, until they are next saved. */
  const EIR = /\b([AC-FHKNPRTV-Y]\d[0-9W])\s*([0-9AC-FHKNPRTV-Y]{4})\b/i, UKPC = /\b([A-Z]{1,2}\d[A-Z\d]?)\s*(\d[A-Z]{2})\b/i;
  const ROI_W = /\b(republic of ireland|donegal|sligo|leitrim|cavan|monaghan|louth|mayo|roscommon|galway|longford|westmeath|meath|dublin|kildare|wicklow|laois|offaly|carlow|kilkenny|wexford|waterford|tipperary|limerick|clare|kerry|cork|letterkenny|buncrana|inishowen|carndonagh|moville|lifford|ballybofey|bundoran|ballyshannon|dundalk)\b/i;
  const NI_W = /\b(northern ireland|derry|londonderry|antrim|tyrone|fermanagh|armagh|co(?:unty|\.)? down|belfast|strabane|limavady|coleraine|dungiven|eglinton|claudy|portstewart|portrush|ballykelly|omagh|enniskillen|cookstown|dungannon|magherafelt|ballymena|newry|lisburn|bangor)\b/i;
  const place = window.sdPlace = {
    postcode(t){ let m = String(t||"").match(EIR) || String(t||"").match(UKPC); return m ? (m[1]+" "+m[2]).toUpperCase() : ""; },
    split(site){
      const s = String(site||"").trim(), m = s.match(EIR) || s.match(UKPC); if (!m) return {addr:s, pcode:""};
      return {addr: s.replace(m[0], "").replace(/\s*,(\s*,)+/g, ",").replace(/^[\s,]+|[\s,]+$/g, "").replace(/\s{2,}/g, " "), pcode: place.postcode(m[0])};
    },
    join: (addr, pcode) => [String(addr||"").trim().replace(/,$/, ""), String(pcode||"").trim()].filter(Boolean).join(", "),
    /* The separate parts, unless another tool has changed the one-line address since they were saved */
    parts: p => p.addr !== undefined && place.join(p.addr, p.pcode) === (p.site||"") ? {addr:p.addr||"", pcode:p.pcode||""} : place.split(p.site),
    /* "ni", "roi" or "" when the address doesn't say. Road names are ignored, so Dublin Road in Omagh isn't in Dublin. */
    guess(site){
      const s = String(site||"");
      if (EIR.test(s)) return "roi";
      const uk = s.match(UKPC); if (uk) return /^BT/i.test(uk[1]) ? "ni" : "";
      const t = s.replace(/\b[\w'’]+\s+(road|rd|street|st|park|avenue|ave|drive|lane|terrace|close|crescent|court|place|way|gardens|heights)\b/gi, " "), r = ROI_W.test(t), n = NI_W.test(t);
      return r === n ? "" : r ? "roi" : "ni";
    },
    region: p => p ? p.region || place.guess(p.site) : "",
    tag: r => r === "ni" ? "NI" : r === "roi" ? "ROI" : "",
    name: r => r === "ni" ? "Northern Ireland" : r === "roi" ? "Republic of Ireland" : ""
  };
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
      bar.innerHTML = `<span>Working on <b>${esc(job.client || "a job")}</b>${job.project ? " · " + esc(job.project) : ""}${place.region(job) ? " · <b>" + place.tag(place.region(job)) + "</b>" : ""}</span><a href="projects-tracker.html#job=${encodeURIComponent(job.id)}">← Back to this job</a><button type="button" aria-label="Hide">✕</button>`;
      bar.querySelector("button").onclick = () => { sessionStorage.removeItem("sd-job"); bar.remove(); };
      nav.after(bar);
    }
    const cur = nav.querySelector("[aria-current]"); if (cur && cur.scrollIntoView) cur.scrollIntoView({inline: "center", block: "nearest"});
  }
  if (document.body) draw(); else document.addEventListener("DOMContentLoaded", draw);
  /* Lets a tool read which job a #job= link asked for */
  window.sdJobFromLink = () => hj ? decodeURIComponent(hj) : null;
})();
