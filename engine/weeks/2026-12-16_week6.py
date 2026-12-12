import sys
sys.path.insert(0, "/tmp/ailf")
from engine import WHITE, GOLD, ORANGE, SKY
from engine2 import render
import engine3  # scan / score / engines / endscore scenes

# Week of 2026-12-16 · 12 slots (AM 14:30Z daily, PM 23:30Z Mon-Fri)
# SCORE_TOWNS used this week: Elizabeth, Linden, Westfield
PH = "nine, oh, eight... three, three, two... nine, three, three, oh"
SITE = "A-I Lead Finders dot com"
SCORE_SITE = "A-I Lead Finders dot com, slash score"
MAYA = ("Maya", "AI Lead Finders"); DAN = ("Daniel", "AI Lead Finders")
EX1 = [("AI Crawlers & llms.txt", 78), ("Schema & Entities", 38), ("Authority Signals", 64), ("Content Clarity", 52)]
EX2 = [("AI Crawlers & llms.txt", 50), ("Schema & Entities", 28), ("Authority Signals", 58), ("Content Clarity", 70)]
EX3 = [("AI Crawlers & llms.txt", 82), ("Schema & Entities", 45), ("Authority Signals", 55), ("Content Clarity", 76)]

V = {}

# 2026-12-16 AM — wholesalers · SMS follow-up (opted-in): sticky-note follow-up
V["w6_sticky_followup"] = [
    dict(scene="presenter", spk="M", say="Wholesalers... if your follow-up system is a sticky note that says 'call back later'... that seller is talking to whoever actually did.", cap="Your follow-up is a sticky note?", p=dict(who="daniel", name=DAN, card="Call back… later?")),
    dict(scene="slam", spk="F", say="Later turns into next week. Next week turns into... never.", cap="Later. Next week. Never.", p=dict(lines=["LATER...", "NEVER."], colors=[WHITE, ORANGE], stagger=0.5), min=2.6),
    dict(scene="presenter", spk="F", say="So our A-I sends friendly text follow-ups for you... only to sellers who opted in. On time. Every time.", cap="Opted-in SMS follow-up", p=dict(who="maya", name=MAYA, card="No more sticky notes")),
    dict(scene="contact", spk="F", say=f"Want your follow-up handled? Call {PH}.", min=3.8, p=dict(head="Follow up", sub="Book your strategy call")),
    dict(scene="slam", spk="M", say="So what does it actually say to them?", cap="What does it say?", p=dict(lines=["WHAT DOES", "IT SAY?"], colors=[WHITE, GOLD], stagger=0.5), min=2.2),
    dict(scene="sms", spk="F", say="Something simple... and they can reply STOP anytime. If they're ready, it sets up a call.", cap="Opted-in · Reply STOP anytime", min=5.6,
         p=dict(who="Marcus · Seller", stop=True, step=1.0, msgs=[("me", "Hi Marcus, following up on the house on Walnut St. Still open to an offer?"),
              ("them", "Yeah, still thinking about it"), ("me", "No rush. Want to talk this week?"), ("them", "Wednesday morning is good")])),
    dict(scene="checks", spk="M", say="And the deals you close... start with the follow-up you didn't forget.", cap="It starts with the follow-up", min=3.6,
         p=dict(title="Assignment fees", memos=["Assignment fee · 21 Walnut St", "Assignment fee · 8 Chestnut Ave", "Assignment fee · 77 Poplar Rd"])),
    dict(scene="presenter", spk="F", say="Throw out the sticky notes. Let the system follow up.", cap="Throw out the sticky notes.", p=dict(who="maya", name=MAYA, card="Let it follow up")),
    dict(scene="end", spk="M", say=f"Book your strategy call at {SITE}, or call {PH}.", min=5.8, pad=0.8, p=dict(sub="Wholesalers · Investors · Realtors")),
]

