/* Shared job picker: choose a tracker project, then one of its quote versions. */
const JP = (() => {
  const gj = (k, d) => { try { return JSON.parse(localStorage.getItem(k)) ?? d; } catch(e) { return d; } };
  const e = s => String(s ?? "").replace(/[&<>"]/g, c => ({"&":"&amp;","<":"&lt;",">":"&gt;",'"':"&quot;"}[c]));
  const fd = d => d ? new Date(d+"T12:00").toLocaleDateString("en-GB",{day:"numeric",month:"short",year:"numeric"}) : "";
  function sumOf(q){
    if (q.sum) return q.sum;
    const s = gj("sdq-summary", null);
    return s && s.ref === q.ref ? s : null;
  }
  function jobs(){
    const P = gj("sdt-projects", []), Q = Object.values(gj("sdq-all", {})), used = new Set(), out = [];
    P.filter(p => p.stage !== "Lost").forEach(p => {
      const qs = Q.filter(q => q.pid === p.id || (p.qref && q.ref === p.qref));
      qs.forEach(q => used.add(q.ref));
      out.push({key: "p:"+p.id, p, label: `${p.client||"No name"}${p.project?" · "+p.project:""} (${[window.sdPlace && sdPlace.tag(sdPlace.region(p)), p.stage||"Enquiry"].filter(Boolean).join(", ")})`, qs});
    });
    Q.filter(q => !used.has(q.ref)).forEach(q => out.push({key: "q:"+q.ref, p: null, label: `${q.client||"No name"}${q.project?" · "+q.project:""} (quote not on tracker)`, qs: [q]}));
    out.forEach(j => j.qs.sort((a,b) => (b.ref > a.ref ? 1 : -1)));
    return out;
  }
  const best = qs => qs.find(q => q.accepted) || qs.find(q => q.issued && !q.replacedBy) || qs.find(q => !q.replacedBy) || qs[0] || null;
  function mount(box, opts){
    box.innerHTML = `<label class="f">Project</label><select id="jpJob" style="width:100%;font:inherit;padding:7px 9px;border:1px solid var(--stone);border-radius:6px;background:#fff"></select>
      <div id="jpVerWrap" style="display:none;margin-top:8px"><label class="f">Quote version</label><select id="jpVer" style="width:100%;font:inherit;padding:7px 9px;border:1px solid var(--stone);border-radius:6px;background:#fff"></select></div>
      <p class="sub" id="jpInfo" style="margin:8px 0 0"></p>`;
    const J = jobs(), sj = box.querySelector("#jpJob"), sv = box.querySelector("#jpVer"), wrap = box.querySelector("#jpVerWrap"), info = box.querySelector("#jpInfo");
    sj.innerHTML = `<option value="">Choose a project…</option>` + J.map(j => `<option value="${e(j.key)}">${e(j.label)}</option>`).join("");
    const cur = opts.current && opts.current();
    if (cur) { const j = J.find(j => j.qs.some(q => q.ref === cur)); if (j) sj.value = j.key; }
    function drawVers(pickRef){
      const j = J.find(j => j.key === sj.value);
      if (!j) { wrap.style.display = "none"; info.innerHTML = J.length ? "" : "No projects or saved quotes in this browser yet. Make a quote first."; return null; }
      sv.innerHTML = j.qs.map(q => `<option value="${e(q.ref)}">${e(q.ref)} · ${q.accepted ? "Accepted "+fd(q.accepted) : q.replacedBy ? "Replaced" : q.issued ? "Issued "+fd(q.issued) : "Draft"}</option>`).join("");
      wrap.style.display = j.qs.length > 1 ? "" : "none";
      const q = j.qs.find(q => q.ref === pickRef) || best(j.qs);
      if (q) sv.value = q.ref;
      return j;
    }
    function status(){
      const j = J.find(j => j.key === sj.value), q = j && j.qs.find(q => q.ref === sv.value);
      if (!j) return;
      if (!q) { info.innerHTML = `This project has no quote yet. <a href="projects-tracker.html">Open the tracker</a> and tap Create quote.`; return; }
      const s = sumOf(q);
      if (!s) { info.innerHTML = `Quote ${e(q.ref)} was saved before this picker existed. Open it once in the <a href="quote-builder.html">quote builder</a>, then come back.`; return; }
      info.innerHTML = q.accepted ? `Using quote <b>${e(q.ref)}</b>, accepted ${fd(q.accepted)}.` : q.replacedBy ?
        `<span style="color:#8a3b12"><b>${e(q.ref)} was replaced by ${e(q.replacedBy)}</b>, which the client accepted. Switch to that version unless you're sure.</span>` : q.issued ? `Using quote <b>${e(q.ref)}</b>, issued ${fd(q.issued)}.` :
        `<span style="color:#8a3b12"><b>${e(q.ref)} is a draft and hasn't been issued yet.</b> The fee may still change. Issue it in the quote builder first if you can.</span>`;
    }
    function pick(){
      const j = J.find(j => j.key === sj.value), q = j && j.qs.find(q => q.ref === sv.value), s = q && sumOf(q);
      status();
      if (s) opts.onPick({...s, email: s.email || (j.p && j.p.email) || "", site: s.site || (j.p && j.p.site) || "", project: s.project || (j.p && j.p.project) || "", issued: q.issued || "", pid: j.p ? j.p.id : null});
    }
    sj.onchange = () => { drawVers(); pick(); };
    sv.onchange = pick;
    drawVers(cur); status();
    /* Opened from a project page (#job=): choose that job */
    const want = window.sdJobFromLink && sdJobFromLink();
    if (want && J.some(j => j.key === "p:"+want) && sj.value !== "p:"+want) { sj.value = "p:"+want; drawVers(); pick(); }
  }
  return {mount, jobs};
})();
