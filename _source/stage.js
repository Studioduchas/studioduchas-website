/* Move a tracker card forward when something happens in another tool. Never moves backwards or out of Lost. */
const SD_STAGES = ["Enquiry","Quoted","Appointed","Survey","Concept","Drawings","Submitted","Decision","Complete","Lost"];
function sdCard(find, to, next, days, extra){
  try {
    const P = JSON.parse(localStorage.getItem("sdt-projects")) || [], p = P.find(find);
    if (!p) return null;
    const before = JSON.stringify(p);
    Object.assign(p, extra || {});
    let moved = false;
    if (to && p.stage !== "Lost" && SD_STAGES.indexOf(to) > SD_STAGES.indexOf(p.stage || "Enquiry")) {
      p.stage = to; moved = true;
      p.moved = {to, at: new Date().toISOString()};
    }
    if (next && (moved || !to)) { p.next = next; p.nextDate = days == null ? "" : new Date(Date.now()+days*864e5).toISOString().slice(0,10); }
    if (next === "" && moved) { p.next = ""; p.nextDate = ""; }
    if (JSON.stringify(p) === before) return p;
    p.updated = new Date().toISOString();
    localStorage.setItem("sdt-projects", JSON.stringify(P));
    if (moved) sdToast(`${p.client || "Project"} moved to ${to} on your tracker`);
    return p;
  } catch(e) { return null; }
}
function sdToast(msg){
  let t = document.getElementById("sdToast");
  if (!t) { t = document.createElement("div"); t.id = "sdToast"; document.head.insertAdjacentHTML("beforeend", "<style>@media print{#sdToast{display:none!important}}</style>"); t.style.cssText = "position:fixed;left:50%;top:14px;transform:translateX(-50%);z-index:60;background:#4F6B6E;color:#F2EEE6;font:14px Karla,sans-serif;padding:9px 16px;border-radius:99px;width:max-content;max-width:90vw;text-align:center;box-shadow:0 2px 8px rgba(0,0,0,.15);transition:opacity .3s"; document.body.appendChild(t); }
  t.textContent = msg; t.style.opacity = 1; clearTimeout(t._h); t._h = setTimeout(()=>t.style.opacity = 0, 3500);
}
