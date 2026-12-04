"""Builds every page of gladmile.app: index, privacy, terms and support.

privacy.html and terms.html come from legal/privacy-policy.md and legal/terms-of-use.md, which are
copies of Legal/ in the app's repository (the words inside the app). When those change in the app,
copy them here and run:

    python3 build.py

The app's name, coach and domain live in the three lines below, so a rename is quick.
"""
import html
import pathlib
import re

APP = "Gladmile"
COACH = "Pacer"
DOMAIN = "gladmile.app"
MAKER = "Gati Labs LLC"
EMAIL = f"hello@{DOMAIN}"

root = pathlib.Path(__file__).resolve().parent
NAV = [("/index.html", "Home"), ("/support.html", "Support"), ("/privacy.html", "Privacy")]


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
<title>{html.escape(title)}</title>
<meta name="description" content="{html.escape(description)}">
<link rel="icon" href="/assets/favicon.png">
<link rel="apple-touch-icon" href="/assets/apple-touch-icon.png">
<link rel="stylesheet" href="/style.css">
</head>
<body>
<nav><div class="wrap"><a class="brand" href="/index.html"><img src="/assets/apple-touch-icon.png" alt="">{APP}</a><div class="links">{nav}</div></div></nav>
<main>
{body}
</main>
<footer><div class="wrap"><span>© 2026 {MAKER}</span><a href="/privacy.html">Privacy policy</a><a href="/terms.html">Terms</a><a href="/support.html">Support</a></div></footer>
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
            out.append(f"<h2>{inline(block[3:])}</h2>")
        elif re.fullmatch(r"_.*_", block, flags=re.S):
            out.append(f'<p class="status">{inline(block[1:-1])}</p>')
        elif block.startswith("- "):
            out.append(f"<ul><li>{inline(block[2:])}</li></ul>")
        else:
            out.append(f"<p>{inline(block)}</p>")
    return "\n".join(out).replace("</ul>\n<ul>", "\n")


def legal_page(source):
    text = (root / "legal" / source).read_text(encoding="utf-8")
    return f'<div class="narrow page">\n{markdown_to_html(text)}\n</div>'


home = f"""<section class="hero">
  <div class="wrap hero-grid">
    <div class="hero-copy">
      <span class="eyebrow">{APP}. Coached by {COACH}.</span>
      <h1>Run with {COACH}. <em>Today's run, set by last night.</em></h1>
      <p class="lede">{COACH} reads how you slept and recovered, then sets today's run: as planned, easier, or rest. A running coach for iPhone and Apple Watch.</p>
      <p class="soon">Coming soon to the App Store.</p>
      <div class="facts"><span class="chip">iPhone and Apple Watch</span><span class="chip">No account</span><span class="chip">Your data stays on your iPhone</span></div>
    </div>
    <div class="card coach-card" aria-label="How {COACH} sets today's run">
      <div class="coach-row"><div class="pacer" aria-hidden="true"></div><div><b>{COACH}</b><small>Your running coach</small></div></div>
      <div class="step-line"><span class="n">1</span><div><b>{COACH} reads your night.</b><span>Sleep, heart rate and heart rate variability.</span></div></div>
      <div class="step-line"><span class="n">2</span><div><b>Then sets today's run.</b><span>As planned, easier, or rest.</span></div></div>
      <div class="days" aria-hidden="true"><span class="day ready">As planned</span><span class="day easier">Easier</span><span class="day rest">Rest</span></div>
    </div>
  </div>
</section>
<section>
  <div class="wrap">
    <div class="head"><h2>A coach that runs with you</h2><p class="lede">Most plans treat every day the same. {APP} starts with how you are today.</p></div>
    <div class="grid3">
      <article class="card feature"><span class="bar" style="--c:var(--action)"></span><h3>A plan that fits your week</h3><p>Pick your run days and your goal. Each run comes with a warm-up, walk and run steps, and a cool-down.</p></article>
      <article class="card feature"><span class="bar" style="--c:var(--blue)"></span><h3>Guided on your wrist</h3><p>Your Apple Watch taps at each new step and saves the run to Apple Health with heart rate, distance and route.</p></article>
      <article class="card feature"><span class="bar" style="--c:var(--pink)"></span><h3>Consistency, not streaks</h3><p>Every run counts. A missed day eases the plan, so getting back out is simple.</p></article>
    </div>
  </div>
</section>
<section style="padding-top:0">
  <div class="wrap">
    <div class="card">
      <div class="head" style="margin-bottom:0"><h2>Private by design</h2><p class="lede">{APP} has no account, no server and no AI model. Your readings stay on your iPhone and Apple Watch. <a href="/privacy.html">Read the privacy policy.</a></p></div>
    </div>
  </div>
</section>
<section style="padding-top:0">
  <div class="narrow">
    <div class="head"><h2>Questions</h2></div>
    <details><summary>What do I need?</summary><p>An iPhone, and an Apple Watch for the readings and the taps during a run. {APP} reads sleep, heart rate and heart rate variability from Apple Health, so another device that saves them there works too.</p></details>
    <details><summary>Is this medical advice?</summary><p>No. {APP} is for general fitness only. Consider talking to your doctor before you start a new exercise program, and stop if something feels wrong.</p></details>
    <details><summary>How do I get in touch?</summary><p>Write to <a href="mailto:{EMAIL}">{EMAIL}</a>. More help is on the <a href="/support.html">support page</a>.</p></details>
  </div>
</section>"""

