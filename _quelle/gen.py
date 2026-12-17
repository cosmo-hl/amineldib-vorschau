import os, shutil, html
HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.dirname(HERE)
os.makedirs(OUT + "/werk", exist_ok=True)
shutil.copy(os.path.join(HERE, "style.css"), OUT + "/style.css")

DOCK = "https://dock-basel.ch/images/archiv/amineldib/_archivAusleiheTransform/"
SERIES = [
 dict(slug="dass-ich-so-traurig-bin", title="dass ich so traurig bin", yr="2023 – 2025", tone="trauer",
  sub="Großformatige Farbarbeiten",
  intro=["Der Titel zitiert die zweite Zeile aus Heinrich Heines „Loreley“: „Ich weiß nicht, was soll es bedeuten, dass ich so traurig bin.“ Die Serie ist die jüngste Werkgruppe und kehrt zu einem Ausgangspunkt zurück, mit dem El Dibs Werk 1988 begann: der Auseinandersetzung mit Antonin Artaud.",
         "Die Arbeiten entstehen als Piezopigmentdrucke im Format 120 × 160 cm. Ihre Größe ist Teil der Aussage. Vor ihnen steht man wie vor einem Raum, nicht wie vor einem Bild."],
  facts=[("Technik","Piezopigmentdruck"),("Format","120 × 160 cm"),("Entstehung","2023 – 2025")],
  imgs=[DOCK+"dass-08_2214.jpg", DOCK+"dass-09_2033.jpg"], n=6, portrait=False,
  quote=None,
  texts=[], book=None,
  shows=["2026 · Artaud. Farben. »dass ich so traurig bin«, Antonio Panettas Studio Mitte, Berlin","DOCK Basel, Archiv"]),
 dict(slug="von-der-bruechigkeit-des-seins", title="Von der Brüchigkeit des Seins", yr="2014 – 2016", tone="gips",
  sub="Gipsabgüsse der Skulpturhalle Basel",
  intro=["Drei Jahre lang fotografierte Amin El Dib in der Skulpturhalle Basel Gipsabgüsse antiker Skulpturen. Ihn interessiert weniger die Figur als ihre Lage im Raum, der Moment zwischen Depot und Präsentation, die Beschädigung, das Detail.",
         "Die Skulpturen haben ihr Material und ihren Zweck mehrfach gewechselt: von Bronze und Marmor zu Gips, vom Kultbild zum Studienobjekt. El Dib sieht in dieser Geschichte die Geschichte seines eigenen Mediums gespiegelt."],
  facts=[("Umfang","41 Bilder"),("Ort","Skulpturhalle Basel"),("Entstehung","2014 – 2016")],
  imgs=[], n=6, portrait=True,
  quote=("Jede Kunst ist eine Bearbeitung anderer Kunst, ad infinitum und in schönen Bildern.","sinngemäß nach Rolf Sachsse"),
  texts=["Rolf Sachsse: Torsi Addito Tempore","Wolfgang Filser: Von Baiae nach Basel und zurück","Isabel Zürcher: Marmor, Gips und Silberkorn"],
  book="Von der Brüchigkeit des Seins. Wasmuth & Zohlen, 2019. 34 × 35 cm, 88 Seiten. ISBN 978-3-8030-3405-2. Shortlist Deutscher Fotobuchpreis 2020/21",
  shows=["2016 · Marmor, Gips und Silberkorn, Skulpturhalle Basel"]),
 dict(slug="under-skies-of-blue-and-grey", title="Under Skies of Blue and Grey", yr="2007 – 2014", tone="himmel",
  sub="Kulturlandschaft",
  intro=["Über sieben Jahre entstand eine Folge von Landschaftsbildern, die keine unberührte Natur zeigen, sondern Kulturlandschaft: Gegenden, in die der Mensch eingegriffen hat und die er wieder verlassen hat.",
         "Der Himmel ist dabei mehr als Hintergrund. Blau und Grau bestimmen das Licht und die Stimmung jedes Bildes."],
  facts=[("Umfang","54 Bilder"),("Thema","Kulturlandschaft"),("Entstehung","2007 – 2014")],
  imgs=[], n=6, portrait=False, quote=None, texts=["Amin El Dib: Es hatte ein Mann einen Esel.","Andrea Gnam: So waldig schön!"],
  book="Under Skies of Blue and Grey. Peperoni Books, Berlin 2015. 64 Seiten. ISBN 978-3-941825-76-5",
  shows=["2018 · Elisabeth Schneider-Stiftung, Freiburg","2015 · 25books, Berlin"]),
 dict(slug="gelatinesilberlichtkarton", title="GelatineSilberLichtKarton", yr="2002 – 2006", tone="silber",
  sub="Zerrissene Barytabzüge",
  intro=["El Dib zerreißt und fragmentiert eigene Barytabzüge von Körperfragmenten und fügt sie neu zusammen. Auf die radikale Zerlegung folgt eine versöhnliche Neuordnung.",
         "Der Titel nennt die Materialien des Bildes: Gelatine, Silber, Licht und Karton. Die Fotografie wird hier als Objekt sichtbar, das man verletzen und heilen kann."],
  facts=[("Technik","Silbergelatine auf Barytpapier, zerrissen und montiert"),("Entstehung","2002 – 2006")],
  imgs=[], n=6, portrait=True, quote=None,
  texts=["Amin El Dib: GelatineSilberLichtKarton","Isabel Zürcher: Marmor, Gips und Silberkorn","Franziska Schmidt: Die Spaltungen, der Riss …"],
  book="Some Changes Made. Collection Regard, Berlin 2019",
  shows=["2019 · Some Changes Made, Collection Regard, Berlin"]),
 dict(slug="schnittblumenbilder", title="SchnittBlumenBilder", yr="1998 – 2000", tone="blume",
  sub="Stillleben",
  intro=["Schnittblumen sind schon gestorben, wenn sie am schönsten sind. Die Serie nimmt das klassische Motiv des Blumenstilllebens auf und richtet es auf die Vergänglichkeit aus.",
         "Die Arbeiten waren unter anderem in Ausstellungen zur zeitgenössischen Blumenfotografie in Berlin, Innsbruck und Tokio zu sehen."],
  facts=[("Motiv","Schnittblumen"),("Entstehung","1998 – 2000")],
  imgs=[], n=6, portrait=True, quote=None, texts=["SchnittBlumenBilder (Text auf der bisherigen Website)"], book="Flower Power, 2010; Flora Photographica, Thames & Hudson 2022 (Beteiligung)",
  shows=["2019 · Some Changes Made, Collection Regard, Berlin","2012 · Beauty, Tokyo Art Museum (Gruppe)","2011 · Blumen – Zeitgenössische Fotografie, Alfred Ehrhardt Stiftung, Berlin (Gruppe)"]),
 dict(slug="inszenierte-bildnisse", title="Inszenierte Bildnisse", yr="1988 – 2002", tone="portraet",
  sub="Porträts aus Berlin",
  intro=["Über vierzehn Jahre entstanden in Berlin inszenierte Porträts. Sie zeigen keine Abbilder von Personen, sondern die Auflösung eines festen Menschenbildes.",
         "Die Serie ist mit 89 Bildern die umfangreichste Werkgruppe und begleitet El Dibs Weg vom Architekturstudium zur Fotografie."],
  facts=[("Umfang","89 Bilder"),("Ort","Berlin"),("Entstehung","1988 – 2002")],
  imgs=[], n=6, portrait=True, quote=None, texts=[], book=None,
  shows=["2015 · Inszenierte Bildnisse, Kommunale Galerie Berlin"]),
 dict(slug="artaud-mappen", title="Artaud Mappen", yr="1988 – 1992", tone="artaud",
  sub="Silbergelatine",
  intro=["Die Aufführungen des „Theater Artaud“ in Berlin führten El Dib zu den Schriften Antonin Artauds. Dessen „Theater der Grausamkeit“ stellt Text, Klang, Stimme, Tanz und Gebärde gleichberechtigt nebeneinander.",
         "Die Mappen sind die fotografische Antwort darauf: Silbergelatineabzüge, in denen Körper und Geste wichtiger sind als die Geschichte."],
  facts=[("Technik","Silbergelatine"),("Entstehung","1988 – 1992")],
  imgs=[], n=6, portrait=True,
  quote=("Grausamkeit ist nicht im Sinne von Sadismus oder Blut zu verstehen.","sinngemäß nach Antonin Artaud, Brief vom 13. September 1932"),
  texts=["Hermann Wündrich: Glut unter der Kruste","Michael Collins: Fotografie erster Ordnung","Amin El Dib: Von Artaud lernen – oder auch nicht"], book="Artaud Mappen, 2022",
  shows=["2022/23 · Artaud Mappen, Collection Regard, Berlin","2026 · Artaud. Farben., Antonio Panettas Studio Mitte, Berlin"]),
]
MORE = [("Cain","2023 – 2025"),("Ihrer aller Schönheit","2020"),("Hommage für Albert Camus","2019 – 2020"),("Die Technik des Glücks","2017"),("BruchWerke","2017"),("Body and Soul","2014 – 2018"),("Totenbilder","2012 – 2014"),("Sehnsucht im April","2012 – 2013"),("Midan Al Tahrir","2012"),("Hundes Wahl","2011"),("Die Venus von Milo","2010"),("Im Tal der Könige","2009"),("Hundeleben","2008 – 2015"),("Helene auf Tilos","2008 – 2009"),("Ordnung der Steine","2008 – 2009"),("United Tongues","2007"),("Men at Work","2006"),("Zwei Wochen in Kairo","2005 – 2007"),("Fotopapier","2002 – 2006"),("Weekenders","2000 – 2002"),("... empty rooms","1998 – 2003"),("Eine Reise nach Ägypten","1997 – 1998"),("Ansichten meiner Liebsten","1995 – 1997"),("Acht Bilder","1993 – 1995"),("Leben vor dem Tod","1991 – 1992"),("Bilder von Menschen und Tieren","1988 – 2002"),("Rückblick nach Ägypten","1981 – 1984")]

