# Builds the OUTBOX SIA website into ./site. Fill in the details below, then run: python3 build.py
import os, shutil, datetime

DOMAIN  = "outboxapps.app"          # the domain you buy
EMAIL   = f"hello@{DOMAIN}"         # contact / support email
REG_NO  = "40203057659"   # Uzņēmumu reģistra numurs
VAT_NO  = ""                        # PVN numurs, if any
ADDRESS = "Ubelu 16, Adazi, LV-2164, Latvia"
UPDATED = "8 December 2026"

COMPANY = "OUTBOX SIA"
YEAR = datetime.date.today().year

def mark(v):  # unfilled values show highlighted so they're easy to spot
    return f'<mark>{v}</mark>' if v.startswith('[') else v

def page(path, title, desc, body, active="", head=""):
    nav = "".join(
        f'<a href="{href}"{" aria-current=page" if key == active else ""}>{label}</a>'
        for key, href, label in [("apps", "index.html#apps", "Apps"), ("about", "index.html#about", "About"),
                                 ("support", "support.html", "Support")])
    vat = f'<br>VAT no. {VAT_NO}' if VAT_NO else ''
    html = f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<meta name="description" content="{desc}">
<link rel="icon" href="assets/favicon.svg" type="image/svg+xml">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link href="https://fonts.googleapis.com/css2?family=Archivo:wght@400;600;800;900&family=JetBrains+Mono:wght@500;600&display=swap" rel="stylesheet">
<link rel="stylesheet" href="assets/style.css">{head}
</head>
<body>
<header class="top">
  <a class="brand" href="index.html" aria-label="OUTBOX home"><span class="box" aria-hidden="true"></span>OUTBOX</a>
  <nav>{nav}</nav>
</header>
<main>
{body}
</main>
<footer class="foot">
  <div class="foot-grid">
    <div><a class="brand small" href="index.html"><span class="box" aria-hidden="true"></span>OUTBOX</a>
      <p>Small, useful apps that respect your privacy.</p></div>
    <div><h4>Company</h4><p>{COMPANY}<br>Reg. no. {mark(REG_NO)}{vat}<br>{mark(ADDRESS)}</p></div>
    <div><h4>Contact</h4><p><a href="mailto:{EMAIL}">{EMAIL}</a><br><a href="support.html">Support</a><br><a href="privacy.html">Website privacy</a></p></div>
  </div>
  <p class="copy">© {YEAR} {COMPANY}. All rights reserved. Apple and App Store are trademarks of Apple Inc.</p>
</footer>
</body>
</html>"""
    with open(os.path.join("site", path), "w") as f:
        f.write(html)

shutil.rmtree("site", ignore_errors=True)
shutil.copytree("assets", "site/assets")

# ---------- Home ----------
page("index.html", "OUTBOX | Apps that work for you", "OUTBOX SIA is a Latvian studio building simple, private mobile apps. Our first app, FineGuard, keeps parking and penalty fines from turning into late fees.", f"""
<section class="hero">
  <p class="kicker">APP STUDIO</p>
  <h1>Apps that think<br><span class="hl">outside the box.</span></h1>
  <p class="lead">{COMPANY} builds small, focused mobile apps that solve one everyday problem really well, and keep your data on your own phone.</p>
  <div class="cta"><a class="btn" href="fineguard.html">Meet FineGuard</a><a class="btn ghost" href="#about">About us</a></div>
</section>

<section id="apps" class="block">
  <div class="block-head"><h2>Our apps</h2><span class="mono">01 LIVE · MORE COMING</span></div>
  <div class="apps">
    <a class="app-card" href="fineguard.html">
      <img src="assets/fineguard-icon.png" alt="FineGuard app icon" width="88" height="88">
      <div>
        <p class="mono tag">IPHONE · COMING TO THE APP STORE</p>
        <h3>FineGuard</h3>
        <p>Scan a parking ticket, speeding ticket or any penalty notice and get reminded before the deadline, so you pay what you owe, not a cent more in late fees.</p>
        <span class="more">Learn more →</span>
      </div>
    </a>
    <div class="app-card soon">
      <div class="icon-soon" aria-hidden="true">+</div>
      <div><p class="mono tag">IN THE WORKS</p><h3>Next app</h3><p>We're working on our next idea. Every OUTBOX app follows the same rules: simple, honest and private.</p></div>
    </div>
  </div>
