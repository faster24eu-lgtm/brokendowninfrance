"""Town, motorway and single-problem pages.

Modelled on what earns clicks on our other sites: a short answer at the top,
real local detail, and one narrow topic per page. Never clone a town page by
swapping the name: if there is nothing local to say, don't make the page.
"""
from guides import SRC, guide, src

SRC["pound"] = "https://www.service-public.gouv.fr/particuliers/vosdroits/F12918?lang=en"
SRC["misfuel"] = "https://www.rac.co.uk/drive/advice/know-how/wrong-fuel-recovery/"


def short(text):
    return f'<div class="box"><p><strong>In short:</strong> {text}</p></div>\n'


def town(path, name, title, desc, h1, answer, body, faqs, blurb):
    guide(path, name, title, desc, h1, short(answer) + "[[CTA]]\n" + body, faqs=faqs, kind="town", blurb=blurb)


def road(path, name, title, desc, h1, answer, body, faqs, blurb):
    guide(path, name, title, desc, h1, short(answer) + "[[CTA]]\n" + body, faqs=faqs, kind="road", blurb=blurb)


# =============================================================== TOWNS
town("/broken-down-boulogne-le-touquet/", "Boulogne & Le Touquet",
     "Broken Down in Boulogne or Le Touquet? Get Home to the UK",
     "Broken down in Boulogne, Le Touquet or on the Opal Coast? Where to wait, what to do on the windy A16 viaducts, and how to get your car back to the UK.",
     "Broken down in Boulogne or Le Touquet?",
     "you're about 35 km from Calais in Boulogne and about 70 km in Le Touquet. On the A16, use an orange phone or 112. In town, get the car somewhere legal and call us.",
     '''<h2>On the A16 near Boulogne</h2>
<p>The motorway crosses several long, high viaducts here, and they catch the sea wind. If the car is losing power, don't start across one. Stop before it if you can. If you've already stopped on a viaduct, stay behind the barrier only where there's a proper walkway, and say "viaduc" when you ring.</p>
<h2>In Boulogne</h2>
<p>The old walled town on the hill has narrow gateways and cobbled streets, and a recovery truck may not fit through. If the car still rolls, get it down towards the port. Nausicaá, the sea-life centre on the front, is an easy landmark with big car parks nearby.</p>
<h2>In Le Touquet</h2>
<p>At summer weekends the centre fills up and parking is paid. The wide avenues through the pine forest are easier for a truck than the streets by the beach. If your car is on the sand-blown parking along the seafront, check whether the wheels have dug in, and tell us.</p>
<h2>Small roads on the Opal Coast</h2>
<p>The D940 is the pretty way between Boulogne and Calais, past Wimereux, Wissant and the two capes. It's hilly and winding, with few places to stop. Pull into one of the viewpoint car parks rather than onto the verge, which can be soft.</p>
<h2>So close to home</h2>
<p>From here it's tempting to limp to the ferry. If you have a red warning light or the temperature is climbing, don't. Read <a href="/broken-down-calais-dunkirk/">what happens if you break down at Calais</a> instead.</p>''',
     [("Is there a ferry from Boulogne to the UK?", "Not for cars at the moment, as far as we know. Calais and Dunkirk are the nearest car ferry ports, and the tunnel is at Coquelles, next to Calais."),
      ("Can you collect from a campsite near Le Touquet or Berck?", "Yes. Send the campsite's name and your pitch number, and tell us if the ground is sandy.")],
     "Windy A16 viaducts, the walled town and sandy parking.")

town("/broken-down-lille/", "Lille",
     "Broken Down in Lille? Recovery Home to the UK, 24/7",
     "Broken down in Lille or on the A1, A25 or the ring road? How the junctions work, where to leave the car, and the quickest way home while it follows.",
     "Broken down in Lille?",
     "Lille is about 110 km from Calais and has direct Eurostar trains to London. That makes it one of the best places in France to leave the car with us and go home by train.",
     '''<h2>Which road are you on?</h2>
<p>Several motorways meet around Lille, and the signs change quickly. Before you ring, check which one you're on:</p>
<ul>
  <li><strong>A25:</strong> from Dunkirk and Calais. This is the way most UK drivers come in.</li>
  <li><strong>A1:</strong> south to Arras and Paris. Very busy with lorries.</li>
  <li><strong>A22:</strong> north to Belgium, towards Kortrijk and Ghent.</li>
  <li><strong>A27:</strong> east to Tournai and Brussels.</li>
</ul>
<p>None of these stretches has toll booths, but motorway rules still apply. Use an orange phone or 112, and wait for the approved company.</p>
<h2>Over the border in Belgium?</h2>
<p>It's easy to cross without noticing. If the last signs you saw were in Dutch or said "Tournai" or "Mouscron", you may be in Belgium, where French prices and rules don't apply. 112 still works. Tell us the last sign you passed.</p>
<h2>In the city</h2>
<p>Old Lille (Vieux-Lille) has tight, cobbled one-way streets. The area around the two stations, Lille Europe and Lille Flandres, has multi-storey car parks with low roofs. If the car is in one, send a photo of the height limit. During the Braderie, the huge flea market on the first weekend of September, the centre is closed to traffic, so nobody can collect a car there until it's over.</p>
<h2>Christmas market trips</h2>
<p>Cars that sat in traffic with lights, heater and wipers on often won't start afterwards. It's usually the battery, so try a jump start before you think about recovery.</p>
<h2>Getting home without the car</h2>
<p>Eurostar trains to London leave from Lille Europe. Allow time for passport checks. Leave the key with the garage or hotel, and we'll arrange collection from there.</p>''',
     [("Is Lille close enough to drive home with a fault?", "That depends on the fault. It's still over an hour to Calais on busy roads. Don't risk it with an overheating engine, brake trouble or a red warning light."),
      ("Can you collect from a hotel car park in Lille?", "Yes. Give us the hotel's name, the floor and the height limit, and tell reception that someone is coming.")],
     "Which motorway you're on, the Belgian border and trains home.")

town("/broken-down-arras/", "Arras",
     "Broken Down in Arras or Near Vimy? Get Your Car Home",
     "Broken down near Arras, Vimy or the Somme battlefields? How to be found on country lanes and at cemeteries, and how to get your car home to the UK.",
     "Broken down in Arras or on the battlefields?",
     "Arras is about 110 km from Calais, by the junction of the A1 and the A26. On either motorway, use an orange phone or 112. On country roads, a location pin is the quickest way to be found.",
     '''<h2>Visiting the cemeteries and memorials?</h2>
<p>Many war cemeteries are down single-track farm lanes with no house nearby. If the car won't start there:</p>
<ul>
  <li>Send a WhatsApp location pin. Many cemeteries have similar names, and some have several within a mile or two.</li>
  <li>Look for the green sign with the cemetery's name and send a photo of it.</li>
  <li>Don't pull onto a field edge. The clay here gets very soft after rain, and in spring and autumn farmers need the gateways.</li>
  <li>Don't touch any rusty metal you find in the verge. Old shells still turn up, and they can still go off.</li>
</ul>
<h2>At Vimy, Thiepval or Lochnagar</h2>
<p>The bigger sites have proper car parks a truck can reach. Ask at the visitor centre if there's a closing time or a gate that gets locked, so the car isn't shut in overnight.</p>
<h2>On the motorway</h2>
<p>The A26 from Calais meets the A1 from Lille just east of Arras. Look at which road you're on before you ring, as the two run close together there. Both are toll motorways south of Arras.</p>
<h2>In the town</h2>
<p>The two big squares, the Grand'Place and the Place des Héros, are cobbled and lined with cafés. There's underground parking beneath the Grand'Place with a height limit. On market days the squares are closed, so a car left on one can be towed away.</p>
<h2>School trips and club runs</h2>
<p>If you're in a minibus, tell us its length, whether it has a raised roof, and how many people need to get home. Minibuses often weigh close to 3.5 tonnes loaded, which changes the truck we need.</p>''',
     [("Is there a train home from Arras?", "Arras has fast trains to Lille, where you can change for the Eurostar to London."),
      ("We broke down on the Somme near Albert. Is that covered?", "Yes. Albert, Péronne, Bapaume and the villages in between are all in the area where we can collect.")],
     "Cemetery lanes, soft verges, and the A1 and A26 junction.")