# 2026-12-16 PM — SCORE · realtor · Elizabeth
V["s6_elizabeth_realtor"] = [
    dict(scene="engines", spk="F", say="Somebody in Elizabeth just asked A-I... who's the best realtor in town? Did it say your name?", cap="Who does AI recommend?", min=3.6,
         p=dict(q="\"Best realtor in Elizabeth?\"", a1="Recommends:", a2="You? Or a competitor?")),
    dict(scene="presenter", spk="M", say="Realtors... if you don't know what it says about you, you're just guessing.", cap="Stop guessing", p=dict(who="daniel", name=DAN, card="Stop guessing")),
    dict(scene="presenter", spk="F", say="Our free A-I Visibility Score checks your website in about ten seconds.", cap="Free AI Visibility Score", p=dict(who="maya", name=MAYA, card="Free · 10 seconds")),
    dict(scene="scan", spk="F", say="Type in your site... hit scan.", cap="Live site scan", min=3.6, p=dict(site="yourrealty.com")),
    dict(scene="score", spk="M", say="You get a score... with point-by-point evidence on what's helping, and what's not.", cap="Point-by-point evidence", min=4.4, p=dict(site="Example · yourrealty.com", total=58, pillars=EX1)),
    dict(scene="presenter", spk="M", say="Know your score. Then fix what's holding you back.", cap="Know your score", p=dict(who="daniel", name=DAN, card="Know your score")),
    dict(scene="endscore", spk="F", say=f"Comment SCORE and we'll send you the link. Or go to {SCORE_SITE}.", min=5.4, pad=0.8),
]

# 2026-12-17 AM — realtors · AI voice agent: voicemail during showings (meeting story)
V["w6_showing_voicemail"] = [
    dict(scene="meeting", spk="F", say="Realtors... if your phone goes to voicemail every time you're in a showing... that buyer is already dialing the next agent.", cap="Voicemail during showings?", p=dict(state="ring", title="Incoming call · Buyer", sub="While you're in a showing")),
    dict(scene="presenter", spk="M", say="You can't stop a showing to grab the phone. But you can't ignore it either... right?", cap="Can't pick up. Can't ignore it.", p=dict(who="daniel", name=DAN, card="Stuck?")),
    dict(scene="presenter", spk="F", say="Our A-I voice agent answers for you, 24/7... asks what they need, and books the next step.", cap="AI voice agent answers 24/7", p=dict(who="maya", name=MAYA, card="Always answered")),
    dict(scene="contact", spk="F", say=f"Want to hear it answer a call? Call {PH}.", min=3.8, p=dict(head="Hear it live", sub="Call and talk to our AI")),
    dict(scene="slam", spk="M", say="So when the showing's over... what's waiting for you?", cap="After the showing…", p=dict(lines=["AFTER THE", "SHOWING..."], colors=[WHITE, GOLD], stagger=0.5), min=2.4),
    dict(scene="qualify", spk="F", say="A quick summary of the call... and a time already on your calendar.", cap="Next showing, booked", min=3.8,
         p=dict(items=["Saw your listing", "Wants a second look", "Free Thursday evening"], day="THURSDAY", slot=2, appt="Showing · Booked by AI")),
    dict(scene="inventory", spk="M", say="Your listings, your showings, your new buyers... all moving, even mid-showing.", cap="Your week, still moving", min=3.6, p=dict(title="Your week ahead", deals=False,
         items=[("14 Grant Ave", "Showing"), ("6 Oakwood Rd", "Listing"), ("39 Spring St", "Appointment"), ("2 Hawthorn Ct", "Showing"), ("71 Sylvan Pl", "New seller"), ("10 Bell Dr", "Appointment")])),
    dict(scene="presenter", spk="F", say="Stay in the showing. We'll get the phone.", cap="Stay in the showing.", p=dict(who="maya", name=MAYA, card="We've got it")),
    dict(scene="end", spk="M", say=f"Book your strategy call at {SITE}, or call {PH}.", min=5.8, pad=0.8),
]

# 2026-12-17 PM — wholesalers · motivated seller prospecting: driving for dollars after dinner
V["w6_flashlight_list"] = [
    dict(scene="presenter", spk="M", say="Wholesalers... if you're still driving around after dinner with a flashlight, writing down addresses... you're working way too hard for one list.", cap="Flashlight list after dinner?", p=dict(who="daniel", name=DAN, card="Too hard")),
    dict(scene="slam", spk="F", say="Cold car. Dark streets. And a notebook full of maybes.", cap="A notebook full of maybes", p=dict(lines=["DARK STREETS.", "MAYBE LIST."], colors=[WHITE, ORANGE], stagger=0.5), min=2.6),
    dict(scene="map", spk="F", say="We build your motivated seller list for you... around your target area, and the kind of properties you want.", cap="Motivated seller prospecting", min=4.4,
         p=dict(title="Your target area", tags=["Vacant", "Tired landlord", "Needs repairs", "Out-of-state owner"])),
    dict(scene="contact", spk="F", say=f"Want your list built for you? Call {PH}.", min=3.6, p=dict(head="Skip the drive", sub="Book your strategy call")),
    dict(scene="slam", spk="M", say="So what do you get instead of a flashlight?", cap="Instead of a flashlight…", p=dict(lines=["INSTEAD OF A", "FLASHLIGHT?"], colors=[WHITE, GOLD], stagger=0.5), min=2.4),
    dict(scene="drone", spk="F", say="Properties flagged on a map... and our A-I reaching out to find the owners open to talking.", cap="Flagged for you", min=4.2,
         p=dict(tags=["Vacant", "Open to talk", "Call booked"], title="Your list, from above", place="UNION COUNTY, NJ")),
    dict(scene="presenter", spk="M", say="Stay home tonight. Let the list come to you.", cap="Stay home tonight.", p=dict(who="daniel", name=DAN, card="Stay warm")),
    dict(scene="end", spk="F", say=f"Book your strategy call at {SITE}. Or call {PH}.", min=5.8, pad=0.8, p=dict(sub="Wholesalers · Investors · Realtors")),
]

