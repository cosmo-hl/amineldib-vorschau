"""Erzeugt den Website-Entwurf für Amin El Dib.  Aufruf: python3 _quelle/gen.py

Bilder und Buchcover werden nicht kopiert. Sie werden von amineldib.ch geladen,
über einen HTTPS-Bildproxy (wsrv.nl), weil amineldib.ch selbst kein HTTPS anbietet.
"""
import os, shutil
from html import escape as e

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.dirname(HERE)
os.makedirs(OUT + "/werk", exist_ok=True)
shutil.copy(os.path.join(HERE, "style.css"), OUT + "/style.css")

OLD = "http://www.amineldib.ch"
def img(path, w=None):
    if os.environ.get("TEST"):
        return "data:image/svg+xml," + "%3Csvg xmlns='http://www.w3.org/2000/svg' width='W' height='H'%3E%3Crect width='100%25' height='100%25' fill='%23c9c8c3'/%3E%3C/svg%3E"
    return f"https://wsrv.nl/?url={OLD}{path}" + (f"&w={w}" if w else "")
def foto(name):
    return f"/fotos2/{name}_byAminElDib.jpg"

T = OLD + "/seiten/texte/"
TX = {
 "wuendrich": ("Hermann Wündrich", "2026", "Glut unter der Kruste & Post Scriptum", "Über die Artaud Mappen", T + "text-wuendrich-artaud.htm"),
 "collins": ("Michael Collins", "2025", "Fotografie erster Ordnung", "Über die Artaud Mappen", T + "text-collins-artaud.htm"),
 "honnef": ("Klaus Honnef", "2023", "Bilder im Laborversuch", "Über das Werk von Amin El Dib", T + "text-honnef-komplett.htm"),
 "amin-artaud": ("Amin El Dib", "2023", "Von Artaud lernen – oder auch nicht", "Begleittext zum Katalog „Artaud Mappen“, Collection Regard", T + "text-amin-artaud.htm"),
 "schmidt-changes": ("Franziska Schmidt", "2019", "Die Spaltungen, der Riss, die Übergänge, der Kern, wo die Zerstörung Dir geschieht", "Einführung zum Katalog „Some Changes Made“, Collection Regard", T + "text-schmidt-changes.htm"),
 "sachsse-bruch": ("Rolf Sachsse", "2019", "Torsi Addito Tempore – Form, Farbe und Festigkeit in den Bildern von Amin El Dib aus der Basler Skulpturhalle", "Zu Buch und Serie „Von der Brüchigkeit des Seins“", T + "text-sachsse-bruch.htm"),
 "filser": ("Wolfgang Filser", "2019", "Von Baiae nach Basel und zurück – Oberflächen, Verstrebungen und Kanäle aus Gips", "Über die Geschichte der Gipsreplikationen antiker Skulpturen", OLD + "/seiten/monograf/text-filser-bruch.htm"),
 "schmidt-body": ("Franziska Schmidt", "2018", "Bildberührungen", "Zum Tableau „Body and Soul“", T + "text-schmidt-body.htm"),
 "zuercher": ("Isabel Zürcher", "2016", "Marmor, Gips und Silberkorn", "Zur gleichnamigen Ausstellung in der Skulpturhalle Basel", T + "text-zuercher-gslk.htm"),
 "gnam-skies": ("Andrea Gnam", "2015", "So waldig schön!", "Buchbesprechung „Under Skies of Blue and Grey“, Photonews 9/15", T + "text-gnam-skies.htm"),
 "amin-skies": ("Amin El Dib", "2015", "Es hatte ein Mann einen Esel.", "Text zum Buch „Under Skies of Blue and Grey“", OLD + "/seiten/monograf/text-amin-skies.htm"),
 "uslar": ("Rafael von Uslar", "2014", "Totenbilder", "Zur Ausstellung „Zwischenspielraum“, Sammlung Haubrok, Berlin", T + "text-uslar-tot.htm"),
 "brauchitsch-tot": ("Boris von Brauchitsch", "2014", "Totenbilder", "Zur Serie „Totenbilder“, artificialimage.de", T + "text-brauchitsch-tot.htm"),
 "sachsse": ("Rolf Sachsse", "2011", "Ein Nachmittag mit Amin El Dib", "Einführung zum Buch „Autonome Bilder“", T + "text-sachsse.htm"),
 "harder": ("Matthias Harder", "2011", "Amin El Dibs „… empty rooms“-Porträts", "Zur Ausstellung „… empty rooms“ im Photoplatz Bogota", T + "text-harder-empty.htm"),
 "gnam-egypt": ("Andrea Gnam", "2006", "Die „Platte“ der Erinnerung: Eine Reise nach Ägypten", "Einführung zur Veröffentlichung in transversale.org", T + "text-gnam-egypt.htm"),
 "amin-gslk": ("Amin El Dib", "2004", "GelatineSilberLichtKarton", "Begleittext", T + "text-amin-gslk.htm"),
 "moortgat": ("Elisabeth Moortgat", "2002", "SchnittBlumenBilder", "Katalogtext zu „Nach der Natur – Zwischenspiel III“, Berlinische Galerie", T + "text-moortgat.htm"),
 "kaufhold": ("Enno Kaufhold", "2000", "„Bilder von Menschen und Tieren“ und „SchnittBlumenBilder“", "Einführung zur Ausstellung „biologica“, Fotogalerie Friedrichshain", T + "text-kaufhold.htm"),
 "amin-egypt": ("Amin El Dib", "1998", "Eine Reise nach Ägypten. 1997", "Begleittext", T + "text-amin-egypt.htm"),
 "amin-leben": ("Amin El Dib", "1993/96", "Leben vor dem Tod & Nachtrag & Ergänzungen", "Begleittexte", T + "text-amin-leben.htm"),
 "brudna": ("Denis Brudna", "1993", "Bilder von Menschen und Tieren", "Einführung zur Veröffentlichung in Photonews 6/93", T + "text-brudna.htm"),
 "aufenanger": ("Jörg Aufenanger", "", "Antonin Artaud in Berlin 1930–31", "Essay", OLD + "/seiten/bildseiten/texte-sinfo/text-aufenanger-artaud.htm"),
}

