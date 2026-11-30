#!/usr/bin/env python3
"""Build the 7 R-batch bridge pages (08-14/12 gift ramp-up) for The Gift Nook.
Follows the wusthof-knife-set.html pattern exactly. Run from the repo root."""
import shutil, os

BASE = "https://the-gift-nook.vercel.app"

PAGES = [
 dict(slug="shun-knife-set", asin="B000139H82",
  title="Shun Classic Knife Set: Japanese Steel for Christmas Dinner",
  meta="Shun Classic 3-piece starter set: an 8 inch chef, 6 inch utility and 3.5 inch paring knife in VG-MAX Damascus steel with ebony Pakkawood handles.",
  hero_alt="Three Shun Classic Japanese knives on a walnut board in a Christmas kitchen with candles and a gift box",
  meta_line="Three knives &middot; VG-MAX Damascus &middot; Ebony Pakkawood",
  intro="Most cooks own one good knife and two dull ones. This set fixes that in one box: three Japanese blades that cover nearly every cut in a Christmas kitchen, from the turkey to the last sprig of rosemary.",
  what=[
   ("The set:", "8 inch chef, 6 inch utility, 3.5 inch paring, three pieces."),
   ("The steel:", "VG-MAX core with 68 layers of Damascus cladding, 16 degree edge."),
   ("The handles:", "ebony Pakkawood, dark, smooth, comfortable in the hand."),
   ("Use:", "the chef knife does the big work, the utility trims and slices, the paring peels and details."),
  ],
  para="Japanese knives cut differently. The thin edge glides through an onion instead of crushing it, and the light blade stays comfortable through a long afternoon of prep. These are the knives a cook reaches for first.",
  who=[
   ("The cook who loves to prep.", "She will feel the edge on the first cut."),
   ("A first Japanese set.", "Three knives cover almost everything, without the cost of a full block."),
   ("The Christmas dinner cook.", "Carving, slicing and garnishing, all from one box."),
  ],
  note="tie a red ribbon around the box and tuck a wooden cutting board beside it. She opens one gift and the kitchen is sharper for years.",
  prod_alt="Shun Classic 3-piece starter set in its black presentation box: chef, utility and paring knives with dark Pakkawood handles",
  grid=[("moccamaster-kbgv", "Moccamaster KBGV Select", "Café coffee at home, every morning", "Stone grey Moccamaster coffee maker with a full glass carafe, mugs and Christmas garland on a kitchen counter"),
         ("caraway-cookware-set", "Caraway Cookware Set", "A whole kitchen in one cream box", "Cream Caraway cookware set with lids on a marble island in a snowy Christmas kitchen"),
         ("le-creuset-55qt", "Le Creuset 5.5 Quart Dutch Oven", "The gift cooks keep for decades", "Cherry red Dutch oven on a wooden table in a bright kitchen, bread beside it and a hand lifting the lid with steam"),
         ("all-clad-d3", "All-Clad D3 Stainless 10-Piece Set", "The whole kitchen, covered at once", "Stainless cookware set on open shelves in a kitchen, cooking in progress on a gas stove")]),
 dict(slug="moccamaster-kbgv", asin="B093DZD54Q",
  title="Moccamaster KBGV Select: Café Coffee at Home This Christmas",
  meta="Technivorm Moccamaster KBGV Select in stone grey: a 10 cup coffee maker handmade in the Netherlands that brews a full pot in four to six minutes.",
  hero_alt="Stone grey Moccamaster coffee maker with a full glass carafe, mugs and Christmas garland on a kitchen counter",
  meta_line="10 cups &middot; Brews in 4 to 6 minutes &middot; Handmade in the Netherlands",
  intro="Some mornings need a full pot, some need two cups. This brewer does both well: a switch chooses half or full carafe, and the pot is ready before breakfast is on the table.",
  what=[
   ("The brewer:", "10 cup glass carafe, 40 ounces, stone grey tower."),
   ("The switch:", "half or full carafe, so a small pot brews as well as a full one."),
   ("The build:", "handmade in the Netherlands, with a five year warranty."),
   ("Use:", "fill, switch on, and the coffee is ready in four to six minutes."),
  ],
  para="Good drip coffee is about temperature and time, and this machine holds both steady. The result tastes like the cafe pot, at home, on a cold morning.",
  who=[
   ("The coffee lover who wants a real pot.", "Not a pod, not a single cup."),
   ("A household of two coffee drinkers.", "The half carafe means nothing goes stale."),
   ("The Christmas morning host.", "Ten cups ready before the first gift is opened."),
  ],
  note="pair it with a bag of whole beans and two ceramic mugs. She opens the box and the first pot is already brewing.",
  prod_alt="Technivorm Moccamaster KBGV Select coffee maker in stone grey with a glass carafe of fresh coffee, on a white background",
  grid=[("caraway-cookware-set", "Caraway Cookware Set", "A whole kitchen in one cream box", "Cream Caraway cookware set with lids on a marble island in a snowy Christmas kitchen"),
         ("hexclad-cookware-set", "HexClad Hybrid Cookware Set", "Sears like steel, cleans like nonstick", "HexClad hybrid pans and wok with hexagon pattern stacked on a dark Christmas kitchen counter"),
         ("le-creuset-55qt", "Le Creuset 5.5 Quart Dutch Oven", "The gift cooks keep for decades", "Cherry red Dutch oven on a wooden table in a bright kitchen, bread beside it and a hand lifting the lid with steam"),
         ("all-clad-d3", "All-Clad D3 Stainless 10-Piece Set", "The whole kitchen, covered at once", "Stainless cookware set on open shelves in a kitchen, cooking in progress on a gas stove")]),
 dict(slug="caraway-cookware-set", asin="B08XM1B6ZX",
  title="Caraway Cookware Set: A Whole Kitchen in One Cream Box",
  meta="Caraway 12-piece ceramic cookware set in cream: fry pan, saucepan, saute pan and Dutch oven with lids, magnetic racks and a canvas lid holder.",
  hero_alt="Cream Caraway cookware set with lids on a marble island in a snowy Christmas kitchen",
  meta_line="12 pieces &middot; Ceramic nonstick &middot; Cream",
  intro="A new kitchen starts with the pans. This cream set covers nearly every meal in one box, and it looks good enough to leave on the stove.",
  what=[
   ("The set:", "10.5 inch fry pan, 3 quart saucepan, 4.5 quart saute pan, 6.5 quart Dutch oven, with lids."),
   ("The surface:", "ceramic nonstick that releases food and wipes clean."),
   ("The storage:", "magnetic racks and a canvas lid holder keep the set tidy."),
   ("Use:", "fry, simmer, saute and braise, all from one set, oven safe to 550 degrees."),
  ],
  para="Cream is the colour that fits any kitchen, and the set is the one gift that changes how every dinner gets cooked. One box, and the old scratched pans can go.",
  who=[
   ("The cook starting fresh.", "One set replaces a cupboard of mismatched pans."),
   ("The host who cooks for a crowd.", "A Dutch oven and a saute pan cover the big meals."),
   ("The Christmas gift giver.", "Twelve pieces in one beautiful box."),
  ],
  note="stack the set with a wooden spoon and a sprig of eucalyptus on top. She opens one box and the whole kitchen feels new.",
  prod_alt="Caraway 12-piece ceramic cookware set in cream with stainless handles and grey ceramic interiors, on a white background",
  grid=[("hexclad-cookware-set", "HexClad Hybrid Cookware Set", "Sears like steel, cleans like nonstick", "HexClad hybrid pans and wok with hexagon pattern stacked on a dark Christmas kitchen counter"),
         ("all-clad-roaster", "All-Clad Turkey Roaster", "The pan Christmas dinner needs", "All-Clad steel roaster holding a golden roast turkey with rosemary and cranberries on a Christmas table"),
         ("le-creuset-55qt", "Le Creuset 5.5 Quart Dutch Oven", "The gift cooks keep for decades", "Cherry red Dutch oven on a wooden table in a bright kitchen, bread beside it and a hand lifting the lid with steam"),
         ("all-clad-d3", "All-Clad D3 Stainless 10-Piece Set", "The whole kitchen, covered at once", "Stainless cookware set on open shelves in a kitchen, cooking in progress on a gas stove")]),
 dict(slug="hexclad-cookware-set", asin="B0BM4TXC9V",
  title="HexClad Hybrid Cookware Set: Sear, Fry, Stir-Fry in One",
  meta="HexClad 7-piece hybrid cookware set: three pans with lids and a wok, with a laser etched hexagon surface that sears like steel and cleans like nonstick.",
  hero_alt="HexClad hybrid pans and wok with hexagon pattern stacked on a dark Christmas kitchen counter",
  meta_line="7 pieces &middot; Hybrid nonstick &middot; Oven safe to 900 degrees",
  intro="Some cooks want the sear of steel, some want the easy cleanup of nonstick. This set gives both: a laser etched hexagon surface that browns properly and still rinses clean.",
  what=[
   ("The set:", "8, 10 and 12 inch pans with lids, plus a 10 inch wok."),
   ("The surface:", "laser etched hexagons, stainless peaks over a nonstick base."),
   ("The heat:", "oven safe to 900 degrees, and it works on every cooktop."),
   ("Use:", "sear a steak, fry an egg, stir fry vegetables, all in the same set."),
  ],
  para="The wok is the piece that sells it. A wide pan that can sear, steam and stir fry, and the whole set stacks neatly when dinner is done.",
  who=[
   ("The cook who sears first.", "She wants a real crust on a steak."),
   ("The stir fry fan.", "The wok handles a weeknight dinner in minutes."),
   ("The Christmas gift giver.", "Seven pieces, one box, every pan covered."),
  ],
  note="nest the pans with a bottle of good oil and a wooden spatula inside. He opens one box and the stove is ready for anything.",
  prod_alt="HexClad 7-piece hybrid cookware set with hexagon pattern pans, glass lids and a wok, on a white background",
  grid=[("all-clad-roaster", "All-Clad Turkey Roaster", "The pan Christmas dinner needs", "All-Clad steel roaster holding a golden roast turkey with rosemary and cranberries on a Christmas table"),
         ("kitchenaid-pasta-press", "KitchenAid Pasta Press", "Fresh pasta from your stand mixer", "Red KitchenAid mixer with a white pasta press making fresh fusilli in a Christmas kitchen"),
         ("le-creuset-55qt", "Le Creuset 5.5 Quart Dutch Oven", "The gift cooks keep for decades", "Cherry red Dutch oven on a wooden table in a bright kitchen, bread beside it and a hand lifting the lid with steam"),
         ("all-clad-d3", "All-Clad D3 Stainless 10-Piece Set", "The whole kitchen, covered at once", "Stainless cookware set on open shelves in a kitchen, cooking in progress on a gas stove")]),
 dict(slug="all-clad-roaster", asin="B0000DI4P6",
  title="All-Clad Turkey Roaster: The Pan Christmas Dinner Needs",
  meta="All-Clad stainless steel roaster with a nonstick rack, 16 by 13 inches: the classic pan for a Christmas turkey, oven and broiler safe to 600 degrees.",
  hero_alt="All-Clad steel roaster holding a golden roast turkey with rosemary and cranberries on a Christmas table",
  meta_line="16 by 13 inches &middot; Nonstick rack &middot; Oven safe to 600 degrees",
  intro="A turkey needs a pan that can hold it and a rack that can lift it. This is the classic: heavy steel, a rack that keeps the bird above the drippings, and room for a big bird.",
  what=[
   ("The pan:", "16 by 13 by 5 inches of stainless steel, with riveted handles."),
   ("The rack:", "nonstick, V shaped, lifts the turkey so heat reaches every side."),
   ("The heat:", "oven and broiler safe to 600 degrees."),
   ("Use:", "roast the turkey, then set the pan on the stove to make gravy from the drippings."),
  ],
  para="This is the pan that comes out once a year and earns its place every time. The wide base catches every drop, and those drops become the gravy.",
  who=[
   ("The Christmas dinner host.", "The turkey is the centrepiece, and this pan holds it."),
   ("The cook who roasts big.", "Turkeys, hams and prime rib all fit."),
   ("The gift giver.", "A roaster is the gift a cook keeps for decades."),
  ],
  note="tuck a meat thermometer and a sprig of rosemary inside the pan. She opens it and Christmas dinner is already planned.",
  prod_alt="All-Clad stainless steel roaster with a black nonstick rack, on a white background",
  grid=[("kitchenaid-pasta-press", "KitchenAid Pasta Press", "Fresh pasta from your stand mixer", "Red KitchenAid mixer with a white pasta press making fresh fusilli in a Christmas kitchen"),
         ("fellow-stagg-ekg", "Fellow Stagg EKG Kettle", "Pour over, perfected to the degree", "Matte black Fellow Stagg EKG kettle pouring water into a pour over dripper with coffee beans and a gift box"),
         ("le-creuset-55qt", "Le Creuset 5.5 Quart Dutch Oven", "The gift cooks keep for decades", "Cherry red Dutch oven on a wooden table in a bright kitchen, bread beside it and a hand lifting the lid with steam"),
         ("all-clad-d3", "All-Clad D3 Stainless 10-Piece Set", "The whole kitchen, covered at once", "Stainless cookware set on open shelves in a kitchen, cooking in progress on a gas stove")]),
 dict(slug="kitchenaid-pasta-press", asin="B01ENK4UV2",
  title="KitchenAid Pasta Press: Fresh Pasta From Your Stand Mixer",
  meta="KitchenAid gourmet pasta press attachment KSMPEXTA: six discs turn any KitchenAid stand mixer into a fresh pasta machine, with a built in wire cutter.",
  hero_alt="Red KitchenAid mixer with a white pasta press making fresh fusilli in a Christmas kitchen",
  meta_line="6 discs &middot; Fits all KitchenAid mixers &middot; Built in wire cutter",
  intro="Fresh pasta tastes different, and this attachment makes it easy. Clip it onto the mixer, feed in the dough, and six shapes come out fresh, ready for Sunday dinner.",
  what=[
   ("The attachment:", "a white press that fits the hub of any household KitchenAid stand mixer."),
   ("The discs:", "six shapes, spaghetti, bucatini, rigatoni, fusilli, small and large macaroni."),
   ("The cutter:", "a built in wire cutter sizes each piece as it comes out."),
   ("Use:", "mix the dough, press it through, and the pasta is ready to cook in minutes."),
  ],
  para="Sunday pasta is a tradition worth starting. The press does the hard part, and the cook gets the credit for a dinner no one forgets.",
  who=[
   ("The cook who owns a KitchenAid.", "The mixer is already there, this makes it do more."),
   ("The pasta lover.", "Fresh fusilli beats a dried box every time."),
   ("The Christmas gift giver.", "A small box that turns into a whole Sunday ritual."),
  ],
  note="pair it with a bag of 00 flour and a recipe card for fresh fusilli. She opens the box and Sunday dinner is already decided.",
  prod_alt="KitchenAid gourmet pasta press attachment on a red Artisan stand mixer, extruding fresh pasta, on a white background",
  grid=[("fellow-stagg-ekg", "Fellow Stagg EKG Kettle", "Pour over, perfected to the degree", "Matte black Fellow Stagg EKG kettle pouring water into a pour over dripper with coffee beans and a gift box"),
         ("shun-knife-set", "Shun Classic Knife Set", "Japanese steel for Christmas dinner", "Three Shun Classic Japanese knives on a walnut board in a Christmas kitchen with candles and a gift box"),
         ("le-creuset-55qt", "Le Creuset 5.5 Quart Dutch Oven", "The gift cooks keep for decades", "Cherry red Dutch oven on a wooden table in a bright kitchen, bread beside it and a hand lifting the lid with steam"),
         ("all-clad-d3", "All-Clad D3 Stainless 10-Piece Set", "The whole kitchen, covered at once", "Stainless cookware set on open shelves in a kitchen, cooking in progress on a gas stove")]),
 dict(slug="fellow-stagg-ekg", asin="B077JBQZPX",
  title="Fellow Stagg EKG Kettle: Pour-Over Coffee, Degree by Degree",
  meta="Fellow Stagg EKG electric gooseneck kettle in matte black with a walnut handle: to the degree temperature control, a 60 minute hold and a brew stopwatch.",
  hero_alt="Matte black Fellow Stagg EKG kettle pouring water into a pour over dripper with coffee beans and a gift box",
  meta_line="0.9 litre &middot; To the degree control &middot; 60 minute hold",
  intro="Pour over coffee lives or dies on the water temperature. This kettle holds it to the exact degree, and the slow gooseneck spout pours a thin, steady stream exactly where it should go.",
  what=[
   ("The kettle:", "0.9 litre, matte black, with a walnut handle and lid knob."),
   ("The control:", "set the temperature to the degree, and it holds it for 60 minutes."),
   ("The spout:", "a long gooseneck for a slow, precise pour."),
   ("Use:", "heat, pour in slow circles, and the brew stopwatch times the bloom."),
  ],
  para="It is the kettle coffee lovers stare at, and it earns the attention. The counterbalanced handle feels right in the hand, and the pour is the steadiest in the kitchen.",
  who=[
   ("The pour over fan.", "She already owns the dripper, this is the missing piece."),
   ("The coffee perfectionist.", "To the degree control, every single morning."),
   ("The Christmas gift giver.", "A beautiful object that gets used daily."),
  ],
  note="pair it with a bag of single origin beans and a ceramic dripper. He opens the box and the morning ritual is complete.",
  prod_alt="Fellow Stagg EKG electric gooseneck kettle in matte black with a walnut wood handle, on its base, on a white background",
  grid=[("shun-knife-set", "Shun Classic Knife Set", "Japanese steel for Christmas dinner", "Three Shun Classic Japanese knives on a walnut board in a Christmas kitchen with candles and a gift box"),
         ("moccamaster-kbgv", "Moccamaster KBGV Select", "Café coffee at home, every morning", "Stone grey Moccamaster coffee maker with a full glass carafe, mugs and Christmas garland on a kitchen counter"),
         ("le-creuset-55qt", "Le Creuset 5.5 Quart Dutch Oven", "The gift cooks keep for decades", "Cherry red Dutch oven on a wooden table in a bright kitchen, bread beside it and a hand lifting the lid with steam"),
         ("all-clad-d3", "All-Clad D3 Stainless 10-Piece Set", "The whole kitchen, covered at once", "Stainless cookware set on open shelves in a kitchen, cooking in progress on a gas stove")]),
]

