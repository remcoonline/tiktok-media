import sys
sys.path.insert(0, "/tmp/ailf")
from engine import WHITE, GOLD, ORANGE, SKY
from engine2 import render
import engine3  # scan / score / engines / endscore scenes

# Week of 2027-01-03 · 12 slots (AM 14:30Z daily, PM 23:30Z Mon-Fri) · Jan 3 - Jan 9 2027
# SCORE_TOWNS used this week: Union, Roselle Park, Hillside
PH = "nine, oh, eight... three, three, two... nine, three, three, oh"
SITE = "A-I Lead Finders dot com"
SCORE_SITE = "A-I Lead Finders dot com, slash score"
MAYA = ("Maya", "AI Lead Finders"); DAN = ("Daniel", "AI Lead Finders")
EX1 = [("AI Crawlers & llms.txt", 64), ("Schema & Entities", 38), ("Authority Signals", 57), ("Content Clarity", 70)]
EX2 = [("AI Crawlers & llms.txt", 52), ("Schema & Entities", 27), ("Authority Signals", 66), ("Content Clarity", 61)]
EX3 = [("AI Crawlers & llms.txt", 76), ("Schema & Entities", 45), ("Authority Signals", 48), ("Content Clarity", 69)]

V = {}

# 2027-01-03 AM (Sun) — wholesalers · SMS follow-up (opted-in): seller texts back Sunday, you answer Monday
V["w8_sunday_reply"] = [
    dict(scene="presenter", spk="M", say="Wholesalers... if a seller texts you back on a Sunday... and you answer Monday afternoon... they may have picked someone else.", cap="Seller texted Sunday. You answered Monday?", p=dict(who="daniel", name=DAN, card="Seen · Monday 2:40 PM")),
    dict(scene="slam", spk="F", say="A whole day later. That's a long time when they're ready to talk.", cap="A whole day later", p=dict(lines=["A WHOLE", "DAY LATER."], colors=[WHITE, ORANGE], stagger=0.5), min=2.6),
    dict(scene="presenter", spk="F", say="Our A-I replies to opted-in sellers in minutes... even on Sundays... and keeps the conversation going for you.", cap="Opted-in SMS follow-up", p=dict(who="maya", name=MAYA, card="Replies in minutes")),
    dict(scene="contact", spk="F", say=f"Want every reply answered? Call {PH}.", min=3.8, p=dict(head="Answer faster", sub="Book your strategy call")),
    dict(scene="slam", spk="M", say="So what does a Sunday reply look like?", cap="A Sunday reply…", p=dict(lines=["SUNDAY", "REPLY?"], colors=[WHITE, GOLD], stagger=0.5), min=2.2),
    dict(scene="sms", spk="F", say="They write back... the A-I answers right away. And they can reply STOP anytime.", cap="Opted-in · Reply STOP anytime", min=5.8,
         p=dict(who="Gloria · Seller", stop=True, step=1.0, msgs=[("them", "Hi, is this about the house on Walnut St?"),
              ("me", "Yes! Thanks for writing back, Gloria. Still thinking about selling?"), ("them", "Maybe. It needs a lot of work"), ("me", "No problem. Would a quick call Tuesday help?")])),
    dict(scene="checks", spk="M", say="Fast replies... more conversations... more chances at the deal.", cap="More conversations", min=3.6,
         p=dict(title="Assignment fees", memos=["Assignment fee · 18 Walnut St", "Assignment fee · 40 Bond St", "Assignment fee · 7 Irving Pl"])),
    dict(scene="presenter", spk="F", say="Enjoy your Sunday. We'll handle the replies.", cap="We'll handle the replies.", p=dict(who="maya", name=MAYA, card="Handled")),
    dict(scene="end", spk="M", say=f"Book your strategy call at {SITE}, or call {PH}.", min=5.8, pad=0.8, p=dict(sub="Wholesalers · Investors · Realtors")),
]