def frame(s, i, cls=""):
    if i < len(s["imgs"]):
        return f'<img src="{s["imgs"][i]}" alt="{html.escape(s["title"])}, Abbildung {i+1}" loading="lazy" onerror="this.outerHTML=\'<div class=&quot;ph tone-{s["tone"]}&quot;>Bildplatz</div>\'">'
    return f'<div class="ph tone-{s["tone"]}">Bildplatz · Abbildung folgt</div>'

def page(title, body, active="", depth=0, desc="Amin El Dib, Fotograf. Werk, Bücher, Texte und Biografie."):
    p = "../" * depth
    nav = [("Werk","werk.html"),("Aktuell","aktuell.html"),("Bücher","buecher.html"),("Texte","texte.html"),("Biografie","biografie.html")]
    navh = "".join(f'<a href="{p}{h}"{" aria-current=page" if a==active else ""}>{a}</a>' for a,h in nav)
    return f"""<!doctype html>
<html lang="de"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<meta name="robots" content="noindex,nofollow">
<title>{html.escape(title)}</title><meta name="claude:search" content="Entwurf einer ruhigen, katalogartigen Fotografen-Website auf Deutsch mit Werkindex, sieben Serienseiten, Büchern, Texten und Biografie. Warmes Papierweiß, Serifenschrift, Bildplätze als Platzhalter. Portfolio, Künstlerwebsite."><meta name="description" content="{html.escape(desc)}">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Cormorant+Garamond:ital,wght@0,400;0,500;1,400&family=EB+Garamond:ital,wght@0,400;0,500;1,400&display=swap" rel="stylesheet">
<link rel="stylesheet" href="{p}style.css"></head><body>
<header class="head"><div class="head-in"><a class="name" href="{p}index.html">Amin El Dib</a><nav class="nav">{navh}<a class="lang" href="#" title="English version folgt">EN</a></nav></div></header>
<main>{body}</main>
<footer class="foot"><div class="foot-in"><span>Amin El Dib · Fotografie · Basel und Berlin</span><span><a href="{p}kontakt.html">Kontakt</a> · <a href="{p}kontakt.html#impressum">Impressum</a> · <a href="{p}kontakt.html#datenschutz">Datenschutz</a></span></div></footer>
<div class="draft">Entwurf · nicht öffentlich</div>
<script>const io=new IntersectionObserver(e=>e.forEach(x=>{{if(x.isIntersecting){{x.target.classList.add('in');io.unobserve(x.target)}}}}),{{threshold:.12}});document.querySelectorAll('.fade').forEach(el=>io.observe(el));</script>
</body></html>"""