town("/broken-down-reims/", "Reims",
     "Broken Down in Reims? How to Get Your Car Back to the UK",
     "Broken down in Reims or the Champagne area? The A26 and A4 explained, what to do if the car dies overnight at your hotel, and how to get it home.",
     "Broken down in Reims?",
     "Reims is about 270 km from Calais, and it's where many UK drivers stop for the night. If the car won't start in the morning, get a garage to check the battery first. If it's worse than that, we can bring it home from the garage or your hotel.",
     '''<h2>The car won't start at the hotel</h2>
<p>A long first day, then a cold night, is when a weak battery gives up. Ask reception if they have a booster pack, as some do. If it starts, don't switch it off until you've driven for a while, and have the battery tested before you go on. If it dies again, the alternator may be at fault, and the car won't make it to the Alps or the south.</p>
<h2>The motorways around Reims</h2>
<p>This is a spot where people give the wrong road name. The A26 from Calais joins the A4 from Paris and shares the same road round the south of the city. Then the A26 heads off towards Troyes, and the A4 goes on to Metz and Strasbourg. If you're on the shared part, say "A4, contournement sud de Reims", and give the kilometre marker.</p>
<p>The old road through the middle of the city, now the A344, is a different one. It has fewer places to stop and short slip roads.</p>
<h2>Out among the vineyards</h2>
<p>The roads between Reims and Épernay climb over a wooded hill, the Montagne de Reims, with sharp bends and steep drops. Phone signal can be patchy among the trees. Vineyard tracks are private and often chalky and slippery, so don't pull onto one. During the harvest, usually in September, they're busy with tractors from dawn.</p>
<h2>Boot full of champagne?</h2>
<p>Tell us, and take it with you if you can. Bottles count towards your personal allowance when you cross the border yourself. Goods left in a car that travels without you have to be declared, which can delay it.</p>''',
     [("Can I get a train home from Reims?", "Yes. Fast trains run to Paris Gare de l'Est, which is a short walk from Gare du Nord and the Eurostar."),
      ("Should I carry on south and fix it later?", "If a garage can't tell you what's wrong, no. Reims is much closer to home than the Alps or the Mediterranean, so bringing the car back from here is a shorter trip.")],
     "The overnight stop on the A26, and a confusing shared motorway.")

town("/broken-down-troyes/", "Troyes",
     "Broken Down in Troyes? Recovery Back to the UK",
     "Broken down in Troyes or on the A5 or A26? Long gaps between services, outlet village car parks, and how to get your car back to the UK from Aube.",
     "Broken down in Troyes?",
     "Troyes is about 390 km from Calais, where the A26 ends and meets the A5. Garages for most makes are in the town, but it's very quiet country all around, so don't pass it with a warning light on.",
     '''<h2>Long, empty motorways</h2>
<p>The A26 between Reims and Troyes crosses open chalk plains. Exits are far apart, and there's almost no shade in summer or shelter in winter. If you've stopped here:</p>
<ul>
  <li>Get behind the barrier, and take water, coats and phones with you.</li>
  <li>Use the orange phone. It gives your exact location, which is hard to describe with no landmarks.</li>
  <li>The Sommesous services, about halfway between Reims and Troyes, are a good place to stop if something feels wrong.</li>
</ul>
<p>After Troyes, the A5 runs on towards Langres and the A31 for Dijon. It's just as empty.</p>
<h2>At the outlet villages</h2>
<p>The factory outlets at Pont-Sainte-Marie and Saint-Julien-les-Villas are a regular stop for UK drivers. Their car parks are open-air and easy for a truck. Note the brand name over the nearest entrance, and ask security what time the gates close, especially on a Sunday when the shops may be shut.</p>
<h2>In the old town</h2>
<p>The medieval centre is shaped like a champagne cork and full of leaning timber houses. Some lanes are too narrow for a car, let alone a recovery truck. If the car rolls, push it out to one of the boulevards that circle the centre.</p>
<h2>The lakes</h2>
<p>The Lac d'Orient and its neighbours, east of Troyes, are popular with campers and boaters. If you've broken down with a boat on a trailer, give us the weight and length of both. If the car is stuck on a slipway, say so straight away, because it may need winching.</p>''',
     [("How do I get home from Troyes without the car?", "Trains run to Paris Gare de l'Est in about an hour and a half. From there it's a short walk to Gare du Nord for the Eurostar."),
      ("Will the garage in Troyes have parts for my UK car?", "Most parts are the same as for French cars. Ask about anything that's different on a right-hand-drive car, as that may have to be ordered.")],
     "Empty motorways, outlet village car parks and the lakes.")

town("/broken-down-rouen/", "Rouen",
     "Broken Down in Rouen? Get Your Car Home to the UK",
     "Broken down in Rouen? Why the route through the city catches UK drivers out, what to do in a tunnel or on a bridge, and how your car gets home.",
     "Broken down in Rouen?",
     "Rouen is about 215 km from Calais. The main route south goes through the city, with tunnels, bridges and steep hills, so if the car is struggling, stop before you reach the centre.",
     '''<h2>The gap in the motorway</h2>
<p>The A28 from Abbeville stops on the north-east side of Rouen, and there's no full bypass to take you round to the A13. So UK drivers heading for Le Mans, Tours or Spain go through the city, often at rush hour. It means a long downhill, a tunnel and a river crossing, all in a few miles. It's hard on clutches, brakes and cooling systems.</p>
<h2>Stopped in a tunnel?</h2>
<ul>
  <li>Hazard lights on, engine off, and leave the key in the car.</li>
  <li>If you see smoke or fire, get out and walk to the nearest emergency exit. Don't go back for anything.</li>
  <li>If there's no smoke, use the emergency phone on the wall. The control room can see you and close the lane.</li>
  <li>Never try to turn round or reverse out.</li>
</ul>
<h2>On one of the bridges</h2>
<p>There are six road bridges, from the Pont Mathilde to the tall Pont Gustave-Flaubert, which lifts to let ships through. Tell the operator the bridge's name or which bank you were heading for: "rive droite" is the cathedral side, and "rive gauche" is the south side.</p>
<h2>In the old town</h2>
<p>The streets round the cathedral and the Gros-Horloge are mostly for walking. Cars end up in underground car parks with low roofs, so send us the height limit. The quays by the river are the best place for a truck to meet you.</p>
<h2>Which way home?</h2>
<p>Dieppe is about 60 km away, with ferries to Newhaven, and Le Havre about 90 km, with ferries to Portsmouth. That gives us more than one way to bring the car back.</p>''',
     [("Is there a train from Rouen to Dieppe?", "Yes, direct trains take about 45 minutes to an hour. Check with the ferry company that your sailing takes foot passengers."),
      ("My clutch went on the hill into Rouen. Is it worth fixing there?", "Get a quote and a date for the part. If it's more than a few days, compare it with the cost of bringing the car home. Our repair guide shows you how.")],
     "The missing bypass, tunnels, bridges and steep hills.")

