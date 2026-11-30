#!/usr/bin/env python3
"""Build the 8 Q-batch bridge pages (15-22/12 peak, second pin of the day)
for The Gift Nook. Follows the wusthof-knife-set.html pattern exactly,
same template as build-r-batch.py. Run from the repo root."""
import shutil, os
from PIL import Image

BASE = "https://the-gift-nook.vercel.app"
PIN_DIR = "/home/hatch/workspace/pinterest-pins/kakaruan789-gift-peak"

# Pin copy (verified by char count before writing this script):
# titles < 100 chars, keyword in first 40; descriptions 220-232 chars,
# disclosure as sentence 2, no em-dashes, no prices, no star claims.
PIN_COPY = {
 "vitamix-5200": ("Vitamix 5200 Blender: The Gift That Blends Everything",
  "A 64 ounce blender that turns frozen fruit, hot soup and nut butter into one smooth pour. I earn a commission if you buy through this link. Ten speeds and a tamper push every bit down to the blades, so nothing stops half blended."),
 "smeg-stand-mixer": ("Smeg Stand Mixer in Pastel Blue: Bake in Style",
  "A pastel blue mixer that makes the counter look like a bakery and the baking feel easy. I earn a commission if you buy through this link. Ten speeds, a 5 quart steel bowl and five tools cover bread, cakes and whipped cream."),
 "zwilling-chef-knife": ("Zwilling Professional S Chef Knife: German Steel, One Knife",
  "One German chef knife that slices, dices and minces for years without going dull. I earn a commission if you buy through this link. The 8 inch ice hardened blade holds its edge, and the three rivet handle fits the hand all day."),
 "hexclad-frying-pan": ("HexClad 12-Inch Hybrid Pan: Sear, Slide, Serve",
  "A 12 inch pan that sears like steel and rinses clean like nonstick. I earn a commission if you buy through this link. The hexagon surface browns chicken and fish without sticking, and the glass lid lets you watch dinner finish."),
 "anova-precision-cooker-pro": ("Anova Precision Cooker Pro: Sous Vide Steak at Home",
  "A sous vide stick that holds water to the exact degree for steakhouse steak at home. I earn a commission if you buy through this link. Clip it to any pot, set the temperature, and the steak comes out edge to edge pink every time."),
 "madein-cookware-set": ("Made In 10-Piece Stainless Cookware Set: Built for Decades",
  "Ten pieces of 5 ply steel that replace every thin pan in the cupboard. I earn a commission if you buy through this link. Two fry pans, two saucepans, a saucier and a stock pot, all oven safe and built to last for decades."),
 "baratza-encore-grinder": ("Baratza Encore Coffee Grinder: Better Coffee at Home",
  "A burr grinder with 40 settings that turns whole beans into the exact grind for any brewer. I earn a commission if you buy through this link. The conical burrs grind evenly, so French press, pour over and drip all taste right."),
 "instant-pot-duo": ("Instant Pot Duo 6-Quart: Seven Cookers in One Pot",
  "Seven cookers in one pot: pressure, slow, rice, steam, saute, yogurt and warm. I earn a commission if you buy through this link. Dinner lands in minutes instead of hours, and one pot means just one thing to wash at the end."),
}
for slug, (t, d) in PIN_COPY.items():
    assert len(t) < 100, (slug, len(t))
    assert 220 <= len(d) <= 232, (slug, len(d))
    assert d.split(". ")[1] == "I earn a commission if you buy through this link", slug
    assert "\u2014" not in t and "\u2014" not in d, slug
print("pin copy: all 8 titles/descriptions pass char-count rules")

