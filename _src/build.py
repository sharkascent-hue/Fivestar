#!/usr/bin/env python3
"""Builds the Outer City Roofing static site into the repository root.

Run from anywhere:  python3 _src/build.py
Edit the data below (services, photos, contact details) and rebuild.
"""
import hashlib, html, json, os, re

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))) + '/'
SITE = 'https://5starhomeimprovements.ie'          # live address, no trailing slash
NAME = 'Outer City Roofing'
PHONE = '085 118 4881'
PHONE_INTL = '+353851184881'
EMAIL = 'Outercityroofing@gmail.com'
WA = '353851184881'
FORM_KEY = '20744ac7-7cdc-4171-ad32-ed36fd6c3110'  # Web3Forms (recipient is set in the Web3Forms dashboard)
AREAS = ['Dublin City', 'North Dublin', 'South Dublin', 'West Dublin', 'Fingal', 'Swords', 'Malahide', 'Blanchardstown',
         'Lucan', 'Clondalkin', 'Tallaght', 'Dún Laoghaire', 'Kildare', 'Meath', 'Wicklow']

# ---------------------------------------------------------------- services
# slug, title, short, icon, hero photo, card bullets, intro, includes, signs, callout(title, text), gallery photos, faqs
SERVICES = [
    dict(slug='roof-repairs', title='Roof Repairs', icon='i-repair', photo='roof-house-2storey',
         short='Leaks, slipped or broken tiles, storm damage and rotten timbers, found and fixed properly.',
         bullets=['Leak detection & repair', 'Slipped & broken tiles', 'Storm damage', 'Rotten timbers replaced'],
         intro="A small leak can do a lot of damage before you notice it. We find where the water is getting in, fix the cause rather than the symptom, and replace any rotten timber or wet insulation we find on the way. Every repair is quoted before we start.",
         includes=['Leak tracing and repair', 'Replacing slipped, cracked or missing tiles and slates', 'Ridge and hip re-bedding or dry-fix', 'Rotten rafters, battens and boards replaced',
                   'Valley and flashing repairs', 'Storm and wind damage repairs', 'Wet insulation removed and replaced', 'Photos of the problem before and after'],
         signs=['Damp patches or stains on ceilings', 'Tiles or slates on the ground', 'Daylight visible in the attic', 'Sagging roof line or ridge', 'Moss pushing tiles up', 'Water running down the wall after rain'],
         callout=('Storm damage?', "After high winds, call or WhatsApp us photos of the damage. We'll make the roof safe and watertight first, then quote for the full repair."),
         gallery=['repair-slates', 'rot-rafter', 'repair-insulation', 'rot-timber'],
         faqs=[('How quickly can you come out?', "Call or WhatsApp us. For active leaks and storm damage we'll get to you as quickly as we can to make the roof watertight."),
               ('Will you tell me if it can be repaired instead of replaced?', "Yes. If a repair will do the job, we'll say so. We only recommend a new roof when the roof is past repairing."),
               ('Can I send photos first?', 'Yes. WhatsApp us photos of the problem and we can often give you an idea of the work before we visit.')]),
    dict(slug='new-roofs', title='New Roofs & Re-Roofing', icon='i-roof', photo='re-roof-bungalow',
         short='Complete new roofs and re-roofs for houses, bungalows and extensions, start to finish.',
         bullets=['Full strip & re-roof', 'Extensions & new builds', 'Tiles & slates', 'Felt, battens & ventilation'],
         intro="When a roof is past repairing, we strip it back and build it again properly: new felt, battens, tiles or slates, ridges, valleys and roofline. We also roof extensions and new builds from the timber up.",
         includes=['Strip and dispose of the old roof', 'New breathable membrane and treated battens', 'Concrete tiles, natural or fibre-cement slate', 'Dry-fix ridge and verge systems',
                   'Lead or GRP valleys and new flashing', 'Roof ventilation', 'New fascia, soffit and gutters if required', 'Full clean-up when the job is done'],
         signs=['The roof is 40+ years old', 'Repeated leaks in different places', 'Lots of cracked or porous tiles', 'Sagging or uneven roof line', 'Old felt crumbling in the attic'],
         callout=('Building an extension?', 'We roof extensions, garages and new builds, pitched or flat, and can match the new roof to your existing one.'),
         gallery=['re-roof-bungalow', 'new-roof-extension', 'roof-glass-gable', 'roof-tiles-valley'],
         faqs=[('How long does a re-roof take?', "Most houses take a few days to a couple of weeks depending on size and weather. We'll give you a time frame with your quote."),
               ('Slate or tile?', "Concrete tiles are hard-wearing and good value; natural slate looks great and lasts a very long time; fibre-cement slate sits in between. We'll talk you through the options."),
               ('Do you take away the old roof?', 'Yes. We strip, remove and dispose of all the old materials and leave the site clean.')]),
    dict(slug='flat-roofs', title='Flat Roofs', icon='i-flat', photo='flat-roof-rubber',
         short='Rubber (EPDM) and felt flat roofs for extensions, garages and dormers, new or repaired.',
         bullets=['Rubber (EPDM) roofs', 'Torch-on felt', 'New decking & insulation', 'Flat roof repairs'],
         intro="Flat roofs fail when they're not built right underneath. We strip back to the joists, replace any rot, lay new decking and insulation, then finish in a one-piece rubber membrane or torch-on felt with proper falls so water runs off.",
         includes=['Strip old flat roof back to the joists', 'Rotten joists and boards replaced', 'New OSB decking and insulation', 'EPDM rubber membrane in one piece',
                   'Torch-on felt systems', 'Upstands, trims and outlets', 'Flat roof repairs and patching', 'Garages, extensions, dormers and porches'],
         signs=['Water pooling on the roof', 'Blisters, cracks or splits in the felt', 'Soft or spongy spots underfoot', 'Damp in the room below', 'Moss or plants growing on it'],
         callout=('Not sure what you have?', "Send us a photo on WhatsApp and we'll tell you whether it's worth repairing or better to replace."),
         gallery=['flat-roof-rubber', 'flat-roof-rubber-2', 'flat-roof-deck', 'flat-roof-joists'],
         faqs=[('Rubber or felt, which is better?', 'EPDM rubber is laid in one piece with no joins and suits most extensions and garages. Felt is a good option too. We will recommend what suits your roof.'),
               ('Can you fix just part of a flat roof?', "Yes, if the rest of the roof is sound. If the decking underneath has rotted, we'll show you and quote to replace it."),
               ('Do you add insulation?', 'We can insulate when we replace a flat roof, which makes the room underneath warmer.')]),
    dict(slug='fascia-soffits-guttering', title='Fascia, Soffits & Guttering', icon='i-gutter', photo='fascia-black',
         short='New uPVC fascia, soffits and gutters, plus gutter cleaning, repairs and soffit lighting.',
         bullets=['uPVC fascia & soffit', 'Seamless & uPVC gutters', 'Gutter cleaning & repairs', 'Soffit LED lighting'],
         intro="Your roofline keeps rainwater away from your walls and stops birds and damp getting into the roof. We replace rotten timber fascia and soffit with low-maintenance uPVC, fit new gutters and downpipes, and can add soffit lights for a clean modern finish.",
         includes=['Remove old timber or uPVC roofline', 'New uPVC fascia and soffit in white, black, grey or wood finish', 'New gutters and downpipes', 'Seamless aluminium gutters',
                   'Gutter cleaning and unblocking', 'Leaking joints and sagging gutters fixed', 'Dry verge systems', 'LED soffit lights'],
         signs=['Rotten or flaking timber fascia', 'Gutters overflowing in heavy rain', 'Water staining down the walls', 'Sagging or leaking gutters', 'Birds nesting in the roofline'],
         callout=('Doing the roof anyway?', 'It makes sense to replace the roofline at the same time as a re-roof, since the scaffolding or access is already there.'),
         gallery=['fascia-black', 'roofline-lights-night', 'soffit-porch', 'fascia-downpipe'],
         faqs=[('What colours are available?', 'White, black, anthracite grey and wood-effect finishes are the most popular.'),
               ('Can you just clean my gutters?', 'Yes. We clear gutters and downpipes and check for leaks while we are up there.'),
               ('Can you add lights to my soffits?', 'Yes, LED soffit lights can be fitted when we install new soffits.')]),
    dict(slug='leadwork-flashing', title='Leadwork, Valleys & Flashing', icon='i-lead', photo='roof-tiles-valley',
         short='Lead and GRP valleys, chimney and wall flashings, and dry verge, so the joins stay watertight.',
         bullets=['Lead valleys', 'Chimney flashing', 'Wall & abutment flashing', 'Dry verge systems'],
         intro="Most roof leaks start where the roof meets something else: a valley, a chimney or a wall. We replace worn or cracked leadwork and flashing so those joins stay watertight for years.",
         includes=['Lead valley repair and replacement', 'GRP valleys', 'Chimney flashing and soakers', 'Wall abutment and step flashing',
                   'Lead-work around roof windows', 'Dry verge and dry ridge systems', 'Re-pointing and sealing joins', 'Leak testing after the work'],
         signs=['Damp around the chimney breast', 'Leaks at the meeting point of two roofs', 'Cracked or lifting lead', 'Missing or loose mortar at the verge', 'Stains on the wall beside the roof'],
         callout=('Leak near the chimney?', 'Chimney leaks are often the flashing, not the chimney itself. We will check before recommending bigger work.'),
         gallery=['roof-tiles-valley', 'new-roof-extension-2', 'roof-gable-end', 'gable-finished'],
         faqs=[('How long does leadwork last?', 'Properly fitted lead can last decades. Problems usually come from old lead that has cracked or been fitted poorly.'),
               ('What is a dry verge?', 'A dry verge replaces the mortar along the edge of the roof with clip-on caps, so there is nothing to crack and fall out.'),
               ('Can you fix just one valley?', 'Yes. We can replace a single valley or flashing without re-roofing.')]),
    dict(slug='roof-cleaning', title='Roof Cleaning & Treatment', icon='i-clean', photo='roof-tiles-house',
         short='Moss removal, roof cleaning and protective treatment to bring tiles back and help them last.',
         bullets=['Moss removal', 'Roof washing', 'Protective treatment', 'Gutters cleared after'],
         intro="Moss holds water against your tiles, lifts them and blocks your gutters. We remove the moss, clean the roof and apply a treatment to slow it coming back, then clear out the gutters so the job is finished properly.",
         includes=['Moss and lichen removal', 'Roof cleaning', 'Biocide treatment to slow regrowth', 'Gutters and downpipes cleared afterwards',
                   'Broken or slipped tiles replaced while we are up', 'Ridge and verge checked', 'Photos of the roof before and after', 'Driveway left clean'],
         signs=['Thick moss on the tiles', 'Moss clogging the gutters', 'Tiles looking dark or stained', 'Tiles lifting at the edges'],
         callout=('Combine it with a roof check', "While we're cleaning the roof we check it over and tell you about anything that needs attention."),
         gallery=['roof-tiles-house', 'roofline-white-house', 're-roof-bungalow-2', 'roof-house-2storey'],
         faqs=[('Will cleaning damage my tiles?', 'We clean carefully to suit the roof, and replace anything already broken.'),
               ('How long until the moss comes back?', 'The treatment slows regrowth considerably. Most roofs only need doing every few years.'),
               ('Do you clean the gutters too?', 'Yes, we clear the gutters and downpipes after cleaning the roof.')]),
]
SVC = {s['slug']: s for s in SERVICES}

