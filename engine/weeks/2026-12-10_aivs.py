import sys
sys.path.insert(0, "/tmp/ailf")
from engine import WHITE, GOLD, ORANGE, SKY
from engine2 import render
import engine3  # scan / score / engines / endscore scenes

SITE = "A-I Lead Finders dot com, slash score"
MAYA = ("Maya", "AI Lead Finders"); DAN = ("Daniel", "AI Lead Finders")
P1 = [("AI Crawlers & llms.txt", 85), ("Schema & Entities", 40), ("Authority Signals", 70), ("Content Clarity", 55)]
P2 = [("AI Crawlers & llms.txt", 45), ("Schema & Entities", 30), ("Authority Signals", 60), ("Content Clarity", 72)]
P3 = [("AI Crawlers & llms.txt", 90), ("Schema & Entities", 65), ("Authority Signals", 80), ("Content Clarity", 88)]

V = {}
# 1 — realtors: who does AI recommend in your town?
V["aivs_who_recommends"] = [
    dict(scene="engines", spk="F", say="Somebody just asked Chat G-P-T for the best realtor in your town. Who did it name?", cap="Who does AI recommend?", min=3.4,
         p=dict(q="\"Best realtor in Union County?\"", a2="You? Or a competitor?")),
    dict(scene="presenter", spk="M", say="Realtors... if you don't know, you're guessing. And guessing doesn't book appointments.", cap="Stop guessing", p=dict(who="daniel", name=DAN, card="Stop guessing")),
    dict(scene="presenter", spk="F", say="So we built a free A-I Visibility Score. Type your website... and get your score in about ten seconds.", cap="Free AI Visibility Score", p=dict(who="maya", name=MAYA, card="Free · 10 seconds")),
    dict(scene="scan", spk="F", say="It checks your live site... the way A-I engines actually read it.", cap="Live site scan", min=3.8, p=dict(site="yourrealty.com")),
    dict(scene="score", spk="M", say="Then you see your score... and exactly what's helping you, and what's holding you back.", cap="Point-by-point evidence", min=4.2, p=dict(site="yourrealty.com", total=62, pillars=P1)),
    dict(scene="presenter", spk="M", say="Know where you stand. Then fix it.", cap="Know where you stand.", p=dict(who="daniel", name=DAN, card="Know your score")),
    dict(scene="endscore", spk="F", say=f"Get your free score at {SITE}.", min=5.0, pad=0.8),
]
# 2 — punchy: ten seconds
V["aivs_ten_seconds"] = [
    dict(scene="slam", spk="M", say="Ten seconds. That's all it takes to see how A-I sees your business.", cap="10 seconds", p=dict(lines=["10", "SECONDS."], colors=[GOLD, WHITE], stagger=0.4, size=200), min=2.8),
    dict(scene="presenter", spk="F", say="Stop guessing if Chat G-P-T, Perplexity, or Google's A-I overviews can find you.", cap="Can AI find you?", p=dict(who="maya", name=MAYA, card="Can AI find you?")),
    dict(scene="scan", spk="F", say="Enter your website. Hit scan.", cap="Enter your site. Hit scan.", min=3.4, p=dict(site="yourwebsite.com")),
    dict(scene="score", spk="M", say="You get an A-E-O readiness score... Answer Engine Optimization... with the evidence behind every point.", cap="AEO readiness score", min=4.6, p=dict(total=49, pillars=P2)),
    dict(scene="slam", spk="F", say="Red means fix it. Orange means close. Green means you're ready.", cap="Red · Orange · Green", p=dict(lines=["RED. ORANGE.", "GREEN."], colors=[ORANGE, GOLD], stagger=0.5), min=3.0),
    dict(scene="endscore", spk="M", say=f"Free, at {SITE}.", min=5.0, pad=0.8),
]
# 3 — invisible to AI
V["aivs_invisible"] = [
    dict(scene="presenter", spk="F", say="Your website might look great to people... but can A-I actually read it?", cap="Can AI read your site?", p=dict(who="maya", name=MAYA, card="Looks great… to people")),
    dict(scene="slam", spk="M", say="Because if A-I can't read it... it can't recommend you.", cap="Can't read it = can't recommend it", p=dict(lines=["CAN'T READ IT?", "CAN'T NAME YOU."], colors=[WHITE, ORANGE], stagger=0.5), min=2.8),
    dict(scene="presenter", spk="M", say="Our free A-I Visibility Score checks four things... crawler access, schema, authority, and content clarity.", cap="4 checks on your live site", p=dict(who="daniel", name=DAN, card="4 checks")),
    dict(scene="scan", spk="F", say="It runs on your real, live website. No sign-up to see your score.", cap="Your real, live site", min=3.6, p=dict(site="yourbusiness.com")),
    dict(scene="score", spk="F", say="Every section is color coded... so you know what to fix first.", cap="Fix the red first", min=4.2, p=dict(site="yourbusiness.com", total=49, pillars=P2)),
    dict(scene="presenter", spk="M", say="Want us to fix it for you? Book a free strategy call from your report.", cap="We can fix it for you", p=dict(who="daniel", name=DAN, card="We'll fix it")),
    dict(scene="endscore", spk="F", say=f"Check yours free at {SITE}.", min=5.0, pad=0.8),
]
# 4 — investors / wholesalers: sellers ask AI who buys houses
V["aivs_sellers_ask_ai"] = [
    dict(scene="engines", spk="M", say="Sellers are asking A-I... who buys houses fast near me? Is your company in the answer?", cap="Sellers ask AI now", min=3.6,
         p=dict(q="\"Who buys houses fast in NJ?\"", a2="Your company? Or theirs?")),
    dict(scene="presenter", spk="F", say="Investors and wholesalers... your website is part of your marketing now. Even for A-I.", cap="Investors · Wholesalers", p=dict(who="maya", name=MAYA, card="Investors, listen up")),
    dict(scene="scan", spk="F", say="Run a free scan on your site...", cap="Free scan", min=3.2, p=dict(site="webuyhousesnj.com")),
    dict(scene="score", spk="M", say="and see if A-I engines can crawl it, understand it, and trust it.", cap="Crawl · understand · trust", min=4.2, p=dict(site="webuyhousesnj.com", total=62, pillars=P1)),
    dict(scene="presenter", spk="M", say="It's free. It takes about ten seconds. And the report comes straight to your inbox.", cap="Free report to your inbox", p=dict(who="daniel", name=DAN, card="Report emailed")),
    dict(scene="endscore", spk="F", say=f"Get your score at {SITE}.", min=5.0, pad=0.8, p=dict(sub="Investors · Wholesalers · Realtors")),
]
# 5 — competitor showed up, you didn't
V["aivs_competitor"] = [
    dict(scene="engines", spk="F", say="Your competitor showed up in the A-I answer. You didn't. Why?", cap="They showed up. You didn't.", min=3.2,
         p=dict(q="\"Top real estate team near me?\"", a1="AI answer named:", a2="Your competitor")),
    dict(scene="presenter", spk="M", say="Usually it's not about who's better. It's about whose website A-I can read and trust.", cap="It's about what AI can read", p=dict(who="daniel", name=DAN, card="Not who's better")),
    dict(scene="slam", spk="F", say="So find out where you stand.", cap="Find out where you stand", p=dict(lines=["FIND OUT", "YOUR SCORE."], colors=[WHITE, GOLD], stagger=0.5), min=2.4),
    dict(scene="scan", spk="F", say="Type your website into our free A-I Visibility Score...", cap="Free AI Visibility Score", min=3.4, p=dict(site="yourteam.com")),
    dict(scene="score", spk="M", say="and get your score with point-by-point evidence. Then compare it to theirs.", cap="Then scan theirs too", min=4.2, p=dict(site="yourteam.com", total=62, pillars=P1)),
    dict(scene="presenter", spk="F", say="Close the gap before the next person asks.", cap="Close the gap.", p=dict(who="maya", name=MAYA, card="Close the gap")),
    dict(scene="endscore", spk="M", say=f"Free at {SITE}.", min=5.0, pad=0.8),
]
# 6 — what you get: the emailed report
V["aivs_free_report"] = [
    dict(scene="presenter", spk="M", say="What do you actually get from our free A-I Visibility Score? Let's walk through it.", cap="What you get", p=dict(who="daniel", name=DAN, card="Quick walkthrough")),
    dict(scene="scan", spk="F", say="One. A live scan of your website. About ten seconds.", cap="1 · Live scan", min=3.4, p=dict(site="yourwebsite.com")),
    dict(scene="score", spk="F", say="Two. Your overall score, plus four color-coded sections.", cap="2 · Score + 4 sections", min=4.0, p=dict(total=82, pillars=P3)),
    dict(scene="presenter", spk="M", say="Three. Your top priority fixes, emailed to you. And four... a free strategy call if you want help.", cap="3 · Fixes emailed · 4 · Free call", p=dict(who="daniel", name=DAN, card="Fixes + free call")),
    dict(scene="slam", spk="F", say="No guessing. Just the evidence.", cap="No guessing. Just evidence.", p=dict(lines=["NO GUESSING.", "JUST EVIDENCE."], colors=[WHITE, GOLD], stagger=0.5), min=2.6),
    dict(scene="endscore", spk="M", say=f"Start at {SITE}.", min=5.0, pad=0.8),
]
# 7 — year-end: start the new year visible
V["aivs_new_year"] = [
    dict(scene="presenter", spk="F", say="Before the new year... ask yourself one thing. Can A-I find your business?", cap="Can AI find you?", p=dict(who="maya", name=MAYA, card="One question")),
    dict(scene="engines", spk="M", say="More people are asking A-I engines for recommendations every day.", cap="People ask AI first", min=3.2, p=dict(q="\"Who should I call?\"", a2="Will it be you?")),
    dict(scene="scan", spk="F", say="Our free A-I Visibility Score shows you in about ten seconds.", cap="Free · about 10 seconds", min=3.4, p=dict(site="yourbusiness.com")),
    dict(scene="score", spk="M", say="Fix the red, push the orange to green... and start the year ready.", cap="Red → orange → green", min=4.2, p=dict(site="yourbusiness.com", total=49, pillars=P2)),
    dict(scene="presenter", spk="F", say="New year. New score. Let's go.", cap="New year. New score.", p=dict(who="maya", name=MAYA, card="Let's go")),
    dict(scene="endscore", spk="M", say=f"Get yours free at {SITE}.", min=5.0, pad=0.8),
]

if __name__ == "__main__":
    for k in sys.argv[1:]:
        out, total = render(k, V[k]); print(k, round(total, 1), out, flush=True)
