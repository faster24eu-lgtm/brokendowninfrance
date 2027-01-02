"""Extra questions for town and motorway pages. They open on tap, so pages gain depth without getting longer.

Rule: only add one if it's specific to the place. General questions belong on /faq/.
"""
import guides

MORE = {
"/broken-down-boulogne-le-touquet/": [
  ("How do I get home from Boulogne without the car?", "Trains run from Boulogne-Ville to Calais. From there, some ferries to Dover take foot passengers, but not every sailing does, so book before you set off. You can also take a train to Lille for the Eurostar."),
  ("My car is stuck in soft sand. What should I do?", "Stop trying to drive out, because spinning the wheels digs them deeper. Check when the tide is due, take photos of all four wheels, and tell us how far the car is from firm ground.")],
"/broken-down-lille/": [
  ("Which Lille station do I need for London?", "Lille Europe, for the Eurostar. It's a short walk from Lille Flandres, where most local trains arrive."),
  ("Can I leave the car in a station car park until you come?", "Yes, if you pay for it and it's easy to get out. Take a photo of the level, the bay and the height limit, and keep the ticket, as the car can't leave without paying.")],
"/broken-down-arras/": [
  ("It's Sunday and nothing is open. What now?", "That's normal in the villages round here. Get the car somewhere safe, then head for Arras or Albert, where you'll find hotels. Most garages are shut on Sunday and many on Monday too, so you may not get a diagnosis before Tuesday.")],
"/broken-down-reims/": [
  ("Which Reims station should I go to?", "There are two. Reims station is in the centre. Champagne-Ardenne TGV is in Bezannes, south of the city, and a tram links them. Check the name on your ticket."),
  ("Is it worth having the battery replaced in Reims?", "Usually, if a test shows the battery is the only fault. It's a quick job and far cheaper than bringing the car home. Ask them to test the alternator at the same time.")],
"/broken-down-troyes/": [
  ("I broke down on the A5 after Troyes. Where will I end up?", "Probably at a garage near the next exit, around Bar-sur-Aube or Chaumont. These are small towns, so ask how long a repair would take before you agree to wait.")],
"/broken-down-rouen/": [
  ("Can I avoid Rouen with a weak clutch?", "Yes, by taking the A29 and going round through Le Havre or Amiens, depending on where you're heading. It's further, and there are tolls, but there's far less stop-start traffic. If the clutch is already slipping, stop instead.")],
"/broken-down-caen-bayeux/": [
  ("I've parked at a D-Day site and the gates are closing. What do I do?", "Find a member of staff straight away and tell them the car won't start. Ask if it can stay overnight and what time they open. Take your valuables, and send us the site's name with a photo of where the car is.")],
"/broken-down-cherbourg/": [
  ("Can I go home from Cherbourg as a foot passenger?", "Sometimes. It changes with the season, and not every sailing takes people on foot. Check before you go to the port. If Cherbourg has nothing, look at Ouistreham, near Caen.")],
"/broken-down-saint-malo/": [
  ("How do I check how high the tide will be?", "Look for a tide table, \"horaires des marées\", at the tourist office, a hotel or online. The number to look for is the \"coefficient\". Around 100 or more means a very big tide.")],
"/broken-down-le-mans/": [
  ("Can I leave my car at the campsite after the race?", "Only if the organisers agree. Campsites are cleared soon after the event, and cars left without permission can be towed. Get a name and number for whoever says yes."),
  ("Will a local garage look at my car during race week?", "Don't count on it. They're very busy, and roads near the track close. Ask in the paddock and on club campsites first, because plenty of people there carry tools and spares.")],
"/broken-down-tours/": [
  ("Which Tours station has the fast trains?", "Most direct fast trains to Paris use Saint-Pierre-des-Corps, just outside Tours. A short shuttle train links it with the main station in the centre.")],
"/broken-down-dijon-beaune/": [
  ("My caravan overheated the car on the A6. Can I carry on?", "Let it cool fully, then check the coolant level and look for leaks. If it holds, go slowly and avoid the hottest part of the day. If it gets hot again, stop for good. Head gasket damage costs far more than a tow.")],
"/broken-down-lyon/": [
  ("Which Lyon station has trains towards London?", "Lyon Part-Dieu is the main one for fast trains to Paris and Lille, where you can change for the Eurostar. Perrache is the other big station, so check your ticket.")],
"/broken-down-nice-cannes/": [
  ("I've broken down just over the border in Italy. Can you help?", "Call us and tell us exactly where you are. Italian rules apply there, and the French tow prices don't. Ventimiglia is the first town over the border."),
  ("Is the car safe in an underground garage until you collect it?", "It's usually the best place for it. Tell the building's manager or \"syndic\", leave a phone number on the dashboard, and make sure someone with the gate remote is there on the day.")],
"/a26-breakdown/": [
  ("Where can I stop safely if something feels wrong?", "Rest areas are marked \"aire\". The ones with fuel and food are \"aire de service\", and the smaller ones usually just have toilets and tables. Pick a service area if you can, as there'll be staff, lights and shelter.")],
"/a16-breakdown/": [
  ("What should I say if I can't find a kilometre marker?", "Give the last exit number you passed and the town you were heading towards. \"A16, direction Paris, après la sortie 25\" means you're on the A16 towards Paris, past exit 25.")],
"/a10-breakdown/": [
  ("My motorhome is over 3.5 tonnes. What's different?", "The government's fixed tow price doesn't apply, so you need to ask for the cost before they load it. Have the height, length and weight ready. They're on the plate inside the door or habitation area, and in your handbook.")],
"/a6-a7-breakdown/": [
  ("What does a \"Bison Futé\" black day mean?", "It's the French government's traffic forecast. Green is normal, orange is busy, red is very busy and black is the worst. If your car is already unwell, don't drive south on a red or black Saturday.")],
}


def add():
    left = dict(MORE)
    for g in guides.GUIDES:
        g["faqs"] += left.pop(g["path"], [])
    assert not left, f"no such page: {list(left)}"