def seq(prefix, items, dims):
    return [(foto(f"{prefix}-{n}"), *dims) for n in items]

SERIES = [
 dict(slug="dass-ich-so-traurig-bin", title="dass ich so traurig bin", yr="2023 – 2025",
  intro=["Die jüngste Werkgruppe kehrt an den Anfang zurück. Ausgangsmaterial sind analoge Aufnahmen von Performances des Berliner Theater Artaud aus den Jahren 1988 bis 1991. Mehr als drei Jahrzehnte später hat Amin El Dib sie digital bearbeitet."],
  data="45 Arbeiten · etwa 99 × 140 cm · Piezo-Pigmentdrucke",
  imgs=seq("dass", ["01_2202","02_2066","03_2050","04_2173","05_2197","06_3020","07_0507","08_2214","09_2033","10_2189","11_2124","12_2133"], (930,658))
       + [(foto("dass-13_4015"),930,692)] + seq("dass", ["14_2006","15_2147","16_2035"], (930,658)),
  texts=[], pubs=[]),
 dict(slug="von-der-bruechigkeit-des-seins", title="Von der Brüchigkeit des Seins", yr="2014 – 2016",
  intro=["Drei Jahre lang fotografierte Amin El Dib in der Skulpturhalle Basel Gipsabgüsse antiker Skulpturen. Ihn interessiert weniger die einzelne Figur als ihre Lage im Raum: das Nebeneinander im Depot, die Bruchstelle, die Oberfläche, an der die Zeit gearbeitet hat."],
  data="38 Einzelbilder und ein Triptychon · 87,5 × 116 cm · Piezo-Pigmentdrucke",
  imgs=[(foto("bruch-01_IMG1197"),525,700)] + seq("bruch", ["02_IMG1254","03_IMG1421","04_IMG0340","05_IMG1429","06_IMG0184","07_IMG1436","08_IMG0338","09_IMG0888","10_IMG0361","11_IMG0360","12_IMG1516"], (933,700)),
  extra=(foto("bruch-sinfo"),930,225,"Triptychon"),
  texts=["sachsse-bruch","honnef","filser","zuercher"],
  pubs=["Von der Brüchigkeit des Seins. Wasmuth & Zohlen Verlag, Berlin 2019", "Some Changes Made. Collection Regard, Berlin 2019"]),
 dict(slug="under-skies-of-blue-and-grey", title="Under Skies of Blue and Grey", yr="2007 – 2014",
  intro=["Über sieben Jahre entstand eine Folge von Landschaftsbildern. Sie zeigen keine unberührte Natur, sondern Kulturlandschaft: Wege, Lichtungen und Orte, an denen der Mensch Spuren hinterlassen hat."],
  data="54 Bilder · 40 × 50 cm bis 73 × 90 cm · Piezo-Pigmentdrucke",
  imgs=[(foto("usobag-"+n),w,700) for n,w in [("01_RD0089_06",864),("02_RD0228_11",865),("03_RD0184_07",859),("05_RD0118_10",868),("06_RD0234_01",866),("07_RD0306_01",861),("08_RD0196_07",868),("09_RD0312_12",865),("10_RD0335_07",862),("11_RD0220_07",868)]],
  texts=["gnam-skies","amin-skies"],
  pubs=["Under Skies of Blue and Grey. Peperoni Books, Berlin 2015", "Autonome Bilder. Peperoni Books, Berlin 2011"]),
 dict(slug="gelatinesilberlichtkarton", title="GelatineSilberLichtKarton", yr="2002 – 2006",
  intro=["Amin El Dib zerreißt eigene Barytabzüge und fotografiert die Fragmente neu. Der Titel nennt, woraus eine Fotografie besteht: Gelatine, Silber, Licht und Karton."],
  data="30 Bilder · 48 × 48 cm · Silbergelatine",
  imgs=seq("gslk", ["01_R1255_11","02_R1259_07","03_R1264_03","04_R1265_10","05_R1248_12","06_R1265_09","07_R1245_11","08_R1257_05","09_R1224_05","10_R1260_07"], (700,700)),
  texts=["honnef","amin-gslk","zuercher"],
  pubs=["Some Changes Made. Collection Regard, Berlin 2019", "SilberLicht. Ex Pose Verlag, Berlin 2007"]),
 dict(slug="schnittblumenbilder", title="SchnittBlumenBilder", yr="1998 – 2000",
  intro=["Fünfzig Stillleben mit Schnittblumen. Die Blumen sind welk, geknickt, im Glas versunken: Bilder über Schönheit und ihr Vergehen."],
  data="50 Bilder · 47,5 × 47,5 cm · Silbergelatine",
  imgs=seq("blumen", ["01_R1029_08","02_R0936_10","03_R1027_10","04_R1039_10","05_R1032_12","06_R1033_05","07_R0960_07","08_R0896_03","09_R1009_08","10_R0937_07","11_R0900_09","12_R1008_06"], (700,700)),
  texts=["kaufhold","moortgat"],
  pubs=["Flora Photographica. Thames & Hudson, London 2022", "Some Changes Made. Collection Regard, Berlin 2019", "Aufgeblüht und abgelichtet – Blumen in der Fotografie. Galerie Stihl, Waiblingen 2019", "Autonome Bilder. Peperoni Books, Berlin 2011", "Flower Power. DuMont Buchverlag, Köln 2010", "Nach der Natur – Zwischenspiel III. Berlinische Galerie, Berlin 2002"]),
 dict(slug="inszenierte-bildnisse", title="Inszenierte Bildnisse", yr="1988 – 2002",
  intro=["Zwischen 1988 und 2002 entstanden in Berlin 89 inszenierte Bildnisse. Es sind keine Porträts im üblichen Sinn: Die Inszenierung löst das feste Bild auf, das man sich von einem Menschen macht."],
  data="89 Bilder · 48 × 48 cm · Silbergelatine",
  imgs=seq("insz", ["01_R0238_11","02_R1193-10b","03_R1186-9b2","04_R1079_12","05_R1065_06","06_R0153_03","07_R0595_10","08_R0815_10","09_R0839_10","10_R0499_10","11_R1210_10","12_R1001_05","13_R0544_02","14_R0598_06","15_R0608_05","16_R0878_12"], (700,700)),
  texts=["honnef"],
  pubs=["Autonome Bilder. Peperoni Books, Berlin 2011", "Der Alltag, Zeitbuch Nr. 71. Elefanten Press Verlag, 1996"]),
 dict(slug="artaud-mappen", title="Artaud Mappen", yr="1988 – 1992",
  intro=["Die Aufführungen des Berliner Theater Artaud führten Amin El Dib Ende der 1980er Jahre zu den Schriften Antonin Artauds. Die Artaud Mappen sind seine fotografische Antwort darauf: Bildfolgen in Silbergelatine."],
  data="Bildfolgen · Silbergelatine",
  parts=[
   ("Im Schiff", "1989 – 1990", "9 Motive · je 40,6 × 30,5 cm", 3, "13rem", [(foto(f"at-schiff-{i}"),526,700) for i in range(1,10)]),
   ("Geld", "1989 – 1991", "3 Motive · je 30,5 × 40,6 cm", 3, "17.5rem", [(foto("at-geld-1"),928,700),(foto("at-geld-2-quer"),928,700),(foto("at-geld-3"),928,700)]),
   ("Jericho", "1989 – 1992", "7 Motive · je 40,6 × 30,5 cm", 4, "13rem", [(foto(f"at-jericho-{i}"),528,700) for i in range(1,8)]),
   ("Die Reise … am Ende die Macht", "1990 – 1991", "7 Motive · je 40,6 × 30,5 cm", 4, "13rem", [(foto(f"at-reise-{i}"),528,700) for i in range(1,8)]),
  ],
  texts=["wuendrich","collins","honnef","amin-artaud","aufenanger"],
  pubs=["Artaud Mappen. Collection Regard, Berlin 2022"]),
]
for s in SERIES:
    s["lead"] = s["imgs"][0] if s.get("imgs") else s["parts"][0][5][0]

