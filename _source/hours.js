/* ---------- hours and profit (Dec 2026) ----------
   Each entry in sdt-hours is {id, pid, date, mins, kind, note, updated}. Removed entries stay as {id, deleted, updated}
   so another device can't bring them back. Entries are read fresh each time, because cloud.js may merge in new ones. */
const KINDS = ["Enquiry and quote","Site visit and survey","Concept design","Drawings","Visuals","Planning application","Client changes","Meetings and emails","Travel","Other"];
const KIND_AT = {Enquiry:"Enquiry and quote", Quoted:"Enquiry and quote", Appointed:"Meetings and emails", Survey:"Site visit and survey", Concept:"Concept design", Drawings:"Drawings", Submitted:"Planning application", Decision:"Planning application", Complete:"Drawings"};
const HR_DRAFT = "sd-hr-draft";
let hrId = null, costRows = [];
const hrRows = () => getJSON("sdt-hours", []).filter(h=>h && !h.deleted && h.mins>0);
const hrOf = p => hrRows().filter(h=>h.pid===p.id).sort((a,b)=>a.date===b.date ? (a.updated<b.updated?1:-1) : a.date<b.date?1:-1);
const hrRate = () => { const r = +getJSON("sdt-rate", 40); return r>0 ? r : 40; };
const localDay = (d = new Date()) => `${d.getFullYear()}-${String(d.getMonth()+1).padStart(2,"0")}-${String(d.getDate()).padStart(2,"0")}`;
const hm = mins => { const m = Math.round(Math.abs(mins)), h = Math.floor(m/60), r = m%60; return h ? h+"h"+(r?` ${r}m`:"") : r+"m"; };
const gbp0 = n => (n<0?"−":"") + "£" + Math.round(Math.abs(n)).toLocaleString("en-GB");
/* "1.5", "1:30", "1h 30m", "90m" all work */
function readMins(s){
  s = String(s||"").trim().toLowerCase().replace(",", "."); let m;
  if ((m = s.match(/^(\d+):([0-5]?\d)$/))) return +m[1]*60 + +m[2];
  if ((m = s.match(/^(\d+(?:\.\d+)?)\s*m(?:in(?:ute)?s?)?$/))) return Math.round(+m[1]);
  if ((m = s.match(/^(\d*\.?\d+)\s*(?:h(?:(?:ou)?rs?)?(?:\s*(\d+)\s*(?:m(?:ins?)?)?)?)?$/))) return Math.round(+m[1]*60) + (+m[2]||0);
  return 0;
}

/* Costs come from the expenses log: what is on this device, plus the cloud copy */
const costOf = p => costRows.filter(x=>x.pid ? x.pid===p.id : x.proj && x.proj===`${p.client} – ${p.project}`)
  .reduce((a,x)=>a + (x.type==="trip" ? (+x.miles||0)*0.45 : x.type==="exp" ? +x.amt||0 : 0), 0);
async function loadCosts(client){
  const all = new Map(costRows.map(x=>[x.id,x])), add = x => { const had = all.get(x.id); if (!had || (x.updated||"")>=(had.updated||"")) all.set(x.id, x); };
  try {
    const db = await new Promise((res,rej)=>{ const r=indexedDB.open("sd-expenses",1); r.onupgradeneeded=()=>r.result.createObjectStore("items",{keyPath:"id"}); r.onsuccess=()=>res(r.result); r.onerror=()=>rej(r.error); });
    (await new Promise((res,rej)=>{ const q=db.transaction("items").objectStore("items").getAll(); q.onsuccess=()=>res(q.result); q.onerror=()=>rej(q.error); })).forEach(({photo, ...x})=>add(x));
    db.close();
  } catch(e) {}
  if (client) { const {data} = await client.from("studio_data").select("key,data").like("key","sde:%"); (data||[]).forEach(r=>add({...r.data, id:r.key.slice(4)})); }
  costRows = [...all.values()].filter(x=>!x.deleted);
  render();
}

