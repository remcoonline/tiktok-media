import sys
sys.path.insert(0, "/tmp/ailf")
from engine import WHITE, GOLD, ORANGE, SKY
from engine2 import render
import engine3  # scan / score / engines / endscore scenes

# Week of 2026-12-27 · 12 slots (AM 14:30Z daily, PM 23:30Z Mon-Fri) · Dec 27 2026 - Jan 2 2027
# SCORE_TOWNS used this week: Cranford, Plainfield, Rahway
PH = "nine, oh, eight... three, three, two... nine, three, three, oh"
SITE = "A-I Lead Finders dot com"
SCORE_SITE = "A-I Lead Finders dot com, slash score"
MAYA = ("Maya", "AI Lead Finders"); DAN = ("Daniel", "AI Lead Finders")
EX1 = [("AI Crawlers & llms.txt", 72), ("Schema & Entities", 34), ("Authority Signals", 60), ("Content Clarity", 55)]
EX2 = [("AI Crawlers & llms.txt", 46), ("Schema & Entities", 30), ("Authority Signals", 62), ("Content Clarity", 68)]
EX3 = [("AI Crawlers & llms.txt", 80), ("Schema & Entities", 42), ("Authority Signals", 51), ("Content Clarity", 74)]

V = {}

# 2026-12-27 AM (Sun) — wholesalers · SMS follow-up (opted-in): follow-up stops after two texts
V["w7_two_texts"] = [
    dict(scene="presenter", spk="M", say="Wholesalers... if your follow-up stops after the second text... most of those sellers haven't even decided yet.", cap="Two texts, then nothing?", p=dict(who="daniel", name=DAN, card="Text #3 never sent")),
    dict(scene="slam", spk="F", say="They're not saying no. They're just... not ready yet.", cap="Not no. Not yet.", p=dict(lines=["NOT NO.", "NOT YET."], colors=[WHITE, ORANGE], stagger=0.5), min=2.6),
    dict(scene="presenter", spk="F", say="So our A-I keeps the follow-up going for you... friendly texts, only to sellers who opted in.", cap="Opted-in SMS follow-up", p=dict(who="maya", name=MAYA, card="Keeps following up")),
    dict(scene="contact", spk="F", say=f"Want your follow-up on autopilot? Call {PH}.", min=3.8, p=dict(head="Keep it going", sub="Book your strategy call")),
    dict(scene="slam", spk="M", say="So what happens on text number five?", cap="Text number five…", p=dict(lines=["TEXT", "NUMBER FIVE?"], colors=[WHITE, GOLD], stagger=0.5), min=2.2),
    dict(scene="sms", spk="F", say="Sometimes... that's when they finally write back. And they can reply STOP anytime.", cap="Opted-in · Reply STOP anytime", min=5.6,
         p=dict(who="Denise · Seller", stop=True, step=1.0, msgs=[("me", "Hi Denise, checking in on the house on Linden Ave. Any plans for the new year?"),
              ("them", "Actually yes. Thinking about selling"), ("me", "Happy to talk options. Does Tuesday work?"), ("them", "Tuesday afternoon works")])),
    dict(scene="checks", spk="M", say="The deals you close... often come from the follow-up nobody else bothered to send.", cap="From the follow-up others skip", min=3.8,
         p=dict(title="Assignment fees", memos=["Assignment fee · 14 Linden Ave", "Assignment fee · 9 Spruce St", "Assignment fee · 52 Ridge Rd"])),
    dict(scene="presenter", spk="F", say="Don't stop at two. Let the system keep going.", cap="Don't stop at two.", p=dict(who="maya", name=MAYA, card="Keep going")),
    dict(scene="end", spk="M", say=f"Book your strategy call at {SITE}, or call {PH}.", min=5.8, pad=0.8, p=dict(sub="Wholesalers · Investors · Realtors")),
]