MORE = [("Cain","2023 – 2025"),("Ihrer aller Schönheit","2020"),("Hommage für Albert Camus","2019 – 2020"),("Die Technik des Glücks","2017"),("BruchWerke","2017"),("Body and Soul","2014 – 2018"),("Totenbilder","2012 – 2014"),("Sehnsucht im April","2012 – 2013"),("Midan Al Tahrir","2012"),("Hundes Wahl","2011"),("Die Venus von Milo","2010"),("Im Tal der Könige","2009"),("Hundeleben","2008 – 2015"),("Helene auf Tilos","2008 – 2009"),("Ordnung der Steine","2008 – 2009"),("United Tongues","2007"),("Men at Work","2006"),("Zwei Wochen in Kairo","2005 – 2007"),("Fotopapier","2002 – 2006"),("Weekenders","2000 – 2002"),("… empty rooms","1998 – 2003"),("Eine Reise nach Ägypten","1997 – 1998"),("Ansichten meiner Liebsten","1995 – 1997"),("Acht Bilder","1993 – 1995"),("Leben vor dem Tod","1991 – 1992"),("Bilder von Menschen und Tieren","1988 – 2002"),("Rückblick nach Ägypten","1981 – 1984")]

NAV = [("Werkverzeichnis","werk.html"),("Aktuell","aktuell.html"),("Bücher","buecher.html"),("Texte","texte.html"),("Biografie","biografie.html")]

