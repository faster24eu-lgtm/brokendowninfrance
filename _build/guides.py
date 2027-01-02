"""Guide and area pages. Plain text with [[TOKENS]] that build.py fills in.

Every outside fact here was read at its source in January 2027. Re-check the
motorway tariffs each January: France sets new ones from 1 January.
"""

SRC = {
    "rules": "https://www.service-public.gouv.fr/particuliers/vosdroits/F11056?lang=en",
    "rac_data": "https://www.rac.co.uk/drive/travel/driving-in-europe/top-10-reasons-for-vehicle-breakdowns-on-a-european-road-trip",
    "rac_steps": "https://www.rac.co.uk/drive/travel/driving-in-europe/what-to-do-if-your-car-breaks-down-in-europe",
    "rac_france": "https://www.rac.co.uk/breakdown-cover/european-breakdown-cover/france",
    "inc": "https://www.inc-conso.fr/content/les-garagistes-en-20-questions-reponses",
    "vhu": "https://www.service-public.gouv.fr/particuliers/vosdroits/F1468",
    "rgr": "https://www.gov.uk/guidance/pay-less-import-duty-and-vat-when-re-importing-goods-to-the-uk-and-eu",
    "c179b": "https://www.gov.uk/guidance/declare-re-importation-of-a-private-motor-vehicle-from-outside-the-uk-c179b",
    "abroad": "https://www.gov.uk/taking-vehicles-out-of-uk/for-less-than-12-months",
    "pets": "https://www.gov.uk/bring-pet-to-great-britain",
    "fcdo": "https://www.gov.uk/foreign-travel-advice/france/safety-and-security",
    "mib": "https://www.mib.org.uk/learn-about-insurance/driving-abroad/",
    "winter": "https://www.service-public.gouv.fr/particuliers/actualites/A14389",
    "rac_drive": "https://www.rac.co.uk/drive/travel/country/france",
}


def src(key, text):
    return f'<a href="{SRC[key]}" rel="nofollow">{text}</a>'


# The one warning every insured customer must see before paying us.
INSURER_WARNING = ('<div class="box"><h2>Got cover? Ring your insurer before you book anyone</h2>'
                   '<p>Most policies only pay for help the insurer arranged or approved. The RAC, for example, says it only covers '
                   f'services it {src("rac_steps", "arranged or authorised")}. If you want to claim our bill back, get their agreement in writing first. '
                   'We can\'t promise that an insurer will refund you.</p></div>')

GUIDES = []


def guide(path, crumb, title, desc, h1, body, faqs=(), kind="guide", blurb=""):
    GUIDES.append(dict(path=path, crumb=crumb, title=title, desc=desc, h1=h1, body=body, faqs=list(faqs), kind=kind, blurb=blurb))


# ------------------------------------------------------------------ 1
guide(
    "/breakdown-in-france/", "Breakdown in France",
    "Breakdown in France: What to Do, Who to Call, What It Costs",
    "Breakdown in France? What to do on a motorway, a main road or at your campsite, which number to ring, what you'll pay, and how to get the car home.",
    "Breakdown in France: what to do and who to call",
    f'''<p>Who you call depends on where the car stopped. On a motorway you must use the motorway's own service. Anywhere else, the choice is yours.</p>
[[CTA]]
<h2>Who to call, by where you are</h2>
<table>
<thead><tr><th>Where you are</th><th>Who to call first</th><th>Who picks the tow company</th></tr></thead>
<tbody>
<tr><td>Motorway (autoroute, blue "A" signs) or its slip roads</td><td>Orange emergency phone, or 112</td><td>The motorway operator</td></tr>
<tr><td>Motorway service area or rest area</td><td>Orange phone or the staff</td><td>The motorway operator</td></tr>
<tr><td>Main road, country road or town</td><td>Your breakdown provider, or a recovery company</td><td>You do</td></tr>
<tr><td>Campsite, gîte, hotel or car park</td><td>Your breakdown provider, or a recovery company</td><td>You do</td></tr>
<tr><td>Anyone hurt, fire, or the car is blocking traffic</td><td>112</td><td>The police may have it moved</td></tr>
</tbody>
</table>
<p>112 works from any mobile. Calling us first on a motorway won't speed things up, because no outside company is allowed to tow you there. Call us once you're off it.</p>
<h2>The first ten minutes</h2>
<ol class="steps">
  <li><strong>Get off the road if the car still moves.</strong> Take the next exit or pull well over to the right, with your hazard lights on.</li>
  <li><strong>Put your vest on before you get out.</strong> France requires reflective jackets and a warning triangle, and the jacket should be in the cabin, not the boot.</li>
  <li><strong>Get out on the right-hand side.</strong> In a UK car that's the driver's door. Your front passenger is sitting next to the traffic, so they should climb across.</li>
  <li><strong>Get everyone behind the barrier</strong> or well away from the road.</li>
  <li><strong>Put out the triangle, but not on a motorway.</strong> The traffic there is too fast to walk towards.</li>
</ol>
<h2>What it will cost</h2>
<p>On a motorway, the French government sets the price: [[RATE_LINE]]. <a href="/broken-down-french-motorway/">See the full 2027 motorway rates</a>.</p>
<p>Off the motorway there's no set price. Ask for the total, including tax ("toutes taxes comprises", or TTC), before the truck sets off.</p>
<h2>Fix it there or bring it home?</h2>
<p>A puncture or a flat battery is worth fixing on the spot. Those two alone made up over a fifth of British breakdowns in Europe in 2025, according to {src("rac_data", "RAC figures")}. A failed gearbox, clutch or engine is a bigger decision. Our guide to <a href="/repair-in-france-or-bring-car-home/">repairing in France or bringing the car home</a> helps you work it out.</p>
<h2>Before the car leaves your sight</h2>
<ul>
  <li>Take out passports, medicines, phone chargers, house keys and the V5C logbook.</li>
  <li>Photograph the car from all sides, and the mileage.</li>
  <li>Get the garage's name, town and phone number. A photo of the side of the truck usually has all three.</li>
  <li>Say you don't want any repairs until you've agreed a price. <a href="/french-breakdown-phrases/">The French for that is here</a>.</li>
</ul>''',
    faqs=[
        ("What number do I call if I break down in France?", "On a motorway, use the nearest orange emergency phone, or dial 112 if you can't reach one. Anywhere else, call your breakdown provider, or a recovery company if you have no cover."),
        ("Does my UK breakdown cover work in France?", "Usually not, unless you added European cover. Check your car insurance and your bank account too, as some include it."),
        ("Can I tow my car with a rope in France?", "Not on a motorway: it's banned there. On other roads it's only allowed after a breakdown or accident, and only for a short distance."),
        ("Can I leave my car in France and collect it later?", "Yes, if you have a safe place for it. Ask any garage what it charges per day for storage, and keep the car taxed and insured while it's there."),
    ],
    blurb="Who to call on a motorway, a main road or at a campsite, and what it costs.")