# 2027-01-04 AM — SCORE · realtor · Union
V["s8_union_realtor"] = [
    dict(scene="engines", spk="F", say="Somebody in Union types into A-I... best realtor in town? What comes back... you, or someone else?", cap="Who does AI recommend?", min=3.6,
         p=dict(q="\"Best realtor in Union, NJ?\"", a1="Recommends:", a2="You? Or a competitor?")),
    dict(scene="presenter", spk="M", say="Realtors... first Monday of the year. Stop guessing.", cap="Stop guessing", p=dict(who="daniel", name=DAN, card="Stop guessing")),
    dict(scene="presenter", spk="F", say="Run our free A-I Visibility Score... it takes about ten seconds.", cap="Free AI Visibility Score", p=dict(who="maya", name=MAYA, card="Free · 10 seconds")),
    dict(scene="scan", spk="F", say="Type in your website... hit scan... and it reads your live site.", cap="Live site scan", min=3.6, p=dict(site="yourrealty.com")),
    dict(scene="score", spk="M", say="You get your score... plus point-by-point evidence on what A-I can find, and what it can't.", cap="Point-by-point evidence", min=4.4, p=dict(site="Example · yourrealty.com", total=57, pillars=EX1)),
    dict(scene="presenter", spk="M", say="Know your score... before your next client in Union goes looking.", cap="Know your score", p=dict(who="daniel", name=DAN, card="Know your score")),
    dict(scene="endscore", spk="F", say=f"Comment SCORE and we'll send you the link. Or go to {SCORE_SITE}.", min=5.4, pad=0.8),
]

# 2027-01-04 PM — investors · AI appointment setting: a week of texting just to pick a time (meeting story, end of workday)
V["w8_pick_a_time"] = [
    dict(scene="meeting", spk="M", say="Investors... if you spend a whole week texting a seller back and forth... just to pick a time to see the house... that's your evenings gone.", cap="A week just to pick a time?", p=dict(state="ring", title="\"Does Thursday work?\"", sub="End of the workday · again")),
    dict(scene="presenter", spk="F", say="Tuesday doesn't work. Thursday maybe. Then... nothing. Sound familiar?", cap="Tuesday? Thursday? Nothing.", p=dict(who="maya", name=MAYA, card="\"Let me check…\"")),
    dict(scene="presenter", spk="M", say="Our A-I appointment setter handles that back and forth for you... and puts the walkthrough right on your calendar.", cap="AI appointment setting", p=dict(who="daniel", name=DAN, card="We book it")),
    dict(scene="contact", spk="F", say=f"Want your evenings back? Call {PH}.", min=3.6, p=dict(head="Get booked", sub="Book your strategy call")),
    dict(scene="slam", spk="M", say="So what's waiting when you finish work?", cap="After work…", p=dict(lines=["AFTER", "WORK..."], colors=[WHITE, GOLD], stagger=0.5), min=2.2),
    dict(scene="qualify", spk="F", say="A walkthrough booked... with notes on the house and the timeline.", cap="Walkthrough, booked", min=3.8,
         p=dict(items=["Rental, tenant leaving", "Needs a new roof", "Free Thursday morning"], day="THURSDAY", slot=1, appt="Walkthrough · Booked by AI")),
    dict(scene="drone", spk="M", say="More properties to walk... less time chasing a yes on a time slot.", cap="More properties to walk", min=3.8,
         p=dict(tags=["Walkthrough set", "Tenant leaving", "Needs roof"], title="This week's walkthroughs", place="ESSEX COUNTY, NJ")),
    dict(scene="presenter", spk="F", say="Stop negotiating calendars. Start walking houses.", cap="Start walking houses.", p=dict(who="maya", name=MAYA, card="Booked for you")),
    dict(scene="end", spk="M", say=f"Book your strategy call at {SITE}, or call {PH}.", min=5.8, pad=0.8, p=dict(sub="Investors · Flippers · Buy-and-hold")),
]