# 2026-12-28 AM — SCORE · realtor · Cranford
V["s7_cranford_realtor"] = [
    dict(scene="engines", spk="F", say="Somebody in Cranford asks A-I... who's the best realtor around here? Is it you?", cap="Who does AI recommend?", min=3.6,
         p=dict(q="\"Best realtor in Cranford?\"", a1="Recommends:", a2="You? Or a competitor?")),
    dict(scene="presenter", spk="M", say="Realtors... if you've never checked, you're guessing. Stop guessing.", cap="Stop guessing", p=dict(who="daniel", name=DAN, card="Stop guessing")),
    dict(scene="presenter", spk="F", say="Run our free A-I Visibility Score. It takes about ten seconds.", cap="Free AI Visibility Score", p=dict(who="maya", name=MAYA, card="Free · 10 seconds")),
    dict(scene="scan", spk="F", say="Put in your website... tap scan... it checks the live site.", cap="Live site scan", min=3.6, p=dict(site="yourrealty.com")),
    dict(scene="score", spk="M", say="You get a score... and point-by-point evidence on what A-I can and can't read.", cap="Point-by-point evidence", min=4.4, p=dict(site="Example · yourrealty.com", total=55, pillars=EX1)),
    dict(scene="presenter", spk="M", say="Know your score... before the next buyer in Cranford asks.", cap="Know your score", p=dict(who="daniel", name=DAN, card="Know your score")),
    dict(scene="endscore", spk="F", say=f"Comment SCORE and we'll send you the link. Or go to {SCORE_SITE}.", min=5.4, pad=0.8),
]

# 2026-12-28 PM — wholesalers · AI voice agent: old voicemail greeting, sellers calling after work (meeting story)
V["w7_old_greeting"] = [
    dict(scene="meeting", spk="M", say="Wholesalers... if a seller calls after work and hears a voicemail greeting you recorded years ago... they're not leaving a message.", cap="Old voicemail greeting?", p=dict(state="ring", title="Incoming call · Seller", sub="6:40 PM · After work")),
    dict(scene="presenter", spk="F", say="They hang up... and call the next number on their list. Can you blame them?", cap="They call the next number", p=dict(who="maya", name=MAYA, card="Next number")),
    dict(scene="presenter", spk="M", say="Our A-I voice agent answers 24/7... asks about the house and the timeline... and books the call for you.", cap="AI voice agent answers 24/7", p=dict(who="daniel", name=DAN, card="Always answered")),
    dict(scene="contact", spk="F", say=f"Want to hear it pick up? Call {PH}.", min=3.8, p=dict(head="Hear it live", sub="Call and talk to our AI")),
    dict(scene="slam", spk="M", say="So instead of a voicemail... what do you get?", cap="Instead of a voicemail…", p=dict(lines=["NO MORE", "VOICEMAIL."], colors=[WHITE, GOLD], stagger=0.5), min=2.4),
    dict(scene="qualify", spk="F", say="Notes from the call... and a seller already on your calendar.", cap="Seller call, booked", min=3.8,
         p=dict(items=["Inherited the house", "Wants to sell as-is", "Free Wednesday"], day="WEDNESDAY", slot=1, appt="Seller call · Booked by AI")),
    dict(scene="drone", spk="M", say="More properties worth a look... without missing the call.", cap="More properties to review", min=3.8,
         p=dict(tags=["As-is", "Call booked", "Vacant"], title="Your next deals", place="UNION COUNTY, NJ")),
    dict(scene="presenter", spk="F", say="Retire the old greeting. Let A-I answer.", cap="Retire the old greeting.", p=dict(who="maya", name=MAYA, card="Let AI answer")),
    dict(scene="end", spk="M", say=f"Book your strategy call at {SITE}, or call {PH}.", min=5.8, pad=0.8, p=dict(sub="Wholesalers · Investors · Realtors")),
]

# 2026-12-29 AM — investors · CRM + pipeline setup: three spreadsheets and your memory
V["w7_three_spreadsheets"] = [
    dict(scene="presenter", spk="M", say="Investors... if your deal pipeline lives in three spreadsheets and your memory... a seller already slipped through the cracks.", cap="Three spreadsheets + memory?", p=dict(who="daniel", name=DAN, card="Tab 1, Tab 2, Tab 3…")),
    dict(scene="slam", spk="F", say="Which tab was that seller on again? Exactly.", cap="Which tab was it?", p=dict(lines=["WHICH", "TAB?"], colors=[WHITE, ORANGE], stagger=0.5), min=2.4),
    dict(scene="presenter", spk="F", say="We set up your C-R-M and pipeline for you... every seller, every call, every next step, in one place.", cap="CRM + pipeline, set up for you", p=dict(who="maya", name=MAYA, card="One place")),
    dict(scene="contact", spk="F", say=f"Want one system before January? Call {PH}.", min=3.8, p=dict(head="Get organized", sub="Book your strategy call")),
    dict(scene="slam", spk="M", say="So what does that look like on a Monday morning?", cap="Monday morning…", p=dict(lines=["MONDAY", "MORNING?"], colors=[WHITE, GOLD], stagger=0.5), min=2.4),
    dict(scene="pipeline", spk="F", say="New seller in... contacted... booked. You can see it move.", cap="New. Contacted. Booked.", min=4.2, p=dict(card="Ray · New seller", title="Your pipeline")),
    dict(scene="inventory", spk="M", say="Every property you're working... on one screen. No more hunting through tabs.", cap="One screen. No tabs.", min=3.6, p=dict(title="Your deal pipeline",
         items=[("2-fam · Hillside", "Appointment"), ("Cape · Garwood", "New seller"), ("Ranch · Clark", "Under contract"), ("Colonial · Union", "New seller"), ("Duplex · Elizabeth", "Appointment"), ("Split · Kenilworth", "Assigned")])),
    dict(scene="presenter", spk="M", say="Close the spreadsheets. Open one pipeline.", cap="One pipeline.", p=dict(who="daniel", name=DAN, card="Build it")),
    dict(scene="end", spk="F", say=f"Book your strategy call at {SITE}. Or call {PH}.", min=5.8, pad=0.8, p=dict(sub="Investors · Flippers · Buy-and-hold")),
]