GALLERY = [  # file, category, caption
    ('re-roof-bungalow', 'roofs', 'Complete re-roof on a bungalow'),
    ('new-roof-extension', 'roofs', 'New roof on an extension with glazed gable'),
    ('roofline-lights-night', 'roofline', 'New roofline with LED soffit lights'),
    ('flat-roof-rubber', 'flat', 'Rubber (EPDM) flat roof'),
    ('roof-glass-gable', 'roofs', 'Extension roof with feature glass gable'),
    ('fascia-black', 'roofline', 'Black uPVC fascia, soffit and gutter'),
    ('repair-slates', 'repairs', 'Rotten boards found under the slates'),
    ('re-roof-bungalow-2', 'roofs', 'Re-roofed bungalow'),
    ('flat-roof-deck', 'flat', 'New decking laid on a flat roof'),
    ('roof-tiles-valley', 'roofs', 'New tiles and valley where two roofs meet'),
    ('roofline-white-house', 'roofline', 'Roofline with soffit lights'),
    ('rot-rafter', 'repairs', 'Rotten rafter end exposed during repairs'),
    ('flat-roof-rubber-2', 'flat', 'Rubber membrane on a garage roof'),
    ('new-roof-gable', 'roofs', 'New roof and rendered gable'),
    ('soffit-porch', 'roofline', 'Porch roof with new fascia and soffit'),
    ('repair-insulation', 'repairs', 'Wet insulation removed from a leaking roof'),
    ('roof-extension-render', 'roofs', 'New extension roof'),
    ('fascia-downpipe', 'roofline', 'New downpipe and roofline'),
    ('flat-roof-felt', 'flat', 'Felt flat roof'),
    ('roof-gable-end', 'roofs', 'Finished gable end and verge'),
    ('roofline-lights-dusk', 'roofline', 'Soffit lights at dusk'),
    ('repair-roof-frame', 'repairs', 'Roof timbers being replaced'),
    ('roof-bungalow-side', 'roofs', 'New roof on a detached bungalow'),
    ('fascia-replace', 'roofline', 'Old fascia coming off for replacement'),
    ('flat-roof-joists', 'flat', 'Flat roof stripped back to the joists'),
    ('roof-tiles-house', 'roofs', 'Tiled roof on a bungalow'),
    ('roofline-white-house-2', 'roofline', 'White uPVC roofline and soffit lights'),
    ('rot-gutter', 'repairs', 'Rotten timber behind an old gutter'),
    ('gable-finished', 'roofs', 'Gable end finished'),
    ('fascia-fitting', 'roofline', 'Fitting new fascia and soffit'),
    ('roof-house-2storey', 'roofs', 'Two-storey house roof and roofline'),
    ('flat-roof-felt-2', 'flat', 'Felt flat roof finished'),
    ('roofline-lights-night-2', 'roofline', 'Bungalow roofline lit up at night'),
    ('repair-rafters', 'repairs', 'New rafters going in'),
    ('roofline-detail', 'roofline', 'Roofline detail'),
]
GCATS = [('all', 'All'), ('roofs', 'New roofs'), ('flat', 'Flat roofs'), ('roofline', 'Fascia & gutters'), ('repairs', 'Repairs')]
HERO_SLIDES = ['re-roof-bungalow', 'roofline-lights-night', 'roof-glass-gable', 'flat-roof-rubber']

