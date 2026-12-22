/* Shared by every ready-made email. House style: "we", never "I"; specific and professional; the client chooses dates.
   Names: "Mary and John Doherty" -> "Dear Mary and John,". Titles are kept whole: "Dear Mr and Mrs Kelly,". */
function sdGreet(name){
  const n = String(name||"").trim(); if (!n) return "Hello,";
  if (/^(mr|mrs|ms|miss|mx|dr|prof|rev|fr|sir|lady)\b/i.test(n)) return `Dear ${n},`;
  const f = n.split(/\s*(?:,|&|\band\b)\s*/i).map(x=>x.trim().split(/\s+/)[0]).filter(Boolean);
  return `Dear ${f.length>1 ? f.slice(0,-1).join(", ")+" and "+f[f.length-1] : f[0]},`;
}
function sdSign(first, email){
  return `Kind regards,\n${first ? first+"\n" : ""}Studio Dúchas\n\nArchitectural design, planning drawings and visuals\n${email||"hello@studioduchas.com"} | studioduchas.com`;
}
const sdOwn = note => note && note.trim() ? note.trim().replace(/([^.!?])$/,"$1.") + "\n\n" : "";
const sdLow = s => s && !/^\S+ [A-Z]/.test(s) && /^[A-Z][a-z]/.test(s) ? s.charAt(0).toLowerCase()+s.slice(1) : s||"";
/* "Single-storey rear extension" -> "your single-storey rear extension" */
const sdProj = p => { const t = String(p||"").trim().replace(/^(your|the|an?)\s+/i,""); return t ? "your "+sdLow(t) : "your project"; };
/* " at 12 Example Park, Derry", unless the project's own name already gives the street */
const sdAt = (site, project) => site && !String(project||"").toLowerCase().includes(site.split(",")[0].trim().toLowerCase()) ? " at "+site : "";
