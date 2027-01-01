"""Service pages: what we do, by situation and vehicle. Same rules as places.py.

[[QUOTE]] puts the WhatsApp quote form in the page.
"""
from guides import SRC, guide, src
from places import short

SRC["tacho"] = "https://www.gov.uk/government/publications/approved-tachograph-centre-special-notice-02-26/approved-tachograph-centre-special-notice-02-26"

guide("/car-recovery-france-to-uk/", "Car recovery France to UK",
      "Car Recovery France to UK: Any Car, Any Condition, 24/7",
      "Car recovery from France to the UK, door to door. Stuck at the roadside, in a French garage or already home without the car? One fixed price. Call 24/7.",
      "Car recovery from France to the UK",
      short("we collect your car anywhere in mainland France and deliver it to your home or garage in the UK. It doesn't have to start, and you don't have to be there.")
      + '''[[CTA]]
<h2>Where is your car now?</h2>
<table>
<thead><tr><th>It's here</th><th>What we need first</th></tr></thead>
<tbody>
<tr><td>At the roadside</td><td>Your location pin. On a motorway, the approved company has to move it off first</td></tr>
<tr><td>In a French garage</td><td>The garage's name and phone number, and what you still owe</td></tr>
<tr><td>In a recovery yard after a motorway tow</td><td>The tow company's paperwork or card, and the yard's opening hours</td></tr>
<tr><td>At a hotel or campsite</td><td>The bay or pitch number, and who has the key</td></tr>
<tr><td>At a house or gîte</td><td>A photo of the way in, and someone who can open the gate</td></tr>
<tr><td>In a pound</td><td>The release paper. <a href="/car-impounded-in-france/">How to get it</a></td></tr>
</tbody>
</table>
<h2>It doesn't need to drive</h2>
<p>A car that won't start can still come home. What matters is how it can be loaded, so check these four things, or ask the garage to:</p>
<ol class="steps">
  <li><strong>Does it roll?</strong> A seized wheel or a stuck parking brake changes the equipment we need.</li>
  <li><strong>Does it steer?</strong> Check that the steering lock comes off.</li>
  <li><strong>Will it go into neutral?</strong> Automatics with a flat battery often won't.</li>
  <li><strong>Is anything hanging off or leaking?</strong> Send photos of all four sides and underneath if you can.</li>
</ol>
<h2>Two ways to bring it home</h2>
<table>
<thead><tr><th><span class="vh">Topic</span></th><th>Its own truck</th><th>Shared load</th></tr></thead>
<tbody>
<tr><td>Speed</td><td>The fastest way</td><td>Slower, as it waits for other vehicles going the same way</td></tr>
<tr><td>Cost</td><td>Higher</td><td>Can be lower</td></tr>
<tr><td>Best for</td><td>Storage fees building up, a car you need for work, an unsafe spot</td><td>A car that's safe where it is, and no rush</td></tr>
</tbody>
</table>
<p>A shared load depends on what's travelling that week. Ask for both when you call, and we'll tell you what's possible.</p>
<h2>What's in the price</h2>
[[INCLUDED]]
<p>You get one figure for the whole trip, and nothing is booked until you agree. <a href="/price-guide/">What makes it go up or down</a>.</p>
[[QUOTE]]
<h2>Not a car?</h2>
<p>We also bring home <a href="/van-recovery-france-to-uk/">vans</a>, <a href="/motorhome-caravan-recovery-france/">motorhomes and caravans</a>, <a href="/motorbike-broken-down-france/">motorbikes</a>, <a href="/electric-car-broken-down-france/">electric cars</a> and <a href="/classic-sports-car-recovery-france/">classic and sports cars</a>.</p>''',
      [("Do I have to travel with the car?", "No. You can go home first. Leave the key with the garage, hotel or a neighbour, and we'll sort out the collection with them."),
       ("Can you deliver straight to my garage?", "Yes. Give us the garage's address and opening hours, and tell them it's coming so they have space."),
       ("Which part of France do you cover?", "All of mainland France, from Calais to the Riviera and the Spanish border."),
       ("What if my insurer has refused to bring it back?", "You can still use us, as you're paying for transport and not making a claim. Get the refusal in writing first, in case you want to complain later.")],
      kind="service", blurb="Roadside, garage or yard: what we need, and two ways to bring it home.")