def index_list(depth=0):
    p = "../"*depth
    li = ""
    for s in SERIES:
        li += f'<li><a href="{p}werk/{s["slug"]}.html"><span class="yr">{s["yr"]}</span><span class="t">{html.escape(s["title"])}<small>{html.escape(s["sub"])}</small></span><span class="thumb">{frame(s,0)}</span></a></li>'
    return f'<ol class="index">{li}</ol>'

# Start
start = f"""
<section class="hero fade"><figure>{frame(SERIES[0],0)}</figure>
<figcaption class="cap">aus der Serie <em>dass ich so traurig bin</em>, 2023 – 2025</figcaption></section>
<section class="lede fade"><p>Fotografien über das Brüchige: des Materials, des Bildes, des Menschen. Seit 1988.</p></section>
<section class="news fade"><p class="sc mute">Aktuell</p><p><a href="aktuell.html">Echt Foto! Fotografie zwischen Papier und Pixel · Museum für Fotografie, Berlin · bis 18. April 2027</a></p></section>
<section class="section fade"><h2>Werk</h2>{index_list()}</section>
"""
open(OUT+"/index.html","w").write(page("Amin El Dib · Fotografie", start))

# Werk
more = "".join(f'<li><span>{t}</span><span class="mute">{y}</span></li>' for t,y in MORE)
werk = f"""<section class="page"><h1>Werk</h1>{index_list()}</section>
<section class="section"><h2>Im Entstehen</h2><ul class="more"><li><span>Berliner Momente (Arbeitstitel)</span><span class="mute">2018 – heute</span></li></ul></section>
<section class="section"><h2>Weitere Arbeiten</h2><ul class="more">{more}</ul></section>"""
open(OUT+"/werk.html","w").write(page("Werk · Amin El Dib", werk, "Werk"))