# 2026-12-19 AM — SCORE · wholesaler/investor · Linden
V["s6_linden_buyers"] = [
    dict(scene="engines", spk="M", say="A homeowner in Linden asks A-I... who buys houses fast around here? Is your company in that answer?", cap="Who does AI recommend?", min=3.8,
         p=dict(q="\"Who buys houses fast in Linden?\"", a1="Recommends:", a2="You? Or a competitor?")),
    dict(scene="presenter", spk="M", say="Wholesalers... investors... stop guessing.", cap="Stop guessing", p=dict(who="daniel", name=DAN, card="Stop guessing")),
    dict(scene="presenter", spk="F", say="Run our free A-I Visibility Score. It takes about ten seconds.", cap="Free AI Visibility Score", p=dict(who="maya", name=MAYA, card="Free · 10 seconds")),
    dict(scene="scan", spk="F", say="It scans your live website... the way A-I engines read it.", cap="Live site scan", min=3.6, p=dict(site="yourrealty.com")),
    dict(scene="score", spk="M", say="Then it shows your score... and the evidence, point by point.", cap="Point-by-point evidence", min=4.4, p=dict(site="Example · yourrealty.com", total=52, pillars=EX2)),
    dict(scene="presenter", spk="M", say="Know your score... before the next seller asks.", cap="Know your score", p=dict(who="daniel", name=DAN, card="Know your score")),
    dict(scene="endscore", spk="F", say=f"Comment SCORE and we'll send you the link. Or go to {SCORE_SITE}.", min=5.4, pad=0.8),
]

# 2026-12-18 PM — realtors · done-for-you ads: end of workday, three likes (couch story)
V["w6_three_likes"] = [
    dict(scene="presenter", spk="F", say="Realtors... if your last post got three likes... and one of them was your mom... your marketing needs some help.", cap="Three likes. One was Mom.", p=dict(who="maya", name=MAYA, card="Love you, Mom")),
    dict(scene="couch", spk="M", say="Meanwhile, end of the workday... a couple's on the couch, scrolling homes. And they never see you.", cap="They never see you", p=dict(clock="7:40 PM")),
    dict(scene="presenter", spk="F", say="We run your ads and outreach for you... done for you. And our A-I follows up as soon as someone reaches out.", cap="Done-for-you ads + outreach", p=dict(who="maya", name=MAYA, card="Done for you")),
    dict(scene="contact", spk="F", say=f"Want to show up on their screen? Call {PH}.", min=3.6, p=dict(head="Get seen", sub="Book your strategy call")),
    dict(scene="slam", spk="M", say="So what happens when they finally see your ad?", cap="When they see your ad…", p=dict(lines=["THEY SEE", "YOUR AD..."], colors=[WHITE, GOLD], stagger=0.5), min=2.4),
    dict(scene="form", spk="F", say="They tap... fill out a quick form... and land right in your pipeline.", cap="Straight into your pipeline", min=3.4),
    dict(scene="inventory", spk="M", say="Listing consults, showings, new conversations... lined up.", cap="Conversations lined up", min=3.6, p=dict(title="Your week ahead", deals=False,
         items=[("18 Maple Ter", "Listing"), ("5 Laurel Dr", "Showing"), ("62 Park Ave", "Appointment"), ("9 Willow Ln", "New seller"), ("33 Ash St", "Showing"), ("4 Pine Ct", "Appointment")])),
    dict(scene="presenter", spk="F", say="Your mom will still like your posts. Now so will buyers.", cap="Mom and buyers.", p=dict(who="maya", name=MAYA, card="Get seen")),
    dict(scene="end", spk="M", say=f"Book your strategy call at {SITE}, or call {PH}.", min=5.8, pad=0.8),
]