# ------------------------------------------------------------------ 2
guide(
    "/car-stuck-in-french-garage/", "Car in a French garage",
    "Car Stuck in a French Garage? Your Rights and Next Steps",
    "UK car stuck in a French garage? What they can charge, how to stop unwanted repairs, a free tool to write to them in French, and how to get the car home.",
    "Is your car stuck in a French garage?",
    f'''<p>Act early. French garages can charge for storage, and they can keep the car until their bill is paid. A few clear messages in the first day or two will save you money.</p>
[[CTA]]
<h2>Ask these five things today</h2>
<ol class="steps">
  <li><strong>What do I owe right now?</strong> Ask for the tow and any inspection as separate lines.</li>
  <li><strong>What do you charge per day for storage, and from which day?</strong> Storage is "frais de gardiennage".</li>
  <li><strong>What's wrong with the car?</strong> Ask for it in writing, so a UK garage can read it too.</li>
  <li><strong>How much is the repair, and when would it be ready?</strong> Ask for a written quote, a "devis".</li>
  <li><strong>When are you open?</strong> Many garages shut for lunch and on Saturday afternoon or Monday, and smaller ones may close for weeks in August.</li>
</ol>
<h2>What a French garage can and can't do</h2>
<table>
<thead><tr><th>Question</th><th>The rule in France</th></tr></thead>
<tbody>
<tr><td>Must they give me a quote?</td><td>Not automatically, but they can't refuse if you ask. They may charge for it if they tell you first.</td></tr>
<tr><td>Am I committed once I have a quote?</td><td>No, only when you sign it. Staying silent isn't agreement.</td></tr>
<tr><td>Can they do extra work without asking?</td><td>No. They need your agreement, and you can refuse to pay for work you didn't accept.</td></tr>
<tr><td>Can they charge for storage?</td><td>Yes. Prices, including storage, must be on display at the garage.</td></tr>
<tr><td>Can they keep my car if I dispute the bill?</td><td>Yes, until it's paid. In practice you pay first and argue afterwards.</td></tr>
<tr><td>Can I have the old parts back?</td><td>Yes, unless it was an exchange part or a free warranty repair.</td></tr>
</tbody>
</table>
<p class="small">Source: {src("inc", "French National Consumer Institute (INC)")}, in French.</p>
<h2>Be careful what you sign</h2>
<p>An "ordre de réparation" is an order for the work to go ahead. A "devis" is only a quote, until you sign it. If you plan to bring the car home unrepaired, sign neither. Send this instead, or <a href="#garage-message">write your own message below</a>:</p>
<div class="fr" lang="fr"><p><strong>Bonjour. Merci de ne faire aucune réparation sur mon véhicule. Il sera rapatrié au Royaume-Uni. Pouvez-vous m'envoyer la facture du remorquage et le tarif journalier de gardiennage ?</strong></p></div>
<p class="small">In English: "Hello. Please don't do any repairs on my vehicle. It will be taken back to the UK. Can you send me the towing invoice and your daily storage rate?"</p>
[[GARAGE]]
<h2>Getting the car released</h2>
<p>The garage will want its bill settled before the truck arrives, so pay by card over the phone or by bank transfer and ask for a receipt. Then tell the garage who is collecting, and leave the key with them. Send us the garage's name, address and opening hours, and we'll arrange a collection time with them.</p>
<h2>If you've already gone home</h2>
<p>That's fine. You don't need to be there. We need a photo of the V5C, the garage's details and your go-ahead. <a href="/how-it-works/">See how collection works</a>.</p>''',
    faqs=[
        ("How much do French garages charge for storage?", "There's no national rate. Each garage sets its own and must display it. Ask for the daily price in writing on the first day."),
        ("Can you collect from a garage without me being there?", "Yes. The garage needs to know we're coming, its bill needs to be paid, and the key needs to be with the car."),
        ("The garage is closed for August. What can I do?", "Ring and leave a message, then email. If the car is locked inside, nobody can move it until the garage reopens, so ask about closing dates as soon as the car arrives."),
    ],
    blurb="Storage fees, what not to sign, and a tool that writes to the garage in French.")