guide("/car-left-in-france/", "Car left behind in France",
      "Car Left Behind in France? We Bring It Home Without You",
      "Home in the UK but your car is still in France? How to get it back without flying out: who hands over the key, what to sign, and what to sort out first.",
      "You're home, but your car is still in France?",
      short("you don't need to go back for it. We need the address, a photo of the V5C, and someone in France who can hand over the key. We do the rest.")
      + '''[[CTA]]
<h2>Three things to do today</h2>
<ol class="steps">
  <li><strong>Find out what it's costing you.</strong> Ask the garage or yard for its daily storage price and the total so far. If it's high, ask if the car can wait somewhere else.</li>
  <li><strong>Find out where the key is.</strong> If it came home in your pocket, send it back by tracked courier now, because that often takes longer than anything else.</li>
  <li><strong>Check its tax, insurance and MOT.</strong> Keep it insured while it's in France. If the tax or MOT has run out, it can still come home on a truck.</li>
</ol>
<h2>Who can hand the car over?</h2>
<p>It can be anyone reliable who'll be there on the day: a garage, a hotel reception, a campsite office, a neighbour or your letting agent. Give us their name and number, and tell them we'll be in touch. They should look at the driver's name and number plate, which you'll have from us, before they give out the key.</p>
<h2>A note they can keep</h2>
<p>A garage or campsite may want your permission in writing. Email them this, with the details filled in and a copy of your passport:</p>
<div class="fr" lang="fr"><p><strong>Bonjour. Je suis propriétaire du véhicule immatriculé [number plate]. J'autorise Faster Recovery à venir le chercher et à le transporter au Royaume-Uni. Merci de leur remettre le véhicule et la clé. Cordialement, [your name]</strong></p></div>
<p class="small">In English: "Hello. I own the vehicle with registration [number plate]. I authorise Faster Recovery to collect it and take it to the UK. Please give them the vehicle and the key. Kind regards, [your name]"</p>
<h2>Cars that have been there a while</h2>
<p>If a car has stood for months at a holiday home, expect a flat battery, soft tyres and brakes that have rusted on. None of that stops us collecting it, but tell us, so the right truck comes. Ask your neighbour to take photos of each wheel and the space around the car.</p>
<p>How long it's been out of the UK matters too. The customs relief for your own returning car normally has a three-year limit. <a href="/vehicle-repatriation-france-to-uk/">How that works</a>.</p>
<h2>What's in the car?</h2>
<p>Ask someone to take out anything valuable, plus food, alcohol, gas bottles and medicines. Then have them photograph the inside. Camping gear and clothes are usually fine if you tell us roughly what's there.</p>
<h2>After an illness or a death</h2>
<p>Sometimes a car is left because the driver was taken ill or has died. If you're sorting this out for someone else, tell us when you call and we'll go at your pace. You may need to show you can act for the owner, such as a power of attorney, or a will and death certificate.</p>
[[QUOTE]]''',
      [("Can you collect my car if the garage is closed when I call?", "We can't collect it until they open, but we can plan everything. Send us the garage's details and we'll ring them when they're back."),
       ("How will I know the car is safe?", "Ask whoever hands it over to take dated photos first. We send you updates by phone or WhatsApp on the way."),
       ("My car was repaired after I left. Can you still bring it?", "Yes. Pay the garage, ask for an itemised invoice, and send us a copy. The repair may have to be mentioned in the customs paperwork.")],
      kind="service", blurb="Get it home without going back: keys, permission and storage.")