town("/broken-down-caen-bayeux/", "Caen & Bayeux",
     "Broken Down in Caen or Bayeux? Get Home to the UK",
     "Broken down in Caen, Bayeux or by the D-Day beaches? The ring road, Ouistreham ferry port, soft sand and busy June dates, plus how to get your car home.",
     "Broken down in Caen, Bayeux or near the D-Day beaches?",
     "the ferry port at Ouistreham is only about 15 km from Caen, with sailings to Portsmouth. If you'll miss your boat, ring the ferry company first and us second.",
     '''<h2>On the Caen ring road</h2>
<p>The "périphérique" circles the city and is free, but it's treated like a motorway. On the north-east side it crosses the high Viaduc de Calix. Junctions have names and numbers, so give both if you can. The ring links the A13 from Paris, the A84 to Rennes, the N13 to Bayeux and Cherbourg, and the D515 to Ouistreham.</p>
<h2>At the D-Day beaches</h2>
<ul>
  <li><strong>Don't drive on the sand.</strong> The tide comes in fast on these flat beaches, and salt water can write a car off.</li>
  <li><strong>Arromanches:</strong> the streets at the bottom are narrow. The car park up on the cliff is better for a truck.</li>
  <li><strong>Omaha and the American Cemetery at Colleville:</strong> big car parks, but the gates are locked at closing time.</li>
  <li><strong>Pointe du Hoc:</strong> one long access road and a proper car park.</li>
</ul>
<h2>Early June is different</h2>
<p>Around 6 June, roads near the beaches close for ceremonies, sometimes at short notice. Hotels fill up, and collection can take longer. If you're coming for the anniversary in an old military vehicle, tell us its weight, height and whether it can be towed in neutral.</p>
<h2>Missed the last boat at Ouistreham</h2>
<p>The port car park isn't meant for long stays, so ask the ferry company where a broken-down car can wait. If the car is already in the queue, tell the staff at once. They'd rather move you out of line than have you stop on the ramp.</p>
<h2>In Bayeux</h2>
<p>The centre is small, with a one-way system. Cars parked near the cathedral can normally be pushed out to the ring boulevard, where there's room to load.</p>''',
     [("Can I cross from Ouistreham as a foot passenger?", "The Portsmouth route has carried foot passengers, but check your sailing before you go to the port. You may need to book a cabin on overnight crossings."),
      ("Can you collect from a gîte in the Bessin or Suisse Normande?", "Yes. Send a pin and a photo of the lane, especially if there's a stone gateway or a steep drive.")],
     "The ring road, the beaches and the ferry at Ouistreham.")

town("/broken-down-cherbourg/", "Cherbourg",
     "Broken Down in Cherbourg? Get Your Car to the UK",
     "Broken down in Cherbourg or on the Cotentin peninsula? What to do at the ferry port, on the N13 and on the coast roads, and how your car gets home.",
     "Broken down in Cherbourg or the Cotentin?",
     "Cherbourg has ferries to Poole and Portsmouth, so you're nearer home than it looks on a map. By road, Calais is about 460 km away, so it often makes sense to cross from here.",
     '''<h2>At the ferry port</h2>
<p>Ships to England and Ireland leave from the same port, so check you're in the right queue. If the car dies in the lanes, put your hazards on and find a member of staff. Ask two things: whether they can jump-start it, and whether a car that won't drive can be loaded. Many ferries need a broken-down car to come aboard on a truck or trailer.</p>
<h2>On the N13</h2>
<p>This is the only fast road on or off the peninsula. It's a free dual carriageway through Valognes, Carentan and Bayeux. You won't find toll staff to help, so get well clear of the road and ring 112 if the car is in a dangerous place. Near Carentan, the land on both sides is marsh, so keep off the soft verges.</p>
<h2>The coast roads</h2>
<p>West of the town, the D901 and D45 towards La Hague and Goury twist between stone walls, with sharp climbs. East, the road to Barfleur is flatter but narrow. In both directions, signal can drop, and your phone may even pick up a Channel Islands network. Turn off automatic roaming, or calls and data could cost you more.</p>
<h2>Waiting for a part on the peninsula</h2>
<p>There are fewer main dealers here than in Caen, so parts may come from there. Ask the garage which depot they use and when the next delivery is. If the answer is vague, get a price from us while you wait.</p>''',
     [("Do ferries still run from Cherbourg in winter?", "Brittany Ferries lists year-round sailings, but there are fewer in winter. Check the timetable, as you may have to wait a day or two."),
      ("I was meant to take the ferry to Ireland. Can you still help?", "We bring vehicles to the UK. Call us and explain where the car needs to end up, and we'll tell you straight if we can do it.")],
     "Two ferry routes home, one main road and windy coast lanes.")

town("/broken-down-saint-malo/", "Saint-Malo & Dinan",
     "Broken Down in Saint-Malo? Get Your Car Home to the UK",
     "Broken down in Saint-Malo, Dinard or Dinan? The walled city, the dam road that opens for boats, the ferry to Portsmouth, and getting your car home.",
     "Broken down in Saint-Malo or Dinan?",
     "Saint-Malo has its own car ferry to Portsmouth. Keep the car out of the walled city if you can, as a truck may not get through the gates.",
     '''<h2>Inside the walls</h2>
<p>The old city, Intra-Muros, is a maze of narrow one-way streets, and cars are restricted in season. If you're stuck inside, your hotel may have to open a barrier for you. The big car parks outside the Porte Saint-Vincent are where a truck can load.</p>
<h2>Parked by the beach at Le Sillon?</h2>
<p>Saint-Malo has some of the highest tides in Europe. On the biggest ones, waves crash over the sea wall and throw stones and salt water onto the road. If the tide tables show a very high coefficient, above about 100, move the car back from the front even if it means pushing it.</p>
<h2>The dam road to Dinard</h2>
<p>The direct way across to Dinard is over the Rance tidal power dam. Part of the road lifts to let boats through, so there are regular queues. If you overheat here, switch off and wait it out. The other way round is the N176 bridge further south, near Dinan.</p>
<h2>In Dinan</h2>
<p>The town sits high above its port, and the streets between the two are very steep and cobbled. Brakes and clutches suffer. If you've stopped down by the river, stay there: the quay is easier for a truck than the hill.</p>
<h2>Mont-Saint-Michel</h2>
<p>It's less than an hour away. Cars stay on the mainland in numbered car parks, and a shuttle takes you across. Take a photo of your bay number before you board, and another if the car won't start when you get back.</p>
<h2>Missing the Portsmouth boat</h2>
<p>There's usually one crossing a day at most, often with an overnight leg, so missing it can mean a long wait. Ring to change the booking. If you can't get on for days, we can take the car by another route.</p>''',
     [("Can I go home from Saint-Malo without my car?", "Yes. Ask the ferry company about travelling on foot, or take the train to Paris."),
      ("Can a broken-down car go on the Saint-Malo ferry?", "Not under its own power, and you can't be pushed on. It normally has to travel on a truck. We plan the crossing as part of our price.")],
     "The walled city, huge tides and the ferry to Portsmouth.")

