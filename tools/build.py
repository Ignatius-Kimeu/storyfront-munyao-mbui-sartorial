"""Generate the Munyao Mbui Sartorial preview pages into the repo root.  Run: python tools/build.py"""
import html as H, time, urllib.parse as up
V = str(int(time.time()))
R = "C:/Users/USER/dev/munyao-mbui/"
BASE = "https://ignatius-kimeu.github.io/storyfront-munyao-mbui-sartorial/"
WA = "254728687364"
WA_HI = "https://wa.me/" + WA + "?text=" + up.quote("Hello Munyao Mbui Sartorial, I'd like to ask about a fitting.")
TEL = "tel:+254728687364"
MAPS = "https://www.google.com/maps/search/?api=1&query=-1.2833518,36.8246875"
REVIEW = "https://www.google.com/maps/search/?api=1&query=Munyao+Mbui+Sartorial+Beaver+House+Nairobi"
WA_SVG = '<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M12 2a10 10 0 0 0-8.6 15.1L2 22l5-1.3A10 10 0 1 0 12 2zm4.5 12.1c-.2-.1-1.5-.7-1.7-.8s-.4-.1-.6.1-.7.8-.8 1-.3.2-.5.1a6.7 6.7 0 0 1-3.3-2.9c-.3-.4.3-.4.8-1.4.1-.2 0-.3 0-.5l-.8-1.8c-.2-.5-.4-.4-.6-.4h-.5a1 1 0 0 0-.7.3 3 3 0 0 0-.9 2.2 5.2 5.2 0 0 0 1.1 2.8 11.8 11.8 0 0 0 4.5 4c1.7.7 2.3.8 3.1.7a2.6 2.6 0 0 0 1.7-1.2 2.1 2.1 0 0 0 .1-1.2c-.1-.1-.2-.2-.5-.3z"/></svg>'
BAG = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M6 8h12l-1 12H7z"/><path d="M9 8V6a3 3 0 0 1 6 0v2"/></svg>'
PAGES = [("index.html", "Home"), ("services.html", "Services"), ("fabrics.html", "Fabrics"), ("gallery.html", "Gallery"), ("about.html", "About"), ("contact.html", "Contact")]
P = lambda n, w=1280: f"assets/img/p/{n}-{w}.webp"

FABRIC_SOURCES = [  # shown on fabrics.html (CC-BY / CC-BY-SA need credit)
    ("Navy Chalk Stripe", "“Pinstripe” by Kaushik Gopal", "CC BY 2.0", "https://commons.wikimedia.org/wiki/File:Pinstripe.jpg"),
    ("Prince of Wales Check", "“Glen Plaid aka Prince of Wales check pattern” by Garik 11", "CC BY-SA 3.0", "https://commons.wikimedia.org/wiki/File:Glen_Plaid_aka_Prince_of_Wales_check_pattern.JPG"),
    ("Donegal Herringbone Tweed", "“Donegal Tweed” by Toxophilus", "CC BY-SA 4.0", "https://commons.wikimedia.org/wiki/File:Donegal_Tweed.JPG"),
    ("Brown Herringbone Tweed", "“Harris tweed” by PKM", "Public domain", "https://commons.wikimedia.org/wiki/File:Harris_tweed.jpg"),
    ("Navy Fine Stripe", "Rogers Peet fabric sample, Missouri Historical Society", "No known restrictions", "https://commons.wikimedia.org/wiki/File:Sample_Swatch_of_Fabric_From_Rogers_Peet_Company_Sent_to_Charles_A._Lindbergh_-_DPLA_-_2c86ceeb832c310ab4d346a7c55a901d_(page_4).jpg"),
    ("Blue Wax Print, Mudcloth-Style Print", "“Wax print” by M nunoo", "CC BY-SA 3.0", "https://commons.wikimedia.org/wiki/File:Wax_print.jpeg"),
    ("Citrus Ankara", "“Ankara fabrics” by Lyndadelz", "CC BY-SA 4.0", "https://commons.wikimedia.org/wiki/File:Ankara_fabrics.jpg"),
    ("Herringbone, plain, linen, velvet, jacquard, satin and poplin swatches", "Fabric scans from Poly Haven (colourways by us)", "CC0", "https://polyhaven.com/textures/fabric"),
]