guide("/van-recovery-france-to-uk/", "Van recovery",
      "Van Recovery France to UK: Work Vans and Campers, 24/7",
      "Van broken down in France? What to do about tools, goods and customs papers, the sizes we need to know, and how to get your van and load back to the UK.",
      "Van broken down in France?",
      short("tell us the van's size, its weight and what's inside. The load matters as much as the van, because goods need their own paperwork to cross the border.")
      + '''[[CTA]]
<h2>Three numbers to send us</h2>
<table>
<thead><tr><th><span class="vh">Topic</span></th><th>Where to find it</th><th>Why we ask</th></tr></thead>
<tbody>
<tr><td>Length and height, such as L3H2</td><td>Handbook, or tape measure. Add the roof rack and ladders</td><td>Some vans are too tall for a normal car transporter</td></tr>
<tr><td>Maximum weight</td><td>V5C box F.1, or the plate inside the door</td><td>Over 3.5 tonnes needs a bigger truck</td></tr>
<tr><td>Weight of the load</td><td>Your best guess</td><td>A full van can weigh a tonne more than an empty one</td></tr>
</tbody>
</table>
<h2>What's in the back?</h2>
<ul>
  <li><strong>Your own tools:</strong> make a list with rough values, and take the expensive ones home with you if you can. If you travelled out on a carnet (ATA), keep it with you, as it must be stamped on the way back.</li>
  <li><strong>Goods for a customer:</strong> ring the customer and your customs agent first. It may be quicker to send another van for the load and have us bring the empty one.</li>
  <li><strong>Someone's furniture:</strong> the owner needs to know where it is and whether it's insured while it waits.</li>
  <li><strong>Gas, paint, fuel or chemicals:</strong> tell us before anything else. They may have to come out before the van goes on a ferry or through the tunnel.</li>
</ul>
<h2>Don't leave it full in a yard overnight</h2>
<p>Vans with UK plates get broken into. If it has to wait, ask the garage to put it inside, or park it with the back doors tight against a wall. Take the sat nav, the fuel card and anything with a customer's address on it.</p>
<h2>Keep the job going</h2>
<p>If you've got work to finish, ask the garage about a hire van. Many French hire firms want a credit card in the driver's name, and some don't allow their vans out of the country. We can take your van home while you carry on.</p>
<h2>Tachographs and operator licences</h2>
<p>Since 1 July 2026, vans over 2.5 tonnes that carry goods for payment on international trips '''+src("tacho","must have a tachograph")+'''. If yours has one, print or save your hours before the power goes, and note the time of the breakdown.</p>
<h2>Campers and day vans</h2>
<p>If yours has a bed, gas or a pop-top roof, read <a href="/motorhome-caravan-recovery-france/">our motorhome page</a> as well. Strap the roof down and turn the gas off at the bottle.</p>
[[QUOTE]]''',
      [("Can you bring a loaded van back?", "Often, if it's not over its maximum weight and the load has the right papers. Tell us what's in it when you call."),
       ("Can you collect a company van?", "Yes. We'll need the company's permission, the V5C or lease company's agreement, and the name to put on the invoice."),
       ("Does van breakdown cover work in France?", "Only if it includes Europe and business use. Many van policies leave out one or the other, so check both.")],
      kind="service", blurb="Sizes, tools and goods in the back, and getting the load home.")