town("/broken-down-le-mans/", "Le Mans",
     "Broken Down in Le Mans? Get Your Car Home From the 24h",
     "Broken down in Le Mans, at the 24 Hours or Classic? Where a truck can reach you, how to handle a sports car, and how to get it back to the UK.",
     "Broken down in Le Mans?",
     "during the 24 Hours or the Classic, the roads round the circuit close, so get the car to a campsite gate or a car park exit if you can. Outside race week, Le Mans is an easy place to collect from, about 410 km from Calais.",
     '''<h2>Broken down in race week</h2>
<p>The 24 Hours is held in June, and tens of thousands of British fans drive down. Part of the track is ordinary public road, including the long Mulsanne straight, which is the D338. Once it shuts, nobody gets through, recovery trucks included.</p>
<ol class="steps">
  <li><strong>Find out your campsite's name and colour.</strong> Houx, Maison Blanche, Beauséjour and the others are miles apart by road when the track is closed.</li>
  <li><strong>Ask the marshals which gate is open</strong>, and until when.</li>
  <li><strong>Don't expect collection on race day.</strong> Monday, or later, is more realistic. Lock the car, take your valuables, and go home with friends.</li>
  <li><strong>Leave a contact.</strong> Put your phone number on the dashboard, and ask the campsite how long a car can stay after the race.</li>
</ol>
<h2>Low, old or expensive?</h2>
<p>Sports cars and classics need more care than a hatchback. Tell us before we send anyone:</p>
<ul>
  <li>the ground clearance, and whether there's a front splitter that could catch on the ramps</li>
  <li>where the towing eye is, as it's often a screw-in one in the toolkit</li>
  <li>whether it has electric parking brake or an automatic or paddle-shift gearbox, and if it will go into neutral</li>
  <li>the car's value, so the insurance while we transport it is right</li>
</ul>
<h2>Cooked it in the queue?</h2>
<p>Hours of crawling in June heat is the worst thing for an older car. Let it cool fully, check the fan runs, and look for a split hose before you decide it's finished.</p>
<h2>The rest of the year</h2>
<p>Le Mans is where the A28 from Rouen and Calais meets the A11 and leads on to Tours. All are toll motorways, so use the orange phone. In the town, trucks can't get into the old quarter, Cité Plantagenêt, but the quay below the Roman walls is fine.</p>''',
     [("Can you bring home a race or track car that isn't road-legal?", "Ask us, and tell us if it's registered, what it's worth and what papers you have. A car with no UK registration needs different customs paperwork."),
      ("How do I get home from Le Mans without my car?", "Fast trains reach Paris in about an hour, arriving at Montparnasse. Cross Paris to Gare du Nord for the Eurostar.")],
     "Race-week road closures, campsites and low sports cars.")

town("/broken-down-tours/", "Tours & the Loire",
     "Broken Down in Tours or the Loire Valley? Get Home to the UK",
     "Broken down in Tours, Saumur or near the Loire châteaux? Where the A10 and A28 meet, riverside roads to avoid stopping on, and getting your car home.",
     "Broken down in Tours or the Loire Valley?",
     "Tours is roughly 500 km from Calais, where the A28 joins the A10 to Bordeaux. It's a good-sized town with plenty of garages, so if the car feels wrong on the way south, this is the place to have it looked at.",
     '''<h2>On the A10 through the town</h2>
<p>The A10 runs right through Tours and over the Loire. This stretch has no toll, so locals use it too, and it's very busy morning and evening. Junctions come close together, and lanes split. If you break down, give the junction number and say if you're north or south of the river.</p>
<h2>On the roads beside the Loire</h2>
<p>The D952 on the north bank and the D751 on the south run along the top of the flood banks. They're lovely to drive, but there's often no verge, just a drop on one side. Keep going slowly to the next village if the car will let you. If it won't, get everyone down off the road on the side away from the traffic.</p>
<h2>At a château</h2>
<ul>
  <li><strong>Chambord:</strong> a huge estate with several car parks. Note the "P" number.</li>
  <li><strong>Chenonceau:</strong> parking is under trees next to the railway, with room for a truck.</li>
  <li><strong>Amboise:</strong> park by the river, not in the streets under the castle walls.</li>
  <li><strong>Villandry and Azay-le-Rideau:</strong> village car parks, which fill up at lunchtime.</li>
</ul>
<h2>Troglodyte houses and wine cellars</h2>
<p>Round Saumur and Vouvray, some gîtes are cut into the cliffs, at the end of steep tracks with low overhanging rock. Send a photo looking back down the track, so we can see what the driver will see.</p>
<h2>Decide here, not further south</h2>
<p>Every hour you drive south from Tours is another hour to bring the car back. If a garage finds something serious, get <a href="/repair-in-france-or-bring-car-home/">both prices</a> before you go on to Bordeaux or Spain.</p>''',
     [("Is there an airport near Tours?", "Tours has a small airport with a few flights. Most people take the fast train to Paris, which takes a little over an hour from Saint-Pierre-des-Corps."),
      ("Can you collect from Saumur, Chinon or Blois?", "Yes, and from the villages and campsites in between.")],
     "The busy A10 crossing, flood-bank roads and château car parks.")

town("/broken-down-dijon-beaune/", "Dijon & Beaune",
     "Broken Down in Dijon or Beaune? Get Your Car Home",
     "Broken down in Beaune, Dijon or on the A6, A31 or A36? How the motorways split, what to do on a winery visit, and how to get the car back to the UK.",
     "Broken down in Dijon or Beaune?",
     "Beaune is about 600 km from Calais, right where the roads from Calais and Paris join for the run south. If the car is playing up on the way to the Alps or the Riviera, stop here and have it checked.",
     '''<h2>Which motorway are you on?</h2>
<p>Four motorways meet near Beaune, and it's easy to lose track:</p>
<table>
<thead><tr><th>Road</th><th>Goes to</th></tr></thead>
<tbody>
<tr><td>A31</td><td>Dijon, Langres and the north. The usual way from Calais</td></tr>
<tr><td>A6 north</td><td>Auxerre and Paris, over the Morvan hills</td></tr>
<tr><td>A6 south</td><td>Mâcon and Lyon</td></tr>
<tr><td>A36</td><td>Besançon, Mulhouse and Germany</td></tr>
</tbody>
</table>
<p>Tell the operator where you were going and the last big sign you passed.</p>
<h2>The climb over the Morvan</h2>
<p>Coming from Paris, the A6 has long climbs around Pouilly-en-Auxois before it drops down to Beaune. That's where tired engines overheat, especially with a caravan or roof box. In winter the same hills can have snow while Beaune is dry.</p>
<h2>On the wine road</h2>
<p>The D974 and the small D122 link the famous villages: Gevrey-Chambertin, Nuits-Saint-Georges, Pommard, Meursault. Village streets are narrow with high stone walls. Park in the square rather than outside a cellar, and never in a vineyard gateway.</p>
<p>If you've been tasting, don't get behind the wheel, even to move the car. The French limit is lower than in England, and steering a car on a tow rope counts as driving.</p>
<h2>In the towns</h2>
<p>Beaune has a one-way boulevard round its walls, with car parks along it, so a truck can get close. In Dijon, trams share some of the streets in the centre. If you've stopped on the tracks, get everyone out and ring 112 before you do anything else.</p>''',
     [("Can I get a train home from Dijon?", "Yes. Fast trains to Paris Gare de Lyon take around an hour and 40 minutes. From there, cross the city to Gare du Nord for the Eurostar."),
      ("Where are the main dealers near Beaune?", "There are some on the edge of Beaune, but far more in Dijon. Look for a \"zone commerciale\" or \"zone d'activités\", usually shortened to ZA.")],
     "Where four motorways meet, hill climbs and the wine road.")

town("/broken-down-lyon/", "Lyon",
     "Broken Down in Lyon? Recovery Home to the UK, 24/7",
     "Broken down in Lyon or in the Fourvière tunnel? Who to call, which bypass you're on, why it's so busy on Saturdays, and how to get the car home.",
     "Broken down in Lyon?",
     "Lyon is about 755 km from Calais, and nearly everyone heading for the south of France passes it. In a tunnel, use the emergency phone on the wall. On a motorway, use an orange phone or 112. Call us once the car is off the road.",
     '''<h2>In the Fourvière tunnel</h2>
<p>The old main road south goes under the hill of Fourvière and along the Rhône. Queues are common, and there's nowhere to pull over inside. If you stop:</p>
<ul>
  <li>Hazards on, engine off, key left in the car.</li>
  <li>Walk to the nearest emergency recess or exit and use the phone there.</li>
  <li>If there's smoke, leave at once by the emergency exits.</li>
</ul>
<p>A truck will take the car out to a safe spot. Ask where before it leaves.</p>
<h2>M6, M7, A46 or A432?</h2>
<p>The road through the city used to be the A6 and A7. Since it was handed over to the city, that part is signed M6 and M7, which confuses older sat navs. The eastern bypass is the A46 and the N346, called the "Rocade Est". The A432 goes past the airport. Use the name on the sign, not the one on your screen.</p>
<h2>Black Saturdays</h2>
<p>France grades its busiest travel days by colour, and black is the worst. Late July and early August Saturdays are often black on the A7 south of Lyon. Ski Saturdays in February do the same to the A43 towards Chambéry. Tow trucks get stuck in the same queues, so expect to wait, and carry water.</p>
<h2>In the city</h2>
<p>Lyon's car parks are mostly underground, and some have tight spiral ramps. The old quarter, Vieux Lyon, and the slopes of Croix-Rousse are steep and narrow. Part-Dieu station has multi-storey parking. In each case, send us the level, bay number and height limit.</p>
<h2>Halfway through your trip?</h2>
<p>From here you could go home by train or plane, or hire a car and carry on with your holiday. We can collect the car from a Lyon garage while you do either.</p>''',
     [("How do I get home from Lyon?", "Lyon airport has flights to several UK cities. Fast trains to Paris take about two hours, and you can change there for the Eurostar."),
      ("My car is in the pound in Lyon. What do I do?", "Ask the city police which pound it's in and what papers you need. Our guide to getting a car out of a French pound explains the fees and documents.")],
     "The Fourvière tunnel, renamed roads and black Saturdays.")