TEMPLATE = """<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<meta name="description" content="{meta}">
<link rel="canonical" href="{base}/{slug}.html">
<meta property="og:type" content="article">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{meta}">
<meta property="og:url" content="{base}/{slug}.html">
<meta property="og:image" content="{base}/hero-{slug}.jpg">
<meta property="og:site_name" content="The Gift Nook">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="{title}">
<meta name="twitter:description" content="{meta}">
<meta name="twitter:image" content="{base}/hero-{slug}.jpg">
<script type="application/ld+json">
{{
  "@context": "https://schema.org",
  "@graph": [
    {{
      "@type": "Article",
      "headline": "{title}",
      "description": "{meta}",
      "author": {{
        "@type": "Organization",
        "name": "The Gift Nook"
      }},
      "datePublished": "2026-11-30",
      "dateModified": "2026-11-30",
      "mainEntityOfPage": "{base}/{slug}.html",
      "image": "{base}/hero-{slug}.jpg"
    }},
    {{
      "@type": "BreadcrumbList",
      "itemListElement": [
        {{
          "@type": "ListItem",
          "position": 1,
          "name": "Home",
          "item": "{base}/"
        }},
        {{
          "@type": "ListItem",
          "position": 2,
          "name": "{title}",
          "item": "{base}/{slug}.html"
        }}
      ]
    }}
  ]
}}
</script>
<style>
  body {{ font-family: Georgia, 'Times New Roman', serif; color: #222; background: #fff; margin: 0; padding: 0; }}
  main {{ max-width: 720px; margin: 0 auto; padding: 48px 20px 64px; line-height: 1.7; }}
  h1 {{ font-size: 30px; margin-bottom: 8px; }}
  h2 {{ font-size: 19px; margin: 30px 0 6px; }}
  p {{ margin: 12px 0; }}
  ul {{ margin: 8px 0; padding-left: 22px; }}
  li {{ margin: 6px 0; }}
  a {{ color: #0074e8; }}
  .meta {{ color: #666; font-size: 14px; }}
  .btn {{ display: inline-block; background: #b45309; color: #fff; font-family: Georgia, 'Times New Roman', serif; font-size: 18px; padding: 14px 28px; border-radius: 8px; text-decoration: none; margin: 18px 0 6px; }}
  .btn:hover {{ background: #92400e; }}
  .disclosure {{ color: #666; font-size: 14px; }}
  .note {{ background: #fffbeb; border-left: 4px solid #b45309; padding: 12px 16px; margin: 20px 0; }}
  .hero {{ width: 100%; height: auto; border-radius: 12px; margin: 16px 0 8px; display: block; }}
  .product {{ max-width: 420px; width: 100%; height: auto; border-radius: 12px; display: block; margin: 20px auto; }}
  .shop-grid {{ display: grid; grid-template-columns: 1fr 1fr; gap: 16px; margin: 20px 0; }}
  .shop-card {{ border: 1px solid #e5e0d8; border-radius: 12px; padding: 14px; text-align: center; }}
  .shop-card img {{ width: 100%; height: auto; border-radius: 8px; }}
  .shop-card h3 {{ font-size: 16px; margin: 10px 0 4px; }}
  .shop-card p {{ margin: 6px 0; font-size: 15px; color: #555; }}
  .btn-sm {{ display: inline-block; background: #b45309; color: #fff; font-family: Georgia, 'Times New Roman', serif; font-size: 15px; padding: 10px 20px; border-radius: 8px; text-decoration: none; margin: 10px 0 4px; }}
  .btn-sm:hover {{ background: #92400e; }}
  @media (max-width: 480px) {{ .shop-grid {{ grid-template-columns: 1fr; }} }}
</style>
</head>
<body>
<main>
  <p class="meta"><a href="index.html">The Gift Nook</a> &middot; Christmas Gift Guide</p>
  <h1>{title}</h1>
  <img class="hero" src="hero-{slug}.jpg" alt="{hero_alt}">
  <p class="meta">{meta_line}</p>

  <p>{intro}</p>
  <p class="disclosure">As an Amazon Associate I earn from qualifying purchases.</p>

  <h2>What it is</h2>
  <ul>
{what_items}  </ul>
  <p>{para}</p>

  <h2>Who it suits</h2>
  <ul>
{who_items}  </ul>

  <div class="note">
    <p><strong>How to gift it:</strong> {note}</p>
  </div>

  <img class="product" src="prod-{prod}.jpg" alt="{prod_alt}">

  <p><a class="btn" href="https://www.amazon.com/dp/{asin}?tag=homegiftfin08-20&amp;utm_source=Pinterest&amp;utm_medium=organic">View on Amazon</a></p>
  <p class="disclosure">As an Amazon Associate I earn from qualifying purchases.</p>

  <h2>Complete the kitchen</h2>
  <p>One gift starts the kitchen. These are the other pieces that go with it.</p>
  <div class="shop-grid">
{grid_cards}  </div>

  <h2>Find us on Pinterest</h2>
  <p><a href="https://www.pinterest.com/kakaruan789/">Home Gift Finds (@kakaruan789) on Pinterest</a></p>

  <p><a href="index.html">Home</a> &middot; <a href="privacy-policy.html">Privacy Policy</a></p>
</main>
</body>
</html>
"""