# 2027-01-05 AM — wholesalers · AI voice agent: voicemail box full by Monday morning (meeting story)
V["w8_voicemail_full"] = [
    dict(scene="meeting", spk="F", say="Wholesalers... if your voicemail box is full by Monday morning... those sellers didn't skip leaving a message. They couldn't.", cap="Voicemail full by Monday?", p=dict(state="missed", title="Mailbox full", sub="Monday · 8:15 AM")),
    dict(scene="presenter", spk="M", say="They heard 'mailbox full'... hung up... and called somebody else. Wouldn't you?", cap="'Mailbox full.' Click.", p=dict(who="daniel", name=DAN, card="\"Mailbox is full\"")),
    dict(scene="presenter", spk="F", say="Our A-I voice agent answers every call, 24/7... asks about the property... and books the seller in for you.", cap="AI voice agent answers 24/7", p=dict(who="maya", name=MAYA, card="Every call answered")),
    dict(scene="contact", spk="F", say=f"Want to hear it pick up? Call {PH}.", min=3.8, p=dict(head="Hear it live", sub="Call and talk to our AI")),
    dict(scene="slam", spk="M", say="So instead of a full mailbox... what do you get?", cap="Instead of a full mailbox…", p=dict(lines=["NO FULL", "MAILBOX."], colors=[WHITE, GOLD], stagger=0.5), min=2.4),
    dict(scene="qualify", spk="F", say="Call notes... and sellers already on your calendar.", cap="Seller calls, booked", min=3.8,
         p=dict(items=["Behind on repairs", "Wants a fast sale", "Free Wednesday"], day="WEDNESDAY", slot=0, appt="Seller call · Booked by AI")),
    dict(scene="checks", spk="M", say="Every call answered... means every seller gets a real shot.", cap="Every seller, a real shot", min=3.6,
         p=dict(title="Assignment fees", memos=["Assignment fee · 25 Chestnut St", "Assignment fee · 3 Jaques Ave", "Assignment fee · 61 Mulberry St"])),
    dict(scene="presenter", spk="M", say="Empty the mailbox for good. Let A-I answer.", cap="Let AI answer.", p=dict(who="daniel", name=DAN, card="Always answered")),
    dict(scene="end", spk="F", say=f"Book your strategy call at {SITE}. Or call {PH}.", min=5.8, pad=0.8, p=dict(sub="Wholesalers · Investors · Realtors")),
]

# 2027-01-05 PM — realtors · motivated seller prospecting: every listing comes from referrals (couch story, after dinner)
V["w8_referrals_only"] = [
    dict(scene="presenter", spk="F", say="Realtors... if every listing you get comes from a referral... one quiet month, and your pipeline is empty.", cap="Only referrals?", p=dict(who="maya", name=MAYA, card="Waiting on referrals")),
    dict(scene="couch", spk="M", say="Meanwhile, after dinner... a homeowner's on the couch... talking about selling this spring. And they don't know you yet.", cap="Homeowners talking about selling", p=dict(clock="8:20 PM")),
    dict(scene="presenter", spk="F", say="We find homeowners in your area who may be thinking about selling... and our A-I reaches out to start the conversation.", cap="Seller prospecting for realtors", p=dict(who="maya", name=MAYA, card="Find them first")),
    dict(scene="contact", spk="F", say=f"Want listings that don't wait on referrals? Call {PH}.", min=3.8, p=dict(head="More listings", sub="Book your strategy call")),
    dict(scene="slam", spk="M", say="So where do those homeowners show up?", cap="Where do they show up?", p=dict(lines=["WHERE", "ARE THEY?"], colors=[WHITE, GOLD], stagger=0.5), min=2.2),
    dict(scene="map", spk="F", say="Right on your map... in the neighborhoods you actually want to work.", cap="Your target neighborhoods", min=4.2,
         p=dict(title="Your farm area", tags=["Empty nesters", "Long-time owners", "Relocating", "Downsizing"])),
    dict(scene="inventory", spk="M", say="Listing conversations... lined up for the week.", cap="Listing conversations lined up", min=3.6, p=dict(title="Your week ahead", deals=False,
         items=[("14 Maple Ave", "Listing"), ("8 Harding Ter", "Appointment"), ("33 Grove St", "Listing"), ("2 Elm Pl", "New seller"), ("56 Park Ave", "Appointment"), ("19 Lake St", "Listing")])),
    dict(scene="presenter", spk="M", say="Keep the referrals. Just stop depending on them.", cap="Stop depending on referrals.", p=dict(who="daniel", name=DAN, card="Build your own")),
    dict(scene="end", spk="F", say=f"Book your strategy call at {SITE}. Or call {PH}.", min=5.8, pad=0.8),
]