# Serien
for k, s in enumerate(SERIES):
    facts = "".join(f"<div><dt>{a}</dt><dd>{b}</dd></div>" for a,b in s["facts"])
    intro = "".join(f"<p>{html.escape(x)}</p>" for x in s["intro"])
    plates = ""
    for i in range(s["n"]):
        cls = "frame portrait" if (s["portrait"] and i%2==0) else "frame"
        plates += f'<figure class="plate fade"><div class="{cls}">{frame(s,i)}</div><figcaption class="cap{" narrow" if "portrait" in cls else ""}"><span><em>{html.escape(s["title"])}</em> {i+1:02d}</span><span>{s["facts"][0][1] if s["facts"][0][0]=="Technik" else "Titel, Jahr, Technik, Format"}</span></figcaption></figure>'
    q = ""
    if s["quote"]:
        q = f'<section class="prose fade"><h2>Stimmen</h2><blockquote>„{html.escape(s["quote"][0])}“</blockquote><p class="mute">{html.escape(s["quote"][1])}</p></section>'
    texts = "".join(f'<li><a href="../texte.html">{html.escape(t)}</a></li>' for t in s["texts"]) or '<li class="mute">Text folgt</li>'
    shows = "".join(f"<li>{html.escape(x)}</li>" for x in s["shows"])
    book = html.escape(s["book"]) if s["book"] else '<span class="mute">—</span>'
    prev = SERIES[k-1] if k>0 else None; nxt = SERIES[k+1] if k+1 < len(SERIES) else None
    pager = '<div class="pager">' + (f'<a href="{prev["slug"]}.html"><span>Neuere Serie</span>{html.escape(prev["title"])}</a>' if prev else '<span></span>') + (f'<a href="{nxt["slug"]}.html" style="text-align:right"><span>Frühere Serie</span>{html.escape(nxt["title"])}</a>' if nxt else '<span></span>') + '</div>'
    body = f"""<section class="series-head fade"><div><h1>{html.escape(s["title"])}</h1><span class="yr">{s["yr"]}</span></div>
<div class="intro">{intro}<dl class="facts">{facts}</dl></div></section>
{plates}{q}
<section class="side fade"><div><h2>Ausstellungen</h2><ul>{shows}</ul></div><div><h2>Publikation</h2><ul><li>{book}</li></ul></div><div><h2>Texte</h2><ul>{texts}</ul></div>
<div class="ask"><a class="btn" href="../kontakt.html">Anfrage zu dieser Serie</a></div></section>{pager}"""
    open(f'{OUT}/werk/{s["slug"]}.html',"w").write(page(f'{s["title"]} · Amin El Dib', body, "Werk", 1, desc=f'{s["title"]} ({s["yr"]}), Werkserie von Amin El Dib.'))