# ------------------------------------------------------------------ 3
guide(
    "/repair-in-france-or-bring-car-home/", "Repair or bring home",
    "Repair Your Car in France or Bring It Home? How to Decide",
    "Repair your car in France, bring it home to the UK or scrap it? Use the free calculator to compare the real costs, and read the French scrapping rules.",
    "Repair it in France, bring it home, or scrap it?",
    f'''<p>Compare the full cost of each choice, not just the repair bill. Waiting in France costs money too.</p>
<h2>The quick answer</h2>
<table>
<thead><tr><th>Your situation</th><th>Usually the best choice</th></tr></thead>
<tbody>
<tr><td>Small fault, part in stock, ready in a day or two</td><td>Repair in France</td></tr>
<tr><td>Tyre, battery, bulb, hose or belt</td><td>Repair in France</td></tr>
<tr><td>Gearbox, clutch or engine, with a long wait for parts</td><td>Bring it home</td></tr>
<tr><td>Still under a UK warranty, or you have a garage you trust</td><td>Bring it home, after checking with the warranty company</td></tr>
<tr><td>You need to be back at work on Monday</td><td>Go home, and have the car follow</td></tr>
<tr><td>Repair and transport both cost more than the car is worth</td><td>Sell or scrap it in France</td></tr>
</tbody>
</table>
<h2>Do this sum</h2>
<p><strong>Repair in France</strong> = repair quote + storage + hotel nights + hire car + changed ferry or tunnel tickets + the trip back to collect it, if you go home first.</p>
<p><strong>Bring it home</strong> = transport to the UK + the repair at UK prices.</p>
<p>Leave out the tow you've already had and the garage's bill so far. You pay those either way.</p>
<p>Then compare both with what the car would sell for in the UK once it's working. If both come out higher, think hard before spending anything.</p>
[[CALC]]
<h3>An example</h3>
<p>Say a car worth £6,000 needs a clutch. The French quote is €1,400, with a nine-day wait for the part. Four people in a hotel for nine nights at €110 a night adds €990, and a hire car at €50 a day adds €450. The "€1,400 repair" now costs €2,840. These numbers are only to show the method, so put your own in.</p>
<h2>Why parts can take longer for a UK car</h2>
<p>Most parts are the same on both sides of the Channel. The ones that aren't are those made for right-hand drive: steering racks, some pedals, wiper parts, dashboards and headlights. Ask the garage whether your part is different for right-hand drive ("conduite à droite") before you accept a date.</p>
<h2>Scrapping a UK car in France</h2>
<ul>
  <li>Only an approved scrapyard, a "centre VHU agréé", may do it.</li>
  <li>It's free if the car is complete, with its engine, bodywork, battery and catalytic converter.</li>
  <li>For a car registered abroad, you hand over the registration document, which is your V5C. Photograph every page first.</li>
  <li>You get a "certificat de destruction". Keep it, tell DVLA, and cancel your insurance only after that.</li>
</ul>
<p class="small">Source: {src("vhu", "French government guidance on scrapping a vehicle")}, in French.</p>
<p>If you have a private plate, apply to keep it before the car is scrapped.</p>
<h2>Want a price to compare?</h2>
<p>Send us the town, the vehicle and your UK postcode. You'll get one fixed price for bringing it home, so you can put it next to the repair quote. If repairing it there is the better deal, do that.</p>
[[CTA]]''',
    faqs=[
        ("Is it cheaper to repair a car in France or the UK?", "It depends on the job. Small repairs are usually cheaper on the spot, because you avoid transport. For big jobs, add up hotels, storage and a hire car before you compare."),
        ("Can I sell my broken-down car in France?", "You can sell it to a French trader, but get a written receipt and tell DVLA you've sold it abroad. A French buyer can't simply drive it on your UK plates."),
        ("Do I pay UK tax on repairs done in France?", "You pay French VAT as part of the garage's bill. HMRC's relief for returning goods allows work done to keep the vehicle in working order, but not upgrades that raise its value."),
    ],
    blurb="A free calculator to compare the costs, plus the scrapping rules.")

# ------------------------------------------------------------------ 4
guide(
    "/insurer-wont-bring-car-home-from-france/", "Insurer won't bring it home",
    "Insurer Won't Bring Your Car Home From France? Options",
    "Has your breakdown insurer refused to bring your car home from France, or said it'll take weeks? Why it happens, what to ask them, and your other options.",
    "Your insurer won't bring your car home from France?",
    f'''<p>It happens more than people expect. European breakdown cover has limits, and the most common one is the value of your car.</p>
<h2>Why insurers say no</h2>
<ul>
  <li><strong>The repair costs more than the car is worth.</strong> RAC policies, for example, only pay to bring a car home if it {src("rac_france", "isn't beyond economical repair")}, and its basic cover pays no more than the car's market value.</li>
  <li><strong>It can be repaired in France before you're due home.</strong> They may pay for a local repair instead.</li>
  <li><strong>You arranged something yourself.</strong> Using your own tow company or garage first can end the claim.</li>
  <li><strong>It was an accident, not a breakdown.</strong> That's usually a claim on your car insurance. <a href="/accident-in-france-uk-car/">What to do after an accident</a>.</li>
  <li><strong>The cause isn't covered.</strong> Wrong fuel, a flat tyre with no spare, or a missed service can all be excluded.</li>
</ul>
<h2>Six questions to ask them</h2>
<ol class="steps">
  <li>What value have you put on my car, and where did that figure come from?</li>
  <li>What repair price are you using? Please send me the garage's estimate.</li>
  <li>Would you think again if a UK garage quoted less for the same job?</li>
  <li>If you won't bring it home, will you pay me what it would have cost you?</li>
  <li>Who's paying the garage's storage while you decide?</li>
  <li>If I arrange transport myself, will you agree in writing to pay towards it?</li>
</ol>
<p>Ask for the answers by email. If they refuse the last one, you'll know where you stand before you spend anything.</p>
<h2>How to push back</h2>
<p>Look up three cars like yours for sale in the UK, with similar age and mileage, and send them the adverts. Get a UK garage to quote for the same repair. If the insurer still says no, make a formal complaint. If you're not happy with the reply, or hear nothing for eight weeks, you can take it to the Financial Ombudsman Service for free.</p>
<h2>If you decide not to wait</h2>
<p>We can bring the car home whatever it's worth, because you're paying for transport, not making a claim. That only makes sense if the car is worth it to you, so <a href="/repair-in-france-or-bring-car-home/">do the sum first</a>. Common reasons people go ahead are a UK garage that can fix it for far less, a car with sentimental value, or a van or motorhome they need back.</p>
[[INSURER_WARNING]]
[[CTA]]''',
    faqs=[
        ("Can I buy European breakdown cover after I've broken down?", "No. Cover has to be in place before the breakdown. If you're already stuck, you'll need to arrange and pay for recovery yourself."),
        ("How long does insurer repatriation take?", "Insurers rarely promise a date. They need the garage's estimate, then a decision, then space on a transporter. Ask yours for each of those dates."),
        ("Will my insurer refund me if I use Faster Recovery?", "Only if they agree to it. Get that in writing before you book. We'll give you an itemised invoice to send them."),
    ],
    blurb="Why they refuse, six questions to ask, and how to push back.")