def head(title, desc, file):
    t, d = H.escape(title, quote=True), H.escape(desc, quote=True)
    return f"""<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{t}</title><meta name="description" content="{d}"><meta name="theme-color" content="#0A0A0A"><meta name="robots" content="noindex,nofollow">
<meta property="og:type" content="website"><meta property="og:site_name" content="Munyao Mbui Sartorial"><meta property="og:title" content="{t}"><meta property="og:description" content="{d}">
<meta property="og:image" content="{BASE}assets/img/og-card.jpg"><meta property="og:image:secure_url" content="{BASE}assets/img/og-card.jpg"><meta property="og:image:type" content="image/jpeg"><meta property="og:image:width" content="1200"><meta property="og:image:height" content="630"><meta property="og:url" content="{BASE}{'' if file == 'index.html' else file}">
<meta name="twitter:card" content="summary_large_image"><meta name="twitter:image" content="{BASE}assets/img/og-card.jpg">
<link rel="icon" href="assets/img/favicon-32.png"><link rel="apple-touch-icon" href="assets/img/favicon-180.png">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Cinzel:wght@500;600&family=Cormorant+Garamond:ital,wght@0,500;0,600;1,500&family=Jost:wght@300;400;500&display=swap" rel="stylesheet">
<link rel="stylesheet" href="assets/css/style.css?v={V}"></head><body><a class="skip" href="#main">Skip to content</a>"""

def header(file):
    ON = ' class="on" aria-current="page"'
    nav = "".join(f'<a href="{f}"{ON if f == file else ""}>{l}</a>' for f, l in PAGES)
    return f"""<header class="hdr"><div class="wrap"><a class="brand" href="index.html" aria-label="Munyao Mbui Sartorial home"><img src="assets/img/mark-96.png" alt="" width="46" height="34"><span><b>MUNYAO MBUI SARTORIAL</b><small>Elegance · Edge · Class</small></span></a>
<nav class="nav" aria-label="Main">{nav}</nav>
<a class="tray" href="order.html" aria-label="Your order">{BAG}<span class="lbl">My order</span><span class="ct">0</span></a>
<button class="burger" aria-label="Menu" aria-expanded="false"><span></span><span></span><span></span></button></div></header><main id="main">"""

def hero(img, eyebrow, h1, p, ctas, sub=True, pos="center 25%", extra=""):
    return f"""<section class="hero{' sub' if sub else ''}"><div class="amb" style="background-image:url('{P(img, 480)}')"></div>
<img class="ph" src="{P(img)}" srcset="{P(img, 800)} 800w, {P(img)} 1280w" sizes="(max-width:800px) 100vw, 62vw" alt="" fetchpriority="high" style="--pos:{pos}">
<div class="wrap"><div class="in"><span class="eyebrow">{eyebrow}</span><h1>{h1}</h1><p>{p}</p><div class="cta">{ctas}</div>{extra}</div></div></section>"""

BTN_ORDER = '<a class="btn btn-p" href="order.html">Book a fitting</a>'
BTN_WA = f'<a class="btn btn-o" href="{WA_HI}" target="_blank" rel="noopener">{WA_SVG} WhatsApp</a>'
BTN_FAB = '<a class="btn btn-o" href="fabrics.html">Choose your fabric</a>'

def band(h2, p, ctas=None):
    return f"""<section class="band"><div class="wrap"><span class="eyebrow">Book a fitting</span><h2 class="rv">{h2}</h2><p class="lede rv">{p}</p><div class="cta rv">{ctas or BTN_ORDER + BTN_WA}</div></div></section>"""

def footer(scripts=("main",)):
    links = "".join(f'<a href="{f}">{l}</a>' for f, l in PAGES) + '<a href="order.html">Book a fitting</a>'
    js = "".join(f'<script src="assets/js/{s}.js?v={V}"></script>' for s in ("data",) + tuple(scripts))
    return f"""</main><footer class="ftr"><div class="wrap"><div class="cols"><div><div class="lg"><img src="assets/img/logo-round.png" alt="Munyao Mbui Sartorial logo" loading="lazy" width="84" height="84"></div>
<p class="tagl">Elegance · Edge · Class</p><p style="max-width:36ch">Bespoke, made-to-measure tailoring from a first-floor workshop on Tom Mboya Street. Nine years, grown on referrals.</p></div>
<div><h4>Explore</h4>{links}</div>
<div><h4>Visit</h4><p>1st Floor, Room 5<br>Beaver House, Tom Mboya Street<br>Nairobi CBD</p><p>Mon–Sat 8:00am–8:00pm<br>Sunday closed</p><a href="{MAPS}" target="_blank" rel="noopener">Get directions →</a></div>
<div><h4>Talk to us</h4><a href="{WA_HI}" target="_blank" rel="noopener">WhatsApp 0728 687 364</a><a href="{TEL}">Call 0728 687 364</a><a href="{REVIEW}" target="_blank" rel="noopener">Leave us a Google review</a></div></div>
<div class="bot"><span>© <span data-y>2026</span> Munyao Mbui Sartorial · Nairobi, Kenya</span><span>Preview by Storyfront</span></div></div></footer>
<a class="wa" href="{WA_HI}" target="_blank" rel="noopener" aria-label="Chat with Munyao Mbui Sartorial on WhatsApp">{WA_SVG}</a>{js}</body></html>"""