def tag(src, w, h, alt, eager=False, pw=None):
    u = img(src, pw).replace("'W'", f"'{w}'").replace("'H'", f"'{h}'")
    return f'<img src="{u}" width="{w}" height="{h}" alt="{e(alt)}"{"" if eager else " loading=lazy"} onload="this.classList.add(\'ok\')">'

NOW = '<p class="now"><b>Derzeit zu sehen</b><a href="{p}aktuell.html"><em>Echt Foto! Fotografie zwischen Papier und Pixel</em></a><br>Museum für Fotografie, Berlin<br>bis 18. April 2027</p>'

def page(title, body, active="", depth=0, desc="Amin El Dib, Fotograf. Werk, Bücher, Texte und Biografie.", cur="", home=False):
    p = "../" * depth
    nav = "".join(f'<a href="{p}{h}"{" aria-current=page" if a == active else ""}>{a}</a>' for a, h in NAV)
    works = "".join(f'<li><a href="{p}werk/{s["slug"]}.html" data-i="{i}"{" aria-current=page" if s["slug"] == cur else ""}><span class="t">{e(s["title"])}</span><span class="y">{s["yr"]}</span></a></li>' for i, s in enumerate(SERIES))
    return f"""<!doctype html>
<html lang="de"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<meta name="robots" content="noindex,nofollow">
<title>{e(title)}</title><meta name="description" content="{e(desc)}">
<link rel="stylesheet" href="{p}style.css?v=6"><script>document.documentElement.classList.add('js')</script></head><body{" class=home" if home else ""}>
<aside class="side"><a class="name" href="{p}index.html">Amin El Dib<span class="sub">Fotografie</span></a>
<ol class="works">{works}</ol>
<nav class="nav">{nav}</nav>
<div class="bot">{NOW.format(p=p) if home else ""}<p class="fine"><a href="{p}kontakt.html"{" aria-current=page" if active == "Kontakt" else ""}>Kontakt</a> &nbsp;·&nbsp; <a href="{OLD}/seiten/impressum.htm">Impressum</a></p></div></aside>
<main>{body}</main>
<script>document.querySelectorAll('img').forEach(i=>{{if(i.complete&&i.naturalWidth)i.classList.add('ok')}})</script>
</body></html>"""

def textlist(keys, depth=1):
    out = ""
    for k in keys:
        a, y, t, c, u = TX[k]
        out += f'<li>{e(a)}: <a class="lnk" href="{u}"><em>{e(t)}</em></a></li>'
    return out