# 2026-12-29 PM — realtors · done-for-you ads: 'Just Listed' post, only other agents comment (couch story)
V["w7_agents_comment"] = [
    dict(scene="presenter", spk="F", say="Realtors... if you post 'Just Listed' and the only comments are from other agents... your marketing isn't reaching sellers.", cap="Only agents comment?", p=dict(who="maya", name=MAYA, card="\"Congrats!\" — another agent")),
    dict(scene="couch", spk="M", say="Meanwhile, after dinner... a homeowner's on the couch, scrolling... wondering what their house is worth.", cap="Homeowners scrolling after dinner", p=dict(clock="8:50 PM")),
    dict(scene="presenter", spk="F", say="We run your ads and outreach for you... done for you. Then our A-I follows up with everyone who reaches out.", cap="Done-for-you ads + outreach", p=dict(who="maya", name=MAYA, card="Done for you")),
    dict(scene="contact", spk="F", say=f"Want your ads in front of homeowners? Call {PH}.", min=3.6, p=dict(head="Get seen", sub="Book your strategy call")),
    dict(scene="slam", spk="M", say="So what happens when a homeowner taps?", cap="When they tap…", p=dict(lines=["THEY", "TAP..."], colors=[WHITE, GOLD], stagger=0.5), min=2.4),
    dict(scene="form", spk="F", say="A quick form... and they're in your pipeline before they close the app.", cap="Straight into your pipeline", min=3.4),
    dict(scene="inventory", spk="M", say="Listing consults, home value questions, showings... lined up.", cap="Conversations lined up", min=3.6, p=dict(title="Your week ahead", deals=False,
         items=[("21 Elm Ter", "Listing"), ("8 Brook Ln", "Appointment"), ("47 Prospect St", "Showing"), ("3 Fern Ct", "New seller"), ("60 North Ave", "Listing"), ("12 Vine St", "Appointment")])),
    dict(scene="presenter", spk="F", say="Let the agents keep commenting. We'll bring the sellers.", cap="We'll bring the sellers.", p=dict(who="maya", name=MAYA, card="Sellers, not agents")),
    dict(scene="end", spk="M", say=f"Book your strategy call at {SITE}, or call {PH}.", min=5.8, pad=0.8),
]

# 2026-12-30 AM — SCORE · wholesaler/investor · Plainfield
V["s7_plainfield_buyers"] = [
    dict(scene="engines", spk="M", say="A homeowner in Plainfield asks A-I... who buys houses fast? Does your company come up?", cap="Who does AI recommend?", min=3.8,
         p=dict(q="\"Who buys houses fast in Plainfield?\"", a1="Recommends:", a2="You? Or a competitor?")),
    dict(scene="presenter", spk="M", say="Wholesalers and investors... don't guess on this one.", cap="Stop guessing", p=dict(who="daniel", name=DAN, card="Stop guessing")),
    dict(scene="presenter", spk="F", say="Our free A-I Visibility Score checks your site in about ten seconds.", cap="Free AI Visibility Score", p=dict(who="maya", name=MAYA, card="Free · 10 seconds")),
    dict(scene="scan", spk="F", say="Type your website... run the scan... and watch it read the live site.", cap="Live site scan", min=3.6, p=dict(site="yourrealty.com")),
    dict(scene="score", spk="M", say="You'll see your score... and the evidence behind it, point by point.", cap="Point-by-point evidence", min=4.4, p=dict(site="Example · yourrealty.com", total=51, pillars=EX2)),
    dict(scene="presenter", spk="M", say="Know your score. Then fix what's in the way.", cap="Know your score", p=dict(who="daniel", name=DAN, card="Know your score")),
    dict(scene="endscore", spk="F", say=f"Comment SCORE and we'll send you the link. Or go to {SCORE_SITE}.", min=5.4, pad=0.8),
]