e = html.escape

# ---------------------------------------------------------------- icons
SPRITE = '''<svg width="0" height="0" style="position:absolute" aria-hidden="true"><defs>
<symbol id="i-phone" viewBox="0 0 24 24"><path d="M22 16.9v3a2 2 0 0 1-2.2 2 19.8 19.8 0 0 1-8.6-3.1 19.5 19.5 0 0 1-6-6A19.8 19.8 0 0 1 2.1 4.2 2 2 0 0 1 4.1 2h3a2 2 0 0 1 2 1.7c.1 1 .4 1.9.7 2.8a2 2 0 0 1-.5 2.1L8 9.9a16 16 0 0 0 6 6l1.3-1.3a2 2 0 0 1 2.1-.4c.9.3 1.8.6 2.8.7a2 2 0 0 1 1.7 2z"/></symbol>
<symbol id="i-mail" viewBox="0 0 24 24"><rect x="2" y="4" width="20" height="16" rx="2"/><path d="M22 6l-10 7L2 6"/></symbol>
<symbol id="i-pin" viewBox="0 0 24 24"><path d="M21 10c0 7-9 13-9 13S3 17 3 10a9 9 0 0 1 18 0z"/><circle cx="12" cy="10" r="3"/></symbol>
<symbol id="i-wa" viewBox="0 0 24 24"><path d="M12 2a10 10 0 0 0-8.6 15.1L2 22l5-1.3A10 10 0 1 0 12 2zm5.3 14.1c-.2.6-1.3 1.2-1.8 1.3-.5 0-1 .2-3.3-.7-2.8-1.1-4.5-3.9-4.7-4.1-.1-.2-1.1-1.5-1.1-2.9s.7-2 1-2.3c.3-.3.6-.3.8-.3h.6c.2 0 .4 0 .6.5l.9 2.1c.1.2.1.4 0 .5l-.3.5-.4.5c-.1.1-.3.3-.1.6.2.3.8 1.3 1.7 2.1 1.2 1 2.1 1.3 2.4 1.5.3.1.5.1.6-.1l.9-1.1c.2-.3.4-.2.7-.1l2 1c.3.1.5.2.5.3.1.2.1.7-.1 1.2z"/></symbol>
<symbol id="i-check" viewBox="0 0 24 24"><path d="M20 6L9 17l-5-5"/></symbol>
<symbol id="i-arrow" viewBox="0 0 24 24"><path d="M5 12h14M13 6l6 6-6 6"/></symbol>
<symbol id="i-chev" viewBox="0 0 24 24"><path d="M6 9l6 6 6-6"/></symbol>
<symbol id="i-roof" viewBox="0 0 24 24"><path d="M2 12L12 4l10 8"/><path d="M5 10v10h14V10"/><path d="M15 5h3v4"/><path d="M10 20v-5h4v5"/></symbol>
<symbol id="i-repair" viewBox="0 0 24 24"><path d="M14.7 6.3a4 4 0 0 0 5 5L21 13l-8 8-3-3 1.3-1.3a4 4 0 0 1-5-5L3 8.4 8.4 3l3.3 3.3z"/></symbol>
<symbol id="i-flat" viewBox="0 0 24 24"><path d="M2 9h20"/><path d="M4 9v11h16V9"/><path d="M2 9l2-3h16l2 3"/><path d="M9 20v-5h6v5"/></symbol>
<symbol id="i-gutter" viewBox="0 0 24 24"><path d="M2 5h20v3a2 2 0 0 1-2 2H4a2 2 0 0 1-2-2z"/><path d="M17 10v10M14 20h6"/><path d="M8 14c0 1-1 2-1 3a1 1 0 0 0 2 0c0-1-1-2-1-3z"/></symbol>
<symbol id="i-lead" viewBox="0 0 24 24"><path d="M3 20L12 6l9 14"/><path d="M12 6v14"/><path d="M7.5 13h9"/></symbol>
<symbol id="i-clean" viewBox="0 0 24 24"><path d="M4 22h9l1-8H3z"/><path d="M8.5 14V6M5 6h7l2-3M17 6c.5 1 2 1.5 2 3M19 3c.5 1 2 1.5 2 3M16 11c.5 1 1.5 1.3 1.5 2.5"/></symbol>
<symbol id="i-quote" viewBox="0 0 24 24"><path d="M14 2H6a2 2 0 0 0-2 2v16a2 2 0 0 0 2 2h12a2 2 0 0 0 2-2V8z"/><path d="M14 2v6h6M8 13h8M8 17h5"/></symbol>
<symbol id="i-shield" viewBox="0 0 24 24"><path d="M12 22s8-4 8-10V5l-8-3-8 3v7c0 6 8 10 8 10z"/><path d="M9 12l2 2 4-4"/></symbol>
<symbol id="i-storm" viewBox="0 0 24 24"><path d="M19 16.9A5 5 0 0 0 18 7h-1.3A8 8 0 1 0 4 15.3"/><path d="M13 11l-4 6h6l-4 6"/></symbol>
<symbol id="i-broom" viewBox="0 0 24 24"><path d="M19 3L9.5 12.5"/><path d="M11 14l-4 4-3 1 1-3 4-4z"/><path d="M14 11l2 2"/></symbol>
<symbol id="i-house" viewBox="0 0 24 24"><path d="M3 11l9-7 9 7v10H3z"/><path d="M9 21v-6h6v6"/></symbol>
<symbol id="i-camera" viewBox="0 0 24 24"><path d="M23 19a2 2 0 0 1-2 2H3a2 2 0 0 1-2-2V8a2 2 0 0 1 2-2h4l2-3h6l2 3h4a2 2 0 0 1 2 2z"/><circle cx="12" cy="13" r="4"/></symbol>
<symbol id="i-clock" viewBox="0 0 24 24"><circle cx="12" cy="12" r="10"/><path d="M12 6v6l4 2"/></symbol>
</defs></svg>'''

def icon(i, cls=''):
    c = f' class="{cls}"' if cls else ''
    return f'<svg{c} aria-hidden="true"><use href="#{i}"/></svg>'

# ---------------------------------------------------------------- shared chrome
def ver(path):
    return hashlib.md5(open(ROOT + path, 'rb').read()).hexdigest()[:8]