# Aktuell
akt = """<section class="page"><h1>Aktuell</h1><ul class="rows">
<li><span class="y">bis 18.4.2027</span><span><em>Echt Foto! Fotografie zwischen Papier und Pixel</em><br>Museum für Fotografie, Staatliche Museen zu Berlin, Jebensstraße 2. Gruppenausstellung, 4. Dezember 2026 bis 18. April 2027</span></li>
<li><span class="y">Mai 2027</span><span><em>Berliner Grün</em><br>Atelier Kirchner, Grunewaldstraße 15, Berlin. Eröffnung Anfang Mai, bis Ende Juni 2027</span></li>
<li><span class="y">2026</span><span><em>Artaud. Farben. »dass ich so traurig bin«</em><br>Studio Berlin Mitte (Antonio Panetta), Wöhlertstraße 9. 17. September bis 11. Oktober 2026</span></li>
</ul><h2 class="sc mute" style="margin:4rem 0 1rem;font-weight:400">Neue Publikationen</h2><ul class="rows">
<li><span class="y">2023</span><span><em>Corps à corps – Histoire(s) de la photographie</em>, Éditions du Centre Pompidou, Paris</span></li>
<li><span class="y">2022</span><span><em>Artaud Mappen</em>, Collection Regard, Berlin. Herausgeber Marc Barbey</span></li>
<li><span class="y">2022</span><span><em>Flora Photographica</em>, William A. Ewing und Danaé Panchaud, Thames &amp; Hudson, London</span></li>
</ul></section>"""
open(OUT+"/aktuell.html","w").write(page("Aktuell · Amin El Dib", akt, "Aktuell"))

# Bücher
BOOKS=[("Artaud Mappen","2022","Collection Regard, Berlin · Text Amin El Dib","artaud"),("Von der Brüchigkeit des Seins","2019","Wasmuth & Zohlen · 34 × 35 cm, 88 S. · Texte Rolf Sachsse, Wolfgang Filser · Shortlist Deutscher Fotobuchpreis 2020/21","gips"),("Some Changes Made","2019","Collection Regard · Text Franziska Schmidt","silber"),("Jaques – Mehr als ein Blick","2017","","portraet"),("Under Skies of Blue and Grey","2015","Peperoni Books · 28,5 × 30,5 cm, 64 S. · Gestaltung Hannes Wanderer","himmel"),("Autonome Bilder","2011","Peperoni Books · 168 S. · Herausgeber Rolf Sachsse","silber"),("Flower Power","2010","","blume"),("Silberlicht","2007","","silber"),("Eine Reise nach Ägypten","2002","","gips")]
bk = "".join(f'<article class="book fade"><div class="cover"><div class="ph tone-{t}">Cover</div></div><h3>{html.escape(n)}</h3><p>{y}{" · "+html.escape(d) if d else ""}</p></article>' for n,y,d,t in BOOKS)
open(OUT+"/buecher.html","w").write(page("Bücher · Amin El Dib", f'<section class="page"><h1>Bücher</h1><div class="books">{bk}</div></section>', "Bücher"))

# Texte
TX=[("Hermann Wündrich, 2026","Glut unter der Kruste & Post Scriptum","Über die Artaud Mappen"),("Michael Collins, 2025","Fotografie erster Ordnung","Über die Artaud Mappen"),("Klaus Honnef, 2023","Bilder im Laborversuch","Über das Werk"),("Amin El Dib, 2023","Von Artaud lernen – oder auch nicht","Katalog Artaud Mappen"),("Franziska Schmidt, 2019","Die Spaltungen, der Riss, die Übergänge …","Katalog Some Changes Made"),("Rolf Sachsse, 2019","Torsi Addito Tempore","Von der Brüchigkeit des Seins"),("Wolfgang Filser, 2019","Von Baiae nach Basel und zurück","Von der Brüchigkeit des Seins"),("Isabel Zürcher, 2016","Marmor, Gips und Silberkorn","GelatineSilberLichtKarton und Von der Brüchigkeit des Seins"),("Andrea Gnam, 2015","So waldig schön!","Under Skies of Blue and Grey, Photonews 9/15"),("Rolf Sachsse, 2011","Ein Nachmittag mit Amin El Dib","Autonome Bilder")]
tx = "".join(f'<li><span class="y">{html.escape(a)}</span><span><em>{html.escape(t)}</em><br><span class="mute">{html.escape(r)}</span></span></li>' for a,t,r in TX)
open(OUT+"/texte.html","w").write(page("Texte · Amin El Dib", f'<section class="page"><h1>Texte</h1><ul class="rows">{tx}</ul><p class="mute" style="margin-top:2rem">Auswahl. Rund zwanzig Texte werden mit vollem Wortlaut aus der bisherigen Website übernommen und bei der jeweiligen Serie verlinkt.</p></section>', "Texte"))