# 2026-12-30 PM — realtors · AI appointment setting: open house sign-in sheet still in the car
V["w7_signin_sheet"] = [
    dict(scene="presenter", spk="M", say="Realtors... if your open house sign-in sheet is still sitting in your car from last weekend... those visitors are touring with someone else.", cap="Sign-in sheet still in the car?", p=dict(who="daniel", name=DAN, card="Passenger seat, week 2")),
    dict(scene="slam", spk="F", say="Twelve names. Zero follow-ups. Sound familiar?", cap="Names. No follow-ups.", p=dict(lines=["TWELVE NAMES.", "NO CALLS."], colors=[WHITE, ORANGE], stagger=0.5), min=2.6),
    dict(scene="presenter", spk="F", say="Our A-I appointment setter reaches out to the people who said yes to hearing from you... and books the next conversation.", cap="AI appointment setting", p=dict(who="maya", name=MAYA, card="We book it")),
    dict(scene="contact", spk="F", say=f"Want your open house leads followed up? Call {PH}.", min=3.8, p=dict(head="Follow up", sub="Book your strategy call")),
    dict(scene="slam", spk="M", say="So what's on your calendar by Monday?", cap="By Monday…", p=dict(lines=["BY", "MONDAY?"], colors=[WHITE, GOLD], stagger=0.5), min=2.2),
    dict(scene="qualify", spk="F", say="A buyer consult... booked, with notes on what they're looking for.", cap="Buyer consult, booked", min=3.8,
         p=dict(items=["Visited your open house", "Pre-approval in progress", "Free Saturday morning"], day="SATURDAY", slot=0, appt="Buyer consult · Booked by AI")),
    dict(scene="inventory", spk="M", say="Showings, consults, new listings... the week fills in.", cap="Your week fills in", min=3.6, p=dict(title="Your week ahead", deals=False,
         items=[("5 Locust Ave", "Showing"), ("30 Lenox Rd", "Appointment"), ("17 Walnut Pl", "Listing"), ("2 Myrtle Ave", "Showing"), ("44 Harding Rd", "Appointment"), ("9 Coolidge St", "Listing")])),
    dict(scene="presenter", spk="F", say="Take the sheet out of the car. We'll handle the follow-up.", cap="We'll handle the follow-up.", p=dict(who="maya", name=MAYA, card="Handled")),
    dict(scene="end", spk="M", say=f"Book your strategy call at {SITE}, or call {PH}.", min=5.8, pad=0.8),
]

# 2026-12-31 AM — wholesalers · motivated seller prospecting: skip tracing at midnight, disconnected numbers
V["w7_disconnected"] = [
    dict(scene="presenter", spk="F", say="Wholesalers... if you're up at midnight dialing a list... and half the numbers are disconnected... your effort isn't the problem. The list is.", cap="Half the numbers disconnected?", p=dict(who="maya", name=MAYA, card="\"Not in service\"")),
    dict(scene="slam", spk="M", say="Disconnected. Wrong number. Disconnected again.", cap="Wrong number. Again.", p=dict(lines=["DISCONNECTED.", "AGAIN."], colors=[WHITE, ORANGE], stagger=0.5), min=2.6),
    dict(scene="map", spk="F", say="We build your motivated seller list around your target area... then our A-I reaches out to find who's open to talking.", cap="Motivated seller prospecting", min=4.6,
         p=dict(title="Your target area", tags=["Vacant", "Tired landlord", "Behind on repairs", "Inherited"])),
    dict(scene="contact", spk="F", say=f"Want a better list for the new year? Call {PH}.", min=3.8, p=dict(head="Better list", sub="Book your strategy call")),
    dict(scene="slam", spk="M", say="So what do you start January with?", cap="January starts with…", p=dict(lines=["START", "JANUARY..."], colors=[WHITE, GOLD], stagger=0.5), min=2.4),
    dict(scene="drone", spk="F", say="Properties flagged... owners who replied... and calls already booked.", cap="Owners who replied", min=4.2,
         p=dict(tags=["Replied", "Inherited", "Call booked"], title="Your list, from above", place="UNION COUNTY, NJ")),
    dict(scene="presenter", spk="M", say="Put the phone down tonight. Start the year with a real list.", cap="Start with a real list.", p=dict(who="daniel", name=DAN, card="Real list")),
    dict(scene="end", spk="F", say=f"Book your strategy call at {SITE}. Or call {PH}.", min=5.8, pad=0.8, p=dict(sub="Wholesalers · Investors · Realtors")),
]