PAGES = [
 dict(slug="vitamix-5200", asin="B008H4SLV6",
  title="Vitamix 5200 Blender: The Gift That Blends Everything",
  meta="Vitamix 5200 blender in black: a 64-ounce container, variable speed dial 1 to 10, and aircraft-grade stainless steel blades that blend smoothies, soup and nut butter.",
  hero_alt="Black Vitamix 5200 blender on a wooden counter in a warm Christmas kitchen with fairy lights and pine garland",
  meta_line="64-ounce container &middot; 10 speeds &middot; Aircraft-grade blades",
  intro="A blender that stops half way is worse than no blender. This one powers through frozen fruit, hot soup and sticky nut butter in one jar, and the tamper pushes everything down to the blades so nothing gets left behind.",
  what=[
   ("The container:", "64 ounces of clear BPA-free Tritan, tall enough for family batches of soup or smoothies."),
   ("The controls:", "a variable speed dial from 1 to 10, plus High/Variable and On/Off toggles, simple and direct."),
   ("The blades:", "aircraft-grade stainless steel, hard enough to pulverize ice and frozen fruit."),
   ("Use:", "smoothies in the morning, hot soup at lunch, nut butter and frozen desserts after dinner."),
  ],
  para="The 5200 is the blender that stays on the counter for years. It does the job of three machines, and the jar cleans itself with a drop of soap and warm water.",
  who=[
   ("The smoothie every morning cook.", "She will use it before the kettle boils."),
   ("The soup from scratch cook.", "Hot soup blends right in the jar, no extra pot to wash."),
   ("The cook who wants one machine.", "It replaces a food processor, a juicer and a cheap blender."),
  ],
  note="tuck a bag of frozen berries and a recipe card for green smoothies beside the box. She opens it and breakfast is already sorted.",
  prod_alt="Black Vitamix 5200 blender with a clear 64 ounce container and a variable speed dial, on a white background",
  grid=[("wusthof-knife-set", "hero-wusthof-knife-set.jpg", "Wusthof Classic Knife Block Set", "The Christmas gift cooks use daily", "Wusthof Classic knife block set with black handles in a light acacia block on a wooden kitchen counter, snowy window and Christmas garland behind"),
         ("breville-smart-oven", "hero-breville-smart-oven.jpg", "Breville Smart Oven Air Fryer Pro", "One countertop oven for the whole holiday table", "Breville Smart Oven Air Fryer Pro on a Christmas kitchen counter with cookies baking inside"),
         ("le-creuset-55qt", "hero-lecreuset-55.jpg", "Le Creuset 5.5 Quart Dutch Oven", "The gift cooks keep for decades", "Cherry red Dutch oven on a wooden table in a bright kitchen, bread beside it and a hand lifting the lid with steam"),
         ("all-clad-d3", "hero-allclad-d3.jpg", "All-Clad D3 Stainless 10-Piece Set", "The whole kitchen, covered at once", "Stainless cookware set on open shelves in a kitchen, cooking in progress on a gas stove")]),
 dict(slug="smeg-stand-mixer", asin="B07RYMMTF4",
  title="Smeg Stand Mixer in Pastel Blue: Bake in Style",
  meta="Smeg 50s retro stand mixer in pastel blue: a 5-quart stainless steel bowl, 10 speeds and five accessories for bread, cakes and cream.",
  hero_alt="Pastel blue Smeg stand mixer with a steel bowl on a wooden counter in a warm Christmas kitchen with fairy lights and pine garland",
  meta_line="Pastel blue &middot; 5-quart bowl &middot; 10 speeds",
  intro="Some mixers hide in a cupboard. This one earns its place on the counter: pastel blue curves, a shining steel bowl, and enough power to knead bread dough and whip cream for a Christmas trifle.",
  what=[
   ("The look:", "1950s curves in pastel blue with chrome details, the prettiest mixer in the kitchen."),
   ("The bowl:", "5 quarts of polished stainless steel with a handle, big enough for a double batch."),
   ("The speeds:", "10 speeds, from a slow fold for delicate batter to a fast whip for cream."),
   ("The tools:", "five accessories in the box, including a flat beater, wire whisk and dough hook."),
  ],
  para="Baking is easier when the mixer does the work. The bowl locks in, the head stays steady, and the cook can weigh the next ingredient instead of holding a hand mixer.",
  who=[
   ("The baker.", "Bread, cakes and meringues, all from one machine."),
   ("The cook who loves a pretty counter.", "Pastel blue looks like it was made for a Christmas kitchen."),
   ("The Christmas host.", "Whipped cream, cookie dough and pavlova, all in one afternoon."),
  ],
  note="tie a red ribbon around the bowl and add a bag of flour and a recipe card for Christmas cookies. She opens it and the baking starts the same day.",
  prod_alt="Pastel blue Smeg 50s retro stand mixer with a stainless steel bowl, on a white background",
  grid=[("breville-barista-express", "hero-breville-barista-express.jpg", "Breville Barista Express", "Christmas morning coffee at home", "Brushed stainless steel Breville Barista Express espresso machine on a wooden kitchen counter with a cup of espresso, a bowl of coffee beans and a wrapped gift, pine garland and snowy window behind"),
         ("vitamix-5200", "hero-vitamix-5200.jpg", "Vitamix 5200 Blender", "The gift that blends everything", "Black Vitamix 5200 blender on a wooden counter in a warm Christmas kitchen with fairy lights and pine garland"),
         ("le-creuset-braiser", "hero-le-creuset-braiser.jpg", "Le Creuset Signature Braiser 3.5 Quart", "From stove to table in one wide red pan", "Red Le Creuset braiser with a domed lid on a stove in a Christmas kitchen, copper pans hanging above"),
         ("all-clad-d3", "hero-allclad-d3.jpg", "All-Clad D3 Stainless 10-Piece Set", "The whole kitchen, covered at once", "Stainless cookware set on open shelves in a kitchen, cooking in progress on a gas stove")]),
 dict(slug="zwilling-chef-knife", asin="B00004RFLI",
  title="Zwilling Professional S Chef Knife: German Steel, One Knife",
  meta="Zwilling Professional S 8-inch chef knife: German special-formula steel, FRIODUR ice-hardened blade, three-rivet handle, made in Germany.",
  hero_alt="Zwilling Professional S chef knife standing on a wooden cutting board in a warm Christmas kitchen with fairy lights and pine",
  meta_line="8-inch blade &middot; FRIODUR ice-hardened &middot; Made in Germany",
  intro="One good knife does the work of five dull ones. This is the knife professional cooks reach for: a German blade that stays sharp, a handle that fits the hand, and a balance that makes a long afternoon of prep feel easy.",
  what=[
   ("The blade:", "8 inches of special-formula high-carbon stainless steel, forged in Germany."),
   ("The edge:", "FRIODUR ice-hardened and precision honed, so it stays sharp far longer than a stamped blade."),
   ("The handle:", "ergonomic black polymer with three rivets, bonded to a full tang for balance."),
   ("Use:", "slice, dice, mince and chop, from the Christmas turkey to the last clove of garlic."),
  ],
  para="A sharp knife is safer than a dull one, and faster too. The blade glides through an onion instead of crushing it, and the cook finishes prep with time to spare.",
  who=[
   ("The cook who still uses a dull knife.", "She will feel the difference on the first onion."),
   ("The home chef ready for one serious knife.", "One blade covers nearly every cut in the kitchen."),
   ("The Christmas dinner cook.", "Carving, slicing and trimming, all from one knife."),
  ],
  note="pair it with a wooden cutting board and a honing steel. He opens one gift and the kitchen is sharper for years.",
  prod_alt="Zwilling Professional S 8-inch chef knife with a black three-rivet handle, on a white background",
  grid=[("wusthof-knife-set", "hero-wusthof-knife-set.jpg", "Wusthof Classic Knife Block Set", "The Christmas gift cooks use daily", "Wusthof Classic knife block set with black handles in a light acacia block on a wooden kitchen counter, snowy window and Christmas garland behind"),
         ("shun-knife-set", "hero-shun-knife-set.jpg", "Shun Classic Knife Set", "Japanese steel for Christmas dinner", "Three Shun Classic Japanese knives on a walnut board in a Christmas kitchen with candles and a gift box"),
         ("le-creuset-55qt", "hero-lecreuset-55.jpg", "Le Creuset 5.5 Quart Dutch Oven", "The gift cooks keep for decades", "Cherry red Dutch oven on a wooden table in a bright kitchen, bread beside it and a hand lifting the lid with steam"),
         ("vitamix-5200", "hero-vitamix-5200.jpg", "Vitamix 5200 Blender", "The gift that blends everything", "Black Vitamix 5200 blender on a wooden counter in a warm Christmas kitchen with fairy lights and pine garland")]),
 dict(slug="hexclad-frying-pan", asin="B09ZV37WC6",
  title="HexClad 12-Inch Hybrid Pan: Sear, Slide, Serve",
  meta="HexClad 12-inch hybrid frying pan with a glass lid: a laser-etched hexagon surface that sears like steel and cleans like nonstick.",
  hero_alt="HexClad 12 inch hybrid frying pan with a glass lid on a wooden counter in a warm Christmas kitchen with fairy lights and pine garland",
  meta_line="12-inch &middot; Hybrid hexagon surface &middot; Glass lid",
  intro="A pan that sears properly and still rinses clean sounds too good to be true. This one does it: steel peaks brown the food, nonstick valleys release it, and dinner slides out instead of sticking.",
  what=[
   ("The surface:", "laser-etched hexagons, stainless steel peaks over a nonstick base."),
   ("The size:", "12 inches, wide enough for four chicken breasts in one layer."),
   ("The lid:", "tempered glass, so you can watch dinner finish without lifting it."),
   ("The heat:", "the pan is oven safe to 900 degrees, the glass lid to 400."),
  ],
  para="The hybrid idea works because it stops choosing. Sear a steak hard, slide an egg out, then rinse the pan under the tap. One pan covers breakfast, lunch and dinner.",
  who=[
   ("The cook who hates scrubbing.", "Dinner rinses off instead of soaking overnight."),
   ("The sear-and-finish cook.", "Brown on the stove, finish in the oven, serve in the pan."),
   ("The one-pan dinner cook.", "Chicken, vegetables and sauce, all in one wide pan."),
  ],
  note="tuck a wooden spatula under a red ribbon around the handle. She opens it and the first sear is that evening.",
  prod_alt="HexClad 12-inch hybrid frying pan with a glass lid, hexagon steel pattern, on a white background",
  grid=[("hexclad-cookware-set", "hero-hexclad-cookware-set.jpg", "HexClad Hybrid Cookware Set", "Sear, fry, stir-fry in one", "HexClad hybrid pans and wok with hexagon pattern stacked on a dark Christmas kitchen counter"),
         ("all-clad-roaster", "hero-all-clad-roaster.jpg", "All-Clad Turkey Roaster", "The pan Christmas dinner needs", "All-Clad steel roaster holding a golden roast turkey with rosemary and cranberries on a Christmas table"),
         ("le-creuset-braiser", "hero-le-creuset-braiser.jpg", "Le Creuset Signature Braiser 3.5 Quart", "From stove to table in one wide red pan", "Red Le Creuset braiser with a domed lid on a stove in a Christmas kitchen, copper pans hanging above"),
         ("baratza-encore-grinder", "hero-baratza-encore-grinder.jpg", "Baratza Encore Coffee Grinder", "Better coffee at home", "Black Baratza Encore coffee grinder on a wooden counter in a warm Christmas kitchen with fairy lights and pine garland")]),
 dict(slug="anova-precision-cooker-pro", asin="B07QFC6LN6",
  title="Anova Precision Cooker Pro: Sous Vide Steak at Home",
  meta="Anova Precision Cooker Pro sous vide: 1200 watts of power, WiFi control, and water held to the exact degree for steakhouse steak at home.",
  hero_alt="Anova Precision Cooker Pro clipped to a pot of water on a wooden counter in a warm Christmas kitchen with fairy lights and pine garland",
  meta_line="1200 watts &middot; WiFi &middot; Sous vide",
  intro="Steakhouse steak is not about luck, it is about temperature. This stick holds a pot of water to the exact degree, so the steak cooks edge to edge pink, every single time.",
  what=[
   ("The method:", "sous vide, food sealed in a bag in a water bath at a precise temperature."),
   ("The power:", "1200 watts, heats a big pot fast and holds it steady for hours."),
   ("The control:", "WiFi and the app, set the temperature from the couch and get told when it is ready."),
   ("Use:", "steak, chicken, eggs and vegetables, all cooked evenly, then seared in a hot pan."),
  ],
  para="The Pro is the heavy-duty one, built for big pots and long cooks. Clip it to any pot, set the temperature, and the hardest part of steak night is waiting for the sear.",
  who=[
   ("The steak lover.", "Edge to edge pink, no grey band, no guessing."),
   ("The precise cook.", "Dinner at the exact degree, every time."),
   ("The gadget cook.", "An app, a display and a water bath, the kitchen becomes a lab."),
  ],
  note="add a box of vacuum sealer bags and a recipe card for ribeye at 129 degrees. He opens it and steak night is already planned.",
  prod_alt="Anova Precision Cooker Pro sous vide device with a digital display, half submerged in water on a black background",
  grid=[("breville-barista-express", "hero-breville-barista-express.jpg", "Breville Barista Express", "Christmas morning coffee at home", "Brushed stainless steel Breville Barista Express espresso machine on a wooden kitchen counter with a cup of espresso, a bowl of coffee beans and a wrapped gift, pine garland and snowy window behind"),
         ("instant-pot-duo", "hero-instant-pot-duo.jpg", "Instant Pot Duo 6-Quart", "Seven cookers in one pot", "Instant Pot Duo 6 quart multi cooker on a wooden counter in a warm Christmas kitchen with fairy lights and pine garland"),
         ("madein-cookware-set", "hero-madein-cookware-set.jpg", "Made In 10-Piece Stainless Cookware Set", "Built for decades", "Made In 10 piece stainless steel cookware set on a wooden counter in a warm Christmas kitchen with fairy lights and candles"),
         ("all-clad-d3", "hero-allclad-d3.jpg", "All-Clad D3 Stainless 10-Piece Set", "The whole kitchen, covered at once", "Stainless cookware set on open shelves in a kitchen, cooking in progress on a gas stove")]),
 dict(slug="madein-cookware-set", asin="B09HR6MV21",
  title="Made In 10-Piece Stainless Cookware Set: Built for Decades",
  meta="Made In 10-piece stainless steel cookware set: 5-ply clad, oven safe to 800 degrees, made in Italy, with a lifetime warranty.",
  hero_alt="Made In 10 piece stainless steel cookware set on a wooden counter in a warm Christmas kitchen with fairy lights and candles",
  meta_line="10 pieces &middot; 5-ply clad &middot; Oven safe 800°F",
  intro="Thin pans warp, scorch and end up in the bin. This set is the opposite: five layers of steel that heat evenly, stay flat, and keep cooking the same way in twenty years as on day one.",
  what=[
   ("The build:", "5-ply clad stainless steel, even heat with no hot spots."),
   ("The pieces:", "8 and 10 inch fry pans, 2 and 4 quart saucepans, a 3 quart saucier and an 8 quart stock pot, lids included."),
   ("The heat:", "oven safe to 800 degrees, and it works on induction too."),
   ("The promise:", "made in Italy, with a lifetime warranty."),
  ],
  para="A full set in one box is the gift that changes how every dinner gets cooked. No more guessing which pan is the good one, they are all the good one.",
  who=[
   ("The cook replacing a whole cupboard.", "Ten pieces cover every meal, from eggs to stock."),
   ("The serious home chef.", "Clad steel that sears, simmers and deglazes properly."),
   ("The wedding gift buyer.", "A set that lasts decades is a gift that keeps giving."),
  ],
  note="the box is the gift, so add a wooden spoon and a sprig of rosemary on top. She opens one box and the kitchen is set for years.",
  prod_alt="Made In 10-piece stainless steel cookware set with lids, on a light background",
  grid=[("all-clad-d3", "hero-allclad-d3.jpg", "All-Clad D3 Stainless 10-Piece Set", "The whole kitchen, covered at once", "Stainless cookware set on open shelves in a kitchen, cooking in progress on a gas stove"),
         ("hexclad-cookware-set", "hero-hexclad-cookware-set.jpg", "HexClad Hybrid Cookware Set", "Sear, fry, stir-fry in one", "HexClad hybrid pans and wok with hexagon pattern stacked on a dark Christmas kitchen counter"),
         ("le-creuset-55qt", "hero-lecreuset-55.jpg", "Le Creuset 5.5 Quart Dutch Oven", "The gift cooks keep for decades", "Cherry red Dutch oven on a wooden table in a bright kitchen, bread beside it and a hand lifting the lid with steam"),
         ("vitamix-5200", "hero-vitamix-5200.jpg", "Vitamix 5200 Blender", "The gift that blends everything", "Black Vitamix 5200 blender on a wooden counter in a warm Christmas kitchen with fairy lights and pine garland")]),
 dict(slug="baratza-encore-grinder", asin="B007F183LK",
  title="Baratza Encore Coffee Grinder: Better Coffee at Home",
  meta="Baratza Encore conical burr coffee grinder in black: 40 grind settings, 40mm conical burrs and an 8-ounce hopper for fresh coffee every morning.",
  hero_alt="Black Baratza Encore coffee grinder on a wooden counter in a warm Christmas kitchen with fairy lights and pine garland",
  meta_line="40 grind settings &middot; 40mm conical burrs &middot; 8-ounce hopper",
  intro="Coffee goes stale the moment it is ground, and pre-ground beans are stale by the time they reach the kitchen. This grinder fixes that: fresh grounds, the exact size for the brewer, every single morning.",
  what=[
   ("The burrs:", "40mm conical steel burrs that grind evenly instead of chopping the beans."),
   ("The settings:", "40 steps, from fine for espresso to coarse for French press."),
   ("The hopper:", "8 ounces of whole beans on top, with a grounds bin below."),
   ("Use:", "one button, fresh grounds in seconds, then brew however you like."),
  ],
  para="The Encore is the grinder coffee people recommend first, because it is the cheapest way to make home coffee taste like cafe coffee. Same beans, same brewer, better grind.",
  who=[
   ("The pour over fan.", "The exact grind size makes the difference you can taste."),
   ("The French press household.", "Coarse, even grounds mean no sludge in the cup."),
   ("The coffee lover still buying pre-ground.", "Whole beans stay fresh for weeks, ground beans for days."),
  ],
  note="add a bag of whole beans and a pour over dripper. He opens it and the morning coffee is already better.",
  prod_alt="Black Baratza Encore coffee grinder with a clear bean hopper, on a white background",
  grid=[("breville-barista-express", "hero-breville-barista-express.jpg", "Breville Barista Express", "Christmas morning coffee at home", "Brushed stainless steel Breville Barista Express espresso machine on a wooden kitchen counter with a cup of espresso, a bowl of coffee beans and a wrapped gift, pine garland and snowy window behind"),
         ("moccamaster-kbgv", "hero-moccamaster-kbgv.jpg", "Moccamaster KBGV Select", "Café coffee at home this Christmas", "Stone grey Moccamaster coffee maker with a full glass carafe, mugs and Christmas garland on a kitchen counter"),
         ("fellow-stagg-ekg", "hero-fellow-stagg-ekg.jpg", "Fellow Stagg EKG Kettle", "Pour-over coffee, degree by degree", "Matte black Fellow Stagg EKG kettle pouring water into a pour over dripper with coffee beans and a gift box"),
         ("smeg-stand-mixer", "hero-smeg-stand-mixer.jpg", "Smeg Stand Mixer in Pastel Blue", "Bake in style", "Pastel blue Smeg stand mixer with a steel bowl on a wooden counter in a warm Christmas kitchen with fairy lights and pine garland")]),
 dict(slug="instant-pot-duo", asin="B00FLYWNYQ",
  title="Instant Pot Duo 6-Quart: Seven Cookers in One Pot",
  meta="Instant Pot Duo 6-quart 7-in-1 multi-cooker: pressure cooker, slow cooker, rice cooker, steamer, saute, yogurt maker and warmer in one pot.",
  hero_alt="Instant Pot Duo 6 quart multi cooker on a wooden counter in a warm Christmas kitchen with fairy lights and pine garland",
  meta_line="6-quart &middot; 7-in-1 &middot; 14 programs",
  intro="Dinner at six, home at five thirty. This pot closes the gap: pressure cooking turns a stew that takes hours into one that takes minutes, and everything cooks in a single pot.",
  what=[
   ("The seven:", "pressure cooker, slow cooker, rice cooker, steamer, saute, yogurt maker and warmer."),
   ("The size:", "6 quarts, enough for a family dinner with leftovers."),
   ("The panel:", "14 one-touch programs, Soup, Meat, Rice, Yogurt and more."),
   ("Use:", "saute the onions, pressure cook the stew, keep it warm until everyone sits down."),
  ],
  para="One pot means one thing to wash, and dinner means no takeaway. The Duo is the busiest pot in the kitchen because it does the jobs of a whole shelf of appliances.",
  who=[
   ("The busy family cook.", "Dinner in minutes, not hours, on a school night."),
   ("The small kitchen.", "Seven appliances in the space of one pot."),
   ("The cook who wants dinner done.", "Set it, walk away, and come back to a finished meal."),
  ],
  note="add a steamer basket and a recipe card for the first beef stew. She opens it and dinner is sorted for the whole week.",
  prod_alt="Instant Pot Duo 6-quart multi-cooker with a stainless steel body and a digital display reading 00:18, on a white background",
  grid=[("all-clad-roaster", "hero-all-clad-roaster.jpg", "All-Clad Turkey Roaster", "The pan Christmas dinner needs", "All-Clad steel roaster holding a golden roast turkey with rosemary and cranberries on a Christmas table"),
         ("madein-cookware-set", "hero-madein-cookware-set.jpg", "Made In 10-Piece Stainless Cookware Set", "Built for decades", "Made In 10 piece stainless steel cookware set on a wooden counter in a warm Christmas kitchen with fairy lights and candles"),
         ("breville-smart-oven", "hero-breville-smart-oven.jpg", "Breville Smart Oven Air Fryer Pro", "One countertop oven for the whole holiday table", "Breville Smart Oven Air Fryer Pro on a Christmas kitchen counter with cookies baking inside"),
         ("le-creuset-55qt", "hero-lecreuset-55.jpg", "Le Creuset 5.5 Quart Dutch Oven", "The gift cooks keep for decades", "Cherry red Dutch oven on a wooden table in a bright kitchen, bread beside it and a hand lifting the lid with steam")]),
]