</section>

<section id="about" class="block">
  <div class="block-head"><h2>How we build</h2><span class="mono">OUR PRINCIPLES</span></div>
  <div class="principles">
    <div><span class="num">01</span><h3>Private by default</h3><p>Your data stays on your device. No accounts unless truly needed, no selling data, no tracking you across apps.</p></div>
    <div><span class="num">02</span><h3>One job, done well</h3><p>Each app solves one clear problem. No clutter, no dark patterns, no endless settings.</p></div>
    <div><span class="num">03</span><h3>Honest about money</h3><p>Clear prices, no hidden fees, and apps that help you keep more of yours.</p></div>
  </div>
</section>
""", "apps")


TOUR = [
  ("home", "Your home screen", "Everything at a glance, sorted by what needs you first.", [
    (30, 13.5, "How much you've saved", "Every fine paid on time adds to your total."),
    (80, 17.5, "Your saver level", "Tap to see how powerful a saver you are. Share it with friends.", "up"),
    (40, 34, "Smart ticket stacks", "Overdue in red, due soon in yellow, the rest after. Tap a stack to open it."),
    (40, 92.5, "Scan ticket", "Snap a ticket or pick a file. FineGuard reads it for you."),
    (70, 6.5, "Private badge", "A reminder that your tickets stay on this phone.", "up"),
  ]),
  ("scan", "Scan and check", "A photo becomes a ready-to-pay ticket in seconds.", [
    (50, 44, "Saved only on your phone", "Shown every time, so you always know where your data is."),
    (80, 54.5, "Copy any line", "Issuer, amount, account or reference straight into your banking app."),
    (90.5, 54.5, "Fix anything", "Tap the pencil to correct a detail before saving."),
    (50, 89, "Early-payment discount", "If the ticket offers one, FineGuard puts it front and center."),
  ]),
  ("ticket", "Pay the right amount", "Each ticket shows exactly what to pay, to whom, and by when.", [
    (50, 32.5, "Discount countdown", "How much you keep by paying early, and how many days are left."),
    (76, 49.5, "One-tap payment details", "Copy the amount, account and reference one by one."),
    (42, 76, "Your reminder", "Pick the day and time. Reminders work even offline."),
    (19, 97, "Mark as paid", "It moves to your paid pile and your savings go up."),
  ]),
  ("level", "Level up as you save", "Saving should feel like winning.", [
    (50, 15.5, "Your current level", "From First save all the way to Legend."),
    (86, 31, "See what's next", "Know exactly how far the next level is."),
    (50, 92, "Achievements", "Unlock badges like Early bird and Hat trick, and share them."),
  ]),
  ("privacy", "Private by design", "No account. No database of your tickets. Not even we can see them.", [
    (26, 20.5, "Stays on your phone", "Tickets, photos and savings are saved on this iPhone only.", "up"),
    (57, 55, "Plain-language privacy", "Every promise explained, plus one tap to delete all your data."),
  ]),
]

def tour_html():
    rows = []
    for i, (img, title, sub, pins) in enumerate(TOUR):
        marks = "".join(f'<span class="pin{' up' if len(pin) > 4 else ''}" style="left:{pin[0]}%;top:{pin[1]}%;animation-delay:{k*0.18:.2f}s"><b>{k+1}</b><i></i></span>' for k, pin in enumerate(pins))
        items = "".join(f'<li><b>{k+1}</b><div><strong>{t}</strong><span>{d}</span></div></li>' for k, (_, _, t, d, *_) in enumerate(pins))
        rows.append(f"""<div class="show{' flip' if i % 2 else ''}">
    <div class="phone"><div class="screen"><img src="assets/shots/{img}.webp" alt="FineGuard: {title}" width="390" height="844" loading="lazy">{marks}</div></div>
    <div class="explain"><p class="mono">{i+1:02d} / {len(TOUR):02d}</p><h3>{title}</h3><p class="sub">{sub}</p><ol class="points">{items}</ol></div>
  </div>""")
    return "\n  ".join(rows)

# Arrow tour: (x %, y %) is the exact spot on the screenshot the arrow points at.
TOUR2 = [
  # (x %, y %) = where the arrow tip lands: the side of an element, reached without crossing any text.
  ("home", "Your home screen", "Everything at a glance, sorted by what needs you first.", [
    (5, 15, "How much you've saved", "Every fine paid on time adds to your total."),
    (89, 14, "Your saver level", "Tap it to see how powerful a saver you are. Share it with friends."),
    (5, 38, "Smart ticket stacks", "Overdue in red, due soon in yellow. Tap a stack to open it."),
    (5, 94.5, "Scan ticket", "Snap a ticket or pick a file. FineGuard reads it for you."),
    (73, 2.3, "Private badge", "Your tickets stay on this phone.", {"in": "v", "ly": -8}),
    (95.5, 84, "Get inspired to save more", "Fun saver scenes, money tips and reviews from other savers."),
  ]),
  ("scan", "Scan and check", "A photo becomes a ready-to-pay ticket in seconds.", [
    (4.5, 43.5, "Saved only on your phone", "Shown every time, so you know where your data is."),
    (85, 58.6, "Copy any line", "Straight into your banking app."),
    (92.5, 62, "Fix anything", "Tap the pencil to correct a detail."),
    (5, 93, "Early-payment discount", "If the ticket has one, it's front and center."),
  ]),
  ("ticket", "Pay the right amount", "Exactly what to pay, to whom, and by when.", [
    (5, 38, "Discount countdown", "What you keep by paying early, and the days left."),
    (96, 56.5, "One-tap payment details", "Copy amount, account and reference."),
    (5, 79.5, "Your reminder", "Pick the day and time. Works even offline."),
    (5, 98, "Mark as paid", "Off to your paid pile, and your savings go up."),
  ]),
  ("level", "Level up as you save", "Saving should feel like winning.", [
    (5, 21, "Your current level", "From First save all the way to Legend."),
    (95.5, 32.4, "What's next", "See how far the next level is."),
    (5, 95, "Achievements", "Unlock badges like Early bird and share them."),
  ]),
  ("share", "Share how great a saver you are", "Turn your level and savings into a picture for your friends.", [
    (17.5, 55, "Your saver card", "Your level and what you've saved, in one picture."),
    (91.5, 81.5, "Show or hide the amount", "Keep the number to yourself if you like."),
    (5, 94.5, "Share anywhere", "Messages, WhatsApp, Instagram and more. Only the picture is shared, never your tickets."),
  ]),
  ("privacy", "Private by design", "No account. No ticket database. Not even we can see them.", [
    (97.5, 15, "Stays on your phone", "Tickets, photos and savings live on this iPhone only."),
    (97.5, 52, "Plain-language privacy", "Every promise explained, plus delete all in one tap."),
  ]),
]

def tour2_html(mode):
    rows = []
    for i, (img, title, sub, pins) in enumerate(TOUR2):
        def attrs(pin):
            o = pin[4] if len(pin) > 4 else {}
            return f'data-x="{pin[0]}" data-y="{pin[1]}" data-in="{o.get("in", "h")}"' + (f' data-ly="{o["ly"]}"' if "ly" in o else "")
        data = "".join(f'<div class="tag" {attrs(pin)}><span class="num">{k+1}</span><div class="txt"><strong>{pin[2]}</strong><span>{pin[3]}</span></div></div>' for k, pin in enumerate(pins))
        items = "".join(f'<li><b>{k+1}</b><div><strong>{pin[2]}</strong><span>{pin[3]}</span></div></li>' for k, pin in enumerate(pins))
        head = f'<p class="mono">{i+1:02d} / {len(TOUR2):02d}</p><h3>{title}</h3><p class="sub">{sub}</p>'
        stage = f'<div class="stage"><svg class="ink" aria-hidden="true"></svg><div class="phone"><div class="screen"><img src="assets/shots/{img}.webp" alt="FineGuard: {title}" width="390" height="844">{"" if mode else ""}</div></div>{data}</div>'
        if mode == 1:
            rows.append(f'<div class="t2 m1{" flip" if i % 2 else ""}">{stage}<div class="explain">{head}<ol class="points">{items}</ol></div></div>')
        else:
            rows.append(f'<div class="t2 m2"><div class="explain center">{head}</div>{stage}<ol class="points narrow-only">{items}</ol></div>')
    return "\n".join(rows)

TOUR_HEAD = '<link rel="stylesheet" href="assets/tour2.css"><script src="assets/tour2.js" defer></script>'

def preview(mode):
    other = 2 if mode == 1 else 1
    page(f"preview-arrows-{mode}.html", f"Tour preview {mode} | OUTBOX", "Preview", f"""