REVIEWS = [
    ("Very timely. These are the only very honest tailors in town. Workmanship 10/10. Would highly recommend, especially if you want international standards.", "Google review"),
    ("Munyao gives you a personal touch. He’s a dope designer who doesn’t stop to engage his clients till they get what their hearts desire.", "Google review"),
    ("Fixed my shirts perfectly. Very responsive, honest, friendly, affordable and quick, and there’s a rider if you don’t want to come into the city centre.", "Google review"),
]
revs = "".join(f'<figure class="rev rv"><div class="stars" aria-label="5 stars">★★★★★</div><blockquote>“{q}”</blockquote><figcaption>{c}</figcaption></figure>' for q, c in REVIEWS)

STEPS = """<ol class="steps">
<li class="rv"><b>Choose</b><span>Pick fabrics and what you need on this site, or just tell us the occasion.</span></li>
<li class="rv"><b>Send on WhatsApp</b><span>Your choices arrive as one message. We reply with timing and a price.</span></li>
<li class="rv"><b>Get measured</b><span>At the workshop on Tom Mboya Street, or at your location if you can’t come in.</span></li>
<li class="rv"><b>Fit &amp; collect</b><span>Fittings until it’s right, delivered in time. We tell you upfront if a date is too tight.</span></li></ol>"""

pages = {}

# ---------- home ----------
pages["index.html"] = head("Munyao Mbui Sartorial | Bespoke suits & made-to-measure tailoring, Nairobi", "Bespoke suits, wedding outfits, African attire and corporate uniforms, made to measure on Tom Mboya Street, Nairobi. Choose your fabric and book a fitting on WhatsApp.", "index.html") + header("index.html") + hero(
    "mm-14", "Bespoke tailoring · Nairobi CBD", "Made to measure.<br><em>Ready in time.</em>",
    "Bespoke suits, wedding outfits and African attire, cut to your measurements by Peter Munyao and delivered when we said we would.",
    BTN_ORDER + BTN_FAB, sub=False, pos="center 0%",
    extra='<div class="proof"><span><span class="stars">★★★★★</span> <b>5.0</b> on Google</span><span><b>9 years</b> of tailoring</span><span>Grown on <b>referrals</b></span></div>') + f"""
<section><div class="wrap"><div class="promise rv"><div><b>In time</b><span>Not just on time. We say upfront if a date is too tight.</span></div><div><b>Your pattern</b><span>Every piece cut from your own measurements.</span></div><div><b>We come to you</b><span>Measurements at your location if you can’t come in.</span></div><div><b>Honest prices</b><span>A clear quote before we cut a single thread.</span></div></div></div></section>
<section class="dark2 glow"><div class="wrap"><div class="hd"><div><span class="eyebrow">What we make</span><h2 class="rv">Dressed for the days <em>that matter</em></h2></div><a class="more" href="services.html">All services →</a></div>
<div class="tiles" data-svc-tiles="bespoke,wedding,african,ladies,corporate,styling"></div></div></section>
<section><div class="wrap"><div class="hd"><div><span class="eyebrow">The fabric book</span><h2 class="rv">Start with <em>the cloth</em></h2><p class="lede rv">Add the fabrics you like to your order, tell us what to make, and send it to us on WhatsApp.</p></div><a class="more" href="fabrics.html">See all fabrics →</a></div>
<div class="fgrid" data-fabrics="navy-chalk-stripe,charcoal-herringbone,prince-of-wales-check,midnight-velvet"></div></div></section>
<section class="light"><div class="wrap"><div class="center"><span class="eyebrow">How it works</span><h2 class="rv">From first message to <em>final fitting</em></h2></div><div style="margin-top:46px">{STEPS}</div></div></section>
<section class="dark2"><div class="wrap"><div class="hd"><div><span class="eyebrow">Recent work</span><h2 class="rv">From the <em>workshop</em></h2></div><a class="more" href="gallery.html">Full gallery →</a></div><div class="gal" data-gallery="6"></div></div></section>
<section><div class="wrap"><div class="center" style="margin-bottom:46px"><span class="eyebrow">In their words</span><h2 class="rv">What clients <em>tell Google</em></h2></div><div class="revs">{revs}</div>
<p class="center" style="margin-top:34px"><a class="more" href="{REVIEW}" target="_blank" rel="noopener">Leave us a review on Google →</a></p></div></section>
""" + band("Your next suit starts <em>with a message</em>", "Choose your fabric and send your order on WhatsApp. We reply with timing and a price, then book your measurements.") + footer()