# 2026-12-31 PM — investors · done-for-you ads + outreach: 'after the holidays' plan (couch story)
V["w7_after_holidays_plan"] = [
    dict(scene="presenter", spk="M", say="Investors... if your marketing plan was 'I'll get to it after the holidays'... well... the holidays end tonight.", cap="'After the holidays' is tonight", p=dict(who="daniel", name=DAN, card="After the holidays = now")),
    dict(scene="couch", spk="F", say="And somewhere, a homeowner's on the couch... thinking about the new year. And that house they're tired of fixing.", cap="New year. Same old house.", p=dict(clock="9:30 PM")),
    dict(scene="presenter", spk="F", say="We run your ads and outreach for you... done for you. And our A-I follows up with every seller who responds.", cap="Done-for-you ads + outreach", p=dict(who="maya", name=MAYA, card="Done for you")),
    dict(scene="contact", spk="F", say=f"Want your marketing running in January? Call {PH}.", min=3.8, p=dict(head="Start now", sub="Book your strategy call")),
    dict(scene="slam", spk="M", say="So when that homeowner sees your ad?", cap="When they see your ad…", p=dict(lines=["THEY SEE", "YOUR AD..."], colors=[WHITE, GOLD], stagger=0.5), min=2.4),
    dict(scene="form", spk="F", say="They fill out a quick form... and our A-I starts the conversation for you.", cap="AI starts the conversation", min=3.4),
    dict(scene="drone", spk="M", say="And you're looking at properties... instead of planning to.", cap="Properties to review", min=3.8,
         p=dict(tags=["Fixer", "Seller replied", "Call booked"], title="Your next projects", place="MIDDLESEX COUNTY, NJ")),
    dict(scene="presenter", spk="M", say="Enjoy tonight. Your marketing will be working tomorrow.", cap="Working tomorrow.", p=dict(who="daniel", name=DAN, card="Happy New Year")),
    dict(scene="end", spk="F", say=f"Book your strategy call at {SITE}. Or call {PH}.", min=5.8, pad=0.8, p=dict(sub="Investors · Flippers · Buy-and-hold")),
]

# 2027-01-01 AM — wholesalers · AI appointment setting: phone buzzing during a closing (meeting story)
V["w7_closing_buzz"] = [
    dict(scene="meeting", spk="F", say="Wholesalers... if your phone keeps buzzing with sellers while you're at a closing... you're picking between today's deal and the next one.", cap="Phone buzzing at the closing?", p=dict(state="ring", title="Incoming call · Seller", sub="While you're at a closing")),
    dict(scene="presenter", spk="M", say="You can't walk out of a closing. But that seller won't wait forever... will they?", cap="They won't wait forever", p=dict(who="daniel", name=DAN, card="Bad timing")),
    dict(scene="presenter", spk="F", say="Our A-I appointment setter talks to those sellers for you... and books the call for when you're free.", cap="AI appointment setting", p=dict(who="maya", name=MAYA, card="We book it")),
    dict(scene="contact", spk="F", say=f"Want both deals? Call {PH}.", min=3.6, p=dict(head="Keep both", sub="Book your strategy call")),
    dict(scene="slam", spk="M", say="So when you walk out of that closing?", cap="After the closing…", p=dict(lines=["AFTER THE", "CLOSING..."], colors=[WHITE, GOLD], stagger=0.5), min=2.4),
    dict(scene="qualify", spk="F", say="The next seller is already booked... with notes, ready for you.", cap="Next seller, booked", min=3.8,
         p=dict(items=["Tired landlord", "Tenant moving out", "Wants to talk Friday"], day="FRIDAY", slot=2, appt="Seller call · Booked by AI")),
    dict(scene="checks", spk="M", say="One deal closing... the next one lined up.", cap="Next deal, lined up", min=3.6,
         p=dict(title="Assignment fees", memos=["Assignment fee · 6 Grove St", "Assignment fee · 81 Mill Rd", "Assignment fee · 23 Center St"])),
    dict(scene="presenter", spk="F", say="Finish the closing. We'll book the next seller.", cap="We'll book the next one.", p=dict(who="maya", name=MAYA, card="Next one, booked")),
    dict(scene="end", spk="M", say=f"Book your strategy call at {SITE}, or call {PH}.", min=5.8, pad=0.8, p=dict(sub="Wholesalers · Investors · Realtors")),
]