# ------------------------------------------------------------------ 5
guide(
    "/vehicle-repatriation-france-to-uk/", "Vehicle repatriation",
    "Vehicle Repatriation From France to the UK: How It Works",
    "Vehicle repatriation from France to the UK explained: four ways to bring a car home, average costs, the customs paperwork, and the rules on tax and MOT.",
    "Vehicle repatriation from France to the UK",
    f'''<p>"Repatriation" just means bringing your vehicle back to the country it's registered in. British drivers need it from France {src("rac_data", "more than from any other country in mainland Europe")}.</p>
[[CTA]]
<h2>Four ways to bring a vehicle home</h2>
<table>
<thead><tr><th>Option</th><th>Good for</th><th>Watch out for</th></tr></thead>
<tbody>
<tr><td>Your breakdown insurer</td><td>Anyone with European cover</td><td>Limits on the car's value, and the wait</td></tr>
<tr><td>A recovery company, like us</td><td>No cover, a refused claim, or no time to wait</td><td>You pay, so get one price for the whole trip</td></tr>
<tr><td>A shared car transporter</td><td>A car that rolls and steers, with no rush</td><td>Dates depend on filling the truck. Many won't take a car that won't start</td></tr>
<tr><td>Your own trailer</td><td>Light cars, if you have a suitable tow car and licence</td><td>Trailer weight limits, tolls, and two long drives</td></tr>
</tbody>
</table>
<p>Thinking of an A-frame behind your motorhome? The RAC's guide to France says the Department for Transport {src("rac_drive", "advises they aren't legal for UK drivers abroad")}. Use a trailer instead.</p>
<h2>What repatriation costs</h2>
<p>The RAC put the average cost of bringing a vehicle back from Europe at {src("rac_data", "£1,507 in 2025")}, and says France is one of the cheaper countries. Yours could be well above or below that. Distance and vehicle size matter most. <a href="/price-guide/">See what changes the price</a>.</p>
<h2>Customs: is there tax to pay?</h2>
<p>Since Brexit, a vehicle coming back from France crosses a customs border. For your own UK car, you can normally claim {src("rgr", "Returned Goods Relief")}, which means no import duty or VAT. The main conditions are:</p>
<ul>
  <li>It comes back within three years.</li>
  <li>It's in the same state as when it left. Repairs to keep it working are fine, but upgrades aren't.</li>
  <li>You can show it was yours in the UK before it left. Your V5C and insurance documents do that.</li>
</ul>
<p>HMRC has a form for private vehicles coming back, the {src("c179b", "C179B")}. If the vehicle travels without you, the paperwork goes to the customs agent before it arrives. Tell us if it was repaired in France, because HMRC asks what was done and what it cost.</p>
<h2>Tax, MOT and insurance</h2>
<p>A UK car must stay {src("abroad", "taxed, insured and in MOT")} while it's abroad. If the tax has run out, it can't be driven back into the UK. It has to come on a truck, and you must declare it off the road (SORN) straight away. If the MOT has run out, have it delivered to a garage instead of your street.</p>
<h2>What we need to quote</h2>
<p>The town it's in, the make and model, whether it rolls and steers, and your UK postcode. <a href="/how-it-works/">See the whole process, step by step</a>.</p>''',
    faqs=[
        ("Can a vehicle be repatriated without a V5C?", "Tell us straight away if you don't have it. Other proof, such as your insurance and purchase documents, can help, but it takes longer to sort out."),
        ("Can you repatriate a car that isn't worth much?", "Yes. You're paying for transport, so there's no insurer's value limit. Do check that transport and repair don't cost more than the car is worth to you."),
        ("Can you bring back a French-registered car?", "That's an import, not a return, so different tax and registration rules apply. Call us to talk it through before you book."),
    ],
    blurb="Four ways to bring a vehicle home, average costs and customs rules.")

# ------------------------------------------------------------------ 6
guide(
    "/accident-in-france-uk-car/", "Accident in France",
    "Accident in France in a UK Car: What to Do Step by Step",
    "Had an accident in France in a UK car? What to do at the scene, how the French accident form works, when not to sign, and how to get a damaged car home.",
    "Had an accident in France in your UK car?",
    f'''<p>If anyone is hurt, call 112 now. Once everyone is safe, the French accident form is the most important thing. Read this before you sign it.</p>
<h2>At the scene</h2>
<ol class="steps">
  <li><strong>Stop, hazards on, vests on.</strong> On a motorway, get behind the barrier and use the orange phone.</li>
  <li><strong>Call 112 if anyone is injured</strong>, if the other driver leaves, or if you think they've been drinking.</li>
  <li><strong>Take photos before anything moves:</strong> both cars, both number plates, road signs, skid marks and the wider scene.</li>
  <li><strong>Swap details:</strong> name, address, registration number and insurance. In France, the insurer's details are in the driver's paperwork, as the old windscreen sticker is no longer used.</li>
  <li><strong>Get witnesses' names and numbers</strong> before they drive off.</li>
  <li><strong>If a lorry is involved,</strong> write down the number on the cab as well as the trailer. They can be different, and you need the cab's insurer.</li>
</ol>
<h2>The French accident form (constat amiable)</h2>
<p>Most French drivers carry this form and will expect to fill it in with you. It isn't an admission of blame, but insurers use it to decide who was at fault. Take your time.</p>
<ul>
  <li>Each driver fills in their own column. One form covers both cars, and each of you keeps a copy.</li>
  <li>The tick boxes in the middle matter most. Count your ticks and write the number at the bottom, so none can be added later.</li>
  <li>Use the drawing to show lanes, arrows and road signs.</li>
  <li>If you disagree with something, write it in your "observations" box. You can write in English.</li>
  <li><strong>You don't have to sign it.</strong> The {src("mib", "Motor Insurers' Bureau")} says to sign only if you fully understand the form and agree with all of it.</li>
</ul>
<p>The European accident form has the same layout in each language. Ask your insurer for an English copy and keep it in the glovebox.</p>
<h2>Do you need a Green Card?</h2>
<p>No. UK cars don't need one in France. Your UK policy gives you the legal minimum, which covers damage to other people. It may not cover your own car unless you have full cover in Europe, so check with your insurer.</p>
<h2>Who pays to get the car home?</h2>
<p>Ring your car insurer first, not your breakdown company. Ask whether they'll inspect the car in France or bring it home, and don't let anyone move it from the garage until they've decided. If you can't trace the other driver's insurer, the UK Information Centre, run by the MIB, can help.</p>
<h2>Moving a damaged car</h2>
<p>If your insurer isn't dealing with it, or you only have third-party cover, we can bring it home. Crash-damaged cars need the right truck, so send us photos that show:</p>
<ul>
  <li>all four wheels, and whether they point the same way</li>
  <li>whether the steering turns and the handbrake comes off</li>
  <li>anything leaking, and whether the airbags went off</li>
  <li>how close the car is to a wall or other cars</li>
</ul>
<p>Say if it's a hybrid or electric car. A damaged battery needs special handling, and not every truck or ferry will take one.</p>
[[CTA]]''',
    faqs=[
        ("Do I have to call the police after an accident in France?", "Call 112 if anyone is hurt, or if the other driver leaves or refuses to give their details. For minor bumps, French police often won't come, and the accident form does the job."),
        ("What if the accident form is only in French?", "The box numbers match the English version, so you can compare the two online. If you can't understand it, don't sign. Take photos and swap details instead."),
        ("Can you collect an accident-damaged car?", "Yes. Send us photos first, and check your insurer is happy for it to be moved."),
    ],
    blurb="The French accident form, when not to sign, and moving a damaged car.")

