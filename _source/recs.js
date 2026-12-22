/* Recommended contacts: shared by the appointment and handover builders (injected by build.py) */
let RECS_SEL = [];
const RECS_CSS = `.recp{max-height:260px;overflow:auto;border:1px solid var(--line);border-radius:6px;background:#fff;padding:6px 10px}
.recp .g{font-size:10.5px;letter-spacing:.12em;text-transform:uppercase;color:var(--turf);font-weight:700;margin:8px 0 2px}
.recp label{display:flex;gap:8px;align-items:flex-start;font-size:13.5px;padding:3px 0;cursor:pointer}
.recp label input{margin-top:3px}
.recs td:first-child{width:34%}
.recs .tp{font-size:10.5px;letter-spacing:.12em;text-transform:uppercase;color:var(--turf);font-weight:700}`;
function recAgreed(){ return getJSON("sdc-contacts",[]).filter(c=>!c.deleted && c.type!=="Client" && c.consent==="Agreed" && (!c.rec || c.rec==="Yes") && c.check!=="Do not contact"); }
function recPicker(el, onchange){
  const A = recAgreed(), all = getJSON("sdc-contacts",[]).filter(c=>!c.deleted && c.type!=="Client");
  if(!A.length){ el.innerHTML = `<p class="sub">${all.length?"None of your contacts are ready to recommend yet.":"No contacts yet."} Set <b>Would recommend: Yes</b> and <b>Permission: Agreed</b> in <a href="contacts-book.html">Contacts</a>.</p>`; return; }
  const types = [...new Set(A.map(c=>c.type))].sort();
  el.innerHTML = `<div class="recp">${types.map(t=>`<div class="g">${t}</div>`+A.filter(c=>c.type===t).map(c=>`<label><input type="checkbox" data-rec="${c.id}" ${RECS_SEL.includes(c.id)?"checked":""}><span>${esc(c.business||c.name)}${c.town?` <span class="sub">· ${esc(c.town)}</span>`:""}</span></label>`).join("")).join("")}</div>`;
  el.onchange = e=>{ const id=e.target.dataset.rec; if(!id) return; e.stopPropagation(); RECS_SEL = e.target.checked ? [...new Set([...RECS_SEL,id])] : RECS_SEL.filter(x=>x!==id); onchange(); };
}
function recHTML(intro){
  const A = recAgreed(), L = RECS_SEL.map(id=>A.find(c=>c.id===id)).filter(Boolean);
  if(!L.length) return "";
  return `<h2>Recommended contacts</h2><p class="small">${intro} They're independent businesses: you contact and pay them directly, and agree your own terms with them. Studio Dúchas receives no fee or commission for recommending them.</p>
  <table class="recs">${L.map(c=>`<tr><td><div class="tp">${esc(c.type)}</div><b>${esc(c.business||c.name)}</b>${c.business&&c.name?"<br>"+esc(c.name):""}</td><td>${c.blurb?esc(c.blurb)+"<br>":""}${[c.phone,c.email,c.web].filter(Boolean).map(esc).join(" · ")}${c.town?`<br><span class="small">${esc(c.town)}</span>`:""}</td></tr>`).join("")}</table>`;
}