/* What a job brings in, what it cost, and how the time compares with the target rate */
function profit(p){
  const won = !["Enquiry","Quoted","Lost"].includes(p.stage), q = qOf(p), hrs = hrOf(p), mins = hrs.reduce((a,h)=>a+h.mins,0), costs = costOf(p);
  const consult = p.consultPaid ? +p.consultPaid.amount||0 : 0;   // on top of the fee only when the quote already takes it off
  const credited = q && q.state && q.state.consultCredit ? consult||95 : 0;
  /* Hours, costs and your target rate are in £, so a euro fee is counted in £ at its quote's rate */
  const {cur, fx} = sdMoney.of(p), eur = cur==="EUR" && fx;
  const fee = p.stage==="Lost" || p.stage==="Enquiry" ? consult : sdMoney.swap(money(p).fee, cur, "GBP", fx) + credited;
  const net = fee - costs, rate = hrRate();
  return {won, eur, hrs, mins, costs, fee, net, perHour: mins ? net/(mins/60) : 0, budget: Math.max(0, net/rate*60), done: p.stage==="Complete", need: mins/60*rate + costs};
}
/* The services on the quote, so similar jobs are compared with each other */
function jobType(p){
  const q = qOf(p), own = ((q && q.state && q.state.adhoc)||[]).map(a=>a.desc);
  const names = ((q && q.sum && q.sum.lines)||[]).map(l=>l.name).filter(n=>!own.includes(n) && !/^(Additional design time|Ordnance Survey|Tailte Éireann|Travel beyond)/.test(n));
  return names.sort().join(" + ") || p.project || "Other";
}

function hrBox(p){
  const x = profit(p), left = x.budget - x.mins, pct = x.budget ? Math.min(100, x.mins/x.budget*100) : 100, rate = gbp(hrRate());
  let say = "";
  if (p.stage==="Lost") say = x.mins ? `Time spent on a job that didn't go ahead.` : "";
  else if (!x.fee) say = "Add a fee to see how many hours it covers.";
  else if (x.done) say = x.mins ? `Earned <b>${gbp0(x.perHour)} an hour</b>. ${x.perHour>=hrRate() ? `That meets your ${rate} target.` : `Your target is ${rate}, so a job like this needs about <b>${gbp0(Math.ceil(x.need/5)*5)}</b>.`}` : "No hours logged, so this job isn't in your averages.";
  else say = left>=0 ? `<b>${hm(left)} left</b> of ${hm(x.budget)} at ${rate} an hour.` : `<b style="color:#a4462f">${hm(left)} over</b> the ${hm(x.budget)} this fee covers. Earning ${gbp0(x.perHour)} an hour so far.`;
  const row = h => `<button type="button" class="hre" data-hred="${h.id}"><span>${fmtShort(h.date)} · ${esc(h.kind)}${h.note?`<small>${esc(h.note)}</small>`:""}</span><b>${hm(h.mins)}</b></button>`;
  return `<div class="jbox" id="hrbox"><h3>Hours</h3><div class="hrt"><b>${x.mins?hm(x.mins):"0h"}</b><button type="button" class="btn small" data-hr="1">+ Log hours</button></div>
    ${x.fee&&!x.done&&p.stage!=="Lost"?`<div class="hrbar ${left<0?"over":""}"><i style="width:${pct}%"></i></div>`:""}
    <p class="hrsay">${say}</p>${x.costs?`<p class="inv">After ${gbp(x.costs)} of costs from your expenses log.</p>`:""}${x.eur&&x.fee?`<p class="inv">The euro fee is counted here as ${gbp0(x.fee)}, at £1 = €${x.eur}.</p>`:""}
    ${x.hrs.slice(0,4).map(row).join("")}${x.hrs.length>4?`<details><summary>${x.hrs.length-4} earlier</summary>${x.hrs.slice(4).map(row).join("")}</details>`:""}</div>`;
}