TEMPLATE = open("build-r-batch.py").read().split('TEMPLATE = """')[1].split('"""')[0]
# The R template's grid uses hero-{gslug}.jpg; Q grid carries explicit hero files.
TEMPLATE = TEMPLATE.replace(
    'for gslug, gtitle, gblurb, galt in p["grid"]:',
    'for gslug, ghero, gtitle, gblurb, galt in p["grid"]:').replace(
    '<img src="hero-{gslug}.jpg" alt="{galt}">',
    '<img src="{ghero}" alt="{galt}">')

HERO_MAP = {"vitamix-5200": "Q1-vitamix-5200.jpg", "smeg-stand-mixer": "Q2-smeg-mixer.jpg",
            "zwilling-chef-knife": "Q3-zwilling-knife.jpg", "hexclad-frying-pan": "Q4-hexclad-pan.jpg",
            "anova-precision-cooker-pro": "Q5-anova-pro.jpg", "madein-cookware-set": "Q6-madein-set.jpg",
            "baratza-encore-grinder": "Q7-baratza-encore.jpg", "instant-pot-duo": "Q8-instantpot-duo.jpg"}
PROD_MAP = {"vitamix-5200": "vitamix-5200", "smeg-stand-mixer": "smeg-mixer",
            "zwilling-chef-knife": "zwilling-knife", "hexclad-frying-pan": "hexclad-pan",
            "anova-precision-cooker-pro": "anova-pro", "madein-cookware-set": "madein-set",
            "baratza-encore-grinder": "baratza-encore", "instant-pot-duo": "instantpot-duo"}