<section class="block">
  <p class="kicker">PREVIEW {mode} OF 2 · NOT LINKED FROM THE SITE</p>
  <h2>{"Numbers by the phone, explanations on the side" if mode == 1 else "Explanations right next to each arrow"}</h2>
  <p><a href="preview-arrows-{other}.html">Switch to option {other} →</a></p>
</section>
<section class="block tour2 mode{mode}">
""" + tour2_html(mode) + """
</section>
""", "apps", head='<meta name="robots" content="noindex"><link rel="stylesheet" href="assets/tour2.css"><script src="assets/tour2.js" defer></script>')

# ---------- FineGuard ----------
page("fineguard.html", "FineGuard | Never pay a late fee again", "FineGuard scans parking tickets and penalty notices, reminds you before deadlines and helps you catch early-payment discounts. Private: your tickets stay on your phone.", """
<section class="hero product">
  <img class="big-icon" src="assets/fineguard-icon.png" alt="FineGuard app icon" width="120" height="120">
  <p class="kicker">FINEGUARD · FOR IPHONE</p>
  <h1>Don't let them squeeze out<br><span class="hl">more than you owe.</span></h1>
  <p class="lead">Scan a parking ticket, speeding ticket or any penalty notice. FineGuard reads the amount and deadline, reminds you in time, and shows how much you save by paying early.</p>
  <p class="mono badge">COMING SOON TO THE APP STORE</p>
