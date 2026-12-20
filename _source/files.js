/* Studio Dúchas: back up records that hold photos (site visits, expense receipts) to the cloud.
   Phone copies stay in IndexedDB so the tools keep working offline. Each record is saved as a
   row in studio_data (key "<kind>:<id>") with its pictures swapped for "sb:<path>" links; the
   pictures go to the private Storage bucket "studio-files". Deleted records leave a marker so
   other devices delete them too. */
function sdFileSync(o){
  const noop = { changed(){}, removed(){}, sync(){} };
  if (!window.sdCloud || !window.crypto || !crypto.subtle) return noop;
  const BUCKET = "studio-files", KIND = o.kind, UPK = "sd-files-up";
  let client = null, queue = new Map(), timer = null, busy = false;
  const up = (() => { try { return new Set(JSON.parse(localStorage.getItem(UPK)) || []); } catch(e) { return new Set(); } })();
  const saveUp = () => { try { localStorage.setItem(UPK, JSON.stringify([...up])); } catch(e) {} };
  const say = (t, bad) => window.sdCloud.pill && window.sdCloud.pill(t, bad);
  const isImg = v => typeof v === "string" && v.startsWith("data:image/");
  const isRef = v => typeof v === "string" && v.startsWith("sb:");
  const ext = m => m === "image/png" ? "png" : m === "image/webp" ? "webp" : "jpg";

  async function hash(s){
    const b = await crypto.subtle.digest("SHA-256", new TextEncoder().encode(s));
    return [...new Uint8Array(b)].slice(0, 12).map(x => x.toString(16).padStart(2, "0")).join("");
  }
  function toBytes(d){
    const bin = atob(d.split(",")[1]), a = new Uint8Array(bin.length);
    for (let i = 0; i < bin.length; i++) a[i] = bin.charCodeAt(i);
    return a.buffer;
  }
  const toData = blob => new Promise((res, rej) => { const r = new FileReader(); r.onload = () => res(r.result); r.onerror = rej; r.readAsDataURL(blob); });
  // walk a record, replacing every string with fn(value)
  async function walk(v, fn){
    if (Array.isArray(v)) { const out = []; for (const x of v) out.push(await walk(x, fn)); return out; }
    if (v && typeof v === "object") { const out = {}; for (const k in v) out[k] = await walk(v[k], fn); return out; }
    return typeof v === "string" ? fn(v) : v;
  }

  /* ---------- send one record (and any new pictures) ---------- */
  async function pushOne(id, gone){
    const key = KIND + ":" + id;
    if (gone) {
      const { data: files } = await client.storage.from(BUCKET).list(KIND + "/" + id);
      if (files && files.length) await client.storage.from(BUCKET).remove(files.map(f => KIND + "/" + id + "/" + f.name));
      const { error } = await client.from("studio_data").upsert([{ key, data: { deleted: true, updated: new Date().toISOString() }, updated_at: new Date().toISOString() }], { onConflict: "key" });
      if (error) throw error; return;
    }
    const rec = await o.get(id); if (!rec) return;
    let sent = 0;
    const data = await walk(rec, async v => {
      if (!isImg(v)) return v;
      const mime = v.slice(5).split(";")[0], path = `${KIND}/${id}/${await hash(v)}.${ext(mime)}`;
      if (!up.has(path)) {
        const { error } = await client.storage.from(BUCKET).upload(path, toBytes(v), { contentType: mime, upsert: false });
        if (error && !/exists|duplicate/i.test(error.message || "")) throw error;
        up.add(path); saveUp(); sent++;
      }
      return "sb:" + path;
    });
    const { error } = await client.from("studio_data").upsert([{ key, data, updated_at: rec.updated || new Date().toISOString() }], { onConflict: "key" });
    if (error) throw error;
    return sent;
  }
  async function flush(){
    if (!client || busy || !queue.size) return;
    if (!navigator.onLine) { say("Offline · photos saved on this device"); return; }
    busy = true; const jobs = [...queue]; queue.clear();
    say(`Backing up ${o.label || "photos"}…`);
    try {
      for (const [id, gone] of jobs) await pushOne(id, gone);
      say("Saved to cloud · photos backed up");
    } catch(e) {
      jobs.forEach(([id, gone]) => { if (!queue.has(id)) queue.set(id, gone); });
      say("Photos not backed up yet · will retry", true);
      clearTimeout(timer); timer = setTimeout(flush, 20000);
    } finally { busy = false; }
  }
  const later = () => { clearTimeout(timer); timer = setTimeout(flush, 1500); };

  /* ---------- bring in records saved on other devices ---------- */
  async function pull(){
    const { data, error } = await client.from("studio_data").select("key,data,updated_at").like("key", KIND + ":%");
    if (error) throw error;
    const local = new Map((await o.all()).map(r => [r.id, r]));
    const seen = new Set(); let changed = false;
    for (const row of data || []) {
      const id = row.key.slice(KIND.length + 1), mine = local.get(id), d = row.data || {};
      seen.add(id);
      if (d.deleted) { if (mine && (mine.updated || "") <= (d.updated || "")) { await o.del(id); changed = true; } continue; }
      if (mine && (mine.updated || "") >= (d.updated || "")) { if ((mine.updated || "") > (d.updated || "")) queue.set(id, false); continue; }
      say(`Getting ${o.label || "photos"} from the cloud…`);
      const rec = await walk(d, async v => {
        if (!isRef(v)) return v;
        const path = v.slice(3), { data: blob, error } = await client.storage.from(BUCKET).download(path);
        if (error || !blob) throw error || new Error("download failed");
        up.add(path); return toData(blob);
      });
      saveUp(); await o.put(rec); changed = true;
    }
    for (const id of local.keys()) if (!seen.has(id)) queue.set(id, false);   // never backed up yet
    if (changed && o.onPulled) await o.onPulled();
  }
  async function sync(){
    if (!client || busy) return;
    try { await pull(); } catch(e) { say("Couldn't fetch photos from the cloud", true); return; }
    if (queue.size) await flush(); else say("Saved to cloud · photos backed up");
  }

  window.sdCloud.ready.then(c => { client = c; sync(); });
  window.addEventListener("online", () => { flush(); });
  document.addEventListener("visibilitychange", () => { if (document.visibilityState === "visible") sync(); });
  window.addEventListener("pagehide", () => { flush(); });
  return {
    changed(id){ queue.set(id, false); later(); },
    removed(id){ queue.set(id, true); later(); },
    sync
  };
}