# ------------------------------------------------------------------ 7
guide(
    "/french-breakdown-phrases/", "French phrases and numbers",
    "French Breakdown Phrases and Emergency Numbers to Save",
    "French breakdown phrases to show or play out loud to a tow driver or garage, with the English next to each, plus the emergency numbers for France.",
    "French breakdown phrases and emergency numbers",
    '''<p>Show these on your phone, or read them out. Take a screenshot now, in case you lose signal.</p>
<p id="hear-tip" hidden>Tap Play next to a phrase and your phone will say it in French.</p>
<h2>Emergency numbers in France</h2>
<table>
<thead><tr><th>Number</th><th>What it's for</th></tr></thead>
<tbody>
<tr><td><strong>112</strong></td><td>Any emergency, from any mobile. You can ask for English</td></tr>
<tr><td><strong>15</strong></td><td>Ambulance (SAMU)</td></tr>
<tr><td><strong>17</strong></td><td>Police</td></tr>
<tr><td><strong>18</strong></td><td>Fire service</td></tr>
<tr><td><strong>114</strong></td><td>Emergencies by text, if you're deaf or can't speak</td></tr>
<tr><td><strong>Orange phone</strong></td><td>Motorway breakdowns. Found about every 2 km</td></tr>
</tbody>
</table>
<h2>Saying where you are</h2>
<table>
<thead><tr><th>English</th><th>French</th></tr></thead>
<tbody>
<tr><td>I've broken down.</td><td lang="fr">Je suis en panne.</td></tr>
<tr><td>I'm on the A26, towards Calais.</td><td lang="fr">Je suis sur l'A26, direction Calais.</td></tr>
<tr><td>Near kilometre marker 54.</td><td lang="fr">Près du point kilométrique 54.</td></tr>
<tr><td>There are four of us, with two children.</td><td lang="fr">Nous sommes quatre, dont deux enfants.</td></tr>
<tr><td>Nobody is hurt.</td><td lang="fr">Il n'y a pas de blessé.</td></tr>
<tr><td>Do you speak English?</td><td lang="fr">Parlez-vous anglais ?</td></tr>
</tbody>
</table>
<p>On a motorway, look for the small signs on the verge or the central barrier. They show the road number and the kilometre. That's what the operator will ask you for.</p>
<h2>Saying what's wrong</h2>
<table>
<thead><tr><th>English</th><th>French</th></tr></thead>
<tbody>
<tr><td>It won't start.</td><td lang="fr">Elle ne démarre pas.</td></tr>
<tr><td>The battery is flat.</td><td lang="fr">La batterie est à plat.</td></tr>
<tr><td>I have a puncture.</td><td lang="fr">J'ai un pneu crevé.</td></tr>
<tr><td>The engine is overheating.</td><td lang="fr">Le moteur chauffe.</td></tr>
<tr><td>It's the clutch / the gearbox.</td><td lang="fr">C'est l'embrayage / la boîte de vitesses.</td></tr>
<tr><td>I put in the wrong fuel.</td><td lang="fr">Je me suis trompé de carburant.</td></tr>
<tr><td>It's an automatic.</td><td lang="fr">C'est une boîte automatique.</td></tr>
<tr><td>It's an electric car / a hybrid.</td><td lang="fr">C'est une voiture électrique / hybride.</td></tr>
</tbody>
</table>
<p>Watch out for fuel names. "Gazole" or "gasoil" is diesel. "Essence" is petrol, and "SP95" and "SP98" are unleaded.</p>
<h2>Talking to the tow driver or garage</h2>
<table>
<thead><tr><th>English</th><th>French</th></tr></thead>
<tbody>
<tr><td>How much will it cost, tax included?</td><td lang="fr">Combien ça va coûter, TTC ?</td></tr>
<tr><td>Where are you taking the car?</td><td lang="fr">Où emmenez-vous la voiture ?</td></tr>
<tr><td>Can I have your card, please?</td><td lang="fr">Puis-je avoir votre carte, s'il vous plaît ?</td></tr>
<tr><td>I'd like a written quote.</td><td lang="fr">Je voudrais un devis.</td></tr>
<tr><td>Please don't repair anything without my agreement.</td><td lang="fr">Merci de ne rien réparer sans mon accord.</td></tr>
<tr><td>How much is storage per day?</td><td lang="fr">Quel est le tarif de gardiennage par jour ?</td></tr>
<tr><td>I need a receipt for my insurance.</td><td lang="fr">Il me faut une facture pour mon assurance.</td></tr>
</tbody>
</table>
<h2>Words you'll see on the paperwork</h2>
<ul>
  <li><strong lang="fr">Devis</strong>: a quote. It only commits you once you sign it.</li>
  <li><strong lang="fr">Ordre de réparation</strong>: an order to do the work. Signing it says yes.</li>
  <li><strong lang="fr">Facture</strong>: the invoice.</li>
  <li><strong lang="fr">TTC</strong>: tax included. <strong lang="fr">HT</strong> means the tax will be added.</li>
  <li><strong lang="fr">Main-d'œuvre</strong>: labour.</li>
  <li><strong lang="fr">Carte grise</strong>: the registration document. Yours is the V5C.</li>
  <li><strong lang="fr">Dépanneuse</strong>: a recovery truck.</li>
</ul>
<h2>Rather have someone talk to them for you?</h2>
<p>Call us from the garage. If we're bringing your car home, we'll deal with the garage directly.</p>
[[CTA]]
[[TOOLS]]''',
    faqs=[
        ("What is the French motorway breakdown number?", "There isn't one national number. Use the orange phones beside the motorway, which connect you to that motorway's operator, or dial 112."),
        ("Do 112 operators speak English?", "112 works across Europe and operators can often help in English. Start with your road number, direction and nearest kilometre marker."),
    ],
    blurb="Show-your-phone phrases for the tow driver and garage, plus who to ring.")

