/* Studio Dúchas private tools: sign-in and cloud saving (Supabase).
   The publishable key below is meant to be public. Row level security in the
   database lets only the studio's own signed-in account read or change data. */
(function(){
  const SB_URL = "https://deyspkczldgpvnomkhqa.supabase.co", SB_KEY = "sb_publishable_4fKjT--a7NJph1o8OGBT_Q_Q2t_86lW", STUDIO = "hello@studioduchas.com";
  if (SB_URL.indexOf("__") === 0) return;            // built without Supabase: tools work locally as before
  let ls; try { ls = window.localStorage; ls.getItem("x"); } catch(e) { return; }
  const REF = SB_URL.replace(/^https:\/\//,"").split(".")[0];
  const TOKEN = "sb-" + REF + "-auth-token";
  const SYNC = /^(sda-all|sda-current|sdb-all|sdb-rates|sdc-contacts|sdh-current|sdi-all|sdi-current|sdi-me|sdi-n-\d{4}|sdm-fx|sdcn-n-\d{4}|sdn-all|sdn-current|sdp-current|sdp-jobs|sdq-all|sdq-current|sdq-n-\d{4}|sdq-summary|sdr-reviews|sdt-hours|sdt-n-\d{4}|sdt-projects|sdt-rate)$/;
  const META = "sd-sync-meta", CONTACTS = "sdc-contacts", LISTS = {"sdc-contacts": "sd-contacts", "sdt-hours": "sd-hours", "sdb-all": "sd-costs"}, CLEARED = "sd-cleared", SEEN = "sd-cleared-seen";
  const getMeta = () => { try { return JSON.parse(ls.getItem(META)) || {}; } catch(e) { return {}; } };
  const origSet = Storage.prototype.setItem;
  const setMeta = m => origSet.call(ls, META, JSON.stringify(m));
  let applying = false, queue = new Set(), timer = null, client = null, status = "", readyResolve;
  const cloud = window.sdCloud = { ready: new Promise(r => readyResolve = r), client: null, signOut, pill, refreshContacts, merge, applyCleared };

  /* ---------- record every change to a synced key ---------- */
  Storage.prototype.setItem = function(k, v){
    const old = this.getItem(k);
    origSet.call(this, k, v);
    if (this === ls && !applying && SYNC.test(k) && old !== v) {
      const m = getMeta(); m[k] = new Date().toISOString(); setMeta(m);
      queue.add(k); clearTimeout(timer); timer = setTimeout(push, 1200);
    }
  };

  /* ---------- page lock until signed in ---------- */
  const hasSession = () => { try { const t = JSON.parse(ls.getItem(TOKEN)); return !!(t && (t.refresh_token || (t.currentSession && t.currentSession.refresh_token))); } catch(e) { return false; } };
  const css = `html.sd-locked body>*:not(#sdGate){display:none!important}
#sdGate{position:fixed;inset:0;background:#4F6B6E;display:flex;align-items:center;justify-content:center;padding:20px;z-index:99;font-family:Karla,sans-serif}
#sdGate form{background:#F2EEE6;border-radius:12px;padding:26px 24px;width:100%;max-width:360px;color:#2B2A27}
#sdGate h2{font-family:Fraunces,serif;font-weight:400;font-size:26px;margin:10px 0 4px}
#sdGate p{font-size:14px;margin:0 0 14px;color:#4a4740}
#sdGate label{display:block;font-size:13px;margin:10px 0 4px;color:#4a4740}
#sdGate input{width:100%;box-sizing:border-box;font:inherit;font-size:16px;padding:10px;border:1px solid #B9B4AA;border-radius:8px;background:#fff}
#sdGate button{margin-top:16px;width:100%;font:inherit;font-weight:700;padding:12px;border:0;border-radius:99px;background:#4F6B6E;color:#F2EEE6;cursor:pointer}
#sdGate .err{color:#a4462f;font-size:13.5px;min-height:18px;margin:10px 0 0}
#sdGate img{height:56px}
#sdPill{position:fixed;left:10px;bottom:10px;z-index:50;font:12.5px Karla,sans-serif;background:#fff;border:1px solid #d9d3c7;border-radius:99px;padding:5px 11px;color:#4a4740;box-shadow:0 1px 4px rgba(0,0,0,.08);display:flex;gap:8px;align-items:center}
#sdPill button{font:inherit;border:0;background:none;color:#4F6B6E;text-decoration:underline;cursor:pointer;padding:0}
#sdPill.bad{border-color:#e6b8ae;color:#a4462f}
html:has(#emailBox.on) #sdPill,html:has(#fu.on) #sdPill,html:has(#ed.on) #sdPill,html:has(#hr.on) #sdPill{display:none}
@media print{#sdPill,#sdGate{display:none!important}}`;
  const st = document.createElement("style"); st.textContent = css; document.head.appendChild(st);
  if (!hasSession()) document.documentElement.classList.add("sd-locked");

  function gate(){
    if (document.getElementById("sdGate")) return;
    const g = document.createElement("div"); g.id = "sdGate";
    g.innerHTML = `<form autocomplete="on"><img src="img/logo-stacked-lime.svg" alt="Studio Dúchas" style="background:#4F6B6E;border-radius:8px;padding:6px 10px">
      <h2>Sign in</h2><p>Your private studio tools.</p>
      <label for="sdE">Email</label><input id="sdE" type="email" name="email" autocomplete="username" value="${STUDIO}" required>
      <label for="sdP">Password</label><input id="sdP" type="password" name="password" autocomplete="current-password" required>
      <button type="submit">Sign in</button><div class="err" id="sdErr"></div></form>`;
    document.body.appendChild(g);
    g.querySelector("form").onsubmit = async e => {
      e.preventDefault(); const err = document.getElementById("sdErr"); err.textContent = "Signing in…";
      if (!client) { err.textContent = "Can't reach the sign-in service. Check your connection and try again."; return; }
      const { error } = await client.auth.signInWithPassword({ email: document.getElementById("sdE").value.trim(), password: document.getElementById("sdP").value });
      if (error) { err.textContent = /invalid/i.test(error.message) ? "That email or password isn't right." : error.message; return; }
      g.remove(); document.documentElement.classList.remove("sd-locked"); start(true);
    };
  }

  function pill(text, bad){
    status = text; let p = document.getElementById("sdPill");
    if (!p) { p = document.createElement("div"); p.id = "sdPill"; document.body.appendChild(p); }
    p.className = bad ? "bad" : "";
    p.innerHTML = `<span>${text}</span>${client && !document.documentElement.classList.contains("sd-locked") ? '<button type="button">Sign out</button>' : ""}`;
    const b = p.querySelector("button"); if (b) b.onclick = signOut;
    if (window.sdPlacePill) window.sdPlacePill();
  }
  async function signOut(){
    if (!confirm("Sign out on this device? Your work stays saved in the cloud.")) return;
    try { await client.auth.signOut(); } catch(e) {}
    location.reload();
  }

  /* ---------- merging ---------- */
  const parse = v => { if (v == null) return null; try { return JSON.parse(v); } catch(e) { return v; } };
  const stamp = o => (o && (o.updated || o.saved || o.created)) || "";
  function merge(key, local, remote){
    if (local == null) return remote;
    if (remote == null) return local;
    if (/-n-\d{4}$/.test(key)) return Math.max(+local || 0, +remote || 0);
    if (Array.isArray(local) && Array.isArray(remote) && local.concat(remote).every(x => x && x.id)) {
      const out = new Map(); remote.forEach(x => out.set(x.id, x));
      local.forEach(x => { const r = out.get(x.id);
        if (r && !!x.deleted !== !!r.deleted) {        // removed on one device: stays removed unless it was restored later
          const dead = x.deleted ? x : r, live = x.deleted ? r : x;
          out.set(x.id, (live.restored || "") > stamp(dead) ? live : dead); return;
        }
        if (!r || stamp(x) >= stamp(r)) out.set(x.id, x); });
      return [...out.values()];
    }
    if (key === "sdi-all" || key === "sdp-jobs" || key === "sdq-all" || key === "sda-all" || key === "sdn-all") {
      const out = Object.assign({}, remote);
      for (const k in local) if (!out[k] || stamp(local[k]) >= stamp(out[k])) out[k] = local[k];
      return out;
    }
    return null; // single documents: newest wins (decided by the caller)
  }

  /* ---------- records cleared on purpose (clear-records.html) ----------
     The cloud keeps a note of each clear-out: when, and which kinds of record. Every device
     drops its own older copies before it saves anything, so cleared records can't come back. */
  function applyCleared(note){
    const seen = ls.getItem(SEEN) || "", runs = ((note && note.runs) || []).filter(r => r.at > seen).sort((a, b) => a.at < b.at ? -1 : 1);
    if (!runs.length) return false;
    const meta = getMeta();
    runs.forEach(run => {
      const keys = []; for (let i = 0; i < ls.length; i++) keys.push(ls.key(i));
      keys.filter(k => run.match.some(m => k.indexOf(m) === 0)).forEach(k => {
        const v = parse(ls.getItem(k)), fresh = x => stamp(x) > run.at;
        let keep = null;
        if ((meta[k] || "") > run.at) {               // changed here since the clear-out: keep only what is new
          if (Array.isArray(v)) keep = v.filter(fresh);
          else if (/-all$|-jobs$/.test(k)) { keep = {}; for (const id in v) if (fresh(v[id])) keep[id] = v[id]; }
          else keep = v;
        }
        if (keep && (typeof keep !== "object" || Object.keys(keep).length)) origSet.call(ls, k, typeof keep === "string" ? keep : JSON.stringify(keep));
        else { ls.removeItem(k); delete meta[k]; queue.delete(k); }
      });
      origSet.call(ls, SEEN, run.at);
    });
    setMeta(meta);
    return true;
  }

  /* ---------- pull from the cloud, then push anything newer here ---------- */
  async function pull(){
    const { data, error } = await client.from("studio_data").select("key,data,updated_at").not("key", "like", "%:%");
    if (error) throw error;
    const note = (data || []).find(r => r.key === CLEARED);
    let changed = applyCleared(note && note.data);
    const meta = getMeta(), remote = {};
    (data || []).forEach(r => { if (SYNC.test(r.key)) remote[r.key] = r; });   // photo records (sdv:/sde:) are handled by files.js
    const keys = new Set(Object.keys(remote));
    for (let i = 0; i < ls.length; i++) { const k = ls.key(i); if (SYNC.test(k)) keys.add(k); }
    applying = true;
    try {
      keys.forEach(k => {
        const r = remote[k], lraw = ls.getItem(k), local = parse(lraw), lts = meta[k] || "";
        if (!r) { if (lraw != null) queue.add(k); return; }
        let val = merge(k, local, r.data);
        if (val === null) val = (lts && lts > r.updated_at) ? local : r.data;   // newest wins
        const vs = typeof val === "string" ? val : JSON.stringify(val);
        if (vs !== lraw) { origSet.call(ls, k, vs); changed = true; }
        if (JSON.stringify(val) !== JSON.stringify(r.data)) { queue.add(k); meta[k] = new Date().toISOString(); }
        else meta[k] = r.updated_at;
      });
    } finally { applying = false; }
    setMeta(meta);
    return changed;
  }
  /* Contacts, logged hours and build cost estimates are merged with the cloud copy before every save, so a page left
     open on another device can't put back something removed, or lose something added. */
  async function mergeList(key){
    const { data, error } = await client.from("studio_data").select("data").eq("key", key).maybeSingle();
    if (error) throw error;
    const raw = ls.getItem(key), val = JSON.stringify(merge(key, parse(raw), data ? data.data : null));
    if (val !== raw && val !== "null") {
      origSet.call(ls, key, val);
      const m = getMeta(); m[key] = new Date().toISOString(); setMeta(m);
      window.dispatchEvent(new Event(LISTS[key]));
    }
  }
  async function refreshContacts(){ if (client && navigator.onLine) try { await mergeList(CONTACTS); } catch(e) {} }
  async function push(){
    if (!client || !queue.size) return;
    if (!navigator.onLine) { pill("Offline · saved on this device"); return; }
    const chk = await client.from("studio_data").select("data").eq("key", CLEARED).maybeSingle();
    if (chk.error) { pill("Not saved to cloud yet · will retry", true); clearTimeout(timer); timer = setTimeout(push, 15000); return; }
    if (applyCleared(chk.data && chk.data.data)) { location.reload(); return; }   // this page still shows cleared records
    const keys = [...queue]; queue.clear();
    if (!keys.length) return;
    const retry = () => { keys.forEach(k => queue.add(k)); pill("Not saved to cloud yet · will retry", true); clearTimeout(timer); timer = setTimeout(push, 15000); };
    pill("Saving…");
    try { for (const k of keys) if (LISTS[k]) await mergeList(k); } catch(e) { retry(); return; }
    const meta = getMeta();
    const rows = keys.map(k => ({ key: k, data: parse(ls.getItem(k)), updated_at: meta[k] || new Date().toISOString() }));
    const { error } = await client.from("studio_data").upsert(rows, { onConflict: "key" });
    if (error) retry();
    else pill("Saved to cloud");
  }

  async function start(fresh){
    try {
      pill("Syncing…");
      const changed = await pull();
      await push();
      if (!queue.size && status !== "Saved to cloud") pill("Saved to cloud");
      if (changed && !sessionStorage.getItem("sd-reloaded")) { sessionStorage.setItem("sd-reloaded", "1"); location.reload(); return; }
      sessionStorage.removeItem("sd-reloaded");
      if (changed) window.dispatchEvent(new Event("sd-contacts"));
      cloud.client = client; readyResolve(client);
    } catch(e) {
      pill(navigator.onLine ? "Cloud sync failed · saved on this device" : "Offline · saved on this device", true);
    }
  }

  function boot(){
    if (!window.supabase || !window.supabase.createClient) {
      if (document.documentElement.classList.contains("sd-locked")) gate();
      pill("Offline · saved on this device", true); return;
    }
    client = window.supabase.createClient(SB_URL, SB_KEY, { auth: { persistSession: true, autoRefreshToken: true, storageKey: TOKEN } });
    client.auth.getSession().then(({ data }) => {
      if (!data.session) { document.documentElement.classList.add("sd-locked"); gate(); return; }
      document.documentElement.classList.remove("sd-locked");
      start(false);
    }).catch(() => { if (!hasSession()) gate(); else pill("Offline · saved on this device", true); });
    client.auth.onAuthStateChange(ev => { if (ev === "SIGNED_OUT") { document.documentElement.classList.add("sd-locked"); gate(); } });
    window.addEventListener("online", push);
    window.addEventListener("pagehide", push);
  }
  if (document.readyState === "loading") document.addEventListener("DOMContentLoaded", boot); else boot();
})();