def head(title, desc, path, extra_schema=None):
    canon = f'{SITE}{path}'
    schema = {
        "@context": "https://schema.org", "@type": "RoofingContractor", "name": NAME,
        "description": "Roofing contractor in Dublin: roof repairs, new roofs, flat roofs, fascia, soffits and guttering.",
        "telephone": PHONE_INTL, "email": EMAIL, "url": SITE + '/', "image": SITE + '/assets/og-image.jpg', "logo": SITE + '/assets/logo-navy.png',
        "areaServed": [{"@type": "City", "name": "Dublin"}, {"@type": "AdministrativeArea", "name": "County Dublin"}],
        "address": {"@type": "PostalAddress", "addressLocality": "Dublin", "addressCountry": "IE"},
        "hasOfferCatalog": {"@type": "OfferCatalog", "name": "Roofing services",
                            "itemListElement": [{"@type": "Offer", "itemOffered": {"@type": "Service", "name": s['title']}} for s in SERVICES]}}
    blocks = [schema] + ([extra_schema] if extra_schema else [])
    ld = ''.join(f'<script type="application/ld+json">{json.dumps(b, ensure_ascii=False)}</script>\n' for b in blocks)
    return f'''<!DOCTYPE html>
<html lang="en-IE">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>{title}</title>
<meta name="description" content="{e(desc)}">
<meta name="theme-color" content="#0c214c">
<link rel="canonical" href="{canon}">
<meta property="og:type" content="website">
<meta property="og:locale" content="en_IE">
<meta property="og:site_name" content="{NAME}">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{e(desc)}">
<meta property="og:url" content="{canon}">
<meta property="og:image" content="{SITE}/assets/og-image.jpg">
<meta name="geo.region" content="IE-D">
<meta name="geo.placename" content="Dublin">
<link rel="icon" type="image/png" href="/assets/favicon.png">
<link rel="apple-touch-icon" href="/assets/apple-touch-icon.png">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Barlow+Condensed:ital,wght@0,600;0,700;0,800;1,700;1,800&family=Barlow:wght@400;500;600;700&display=swap" rel="stylesheet">
<link rel="stylesheet" href="/assets/styles.css?v={ver('assets/styles.css')}">
{ld}</head>
'''

def header(active):
    dd = ''.join(f'<li><a href="/{s["slug"]}"{" aria-current=page" if active == s["slug"] else ""}>{icon(s["icon"])}<span>{s["title"]}</span></a></li>' for s in SERVICES)
    def a(href, label, key):
        cur = ' aria-current="page"' if active == key else ''
        return f'<li><a href="{href}"{cur}>{label}</a></li>'
    svc_active = ' is-active' if active in SVC or active == 'services' else ''
    return f'''<div class="topbar"><div class="wrap topbar-in">
  <span class="tb-area">{icon('i-pin')}Roofing across Dublin &amp; surrounding areas · Free quotes</span>
  <span class="tb-links"><a href="mailto:{EMAIL}">{icon('i-mail')}{EMAIL}</a><a href="https://wa.me/{WA}" target="_blank" rel="noopener">{icon('i-wa')}WhatsApp</a></span>
</div></div>
<header id="top">
  <div class="wrap nav">
    <a href="/" class="brand" aria-label="{NAME} home"><img src="/assets/logo-navy.png" alt="{NAME}" width="640" height="315"></a>
    <nav aria-label="Main">
      <ul class="menu">
        {a('/', 'Home', 'home')}
        <li class="has-dd{svc_active}"><button class="dd-btn" aria-expanded="false">Services{icon('i-chev')}</button>
          <ul class="dd">{dd}</ul></li>
        {a('/gallery', 'Our Work', 'gallery')}
        {a('/about', 'About', 'about')}
        {a('/contact', 'Contact', 'contact')}
        <li class="menu-cta tel"><a href="tel:{PHONE_INTL}" class="btn btn-ghost-navy">{icon('i-phone')}{PHONE}</a></li>
        <li class="menu-cta"><a href="/contact#quote" class="btn btn-orange">Free Quote</a></li>
      </ul>
    </nav>
    <button class="burger" aria-label="Open menu" aria-expanded="false"><span></span><span></span><span></span></button>
  </div>
  <div class="tricolour" aria-hidden="true"><i></i><i></i><i></i></div>
</header>
'''

def wave(cls='', flip=False):
    f = ' flip' if flip else ''
    return f'<div class="wave{f} {cls}" aria-hidden="true"><svg viewBox="0 0 1440 90" preserveAspectRatio="none"><path class="w1" d="M0,60 C240,100 480,10 720,40 C960,70 1200,95 1440,45 L1440,90 L0,90 Z"/><path class="w2" d="M0,70 C300,30 520,95 760,70 C1000,45 1220,60 1440,75 L1440,90 L0,90 Z"/></svg></div>'

def cta_band():
    return f'''<section class="cta-band">
  {wave('to-navy')}
  <div class="wrap cta-in reveal">
    <div>
      <h2>Need a roofer you can rely on?</h2>
      <p>Call, WhatsApp or send us a few details for a free, no-obligation quote.</p>
    </div>
    <div class="cta-btns">
      <a href="tel:{PHONE_INTL}" class="btn btn-orange">{icon('i-phone')}Call {PHONE}</a>
      <a href="/contact#quote" class="btn btn-ghost">Get a free quote</a>
    </div>
  </div>
</section>
'''

ALMLAB = '<div class="almlab-credit-row" style="display:flex;justify-content:center;padding:12px 16px 4px"><a class="almlab-credit" href="https://almlabmarketing.com" target="_blank" rel="noopener" aria-label="Website by AlmLab" style="display:inline-flex;align-items:center;gap:6px;color:rgba(255,255,255,.55);font-size:14px;letter-spacing:.04em;line-height:1;text-decoration:none;white-space:nowrap"><span>Website by</span><img src="https://almlabmarketing.com/almlab-credit.png" alt="AlmLab" width="138" height="52" loading="lazy" style="height:52px;width:auto;display:block"></a></div>'

def footer():
    svcs = ''.join(f'<li><a href="/{s["slug"]}">{s["title"]}</a></li>' for s in SERVICES)
    areas = ''.join(f'<li>{a}</li>' for a in AREAS[:8])
    return f'''<footer>
  <div class="wrap foot-grid">
    <div class="foot-brand">
      <img src="/assets/logo-white.png" alt="{NAME}" width="640" height="315" loading="lazy">
      <p>Roof repairs, new roofs, flat roofs and roofline work across Dublin and the surrounding areas.</p>
    </div>
    <div><h4>Services</h4><ul>{svcs}</ul></div>
    <div><h4>Areas</h4><ul>{areas}<li><a href="/about#areas">All areas we cover</a></li></ul></div>
    <div><h4>Contact</h4><ul class="foot-contact">
      <li><a href="tel:{PHONE_INTL}">{icon('i-phone')}{PHONE}</a></li>
      <li><a href="https://wa.me/{WA}" target="_blank" rel="noopener">{icon('i-wa')}WhatsApp us</a></li>
      <li><a href="mailto:{EMAIL}">{icon('i-mail')}{EMAIL}</a></li>
      <li>{icon('i-pin')}Dublin, Ireland</li>
    </ul></div>
  </div>
  <div class="wrap foot-bottom">
    <span>© <span id="yr"></span> {NAME}</span>
    <span><a href="/gallery">Our Work</a> · <a href="/about">About</a> · <a href="/contact">Contact</a></span>
  </div>
  {ALMLAB}
</footer>

<div class="mbar" aria-label="Quick contact">
  <a href="tel:{PHONE_INTL}">{icon('i-phone')}Call</a>
  <a href="https://wa.me/{WA}" target="_blank" rel="noopener">{icon('i-wa')}WhatsApp</a>
  <a href="/contact#quote" class="mbar-q">{icon('i-quote')}Free Quote</a>
</div>
<a class="fab-wa" href="https://wa.me/{WA}" target="_blank" rel="noopener" aria-label="WhatsApp us">{icon('i-wa')}</a>

<script src="/assets/site.js?v={ver('assets/site.js')}"></script>
</body>
</html>
'''

