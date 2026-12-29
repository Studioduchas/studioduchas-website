/* Introduction and follow-up emails, one version for each kind of trade.
   {biz} is the firm's name. Lighting and M&E plans show positions only, and every version that offers them says so.
   Never state trade prices or discounts here: this file is public. */
const TM_WHO = "Studio Dúchas is an architectural design studio based in Derry, working across the North West and Donegal.";
const TM_POSITIONS = "The lighting and M&E plans show positions only. The electrician and heating engineer still design, install and certify the systems.";
const TM_HOW = `HOW WE WORK
  • A fixed fee, agreed in writing before any work starts
  • One point of contact from the first visit to the finished drawings
  • Drawings as PDF, with CAD files on request
  • Better rates for repeat work, and 30 days to pay once the first job is complete`;
const TM_BOTH = who => `When our own clients need ${who}, we recommend trusted partners, with their permission. There are no referral fees either way.`;
const TM_OUT = "We found your contact details on your website or in a public business listing. If you would prefer not to hear from us, reply “no thanks” and we will not contact you again.";
const TM_MORE = "You can read more at studioduchas.com/trade.html, or choose a time to talk at cal.com/studioduchas/30min.";

const TRADE_MAIL = {
  interior: {
    label: "Interior designers", types: ["Interior designer"],
    subject: "Layout, lighting and M&E plans for your interior projects",
    body: `You design the scheme, and we draw the plans that get it built. ${TM_WHO} We would like to support {biz} on projects where clear drawings would help your client and the trades on site.

PLANS FOR YOUR DESIGNS
  • Measured survey: the rooms measured and drawn up, so your design starts from accurate plans
  • Layout plan: your chosen arrangement drawn to scale, with dimensions
  • Lighting plan: the position of every light, switch and dimmer, with a key to the type of fitting
  • M&E plan (mechanical and electrical): the positions of sockets, data points, radiators, extractor fans and alarms

${TM_POSITIONS}

WHEN A PROJECT GOES FURTHER
If your design needs an extension or a new window or door, we can prepare the planning drawings and see the application through to the council's decision. If a wall is coming out, we will tell you early where a structural engineer is needed. We can also turn a scheme into concept or photoreal images for your client presentation.

The design stays yours. We work from your scheme, and can deal with you alone or with your client as well, whichever suits the project.

${TM_HOW}

${TM_BOTH("an interior designer")}

If you have a project in mind, reply with a room list or a rough sketch and we will send a fixed quote within two working days. ${TM_MORE}`,
    follow: "layout, lighting and M&E plans for interior designers", send: "a room list or a rough sketch" },

  builder: {
    label: "Builders", types: ["Builder"],
    subject: "Planning drawings for your extension and new-build customers",
    body: `When a customer comes to you without drawings, we can take the job from first visit to planning decision, so you price from a clear set. ${TM_WHO} We would like to support {biz} on extensions, alterations and new homes.

FOR A TYPICAL EXTENSION, WE PROVIDE
  • A measured survey of the existing house
  • Existing and proposed plans, elevations and sections
  • Site and location plans
  • The planning application, submitted and followed through to a decision

OTHER WAYS WE CAN HELP
  • Certificates of Lawfulness, where an extension may not need planning permission
  • Drawings and applications for work that was built without the right paperwork
  • Lighting and M&E (mechanical and electrical) plans, so your electrician and plumber price from the same drawing
  • Images that help a customer picture the finished job

${TM_POSITIONS} Building Regulations drawings can be discussed case by case.

${TM_HOW}

${TM_BOTH("a builder")}

If a customer is waiting on drawings, reply with the address and a short outline of the work. We will send a fixed quote within two working days. ${TM_MORE}`,
    follow: "planning drawings for builders and their customers", send: "the address and a short outline of the work" },

  developer: {
    label: "Developers", types: ["Developer"],
    subject: "House types and planning drawings for your next site",
    body: `Once a house type is designed, we can adapt it for other plots on your site, so every extra plot costs less. ${TM_WHO} We would like to support {biz} on single plots and small sites, from the first layout to the planning decision.

PLANNING YOUR SITE
  • Site layouts showing plots, access and parking
  • House types, with individual drawings for each plot
  • Outline, full planning and reserved matters applications, followed through to a decision

SELLING AND BUILDING THE HOMES
  • Concept and photoreal images, so buyers can picture a home before it is built
  • Layout, lighting and M&E (mechanical and electrical) plans for each house type, with several homes ordered together costing less each

${TM_POSITIONS}

Each part is priced separately, so you can bring us in for the whole site or for one stage alongside your existing team.

${TM_HOW}

If you have a site in mind, reply with its location and the number of homes you are considering. We will tell you what we would need and send a fixed quote. ${TM_MORE}`,
    follow: "house type and planning drawings for developers", send: "the site's location and the number of homes you are considering" },

  agent: {
    label: "Estate agents", types: ["Estate agent"],
    subject: "Helping buyers see what a property could become",
    body: `Some homes are harder to sell because buyers can't picture what they could become. We can show them. ${TM_WHO} We would like to support {biz} on listings with room to extend, reconfigure or build.

A PACK FOR HOMES WITH POTENTIAL
  • A measured floor plan of the property as it stands
  • One sketch of what it could become, such as an extension or a new layout
  • A clear note that the sketch is an idea and not a planning permission

The pack can sit beside your photographs in the listing, and gives a buyer something definite to discuss at a viewing.

OTHER WAYS WE CAN HELP
  • Drawings and applications for work that was built without the right paperwork, when a buyer's solicitor asks for it
  • Outline planning applications for sites and large gardens
  • Concept and photoreal images of new homes sold from plans

The council decides every application, so we can't promise an outcome, but we will tell you and the seller early what we think is realistic.

HOW WE WORK
  • A fixed fee, agreed in writing before any work starts
  • We can invoice your business or the seller directly
  • One point of contact for you, the seller and the buyer

If you have a listing in mind, reply with the address or a link to it. We will send a fixed quote within two working days. ${TM_MORE}`,
    follow: "floor plan and sketch packs for homes with potential", send: "the address or a link to the listing" },

  showroom: {
    label: "Kitchen and bathroom showrooms", types: ["Kitchen or bathroom showroom"],
    subject: "When a new kitchen needs a bigger room",
    body: `When a new kitchen needs a bigger room, we can take on the drawings and the planning application. ${TM_WHO} We would like to support {biz} when a customer's plans go beyond the space they have.

WHEN A CUSTOMER NEEDS MORE SPACE, WE PROVIDE
  • A measured survey of the existing house
  • Layout options for the extension, with your kitchen or bathroom planned in from the start
  • Existing and proposed plans, elevations and sections
  • The planning application or Certificate of Lawfulness, followed through to a decision

WHEN THE ROOM IS STAYING THE SAME
  • Layout plans for moving a kitchen or bathroom, or opening rooms up
  • Lighting and M&E (mechanical and electrical) plans, so the electrician and plumber know where everything goes before your units arrive
  • Concept and photoreal images to present with your quote

${TM_POSITIONS}

You keep the sale. We design around the products your customer chooses from you.

${TM_HOW}

${TM_BOTH("a kitchen or bathroom")}

If a customer is thinking about an extension, reply with a short outline of the room and what they would like. We will send a fixed quote within two working days. ${TM_MORE}`,
    follow: "extension drawings for customers who need a bigger room", send: "a short outline of the room and what your customer would like" },

  windows: {
    label: "Window, door and glazing firms", types: ["Windows and doors"],
    subject: "Drawings when new glazing is part of a bigger project",
    body: `When new windows or doors are part of an extension, we can take on the drawings and the planning application. ${TM_WHO} We would like to support {biz} when a customer's plans go beyond replacing what is there.

WHAT WE CAN PROVIDE
  • A measured survey of the existing house
  • Existing and proposed plans, elevations and sections, with the openings drawn to size
  • The planning application or Certificate of Lawfulness, followed through to a decision
  • Images that show a customer how larger glazing would change the room

Sizes on our drawings are for planning and pricing. You would still measure on site before you order.

If an opening is being made wider, we will tell the customer early that a structural engineer is needed. Homes in a conservation area and listed buildings can have extra rules on windows and doors, and we can check what applies before anyone orders.

${TM_HOW}

${TM_BOTH("new windows or doors")}

If a customer is thinking about an extension or larger openings, reply with a short outline of the work. We will send a fixed quote within two working days. ${TM_MORE}`,
    follow: "drawings for customers planning extensions and larger openings", send: "a short outline of the work" },

  engineer: {
    label: "Structural engineers", types: ["Structural engineer"],
    subject: "Working together on homes in the North West",
    body: `Extensions and new homes need structural design once planning is in place, and we would like to know a local engineer we can recommend. ${TM_WHO} We are writing to ask whether {biz} would be interested in working together.

WHAT OUR PROJECTS WILL NEED
  • Structural design for extensions, new homes and wall removals
  • Early advice where the structure affects the layout
  • A clear fee we can pass to the client, who would appoint you directly

WHAT WE CAN DO FOR YOUR CLIENTS
  • Measured surveys and existing drawings, where a client has none
  • Planning drawings and applications for extensions and new homes
  • CAD files on request, ready for your structural design

We are a growing studio, so we would rather build a steady working relationship than promise a volume of work. There are no referral fees either way, and we would only share your details with clients once you have agreed.

If this is of interest, reply with the type of work you take on, the area you cover and how you usually charge for a house extension. If you have a client who needs drawings now, send us a short outline and we will quote within two working days. ${TM_MORE}`,
    follow: "working with a local structural engineer", send: "the type of work you take on and the area you cover" },

  trades: {
    label: "Other trades and suppliers", types: ["Joiner","Electrician","Plumber or heating","Roofer","Plasterer or tiler","Landscape designer","Supplier","Other trade"],
    subject: "Clear drawings for your customers' projects",
    body: `When a customer's project needs drawings, we can prepare them, so everyone on the job prices and works from the same plan. ${TM_WHO} We would like to support {biz} on renovations, extensions and new homes.

DRAWINGS TO PRICE AND WORK FROM
  • Measured surveys and existing floor plans
  • Layout plans, drawn to scale with dimensions
  • Lighting and M&E (mechanical and electrical) plans: the positions of lights, switches, sockets, radiators, extractor fans and alarms

${TM_POSITIONS}

WHEN PLANNING IS NEEDED
  • Planning drawings and applications for extensions, alterations and new homes
  • Certificates of Lawfulness, and applications for work built without the right paperwork

${TM_HOW}

${TM_BOTH("a tradesperson or supplier")}

If a customer needs drawings, reply with a short outline of the work. We will send a fixed quote within two working days. ${TM_MORE}`,
    follow: "survey, layout and planning drawings for your customers", send: "a short outline of the work" },

  property: {
    label: "Solicitors, brokers and surveyors", types: ["Solicitor","Mortgage broker","Surveyor"],
    subject: "Drawings when a property's paperwork is missing",
    body: `When a sale or a mortgage is held up because building work has no paperwork, we can prepare the drawings and the application to the council. ${TM_WHO} We would like to be a studio {biz} can point clients to.

HOW WE CAN HELP YOUR CLIENTS
  • Measured surveys and drawings of the property as it stands
  • Certificates of Lawfulness for work that did not need planning permission, or that has been in place long enough
  • Planning applications for work already built
  • Planning drawings for extensions and new homes

The council decides every application, so we can't promise an outcome or a date. We will tell your client early which route applies and what we think is realistic. Building Control approval is a separate process, and we will say when it is needed as well.

HOW WE WORK
  • A fixed fee, agreed in writing with your client before any work starts
  • One point of contact from the first visit to the council's decision
  • No referral fees either way

If a client needs help, reply with the address and what is missing. We will send a fixed quote within two working days. ${TM_MORE}`,
    follow: "drawings for clients whose property is missing paperwork", send: "the address and what is missing" },

  general: {
    label: "Any other business", types: ["Other"],
    subject: "Drawings and planning applications for your customers",
    body: `When one of your customers is planning an extension, a renovation or a new home, we can prepare the drawings. ${TM_WHO} We would like to introduce our services to {biz}.

WHAT WE PROVIDE
  • Measured surveys and existing floor plans
  • Concept design and layout options
  • Planning drawings, with the application followed through to a decision
  • Layout, lighting and M&E (mechanical and electrical) plans for the inside of a home
  • Concept and photoreal images

${TM_POSITIONS}

${TM_HOW}

If a customer needs drawings, reply with a short outline of the work. We will send a fixed quote within two working days. ${TM_MORE}`,
    follow: "drawings and planning applications for your customers", send: "a short outline of the work" }
};