# ---------- Start
stage = "".join(f'<a href="werk/{s["slug"]}.html" data-i="{i}"{" class=on" if i == 0 else ""}>{tag(*s["lead"], s["title"], eager=True)}<span>{e(s["title"])}, {s["yr"]}</span></a>' for i, s in enumerate(SERIES))
home = f"""<div class="stage">{stage}</div>
<script>{{const L=[...document.querySelectorAll('.works a')],S=[...document.querySelectorAll('.stage a')];let n=0,t;
const show=i=>{{n=i;L.forEach((a,k)=>a.classList.toggle('on',k==i));S.forEach((a,k)=>a.classList.toggle('on',k==i))}};
const run=()=>{{clearInterval(t);if(!matchMedia('(prefers-reduced-motion:reduce)').matches)t=setInterval(()=>show((n+1)%S.length),7000)}};
L.forEach((a,i)=>{{a.addEventListener('mouseenter',()=>{{show(i);run()}});a.addEventListener('focus',()=>{{show(i);run()}})}});show(0);run()}}</script>"""
open(OUT + "/index.html", "w").write(page("Amin El Dib · Fotografie", home, home=True))

# ---------- Werk
cards = "".join(f'<a class="card" href="werk/{s["slug"]}.html"><div class="box">{tag(*s["lead"], s["title"])}</div><h2>{e(s["title"])}</h2><p>{s["yr"]}</p></a>' for s in SERIES)
more = "".join(f"<li><span>{e(t)}</span><span>{y}</span></li>" for t, y in MORE)
THEMES = [
 ("Vergänglichkeit", ["schnittblumenbilder","von-der-bruechigkeit-des-seins"], ["Totenbilder","Leben vor dem Tod"]),
 ("Verletzlichkeit", ["gelatinesilberlichtkarton","dass-ich-so-traurig-bin","artaud-mappen"], ["Body and Soul"]),
 ("Identität", ["inszenierte-bildnisse"], ["Eine Reise nach Ägypten","Rückblick nach Ägypten","… empty rooms"]),
]
BY = {s["slug"]: s for s in SERIES}
themes = "".join(f'<div><h3>{e(t)}</h3><ul>' + "".join(f'<li><a class="lnk" href="werk/{k}.html">{e(BY[k]["title"])}</a></li>' for k in ks) + "".join(f"<li>{e(x)}</li>" for x in xs) + "</ul></div>" for t, ks, xs in THEMES)
werk = f"""<div class="title"><h1>Werk</h1></div><div class="grid">{cards}</div>
<section class="blk"><h2>Drei Themen</h2><div class="themes">{themes}</div></section>
<section class="blk"><h2>Im Entstehen</h2><ul class="cols"><li><span>Berliner Momente (Arbeitstitel)</span><span>2018 – heute</span></li></ul></section>
<section class="blk"><h2>Weitere Arbeiten</h2><ul class="cols">{more}</ul></section>"""
open(OUT + "/werk.html", "w").write(page("Werk · Amin El Dib", werk, "Werkverzeichnis"))

# ---------- Serien
for k, s in enumerate(SERIES):
    body = f'<div class="title"><h1>{e(s["title"])}</h1><p class="yr">{s["yr"]}</p></div>'
    body += '<div class="intro">' + "".join(f"<p>{e(x)}</p>" for x in s["intro"]) + f'</div><p class="data">{e(s["data"])}</p>'
    if s.get("imgs"):
        n = len(s["imgs"])
        body += '<div class="seq">' + "".join(f'<figure>{tag(src, w, h, f"{s["title"]}, Bild {i+1}", eager=(i == 0))}<figcaption>{i+1} / {n}</figcaption></figure>' for i, (src, w, h) in enumerate(s["imgs"]))
        if s.get("extra"):
            src, w, h, cap = s["extra"]
            body += f'<figure>{tag(src, w, h, s["title"] + ", " + cap)}<figcaption>{cap}</figcaption></figure>'
        body += "</div>"
    for name, yr, dat, n, iw, items in s.get("parts", []):
        body += f'<div class="part"><h2>{e(name)}</h2><p>{yr} · {e(dat)}</p></div><div class="tab{" wide" if len(items) == 3 else ""}" style="--n:{n};--iw:{iw}">'
        body += "".join(f'<figure>{tag(src, w, h, f"{name}, Motiv {i+1}")}</figure>' for i, (src, w, h) in enumerate(items)) + "</div>"
    app = ""
    if s["texts"]:
        app += f'<div><h2>Texte</h2><ul>{textlist(s["texts"])}</ul></div>'
    if s["pubs"]:
        app += '<div><h2>Publikationen</h2><ul>' + "".join(f"<li>{e(p)}</li>" for p in s["pubs"]) + "</ul></div>"
    if app:
        body += f'<section class="app">{app}</section>'
    prev = SERIES[k-1] if k > 0 else None
    nxt = SERIES[k+1] if k + 1 < len(SERIES) else None
    body += '<nav class="pager">' + (f'<a href="{prev["slug"]}.html"><small>{prev["yr"]}</small>{e(prev["title"])}</a>' if prev else "") + (f'<a href="{nxt["slug"]}.html"><small>{nxt["yr"]}</small>{e(nxt["title"])}</a>' if nxt else "") + "</nav>"
    open(f'{OUT}/werk/{s["slug"]}.html', "w").write(page(f'{s["title"]} · Amin El Dib', body, "", 1, desc=f'{s["title"]} ({s["yr"]}), Werkgruppe von Amin El Dib.', cur=s["slug"]))