# ---------- services ----------
pages["services.html"] = head("Services | Munyao Mbui Sartorial", "Bespoke suits, wedding and ceremony outfits, African attire, ladies’ wear, corporate uniforms, chef and workwear, leather goods and styling.", "services.html") + header("services.html") + hero(
    "mm-06", "Anything to do with fabric", "Our <em>services</em>",
    "Custom, made-to-measure tailoring is what we do best. Tap <b>Add to order</b> on anything you need, then send it all to us on WhatsApp.",
    BTN_ORDER + BTN_FAB, pos="center 40%") + f"""
<section><div class="wrap"><div class="svcs" data-services></div>
<p class="note">Prices depend on the fabric and the finish, so we quote each order. Our riders deliver finished accessories across Nairobi; measurements for suits and outfits are taken at the workshop or at your location.</p></div></section>
<section class="light"><div class="wrap"><div class="center"><span class="eyebrow">How it works</span><h2 class="rv">Simple, <em>start to finish</em></h2></div><div style="margin-top:46px">{STEPS}</div></div></section>
""" + band("Not sure what you need?", "Tell us the occasion and the date. We’ll suggest the cut and the cloth.") + footer()

# ---------- fabrics ----------
cred = "".join(f'<li><b>{n}</b>: {who}, <a href="{u}" target="_blank" rel="noopener">{lic}</a></li>' for n, who, lic, u in FABRIC_SOURCES)
pages["fabrics.html"] = head("Fabrics | Munyao Mbui Sartorial", "Browse suiting, tweed and check, linen, evening, shirting and African print fabrics. Add the ones you like to your order and send it on WhatsApp.", "fabrics.html") + header("fabrics.html") + hero(
    "mm-12", "Choose your cloth", "The <em>fabric</em> book",
    "Browse the cloth, tap <b>Add to order</b> on the ones you like, and tell us what to make. Your choices go to us on WhatsApp in one message.",
    '<a class="btn btn-p" href="#all">Browse fabrics</a><a class="btn btn-o" href="order.html">View my order</a>', pos="center 30%") + f"""
<section id="all"><div class="wrap"><span class="eyebrow">{len(__import__('re').findall('id:', open(R + 'assets/js/data.js', encoding='utf-8').read().split('window.FCATS')[0]))} fabrics</span><h2 class="rv">Find your <em>cloth</em></h2>
<p class="lede rv">Suiting for the office, tweed for character, linen for the heat, and prints for the celebration. Not sure? Add a few and we’ll advise.</p>
<div class="fcats" data-fcats role="group" aria-label="Filter fabrics" style="margin-top:34px"></div>
<div class="fgrid" data-fabrics></div>
<p class="note">These are sample fabrics to help you choose. Stock changes often, so ask us for the current fabric book on WhatsApp, or bring your own cloth.</p>
<details class="credits"><summary>Fabric photo credits</summary><ul>{cred}</ul></details></div></section>
""" + band("Found your fabric?", "Send your choices and we’ll reply with the timing and a price.", '<a class="btn btn-p" href="order.html">Review my order</a>' + BTN_WA) + footer()

