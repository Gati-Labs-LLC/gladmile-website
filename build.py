"""Builds every page of gladmile.app: index, privacy, terms and support.

privacy.html and terms.html come from legal/privacy-policy.md and legal/terms-of-use.md, which are
copies of Legal/ in the app's repository (the words inside the app). When those change in the app,
copy them here and run (consumer-health-data.md lives only here):

    python3 build.py

The app's name, coach and domain live in the three lines below, so a rename is quick.
"""
import hashlib
import html
import pathlib
import re

APP = "Gladmile"
COACH = "Pacer"
DOMAIN = "gladmile.app"
MAKER = "Gati Labs LLC"
EMAIL = f"hello@{DOMAIN}"
BETA = "https://testflight.apple.com/join/PsJ1r1hY"  # TestFlight public link for the open beta (50 testers)

root = pathlib.Path(__file__).resolve().parent
# The stylesheet link carries a short fingerprint of style.css, so a browser never shows a new page with an old, cached stylesheet.
STYLE_VERSION = hashlib.sha256((root / "style.css").read_bytes()).hexdigest()[:8]
NAV = [("/#how", "How it works"), ("/support.html", "Support"), ("/privacy.html", "Privacy")]


def page(filename, title, description, body):
    nav = "".join(
        f'<a href="{href}"{" aria-current=\"page\"" if href == "/" + filename else ""}>{label}</a>'
        for href, label in NAV
    )
    return f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="color-scheme" content="light dark">
<meta name="theme-color" content="#1B2560">
<title>{html.escape(title)}</title>
<meta name="description" content="{html.escape(description)}">
<meta property="og:title" content="{html.escape(title)}">
<meta property="og:description" content="{html.escape(description)}">
<meta property="og:type" content="website">
<meta property="og:url" content="https://{DOMAIN}/{"" if filename == "index.html" else filename}">
<meta property="og:image" content="https://{DOMAIN}/assets/og-image.png">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta property="og:image:alt" content="{APP}: Today's run, set by last night. A run on iPhone and Apple Watch.">
<meta name="twitter:card" content="summary_large_image">
<link rel="icon" href="/assets/favicon.png">
<link rel="apple-touch-icon" href="/assets/apple-touch-icon.png">
<link rel="preload" href="/assets/fonts/Archivo.woff2" as="font" type="font/woff2" crossorigin>
<link rel="preload" href="/assets/fonts/Inter.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="/style.css?v={STYLE_VERSION}">
</head>
<body>
<header>
  <div class="wrap">
    <a class="wordmark" href="/"><img src="/assets/apple-touch-icon.png" alt="" width="34" height="34">{APP}</a>
    <nav aria-label="Main">{nav}</nav>
  </div>
</header>
<main>
{body}
</main>
<footer>
  <div class="wrap">
    <div class="top">
      <div>
        <a class="wordmark" href="/"><img src="/assets/apple-touch-icon.png" alt="" width="34" height="34">{APP}</a>
        <p class="say">Coached by {COACH}.</p>
      </div>
      <div>
        <h3>Help</h3>
        <ul><li><a href="mailto:{EMAIL}">{EMAIL}</a></li><li><a href="/support.html">Support</a></li></ul>
      </div>
      <div>
        <h3>{APP}</h3>
        <ul><li><a href="/privacy.html">Privacy policy</a> · <a href="/terms.html">Terms</a></li><li><a href="/consumer-health-data.html">Consumer health data</a></li><li>Made by <a href="https://gati-labs.com">{MAKER}</a></li></ul>
      </div>
    </div>
    <div class="legal">
      <p>© 2026 {MAKER}. All rights reserved.</p>
      <p>Apple, iPhone, Apple Watch and Apple Health are trademarks of Apple Inc. Oura and WHOOP are trademarks of their respective owners. {APP} is for general fitness and information, and isn't medical advice.</p>
    </div>
  </div>