# 2027-01-01 PM — SCORE · general · Rahway
V["s7_rahway_asked"] = [
    dict(scene="engines", spk="F", say="I asked Chat G-P-T for the best realtor in Rahway. Did it name you... or somebody else?", cap="Who does AI recommend?", min=3.6,
         p=dict(q="\"Best realtor in Rahway?\"", a1="Recommends:", a2="You? Or a competitor?")),
    dict(scene="presenter", spk="M", say="New year... new rule. Stop guessing.", cap="Stop guessing", p=dict(who="daniel", name=DAN, card="Stop guessing")),
    dict(scene="presenter", spk="F", say="Check your free A-I Visibility Score. About ten seconds.", cap="Free AI Visibility Score", p=dict(who="maya", name=MAYA, card="Free · 10 seconds")),
    dict(scene="scan", spk="F", say="Enter your site... hit scan... done.", cap="Live site scan", min=3.6, p=dict(site="yourrealty.com")),
    dict(scene="score", spk="M", say="You'll see your score... and exactly what's helping, and what's hurting.", cap="Point-by-point evidence", min=4.4, p=dict(site="Example · yourrealty.com", total=62, pillars=EX3)),
    dict(scene="presenter", spk="M", say="Know your score. Start the year with the facts.", cap="Know your score", p=dict(who="daniel", name=DAN, card="Know your score")),
    dict(scene="endscore", spk="F", say=f"Comment SCORE and we'll send you the link. Or go to {SCORE_SITE}.", min=5.4, pad=0.8),
]

# 2027-01-02 AM (Sat) — realtors · AI voice agent: yard-sign call on a Saturday morning
V["w7_yard_sign"] = [
    dict(scene="presenter", spk="F", say="Realtors... if someone calls the number on your yard sign Saturday morning and gets voicemail... they just call the next sign down the street.", cap="Yard sign call, then voicemail?", p=dict(who="maya", name=MAYA, card="Next sign, please")),
    dict(scene="call", spk="M", say="Saturday. You're at another showing... and that call just rolled to voicemail.", cap="Saturday. Missed call.", p=dict(state="missed", who="Buyer · Yard sign", sub="Missed call · 10:15 AM")),
    dict(scene="presenter", spk="F", say="Our A-I voice agent answers 24/7... answers questions about the listing... and books the showing.", cap="AI voice agent answers 24/7", p=dict(who="maya", name=MAYA, card="Every call answered")),
    dict(scene="contact", spk="F", say=f"Want to hear it answer? Call {PH}.", min=3.6, p=dict(head="Hear it live", sub="Call and talk to our AI")),
    dict(scene="slam", spk="M", say="So by the time you're back in the car?", cap="Back in the car…", p=dict(lines=["BACK IN", "THE CAR..."], colors=[WHITE, GOLD], stagger=0.5), min=2.4),
    dict(scene="qualify", spk="F", say="A showing on your calendar... and a summary of what that buyer wants.", cap="Showing, booked", min=3.8,
         p=dict(items=["Saw your yard sign", "Wants a 3-bedroom", "Free Sunday afternoon"], day="SUNDAY", slot=1, appt="Showing · Booked by AI")),
    dict(scene="inventory", spk="M", say="Your listings, your showings... still moving on a Saturday.", cap="Still moving on Saturday", min=3.6, p=dict(title="Your weekend", deals=False,
         items=[("11 Raritan Rd", "Showing"), ("6 Chestnut St", "Listing"), ("29 Oak Knoll", "Appointment"), ("70 Wood Ave", "Showing"), ("3 Pleasant Pl", "Listing"), ("15 Hazel Ave", "Appointment")])),
    dict(scene="presenter", spk="M", say="Your sign works all weekend. Now your phone does too.", cap="Your phone works all weekend.", p=dict(who="daniel", name=DAN, card="Always answered")),
    dict(scene="end", spk="F", say=f"Book your strategy call at {SITE}. Or call {PH}.", min=5.8, pad=0.8),
]

if __name__ == "__main__":
    for k in sys.argv[1:]:
        out, total = render(k, V[k]); print(k, round(total, 1), out, flush=True)