def intro_svg():
    # house draws in, roof tiles drop row by row, chimney appears, ridge glints, then the logo.
    # Tiles are pre-trimmed to the roof shape (no clipPath) and only opacity/translate are animated,
    # which renders smoothly on iOS Safari.
    apex_x, apex_y, eave_y, left, right, th, tw = 160, 34, 118, 38, 282, 14, 22
    def half(y):  # half-width of the roof at height y
        return (y - apex_y) / (eave_y - apex_y) * (right - left) / 2
    rows = []
    for r, y in enumerate(range(eave_y - th, apex_y - 1, -th)):
        hw = half(y + th)                          # width at the bottom of this row
        x0, x1 = apex_x - hw, apex_x + hw
        off = 0 if r % 2 == 0 else tw / 2
        tiles, x = [], x0 - off
        while x < x1:
            a_, b_ = max(x, x0), min(x + tw - 1, x1)
            if b_ - a_ > 2:
                tiles.append(f'<rect x="{a_:.1f}" y="{y}" width="{b_ - a_:.1f}" height="{th - 1}" rx="2"/>')
            x += tw
        rows.append(f'<g class="row r{r}">{"".join(tiles)}</g>')
    delays = ''.join(f'.intro-house .r{r}{{animation-delay:{0.9 + r * 0.16:.2f}s}}' for r in range(len(rows)))
    return f"""<style>{delays}</style><svg class="intro-house" viewBox="0 0 320 200" aria-hidden="true">
  <path class="ln ground" d="M10 186 H310"/>
  <path class="ln walls" d="M58 118 V186 H262 V118"/>
  <path class="ln door" d="M146 186 V150 H174 V186"/>
  <path class="ln win" d="M84 138 h28 v22 h-28 z M208 138 h28 v22 h-28 z"/>
  <rect class="chimney" x="208" y="40" width="22" height="46"/>
  <path class="roofbase" d="M{left} {eave_y} L{apex_x} {apex_y} L{right} {eave_y} Z"/>
  {''.join(rows)}
  <path class="ridge" d="M{left} {eave_y} L{apex_x} {apex_y} L{right} {eave_y}"/>
</svg>"""

INTRO = f'''<div id="intro" aria-hidden="true">
  <div class="intro-inner">
    {intro_svg()}
    <img class="intro-logo" src="/assets/logo-white.png" alt="">
    <div class="intro-bar"><i></i></div>
  </div>
</div>
'''

def page(fname, title, desc, path, active, main, home=False, schema=None):
    out = head(title, desc, path, schema)
    out += f'<body class="{"loading" if home else ""}">\n' + SPRITE + '\n'
    if home:
        out += INTRO
    out += header(active) + '<main>\n' + main + '</main>\n' + footer()
    open(ROOT + fname, 'w').write(out)

def page_hero(eyebrow, title, text, photo, crumbs, ctas=True):
    cr = ' <span>/</span> '.join([f'<a href="{h}">{t}</a>' if h else f'<span>{t}</span>' for t, h in crumbs])
    btns = f'''<div class="hero-cta reveal d3"><a href="/contact#quote" class="btn btn-orange">Get a free quote</a><a href="tel:{PHONE_INTL}" class="btn btn-ghost">{icon('i-phone')}{PHONE}</a></div>''' if ctas else ''
    return f'''<section class="page-hero">
  <div class="ph-bg" style="background-image:url(/assets/work/{photo}.jpg)"></div>
  <div class="wrap ph-in">
    <nav class="crumbs reveal" aria-label="Breadcrumb">{cr}</nav>
    <span class="eyebrow reveal">{eyebrow}</span>
    <h1 class="reveal d1">{title}</h1>
    <p class="reveal d2">{text}</p>
    {btns}
  </div>
  {wave()}
</section>
'''

FORM_OPTIONS = ['Roof repair', 'New roof / re-roof', 'Flat roof', 'Fascia, soffit & guttering', 'Leadwork & flashing',
                'Chimney flashing / leak', 'Roof cleaning & moss removal', 'Storm / emergency repair', 'Not sure, need advice']
FORM_FOR = {'roof-repairs': 'Roof repair', 'new-roofs': 'New roof / re-roof', 'flat-roofs': 'Flat roof', 'fascia-soffits-guttering': 'Fascia, soffit & guttering',
            'leadwork-flashing': 'Leadwork & flashing', 'roof-cleaning': 'Roof cleaning & moss removal'}

def quote_form(title='Get your free quote', sub="Free, no-obligation quotes. Tell us what you need and we'll get back to you as soon as we can.", selected=None):
    sel = FORM_FOR.get(selected)
    opts = '<option value="" disabled' + ('' if sel else ' selected') + '>Choose a service</option>'
    opts += ''.join(f'<option{" selected" if o == sel else ""}>{e(o)}</option>' for o in FORM_OPTIONS)
    return f'''<form class="qform" id="quote" data-key="{FORM_KEY}">
  <h3>{title}</h3>
  <p class="qsub">{sub}</p>
  <label>Your name<input name="name" required autocomplete="name" placeholder="Full name"></label>
  <label>Phone<span class="tel-in"><span>+353</span><input name="phone" type="tel" required autocomplete="tel-national" placeholder="85 123 4567" inputmode="tel"></span></label>
  <label><span>Email <span class="opt">(optional)</span></span><input name="email" type="email" autocomplete="email" placeholder="you@email.com"></label>
  <label>Town / area<input name="area" required autocomplete="address-level2" placeholder="e.g. Swords"></label>
  <label class="full">What do you need?<select name="service" required>{opts}</select></label>
  <label class="full"><span>Details <span class="opt">(optional)</span></span><textarea name="msg" placeholder="Tell us about the roof and the problem. You can send photos on WhatsApp."></textarea></label>
  <input type="checkbox" name="botcheck" class="hp" tabindex="-1" autocomplete="off" aria-hidden="true">
  <button class="btn btn-orange full" type="submit">{icon('i-arrow')}Get my free quote</button>
  <button class="btn btn-wa full wa-send" type="button">{icon('i-wa')}Or send it on WhatsApp</button>
  <p class="form-status full" role="status" aria-live="polite"></p>
  <ul class="form-trust full"><li>{icon('i-check')}Free quote</li><li>{icon('i-check')}No obligation</li><li>{icon('i-check')}Details never shared</li></ul>
</form>'''