</section>

<section class="block tour2 mode2">
  <div class="block-head"><h2>See it in action</h2><span class="mono">A QUICK TOUR</span></div>
  """ + tour2_html(2) + """
</section>

<section class="block">
  <div class="features">
    <div><span class="num">SCAN</span><h3>Snap the ticket</h3><p>Take a photo or pick a file. FineGuard reads who issued it, how much, when it's due, and where to pay.</p></div>
    <div><span class="num">REMIND</span><h3>Never miss a deadline</h3><p>Reminders before the due date, plus a countdown when an early-payment discount is about to end.</p></div>
    <div><span class="num">SAVE</span><h3>See what you saved</h3><p>Every fine paid on time adds to your savings. Level up from “First save” to “Legend”.</p></div>
    <div><span class="num">PAY</span><h3>Pay in seconds</h3><p>Copy the amount, reference and account in one tap, or open the official payment site.</p></div>
  </div>
</section>

<section class="block privacy-band">
  <h2>Your tickets stay on your phone.</h2>
  <p>FineGuard has no account and no database of your tickets. On iPhones with Apple Intelligence, tickets are read on the phone itself. Not even we can see them.</p>
  <a class="btn light" href="fineguard-privacy.html">Read the privacy policy</a>
</section>

<section class="block">
  <div class="block-head"><h2>Questions?</h2></div>
  <p>Visit <a href="support.html">FineGuard support</a> or email us. We answer every message.</p>