function drawProfit(){
  const rate = hrRate(), rows = shown().map(p=>({p, x:profit(p)})), logged = rows.filter(r=>r.x.mins), done = logged.filter(r=>r.x.done && r.x.fee);
  const sum = (L,f) => L.reduce((a,r)=>a+f(r),0), H = L => sum(L,r=>r.x.mins)/60;
  const cell = (l,v,c) => `<span data-l="${l}" class="${c||""}">${v}</span>`;
  const groups = {}; done.forEach(r=>{ const k=jobType(r.p); (groups[k]=groups[k]||[]).push(r); });
  const types = Object.entries(groups).sort((a,b)=>b[1].length-a[1].length).map(([k,L])=>{ const n=L.length, per=sum(L,r=>r.x.net)/H(L);
    return `<div class="hrow t"><span class="n">${esc(k)}</span>${cell("Jobs",n)}${cell("Average fee",gbp0(sum(L,r=>r.x.fee)/n))}${cell("Average time",hm(H(L)*60/n))}${cell("Earned an hour",gbp0(per),per<rate?"low":"")}${cell(`Fee for ${gbp(rate)} an hour`,`<b>${gbp0(Math.ceil(sum(L,r=>r.x.need)/n/5)*5)}</b>`)}</div>`; }).join("");
  const order = r => r.x.won && !r.x.done ? 0 : r.x.done ? 1 : 2;
  const jobs = logged.filter(r=>r.p.stage!=="Lost").sort((a,b)=>order(a)-order(b) || ((b.p.updated||"")>(a.p.updated||"")?1:-1)).map(({p,x})=>{ const left=x.budget-x.mins;
    const res = !x.fee ? "No fee yet" : x.done ? `${gbp0(x.perHour)} an hour` : left>=0 ? `${hm(left)} left` : `${hm(left)} over`;
    return `<button type="button" class="hrow j" data-job="${p.id}"><span class="n">${esc(p.client)||"New client"}<small>${esc(p.project)}${p.project?" · ":""}${esc(p.stage)}</small></span>${cell("Fee",x.fee?gbp0(x.fee):"–")}${cell("Costs",x.costs?gbp0(x.costs):"–")}${cell("Time",hm(x.mins))}${cell("Result",res,x.fee&&(x.done?x.perHour<rate:left<0)?"low":"")}</button>`; }).join("");
  const kinds = KINDS.map(k=>[k, hrRows().filter(h=>h.kind===k && shown().some(p=>p.id===h.pid)).reduce((a,h)=>a+h.mins,0)]).filter(k=>k[1]).sort((a,b)=>b[1]-a[1]), top = kinds.length ? kinds[0][1] : 1;
  const lost = sum(logged.filter(r=>r.p.stage==="Lost"),r=>r.x.mins), blankDone = rows.filter(r=>r.x.done && !r.x.mins).length;
  $("hoursview").innerHTML = `<div class="hrtop"><label for="hrRate">Target rate £<input type="number" id="hrRate" min="1" step="1" inputmode="decimal" value="${rate}"> an hour</label>${logged.length?`<button type="button" class="btn ghost small" id="hrCsv">Download hours (CSV)</button>`:""}</div>` +
    (logged.length ? `<div class="lsum"><h3>What to charge next time</h3>${types?`<div class="hrow t hh"><span>Type of job</span><span>Jobs</span><span>Average fee</span><span>Average time</span><span>Earned an hour</span><span>Fee for ${gbp(rate)} an hour</span></div>${types}<p class="sub" style="margin:10px 0 0">Completed jobs only, after costs. ${done.some(r=>r.x.eur)?"Euro fees are counted in £. ":""}${blankDone?`${blankDone} completed job${blankDone>1?"s have":" has"} no hours logged and ${blankDone>1?"are":"is"} left out.`:""}</p>`:`<p class="sub" style="margin:0">This fills in once a job with logged hours is complete.</p>`}</div>
    ${jobs?`<div class="lsum"><h3>Job by job</h3><div class="hrow j hh"><span>Job</span><span>Fee</span><span>Costs</span><span>Time</span><span>Result</span></div>${jobs}</div>`:""}
    <div class="lsum"><h3>Where the time goes</h3>${kinds.map(([k,m])=>`<div class="bar"><span style="width:150px;flex:none">${k}</span><span style="flex:1"><i style="width:${Math.max(2,m/top*100)}%;background:var(--slate)"></i></span><b>${hm(m)}</b></div>`).join("")}${lost?`<p class="sub" style="margin:10px 0 0">${hm(lost)} went on jobs that didn't go ahead.</p>`:""}</div>`
    : `<p class="empty-note">No hours logged${region?" on these jobs":""} yet. Tap <b>+ Log hours</b> after you finish a piece of work.</p>`);
}

