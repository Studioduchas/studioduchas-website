/* ---------- pick the site on a map, inside the form (Dec 2026) ----------
   Never leaves the page, so it can't blank the iPhone home-screen app. Map: OpenStreetMap, through Leaflet.
   There is no address search: free lookups can't be used for client addresses, so it opens on the town and you move to the house.
   Town positions are approximate and only choose where the map opens. */
const MP_T = {Derry:[54.997,-7.319],Londonderry:[54.997,-7.319],Waterside:[54.99,-7.29],Belfast:[54.597,-5.93],Holywood:[54.64,-5.83],Bangor:[54.654,-5.669],Donaghadee:[54.643,-5.537],Newtownards:[54.592,-5.697],Ballynahinch:[54.402,-5.897],Dromore:[54.414,-6.151],Hillsborough:[54.462,-6.084],Lisburn:[54.512,-6.044],Crumlin:[54.622,-6.214],Downpatrick:[54.328,-5.715],Castlewellan:[54.257,-5.941],Banbridge:[54.349,-6.271],Newcastle:[54.211,-5.892],Newry:[54.176,-6.339],Newtownabbey:[54.66,-5.908],Carrickfergus:[54.716,-5.806],Ballyclare:[54.752,-6.0],Larne:[54.853,-5.811],Antrim:[54.716,-6.215],Ballymena:[54.864,-6.276],Magherafelt:[54.755,-6.607],Maghera:[54.843,-6.671],Limavady:[55.053,-6.946],Dungiven:[54.928,-6.924],Eglinton:[55.027,-7.18],Claudy:[54.91,-7.153],Ballykelly:[55.044,-7.02],Coleraine:[55.132,-6.668],Ballymoney:[55.071,-6.51],Ballycastle:[55.205,-6.243],Portstewart:[55.182,-6.714],Portrush:[55.204,-6.653],Bushmills:[55.205,-6.522],Armagh:[54.35,-6.655],Portadown:[54.423,-6.444],Craigavon:[54.447,-6.388],Lurgan:[54.463,-6.335],Caledon:[54.35,-6.837],Aughnacloy:[54.415,-6.975],Dungannon:[54.503,-6.77],Enniskillen:[54.344,-7.632],Belleek:[54.479,-8.091],Fivemiletown:[54.378,-7.315],Clogher:[54.41,-7.173],Augher:[54.43,-7.139],Omagh:[54.6,-7.3],Cookstown:[54.643,-6.745],Castlederg:[54.707,-7.594],Strabane:[54.827,-7.463],
 Letterkenny:[54.95,-7.734],Buncrana:[55.136,-7.456],Carndonagh:[55.25,-7.263],Moville:[55.189,-7.04],Lifford:[54.832,-7.478],Ballybofey:[54.799,-7.79],Ramelton:[55.037,-7.649],Milford:[55.088,-7.698],Dunfanaghy:[55.183,-7.97],Donegal:[54.654,-8.11],Bundoran:[54.478,-8.281],Ballyshannon:[54.501,-8.19],Dungloe:[54.95,-8.36],Killybegs:[54.636,-8.44],Sligo:[54.271,-8.476],Strandhill:[54.27,-8.6],Rosses:[54.306,-8.565],Tubbercurry:[54.054,-8.729],Ballymote:[54.09,-8.517],Manorhamilton:[54.306,-8.177],Leitrim:[53.947,-8.09],Cavan:[53.991,-7.36],Monaghan:[54.249,-6.968],Dundalk:[54.004,-6.405],Ballina:[54.115,-9.155],Mayo:[53.855,-9.3],Roscommon:[53.628,-8.189],Galway:[53.274,-9.049],Longford:[53.727,-7.793],Dublin:[53.348,-6.26],Cork:[51.898,-8.475],Limerick:[52.664,-8.623],Waterford:[52.259,-7.11]};