HERO_MAP = {"shun-knife-set": "R1-shun-knife-set.jpg", "moccamaster-kbgv": "R2-moccamaster-kbgv.jpg",
            "caraway-cookware-set": "R3-caraway-cookware-set.jpg", "hexclad-cookware-set": "R4-hexclad-cookware-set.jpg",
            "all-clad-roaster": "R5-all-clad-roaster.jpg", "kitchenaid-pasta-press": "R6-kitchenaid-pasta-press.jpg",
            "fellow-stagg-ekg": "R7-fellow-stagg-ekg.jpg"}
PROD_MAP = {"shun-knife-set": "shun", "moccamaster-kbgv": "moccamaster", "caraway-cookware-set": "caraway",
            "hexclad-cookware-set": "hexclad", "all-clad-roaster": "roaster",
            "kitchenaid-pasta-press": "pasta-press", "fellow-stagg-ekg": "stagg-ekg"}

PIN_DIR = "/home/hatch/workspace/pinterest-pins/kakaruan789-gift-peak"

for p in PAGES:
    slug = p["slug"]
    shutil.copy(os.path.join(PIN_DIR, HERO_MAP[slug]), f"hero-{slug}.jpg")
    what_items = "".join(f'    <li><strong>{k}</strong> {v}</li>\n' for k, v in p["what"])
    who_items = "".join(f'    <li><strong>{k}</strong> {v}</li>\n' for k, v in p["who"])
    grid_cards = ""
    for gslug, gtitle, gblurb, galt in p["grid"]:
        grid_cards += f'''    <div class="shop-card">
      <a href="{gslug}.html"><img src="hero-{gslug}.jpg" alt="{galt}"></a>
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

# sitemap: 30 -> 37
with open("sitemap.xml") as f:
    sm = f.read()
assert sm.count("<url>") == 30, sm.count("<url>")
new_urls = ""
for p in PAGES:
    new_urls += (f'  <url>\n    <loc>{BASE}/{p["slug"]}.html</loc>\n'
                 f'    <lastmod>2026-11-30</lastmod>\n    <changefreq>weekly</changefreq>\n'
                 f'    <priority>0.8</priority>\n  </url>\n')
sm = sm.replace("</urlset>", new_urls + "</urlset>")
with open("sitemap.xml", "w") as f:
    f.write(sm)
print("sitemap urls now:", sm.count("<url>"))