/* ---------- the log hours box ---------- */
function hrOpen(pid, h){
  hrId = h ? h.id : null;
  const live = p => !["Complete","Lost"].includes(p.stage), opt = p => `<option value="${p.id}">${esc(p.client||"New client")}${p.project?" · "+esc(p.project):""}</option>`;
  const A = P.filter(live).sort((a,b)=>stepOf(b)-stepOf(a)), B = P.filter(p=>!live(p));
  const last = hrRows().sort((a,b)=>a.updated<b.updated?1:-1)[0];
  $("hrJob").innerHTML = (A.length?`<optgroup label="Open jobs">${A.map(opt).join("")}</optgroup>`:"") + (B.length?`<optgroup label="Finished jobs">${B.map(opt).join("")}</optgroup>`:"");
  const want = h ? h.pid : pid || (last && last.pid); if (P.some(p=>p.id===want)) $("hrJob").value = want;
  $("hrKind").innerHTML = KINDS.map(k=>`<option>${k}</option>`).join("");
  $("hrTime").value = h ? hm(h.mins) : ""; $("hrDate").value = h ? h.date : localDay(); $("hrDate").max = localDay(); $("hrNote").value = h ? h.note||"" : "";
  if (h) $("hrKind").value = h.kind; else hrKindFor();
  $("hrTitle").textContent = h ? "Edit hours" : "Log hours"; $("hrErr").textContent = P.length ? "" : "Add a project first.";
  $("hrSave").disabled = !P.length; $("hrDel").style.display = h ? "" : "none"; $("hrDel").textContent = "Delete"; delete $("hrDel").dataset.arm;
  $("hr").classList.add("on");
}
function hrKindFor(){
  const p = P.find(x=>x.id===$("hrJob").value); if (!p) return;
  const L = ((qOf(p)||{}).sum||{}).lines||[], vis = L.length && L.every(l=>/visual|photoreal/i.test(l.name));
  $("hrKind").value = vis && !["Enquiry","Quoted"].includes(p.stage) ? "Visuals" : KIND_AT[p.stage] || KINDS[0];
}
const hrClose = () => { $("hr").classList.remove("on"); sessionStorage.removeItem(HR_DRAFT); };
/* The first cloud sync can reload the page, so what's typed is kept until it's saved or closed */
const hrKeep = () => sessionStorage.setItem(HR_DRAFT, JSON.stringify({id:hrId, job:$("hrJob").value, time:$("hrTime").value, kind:$("hrKind").value, date:$("hrDate").value, note:$("hrNote").value}));
function hrStore(entry){ const all = getJSON("sdt-hours", []), i = all.findIndex(h=>h.id===entry.id); if (i<0) all.push(entry); else all[i] = entry; LS.setItem("sdt-hours", JSON.stringify(all)); }
$("hr").addEventListener("input", hrKeep);
$("hrJob").addEventListener("change", ()=>{ if (!hrId) { hrKindFor(); hrKeep(); } });
$("hrChips").addEventListener("click", e=>{ const m = e.target.dataset.m; if (m===undefined) return; const t = +m ? readMins($("hrTime").value) + +m : 0; $("hrTime").value = t ? hm(t) : ""; $("hrErr").textContent = ""; hrKeep(); });
$("hrForm").addEventListener("submit", e=>{
  e.preventDefault();
  const mins = readMins($("hrTime").value), p = P.find(x=>x.id===$("hrJob").value);
  if (!mins || mins>1440) { $("hrErr").textContent = mins ? "That's more than 24 hours. Log each day separately." : "Tap a time above, or type one such as 1.5 or 1h 30m."; return; }
  if (!p || !$("hrDate").value) { $("hrErr").textContent = "Choose a job and a date."; return; }
  hrStore({id: hrId || "h"+Date.now().toString(36)+Math.random().toString(36).slice(2,6), pid:p.id, date:$("hrDate").value, mins, kind:$("hrKind").value, note:$("hrNote").value.trim(), updated:new Date().toISOString()});
  hrClose(); render(); sdToastT(`${hm(mins)} saved to ${p.client||"the job"}`);
});
$("hrDel").onclick = ()=>{ const b=$("hrDel"); if (!b.dataset.arm) { b.dataset.arm=1; b.textContent="Tap again to delete"; return; } hrStore({id:hrId, deleted:true, updated:new Date().toISOString()}); hrClose(); render(); };
$("hrCancel").onclick = hrClose;
$("hr").addEventListener("click", e=>{ if (e.target.id==="hr") hrClose(); });
$("logH").onclick = ()=>hrOpen();
$("jobview").addEventListener("click", e=>{
  const t = e.target.closest("[data-hr],[data-hred]"); if (!t) return;
  if (t.dataset.hr) hrOpen(jobFromHash()); else { const h = hrRows().find(x=>x.id===t.dataset.hred); if (h) hrOpen(h.pid, h); }
});
$("hoursview").addEventListener("change", e=>{ if (e.target.id!=="hrRate") return; const r = +e.target.value; if (r>0) LS.setItem("sdt-rate", JSON.stringify(r)); render(); });
$("hoursview").addEventListener("click", e=>{
  const j = e.target.closest("[data-job]"); if (j) return goJob(j.dataset.job);
  if (e.target.id!=="hrCsv") return;
  const q = v => { v = String(v??""); if (/^[=+\-@]/.test(v)) v = "'"+v; return `"${v.replace(/"/g,'""')}"`; };
  const rows = [["Date","Client","Project","Quote","Type of work","Hours","Note"], ...hrRows().sort((a,b)=>a.date<b.date?-1:1).map(h=>{ const p = P.find(x=>x.id===h.pid)||{client:"Deleted job"}; return [h.date,p.client,p.project,p.qref,h.kind,(h.mins/60).toFixed(2),h.note]; })];
  const a = document.createElement("a"); a.href = URL.createObjectURL(new Blob(["\ufeff"+rows.map(r=>r.map(q).join(",")).join("\r\n")],{type:"text/csv"})); a.download = `studio-duchas-hours-${localDay()}.csv`; a.click();
});
window.addEventListener("sd-hours", ()=>render());
{ let d = null; try { d = JSON.parse(sessionStorage.getItem(HR_DRAFT)); } catch(e) {}
  if (d) { const h = d.id && hrRows().find(x=>x.id===d.id); if (d.id && !h) sessionStorage.removeItem(HR_DRAFT); else { hrOpen(d.job, h||undefined); $("hrTime").value=d.time; $("hrKind").value=d.kind; $("hrDate").value=d.date; $("hrNote").value=d.note; if (P.some(p=>p.id===d.job)) $("hrJob").value=d.job; } } }
loadCosts();
if (window.sdCloud) sdCloud.ready.then(loadCosts).catch(()=>{});