# ------------------------------------------------------------------ 8
guide(
    "/motorbike-broken-down-france/", "Motorbike",
    "Motorbike Broken Down in France? Getting It Home to the UK",
    "Motorbike broken down in France? What to do at the roadside, how a bike should be loaded and strapped, and how to get you and the bike home to the UK.",
    "Motorbike broken down in France?",
    f'''<p>A bike is easier to move than a car, but easier to damage too. Here's how to get it and yourself home in one piece.</p>
[[CTA]]
<h2>At the roadside</h2>
<ul>
  <li>Get the bike as far right as you can, then get yourself behind the barrier. Don't try to fix it on the hard shoulder.</li>
  <li>Keep your helmet on until you're behind the barrier, and put your hi-vis vest on.</li>
  <li>On a motorway, use the orange phone or 112. Only the motorway's approved recovery company can collect you. Ask for the price before they load it.</li>
  <li>When you ring, say it's a motorbike ("une moto"). They may need to send a different truck.</li>
</ul>
<h2>Small faults worth checking first</h2>
<p>Before you call for a truck, check the kill switch, the side-stand switch, the fuel tap if you have one, the battery terminals and the main fuse. A loose battery terminal after a long day of vibration is easy to miss, and it takes two minutes to tighten.</p>
<h2>How a bike should be loaded</h2>
<p>If a local truck arrives and the driver isn't used to bikes, it's fine to ask for these:</p>
<ul>
  <li>The bike upright, with the front wheel in a chock or hard against the headboard</li>
  <li>Straps on the yokes or frame, not on the handlebar grips, mirrors or plastic</li>
  <li>Soft loops where a strap touches paint or chrome</li>
  <li>The suspension pressed down partway, not all the way</li>
  <li>The bike in gear, and not resting on its side stand</li>
</ul>
<p>Take photos before it's loaded and after it's strapped down.</p>
<h2>Luggage and riding kit</h2>
<p>Take removable panniers and the top box with you if you can. Keep your helmet and jacket: you may find a hire bike or a lift, and airlines and trains will take them. Leave the key with the garage, including the one for the steering lock.</p>
<h2>Getting yourself home</h2>
<p>You don't have to travel with the bike. Many riders take the train to Paris or Lille and the Eurostar from there, and have the bike follow. If you're in a group, the others can carry on with the trip while we deal with the bike. Want to travel back with it? Ask when you call.</p>
<h2>What we need to know</h2>
<ul>
  <li>Make, model and rough weight. A big tourer and a 125 need different handling.</li>
  <li>Does it roll? Does the steering turn? Is the steering lock off?</li>
  <li>Any crash damage, leaks, or a seized wheel</li>
  <li>Sidecar, trike or trailer</li>
</ul>''',
    faqs=[
        ("Does my UK bike breakdown cover work in France?", "Only if it includes Europe. Some bike insurance does, so check the policy. If it does, ring them before you arrange anything yourself."),
        ("Can you collect a motorbike from a campsite or hotel?", "Yes. Send us a location pin and a photo of the bike and where it's parked."),
        ("Will my bike be insured on the way home?", "Yes, insurance while we transport it is part of the price. Take photos first, and tell us about any damage that's already there."),
    ],
    blurb="Roadside checks, how to load a bike properly, and getting home.")

# ------------------------------------------------------------------ areas
guide(
    "/broken-down-normandy-brittany/", "Normandy & Brittany",
    "Broken Down in Normandy or Brittany? Recovery to the UK",
    "Broken down in Normandy or Brittany? How breakdowns work on Brittany's toll-free roads, what to do if you'll miss your ferry, and how to get the car home.",
    "Broken down in Normandy or Brittany?",
    '''<p>You're in a good part of France to break down in. The Channel is close, and there are several ferry ports besides Calais.</p>
[[CTA]]
<h2>Will you miss your ferry?</h2>
<p>Ring the ferry company as soon as you know. It's much easier to move a booking before the ship sails than after. Ask two things: can you change the date, and can you travel as foot passengers if the car isn't coming? Some sailings don't take foot passengers, and overnight ones may need a cabin.</p>
<h2>How far you are from Calais</h2>
<table>
<thead><tr><th>Town</th><th>Rough distance to Calais by road</th><th>Nearest ferry port to the UK</th></tr></thead>
<tbody>
<tr><td>Rouen</td><td>215 km</td><td>Dieppe or Le Havre</td></tr>
<tr><td>Caen</td><td>340 km</td><td>Ouistreham</td></tr>
<tr><td>Cherbourg</td><td>460 km</td><td>Cherbourg</td></tr>
<tr><td>Rennes</td><td>490 km</td><td>Saint-Malo</td></tr>
<tr><td>Quimper</td><td>700 km</td><td>Roscoff</td></tr>
</tbody>
</table>
<p>The nearest port isn't always the cheapest way home for a truck. We work out the crossing when we quote, and it's included in your price.</p>
<h2>Brittany's main roads aren't toll motorways</h2>
<p>Brittany's big dual carriageways, such as the N12 through Saint-Brieuc and the N165 through Vannes and Lorient, have no tolls. They look like motorways, but you may not see orange phones as often. If you break down on one, get behind the barrier and dial 112. They'll tell you who can collect you. On expressways, as on motorways, it may have to be an approved company.</p>
<p>In Normandy, the A13 from Paris to Caen is a toll motorway with its own recovery service, while the A84 from Caen to Rennes is free.</p>
<h2>Where we collect</h2>
<ul>
  <li>The D-Day beaches, <a href="/broken-down-caen-bayeux/">Bayeux and Caen</a>, and <a href="/broken-down-cherbourg/">Cherbourg and the Cotentin</a></li>
  <li>Mont-Saint-Michel, and <a href="/broken-down-saint-malo/">Saint-Malo and Dinan</a></li>
  <li><a href="/broken-down-rouen/">Rouen</a>, Étretat, Honfleur and Deauville</li>
  <li>Rennes, the Gulf of Morbihan, Quimper and Finistère</li>
  <li>Campsites, gîtes and garages in between</li>
</ul>
<h2>Parked down a narrow lane?</h2>
<p>A lot of gîtes here are at the end of a single-track lane. Send us a photo of the way in, and tell us about low trees, tight gateways or soft ground. A smaller truck can bring the car out to a bigger one if needed. It's better to know before the truck sets off.</p>''',
    faqs=[
        ("Can my car go home from Caen, Cherbourg or Saint-Malo?", "Sometimes. It depends on space on the ship, the day and the truck. We compare the routes when we quote, and you pay one price either way."),
        ("My car broke down on Mont-Saint-Michel. Can you reach it?", "The visitor car parks are on the mainland, so the car can be collected from there. Send us your parking area and row."),
    ],
    kind="area", blurb="Ferry ports, toll-free roads and gîtes down narrow lanes.")