support = f"""<div class="narrow page">
<h1>Support</h1>
<p class="status">We're glad to help. Write to us any time.</p>
<div class="card">
  <h2>Contact</h2>
  <p>Email <a href="mailto:{EMAIL}">{EMAIL}</a> with your question. Beta testers can also use Send feedback in the app's settings.</p>
  <p class="note">{APP} has no account and no server, so we can't see your data. If something looks wrong, tell us what you saw and on which screen, and include a screenshot if you can.</p>
</div>
<h2>Common questions</h2>
<div class="card">
  <h2>My readings are missing.</h2>
  <p>Check that {APP} can read Apple Health: open the Health app, tap your picture, then Apps, then {APP}, and turn on the readings. Your Watch or other device also needs to have synced last night's data to your iPhone, which can take a little while after you wake.</p>
</div>
<div class="card">
  <h2>How do I move my data to a new iPhone?</h2>
  <p>{APP}'s data is included in your iPhone's iCloud Backup unless you turn that off in the app's settings. You can also use Export my data, then Import my data on the new iPhone.</p>
</div>
<div class="card">
  <h2>Why is there a safety check?</h2>
  <p>Setup ends with a short list, such as a heart condition or a recent injury. If any applies, {APP} plans no runs until you tap My doctor says I'm OK in the app's settings. Only your answer is kept, never which item applied.</p>
</div>
<div class="card">
  <h2>How do I delete my data?</h2>
  <p>Use Delete all data in the app's settings. This removes what {APP} keeps on your iPhone. Records that you accepted the terms and did the safety check stay, as the <a href="/privacy.html">privacy policy</a> explains. It doesn't touch Apple Health.</p>
</div>
<div class="card">
  <h2>Who makes {APP}?</h2>
  <p>{MAKER}, a New York limited liability company. Write to <a href="mailto:{EMAIL}">{EMAIL}</a>.</p>
</div>
</div>"""

not_found = """<div class="narrow page">
<h1>This page isn't here</h1>
<p>The link may be old. <a href="/index.html">Go to the home page</a>.</p>
</div>"""

pages = {
    "index.html": (f"{APP}: Run with {COACH}", f"{APP} is a running coach for iPhone and Apple Watch. {COACH} reads your night, then sets today's run.", home),
    "privacy.html": (f"{APP}: Privacy policy", f"What {APP} reads, keeps and shares. No account, no server, no advertising.", legal_page("privacy-policy.md")),
    "terms.html": (f"{APP}: Terms", f"{APP} uses Apple's Standard End User License Agreement, with a short health disclaimer. Made by {MAKER}.", legal_page("terms-of-use.md")),
    "support.html": (f"{APP}: Support", f"Help with {APP}, and how to contact us.", support),
    "404.html": (f"{APP}: Page not found", f"This page isn't on {DOMAIN}.", not_found),
}
for name, (title, description, body) in pages.items():
    (root / name).write_text(page(name, title, description, body), encoding="utf-8")
print("Wrote " + ", ".join(pages))