# ---------- Aktuell
akt = """<div class="title"><h1>Aktuell</h1></div><div class="page">
<h2>Ausstellungen</h2><ul class="rows">
<li><span>bis 18. April 2027</span><span><em>Echt Foto! Fotografie zwischen Papier und Pixel</em><br>Museum für Fotografie, Staatliche Museen zu Berlin, Jebensstraße 2, 10623 Berlin<br><span class="m">Gruppenausstellung, seit 4. Dezember 2026. Dienstag bis Sonntag 11–19 Uhr, Donnerstag bis 20 Uhr</span></span></li>
<li><span>Mai – Juni 2027</span><span><em>Berliner Grün</em><br>Atelier Kirchner, Grunewaldstraße 15, 10823 Berlin<br><span class="m">Fotografien von Amin El Dib. Eröffnung Anfang Mai 2027</span></span></li>
</ul>
<h2>Zuletzt</h2><ul class="rows">
<li><span>Herbst 2026</span><span><em>Artaud. Farben. dass ich so traurig bin</em><br>Studio Berlin Mitte, Wöhlertstraße 9, 10115 Berlin<br><span class="m">17. September bis 11. Oktober 2026</span></span></li>
</ul>
<h2>Publikationen</h2><ul class="rows">
<li><span>2023</span><span><em>Corps à corps – Histoire(s) de la photographie</em><br>Éditions du Centre Pompidou, Paris. ISBN 978-2-84426-957-7</span></li>
<li><span>2022</span><span><em>Artaud Mappen</em><br>Herausgeber Marc Barbey. Collection Regard, Berlin</span></li>
<li><span>2022</span><span><em>Flora Photographica</em><br>William A. Ewing und Danaé Panchaud. Thames &amp; Hudson, London. ISBN 978-0-500-02458-4</span></li>
</ul></div>"""
open(OUT + "/aktuell.html", "w").write(page("Aktuell · Amin El Dib", akt, "Aktuell"))