# ---------- gallery ----------
gc = "".join(f'<button type="button" data-c="{k}" class="{"on" if i == 0 else ""}" aria-pressed="{"true" if i == 0 else "false"}">{l}</button>' for i, (k, l) in enumerate([("all", "All"), ("suits", "Suits"), ("weddings", "Weddings"), ("ladies", "Ladies"), ("atelier", "Workshop")]))
pages["gallery.html"] = head("Gallery | Munyao Mbui Sartorial", "Suits, wedding parties, African attire and ladies’ wear made by Munyao Mbui Sartorial.", "gallery.html") + header("gallery.html") + hero(
    "mm-04", "Real clients · Real fittings", "The <em>gallery</em>",
    "Every photo here is our own work: suits, wedding parties, ceremonies and gowns, made to measure in Nairobi.",
    BTN_ORDER + BTN_WA, pos="center 45%") + f"""
<section><div class="wrap"><div class="gcats" data-gcats role="group" aria-label="Filter photos">{gc}</div><div class="gal" data-gallery></div></div></section>
""" + band("Want to be <em>next</em>?", "Book a fitting and let’s make something worth photographing.") + footer()

# ---------- about ----------
pages["about.html"] = head("About | Munyao Mbui Sartorial", "Peter Munyao has run Munyao Mbui Sartorial for nine years, growing entirely through referrals by delivering in time.", "about.html") + header("about.html") + hero(
    "mm-01", "Elegance · Edge · Class", "About <em>the house</em>",
    "Nine years of made-to-measure tailoring on Tom Mboya Street, built on one promise: honest work, delivered in time.",
    BTN_ORDER + BTN_WA, pos="center 35%") + f"""
<section><div class="wrap split"><div class="ph rv"><img src="{P('mm-11', 800)}" srcset="{P('mm-11', 800)} 800w, {P('mm-11')} 1280w" sizes="(max-width:800px) 92vw, 560px" alt="Two clients in made-to-measure pinstripe suits" loading="lazy"></div>
<div><span class="eyebrow">Peter Munyao, founder</span><h2 class="rv">Tailoring that <em>keeps its word</em></h2>
<p class="rv">Ask anyone who has waited on a tailor before an event and they’ll tell you the same story: the suit wasn’t ready. Munyao Mbui Sartorial was built to be the opposite. We deliver in time, not just on time.</p>
<p class="rv">Peter Munyao has run the house for nine years, and it has grown entirely through referrals. Before taking an order he tells you honestly whether your date is doable. Then every piece is measured, cut and finished to your pattern.</p>
<p class="rv">Our clients are mostly corporate, but we make anything to do with fabric: bespoke suits, wedding parties, African attire, ladies’ wear, chef jackets and aprons, lab coats and uniforms.</p>
<a class="btn btn-p rv" href="order.html" style="margin-top:10px">Book a fitting</a></div></div></section>
<section class="light"><div class="wrap"><div class="promise rv" style="background:rgba(27,24,19,.12);border-color:rgba(27,24,19,.12)">
<div style="background:var(--ivory)"><b style="color:var(--g4)">9 years</b><span style="color:#5B5447">of made-to-measure tailoring in Nairobi CBD</span></div>
<div style="background:var(--ivory)"><b style="color:var(--g4)">5.0 ★</b><span style="color:#5B5447">rating from clients on Google</span></div>
<div style="background:var(--ivory)"><b style="color:var(--g4)">Referrals</b><span style="color:#5B5447">how almost every client finds us</span></div>
<div style="background:var(--ivory)"><b style="color:var(--g4)">In time</b><span style="color:#5B5447">the promise we are known for</span></div></div></div></section>
<section><div class="wrap"><div class="revs">{revs}</div></div></section>
""" + band("Let’s make <em>yours</em>", "Choose your fabric, tell us the occasion, and we’ll take it from there.") + footer()