town("/broken-down-nice-cannes/", "Nice & Cannes",
     "Broken Down in Nice or Cannes? Get Your Car Home to the UK",
     "Broken down in Nice, Cannes or Monaco? Tunnels on the A8, steep coast roads, tiny car parks, and how to fly home while your car follows by road.",
     "Broken down in Nice, Cannes or Monaco?",
     "you're over 1,200 km from Calais, but only a couple of hours from home by plane. For most people the best plan is to leave the car at a garage, fly back, and have it follow.",
     '''<h2>On the A8</h2>
<p>The motorway above the Riviera is a run of tunnels and viaducts, with steep climbs between Nice and the Italian border. There's often no proper hard shoulder. If the engine is hot, come off before the next climb instead of hoping for the best. In a tunnel, use the phone on the wall.</p>
<h2>The three coast roads</h2>
<p>Between Nice and Menton there are three roads, one above the other, all called Corniche. Tell us which you're on:</p>
<ul>
  <li><strong>Basse Corniche:</strong> by the sea, through Villefranche and Beaulieu. Slow and busy.</li>
  <li><strong>Moyenne Corniche:</strong> halfway up, past Èze village.</li>
  <li><strong>Grande Corniche:</strong> the highest, with long drops and few places to stop.</li>
</ul>
<h2>In Monaco</h2>
<p>Monaco isn't part of France. It has its own police, and a broken-down car will be moved off the street fast. Most parking is underground. Tell us at the start if the car is there, so we can plan how to get it out.</p>
<h2>Apartment and hotel garages</h2>
<p>Riviera garages are often two or three floors down, with sharp turns. A recovery truck stays on the street, and the car has to be brought up to it. What helps most: a car that goes into neutral, steering that unlocks, and someone on site with the gate remote.</p>
<h2>Theft from broken-down cars</h2>
<p>A loaded car with foreign plates is a target, above all in traffic queues and at rest areas. Keep the doors locked. If a stranger points at your tyre and tells you to stop, drive on to somewhere busy and check it there. Never leave bags on show while you wait.</p>''',
     [("How long will it take to get my car home from Nice?", "More than a day's driving, so allow several days from collection. We'll give you the timing when you book instead of a promise we can't keep."),
      ("Can I drive a car with a weak battery back from Nice?", "Have it tested first. If the alternator is charging and a new battery fixes it, that's far cheaper than bringing the car home.")],
     "A8 tunnels, three coast roads and deep underground garages.")

# =============================================================== ROADS
road("/a26-breakdown/", "A26 (Calais to Troyes)",
     "Broken Down on the A26 in France? Calais to Troyes Guide",
     "Broken down on the A26 between Calais, Reims and Troyes? Who tows you, what it costs, where to stop safely on each section, and how to get home.",
     "Broken down on the A26?",
     "use the orange phone beside the road, or dial 112. Only the motorway's approved company can tow you, and in 2027 it costs [[D_LIGHT]] or [[D_HEAVY]] on a weekday, depending on weight. Call us once you're off the motorway.",
     '''<h2>Telling them where you are</h2>
<p>Say "A26", then your direction. Heading away from the Channel, it's "direction Reims" or "direction Troyes". Heading home, it's "direction Calais". Then read out the kilometre number from the small sign on the verge or central barrier.</p>
<h2>Section by section</h2>
<table>
<thead><tr><th>Section</th><th>What to know</th></tr></thead>
<tbody>
<tr><td>Calais to Saint-Omer</td><td>Leaves the A16 near Calais. The toll starts on the way south, not at the port</td></tr>
<tr><td>Saint-Omer to Arras</td><td>Rolling countryside past Béthune and Lens. You can see Vimy Ridge from the road</td></tr>
<tr><td>Arras to Saint-Quentin</td><td>Meets the A1 near Arras, and crosses the A29 near Saint-Quentin</td></tr>
<tr><td>Saint-Quentin to Reims</td><td>Open farmland past Laon. Fog and side winds in winter</td></tr>
<tr><td>Around Reims</td><td>Shares the road with the A4 round the south of the city, so give both numbers</td></tr>
<tr><td>Reims to Troyes</td><td>The emptiest part. Exits and services are far apart</td></tr>
</tbody>
</table>
<h2>Why UK cars break down here</h2>
<p>This is the first long, fast run of the holiday. After months of short trips, the car is suddenly fully loaded and doing 130 km/h for hours. Old tyres, weak batteries and low coolant show up within the first 200 km. If anything feels wrong, stop at the next services and check the tyres, temperature and oil. Dropping to 110 km/h helps too.</p>
<h2>Turn back or carry on?</h2>
<p>If you've only got as far as Saint-Omer or Arras, home is closer than your holiday. Bringing the car back from here is a much shorter job than from the Alps, so take the warning seriously.</p>
<h2>Where the car will be taken</h2>
<p>Usually to a garage near the closest exit, in a town such as Saint-Omer, Béthune, Saint-Quentin, Laon or Châlons. Ask for its card. See also <a href="/broken-down-arras/">Arras</a>, <a href="/broken-down-reims/">Reims</a> and <a href="/broken-down-troyes/">Troyes</a>.</p>''',
     [("Is the A26 a toll road?", "Yes, for most of its length. Keep your ticket if you took one, as the tow driver or toll staff may ask for it."),
      ("Can my own breakdown company tow me off the A26?", "No. Only the approved company can. Your insurer may refund the cost afterwards, so keep the invoice.")],
     "The main road south from Calais, section by section.")