def quote_section(title='Get a free roofing quote', text="Fill in the form and we'll get back to you. Prefer to talk? Call or WhatsApp us."):
    return f'''<section class="quote-sec" id="get-quote">
  <div class="wrap qs-grid">
    <div>
      <span class="eyebrow reveal">Free quote</span>
      <h2 class="reveal d1">{title}</h2>
      <p class="reveal d2">{text}</p>
      <div class="qs-btns reveal d3">
        <a href="tel:{PHONE_INTL}" class="btn btn-navy">{icon('i-phone')}Call {PHONE}</a>
        <a href="https://wa.me/{WA}" target="_blank" rel="noopener" class="btn btn-wa">{icon('i-wa')}WhatsApp us</a>
      </div>
    </div>
    <div class="reveal d1">{quote_form()}</div>
  </div>
</section>
'''

def svc_card(s, i=0):
    b = ''.join(f'<li>{icon("i-check")}{x}</li>' for x in s['bullets'])
    return f'''<a class="svc reveal d{i % 3}" href="/{s['slug']}">
  <div class="svc-img"><img src="/assets/work/{s['photo']}.jpg" alt="{e(s['title'])}" loading="lazy"><span class="svc-ico">{icon(s['icon'])}</span></div>
  <div class="svc-body"><h3>{s['title']}</h3><p>{s['short']}</p><ul>{b}</ul><span class="more">Learn more{icon('i-arrow')}</span></div>
</a>'''

TRUST = [('i-quote', 'Free written quotes', 'No-obligation pricing before any work starts'),
         ('i-camera', 'Photos of every job', 'See the problem and the fix for yourself'),
         ('i-storm', 'Storm & leak repairs', 'Fast response to make your roof watertight'),
         ('i-broom', 'Clean & tidy', 'We clear up and take the waste away')]
def trust_row():
    return '<div class="trust">' + ''.join(f'<div class="trust-i reveal d{i}"><span>{icon(ic)}</span><div><b>{t}</b><small>{d}</small></div></div>' for i, (ic, t, d) in enumerate(TRUST)) + '</div>'

STEPS = [('Get in touch', 'Call, text, WhatsApp or send the form. Photos help.'),
         ('Free survey & quote', 'We look at the roof and give you a clear written price.'),
         ('Work done properly', 'Carried out to a high standard, with photos as we go.'),
         ('Clean-up & sign-off', 'We clear the site and go through the finished job with you.')]
def steps():
    return '<div class="steps">' + ''.join(f'<div class="step reveal d{i}"><div class="num">{i + 1}</div><h3>{t}</h3><p>{d}</p></div>' for i, (t, d) in enumerate(STEPS)) + '</div>'

def faq(items):
    return '<div class="faq">' + ''.join(f'<details class="reveal"><summary>{e(q)}{icon("i-chev")}</summary><div><p>{e(a)}</p></div></details>' for q, a in items) + '</div>'

def gallery_cards(files, cls='gcard'):
    cap = {f: c for f, _, c in GALLERY}
    return ''.join(f'<a class="{cls} reveal d{i % 4}" href="/gallery"><img src="/assets/work/{f}.jpg" alt="{e(cap.get(f, ""))}" loading="lazy"><span>{e(cap.get(f, ""))}</span></a>' for i, f in enumerate(files))

def marquee():
    words = [s['title'] for s in SERVICES] + ['Free Quotes', 'Dublin & Surrounding Areas']
    row = ''.join(f'<span>{w}</span>' for w in words)
    return f'<div class="marquee" aria-hidden="true"><div class="mq-track">{row}{row}</div></div>'

HOME_FAQ = [('Do you give free quotes?', 'Yes. Quotes are free and there is no obligation. We will look at the job and give you a clear written price.'),
            ('What areas do you cover?', 'We cover Dublin city and county and the surrounding areas. If you are not sure whether we reach you, just ask.'),
            ('Do you do emergency and storm repairs?', 'Yes. Call or WhatsApp us and we will get to you as quickly as we can to make the roof safe and watertight.'),
            ('Can I send photos before you visit?', 'Yes. WhatsApp photos of the roof or the problem and we can often give you an idea of the work before we come out.'),
            ('Do you do flat roofs and roofline work too?', 'Yes. As well as pitched roofs we do rubber and felt flat roofs, fascia, soffits, gutters and leadwork.'),
            ('Do you take away the waste?', 'Yes. We remove all old materials and leave your property clean and tidy.')]