</section>
""", "apps", head=TOUR_HEAD)

# ---------- FineGuard privacy policy ----------
page("fineguard-privacy.html", "FineGuard privacy policy", "How FineGuard handles your data: tickets are stored only on your device.", f"""
<article class="doc">
  <p class="kicker">FINEGUARD</p>
  <h1>Privacy policy</h1>
  <p class="mono small">LAST UPDATED: {UPDATED.upper()}</p>

  <p class="summary"><strong>In short:</strong> FineGuard stores your tickets only on your device. We have no account system, no server holding your tickets, no advertising and no tracking. We cannot see your tickets.</p>

  <h2>Who we are</h2>
  <p>FineGuard is published by {COMPANY}, reg. no. {mark(REG_NO)}, {mark(ADDRESS)} (“we”, “us”). We are the data controller for the limited processing described here. Contact: <a href="mailto:{EMAIL}">{EMAIL}</a>.</p>

  <h2>Data stored on your device</h2>
  <p>The tickets you add (photos or files, and the details read from them such as issuer, amount, deadlines, reference and payment details), your reminder settings, your savings and achievements are stored only in the app's storage on your device. They are not sent to us. If you back up your device (for example with iCloud), this data is included in your own backup under your Apple account, as with other apps.</p>

  <h2>Reading a ticket</h2>
  <p><strong>On your device.</strong> On iPhones that support Apple Intelligence, FineGuard reads tickets using Apple's on-device text recognition and on-device language model. The photo and its contents do not leave your device.</p>
  <p><strong>Cloud reader (optional).</strong> If on-device reading is not available or fails, you may choose to use the cloud reader. Only then is the ticket image or file sent over an encrypted connection to an AI service (Google Gemini, provided by Google) solely to extract the ticket details, which are returned to your device. We do not store a copy. Google processes this data as our service provider under its terms for paid API services, which do not allow using it to train its models. We will never send a ticket to the cloud reader without your action.</p>

  <h2>Reminders</h2>
  <p>Reminders are scheduled as local notifications on your device. No reminder data is sent to us or to any push-notification server.</p>

  <h2>Camera and photos</h2>
  <p>FineGuard asks for camera access to photograph tickets, photo library access to let you choose a ticket image, and permission to save images (such as a share picture) to your library. These are used only for the features you start.</p>

  <h2>Sharing</h2>
  <p>If you use “Share”, FineGuard creates an image of your level, achievement or savings on your device and opens the standard iOS share sheet. Nothing is shared unless you choose a destination yourself. You can hide the amount you saved before sharing.</p>

  <h2>Newsletter (optional)</h2>
  <p>When you first open FineGuard, and later in Settings, you can choose to join our newsletter about FineGuard and new apps from {COMPANY}. Only if you type your email and tick the box, your email address and the country you picked in the welcome questions are sent to our newsletter provider, MailerLite (UAB MailerLite, Lithuania, EU), which stores them for us. You receive a confirmation email first, and every email has an unsubscribe link. Your tickets are never sent. Our legal basis is your consent, which you can withdraw at any time. The other welcome-question answers stay on your phone.</p>

  <h2>What we do not do</h2>
  <ul>
    <li>No account, login or user profile. (The optional newsletter only keeps your email.)</li>
    <li>No advertising, no ad tracking, no selling or renting of data.</li>
    <li>No analytics or tracking SDKs collecting your personal data.</li>
  </ul>

  <h2>Deleting your data</h2>
  <p>Delete a single ticket from its page, use “Delete all my data” on the app's privacy page, or remove the app. Your tickets are then gone from your device permanently. Because we hold no copy, there is nothing for us to delete on our side.</p>

  <h2>Your rights</h2>
  <p>Under the EU General Data Protection Regulation (GDPR) you have the right to access, correct and delete your personal data and to object to or restrict processing. Since your ticket data is held only on your device, you can exercise these rights directly in the app. For any question, email <a href="mailto:{EMAIL}">{EMAIL}</a>. You may also complain to the Latvian Data State Inspectorate (Datu valsts inspekcija, <a href="https://www.dvi.gov.lv">dvi.gov.lv</a>).</p>

  <h2>Children</h2>
  <p>FineGuard is intended for adults who receive fines and is not directed at children under 16.</p>

  <h2>Changes</h2>
  <p>If we change how FineGuard handles data, we will update this page and the date above. Significant changes will also be shown in the app.</p>