# ---------- contact ----------
pages["contact.html"] = head("Contact | Munyao Mbui Sartorial", "1st Floor, Room 5, Beaver House, Tom Mboya Street, Nairobi CBD. Open Monday to Saturday, 8am to 8pm. WhatsApp 0728 687 364.", "contact.html") + header("contact.html") + hero(
    "mm-11", "Book ahead", "Get in <em>touch</em>",
    "WhatsApp is the fastest way to reach us. Fittings are by appointment at the workshop, or we can measure you at your location.",
    BTN_ORDER + BTN_WA, pos="center 35%") + f"""
<section><div class="wrap"><div class="info rv">
<div><h4>WhatsApp</h4><p><a href="{WA_HI}" target="_blank" rel="noopener">0728 687 364</a></p></div>
<div><h4>Call</h4><p><a href="{TEL}">0728 687 364</a></p></div>
<div><h4>Workshop</h4><p>1st Floor, Room 5, Beaver House<br>Tom Mboya Street, Nairobi CBD</p></div>
<div><h4>Hours</h4><p>Mon–Sat 8:00am–8:00pm<br>Sunday closed</p></div></div>
<div class="map rv"><iframe src="https://maps.google.com/maps?q=-1.2833518,36.8246875&amp;z=16&amp;output=embed" title="Map to Beaver House, Tom Mboya Street" loading="lazy" referrerpolicy="no-referrer-when-downgrade"></iframe></div>
<p class="center" style="margin-top:26px"><a class="more" href="{MAPS}" target="_blank" rel="noopener">Open in Google Maps →</a> &nbsp; <a class="more" href="{REVIEW}" target="_blank" rel="noopener">Leave us a Google review →</a></p></div></section>
""" + band("Ready when <em>you</em> are", "Pick your fabrics and send your order, or just say hello on WhatsApp.") + footer()

# ---------- order ----------
OCC = ["Office / corporate", "Wedding (groom)", "Wedding party", "Ruracio / traditional", "Graduation", "Birthday / shoot", "Event / party", "Staff uniforms", "Everyday wear", "Other"]
pages["order.html"] = head("Book a fitting | Munyao Mbui Sartorial", "Choose fabrics and services, add your details, and send your order to Munyao Mbui Sartorial on WhatsApp.", "order.html") + header("order.html") + hero(
    "mm-09", "Book a fitting", "Your <em>order</em>",
    "Pick your fabrics and services, add a few details, and send it to us on WhatsApp in one message. We’ll reply with timing and a price.",
    '<a class="btn btn-p" href="#q">Start my order</a>', pos="center 25%") + f"""
<section id="q"><div class="wrap qgrid">
<div class="panel rv"><h3>1 · Choose</h3><div class="tabs" role="tablist"><button type="button" role="tab" data-t="fabric" class="on" aria-selected="true">Fabrics</button><button type="button" role="tab" data-t="service" aria-selected="false">Services</button></div><div id="pick"></div></div>
<form class="panel sticky rv" id="oform" novalidate><h3>2 · Your order <span class="ct" id="n">0</span></h3><div id="list"></div>
<fieldset class="fs"><legend>About you</legend>
<div class="fld"><label for="nm">Your name</label><input id="nm" autocomplete="name" required></div>
<div class="row2"><div class="fld"><label for="occ">Occasion</label><select id="occ"><option value="">Choose…</option>{''.join(f'<option>{o}</option>' for o in OCC)}</select></div>
<div class="fld"><label for="ppl">People to dress</label><input id="ppl" type="number" min="1" max="200" inputmode="numeric" placeholder="1"></div></div>
<div class="fld"><label for="need">Needed by</label><input id="need" type="date"></div></fieldset>
<fieldset class="fs"><legend>Measurements</legend>
<div class="radios"><label><input type="radio" name="where" value="ws" checked><span>At the workshop<small>Beaver House, Tom Mboya St</small></span></label><label><input type="radio" name="where" value="loc"><span>At my location<small>For when you can’t come in</small></span></label></div>
<div class="fld" id="areaWrap" hidden><label for="area">Your area or office</label><input id="area" placeholder="e.g. Upper Hill, Westlands"></div>
<div class="row2"><div class="fld"><label for="fit">Preferred day</label><input id="fit" type="date"></div>
<div class="fld"><label for="time">Preferred time</label><select id="time"><option value="">Any time</option><option>Morning (8–12)</option><option>Afternoon (12–4)</option><option>Evening (4–8)</option></select></div></div></fieldset>
<div class="fld"><label for="notes">Anything else? (style, colours, budget)</label><textarea id="notes" rows="3" placeholder="e.g. double-breasted, slim trousers, matching bow ties for 6 groomsmen"></textarea></div>
<button class="btn btn-p send" id="send" type="submit">{WA_SVG} Send on WhatsApp</button>
<p class="fine">Opens WhatsApp with your order typed out. Nothing is sent until you press send there.</p></form>
</div></section>""" + footer(("main", "order"))

for f, html in pages.items():
    open(R + f, "w", encoding="utf-8").write(html)
print("built", len(pages), "pages")