guide(
    "/broken-down-south-of-france/", "South of France",
    "Broken Down in the South of France? Get Your Car Home",
    "Broken down in the South of France? What to do in the heat, how far home really is, whether to fly back first, and how your car gets home to the UK.",
    "Broken down in the South of France?",
    f'''<p>You're a long way from home, so the best plan is often to split up: you fly back, and the car follows by road.</p>
[[CTA]]
<h2>How far it really is</h2>
<table>
<thead><tr><th>From</th><th>Rough distance to Calais by road</th></tr></thead>
<tbody>
<tr><td>Avignon</td><td>980 km</td></tr>
<tr><td>Montpellier</td><td>1,050 km</td></tr>
<tr><td>Marseille</td><td>1,060 km</td></tr>
<tr><td>Nice</td><td>1,220 km</td></tr>
<tr><td>Perpignan</td><td>1,140 km</td></tr>
</tbody>
</table>
<p>That's more than one day's driving for a truck, because lorry drivers must take rest breaks by law. Be wary of anyone who promises to have your car back in the UK tomorrow. We'll tell you the real timing when you book.</p>
<h2>Fly home, or wait?</h2>
<p>Nice, Marseille, Montpellier, Toulon and Perpignan all have airports. For a family, flights often cost less than a few extra hotel nights in July or August. Take what you need for the week, leave the key with the garage, and we'll collect without you.</p>
<h2>Overheating is the classic southern breakdown</h2>
<p>Engine overheating and coolant problems made up 6% of British breakdowns in Europe in 2025, according to the {src("rac_data", "RAC")}. Summer queues on the A7, A8 and A9 are where weak cooling systems give up. If the needle climbs:</p>
<ul>
  <li>Turn the air conditioning off and the heater on full. It's unpleasant, but it takes heat out of the engine.</li>
  <li>Stop as soon as it's safe, and turn the engine off.</li>
  <li>Don't open the coolant cap while it's hot. It can spray boiling water.</li>
  <li>Don't keep driving "just to the next exit". A £50 hose can turn into a new engine.</li>
</ul>
<h2>Waiting in the heat</h2>
<p>Get out of the car, away from the road and into shade. Never leave children or pets inside. Keep a few litres of water in the car in summer. If anyone feels faint or confused, call 112.</p>
<h2>Wildfire season</h2>
<p>The UK government warns that {src("fcdo", "the wildfire risk is highest in the south")}, mostly along the Mediterranean coast in hot, dry weather. Don't pull over onto dry grass, as a hot exhaust can set it alight. Roads can also close at short notice, which can delay a collection.</p>
<h2>Where we collect</h2>
<ul>
  <li><a href="/broken-down-nice-cannes/">Nice, Cannes</a>, Antibes, Saint-Tropez and the Var</li>
  <li>Marseille, Aix-en-Provence, Avignon and the Luberon</li>
  <li>Montpellier, Nîmes, Béziers, Narbonne and Carcassonne</li>
  <li>Perpignan and the road to Spain</li>
</ul>''',
    faqs=[
        ("Is it worth bringing a car home from the South of France?", "Distance is a big part of the price, so it will usually cost more than from the north. Compare it with the repair quote and what the car is worth before you decide."),
        ("Can you collect from an underground car park in Nice or Cannes?", "Often, yes, but height is the problem. Send us a photo of the height limit sign. The car may need to be winched or pushed out first."),
        ("What if the breakdown happens in August?", "Allow extra time. Roads are at their busiest and some garages close for weeks, so ask the garage about its closing dates on day one."),
    ],
    kind="area", blurb="The real distances, flying home first, and overheating in summer queues.")