# 2027-01-06 AM — SCORE · wholesaler/investor · Roselle Park
V["s8_roselle_park_buyers"] = [
    dict(scene="engines", spk="M", say="A homeowner in Roselle Park asks A-I... who buys houses fast around here? Is your company in that answer?", cap="Who does AI recommend?", min=3.8,
         p=dict(q="\"Who buys houses fast in Roselle Park?\"", a1="Recommends:", a2="You? Or a competitor?")),
    dict(scene="presenter", spk="M", say="Wholesalers... investors... you don't have to guess.", cap="Stop guessing", p=dict(who="daniel", name=DAN, card="Stop guessing")),
    dict(scene="presenter", spk="F", say="Our free A-I Visibility Score checks your site in about ten seconds.", cap="Free AI Visibility Score", p=dict(who="maya", name=MAYA, card="Free · 10 seconds")),
    dict(scene="scan", spk="F", say="Enter your website... run the scan... and it checks the live site.", cap="Live site scan", min=3.6, p=dict(site="yourrealty.com")),
    dict(scene="score", spk="M", say="You'll see a score... and the evidence behind every point.", cap="Point-by-point evidence", min=4.4, p=dict(site="Example · yourrealty.com", total=52, pillars=EX2)),
    dict(scene="presenter", spk="M", say="Know your score... then go fix what's holding you back.", cap="Know your score", p=dict(who="daniel", name=DAN, card="Know your score")),
    dict(scene="endscore", spk="F", say=f"Comment SCORE and we'll send you the link. Or go to {SCORE_SITE}.", min=5.4, pad=0.8),
]

# 2027-01-06 PM — realtors · SMS follow-up (opted-in): text a new lead once, no answer, move on (end of workday)
V["w8_one_text"] = [
    dict(scene="presenter", spk="M", say="Realtors... if you text a new lead once... they don't answer... and you move on... they're still house hunting. Just with somebody else.", cap="One text, then you moved on?", p=dict(who="daniel", name=DAN, card="1 text · 0 replies")),
    dict(scene="slam", spk="F", say="They didn't say no. They were just busy that day.", cap="Not no. Just busy.", p=dict(lines=["NOT NO.", "JUST BUSY."], colors=[WHITE, ORANGE], stagger=0.5), min=2.6),
    dict(scene="presenter", spk="F", say="Our A-I keeps following up by text... friendly, helpful... and only with leads who opted in.", cap="Opted-in SMS follow-up", p=dict(who="maya", name=MAYA, card="Keeps following up")),
    dict(scene="contact", spk="F", say=f"Want your leads followed up for you? Call {PH}.", min=3.8, p=dict(head="Follow up", sub="Book your strategy call")),
    dict(scene="slam", spk="M", say="So what happens after work on day four?", cap="Day four…", p=dict(lines=["DAY", "FOUR?"], colors=[WHITE, GOLD], stagger=0.5), min=2.2),
    dict(scene="sms", spk="F", say="They finally write back... and a showing gets set. And they can reply STOP anytime.", cap="Opted-in · Reply STOP anytime", min=5.6,
         p=dict(who="Kevin · Buyer lead", stop=True, step=1.0, msgs=[("me", "Hi Kevin, still looking for a 3-bedroom near the train?"),
              ("them", "Sorry, crazy week. Yes, still looking"), ("me", "No worries! Want to see two this Saturday?"), ("them", "Saturday works")])),
    dict(scene="inventory", spk="M", say="Showings and consults... back on your week.", cap="Showings back on your week", min=3.6, p=dict(title="Your week ahead", deals=False,
         items=[("12 Station Rd", "Showing"), ("45 Union Ave", "Appointment"), ("9 Center St", "Showing"), ("27 Beech St", "Listing"), ("6 Oak Ter", "Appointment"), ("81 Broad St", "Showing")])),
    dict(scene="presenter", spk="F", say="One text isn't follow-up. Let the system keep going.", cap="Let the system keep going.", p=dict(who="maya", name=MAYA, card="Keep going")),
    dict(scene="end", spk="M", say=f"Book your strategy call at {SITE}, or call {PH}.", min=5.8, pad=0.8),
]

