import sys
sys.path.insert(0, "/tmp/ailf")
from engine import WHITE, GOLD, ORANGE, SKY
from engine2 import render
import engine3

SITE = "A-I Lead Finders dot com, slash score"
MAYA = ("Maya", "AI Lead Finders"); DAN = ("Daniel", "AI Lead Finders")
P = [("AI Crawlers & llms.txt", 80), ("Schema & Entities", 35), ("Authority Signals", 65), ("Content Clarity", 58)]

V = {}
# General, all-industries version
V["aivs_general"] = [
    dict(scene="presenter", spk="F", say="Your customers are asking A-I who to call. Dentists, roofers, lawyers, restaurants... every kind of business.", cap="Customers ask AI who to call", p=dict(who="maya", name=MAYA, card="Every business")),
    dict(scene="engines", spk="M", say="Best dentist near me?", cap="\"Best dentist near me?\"", min=2.4, p=dict(q="\"Best dentist near me?\"", a2="You? Or a competitor?")),
    dict(scene="engines", spk="F", say="Who fixes roofs in my area?", cap="\"Roofer in my area?\"", min=2.4, p=dict(q="\"Who fixes roofs in my area?\"", a2="You? Or a competitor?")),
    dict(scene="engines", spk="M", say="Good lawyer near me? Is your business in the answer?", cap="Is your business in the answer?", min=3.0, p=dict(q="\"Good lawyer near me?\"", a2="You? Or a competitor?")),
    dict(scene="slam", spk="F", say="If A-I can't read your website... it can't recommend you.", cap="Can't read it = can't recommend you", p=dict(lines=["CAN'T READ IT?", "CAN'T NAME YOU."], colors=[WHITE, ORANGE], stagger=0.5), min=2.8),
    dict(scene="presenter", spk="M", say="So we built the free A-I Visibility Score. For any business, any industry.", cap="Free · any business, any industry", p=dict(who="daniel", name=DAN, card="Any industry")),
    dict(scene="scan", spk="F", say="Enter your website... and in about ten seconds it checks your live site the way A-I engines read it.", cap="Live scan · ~10 seconds", min=4.0, p=dict(site="yourbusiness.com")),
    dict(scene="score", spk="M", say="You get an A-E-O readiness score, color coded, with the evidence behind every point.", cap="Color-coded AEO score", min=4.4, p=dict(site="yourbusiness.com", total=60, pillars=P)),
    dict(scene="presenter", spk="F", say="Plus your top fixes, emailed to you. Stop guessing. Know your score.", cap="Top fixes emailed to you", p=dict(who="maya", name=MAYA, card="Know your score")),
    dict(scene="endscore", spk="M", say=f"Get yours free at {SITE}.", min=5.0, pad=0.8, p=dict(sub="Any business · about 10 seconds")),
]

if __name__ == "__main__":
    for k in sys.argv[1:]:
        out, total = render(k, V[k]); print(k, round(total, 1), out, flush=True)