guide("/classic-sports-car-recovery-france/", "Classic and sports cars",
      "Classic or Sports Car Broken Down in France? Get It Home",
      "Classic, sports or supercar broken down in France? How to have a low or valuable car loaded without damage, what to photograph, and how to get it home.",
      "Classic or sports car broken down in France?",
      short("don't let the first truck that turns up drag it on. Low, old and valuable cars need a long, shallow ramp and wheel straps. Tell us the ground clearance and the value, and ask about covered transport.")
      + '''[[CTA]]
<h2>Before anyone loads it</h2>
<ul>
  <li><strong>Find the towing eye.</strong> On many modern sports cars it screws in behind a small cover, and it lives in the toolkit. Without it, people hook onto the suspension, which bends.</li>
  <li><strong>Measure the lowest point.</strong> It's usually the front splitter or the exhaust.</li>
  <li><strong>Raise the nose</strong>, if the car has a lift system, while there's still power in the battery.</li>
  <li><strong>Ask for wheel straps.</strong> Say: <span lang="fr"><strong>"Sanglez uniquement les roues, s'il vous plaît."</strong></span> ("Please strap the wheels only.")</li>
  <li><strong>Ask for planks</strong> if the ramp is steep: <span lang="fr"><strong>"La voiture est très basse, il faut des cales."</strong></span> ("The car is very low, it needs blocks.")</li>
</ul>
<h2>Take these photos</h2>
<p>All four sides, each wheel, the front lip from low down, the roof, the seats and the mileage. Do it again once the car is on the truck. It only takes two minutes, and it settles any argument about a scratch.</p>
<h2>Tell us what it's worth</h2>
<p>Transport insurance has limits, so we need the car's real value before we quote. If you have an agreed value with your own insurer, send us that page. Ask them too whether your policy covers the car while it's on a truck.</p>
<h2>Old cars: small faults that look big</h2>
<p>Plenty of classics stop for a cheap reason. In hot weather, fuel can boil in the line, and the car starts again once it has cooled. Check for a loose coil wire, worn points, a blocked filter or a blown fuse. A French classic car club or a village garage with an older mechanic can be a great help.</p>
<h2>Modern supercars: don't push it</h2>
<p>With paddle-shift gearboxes, electric parking brakes and four-wheel drive, pushing or towing can do real damage. Put it in transport mode, if it has one, while the battery still works. The handbook or the dealer will tell you how.</p>
<h2>On a tour, rally or track day?</h2>
<p>Ask the organisers if they have a support truck that can take the car to a safe garage. If it's Le Mans week, <a href="/broken-down-le-mans/">read this first</a>. Give us the organiser's number as well as yours, in case you've moved on to the next hotel.</p>
<h2>Where to keep it while it waits</h2>
<p>Indoors, with the key handed to a named person. If it must stay outside, cover it, disconnect the battery if you can, and don't post its location online.</p>
[[QUOTE]]''',
      [("Can my car travel in a covered truck?", "Ask when you call. It depends on what's available and how quickly you need the car back, and it costs more than an open truck."),
       ("Can you collect a car with no road tax or MOT, such as an older classic?", "Yes, because it travels on a truck. Tell us if it's registered in the UK and send a photo of the V5C."),
       ("Should I have it repaired in France?", "For a small fault, yes. For engine or bodywork on a rare car, many owners prefer a specialist they know at home.")],
      kind="service", blurb="Loading a low or valuable car without damage.")

SRC["aa_cover"] = "https://www.theaa.com/european-breakdown-cover"
SRC["rac_cover"] = "https://www.rac.co.uk/breakdown-cover/european-breakdown-cover"