guide(
    "/broken-down-french-alps/", "French Alps",
    "Car Broken Down in the French Alps? Recovery to the UK",
    "Broken down in the French Alps on a ski trip? Common cold-weather faults, the winter tyre rules, why Saturdays cost more, and how to get your car home.",
    "Broken down in the French Alps?",
    f'''<p>Ski trips are hard on cars: long motorway runs, steep climbs, then a week parked in the cold. If yours has given up, here's what to do.</p>
[[CTA]]
<h2>Won't start after a week in the snow?</h2>
<ul>
  <li><strong>Flat battery.</strong> The most likely cause. Cold cuts a battery's power, and an old one may not recover. Try a jump start before you pay for a tow.</li>
  <li><strong>Frozen diesel.</strong> Diesel can thicken in hard frost and block the filter. Filling up near the resort can help, as winter diesel is often sold there.</li>
  <li><strong>Frozen handbrake.</strong> If a back wheel won't turn, don't force it. Next time, leave the car in gear with the handbrake off and the wheels chocked.</li>
  <li><strong>Weak coolant.</strong> If it has frozen, don't start the engine. Get it warmed up and checked first.</li>
</ul>
<h2>Winter tyres or chains are the law</h2>
<p>From 1 November to 31 March, you must have winter tyres fitted, or carry snow chains or socks, in marked mountain areas. It covers {src("winter", "34 French departments")}, including those in the Alps, and it applies to UK cars, vans and motorhomes. Signs show where each zone starts and ends. A recovery driver may not be able to help you down a snowy road without them.</p>
<h2>Saturday is the worst day to break down</h2>
<p>Most ski weeks change over on a Saturday. The roads down from Moûtiers, Albertville and Cluses are full, and recovery trucks are too. On motorways, the government rate goes up by 50% all weekend: [[RATE_NIGHT]]. If the car is safe in a car park and you can wait, a weekday is calmer and cheaper.</p>
<h2>Getting everyone home</h2>
<p>You have more choice than it seems. Geneva, Lyon, Chambéry and Grenoble have airports, and trains run from Moûtiers, Bourg-Saint-Maurice and Chambéry. Tell us how many people and how much ski kit you have. Skis and boots can usually stay in the car if you lock them out of sight, but take your valuables.</p>
<h2>Where we collect</h2>
<ul>
  <li>The Tarentaise: Courchevel, Méribel, Val Thorens, Les Arcs, Tignes and Val d'Isère</li>
  <li>Chamonix, Megève, Morzine, Avoriaz and Les Gets</li>
  <li>Alpe d'Huez, Les Deux Alpes and Serre Chevalier</li>
  <li>Annecy, Chambéry, Grenoble and the valley towns</li>
</ul>
<h2>Two things to tell us</h2>
<p><strong>Is it under cover?</strong> Many resorts have underground car parks with low roofs, and a normal recovery truck won't fit. Send a photo of the height sign. <strong>Is the road open?</strong> High passes close in winter, and heavy snow can hold up a truck for a day. We'd sooner tell you that than promise a time we can't keep.</p>''',
    faqs=[
        ("How far is it from the Alps to Calais?", "Roughly 850 to 1,000 km by road, depending on the resort. It's more than a day's driving for a truck, so we'll give you the timing when you book."),
        ("Can I leave my car in the resort and fly home?", "Yes. Tell the car park or your accommodation, ask what they charge after your stay ends, and leave the key with someone we can contact."),
        ("Do you cover the Alps in summer?", "Yes. In summer the usual problems are overheating on the climbs and hot brakes on the way down. If your brakes smell or feel soft, stop and let them cool."),
    ],
    kind="area", blurb="Cold-weather faults, winter tyre rules and Saturday changeovers.")

guide(
    "/broken-down-bordeaux-dordogne/", "Bordeaux & Dordogne",
    "Broken Down in Bordeaux or the Dordogne? Get Home to the UK",
    "Broken down near Bordeaux, in the Dordogne or on the Atlantic coast? Village garages, free motorways, long distances, and how to get your car home.",
    "Broken down in Bordeaux, the Dordogne or the south-west?",
    '''<p>The south-west is full of British holidaymakers, but it's rural, and help can be thin on the ground. Knowing how things work here saves days.</p>
[[CTA]]
<h2>Village garages: how to get the best from them</h2>
<ul>
  <li><strong>Go before noon.</strong> Most close from about 12 to 2, and lunch is taken seriously.</li>
  <li><strong>Ask about August.</strong> Small garages often shut for two or three weeks. Look for "fermeture annuelle" on the door.</li>
  <li><strong>Ask who the main dealer is.</strong> The nearest one for your make may be in Périgueux, Bergerac, Limoges or Bordeaux, and a modern fault code may need them.</li>
  <li><strong>Ask your host.</strong> Gîte and campsite owners know which garage answers the phone.</li>
</ul>
<h2>Motorway, or not?</h2>
<p>It matters here, because the rules change from one road to the next.</p>
<table>
<thead><tr><th>Road</th><th>What to know</th></tr></thead>
<tbody>
<tr><td>A10 (Paris to Bordeaux)</td><td>Toll motorway. Orange phone, approved company only</td></tr>
<tr><td>A89 (Bordeaux to Périgueux and Brive)</td><td>Toll motorway through quiet country, with long gaps between exits</td></tr>
<tr><td>A20 (Limoges to Brive)</td><td>Free on this stretch, but still a motorway, so the same towing rules apply</td></tr>
<tr><td>A63 (Bordeaux to Biarritz)</td><td>Busy with lorries heading for Spain. Get well behind the barrier</td></tr>
<tr><td>N and D roads</td><td>You choose who collects you</td></tr>
</tbody>
</table>
<p><a href="/broken-down-french-motorway/">What a motorway tow costs in 2027</a>.</p>
<h2>Lost for an address?</h2>
<p>Plenty of houses here have a hamlet name, called a "lieu-dit", and no street number. A WhatsApp location pin is far better than an address. Send a photo of the nearest road sign too, in case your signal drops.</p>
<h2>How far you are from Calais</h2>
<table>
<thead><tr><th>From</th><th>Rough distance by road</th></tr></thead>
<tbody>
<tr><td>Limoges</td><td>690 km</td></tr>
<tr><td>Bergerac</td><td>840 km</td></tr>
<tr><td>Bordeaux</td><td>870 km</td></tr>
<tr><td>Toulouse</td><td>970 km</td></tr>
<tr><td>Biarritz</td><td>1,060 km</td></tr>
</tbody>
</table>
<p>There are airports at Bordeaux, Bergerac, Limoges, Biarritz and Toulouse, so flying home while the car follows by road is often the easiest plan.</p>
<h2>Where we collect</h2>
<ul>
  <li>Bordeaux, Arcachon, the Médoc and Saint-Émilion</li>
  <li>Sarlat, Bergerac, Périgueux and the rest of the Dordogne</li>
  <li>The Lot, Cahors and Rocamadour</li>
  <li>La Rochelle, Royan and Île d'Oléron</li>
  <li>Biarritz, the Landes surf coast and the Pyrenees</li>
</ul>
<h2>Own a second home here?</h2>
<p>If you keep a UK car at a house in France and it no longer runs, tell us how long it's been there and whether its UK tax and MOT are up to date. Cars that have been in France for a long time can need extra paperwork. <a href="/vehicle-repatriation-france-to-uk/">Read how repatriation and customs work</a>.</p>''',
    faqs=[
        ("Can you collect from a campsite on the Atlantic coast?", "Yes. Tell us the campsite name and pitch number, and whether the car or motorhome is on sand or soft ground, because it may need to be winched out."),
        ("My car broke down just over the border in Spain. Can you help?", "We work in France. Call us anyway, because if it can be brought over the border we may be able to take it from there."),
    ],
    kind="area", blurb="Village garages, which roads count as motorways, and long distances.")