# 2027-01-07 AM — realtors · CRM + pipeline: found out a past client sold by seeing the sign on their lawn
V["w8_past_client_sign"] = [
    dict(scene="presenter", spk="F", say="Realtors... if you found out a past client sold their house... because you drove by and saw someone else's sign on the lawn... that one stings, right?", cap="Past client. Someone else's sign.", p=dict(who="maya", name=MAYA, card="\"Wait... they sold?\"")),
    dict(scene="slam", spk="M", say="They liked you. You just... went quiet.", cap="You went quiet", p=dict(lines=["YOU WENT", "QUIET."], colors=[WHITE, ORANGE], stagger=0.5), min=2.4),
    dict(scene="presenter", spk="M", say="We set up your C-R-M and pipeline... so every past client gets a check-in, right on time... without you keeping track.", cap="CRM + pipeline, set up for you", p=dict(who="daniel", name=DAN, card="Never go quiet")),
    dict(scene="contact", spk="F", say=f"Want to stay top of mind? Call {PH}.", min=3.6, p=dict(head="Stay in touch", sub="Book your strategy call")),
    dict(scene="slam", spk="M", say="So what does that look like this week?", cap="This week…", p=dict(lines=["THIS", "WEEK?"], colors=[WHITE, GOLD], stagger=0.5), min=2.2),
    dict(scene="pipeline", spk="F", say="A past client check-in... a reply... and a listing talk on the calendar.", cap="Check-in. Reply. Booked.", min=4.2, p=dict(card="Past client · Check-in", title="Your pipeline")),
    dict(scene="inventory", spk="M", say="Past clients, new leads, listings... all on one screen.", cap="All on one screen", min=3.6, p=dict(title="Your pipeline", deals=False,
         items=[("3 Colonial Rd", "Listing"), ("22 Forest Dr", "Appointment"), ("10 Spring St", "New seller"), ("48 Hillcrest Ave", "Listing"), ("5 Ridge Ter", "Showing"), ("71 Mountain Ave", "Appointment")])),
    dict(scene="presenter", spk="F", say="Your next listing might be a client you already have.", cap="Your next listing is already yours.", p=dict(who="maya", name=MAYA, card="Stay in touch")),
    dict(scene="end", spk="M", say=f"Book your strategy call at {SITE}, or call {PH}.", min=5.8, pad=0.8),
]

