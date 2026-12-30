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
  /* ---------- pounds and euro (Dec 2026) ----------
     NI jobs are priced in £ and ROI jobs in €. Every set price is kept in £ and turned into € at your own rate (sdm-fx).
     A quote keeps its currency (cur) and rate (fx), and its letter and invoices follow it. Records from before this have no cur: they are £. */
  const saved = k => { try { return JSON.parse(localStorage.getItem(k)); } catch(e) { return null; } };
  const cents = n => Math.round((+n||0)*100)/100;
  const cash = window.sdMoney = {
    rate: () => { const r = +saved("sdm-fx"); return r > 0.5 && r < 3 ? r : 1.2; },
    sym: c => c === "EUR" ? "€" : "£",
    /* A set £ price in €, rounded up: to the next €5, or the next €1 for small ones such as the hourly rate */
    price: (n, fx) => { const v = cents(n*fx); return v >= 50 ? Math.ceil(v/5)*5 : Math.ceil(v); },
    cents,
    fmt: (n, c, dp) => { n = cents(n); return (n < 0 ? "−" : "") + cash.sym(c) + Math.abs(n).toLocaleString("en-GB", {minimumFractionDigits: dp ?? (n % 1 ? 2 : 0), maximumFractionDigits: 2}); },
    ofQuote: q => ({cur: (q.sum && q.sum.cur) || (q.state && q.state.cur) || "GBP", fx: (q.sum && q.sum.fx) || (q.state && q.state.fx) || cash.rate()}),
    /* The currency of a job's fee: its quote's, or the one saved with a fee typed by hand */
    of: p => { const q = p && p.qref && (saved("sdq-all") || {})[p.qref]; return q ? cash.ofQuote(q) : {cur: (p && p.cur) || "GBP", fx: (p && p.fx) || cash.rate()}; },
    swap: (n, from, to, fx) => from === to ? +n || 0 : to === "EUR" ? n*fx : n/fx,
    /* Totals never add £ to €: "£1,200 + €840" */
    total(list, blank){ const t = {GBP: 0, EUR: 0}; list.forEach(([n, c]) => t[c === "EUR" ? "EUR" : "GBP"] += +n || 0);
      return ["GBP", "EUR"].filter(c => cents(t[c])).map(c => cash.fmt(t[c], c)).join(" + ") || cash.fmt(0, blank); }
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
#sdNav .cap,#sdBar,#sdVeil,#sdSheet{display:none}
@media screen{body{padding-left:env(safe-area-inset-left);padding-right:env(safe-area-inset-right)}}
/* Phones: a solid top strip and a bar along the bottom.
   The strip has to stay full width, sticky and one flat colour: that is what stops iOS 26 and later blurring the top of a home-screen app. */
@media screen and (max-width:860px){
:root{--sdbar:calc(64px + env(safe-area-inset-bottom))}
html{scroll-padding-top:calc(60px + env(safe-area-inset-top));scroll-padding-bottom:calc(var(--sdbar) + 60px)}
body::after{content:"";display:block;height:var(--sdbar)}
#sdNav{position:sticky;top:0;padding-top:env(safe-area-inset-top)}
#sdNav .in{display:none}
#sdNav .cap{display:flex;align-items:center;justify-content:space-between;gap:16px;min-height:50px;padding:0 16px}
#sdNav .cap .home{font-size:20px;margin:0;padding:10px 0}
#sdNav #sdPill{position:static;background:none;border:0;box-shadow:none;padding:0;color:#D8D2C6;font-size:13.5px;text-align:right}
#sdNav #sdPill.bad{color:#FFC9B8;font-weight:700}
#sdNav #sdPill button{display:none}
#sdBar{display:grid;grid-template-columns:repeat(4,1fr);position:fixed;left:0;right:0;bottom:0;z-index:8;box-sizing:border-box;height:var(--sdbar);padding:5px 6px env(safe-area-inset-bottom);background:#2B2A27}
#sdBar>*{box-sizing:border-box;height:54px;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:3px;border:0;border-radius:12px;background:none;color:#F2EEE6;font:600 13px Karla,system-ui,sans-serif;text-decoration:none;padding:0;cursor:pointer;-webkit-tap-highlight-color:transparent}
#sdBar>.on{background:#F2EEE6;color:#2B2A27;font-weight:700}
#sdBar svg{width:23px;height:23px;fill:none;stroke:currentColor;stroke-width:1.7;stroke-linecap:round;stroke-linejoin:round}
#sdBar :focus-visible,#sdSheet :focus-visible{outline:3px solid #9DB8BA;outline-offset:-3px}
.sd-sheet #sdVeil{display:block;position:fixed;inset:0;z-index:7;background:rgba(43,42,39,.5)}
.sd-sheet #sdSheet{display:block;position:fixed;left:0;right:0;bottom:var(--sdbar);z-index:8;box-sizing:border-box;max-height:calc(100dvh - var(--sdbar) - 70px);overflow-y:auto;overscroll-behavior:contain;background:#F2EEE6;color:#2B2A27;border-radius:18px 18px 0 0;padding:14px 16px;font:17px Karla,system-ui,sans-serif}
#sdSheet h2{font:700 14px Karla,system-ui,sans-serif;color:#6B4F2C;margin:0 2px 8px}
#sdSheet a{display:flex;align-items:center;min-height:50px;margin-bottom:8px;padding:0 14px;border:1px solid #D2CBBD;border-radius:10px;background:#fff;color:#2B2A27;font-weight:600;text-decoration:none}
#sdSheet a[aria-current]{background:#4F6B6E;border-color:#4F6B6E;color:#F2EEE6}
#sdSheet .ft{display:flex;justify-content:space-between;align-items:center;gap:12px;font-size:14.5px;color:#4A4740;padding:0 2px}
#sdSheet .ft button{border:0;background:none;font:inherit;color:#3F585B;text-decoration:underline;min-height:44px;padding:0 4px;cursor:pointer;flex:none}
/* The pages' own buttons and messages sit above the bar */
.top{position:static!important}
body>.bar{bottom:var(--sdbar)!important;padding-bottom:9px!important}
body>.bar a:is([href="projects-tracker.html"],[href="site-visit.html"],[href="handover-pack.html"]){display:none}
.selbar,.actions{bottom:var(--sdbar)!important}
.toast{bottom:calc(var(--sdbar) + 14px)!important}
}
@media print{#sdNav,#sdJob,#sdBar,#sdVeil,#sdSheet{display:none!important}}`;
  const ICON = {
    "": '<path d="M4 5h16v14H4zM4 10h16M10 10v9"/>',
    "Money": '<path d="M17 7.5A4 4 0 0 0 9.5 9.5c0 3 1.5 4 .5 8.5H7h10M7 13h7"/>',
    "On site": '<path d="M12 21s7-6.2 7-11.5a7 7 0 0 0-14 0C5 14.8 12 21 12 21z"/><circle cx="12" cy="9.5" r="2.5"/>',
    "People": '<circle cx="9" cy="8" r="3.5"/><path d="M2.5 20c0-3.8 2.9-6 6.5-6s6.5 2.2 6.5 6M16 5a3.5 3.5 0 0 1 0 6.5M18 14.5c2.2.8 3.5 2.7 3.5 5.5"/>'
  };
  const phone = matchMedia("(max-width:860px)");
  /* The cloud message (cloud.js) shows in the top strip on phones, and bottom left everywhere else */
  const placePill = window.sdPlacePill = () => {
    const p = document.getElementById("sdPill"), cap = document.querySelector("#sdNav .cap"); if (!p || !cap) return;
    const to = phone.matches ? cap : document.body; if (p.parentNode !== to) to.appendChild(p);
  };
  function phoneBar(){
    const bar = document.createElement("nav"), veil = document.createElement("div"), sheet = document.createElement("div");
    bar.id = "sdBar"; veil.id = "sdVeil"; sheet.id = "sdSheet"; bar.setAttribute("aria-label", "Studio tools, phone menu");
    const mine = GROUPS.findIndex(([, links]) => links.some(([h]) => h === here));
    bar.innerHTML = GROUPS.map(([g, links], i) => { const inner = `<svg viewBox="0 0 24 24" aria-hidden="true">${ICON[g]}</svg>${g || links[0][1]}`;
      return g ? `<button type="button" data-g="${i}" aria-expanded="false" aria-controls="sdSheet">${inner}</button>` : `<a href="${links[0][0]}" data-g="${i}"${mine === i ? ' aria-current="page"' : ""}>${inner}</a>`; }).join("");
    document.body.append(veil, sheet, bar);
    let open = -1;
    const show = i => {
      open = i; document.documentElement.classList.toggle("sd-sheet", i >= 0);
      [...bar.children].forEach((b, n) => { b.classList.toggle("on", n === (i >= 0 ? i : mine)); if (b.tagName === "BUTTON") b.setAttribute("aria-expanded", n === i); });
      if (i < 0) { sheet.innerHTML = ""; return; }
      const p = document.getElementById("sdPill"), out = p && p.querySelector("button");
      sheet.innerHTML = `<h2>${GROUPS[i][0]}</h2>` + GROUPS[i][1].map(([h, t]) => `<a href="${h}"${h === here ? ' aria-current="page"' : ""}>${t}</a>`).join("") +
        (out ? `<div class="ft"><span>${esc(p.querySelector("span").textContent)}</span><button type="button">Sign out</button></div>` : "");
      if (out) sheet.querySelector("button").onclick = () => { show(-1); const b = document.querySelector("#sdPill button"); if (b) b.click(); };
      sheet.scrollTop = 0;
    };
    bar.addEventListener("click", e => { const b = e.target.closest("button"); if (b) show(open === +b.dataset.g ? -1 : +b.dataset.g); });
    veil.onclick = () => show(-1);
    document.addEventListener("keydown", e => { if (e.key === "Escape" && open >= 0) { const b = bar.children[open]; show(-1); b.focus(); } });
    /* Coming back with the phone's back swipe can show the page exactly as it was left, list open */
    window.addEventListener("pageshow", () => show(-1));
    phone.addEventListener("change", () => { show(-1); placePill(); });
    show(-1); placePill();
  }
  function draw(){
    if (document.getElementById("sdNav")) return;
    const st = document.createElement("style"); st.textContent = css; document.head.appendChild(st);
    const nav = document.createElement("nav"); nav.id = "sdNav"; nav.setAttribute("aria-label", "Studio tools");
    nav.innerHTML = `<div class="in"><a class="home" href="projects-tracker.html">Dúchas</a>` + GROUPS.map(([g, links], i) =>
      (i ? `<span class="sep"></span>` : "") + `<span class="g">${g ? `<i>${g}</i>` : ""}${links.map(([h, t]) => `<a class="t" href="${h}"${h === here ? ' aria-current="page"' : ""}>${t}</a>`).join("")}</span>`).join("") + `</div><div class="cap"><a class="home" href="projects-tracker.html">Dúchas</a></div>`;
    document.body.insertBefore(nav, document.body.firstChild);
    /* "Back to this job" bar on every tool except the project page itself */
    if (job && here !== "projects-tracker.html") {
      const bar = document.createElement("div"); bar.id = "sdJob";
      bar.innerHTML = `<span>Working on <b>${esc(job.client || "a job")}</b>${job.project ? " · " + esc(job.project) : ""}${place.region(job) ? " · <b>" + place.tag(place.region(job)) + "</b>" : ""}</span><a href="projects-tracker.html#job=${encodeURIComponent(job.id)}">← Back to this job</a><button type="button" aria-label="Hide">✕</button>`;
      bar.querySelector("button").onclick = () => { sessionStorage.removeItem("sd-job"); bar.remove(); };
      nav.after(bar);
    }
    const cur = nav.querySelector("[aria-current]"); if (cur && cur.scrollIntoView) cur.scrollIntoView({inline: "center", block: "nearest"});
    phoneBar();
  }
  if (document.body) draw(); else document.addEventListener("DOMContentLoaded", draw);
  /* Lets a tool read which job a #job= link asked for */
  window.sdJobFromLink = () => hj ? decodeURIComponent(hj) : null;
})();