const MP_BT = {18:"Holywood",19:"Bangor",20:"Bangor",21:"Donaghadee",22:"Newtownards",23:"Newtownards",24:"Ballynahinch",25:"Dromore",26:"Hillsborough",27:"Lisburn",28:"Lisburn",29:"Crumlin",30:"Downpatrick",31:"Castlewellan",32:"Banbridge",33:"Newcastle",34:"Newry",35:"Newry",36:"Newtownabbey",37:"Newtownabbey",38:"Carrickfergus",39:"Ballyclare",40:"Larne",41:"Antrim",42:"Ballymena",43:"Ballymena",44:"Ballymena",45:"Magherafelt",46:"Maghera",47:"Waterside",48:"Derry",49:"Limavady",51:"Coleraine",52:"Coleraine",53:"Ballymoney",54:"Ballycastle",55:"Portstewart",56:"Portrush",57:"Bushmills",60:"Armagh",61:"Armagh",62:"Portadown",63:"Portadown",64:"Craigavon",65:"Craigavon",66:"Lurgan",67:"Lurgan",68:"Caledon",69:"Aughnacloy",70:"Dungannon",71:"Dungannon",74:"Enniskillen",75:"Fivemiletown",76:"Clogher",77:"Augher",78:"Omagh",79:"Omagh",80:"Cookstown",81:"Castlederg",82:"Strabane",92:"Enniskillen",93:"Belleek",94:"Enniskillen"};
const MP_EIR = {F91:"Sligo",F92:"Letterkenny",F93:"Lifford",F94:"Ballybofey",F56:"Ballymote",F26:"Ballina",H12:"Cavan",H18:"Monaghan",H91:"Galway",A91:"Dundalk",N39:"Longford",F42:"Roscommon"};
/* Where to open: the saved spot, else a town named in the address, else the postcode or Eircode area */
function mpStart(){
  const g = readGeo($("e_geo").value); if (g) return {at:g.split(", ").map(Number), z:18, town:""};
  const t = $("e_addr").value.replace(/\b[\w'’]+\s+(road|rd|street|st|park|avenue|ave|drive|lane|terrace|close|crescent|court|place|way|gardens|heights)\b/gi, " "), pc = sdPlace.postcode($("e_pcode").value);
  const named = Object.keys(MP_T).map(n=>[n, t.search(new RegExp("\\b"+n+"\\b","i"))]).filter(x=>x[1]>=0).sort((a,b)=>a[1]-b[1])[0];
  const bt = (pc.match(/^BT(\d+) /)||[])[1], town = named ? named[0] : bt ? (+bt<=17 ? "Belfast" : MP_BT[bt]) : MP_EIR[pc.slice(0,3)];
  return town ? {at:MP_T[town], z:14, town:town==="Waterside"?"the Waterside":town} : {at:[54.6,-7.4], z:8, town:""};
}
let mpMap = null, mpLoad = null;
const mpLib = () => mpLoad = mpLoad || new Promise((ok,no)=>{
  const c = document.createElement("link"); c.rel = "stylesheet"; c.href = "leaflet.css"; document.head.appendChild(c);
  const s = document.createElement("script"); s.src = "leaflet.js"; s.onload = ok; s.onerror = ()=>{ mpLoad = null; no(); }; document.head.appendChild(s); });
const mpClose = () => { $("mp").classList.remove("on"); $("geoPick").focus(); };
$("geoPick").onclick = async ()=>{
  geoSay("Opening the map…");
  try { await mpLib(); } catch(e) { geoSay("The map couldn't load. Check your connection and try again.", true); return; }
  geoSay(""); $("mp").classList.add("on");
  const s = mpStart(), look = [$("e_addr").value.trim(), $("e_pcode").value.trim()].filter(Boolean).join(", ");
  $("mpFor").textContent = look ? "Looking for: " + look : "";
  $("mpErr").textContent = "";
  if (!mpMap) {
    mpMap = L.map("mpMap", {zoomControl:true, maxBounds:[[49,-12],[61,3]]});
    L.tileLayer("https://tile.openstreetmap.org/{z}/{x}/{y}.png", {maxZoom:19, attribution:'© <a href="https://www.openstreetmap.org/copyright" target="_blank" rel="noopener">OpenStreetMap</a> contributors'})
      .on("tileerror", ()=>{ $("mpErr").textContent = "Some of the map couldn't load. Check your connection."; }).on("load", ()=>{ $("mpErr").textContent = ""; }).addTo(mpMap);
    mpMap.attributionControl.setPrefix(false);
    mpMap.on("click", e=>mpMap.setView(e.latlng, Math.max(mpMap.getZoom(), 17)));
    mpMap.on("zoomend moveend", mpReady);
    if (window.ResizeObserver) new ResizeObserver(()=>mpMap.invalidateSize({animate:false})).observe($("mpMap"));   // keeps the pin on the true centre
  }
  mpMap.invalidateSize(); mpMap.setView(s.at, s.z, {animate:false}); mpTown = s.town; mpReady();
};
let mpTown = "";
/* Only a close-up view can be saved, so the middle of a town never ends up as the site */
function mpReady(){
  const near = mpMap.getZoom() >= 16; $("mpUse").disabled = !near;
  $("mpSay").textContent = near ? "Put the pin on the house, then tap Use this spot." : (mpTown ? `The map opens on ${mpTown}. ` : "") + "Move and zoom in until you can see the house.";
}
$("mpUse").onclick = ()=>{ mpMap.invalidateSize({animate:false}); const c = mpMap.getCenter(); $("e_geo").value = c.lat.toFixed(5)+", "+c.lng.toFixed(5); mpClose(); if (geoCheck()) geoSay("Added from the map. Tap Save to keep it."); geoHref(); edKeep(); };
$("mpCancel").onclick = mpClose;