</footer>
</body>
</html>
"""


def inline(text):
    """Escapes text, then turns bare web and email addresses into links."""
    text = html.escape(text)
    text = re.sub(r"(https://[^\s<]+?)(\.?)(?=\s|$)", r'<a href="\1">\1</a>\2', text)
    text = re.sub(r"\b([\w.+-]+@[\w-]+\.[\w.-]*\w)", r'<a href="mailto:\1">\1</a>', text)
    return text


def markdown_to_html(md):
    """The small part of Markdown the policy and terms use: headings, italic lines, bullets, paragraphs."""
    out = []
    for block in md.strip().split("\n\n"):
        block = block.strip()
        if block.startswith("# "):
            out.append(f"<h1>{inline(block[2:])}</h1>")
        elif block.startswith("## "):
            heading = block[3:]
            anchor = re.sub(r"[^a-z0-9]+", "-", heading.lower()).strip("-")
            out.append(f'<h2 id="{anchor}">{inline(heading)}</h2>')
        elif re.fullmatch(r"_.*_", block, flags=re.S):
            out.append(f'<p class="status">{inline(block[1:-1])}</p>')
        elif block.startswith("- "):
            out.append(f"<ul><li>{inline(block[2:])}</li></ul>")
        else:
            out.append(f"<p>{inline(block)}</p>")
    return "\n".join(out).replace("</ul>\n<ul>", "\n")


def page_head(label, title, lede):
    return f"""<section class="sky page-hero"><div class="narrow"><span class="label">{label}</span><h1>{title}</h1>{f'<p class="lede">{lede}</p>' if lede else ''}</div></section>"""


def legal_page(source, label):
    text = (root / "legal" / source).read_text(encoding="utf-8").strip()
    first, _, rest = text.partition("\n\n")
    title = first.lstrip("# ").split(": ", 1)[-1]
    lede = ""
    if rest.startswith("_"):
        status, _, rest = rest.partition("\n\n")
        lede = inline(status.strip("_"))
    return page_head(label, html.escape(title), lede) + f'\n<div class="narrow prose">\n{markdown_to_html(rest)}\n</div>'


home = f"""<section class="sky hero">
  <div class="wrap hero-grid">
    <div class="hero-copy">
      <span class="label">{APP}. Coached by {COACH}.</span>
      <h1>Today's run, set by <em>last night.</em></h1>
      <p class="lede">The running coach that keeps an eye on your recovery. {COACH} reads how you slept and recovered, then sets today's run: as planned, easier, or rest. You push on the days your body is ready and recover on the days it needs to, so every run moves you forward. From a first run to a marathon, with the iPhone you already have, plus an Apple Watch, Oura or WHOOP if you wear one.</p>
      <div class="from"><span class="pacer" aria-hidden="true"></span><span><small>From {COACH}</small>You slept well and your heart rate is steady. Today is a good day to run.</span></div>
      <div class="buttons"><a class="btn gold" href="{BETA}">Join the beta</a><a class="btn line" href="#how">See how it works</a></div>
      <div class="facts"><span>Free beta on TestFlight</span><span>Works with just an iPhone</span><span>No account</span></div>
    </div>
    <div class="devices" role="img" aria-label="An easy run in {APP} on iPhone and Apple Watch: the main run with about 3 minutes left, a 5-minute cool-down next, 0.46 miles at 10 minutes 32 seconds a mile">
      <div class="phone"><img src="/assets/screen-run.jpg" alt="" width="780" height="1694"></div>
      <div class="watch"><span class="band" aria-hidden="true"></span><div class="case"><span class="crown" aria-hidden="true"></span><span class="side-button" aria-hidden="true"></span><div class="face"><img src="/assets/screen-watch-run.png" alt="" width="416" height="496"></div></div></div>
    </div>
  </div>
</section>
<section style="padding-block:0">
  <div class="wrap numbers">
    <div><b>2<small>min</small></b><span>to set up. Pick your run days and your goal.</span></div>
    <div><b>10<small>min</small></b><span>for a first run with no questions. Just time, distance and pace.</span></div>
    <div><b>0<small>accounts</small></b><span>Your readings stay on your iPhone and Apple Watch.</span></div>
  </div>
</section>
<section class="for-who">
  <div class="wrap">
    <div class="center stack"><span class="label">For every runner</span><h2>Your first run, or <em>your next marathon.</em></h2><p class="lede">Pick your goal in setup. {COACH} builds the plan around it, then sets each day by how you recovered, or by how rested you say you feel.</p></div>
    <div class="who">
      <article><span class="tag" style="--c:var(--recover)">New to running</span><h3>Start with walk and run steps.</h3><p>Short runs between easy walks, growing a little each week until you run without stopping. No experience needed.</p></article>
      <article><span class="tag" style="--c:var(--easy)">Running for fitness</span><h3>Keep a steady week.</h3><p>Run on the days you choose, with a plan that holds you at a pace you can keep for years. Missed a day? The plan eases, no catching up.</p></article>
      <article><span class="tag" style="--c:var(--work)">Training for a race</span><h3>5K, 10K, half or full marathon.</h3><p>Set race day. The plan builds week by week, adds harder sessions when you're ready, and eases off before the race so you start fresh.</p></article>
    </div>
  </div>