road("/a16-breakdown/", "A16 (Dunkirk to Paris)",
     "Broken Down on the A16 in France? Calais to Paris Guide",
     "Broken down on the A16 near Dunkirk, Calais, Boulogne or Amiens? Which parts are free, who can tow you, and how to get your car home to the UK.",
     "Broken down on the A16?",
     "dial 112 or use an orange phone. The coast section is free to drive on, but it's still a motorway, so only an approved company can tow you. Call us once the car is at a garage.",
     '''<h2>Free part, toll part</h2>
<p>From the Belgian border past Dunkirk and Calais to Boulogne, you don't pay a toll. People often think that means they can call any tow truck. They can't. The same rules and government prices apply as on the toll section.</p>
<h2>Near the ports and the tunnel</h2>
<p>Exits for the tunnel and the ferry come close together around Calais, and lorries queue on the hard shoulder when there are delays. If you break down here, lock the doors as soon as you're all out, and take your bags with you. Don't accept help from people on foot who aren't in uniform. <a href="/broken-down-calais-dunkirk/">More on breaking down at Calais and Dunkirk</a>.</p>
<h2>Boulogne to Abbeville</h2>
<p>High viaducts and strong side winds. Roof boxes, caravans and high vans feel it most. If a strap or roof bar has come loose, slow down and come off at the next exit. Don't try to fix it beside the road.</p>
<p>The Baie de Somme services, near Abbeville, have a viewing tower, food and plenty of space. It's a good place to stop if the car is running badly.</p>
<h2>Abbeville: where the roads split</h2>
<p>The A28 turns off here for Rouen, Le Mans and the west. The A16 goes on to Amiens, Beauvais and the north of Paris. If you break down near the split, say where you were heading, as it tells the operator which side you're on.</p>
<h2>Amiens to Paris</h2>
<p>South of Beauvais, commuter traffic builds up. The last part runs into the Paris suburbs near L'Isle-Adam. If you can, get off before there: the closer you are to Paris, the harder it is to stop safely. <a href="/broken-down-paris/">Broken down in Paris</a>.</p>
<h2>Heading home with a fault</h2>
<p>People push on up the A16 to catch a boat. If you think you won't make it, stop at a services and call us with your booking time. Ferry companies are easier to deal with before you've missed the sailing than after.</p>''',
     [("Is the A16 free?", "Only the northern part, from the Belgian border to around Boulogne. South of there it's a toll motorway."),
      ("Is the A16 or the A26 better if my car isn't running well?", "Neither, until it's been checked. The A16 passes more towns and has shorter gaps between exits on the coast, which makes it easier to get off.")],
     "Free along the coast, windy viaducts and the split at Abbeville.")

road("/a10-breakdown/", "A10 (Paris to Bordeaux)",
     "Broken Down on the A10 in France? Paris to Bordeaux Guide",
     "Broken down on the A10 near Orléans, Tours, Poitiers, Niort or Bordeaux? How to be found, when to turn back, and how to get your car to the UK.",
     "Broken down on the A10?",
     "use an orange phone or 112, and the approved company will come to you. The A10 is about 550 km long, so the kilometre number matters more than the nearest town.",
     '''<h2>How far are you from Calais?</h2>
<table>
<thead><tr><th>Near</th><th>Rough distance to Calais</th><th>Good to know</th></tr></thead>
<tbody>
<tr><td>Orléans</td><td>420 km</td><td>The A71 leaves here for Bourges and Clermont-Ferrand</td></tr>
<tr><td>Tours</td><td>500 km</td><td>Joins the A28 from Rouen. No toll through the town</td></tr>
<tr><td>Poitiers</td><td>620 km</td><td>Next to the Futuroscope theme park</td></tr>
<tr><td>Niort</td><td>690 km</td><td>The A83 leaves here for Nantes</td></tr>
<tr><td>Saintes</td><td>760 km</td><td>Turn-off for Royan and the coast</td></tr>
<tr><td>Bordeaux</td><td>870 km</td><td>Meets the ring road, the "Rocade"</td></tr>
</tbody>
</table>
<h2>If you can choose where to stop</h2>
<p>Pick a big town. Tours, Poitiers, Niort and Bordeaux have main dealers, hotels and fast trains to Paris. The stretches in between have small towns where a garage may not see your make often. If the car is still moving, but not well, it's worth reaching the next big one at a gentle speed. If there's a red light on, stop now.</p>
<h2>Motorhomes and caravans</h2>
<p>This is the main way to Spain and Portugal for the winter. If you're over 3.5 tonnes, the government's fixed tow prices don't apply, so ask for the price before they load. Say "camping-car" for a motorhome and "caravane" for a caravan, or they may send a truck that's too small. <a href="/motorhome-caravan-recovery-france/">What to tell us about a motorhome</a>.</p>
<h2>Around Bordeaux</h2>
<p>The Rocade circles the city and is jammed at rush hour. Coming from Paris and going round the west side, you cross the Pont d'Aquitaine, a high suspension bridge over the Garonne. Don't start across with a car that's cutting out. Exits on the Rocade are numbered, so give the number and say "intérieure" or "extérieure".</p>
<h2>Going home from here</h2>
<p>Fast trains link Bordeaux, Poitiers and Tours with Paris. <a href="/broken-down-bordeaux-dordogne/">More about Bordeaux and the Dordogne</a>, or <a href="/broken-down-tours/">about Tours and the Loire</a>.</p>''',
     [("Is the A10 the same as the route from Calais to Bordeaux?", "Only from Tours. Most UK drivers take the A16 and A28 through Rouen and Le Mans, then join the A10 at Tours and so avoid Paris."),
      ("I broke down on the A63 after Bordeaux. Is that different?", "It's a separate motorway to Spain, but the rules are the same: orange phone or 112, then the approved company.")],
     "Distances, the best towns to stop in, and motorhomes heading south.")

road("/a6-a7-breakdown/", "A6 & A7 (Autoroute du Soleil)",
     "Broken Down on the A6 or A7 in France? What to Do",
     "Broken down on the A6 or A7, the Autoroute du Soleil? Heat, strong winds and summer queues from Beaune to Marseille, and how to get your car home.",
     "Broken down on the A6 or A7?",
     "get behind the barrier, then use an orange phone or 112. On summer Saturdays this is one of the busiest roads in Europe, so take water and shade with you, and expect a wait.",
     '''<h2>The road in four parts</h2>
<ul>
  <li><strong>Paris to Beaune (A6):</strong> busy until you're past Fontainebleau, then long hills over the Morvan.</li>
  <li><strong>Beaune to Lyon (A6):</strong> flat and fast down the Saône valley. Traffic from Calais joins here off the A31.</li>
  <li><strong>Through Lyon (M6 and M7):</strong> the old motorway, now run by the city. <a href="/broken-down-lyon/">Broken down in Lyon</a>.</li>
  <li><strong>Lyon to Marseille (A7):</strong> down the Rhône valley past Valence, Montélimar and Orange. The A9 leaves at Orange for Montpellier and Spain.</li>
</ul>
<h2>The mistral</h2>
<p>South of Valence, a cold, dry wind often blows down the valley, and it can last for days. It rocks caravans and high vans, and it can rip a car door out of your hand or bend it back on its hinges. Park facing the wind, hold the door when you open it, and don't try to put up a warning triangle or a roof cover.</p>
<h2>Overheating in the queue</h2>
<p>When the traffic stops, no air goes through the radiator and the fan has to do all the work. Watch the temperature gauge, not just the warning light, which comes on late. Air con off and heater on can get you to the next exit. Once it reaches red, stop. <a href="/broken-down-south-of-france/">More on overheating in the south</a>.</p>
<h2>Services worth aiming for</h2>
<p>Beaune-Tailly on the A6 and Montélimar on the A7 are two of the biggest, with fuel, food and shade. Breaking down in the services is far safer than on the hard shoulder, but you'll still need the approved company to tow you from there.</p>
<h2>Beware of "helpers"</h2>
<p>The busy southern services attract thieves. One person asks for directions while another opens the far door. If someone offers to fix your car or points out a flat tyre, keep hold of your keys and bag, and ask the staff for help instead.</p>
<h2>Saturday or Sunday?</h2>
<p>At weekends the government tow price goes up by half: [[RATE_NIGHT]]. You can't avoid that once you've stopped on the motorway. But if you're at a hotel with a car that's getting worse, a garage visit on Friday is cheaper than a tow on Saturday.</p>''',
     [("What does \"bouchon\" mean on the signs?", "A traffic jam. \"Accident\" means the same as in English, and \"ralentissement\" means slow traffic."),
      ("Can you collect from Valence, Montélimar or Orange?", "Yes. Once the car is at a garage there, send us its name and address and we'll take it from there.")],
     "Summer queues, the mistral and overheating on the way south.")