</article>
""", "apps")

# ---------- Support ----------
page("support.html", "Support | OUTBOX apps", "Help and contact for OUTBOX apps including FineGuard.", f"""
<article class="doc">
  <p class="kicker">SUPPORT</p>
  <h1>How can we help?</h1>
  <div class="contact-card">
    <p>Email us at <a href="mailto:{EMAIL}"><strong>{EMAIL}</strong></a>.<br>We usually reply within 2 working days, in English or Latvian.</p>
  </div>

  <h2>FineGuard: common questions</h2>
  <details open><summary>The app didn't read my ticket correctly.</summary><p>Every detail can be corrected: tap the pencil next to any line before saving. A sharp, well-lit photo taken straight from above gives the best results.</p></details>
  <details><summary>Why does it say reading on this phone isn't available?</summary><p>On-device reading needs an iPhone with Apple Intelligence switched on (Settings → Apple Intelligence &amp; Siri). Right after switching it on, the iPhone downloads it in the background. Keep it on Wi-Fi and charging, then try again.</p></details>
  <details><summary>I'm not getting reminders.</summary><p>Check Settings → Notifications → FineGuard and make sure notifications are allowed. Reminders are scheduled on your phone, so they work without internet.</p></details>
  <details><summary>Can FineGuard pay my fine for me?</summary><p>No. FineGuard opens the official payment website or lets you copy the payment details into your banking app. We never handle your money.</p></details>
  <details><summary>Is the deadline and discount always correct?</summary><p>FineGuard shows what is printed on your ticket. Always check the official notice, because the issuing authority's rules apply.</p></details>
  <details><summary>How do I delete my data?</summary><p>Open the privacy page in the app (tap “PRIVATE” on the home screen) and choose “Delete all my data”, or simply remove the app. See the <a href="fineguard-privacy.html">privacy policy</a>.</p></details>
</article>
""", "support")

# ---------- Website privacy ----------
page("privacy.html", "Website privacy | OUTBOX", "Privacy notice for this website.", f"""
<article class="doc">
  <p class="kicker">WEBSITE</p>
  <h1>Website privacy</h1>
  <p class="mono small">LAST UPDATED: {UPDATED.upper()}</p>
  <p>This website is operated by {COMPANY}, reg. no. {mark(REG_NO)}, {mark(ADDRESS)}. It uses no cookies, no analytics and no tracking. Our hosting provider may keep standard technical logs (such as IP address and time of request) for security for a short period. Fonts are loaded from Google Fonts.</p>
  <p>If you join our newsletter (in one of our apps), your email address is stored by our newsletter provider MailerLite (UAB MailerLite, Lithuania, EU) only to send you the newsletter; unsubscribe anytime with the link in any email.</p>
  <p>If you email us, we use your message and address only to reply and delete them when no longer needed. For our apps, see each app's own policy, for example the <a href="fineguard-privacy.html">FineGuard privacy policy</a>.</p>
  <p>Questions: <a href="mailto:{EMAIL}">{EMAIL}</a>.</p>
</article>
""")


with open("site/CNAME", "w") as f:
    f.write(DOMAIN + "\n")
print("built site/ for", DOMAIN)