</section>
<section class="wear" style="padding-top:0">
  <div class="wrap">
    <div class="wear-card">
      <div><span class="label">Works with what you wear</span><h3 style="margin-top:14px">Recovery from the devices you already have.</h3><p>{APP} reads sleep, heart rate and heart rate variability from Apple Health. Apple Watch works on its own, and so do Oura, WHOOP and any other device that saves these readings to Apple Health.</p><p><strong style="color:var(--on-night)">No watch or ring?</strong> {APP} works with just your iPhone. Your plan runs as written, and each morning it asks how rested you feel. Worn out offers a shorter, easy run, and one tap brings the full run back.</p></div>
      <div class="wear-chips"><span>Apple Watch</span><span>iPhone</span><span>Oura</span><span>WHOOP</span><span>Apple Health</span></div>
    </div>
  </div>
</section>
<section id="how">
  <div class="wrap">
    <div class="center stack"><span class="label">How it works</span><h2>One clear run a day.</h2><p class="lede">Most plans treat every day the same. {APP} starts with how you are today.</p></div>
    <div class="grid">
      <div><h3>{COACH} reads your night.</h3><p>Sleep, heart rate and heart rate variability from Apple Health, each compared with your own usual.</p></div>
      <div><h3>Then sets today's run.</h3><p>A good night keeps the plan. A short one makes it easier, or turns it into rest, and {COACH} tells you why.</p><div class="chips"><span class="chip ready">As planned</span><span class="chip easier">Easier</span><span class="chip rest">Rest</span></div></div>
      <div><h3>Every step, guided.</h3><p>Your Apple Watch taps at each new step and records the run, with heart rate, distance and route, even without your iPhone. With just an iPhone, it tracks distance and pace and tells you each new step.</p></div>
    </div>
  </div>
</section>
<section class="sky run-band">
  <div class="wrap">
    <span class="label">Every step has a colour</span>
    <h2 style="margin-top:20px">Warm up, run, walk, <em>repeat.</em></h2>
    <p class="lede" style="margin-top:18px">Each run is built from short steps. Each kind of step has its own colour, so one glance at your wrist tells you what comes next.</p>
    <div class="track" aria-hidden="true"><i style="--c:var(--warm)"></i><i style="--c:var(--work)"></i><i style="--c:var(--recover)"></i><i style="--c:var(--work)"></i><i style="--c:var(--recover)"></i><i style="--c:var(--work)"></i><i style="--c:var(--easy)"></i><i style="--c:var(--stretch)"></i></div>
    <div class="legend"><span style="--c:var(--warm)">Warm-up</span><span style="--c:var(--work)">Run</span><span style="--c:var(--recover)">Walk</span><span style="--c:var(--easy)">Cool-down</span><span style="--c:var(--stretch)">Stretch</span></div>
  </div>
</section>
<section class="panel">
  <div class="wrap">
    <div class="center"><span class="label">What {APP} stands for</span></div>
    <div class="grid">
      <div><h3>Consistency, not streaks.</h3><p>Every run counts. A missed day eases the plan, so getting back out is simple. No streaks to lose.</p></div>
      <div><h3>Built on research.</h3><p>{COACH}'s pacing, form and breathing tips rest on peer-reviewed research, with the studies linked in the app.</p></div>
      <div><h3>Private by design.</h3><p>No account, no server, no AI model. Nothing leaves your iPhone unless you share it. <a href="/privacy.html">Read the privacy policy.</a></p></div>
    </div>
  </div>
</section>
<section>
  <div class="narrow">
    <div class="center stack" style="margin-bottom:40px"><h2>Questions</h2></div>
    <details><summary>What do I need?</summary><p>Just an iPhone. On its own, your plan runs as written: each morning {APP} asks how rested you feel, and Worn out offers a shorter, easy run. An Apple Watch adds a tap at each new step and your heart rate. With a Watch, Oura, WHOOP or any device that saves sleep, heart rate and heart rate variability to Apple Health, {COACH} also sets each day by last night's recovery.</p></details>
    <details><summary>Is it for beginners or experienced runners?</summary><p>Both. New runners start with walk and run steps. Experienced runners pick a goal, such as a 10K or a marathon, and set race day. With a watch or ring, everyone gets each day set by how they recovered.</p></details>
    <details><summary>Is this medical advice?</summary><p>No. {APP} is for general fitness only. Consider talking to your doctor before you start a new exercise program, and stop if something feels wrong.</p></details>
    <details><summary>When can I get it?</summary><p>Now, as a free beta. <a href="{BETA}">Join the beta</a> on your iPhone and Apple's TestFlight app installs {APP}. It comes to the App Store after the beta.</p></details>
    <details><summary>How do I get in touch?</summary><p>Write to <a href="mailto:{EMAIL}">{EMAIL}</a>. More help is on the <a href="/support.html">support page</a>.</p></details>
  </div>