# =============================================================== ONE-PROBLEM GUIDES
guide("/car-impounded-in-france/", "Car impounded",
      "UK Car Impounded in France? How to Get It Back",
      "UK car towed away or impounded in France? How to find it, which papers to take, what the pound can charge in 2027, and what to do if it won't drive.",
      "Has your UK car been impounded in France?",
      short("if your car has vanished, it may be in the pound (\"fourrière\"), not stolen. Ring the local police, take your passport, licence, V5C and insurance certificate, and go quickly. You pay for every day it's there.")
      + f'''<h2>Find the car first</h2>
<ol class="steps">
  <li><strong>Check where you parked.</strong> Look for a "stationnement interdit" sign with a tow-truck picture, a market-day notice, or a delivery bay.</li>
  <li><strong>Ring or visit the local police.</strong> In towns that's the "police municipale" or the "commissariat". In the country, it's the "gendarmerie". Ask: <span lang="fr"><strong>"Ma voiture est-elle à la fourrière ?"</strong></span></li>
  <li><strong>Try the online search.</strong> France has {src("pound", "an official service to look up a car by its number plate")}, and Paris has its own. Not every pound is on it, and it may not find a UK plate, so the police are the safer bet.</li>
  <li><strong>Not there? Report it stolen</strong>, and ask for a copy of the report for your insurer.</li>
</ol>
<h2>What the pound can charge</h2>
<table>
<thead><tr><th>Maximum for a car</th><th>Most of France</th><th>Lyon, Marseille, Toulouse</th><th>Paris</th></tr></thead>
<tbody>
<tr><td>Towing it away</td><td>€135</td><td>€135</td><td>€150</td></tr>
<tr><td>Each day it's kept</td><td>€7.15</td><td>€10</td><td>€29</td></tr>
<tr><td>Wheel clamp</td><td>€7.60</td><td>€7.60</td><td>€7.60</td></tr>
</tbody>
</table>
<p class="small">Source: {src("pound", "Service-Public, the French government's information site")}, read in January 2027. These limits can change during the year. The parking fine is extra.</p>
<h2>What to take with you</h2>
<ul>
  <li>Driving licence and passport</li>
  <li>Your car insurance certificate</li>
  <li>V5C logbook. If it's in the car, say so</li>
  <li>A bank card, and some cash in case the card machine refuses a UK card</li>
  <li>A signed letter from the owner, with a copy of their passport, if the car isn't in your name</li>
</ul>
<p>You usually need a release form, a "mainlevée", from the police before the pound will hand the car over. So go to the police first, not the pound.</p>
<h2>Don't leave it too long</h2>
<p>A car left in the pound is treated as abandoned after 15 days, or 10 if it's judged to be worth little. Then it can be sold or scrapped. That time normally runs from a letter sent to the owner, but post to a UK address can be slow, so don't wait for it.</p>
<h2>Caught it being loaded?</h2>
<p>If the truck hasn't started to lift your car, you may be able to drive it away. Once two wheels are off the ground, or the truck has started to move the car, you have to pay the towing cost, or agree in writing to pay it, to get it back on the spot.</p>
<h2>The car doesn't run, or you've gone home</h2>
<p>A car that can't be driven can leave on a recovery truck. You still have to get the release and pay the fees. Ask the police whether someone else may collect it for you and exactly which papers they want, as offices differ. Once it's released, we can bring it to the UK.</p>
[[CTA]]
<h2>Check it before you drive off</h2>
<p>The police fill in a form describing the car's condition before it's moved. Compare the car with that form, and report any new damage before you leave the pound.</p>''',
      [("Can a French pound keep my car if I don't pay the parking fine?", "The pound's own charges have to be paid to get the car back. Ask the police about the fine. Drivers who live abroad can be asked to pay on the spot."),
       ("Will I get points on my UK licence?", "French points aren't added to UK licences. You still have to pay the fine."),
       ("Does breakdown insurance pay for the pound?", "Almost never. It counts as a parking offence, not a breakdown.")],
      blurb="How to find it, what the pound can charge, and the papers you need.")

guide("/wrong-fuel-in-france/", "Wrong fuel",
      "Wrong Fuel in France? Pump Names and What to Do Next",
      "Put the wrong fuel in your car in France? Don't start it. What gazole, SP95, E10 and E85 mean, what to say at the station, and how to get it drained.",
      "Put the wrong fuel in your car in France?",
      short(f"don't start the engine, and don't even switch on the ignition. Leave the car in neutral, push it clear of the pump, and ask for the tank to be drained. {src('misfuel', 'Keeping the engine off limits the damage')}.")
      + '''<h2>French pump names</h2>
<table>
<thead><tr><th>On the pump</th><th>What it is</th><th>UK car</th></tr></thead>
<tbody>
<tr><td>Gazole, Gasoil, B7</td><td>Diesel</td><td>Diesel cars</td></tr>
<tr><td>B10</td><td>Diesel with more biofuel</td><td>Only if your car is approved for it</td></tr>
<tr><td>SP95-E10</td><td>Unleaded with up to 10% ethanol</td><td>Most petrol cars since 2011</td></tr>
<tr><td>SP95 or SP98, E5</td><td>Unleaded with up to 5% ethanol</td><td>Any petrol car, and the safe choice for older ones</td></tr>
<tr><td>E85, Superéthanol</td><td>Up to 85% ethanol</td><td>No, unless the car is made or converted for it</td></tr>
<tr><td>GPL</td><td>LPG gas</td><td>LPG cars only, and you may need an adaptor</td></tr>
</tbody>
</table>
<p>The traps are "gazole", which sounds like "gasoline" but is diesel, and E85, which is often the cheapest pump on the forecourt. Don't go by the colour of the nozzle. Look for the letter in the shape: a <strong>circle with an E</strong> is petrol, and a <strong>square with a B</strong> is diesel. The same shapes are inside the fuel cap of most newer cars.</p>
<h2>If you haven't started it</h2>
<ol class="steps">
  <li>Leave the key out. On some cars, just opening the door or switching on the ignition runs the fuel pump.</li>
  <li>Tell the cashier. Say: <span lang="fr"><strong>"Je me suis trompé de carburant. Je n'ai pas démarré."</strong></span> ("I've used the wrong fuel. I haven't started it.")</li>
  <li>Put it in neutral and have it pushed to a parking space.</li>
  <li>Ask for a "vidange du réservoir", which means draining the tank. At big supermarkets, the staff may know a local garage that does it.</li>
  <li>Keep the receipt. It shows what went in, and how much.</li>
</ol>
<h2>If you've driven off</h2>
<p>Petrol in a diesel makes it rattle, lose power and smoke, then stop. Diesel in a petrol car usually makes it misfire and smoke. Pull over as soon as it's safe and turn it off. Every extra mile makes it worse, as the fuel also lubricates a diesel's pump.</p>
<p>On a motorway, the usual rules apply: <a href="/broken-down-french-motorway/">orange phone or 112</a>. Tell them it's the wrong fuel, so they don't try to jump-start it.</p>
<h2>AdBlue in the diesel tank</h2>
<p>This one is serious, even if it's only a little. AdBlue forms crystals that can wreck the pump and injectors. Don't start the car at all, and tell the garage it's AdBlue.</p>
<h2>Drain it there, or bring it home?</h2>
<p>If the engine hasn't run, have it drained in France. It's usually a quick job, and much cheaper than transport. If you drove on and the garage wants to replace the pump and injectors, ask for a written quote and <a href="/repair-in-france-or-bring-car-home/">compare it with bringing the car home</a>.</p>
[[CTA]]''',
      [("Does breakdown cover pay for wrong fuel in France?", "Some policies do, but many leave it out or sell it as an extra. Look for \"misfuelling\" in yours before you agree to a big bill."),
       ("I put E10 in an older car. Is that a problem?", "One tank rarely does harm. Fill up with SP98 next time. If your car was built before 2011, check the UK government's E10 checker."),
       ("Can I just fill up the rest with the right fuel?", "Not in a modern diesel. Even a small amount of petrol can damage it. Have it drained.")],
      blurb="Pump names, what to say at the station and when to have it drained.")