PROD_SRC = {"vitamix-5200": "src-vitamix-conv.jpg", "smeg-stand-mixer": "src-smeg.jpg",
            "zwilling-chef-knife": "src-zwilling.jpg", "hexclad-frying-pan": "src-hexclad-white.jpg",
            "anova-precision-cooker-pro": "src-anova-pro-3.png", "madein-cookware-set": "src-madein-set.jpg",
            "baratza-encore-grinder": "src-baratza-2.jpg", "instant-pot-duo": "src-instantpot.jpg"}

for p in PAGES:
    slug = p["slug"]
    shutil.copy(os.path.join(PIN_DIR, HERO_MAP[slug]), f"hero-{slug}.jpg")
    src = os.path.join(PIN_DIR, "src", PROD_SRC[slug])
    dst = f"prod-{PROD_MAP[slug]}.jpg"
    if src.endswith(".png"):
        Image.open(src).convert("RGB").save(dst, "JPEG", quality=92)
    else:
        shutil.copy(src, dst)
    what_items = "".join(f'    <li><strong>{k}</strong> {v}</li>\n' for k, v in p["what"])
    who_items = "".join(f'    <li><strong>{k}</strong> {v}</li>\n' for k, v in p["who"])
    grid_cards = ""
    for gslug, ghero, gtitle, gblurb, galt in p["grid"]:
        grid_cards += f'''    <div class="shop-card">
      <a href="{gslug}.html"><img src="{ghero}" alt="{galt}"></a>
      <h3><a href="{gslug}.html">{gtitle}</a></h3>
      <p>{gblurb}</p>
    </div>
'''
    html = TEMPLATE.format(
        title=p["title"], meta=p["meta"], base=BASE, slug=slug,
        hero_alt=p["hero_alt"], meta_line=p["meta_line"], intro=p["intro"],
        what_items=what_items, para=p["para"], who_items=who_items,
        note=p["note"], prod=PROD_MAP[slug], prod_alt=p["prod_alt"],
        asin=p["asin"], grid_cards=grid_cards.rstrip("\n"))
    with open(f"{slug}.html", "w") as f:
        f.write(html)
    print("wrote", f"{slug}.html", "asin", p["asin"])

# sitemap: 37 -> 45 (idempotent: skip URLs already present)
with open("sitemap.xml") as f:
    sm = f.read()
assert sm.count("<url>") in (37, 45), sm.count("<url>")
new_urls = ""
for p in PAGES:
    if f"{BASE}/{p['slug']}.html" in sm:
        continue
    new_urls += (f'  <url>\n    <loc>{BASE}/{p["slug"]}.html</loc>\n'
                 f'    <lastmod>2026-11-30</lastmod>\n    <changefreq>weekly</changefreq>\n'
                 f'    <priority>0.8</priority>\n  </url>\n')
sm = sm.replace("</urlset>", new_urls + "</urlset>")
with open("sitemap.xml", "w") as f:
    f.write(sm)
print("sitemap urls now:", sm.count("<url>"))