# 2027-01-07 PM — investors · done-for-you ads + outreach: "I buy houses, DM me" post (couch story, scrolling at night)
V["w8_dm_me_post"] = [
    dict(scene="presenter", spk="M", say="Investors... if your marketing is one 'I buy houses, DM me' post in a local group... sellers scroll right past it.", cap="'I buy houses, DM me'?", p=dict(who="daniel", name=DAN, card="0 DMs")),
    dict(scene="couch", spk="F", say="Tonight, a homeowner's scrolling... thinking about that rental that's been nothing but headaches.", cap="Scrolling at night…", p=dict(clock="9:40 PM")),
    dict(scene="presenter", spk="F", say="We run your ads and outreach for you... done for you. Then our A-I follows up with every seller who responds.", cap="Done-for-you ads + outreach", p=dict(who="maya", name=MAYA, card="Done for you")),
    dict(scene="contact", spk="F", say=f"Want ads that reach real sellers? Call {PH}.", min=3.8, p=dict(head="Reach sellers", sub="Book your strategy call")),
    dict(scene="slam", spk="M", say="So when that homeowner stops scrolling?", cap="They stop scrolling…", p=dict(lines=["THEY STOP", "SCROLLING..."], colors=[WHITE, GOLD], stagger=0.5), min=2.4),
    dict(scene="form", spk="F", say="A quick form... and our A-I starts the conversation.", cap="AI starts the conversation", min=3.6),
    dict(scene="drone", spk="M", say="And you're reviewing properties... not refreshing a group post.", cap="Properties to review", min=3.8,
         p=dict(tags=["Tired landlord", "Seller replied", "Call booked"], title="Your next deals", place="MIDDLESEX COUNTY, NJ")),
    dict(scene="presenter", spk="M", say="Delete the DM-me post. Let's run real marketing.", cap="Run real marketing.", p=dict(who="daniel", name=DAN, card="Real marketing")),
    dict(scene="end", spk="F", say=f"Book your strategy call at {SITE}. Or call {PH}.", min=5.8, pad=0.8, p=dict(sub="Investors · Flippers · Buy-and-hold")),
]

# 2027-01-08 AM — wholesalers · motivated seller prospecting: calling the whole street to find one seller
V["w8_whole_street"] = [
    dict(scene="presenter", spk="F", say="Wholesalers... if your list is sorted by zip code... but not by who actually wants to sell... you're calling the whole street to find one seller.", cap="Calling the whole street?", p=dict(who="maya", name=MAYA, card="House 1 of 40…")),
    dict(scene="slam", spk="M", say="Not interested. Not interested. Who is this?", cap="Not interested. Again.", p=dict(lines=["NOT", "INTERESTED."], colors=[WHITE, ORANGE], stagger=0.5), min=2.6),
    dict(scene="map", spk="F", say="We build your motivated seller list around real signals... then our A-I reaches out to find who's open to talking.", cap="Motivated seller prospecting", min=4.6,
         p=dict(title="Your target area", tags=["Vacant", "Inherited", "Code issues", "Tired landlord"])),
    dict(scene="contact", spk="F", say=f"Want to skip the whole street? Call {PH}.", min=3.8, p=dict(head="Better list", sub="Book your strategy call")),
    dict(scene="slam", spk="M", say="So who's left on your list?", cap="Who's left?", p=dict(lines=["WHO'S", "LEFT?"], colors=[WHITE, GOLD], stagger=0.5), min=2.2),
    dict(scene="drone", spk="F", say="The houses worth a look... and owners who actually replied.", cap="Owners who replied", min=4.2,
         p=dict(tags=["Replied", "Vacant", "Call booked"], title="Your list, from above", place="UNION COUNTY, NJ")),
    dict(scene="checks", spk="M", say="Fewer dials... better conversations... more shots at a deal.", cap="Fewer dials, better talks", min=3.6,
         p=dict(title="Assignment fees", memos=["Assignment fee · 12 Summit Ave", "Assignment fee · 90 Front St", "Assignment fee · 4 Wall St"])),
    dict(scene="presenter", spk="M", say="Stop calling the whole street. Call the sellers.", cap="Call the sellers.", p=dict(who="daniel", name=DAN, card="Just the sellers")),
    dict(scene="end", spk="F", say=f"Book your strategy call at {SITE}. Or call {PH}.", min=5.8, pad=0.8, p=dict(sub="Wholesalers · Investors · Realtors")),
]