# ---------- Bücher
M = OLD + "/material/"
BOOKS = [
 ("Bücher", [
  ("Von der Brüchigkeit des Seins", "cover_Bruch.jpg", 300, 292, "Wasmuth & Zohlen Verlag, Berlin 2019", "34 × 35 cm, 88 Seiten. Herausgeber Rolf Sachsse. Texte von Rolf Sachsse und Wolfgang Filser. Gestaltung Richard Reisen. ISBN 978-3-8030-3405-2", "Shortlist des Deutschen Fotobuchpreises 2020/21, Rubrik „Konzeptionell-künstlerischer Fotobildband“", None),
  ("Under Skies of Blue and Grey", "cover_USoBaG.png", 300, 280, "Peperoni Books, Berlin 2015", "28,5 × 30,5 cm, 64 Seiten. Text Amin El Dib. Gestaltung Hannes Wanderer. ISBN 978-3-941825-76-5", None, None),
  ("Autonome Bilder", "cover_AB.jpg", 300, 363, "Peperoni Books, Berlin 2011", "30 × 25 cm, 168 Seiten. Fotografien seit 1988. Herausgeber und Text Rolf Sachsse. Gestaltung Hannes Wanderer. ISBN 978-3-941825-22-2", None, None),
  ("SilberLicht", "cover_SL.png", 300, 256, "Ex Pose Verlag, Berlin 2007", "22,5 × 25,5 cm, 44 Seiten. Herausgeber Hansgerd Lambers. Gestaltung Kai-Olaf Hesse", "Beim „Fotofrühling“ des Kasseler Fotoforums nominiert als eines der wichtigsten und besten Fotobücher 2007/2008", None),
  ("Eine Reise nach Ägypten. 1997", "cover_ET.png", 300, 372, "Edition 365 – Ex Pose Verlag, Berlin 2002", "22 × 18 cm, 32 Seiten. Herausgeber Hansgerd Lambers. Gestaltung Kai-Olaf Hesse. ISBN 3-925935-46-0", None, M + "AminElDib_EineReisenachAegypten-1997.pdf"),
 ]),
 ("Kataloge", [
  ("Artaud Mappen", "cover_Artaud-rand.jpg", 300, 362, "Collection Regard, Berlin 2022", "27 × 22 cm, 84 Seiten. Herausgeber Marc Barbey. Texte Susanne Husemann und Amin El Dib. Gestaltung Andreas Koch", "Katalog zu den Ausstellungen „Artaud Mappen“ und „Folders, Cracks and Papers“", M + "AminElDib_Artaud-Mappen.pdf"),
  ("Some Changes Made", "cover_SomeChanges-rand.jpg", 300, 362, "Collection Regard, Berlin 2019", "27 × 22 cm, 52 Seiten. Herausgeber Marc Barbey. Text Franziska Schmidt. Gestaltung Andreas Koch", "Katalog zur gleichnamigen Ausstellung", M + "AminElDib_SomeChangesMade.pdf"),
 ]),
]
bk = ""
for head, items in BOOKS:
    bk += f"<h2>{head}</h2><div class=\"books\">"
    for t, c, w, h, pub, det, note, pdf in items:
        bk += f'<article class="book">{tag("/material/" + c, w, h, "Umschlag " + t)}<div><h3>{e(t)}</h3><p>{e(pub)}</p><p class="m">{e(det)}</p>' + (f"<p>{e(note)}</p>" if note else "") + (f'<p><a class="lnk" href="{pdf}">Als PDF ansehen</a></p>' if pdf else "") + "</div></article>"
    bk += "</div>"
open(OUT + "/buecher.html", "w").write(page("Bücher · Amin El Dib", f'<div class="title"><h1>Bücher</h1></div><div class="page">{bk}</div>', "Bücher"))

# ---------- Texte
order = ["wuendrich","collins","honnef","amin-artaud","schmidt-changes","sachsse-bruch","filser","schmidt-body","zuercher","gnam-skies","amin-skies","uslar","brauchitsch-tot","sachsse","harder","gnam-egypt","amin-gslk","moortgat","kaufhold","amin-egypt","amin-leben","brudna"]
tx = "".join(f'<li><span>{TX[k][1]}</span><span>{e(TX[k][0])}<br><a class="lnk" href="{TX[k][4]}"><em>{e(TX[k][2])}</em></a><br><span class="m">{e(TX[k][3])}</span></span></li>' for k in order)
open(OUT + "/texte.html", "w").write(page("Texte · Amin El Dib", f'<div class="title"><h1>Texte</h1><p class="yr">Alle Rechte für die Texte liegen bei den Autorinnen und Autoren.</p></div><div class="page"><ul class="rows">{tx}</ul></div>', "Texte"))