def faq_schema(items):
    return {"@context": "https://schema.org", "@type": "FAQPage",
            "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in items]}

# ---------------------------------------------------------------- pages
def build_home():
    slides = ''.join(f'<div class="slide{" on" if i == 0 else ""}" style="background-image:url(/assets/work/{f}.jpg)"></div>' for i, f in enumerate(HERO_SLIDES))
    cards = ''.join(svc_card(s, i) for i, s in enumerate(SERVICES))
    why = [('Roofing is all we do', 'Pitched roofs, flat roofs, roofline and leadwork. We know roofs inside out.'),
           ('Honest advice', "If a repair will do the job, we'll tell you. No pushing for a new roof you don't need."),
           ('Quality materials', 'Breathable membranes, treated battens and proven flat-roof systems that last.'),
           ('Tidy and reliable', 'We turn up when we say, keep you updated and leave the site clean.')]
    whyl = ''.join(f'<li class="reveal d{i}">{icon("i-check")}<div><b>{t}</b><span>{d}</span></div></li>' for i, (t, d) in enumerate(why))
    chips = ''.join(f'<span>{a}</span>' for a in AREAS)
    main = f'''<section class="hero">
  <div class="slides" aria-hidden="true">{slides}</div>
  <div class="wrap hero-grid">
    <div class="hero-copy">
      <span class="eyebrow reveal">Roofing contractors · Dublin</span>
      <h1 class="reveal d1">Roofing done right, <em>across Dublin.</em></h1>
      <p class="lead reveal d2">Roof repairs, new roofs and re-roofing, flat roofs, fascia, soffits and guttering. Honest advice, quality work and a free, no-obligation quote.</p>
      <div class="hero-cta reveal d3">
        <a href="tel:{PHONE_INTL}" class="btn btn-orange">{icon('i-phone')}Call {PHONE}</a>
        <a href="https://wa.me/{WA}" target="_blank" rel="noopener" class="btn btn-ghost">{icon('i-wa')}WhatsApp us</a>
      </div>
      <ul class="hero-points reveal d3">
        <li>{icon('i-check')}Free written quotes</li><li>{icon('i-check')}Storm &amp; leak repairs</li><li>{icon('i-check')}Domestic &amp; commercial</li>
      </ul>
    </div>
    <div class="hero-form reveal d2">{quote_form()}</div>
  </div>
  {wave()}
</section>

<section class="trust-sec"><div class="wrap">{trust_row()}</div></section>
{marquee()}

<section class="services" id="services">
  <div class="wrap">
    <div class="section-head">
      <span class="eyebrow reveal">What we do</span>
      <h2 class="reveal d1">Complete roofing services</h2>
      <p class="reveal d2">From a single slipped tile to a full re-roof, one team handles every part of your roof.</p>
    </div>
    <div class="svc-grid">{cards}</div>
    <p class="storm-link reveal">{icon('i-storm')}Storm damage or an active leak? <a href="tel:{PHONE_INTL}">Call {PHONE}</a> or <a href="https://wa.me/{WA}" target="_blank" rel="noopener">WhatsApp us photos</a>.</p>
  </div>
</section>

<section class="why">
  {wave('to-light', flip=True)}
  <div class="wrap why-grid">
    <div class="why-img reveal">
      <img src="/assets/work/new-roof-extension.jpg" alt="New roof on an extension" loading="lazy">
      <img class="why-img2" src="/assets/work/roofline-lights-dusk.jpg" alt="New roofline with soffit lights" loading="lazy">
    </div>
    <div>
      <span class="eyebrow reveal">Why {NAME}</span>
      <h2 class="reveal d1">A roofer you can trust with your home</h2>
      <p class="reveal d2">We keep things simple: turn up on time, explain what's wrong in plain English, give you a fair price and do the job properly.</p>
      <ul class="why-list">{whyl}</ul>
      <div class="hero-cta reveal"><a href="/contact#quote" class="btn btn-orange">Get a free quote</a><a href="tel:{PHONE_INTL}" class="btn btn-ghost">{icon('i-phone')}{PHONE}</a></div>
    </div>
  </div>
  {wave()}
</section>

<section class="work">
  <div class="wrap">
    <div class="section-head">
      <span class="eyebrow reveal">Our work</span>
      <h2 class="reveal d1">Recent roofing jobs</h2>
      <p class="reveal d2">New roofs, flat roofs and roofline work completed by our team.</p>
    </div>
    <div class="gstrip">{gallery_cards(['re-roof-bungalow', 'roofline-lights-night', 'flat-roof-rubber', 'roof-glass-gable', 'fascia-black', 'new-roof-gable', 'flat-roof-deck', 'roofline-white-house'])}</div>
    <div class="center reveal"><a href="/gallery" class="btn btn-navy">View all projects{icon('i-arrow')}</a></div>
  </div>
</section>

<section class="process">
  <div class="wrap">
    <div class="section-head">
      <span class="eyebrow reveal">How it works</span>
      <h2 class="reveal d1">Simple from first call to finished roof</h2>
    </div>
    {steps()}
  </div>
</section>

<section class="areas" id="areas">
  <div class="wrap areas-grid">
    <div>
      <span class="eyebrow reveal">Areas we cover</span>
      <h2 class="reveal d1">Roofers across Dublin</h2>
      <p class="reveal d2">Based in Dublin, we work across the city, the county and the surrounding areas. Not sure if we reach you? Just give us a call.</p>
      <div class="chips reveal d3">{chips}</div>
    </div>
    <div class="map reveal d2"><iframe title="Map of Dublin" loading="lazy" src="https://www.google.com/maps?q=Dublin,Ireland&z=10&output=embed" referrerpolicy="no-referrer-when-downgrade"></iframe></div>
  </div>
</section>

<section class="faq-sec">
  <div class="wrap narrow">
    <div class="section-head">
      <span class="eyebrow reveal">FAQ</span>
      <h2 class="reveal d1">Common questions</h2>
    </div>
    {faq(HOME_FAQ)}
  </div>
</section>

{cta_band()}'''
    page('index.html', f'{NAME} | Roofers in Dublin: Repairs, New Roofs &amp; Flat Roofs',
         'Outer City Roofing: roofing contractors in Dublin. Roof repairs, new roofs and re-roofing, flat roofs, fascia, soffits, guttering and leadwork. Free quotes. Call 085 118 4881.',
         '/', 'home', main, home=True, schema=faq_schema(HOME_FAQ))

def build_service(s):
    inc = ''.join(f'<li>{icon("i-check")}{x}</li>' for x in s['includes'])
    sig = ''.join(f'<li>{icon("i-storm")}{x}</li>' for x in s['signs'])
    others = ''.join(f'<li><a href="/{o["slug"]}"{" aria-current=page" if o is s else ""}>{icon(o["icon"])}{o["title"]}</a></li>' for o in SERVICES)
    area_links = ''.join(f'<span>{a}</span>' for a in AREAS[:10])
    main = page_hero('Our services', f"{s['title']} in Dublin", s['short'] + ' Free quote, no obligation.', s['photo'],
                     [('Home', '/'), ('Services', '/#services'), (s['title'], None)]) + f'''
<section class="svc-page">
  <div class="wrap sp-grid">
    <div class="sp-main">
      <div class="sp-intro reveal">
        <h2>{s['title']} by {NAME}</h2>
        <p>{s['intro']}</p>
      </div>
      <img class="sp-photo reveal" src="/assets/work/{s['gallery'][1]}.jpg" alt="{e(s['title'])}" loading="lazy">
      <h2 class="reveal">What's included</h2>
      <ul class="ticks reveal">{inc}</ul>
      <div class="signs reveal">
        <h3>Signs you need {s['title'].split(' &')[0].split(',')[0].lower()}</h3>
        <ul>{sig}</ul>
      </div>
      <div class="callout reveal">{icon('i-camera')}<div><b>{s['callout'][0]}</b><p>{s['callout'][1]}</p></div></div>
      <h2 class="reveal">Recent jobs</h2>
      <div class="gmini">{gallery_cards(s['gallery'][:3], 'gcard sm')}</div>
      <p class="reveal"><a class="link" href="/gallery">See more of our work{icon('i-arrow')}</a></p>
      <h2 class="reveal">Questions about {s['title'].split(' &')[0].split(',')[0].lower()}</h2>
      {faq(s['faqs'])}
    </div>
    <aside class="sp-side">
      <div class="sticky">
        {quote_form('Free quote', 'Quick, no-obligation pricing.', s['slug'])}
        <div class="side-box reveal"><h4>Our services</h4><ul class="side-svcs">{others}</ul></div>
        <div class="side-box reveal"><h4>Areas we cover</h4><div class="chips sm">{area_links}</div></div>
      </div>
    </aside>
  </div>
</section>
{cta_band()}'''
    crumbs = {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
        {"@type": "ListItem", "position": 1, "name": "Home", "item": SITE + '/'},
        {"@type": "ListItem", "position": 2, "name": html.unescape(s['title']), "item": f"{SITE}/{s['slug']}"}]}
    t = html.unescape(s['title'])
    page(s['slug'] + '.html', f"{s['title']} Dublin | {NAME}",
         f"{t} in Dublin by {NAME}. {html.unescape(s['short'])} Free quotes. Call {PHONE}.",
         '/' + s['slug'], s['slug'], main, schema=crumbs)

def build_gallery():
    tabs = ''.join(f'<button class="tab{" active" if k == "all" else ""}" data-f="{k}">{t}</button>' for k, t in GCATS)
    items = ''.join(f'<figure class="gal-item reveal" data-c="{c}" tabindex="0" role="button" aria-label="View photo: {e(cap)}"><img src="/assets/work/{f}.jpg" alt="{e(cap)}" loading="lazy"><figcaption>{e(cap)}</figcaption></figure>' for f, c, cap in GALLERY)
    main = page_hero('Our work', 'Recent roofing projects', 'New roofs, flat roofs, fascia, soffits and repairs completed by our team. Tap any photo to see it bigger.', 'roof-glass-gable',
                     [('Home', '/'), ('Our Work', None)], ctas=False) + f'''
<section class="gallery">
  <div class="wrap">
    <div class="tabs reveal" data-filter=".gal-item">{tabs}</div>
    <div class="gal-grid">{items}</div>
  </div>
</section>
<div class="lb" id="lb" role="dialog" aria-modal="true" aria-label="Photo viewer">
  <button class="x" aria-label="Close">&times;</button><button class="pv" aria-label="Previous photo">&#8249;</button>
  <img alt=""><button class="nx" aria-label="Next photo">&#8250;</button><p></p>
</div>
{quote_section()}
{cta_band()}'''
    page('gallery.html', f'Our Work | Roofing Projects in Dublin | {NAME}', 'Photos of new roofs, flat roofs, fascia, soffits, guttering and roof repairs by Outer City Roofing in Dublin.', '/gallery', 'gallery', main)