# 2027-01-08 PM — SCORE · general · Hillside
V["s8_hillside_asked"] = [
    dict(scene="engines", spk="F", say="I asked Chat G-P-T for the best realtor in Hillside. Did it name you... or somebody else?", cap="Who does AI recommend?", min=3.6,
         p=dict(q="\"Best realtor in Hillside?\"", a1="Recommends:", a2="You? Or a competitor?")),
    dict(scene="presenter", spk="M", say="End of the week... quick check. Stop guessing.", cap="Stop guessing", p=dict(who="daniel", name=DAN, card="Stop guessing")),
    dict(scene="presenter", spk="F", say="Get your free A-I Visibility Score. It takes about ten seconds.", cap="Free AI Visibility Score", p=dict(who="maya", name=MAYA, card="Free · 10 seconds")),
    dict(scene="scan", spk="F", say="Drop in your site... tap scan... that's it.", cap="Live site scan", min=3.6, p=dict(site="yourrealty.com")),
    dict(scene="score", spk="M", say="You'll see your score... and what's helping you, and what's in the way.", cap="Point-by-point evidence", min=4.4, p=dict(site="Example · yourrealty.com", total=60, pillars=EX3)),
    dict(scene="presenter", spk="M", say="Know your score. Then you'll know what to fix.", cap="Know your score", p=dict(who="daniel", name=DAN, card="Know your score")),
    dict(scene="endscore", spk="F", say=f"Comment SCORE and we'll send you the link. Or go to {SCORE_SITE}.", min=5.4, pad=0.8),
]

# 2027-01-09 AM (Sat) — wholesalers · AI appointment setting: Saturday 'catch-up' on seller callbacks
V["w8_saturday_catchup"] = [
    dict(scene="presenter", spk="M", say="Wholesalers... if Saturday is the day you finally catch up on seller callbacks... a lot of those sellers already talked to someone on Thursday.", cap="Catching up on Saturday?", p=dict(who="daniel", name=DAN, card="Callbacks: 14")),
    dict(scene="slam", spk="F", say="Thursday's seller... Saturday's callback. Too late?", cap="Thursday's seller. Saturday's call.", p=dict(lines=["THURSDAY'S", "SELLER."], colors=[WHITE, ORANGE], stagger=0.5), min=2.6),
    dict(scene="presenter", spk="F", say="Our A-I appointment setter follows up the day they reach out... and books the call while they're still interested.", cap="AI appointment setting", p=dict(who="maya", name=MAYA, card="Same-day follow-up")),
    dict(scene="contact", spk="F", say=f"Want your Saturdays back? Call {PH}.", min=3.6, p=dict(head="Book it sooner", sub="Book your strategy call")),
    dict(scene="slam", spk="M", say="So what does your Saturday look like instead?", cap="Your Saturday, instead…", p=dict(lines=["YOUR", "SATURDAY?"], colors=[WHITE, GOLD], stagger=0.5), min=2.2),
    dict(scene="qualify", spk="F", say="Seller calls already booked for Monday... with notes, ready to go.", cap="Monday, already booked", min=3.8,
         p=dict(items=["Inherited a duplex", "Wants to sell this spring", "Free Monday morning"], day="MONDAY", slot=0, appt="Seller call · Booked by AI")),
    dict(scene="checks", spk="M", say="Sellers reached while it matters... deals that don't wait for the weekend.", cap="Reached while it matters", min=3.6,
         p=dict(title="Assignment fees", memos=["Assignment fee · 38 Pine St", "Assignment fee · 5 Morris Ave", "Assignment fee · 77 High St"])),
    dict(scene="presenter", spk="F", say="Take the weekend off. We'll book the sellers.", cap="We'll book the sellers.", p=dict(who="maya", name=MAYA, card="Booked for you")),
    dict(scene="end", spk="M", say=f"Book your strategy call at {SITE}, or call {PH}.", min=5.8, pad=0.8, p=dict(sub="Wholesalers · Investors · Realtors")),
]

if __name__ == "__main__":
    for k in sys.argv[1:]:
        out, total = render(k, V[k]); print(k, round(total, 1), out, flush=True)