/* Which version a contact gets. Glazing firms are often saved as showrooms, so their name and description are checked too. */
function tmKind(c){
  const k = Object.keys(TRADE_MAIL).find(k=>TRADE_MAIL[k].types.includes(c.type)) || "general";
  const t = `${c.business||""} ${c.blurb||""}`;
  return k==="showroom" && /window|glaz|\bdoors?\b/i.test(t) && !/kitchen|bathroom/i.test(t) ? "windows" : k;
}
/* "K2 Design Ltd (structural & civil)" -> "K2 Design" */
const tmBiz = c => String(c.business||"").replace(/\s*\([^)]*\)/g,"").replace(/[\s,]+(ltd|limited|llp)\.?$/i,"").replace(/\s+/g," ").trim();
const tmHi = c => (c.name||"").trim() ? sdGreet(c.name) : tmBiz(c) ? `Dear ${tmBiz(c)} team,` : "Hello,";
const tmFill = (t, c) => t.split("{biz}").join(tmBiz(c) || "your business");
function tradeIntro(c, sign, kind){
  const m = TRADE_MAIL[kind || tmKind(c)];
  return {subject: m.subject, body: `${tmHi(c)}\n\n${tmFill(m.body, c)}\n\n${sign}\n\n${TM_OUT}`};
}
function tradeFollow(c, sign, kind){
  const k = kind || tmKind(c), m = TRADE_MAIL[k];
  const offer = k==="engineer"
    ? `If you would like to work together, reply with ${m.send}. We will then arrange an introduction.`
    : `If you have a project at an early stage, we would be glad to quote for it. Reply with ${m.send}. Within two working days, we will send a fixed fee and a clear list of what it includes. There is no obligation to go ahead.`;
  return {subject: `Re: ${m.subject}`, body: `${tmHi(c)}\n\nWe wrote recently to introduce Studio Dúchas. Our email was about ${m.follow}.\n\n${offer}\n\n${TM_MORE}\n\nIf this is not of interest, there is no need to reply, and we will not follow up again.\n\n${sign}`};
}