guide("/breakdown-cover-france/", "Breakdown cover for France",
      "Breakdown Cover France: Will It Bring Your Car Home?",
      "What breakdown cover in France pays for, and when it won't bring your car home. Real AA and RAC limits, five questions to ask, and what to do with no cover.",
      "Breakdown cover in France: what it does and doesn't do",
      short("good cover pays for the tow, the garage visit and your hotel. Getting the car back to the UK is where policies differ most, so check that part before you travel. You can't buy it once you've broken down.")
      + '''<p>We don't sell breakdown cover, and we're not paid to recommend any. We bring home cars that aren't covered, or that an insurer won't bring back, so this page is about the gaps we think you should know.</p>
<h2>What two big providers say</h2>
<p>These figures come from the AA's and RAC's own pages, checked in January 2027. Prices and limits change, so read the policy itself before you buy.</p>
<table>
<thead><tr><th>What's covered</th><th>'''+src("aa_cover","AA")+'''</th><th>'''+src("rac_cover","RAC")+'''</th></tr></thead>
<tbody>
<tr><td>Help at the roadside or a tow to a garage</td><td>Yes, by a local agent</td><td>Yes, by a local garage</td></tr>
<tr><td>Garage labour and parts</td><td>Optional extra, up to £500</td><td>Labour only: £150, or £1,000 on the top level, if it's fixed within 7 working hours</td></tr>
<tr><td>Hotels</td><td>Up to £500</td><td>Up to £500 instead of travel costs, or £1,200 as well as travel on the top level</td></tr>
<tr><td>Other travel, such as a hire car</td><td>Up to £1,500</td><td>Up to £1,500, or £3,000 on the top level</td></tr>
<tr><td>Bringing the car home</td><td>Included, within the policy's rules</td><td>Only if it's not "beyond economical repair", and up to its market value</td></tr>
<tr><td>Can you buy it after breaking down?</td><td>No</td><td>No, it has to start before the breakdown</td></tr>
</tbody>
</table>
<h2>The catch with older cars</h2>
<p>"Beyond economical repair" means the repair would cost more than the car is worth. On an older car that doesn't take much. A £3,000 car with a £3,500 gearbox problem can be left in France, even though you have cover and the car means a lot to you. The insurer helps you get home, and the car becomes yours to sort out.</p>
<p>So before you travel, look up what your car is really worth. If it's a low figure, ask the insurer what happens to the car in that case.</p>
<h2>Five questions to ask before you buy</h2>
<ol class="steps">
  <li><strong>Will you bring my car home if the repair costs more than it's worth?</strong> If not, ask who pays to move or scrap it.</li>
  <li><strong>Who decides whether it's repaired in France or brought home?</strong> Usually it's the insurer.</li>
  <li><strong>Is there an age, weight or length limit?</strong> This matters for older cars, motorhomes, large vans and anything you tow.</li>
  <li><strong>How many claims can I make on one trip?</strong> Some levels allow only one.</li>
  <li><strong>How long can I be away?</strong> Long trips often go over the limit for a single trip.</li>
</ol>
<h2>What no policy changes</h2>
<p>On a French motorway, your insurer can't send its own truck. You still use the orange phone or dial 112, and the approved company tows you off. You may have to pay there and claim it back, so keep the invoice. <a href="/broken-down-french-motorway/">How motorway tows work, and the 2027 prices</a>.</p>
<h2>Cover you may already have</h2>
<p>Look before you buy twice. Some bank accounts, new-car warranties, main dealer services and car insurance policies include help in Europe. Check that it covers France, your vehicle, and bringing the car back, not just a tow.</p>
<h2>Broken down already?</h2>
<ul>
  <li><strong>With cover:</strong> ring your insurer first, as most only pay for help they've arranged. If they refuse to bring the car back, <a href="/insurer-wont-bring-car-home-from-france/">here's what to ask</a>.</li>
  <li><strong>Without cover:</strong> you can still get home. <a href="/no-european-breakdown-cover/">What to do with no cover in France</a>.</li>
  <li><strong>Either way:</strong> we can give you one fixed price to bring it to your door.</li>
</ul>
[[CTA]]''',
      [("Do I need breakdown cover to drive in France?", "No, the law doesn't require it. You do need car insurance. Without breakdown cover you pay for any tow, garage work and the trip home yourself."),
       ("Does UK breakdown cover work in France?", "Not usually. Most UK policies stop at the Channel unless you add European cover. Check your documents or ring and ask."),
       ("Can I buy cover once I've broken down?", "No. Both the AA and RAC say it has to be bought before the breakdown, and the AA says before you leave the UK."),
       ("Will breakdown cover bring my car back to the UK?", "Often, but not always. Many policies won't if the repair costs more than the car is worth, or if it can be repaired in France in time.")],
      kind="guide", blurb="What it pays for, the catch with older cars, and five questions to ask.")
