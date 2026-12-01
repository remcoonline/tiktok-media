import sys
sys.path.insert(0, "/tmp/ailf")
from engine import WHITE, GOLD, ORANGE, SKY
from engine2 import render

PH = "nine, oh, eight... three, three, two... nine, three, three, oh"
SITE = "A-I Lead Finders dot com"
MAYA = ("Maya", "AI Lead Finders"); DAN = ("Daniel", "AI Lead Finders")

V = {}
# 2026-12-09 — realtors · AI voice agent: hands full of shopping bags, phone ringing
V["w5_shopping_bags"] = [
    dict(scene="call", spk="F", say="Holiday shopping. Both hands full of bags... and your phone starts ringing. In your pocket. Of course.", cap="Hands full. Phone ringing.", p=dict(state="ring", who="Unknown · Buyer?", sub="Incoming call · 6:15 PM")),
    dict(scene="presenter", spk="M", say="Realtors... do you drop the bags? Or let it go to voicemail and hope they call back?", cap="Drop the bags? Or voicemail?", p=dict(who="daniel", name=DAN, card="Bags or buyer?")),
    dict(scene="presenter", spk="F", say="Neither. Our A-I voice agent answers for you, 24/7... asks what they're looking for, and books the showing.", cap="AI voice agent answers 24/7", p=dict(who="maya", name=MAYA, card="Keep the bags")),
    dict(scene="contact", spk="F", say=f"Want to hear it for yourself? Call {PH}.", min=3.6, p=dict(head="Hear it live", sub="Call and talk to our AI")),
    dict(scene="slam", spk="M", say="So... by the time you get to the car?", cap="By the time you reach the car…", p=dict(lines=["BY THE TIME", "YOU PARK..."], colors=[WHITE, GOLD], stagger=0.5), min=2.4),
    dict(scene="qualify", spk="F", say="You've got a quick summary... and a showing already on the calendar.", cap="Showing, booked", min=3.8,
         p=dict(items=["Pre-approved buyer", "Wants 3 bedrooms", "Free this weekend"], day="SATURDAY", slot=1, appt="Showing · Booked by AI")),
    dict(scene="drone", spk="M", say="Buyers calling about homes in your area... get a real answer, even when you can't pick up.", cap="Your listings, always answered", min=3.8,
         p=dict(tags=["Buyer call", "Showing set"], title="Your listings, covered", place="SOMERSET COUNTY, NJ")),
    dict(scene="presenter", spk="M", say="Finish the shopping. We'll take the call.", cap="Finish the shopping.", p=dict(who="daniel", name=DAN, card="We'll take it")),
    dict(scene="end", spk="F", say=f"Book your strategy call at {SITE}. Or call {PH}.", min=5.8, pad=0.8),
]
# 2026-12-10 — wholesalers · motivated seller prospecting: same list as everyone else
V["w5_same_list"] = [
    dict(scene="presenter", spk="M", say="Wholesalers... real talk. Is your list the exact same list every other wholesaler in town is mailing?", cap="Same list as everyone else?", p=dict(who="daniel", name=DAN, card="Real talk")),
    dict(scene="slam", spk="F", say="Because if it is... that seller's mailbox is already full.", cap="Their mailbox is already full", p=dict(lines=["SAME LIST.", "SAME MAILBOX."], colors=[WHITE, ORANGE], stagger=0.5), min=2.6),
    dict(scene="map", spk="F", say="We build your prospect list around your target area... and the kind of sellers you actually want to talk to.", cap="Motivated seller prospecting", min=4.4,
         p=dict(title="Your target area", tags=["Vacant", "Inherited", "Needs repairs", "Absentee owner"])),
    dict(scene="contact", spk="F", say=f"Want a fresh look at your area? Call {PH}.", min=3.6, p=dict(head="Fresh leads", sub="Book your strategy call")),
    dict(scene="slam", spk="M", say="Okay... but who actually picks up the phone and talks to them?", cap="Who talks to them?", p=dict(lines=["WHO MAKES", "THE CALL?"], colors=[WHITE, GOLD], stagger=0.5), min=2.4),
    dict(scene="drone", spk="F", say="Our A-I reaches out, finds the sellers who are open to an offer... and sends them your way.", cap="Open-to-offer sellers, sent to you", min=4.2,
         p=dict(tags=["Open to offer", "Call booked", "Vacant"], title="Sellers, flagged for you", place="ESSEX COUNTY, NJ")),
    dict(scene="checks", spk="M", say="Then it's on you to make the offer... and work the deal.", cap="You make the offer", min=3.4,
         p=dict(title="Assignment fees", memos=["Assignment fee · 14 Orchard St", "Assignment fee · 62 Grove Ave", "Assignment fee · 5 Summit Rd"])),
    dict(scene="presenter", spk="F", say="Different list. Different conversations.", cap="Different list. Different talks.", p=dict(who="maya", name=MAYA, card="Stand out")),
    dict(scene="end", spk="M", say=f"Book your strategy call at {SITE}, or call {PH}.", min=5.8, pad=0.8, p=dict(sub="Wholesalers · Investors · Realtors")),
]
# 2026-12-11 — realtors · done-for-you ads and outreach: couple scrolling at night sees your ad (couch story)
V["w5_couch_scroll_ad"] = [
    dict(scene="couch", spk="F", say="Friday night. Cocoa, a movie... and they're both scrolling. Wondering if next year's the year they finally move.", cap="Friday night. Both scrolling.", p=dict(clock="9:10 PM")),
    dict(scene="couch", spk="M", say="Here's the question, realtors... whose ad shows up on their screen? Yours? Or somebody else's?", cap="Whose ad do they see?", p=dict(clock="9:11 PM")),
    dict(scene="presenter", spk="F", say="We run your ads and outreach for you... done for you. And when someone reaches out, our A-I follows up right away.", cap="Ads + outreach, done for you", p=dict(who="maya", name=MAYA, card="Done for you")),
    dict(scene="contact", spk="F", say=f"Want to be the ad they see? Call {PH}.", min=3.6, p=dict(head="Be the ad", sub="Book your strategy call")),
    dict(scene="slam", spk="M", say="And then... they tap.", cap="And then… they tap.", p=dict(lines=["AND THEN...", "THEY TAP."], colors=[WHITE, GOLD], stagger=0.5), min=2.2),
    dict(scene="form", spk="F", say="They fill out a quick form... and they're in your pipeline before the movie ends.", cap="Into your pipeline", min=3.4),
    dict(scene="inventory", spk="M", say="Listing consults, showings, new conversations... lined up for the week.", cap="Your week, lined up", min=3.6, p=dict(title="Your week ahead", deals=False,
         items=[("31 Ridge Rd", "Listing"), ("8 Fox Hollow", "Appointment"), ("120 Elm St", "Showing"), ("6 Bay Ave", "New seller"), ("45 Glen Ct", "Showing"), ("2 Wren Way", "Appointment")])),
    dict(scene="presenter", spk="M", say="You list and sell. We'll keep the ads running.", cap="You sell. We run the ads.", p=dict(who="daniel", name=DAN, card="We run it")),
    dict(scene="end", spk="F", say=f"Book your strategy call at {SITE}. Or call {PH}.", min=5.8, pad=0.8),
]
# 2026-12-12 — investors · AI appointment setting: "one more deal before January" (meeting story)
V["w5_one_more_deal"] = [
    dict(scene="presenter", spk="M", say="Investors... be honest. Did you tell yourself, one more deal before January?", cap="One more deal before January?", p=dict(who="daniel", name=DAN, card="Be honest")),
    dict(scene="meeting", spk="F", say="But you're in a meeting with your contractor... and a seller calls back. Right now.", cap="A seller calls back… now", p=dict(state="ring", title="Seller · Calling back", sub="During your contractor walk-through")),
    dict(scene="presenter", spk="F", say="That's where we come in. Our A-I follows up with your sellers, has the first conversation... and books the call for you.", cap="AI appointment setting", p=dict(who="maya", name=MAYA, card="We book it")),
    dict(scene="contact", spk="F", say=f"Want more seller calls booked? Call {PH}.", min=3.6, p=dict(head="Get booked", sub="Book your strategy call")),
    dict(scene="slam", spk="M", say="So what do you see after the meeting?", cap="What's there after the meeting?", p=dict(lines=["AFTER THE", "MEETING..."], colors=[WHITE, GOLD], stagger=0.5), min=2.4),
    dict(scene="qualify", spk="F", say="A seller who's ready to talk... and a time that already works for you.", cap="Seller call, booked", min=3.8,
         p=dict(items=["Owns a duplex", "Tenant moving out", "Wants to talk numbers"], day="MONDAY", slot=2, appt="Seller call · Booked by AI")),
    dict(scene="inventory", spk="M", say="Multi-families, fixers, rentals... lined up so you can pick the right one.", cap="Deals lined up for review", min=3.6, p=dict(title="Your deal pipeline",
         items=[("Duplex · Kearny", "Appointment"), ("Cape · Nutley", "New seller"), ("4-fam · Newark", "Under contract"), ("Ranch · Clifton", "Appointment"), ("Colonial · Lodi", "New seller"), ("2-fam · Harrison", "Under contract")])),
    dict(scene="presenter", spk="F", say="Stay in the meeting. We'll keep the deals moving.", cap="Stay in the meeting.", p=dict(who="maya", name=MAYA, card="We've got it")),
    dict(scene="end", spk="M", say=f"Book your strategy call at {SITE}, or call {PH}.", min=5.8, pad=0.8, p=dict(sub="Investors · Buy-and-hold · Flippers")),
]
# 2026-12-13 — realtors + wholesalers · SMS follow-up (opted-in): the lead who went quiet in December
V["w5_went_quiet"] = [
    dict(scene="presenter", spk="F", say="A lead asked you a question... then went quiet. Are they gone? Or just... busy? It's December.", cap="Lead went quiet?", p=dict(who="maya", name=MAYA, card="Gone… or busy?")),
    dict(scene="slam", spk="M", say="Most people don't say no. They just forget to say anything.", cap="They forgot to answer", p=dict(lines=["NOT A NO.", "JUST BUSY."], colors=[WHITE, GOLD], stagger=0.5), min=2.6),
    dict(scene="presenter", spk="M", say="So our A-I sends a friendly text follow-up... only to people who opted in.", cap="Opted-in SMS follow-up", p=dict(who="daniel", name=DAN, card="Gentle nudge")),
    dict(scene="contact", spk="F", say=f"Want your quiet leads followed up? Call {PH}.", min=3.8, p=dict(head="Follow up", sub="Book your strategy call")),
    dict(scene="slam", spk="M", say="Here's what a nudge looks like...", cap="Here's what a nudge looks like", p=dict(lines=["ONE", "NUDGE."], colors=[WHITE, GOLD], stagger=0.5), min=2.2),
    dict(scene="sms", spk="F", say="No pressure... and they can reply STOP anytime. If they're ready, it finds a time.", cap="Opted-in · Reply STOP anytime", min=5.6,
         p=dict(who="Tanya · Seller", stop=True, step=1.0, msgs=[("me", "Hi Tanya, just checking in on the house on Myrtle. Still thinking it over?"),
              ("them", "Sorry! Crazy month. Yes, still thinking"), ("me", "Totally get it. Quick call this week?"), ("them", "Thursday after 6 works")])),
    dict(scene="checks", spk="M", say="Commissions... assignment fees... it all starts with a conversation.", cap="It starts with a conversation", min=3.8,
         p=dict(title="It starts with a talk", memos=["Commission · 9 Myrtle Ave", "Assignment fee · 40 Spruce St", "Commission · 117 Center St"])),
    dict(scene="presenter", spk="F", say="Quiet doesn't mean no. Keep the conversation going.", cap="Quiet doesn't mean no.", p=dict(who="maya", name=MAYA)),
    dict(scene="end", spk="F", say=f"Book your strategy call at {SITE}. Or call {PH}.", min=5.8, pad=0.8, p=dict(sub="Realtors · Wholesalers · Investors")),
]
# 2026-12-14 — realtors · CRM + pipeline setup: planning next year while a lead slips through (meeting story)
V["w5_planning_meeting"] = [
    dict(scene="meeting", spk="F", say="Year-end planning meeting. Big goals for next year on the whiteboard... and meanwhile, a lead calls. And nobody writes it down.", cap="Planning next year… missed a lead", p=dict(state="missed", title="Missed call · New lead", sub="During your planning meeting")),
    dict(scene="presenter", spk="M", say="Realtors... what's the plan for leads that come in while you're busy planning?", cap="What's the plan for new leads?", p=dict(who="daniel", name=DAN, card="The real plan")),
    dict(scene="presenter", spk="F", say="We set up your C-R-M and pipeline for you... so every call, every form, every text lands in one place, with a next step.", cap="CRM + pipeline, set up for you", p=dict(who="maya", name=MAYA, card="One place")),
    dict(scene="contact", spk="F", say=f"Start the new year organized. Call {PH}.", min=3.8, p=dict(head="Get organized", sub="Book your strategy call")),
    dict(scene="slam", spk="M", say="So what happens to that missed call now?", cap="What happens to that call now?", p=dict(lines=["THAT MISSED", "CALL?"], colors=[WHITE, ORANGE], stagger=0.5), min=2.4),
    dict(scene="pipeline", spk="F", say="It shows up in your pipeline... and moves from new, to contacted, to booked.", cap="New → contacted → booked", min=4.2, p=dict(card="Rob · New lead", title="Your pipeline")),
    dict(scene="inventory", spk="M", say="Your listings, your showings, your follow-ups... all in one view.", cap="Everything in one view", min=3.6, p=dict(title="Your pipeline", deals=False,
         items=[("22 Garden St", "Listing"), ("3 Vista Ct", "Showing"), ("80 Prospect St", "Appointment"), ("14 Brook Ln", "New seller"), ("57 Linden Ave", "Listing"), ("9 Crest Dr", "Showing")])),
    dict(scene="presenter", spk="M", say="Big plans need a system. Let's build yours.", cap="Big plans need a system.", p=dict(who="daniel", name=DAN, card="Build it")),
    dict(scene="end", spk="F", say=f"Book your strategy call at {SITE}. Or call {PH}.", min=5.8, pad=0.8),
]
# 2026-12-15 — wholesalers · AI voice agent: your mailers land and everyone calls at once
V["w5_mailers_land"] = [
    dict(scene="presenter", spk="M", say="Wholesalers... your mailers just landed. Nice. Now... who answers when sellers all call at once?", cap="Mailers landed. Who answers?", p=dict(who="daniel", name=DAN, card="Who answers?")),
    dict(scene="call", spk="F", say="Because a seller who gets voicemail... might just call the next postcard on the counter.", cap="Voicemail = next postcard", p=dict(state="missed", who="Seller · From mailer", sub="Incoming call · 12:20 PM")),
    dict(scene="presenter", spk="F", say="Our A-I voice agent picks up, 24/7... asks about the property, and books the ready ones.", cap="AI voice agent answers 24/7", p=dict(who="maya", name=MAYA, card="Every call")),
    dict(scene="contact", spk="F", say=f"Want to hear how it handles a seller? Call {PH}.", min=3.8, p=dict(head="Hear it live", sub="Call and talk to our AI")),
    dict(scene="slam", spk="M", say="So... what does a busy mail day look like now?", cap="A busy mail day, now", p=dict(lines=["BUSY MAIL DAY?", "HANDLED."], colors=[WHITE, GOLD], stagger=0.5), min=2.4),
    dict(scene="qualify", spk="F", say="Each caller gets a real conversation... and the ready ones land on your calendar.", cap="Ready sellers, on your calendar", min=4.0,
         p=dict(items=["Got your postcard", "House needs work", "Wants a fast sale"], day="TUESDAY", slot=0, appt="Seller call · Booked by AI")),
    dict(scene="drone", spk="M", say="Every property behind those calls... sorted for you.", cap="Every caller's property, sorted", min=3.8,
         p=dict(tags=["Called in", "Booked", "Needs work"], title="Your mail area", place="MIDDLESEX COUNTY, NJ")),
    dict(scene="presenter", spk="F", say="You paid for the mail. Don't let the calls go to voicemail.", cap="Don't send calls to voicemail.", p=dict(who="maya", name=MAYA, card="Pick up")),
    dict(scene="end", spk="M", say=f"Book your strategy call at {SITE}, or call {PH}.", min=5.8, pad=0.8, p=dict(sub="Wholesalers · Investors · Realtors")),
]

if __name__ == "__main__":
    for k in sys.argv[1:]:
        out, total = render(k, V[k]); print(k, round(total, 1), out, flush=True)