# ---------- Biografie
BIO = [("1961","geboren in Kairo, Ägypten"),("1966","Umzug nach Duisburg"),("1983","Studienbeginn an der Technischen Universität Berlin"),("1990","Abschluss als Diplom-Ingenieur der Architektur"),("2001","Mitglied der Deutschen Fotografischen Akademie"),("2003","Umzug in die Schweiz, lebt und arbeitet bei Basel")]
COLL = ["Berlinische Galerie, Landesmuseum für Moderne Kunst, Fotografie und Architektur","Fotografische Sammlung, Museum Folkwang, Essen","Staatliche Museen zu Berlin, Kunstbibliothek, Museum für Fotografie","Kunstmuseum Moritzburg, Kulturstiftung Sachsen-Anhalt, Halle (Saale)","Deutsche Fotografische Akademie","Deutsches Historisches Museum, Berlin","Stiftung Stadtmuseum Berlin","Elisabeth Schneider-Stiftung, Freiburg i. Br.","Collection Regard, Berlin","Sammlung Felix Ackermann, Basel","Collection Marin Karmitz, Paris","Stiftung F.C. Gundlach, Hamburg","sowie weitere private Sammlungen"]
SOLO = [("2026","Studio Berlin Mitte, Berlin"),("2022","Collection Regard, Berlin"),("2022","FotoHaus ParisBerlin und Collection Regard, Fondation Manuel Rivera-Ortiz, Rencontres de la Photographie, Arles"),("2019","Haus am Kleistpark, Berlin"),("2019","Collection Regard, Berlin"),("2018","Elisabeth Schneider-Stiftung, Freiburg i. Br."),("2017","11m2, Berlin"),("2016","Skulpturhalle Basel"),("2015","Kommunale Galerie Berlin"),("2015","25books / Peperoni Books, Berlin"),("2013","Städtische Galerie Stapflehus, Weil am Rhein"),("2012","BrotfabrikGalerie, Berlin"),("2011","Fotomuseum Hirsmüller, Emmendingen"),("2011","Artificial Image, Berlin"),("2011","Photoplatz Bogota, Berlin"),("2007","Raab Galerie, Berlin"),("2003","Cubus Kunsthalle, Duisburg"),("2002","Gezira Art Center, Kairo"),("2002","Goethe-Institute Kairo und Alexandria"),("2002","Raab Galerie, Berlin"),("2000","Fotogalerie Friedrichshain, Berlin"),("1996","Kunstverein Neustadt am Rübenberge"),("1995","Fotogalerie in der Fabrik Heeder, Krefeld"),("1995","National Center of Art (Akhnaton Galleries), Kairo"),("1994","Grauwert Galerie und Fabrik Fotoforum, Hamburg"),("1993","New York University, Deutsches Haus, New York"),("1992","Weekend Gallery, Berlin")]
GROUP = [("2026","Echt Foto! Fotografie zwischen Papier und Pixel, Museum für Fotografie, Berlin"),("2026","Freunde – Przyjaźń, Verein Berliner Künstler, Berlin"),("2025","Radikal, OFF-Foto – Festival für künstlerische Fotografie, Mannheim"),("2023","Corps à corps – Histoire(s) de la photographie, Centre Pompidou, Paris"),("2023","Tiere! Von lammfromm bis fuchsteufelswild, Kunstmuseum Moritzburg, Halle (Saale)"),("2023","Tilt/Shift – Experiment als Normalzustand, Deutsche Fotografische Akademie, Darmstadt"),("2019","1000 Wirklichkeiten – 100 Jahre Deutsche Fotografische Akademie, Haus der Photographie, Deichtorhallen Hamburg"),("2019","aufgeblüht und abgelichtet – Blumen in der Fotografie, Galerie Stihl, Waiblingen"),("2015","Naturzeichenzeichnen, Alfred Ehrhardt Stiftung, Berlin"),("2014","Ende eines Zeitalters – Künstlerische Praktiken und Techniken analoger Fotografie, Museum Folkwang, Essen"),("2014","Wild – Tiere in der zeitgenössischen Fotografie, Alfred Ehrhardt Stiftung, Berlin"),("2013","Begegnung der Bilder – 25 Jahre Sammlung Photographie, Kunstmuseum Moritzburg, Halle (Saale)"),("2012","FlowerPower, Tokyo Art Museum, Tokio"),("2011","Blumen – Zeitgenössische Fotografie, Alfred Ehrhardt Stiftung, Berlin")]
rows = lambda L: "".join(f"<li><span>{y}</span><span>{e(t)}</span></li>" for y, t in L)
bio = f"""<div class="title"><h1>Biografie</h1></div><div class="page"><div class="two"><div>
<h2>Leben</h2><ul class="rows">{rows(BIO)}</ul>
<h2>Sammlungen</h2><ul>{"".join(f'<li style="padding:.3rem 0">{e(c)}</li>' for c in COLL)}</ul>
</div><div>
<h2>Einzelausstellungen (Auswahl)</h2><ul class="rows">{rows(SOLO)}</ul>
<h2>Ausstellungsbeteiligungen (Auswahl)</h2><ul class="rows">{rows(GROUP)}</ul>
</div></div></div>"""
open(OUT + "/biografie.html", "w").write(page("Biografie · Amin El Dib", bio, "Biografie"))

# ---------- Kontakt
kon = f"""<div class="title"><h1>Kontakt</h1></div><div class="page"><div class="center">
<p>Anfragen zu Ausstellungen, Leihgaben, Publikationen und einzelnen Arbeiten:</p>
<p>Amin El Dib<br>page [at] amineldib.ch</p>
</div></div>"""
open(OUT + "/kontakt.html", "w").write(page("Kontakt · Amin El Dib", kon, "Kontakt"))
open(OUT + "/robots.txt", "w").write("User-agent: *\nDisallow: /\n")
print("ok", len(SERIES))