# 2026-12-18 AM — investors · AI appointment setting: calls between the job site and the hardware store
V["w6_hardware_store"] = [
    dict(scene="presenter", spk="M", say="Investors... if your seller calls happen somewhere between the job site and the hardware store... you're not taking those calls. You're missing them.", cap="Seller calls at the hardware store?", p=dict(who="daniel", name=DAN, card="Aisle 12")),
    dict(scene="call", spk="F", say="Friday. Drywall in the cart... and a seller is calling. Again.", cap="Friday. Seller calling.", p=dict(state="missed", who="Seller · Called back", sub="Missed call · 10:42 AM")),
    dict(scene="presenter", spk="F", say="Our A-I appointment setter follows up with your sellers... has the first conversation... and books the call when you're actually free.", cap="AI appointment setting", p=dict(who="maya", name=MAYA, card="We book it")),
    dict(scene="contact", spk="F", say=f"Want seller calls booked for you? Call {PH}.", min=3.6, p=dict(head="Get booked", sub="Book your strategy call")),
    dict(scene="slam", spk="M", say="So by the time you're back in the truck?", cap="Back in the truck…", p=dict(lines=["BACK IN", "THE TRUCK..."], colors=[WHITE, GOLD], stagger=0.5), min=2.4),
    dict(scene="qualify", spk="F", say="There's a seller ready to talk... on your calendar, at a time that works.", cap="Seller call, booked", min=3.8,
         p=dict(items=["Inherited property", "Needs a full rehab", "Wants to talk this week"], day="MONDAY", slot=1, appt="Seller call · Booked by AI")),
    dict(scene="drone", spk="M", say="More properties to look at... without leaving the job site.", cap="More properties to review", min=3.8,
         p=dict(tags=["Fixer", "Call booked", "Vacant"], title="Your next projects", place="MIDDLESEX COUNTY, NJ")),
    dict(scene="presenter", spk="F", say="Finish the rehab. We'll book the next one.", cap="Finish the rehab.", p=dict(who="maya", name=MAYA, card="Next one, booked")),
    dict(scene="end", spk="M", say=f"Book your strategy call at {SITE}, or call {PH}.", min=5.8, pad=0.8, p=dict(sub="Investors · Flippers · Buy-and-hold")),
]

# 2026-12-20 AM — wholesalers · AI voice agent: sellers call back after five
V["w6_after_five"] = [
    dict(scene="presenter", spk="F", say="Wholesalers... if your phones stop at five... but sellers call back at eight... who's picking up?", cap="Sellers call back at 8 PM", p=dict(who="maya", name=MAYA, card="Who picks up?")),
    dict(scene="call", spk="M", say="Because a missed call at night... is a seller who might not call twice.", cap="They might not call twice", p=dict(state="missed", who="Seller · Called back", sub="Missed call · 8:05 PM")),
    dict(scene="presenter", spk="F", say="Our A-I voice agent answers 24/7... asks about the property, the timeline... and books the ready sellers for you.", cap="AI voice agent answers 24/7", p=dict(who="maya", name=MAYA, card="Day or night")),
    dict(scene="contact", spk="F", say=f"Want to hear how it talks to a seller? Call {PH}.", min=3.8, p=dict(head="Hear it live", sub="Call and talk to our AI")),
    dict(scene="slam", spk="M", say="So what's waiting for you the next morning?", cap="The next morning…", p=dict(lines=["NEXT", "MORNING..."], colors=[WHITE, GOLD], stagger=0.5), min=2.4),
    dict(scene="qualify", spk="F", say="A call summary... and a seller already booked on your calendar.", cap="Ready seller, booked", min=3.8,
         p=dict(items=["Behind on repairs", "Moving out of state", "Wants an offer"], day="TUESDAY", slot=0, appt="Seller call · Booked by AI")),
    dict(scene="checks", spk="M", say="Then you make the offer... and work the deal.", cap="You make the offer", min=3.4,
         p=dict(title="Assignment fees", memos=["Assignment fee · 3 Hemlock St", "Assignment fee · 58 Valley Rd", "Assignment fee · 12 Lake Ave"])),
    dict(scene="presenter", spk="M", say="Close the office at five. Keep the phones open.", cap="Phones open after five.", p=dict(who="daniel", name=DAN, card="Always open")),
    dict(scene="end", spk="F", say=f"Book your strategy call at {SITE}. Or call {PH}.", min=5.8, pad=0.8, p=dict(sub="Wholesalers · Investors · Realtors")),
]