# Biografie
SOLO=[("2026","Artaud. Farben. »dass ich so traurig bin«, Antonio Panettas Studio Mitte, Berlin"),("2022/23","Artaud Mappen, Collection Regard, Berlin"),("2019","Some Changes Made, Collection Regard, Berlin"),("2019","Body and Soul, Haus am Kleistpark, Berlin"),("2018","Under Skies of Blue and Grey, Elisabeth Schneider-Stiftung, Freiburg"),("2016","Marmor, Gips und Silberkorn, Skulpturhalle Basel"),("2015","Under Skies of Blue and Grey, 25books, Berlin"),("2015","Inszenierte Bildnisse, Kommunale Galerie Berlin"),("2013","Vertraute Fremde, Städtische Galerie Stapflehus, Weil am Rhein"),("2012","Sekunde durch Hirn, BrotfabrikGalerie, Berlin"),("2011","Konstruktion Dekonstruktion, Galerie im Fotomuseum Hirsmüller, Emmendingen"),("2007","SilberLicht, Raab Galerie, Berlin")]
GROUP=[("2023","Au revoir Berlin, Collection Regard, Berlin"),("2021","Rencontres de la Photographie, Arles"),("2019","Mur(s) / Mauer(n), FOTOHAUS ParisBerlin, Arles"),("2015","NATURZEICHENZEICHNEN, Alfred Ehrhardt Stiftung, Berlin"),("2014","Museum Folkwang, Essen"),("2012","Beauty, Tokyo Art Museum"),("2011","Blumen – Zeitgenössische Fotografie, Alfred Ehrhardt Stiftung, Berlin"),("2004","Within And Beyond the Wall, Harbourfront Centre, Toronto")]
COLL=["Berlinische Galerie","Museum Folkwang, Fotografische Sammlung","Kunstbibliothek der Staatlichen Museen zu Berlin","Deutsches Historisches Museum","Stiftung Stadtmuseum Berlin","Stiftung Moritzburg Halle","Deutsche Fotografische Akademie","Elisabeth-Schneider-Stiftung Freiburg","Collection Regard, Berlin","Collection Marin Karmitz, Paris","Stiftung F.C. Gundlach, Hamburg"]
rows=lambda L:"".join(f'<li><span class="y">{y}</span><span>{html.escape(t)}</span></li>' for y,t in L)
bio=f"""<section class="page"><h1>Biografie</h1><div class="two"><div>
<p>Amin El Dib wurde 1961 in Kairo geboren und wuchs ab 1966 in Duisburg auf. Er studierte Architektur an der Technischen Universität Berlin und arbeitet seit Anfang der 1990er Jahre als künstlerischer Fotograf. Er ist Gründungsmitglied des Berliner Kunstvereins empty room e.V. und seit 2001 Mitglied der Deutschen Fotografischen Akademie. Seit 2003 lebt und arbeitet er bei Basel.</p>
<h2>Sammlungen</h2><ul class="rows">{"".join(f"<li><span class='y'>—</span><span>{c}</span></li>" for c in COLL)}</ul>
<p style="margin-top:2rem"><a class="btn" href="#">Vita als PDF</a></p></div>
<div><h2 style="margin-top:0">Einzelausstellungen (Auswahl)</h2><ul class="rows">{rows(SOLO)}</ul>
<h2>Gruppenausstellungen (Auswahl)</h2><ul class="rows">{rows(GROUP)}</ul></div></div></section>"""
open(OUT+"/biografie.html","w").write(page("Biografie · Amin El Dib", bio, "Biografie"))

kon="""<section class="page"><h1>Kontakt</h1><div class="two"><div><p>Anfragen zu Ausstellungen, Leihgaben, Publikationen und Arbeiten richten Sie bitte an das Atelier oder an die Galerie.</p>
<h2>Atelier</h2><p>Amin El Dib<br>bei Basel<br>page@amineldib.ch</p>
<h2>Galerie</h2><p>Collection Regard<br>Steinstraße 12, 10119 Berlin</p></div>
<div><h2 id="impressum" style="margin-top:0">Impressum</h2><p class="mute">Angaben folgen.</p><h2 id="datenschutz">Datenschutz</h2><p class="mute">Angaben folgen. Diese Seite setzt keine Cookies.</p></div></div></section>"""
open(OUT+"/kontakt.html","w").write(page("Kontakt · Amin El Dib", kon))
open(OUT+"/robots.txt","w").write("User-agent: *\nDisallow: /\n")
print(sorted(os.listdir(OUT)), os.listdir(OUT+"/werk"))