def build_about():
    chips = ''.join(f'<span>{a}</span>' for a in AREAS)
    main = page_hero('About us', 'Dublin roofers who do it properly', 'Roof repairs, new roofs, flat roofs and roofline work, with honest advice and tidy, reliable workmanship.', 're-roof-bungalow-2',
                     [('Home', '/'), ('About', None)]) + f'''
<section class="about">
  <div class="wrap about-grid">
    <div class="about-imgs reveal">
      <img src="/assets/work/new-roof-extension-2.jpg" alt="New roof on an extension" loading="lazy">
      <img src="/assets/work/flat-roof-rubber-2.jpg" alt="Rubber flat roof" loading="lazy">
      <img src="/assets/work/fascia-fitting.jpg" alt="Fitting new fascia and soffit" loading="lazy">
    </div>
    <div>
      <span class="eyebrow reveal">Who we are</span>
      <h2 class="reveal d1">Roofing is what we do</h2>
      <p class="reveal d1">{NAME} is a Dublin roofing company with many years' experience on homes and commercial buildings. We handle everything from leak repairs and slipped tiles to complete re-roofs, flat roofs, fascia, soffits, gutters and leadwork.</p>
      <p class="reveal d2">We believe in doing the job once and doing it right. That means finding the real cause of a problem, explaining it in plain English, giving you a fair written price and taking photos as we work, so you can see exactly what was done.</p>
      <p class="reveal d2">When we're finished, we clear the site and take all the waste away. Most of our work comes from people who have used us before and recommended us to friends and neighbours.</p>
      {trust_row()}
    </div>
  </div>
</section>
<section class="process alt">
  {wave('to-light', flip=True)}
  <div class="wrap">
    <div class="section-head"><span class="eyebrow reveal">How it works</span><h2 class="reveal d1">Simple from first call to finished roof</h2></div>
    {steps()}
  </div>
  {wave()}
</section>
<section class="areas" id="areas">
  <div class="wrap areas-grid">
    <div>
      <span class="eyebrow reveal">Areas we cover</span>
      <h2 class="reveal d1">Dublin &amp; surrounding areas</h2>
      <p class="reveal d2">We work across Dublin city and county and the surrounding areas. If your town isn't listed, give us a call.</p>
      <div class="chips reveal d3">{chips}</div>
    </div>
    <div class="map reveal d2"><iframe title="Map of Dublin" loading="lazy" src="https://www.google.com/maps?q=Dublin,Ireland&z=10&output=embed" referrerpolicy="no-referrer-when-downgrade"></iframe></div>
  </div>
</section>
{quote_section()}
{cta_band()}'''
    page('about.html', f'About Us | {NAME}, Dublin', 'Outer City Roofing is a Dublin roofing company: roof repairs, new roofs, flat roofs, fascia, soffits and guttering, with honest advice and tidy workmanship.', '/about', 'about', main)

def build_contact():
    cards = [('i-phone', 'Call or text', PHONE, f'tel:{PHONE_INTL}', ''), ('i-wa', 'WhatsApp', 'Message us photos', f'https://wa.me/{WA}', ' target="_blank" rel="noopener"'),
             ('i-mail', 'Email', EMAIL, f'mailto:{EMAIL}', ''), ('i-pin', 'Based in', 'Dublin, Ireland', None, '')]
    cc = ''.join((f'<a class="ccard reveal d{i}" href="{h}"{x}>' if h else f'<div class="ccard reveal d{i}">') + f'<span class="ic">{icon(ic)}</span><span><small>{t}</small><b>{v}</b></span>' + ('</a>' if h else '</div>') for i, (ic, t, v, h, x) in enumerate(cards))
    main = page_hero('Contact', 'Get a free roofing quote', "Call, WhatsApp or send us a few details. We'll get back to you as soon as we can.", 'roofline-lights-dusk',
                     [('Home', '/'), ('Contact', None)], ctas=False) + f'''
<section class="contact">
  <div class="wrap contact-grid">
    <div class="cards">{cc}
      <div class="hours reveal">{icon('i-clock')}<div><b>Prefer to send photos?</b><p>WhatsApp pictures of the roof or the problem and we can often give you an idea of the work before we visit.</p></div></div>
    </div>
    <div class="reveal d1">{quote_form()}</div>
  </div>
</section>
<section class="faq-sec">
  <div class="wrap narrow">
    <div class="section-head"><span class="eyebrow reveal">FAQ</span><h2 class="reveal d1">Common questions</h2></div>
    {faq(HOME_FAQ)}
  </div>
</section>
{cta_band()}'''
    page('contact.html', f'Contact | Free Roofing Quote Dublin | {NAME}', f'Contact Outer City Roofing for a free roofing quote in Dublin. Call {PHONE}, WhatsApp or email {EMAIL}.', '/contact', 'contact', main)

def build_404():
    main = page_hero('Page not found', "Sorry, that page isn't here", f'It may have moved. Try one of our services below, or call us on {PHONE}.', 'roof-tiles-house', [('Home', '/'), ('Not found', None)]) + f'''
<section class="services"><div class="wrap"><div class="svc-grid">{''.join(svc_card(s, i) for i, s in enumerate(SERVICES))}</div></div></section>'''
    page('404.html', f'Page not found | {NAME}', 'Page not found.', '/404', '', main)
    s = open(ROOT + '404.html').read()
    s = s.replace('<meta name="description" content="Page not found.">', '<meta name="description" content="Page not found.">\n<meta name="robots" content="noindex">', 1)
    s = re.sub(r'<link rel="canonical"[^>]*>\n', '', s)
    open(ROOT + '404.html', 'w').write(s)

def build_meta():
    urls = ['/', '/about', '/gallery', '/contact'] + ['/' + s['slug'] for s in SERVICES]
    open(ROOT + 'sitemap.xml', 'w').write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' +
                                         ''.join(f'  <url><loc>{SITE}{u}</loc></url>\n' for u in urls) + '</urlset>\n')
    open(ROOT + 'robots.txt', 'w').write(f'User-agent: *\nAllow: /\n\nSitemap: {SITE}/sitemap.xml\n')
    open(ROOT + 'vercel.json', 'w').write(json.dumps({"cleanUrls": True}, indent=2) + '\n')

if __name__ == '__main__':
    build_home()
    for s in SERVICES:
        build_service(s)
    build_gallery(); build_about(); build_contact(); build_404(); build_meta()
    print('built', len(SERVICES) + 5, 'pages')