# 2026-12-21 AM — realtors · CRM + pipeline setup: screenshots and a notebook in the car (meeting story)
V["w6_screenshot_crm"] = [
    dict(scene="presenter", spk="M", say="Realtors... if your C-R-M is a camera roll full of screenshots and a notebook in the car... leads are slipping through.", cap="Your CRM is screenshots?", p=dict(who="daniel", name=DAN, card="Camera roll CRM")),
    dict(scene="meeting", spk="F", say="You're with a client... a new lead calls... and that number ends up on a napkin. Somewhere.", cap="A lead on a napkin", p=dict(state="missed", title="Missed call · New lead", sub="During your client meeting")),
    dict(scene="presenter", spk="F", say="We set up your C-R-M and pipeline for you... so every call, text and form lands in one place, with a next step.", cap="CRM + pipeline, set up for you", p=dict(who="maya", name=MAYA, card="One place")),
    dict(scene="contact", spk="F", say=f"Ready to get organized before the new year? Call {PH}.", min=3.8, p=dict(head="Get organized", sub="Book your strategy call")),
    dict(scene="slam", spk="M", say="So where does that napkin lead go now?", cap="Where does it go now?", p=dict(lines=["NO MORE", "NAPKINS."], colors=[WHITE, GOLD], stagger=0.5), min=2.4),
    dict(scene="pipeline", spk="F", say="Straight into your pipeline... from new, to contacted, to booked.", cap="New. Contacted. Booked.", min=4.2, p=dict(card="Jo · New lead", title="Your pipeline")),
    dict(scene="inventory", spk="M", say="Listings, showings, follow-ups... one screen. No screenshots.", cap="One screen. No screenshots.", min=3.6, p=dict(title="Your pipeline", deals=False,
         items=[("40 Union Ave", "Listing"), ("7 Kent Pl", "Showing"), ("19 Orchard Ln", "Appointment"), ("88 Morris Ave", "New seller"), ("3 Glen Rd", "Listing"), ("25 Ridge Ave", "Showing")])),
    dict(scene="presenter", spk="F", say="Clear the camera roll. Let's build your system.", cap="Clear the camera roll.", p=dict(who="maya", name=MAYA, card="Build it")),
    dict(scene="end", spk="M", say=f"Book your strategy call at {SITE}, or call {PH}.", min=5.8, pad=0.8),
]

# 2026-12-21 PM — SCORE · general · Westfield
V["s6_westfield_asked"] = [
    dict(scene="engines", spk="F", say="I asked Chat G-P-T for the best realtor in Westfield. Did it name you?", cap="Who does AI recommend?", min=3.6,
         p=dict(q="\"Best realtor in Westfield?\"", a1="Recommends:", a2="You? Or a competitor?")),
    dict(scene="presenter", spk="M", say="If you're not sure... stop guessing.", cap="Stop guessing", p=dict(who="daniel", name=DAN, card="Stop guessing")),
    dict(scene="presenter", spk="F", say="Get your free A-I Visibility Score. It's quick... about ten seconds.", cap="Free AI Visibility Score", p=dict(who="maya", name=MAYA, card="Free · 10 seconds")),
    dict(scene="scan", spk="F", say="Enter your website... and it scans the live site.", cap="Live site scan", min=3.6, p=dict(site="yourrealty.com")),
    dict(scene="score", spk="M", say="You see your score... plus what's working, and what to fix first.", cap="Point-by-point evidence", min=4.4, p=dict(site="Example · yourrealty.com", total=65, pillars=EX3)),
    dict(scene="presenter", spk="M", say="Know your score. Then decide what to do about it.", cap="Know your score", p=dict(who="daniel", name=DAN, card="Know your score")),
    dict(scene="endscore", spk="F", say=f"Comment SCORE and we'll send you the link. Or go to {SCORE_SITE}.", min=5.4, pad=0.8),
]