guide("/lost-car-keys-in-france/", "Lost car keys",
      "Lost Your Car Keys in France? How to Get a UK Car Home",
      "Lost the keys to your UK car in France? Cheaper things to try first, why a new key can take days, and how a locked car can be brought home without one.",
      "Lost your car keys in France?",
      short("the fastest fix is usually your spare key from home, brought by a friend or sent by tracked courier. If there's no spare, get a price from a French auto locksmith before you call a dealer. A car can be moved without a key, but it takes longer.")
      + '''<h2>Before you pay anyone</h2>
<ul>
  <li><strong>Go back over your day.</strong> Ring the beach bar, the restaurant and the supermarket. Ask for "les objets trouvés", lost property. Town halls and town police often keep what's handed in.</li>
  <li><strong>Check the car itself.</strong> Try every door and the boot, and look through the windows.</li>
  <li><strong>Find the spare.</strong> Who has a house key at home? A friend flying out with it may cost less than a new one.</li>
  <li><strong>Read your insurance.</strong> Car, home and breakdown policies sometimes include key cover.</li>
</ul>
<h2>Sending a spare from the UK</h2>
<p>Use a tracked courier, not ordinary post. Parcels from the UK go through French customs, so the sender should write a clear description, such as "used car key, personal property, returned to owner", with a low honest value. Have it sent to a staffed place, like a campsite office or hotel reception, and tell them to expect it. Take the battery out of the key if the courier asks.</p>
<h2>Getting a new key made in France</h2>
<table>
<thead><tr><th>Who</th><th>Good for</th><th>Watch out for</th></tr></thead>
<tbody>
<tr><td>Auto locksmith ("serrurier automobile")</td><td>Many common cars. Some come to you</td><td>Ask if they can program the chip as well as cut the key</td></tr>
<tr><td>Main dealer</td><td>Newer cars with smart keys</td><td>The key may be ordered from the factory, and the car may have to go to them</td></tr>
<tr><td>Key cutting shop</td><td>Older cars with a plain metal key</td><td>Can't do chipped keys</td></tr>
</tbody>
</table>
<p>They'll ask for proof that the car is yours: your passport and the V5C. If the V5C is locked in the car, a photo or your insurance certificate may do. Give them the 17-character chassis number (VIN), which you can read through the bottom of the windscreen on most cars.</p>
<h2>Keys locked inside?</h2>
<p>Don't break a window, unless a child or animal is inside. A locksmith can normally open the door in minutes. If someone is trapped in the heat, ring 112 and break the small side window furthest from them.</p>
<h2>Moving a car with no key</h2>
<p>Without a key, the steering is probably locked, the parking brake may be on, and an automatic will be stuck in Park. A truck can still take it, using skates under the wheels or a crane. Tell us:</p>
<ul>
  <li>which way the front wheels are pointing</li>
  <li>manual or automatic, and which wheels drive it</li>
  <li>whether the parking brake is a lever or a button</li>
  <li>how much space there is around the car, and any height limit</li>
</ul>
<p>Once it's home, your local dealer or locksmith can sort out the key, often for less and with no language problem.</p>
[[CTA]]
<h2>Were they stolen?</h2>
<p>Report it to the police and get a copy of the report. Then move the car or have it moved, because whoever has the key may come looking for it. Ask the locksmith to delete the lost key from the car's memory.</p>''',
      [("How long does a replacement car key take in France?", "It can be the same day with a locksmith who has your type of key, or a week or more if a dealer has to order it. Ask for a date before you pay."),
       ("Can you collect my car if I've flown home with the key?", "Yes, but it's easier if you courier the key back to the garage or hotel first. Call us and we'll tell you what will work best for your car.")],
      blurb="Cheaper things to try first, and moving a car with no key.")

guide("/electric-car-broken-down-france/", "Electric car",
      "Electric Car Broken Down in France? What UK Drivers Can Do",
      "Electric car broken down or out of charge in France? Why it mustn't be towed on its wheels, what to tell the tow driver, and how to get it to the UK.",
      "Electric car broken down in France?",
      short("don't let anyone tow it with its wheels on the road. Most electric cars must travel on a flatbed. If it's completely dead, check the small 12-volt battery before you assume the worst.")
      + '''[[CTA]]
<h2>Out of charge, or broken?</h2>
<table>
<thead><tr><th>What you see</th><th>Likely cause</th><th>What to do</th></tr></thead>
<tbody>
<tr><td>Screen works, range is zero</td><td>Main battery is empty</td><td>A tow to the nearest rapid charger</td></tr>
<tr><td>No lights, doors won't open, screen black</td><td>The 12-volt battery is flat</td><td>A 12-volt jump start or replacement. Look in the handbook for where to connect it</td></tr>
<tr><td>"Turtle" light or reduced power</td><td>Low charge, or the battery is too hot or cold</td><td>Get off the main road, and let it rest or charge</td></tr>
<tr><td>Warning light about the high-voltage system</td><td>A real fault</td><td>Stop, get out, and have it taken to a dealer for your make</td></tr>
<tr><td>Won't charge, or the cable is stuck</td><td>The charger, the cable or the lock</td><td>Try another charger first. The handbook shows the manual release</td></tr>
</tbody>
</table>
<h2>What to tell the tow driver</h2>
<div class="fr" lang="fr"><p><strong>Bonjour. C'est une voiture électrique. Il faut un plateau, les quatre roues ne doivent pas toucher la route. Merci de ne pas la remorquer.</strong></p></div>
<p class="small">In English: "Hello. It's an electric car. It needs a flatbed, and none of the four wheels may touch the road. Please don't tow it."</p>
<p>The reason is simple: on most electric cars, the wheels are always connected to the motor. Turning them on the road with the system off can cause damage. Many have a "transport" or "tow" mode for winching the car slowly onto a truck. It's in the menus, so switch it on before the 12-volt battery dies.</p>
<h2>Running out on the motorway</h2>
<p>An empty battery counts as a breakdown, so the approved company has to come. Ask to be taken to a rapid charger near the exit if that's all you need: <span lang="fr"><strong>"Pouvez-vous m'emmener à une borne de recharge rapide ?"</strong></span> The government's tow price is based on weight, and electric cars are heavy. Nearly all of them are over 1.8 tonnes fully loaded, which means the higher rate of [[D_HEAVY]] on a weekday.</p>
<h2>Charging a UK car in France</h2>
<p>Most UK electric cars use the same plugs as French ones: Type 2 for slower charging and CCS for rapid. Older Nissan Leafs and a few others use CHAdeMO, which is getting harder to find. Carry a bank card that works contactless, plus one app or card that covers several networks. If a charger refuses your UK card, try the one next to it before you ring the helpline.</p>
<h2>After a crash, or if it's been under water</h2>
<p>A damaged battery can catch fire hours or even days later. Keep away from it if you hear hissing or popping, or smell something sweet or burnt. Call 112 and say it's electric. A car like this needs a check by someone trained in high-voltage systems before it goes near a ferry or the tunnel, and they may refuse to carry it.</p>
<h2>What we need to know</h2>
<ul>
  <li>Make, model and weight</li>
  <li>How much charge is left, and whether the 12-volt battery works</li>
  <li>Whether it goes into neutral or transport mode</li>
  <li>Any damage underneath, even just a scrape</li>
</ul>
<h2>What about hybrids?</h2>
<p>Treat a plug-in hybrid like an electric car and ask for a flatbed. Some ordinary hybrids can be towed with the front wheels lifted, but check the handbook first.</p>''',
      [("Can I jump-start another car from my electric car?", "Most makers say no. The 12-volt battery is small and not built for it. Being jump-started is usually fine, if you follow the handbook."),
       ("Will French garages repair a UK electric car?", "High-voltage work needs trained staff, so go to a dealer for your make. Any garage can change tyres, brakes or a 12-volt battery.")],
      blurb="Why it needs a flatbed, flat 12-volt batteries and crash damage.")