</section>
<section class="sky closing center">
  <div class="wrap stack">
    <h2>Let's <em>run.</em></h2>
    <p class="lede">Free beta through Apple's TestFlight app, for iPhone and Apple Watch.</p>
    <div class="buttons"><a class="btn gold" href="{BETA}">Join the beta</a></div>
  </div>
</section>"""

support = page_head("Support", "We're glad to help.", "Write to us any time.") + f"""
<div class="narrow prose">
<div class="contact">
  <h2>Contact</h2>
  <p>Email <a href="mailto:{EMAIL}">{EMAIL}</a> with your question. Beta testers can also use Send feedback in the app's settings.</p>
  <p>{APP} has no account and no server, so we can't see your data. If something looks wrong, tell us what you saw and on which screen, and include a screenshot if you can.</p>
</div>
<h2>My readings are missing.</h2>
<p>Check that {APP} can read Apple Health: open the Health app, tap your picture, then Apps, then {APP}, and turn on the readings. Your Watch or other device also needs to have synced last night's data to your iPhone, which can take a little while after you wake.</p>
<h2>Can I use {APP} without a watch or ring?</h2>
<p>Yes. With just an iPhone, your runs go as planned and last night's recovery never changes them. Each morning {APP} asks how rested you feel: Rested, Okay or Worn out. Worn out offers Make today lighter, a run 25% shorter and easy, and Back to the full run undoes it. Feeling ill, or pain that stays or gets worse, still makes it a rest day. If a watch or ring starts sharing readings with Apple Health later, {APP} switches to using them by itself.</p>
<h2>How do I move my data to a new iPhone?</h2>
<p>Your history and progress come back from your iCloud Backup, unless you turn off Include in iCloud Backup in Settings. Your Apple Health readings aren't in that backup. {APP} reads them again from Apple Health, so keep Health turned on in your iPhone's iCloud settings too. You can also use Export my data in Settings, then Import my data on the new iPhone.</p>
<h2>Why is there a safety check?</h2>
<p>Setup ends with a short list, such as a heart condition or a recent injury. If any applies, {APP} plans no runs until you tap My doctor says I'm OK in the app's settings. Only your answer is kept, never which item applied.</p>
<h2>How do I delete my data?</h2>
<p>Use Delete all data in the app's settings. This removes what {APP} keeps on your iPhone. Records that you accepted the terms and did the safety check stay, as the <a href="/privacy.html">privacy policy</a> explains. It doesn't touch Apple Health.</p>
<h2>Who makes {APP}?</h2>
<p>{MAKER}, a New York limited liability company. Write to <a href="mailto:{EMAIL}">{EMAIL}</a>.</p>
</div>"""

not_found = page_head("Page not found", "This page isn't here.", 'The link may be old. <a href="/">Go to the home page</a>.')

pages = {
    "index.html": (f"{APP}: today's run, set by last night", f"{APP} is the running coach that keeps an eye on your recovery, from a first run to a marathon. Works with just an iPhone, and reads recovery from Apple Watch, Oura, WHOOP and Apple Health.", home),
    "privacy.html": (f"{APP}: Privacy policy", f"What {APP} reads, keeps and shares. No account, no server, no advertising.", legal_page("privacy-policy.md", "Privacy")),
    "terms.html": (f"{APP}: Terms", f"{APP} uses Apple's Standard End User License Agreement, with a short health disclaimer. Made by {MAKER}.", legal_page("terms-of-use.md", "Terms")),
    "consumer-health-data.html": (f"{APP}: Consumer health data", f"What {APP} does with health information, for US state consumer health data laws.", legal_page("consumer-health-data.md", "Privacy")),
    "support.html": (f"{APP}: Support", f"Help with {APP}, and how to contact us.", support),
    "404.html": (f"{APP}: Page not found", f"This page isn't on {DOMAIN}.", not_found),
}
for name, (title, description, body) in pages.items():
    (root / name).write_text(page(name, title, description, body), encoding="utf-8")
print("Wrote " + ", ".join(pages))