# 2026-12-22 AM — wholesalers · AI appointment setting: all morning calling sellers who don't pick up (couch story)
V["w6_morning_dials"] = [
    dict(scene="presenter", spk="F", say="Wholesalers... if you spend all morning calling sellers who never pick up... there's no time left for the ones who do.", cap="All morning. No answers.", p=dict(who="maya", name=MAYA, card="Sound familiar?")),
    dict(scene="couch", spk="M", say="And that couple who's actually thinking about selling? They're reading your text later tonight... on the couch.", cap="They reply later… on the couch", p=dict(clock="8:15 PM")),
    dict(scene="presenter", spk="M", say="Our A-I appointment setter keeps the conversation going when they reply... and books the call for you.", cap="AI appointment setting", p=dict(who="daniel", name=DAN, card="We book it")),
    dict(scene="contact", spk="F", say=f"Want your mornings back? Call {PH}.", min=3.6, p=dict(head="Get booked", sub="Book your strategy call")),
    dict(scene="slam", spk="M", say="So what does your morning look like now?", cap="Your morning, now", p=dict(lines=["YOUR MORNING", "NOW?"], colors=[WHITE, GOLD], stagger=0.5), min=2.4),
    dict(scene="qualify", spk="F", say="Booked seller calls... with notes, ready to go.", cap="Booked calls, with notes", min=3.8,
         p=dict(items=["Couple · Thinking of selling", "House needs updates", "Wants to talk Thursday"], day="THURSDAY", slot=1, appt="Seller call · Booked by AI")),
    dict(scene="inventory", spk="M", say="And a pipeline that keeps moving while you work deals.", cap="Your pipeline, moving", min=3.6, p=dict(title="Your deal pipeline",
         items=[("Ranch · Rahway", "Appointment"), ("Cape · Clark", "New seller"), ("2-fam · Roselle", "Under contract"), ("Colonial · Kenilworth", "Appointment"), ("Split · Garwood", "New seller"), ("Duplex · Union", "Assigned")])),
    dict(scene="presenter", spk="F", say="Stop dialing all morning. Start talking to sellers who want to talk.", cap="Talk to sellers who want to.", p=dict(who="maya", name=MAYA, card="Real talks")),
    dict(scene="end", spk="M", say=f"Book your strategy call at {SITE}, or call {PH}.", min=5.8, pad=0.8, p=dict(sub="Wholesalers · Investors · Realtors")),
]

# 2026-12-22 PM — investors · motivated seller prospecting: bidding against a crowd
V["w6_crowd_bids"] = [
    dict(scene="presenter", spk="M", say="Investors... if every deal you see has already been sent to ten other investors... you're not buying. You're bidding against a crowd.", cap="Bidding against a crowd?", p=dict(who="daniel", name=DAN, card="Same deal, 10 inboxes")),
    dict(scene="slam", spk="F", say="Same deal. Same blast. Same race to the bottom.", cap="Same deal. Same blast.", p=dict(lines=["SAME DEAL.", "SAME BLAST."], colors=[WHITE, ORANGE], stagger=0.5), min=2.6),
    dict(scene="map", spk="F", say="We find motivated sellers in your target area for you... before the deal hits everybody's inbox.", cap="Motivated seller prospecting", min=4.4,
         p=dict(title="Your buy box", tags=["Multi-family", "Tired landlord", "Vacant", "Estate"])),
    dict(scene="contact", spk="F", say=f"Want deals that aren't blasted everywhere? Call {PH}.", min=3.8, p=dict(head="Find your own", sub="Book your strategy call")),
    dict(scene="slam", spk="M", say="So who actually talks to those sellers?", cap="Who talks to them?", p=dict(lines=["WHO TALKS", "TO THEM?"], colors=[WHITE, GOLD], stagger=0.5), min=2.4),
    dict(scene="drone", spk="F", say="Our A-I reaches out... finds the owners open to a conversation... and puts them on your calendar.", cap="Owners open to talk, sent to you", min=4.2,
         p=dict(tags=["Open to talk", "Multi-family", "Call booked"], title="Your buy box, from above", place="ESSEX COUNTY, NJ")),
    dict(scene="presenter", spk="M", say="Fewer crowds. More real conversations.", cap="Fewer crowds.", p=dict(who="daniel", name=DAN, card="Real conversations")),
    dict(scene="end", spk="F", say=f"Book your strategy call at {SITE}. Or call {PH}.", min=5.8, pad=0.8, p=dict(sub="Investors · Buy-and-hold · Flippers")),
]

if __name__ == "__main__":
    for k in sys.argv[1:]:
        out, total = render(k, V[k]); print(k, round(total, 1), out, flush=True)
